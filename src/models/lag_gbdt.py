"""
07. 48h Causal Lag-Enriched GBDT Suite (XGBoost + LightGBM on 48h Satellite/Weather History)
Next-Gen v2 Pipeline — Tree-Family Counterpart for Hybrid DL + GBDT Stacking

Motivation from 2026-12-1 Benchmark Report:
  - On tabular snapshots (seq_len=1), Core-4 Trees (7.618 MAE) beat TabM (7.857 MAE), proving
    GBDTs excel at sharp nonlinear thresholds (cloud/smoke boundaries, terrain, humidity).
  - Core-4 Trees lost to 48h Sequence DL (TFT-Lite 6.449) primarily because Trees had ZERO
    48h historical context, while RF/ET consumed >80% of training time for <15% weight.
  - This module extracts strictly causal 48h lag, rolling-window, anomaly, and cloud-fraction
    features via CausalTimelineIndex (ZERO target history leakage) and trains a fast,
    loss-diverse GBDT quartet:
      1. XGBoost (Tweedie p=1.3)    — strong upper-tail High-Risk Recall
      2. XGBoost (L1 / MAE)         — direct MAE alignment & outlier resistance
      3. LightGBM (Tweedie p=1.3)   — fast leaf-wise high-dust sensitivity
      4. LightGBM (L1 / MAE)        — direct MAE alignment
  - Outputs aligned oof_preds.parquet / oot_preds.parquet identical to DL pipelines so
    scripts/benchmark_dl_v2.py automatically builds Hybrid (DL + Lag-GBDT) Meta-Stacks!
"""

from __future__ import annotations

import argparse
import gc
import json
import logging
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import joblib
import numpy as np
import pandas as pd
from scipy.optimize import minimize

from src.config.paths import (
    configure_paths,
    ensure_directories,
    get_models_dir,
    get_reports_dir,
)
from src.features.feature_matrix_builder import (
    ECMWF_BONUS_FEATURE_COLUMNS,
    ECMWF_DERIVED_FEATURE_COLUMNS,
    HOTSPOT_FEATURE_COLUMNS,
    attach_ecmwf_derived_features,
    resolve_active_feature_columns,
    resolve_dataset_providers,
)
from src.models.dl.datasets import CausalTimelineIndex, get_timestamp_utc_series
from src.models.dl.trainer import (
    AUTHORIZED_PROVIDERS,
    FEATURE_SET_MAP,
    _build_oot_timeline_with_history,
    _save_prediction_parquet,
    assign_day_night_mask,
    compute_full_slice_metrics,
    derive_groups,
    filter_provider,
    make_cv_splits,
    resolve_matrix_path,
)

logger = logging.getLogger("LagGBDTPipeline")

# Key physical channels selected for 48h causal lag/rolling engineering (strictly non-target)
PRIORITY_LAG_CHANNELS: Tuple[str, ...] = (
    # Satellite IR & Dust BTDs
    "bt_b13",
    "bt_b15",
    "btd_15_13",
    "btd_13_07",
    "btd_13_10",
    "btd_13_11",
    "b13_mean_3x3",
    "b13_std_3x3",
    "btd_15_13_mean_3x3",
    "btd_15_13_std_3x3",
    "btd_15_13_mean_rad3",
    "delta_bt13_rate_per_hour",
    "delta_btd15_13_rate_per_hour",
    # Weather / Synoptic (present in `full` & `full_ecmwf`)
    "pressure_mean_surround",
    "pressure_grad_mag",
    "delta_p_ns",
    "delta_p_ew",
    "humidity_mean_surround",
    "humidity_grad_mag",
    # Extended ECMWF IFS atmospheric dynamics (present in `full_ecmwf`)
    "temp_2m_c",
    "dewpoint_depression",
    "bt13_minus_t2m",
    "wind_speed_10m",
    "wind_u10",
    "wind_v10",
    "precip_mm",
    "cloud_cover_pct",
    "blh_m",
    # Causal FIRMS active-fire hotspot features (present when matrix is hotspot-enriched)
    "hotspot_count_100km_24h",
    "hotspot_log_frp_100km_24h",
    "hotspot_upwind_frp_200km_48h",
)

CLOUD_FLAG_COL = "cloud_occluded_flag"


# ==============================================================================
# VECTORIZED ZERO-LEAKAGE 48H CAUSAL FEATURE ENGINEERING
# ==============================================================================

def _masked_window_stats(
    vals: np.ndarray,
    mask: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Computes vectorized (mean, std, min, max) along axis=1 respecting binary mask & NaNs.
    vals: (N, W) float32, mask: (N, W) bool
    """
    valid = mask & np.isfinite(vals)
    cnt = valid.sum(axis=1).astype(np.float32)
    safe_cnt = np.maximum(cnt, 1.0)

    v_zero = np.where(valid, vals, 0.0).astype(np.float32)
    mean = np.where(cnt > 0, v_zero.sum(axis=1) / safe_cnt, np.nan).astype(np.float32)

    diff = np.where(valid, vals - mean[:, None], 0.0).astype(np.float32)
    var = np.where(cnt > 1, (diff * diff).sum(axis=1) / safe_cnt, 0.0).astype(np.float32)
    std = np.where(cnt > 0, np.sqrt(np.maximum(var, 0.0)), np.nan).astype(np.float32)

    v_min = np.where(valid, vals, np.inf)
    v_max = np.where(valid, vals, -np.inf)
    mn = np.where(cnt > 0, v_min.min(axis=1), np.nan).astype(np.float32)
    mx = np.where(cnt > 0, v_max.max(axis=1), np.nan).astype(np.float32)
    return mean, std, mn, mx


def build_causal_lag_feature_matrix(
    df_target: pd.DataFrame,
    timeline: CausalTimelineIndex,
    timeline_positions: np.ndarray,
    base_feature_cols: Sequence[str],
    lag_channels: Optional[Sequence[str]] = None,
) -> Tuple[np.ndarray, List[str]]:
    """
    Builds a strictly causal 2D float32 feature matrix combining:
      1. All base features at t = 0h
      2. Causal point lags (-3h, -6h, -12h, -24h, -48h) for priority physical channels
      3. Causal rolling stats (12h mean/std; 48h mean/std/min/max)
      4. Causal multi-horizon deltas (0h - 6h, 0h - 24h, 0h - 48h) & 48h anomaly (0h - mean_48h)
      5. Observation coverage & cloud-occlusion fractions over 12h & 48h

    Zero Target Leakage: `timeline.dyn_raw` contains ONLY base features (never observed PM2.5/PM10).
    Processes one channel at a time to keep peak RAM tiny even for 311k rows.
    """
    n_rows = len(timeline_positions)
    seq_len = int(timeline.seq_len)
    dyn_cols = list(timeline.dynamic_cols)
    col_to_idx = {c: i for i, c in enumerate(dyn_cols)}

    selected_lag_cols = [
        c for c in (lag_channels or PRIORITY_LAG_CHANNELS) if c in col_to_idx
    ]

    lb_idx = timeline.lookback_indices[timeline_positions]       # (N, T) int32
    lb_mask = timeline.lookback_mask[timeline_positions] > 0.5   # (N, T) bool
    safe_idx = np.maximum(lb_idx, 0)

    feature_arrays: List[np.ndarray] = []
    feature_names: List[str] = []

    # 1) Base features at t = 0h
    base_arr = df_target[list(base_feature_cols)].to_numpy(dtype=np.float32, copy=True)
    feature_arrays.append(base_arr)
    feature_names.extend(list(base_feature_cols))

    # 2) Global observation coverage features
    w12 = min(seq_len, 5)  # 0h, -3h, -6h, -9h, -12h
    cov_12h = lb_mask[:, -w12:].mean(axis=1, keepdims=True).astype(np.float32)
    cov_48h = lb_mask.mean(axis=1, keepdims=True).astype(np.float32)
    feature_arrays.extend([cov_12h, cov_48h])
    feature_names.extend(["lag_obs_cov_12h", "lag_obs_cov_48h"])

    # 3) Cloud occlusion fraction over 12h & 48h if present
    if CLOUD_FLAG_COL in col_to_idx:
        c_idx = col_to_idx[CLOUD_FLAG_COL]
        c_vals = timeline.dyn_raw[safe_idx, c_idx]  # (N, T)
        c_m12, _, _, _ = _masked_window_stats(c_vals[:, -w12:], lb_mask[:, -w12:])
        c_m48, _, _, _ = _masked_window_stats(c_vals, lb_mask)
        feature_arrays.extend([c_m12[:, None], c_m48[:, None]])
        feature_names.extend(["lag_cloud_frac_12h", "lag_cloud_frac_48h"])

    # Relative lag offsets in steps from current step (T-1): (step_offset, label)
    lag_specs = [
        (1, "3h"),
        (2, "6h"),
        (4, "12h"),
        (8, "24h"),
        (16, "48h"),
    ]
    active_lags = [(off, lbl) for off, lbl in lag_specs if off < seq_len]

    # 4) Channel-by-channel causal lag, rolling, and delta engineering
    for col in selected_lag_cols:
        c_i = col_to_idx[col]
        vals = timeline.dyn_raw[safe_idx, c_i]  # (N, T) float32
        cur = np.where(lb_mask[:, -1], vals[:, -1], np.nan).astype(np.float32)

        lag_cache: Dict[str, np.ndarray] = {}
        for off, lbl in active_lags:
            slot = seq_len - 1 - off
            v_lag = np.where(lb_mask[:, slot], vals[:, slot], np.nan).astype(np.float32)
            lag_cache[lbl] = v_lag
            feature_arrays.append(v_lag[:, None])
            feature_names.append(f"{col}__lag_{lbl}")

        # 12h causal rolling mean & std
        m12, s12, _, _ = _masked_window_stats(vals[:, -w12:], lb_mask[:, -w12:])
        feature_arrays.extend([m12[:, None], s12[:, None]])
        feature_names.extend([f"{col}__mean_12h", f"{col}__std_12h"])

        # 48h causal rolling mean, std, min, max + anomaly
        m48, s48, mn48, mx48 = _masked_window_stats(vals, lb_mask)
        anom48 = (cur - m48).astype(np.float32)
        feature_arrays.extend([m48[:, None], s48[:, None], mn48[:, None], mx48[:, None], anom48[:, None]])
        feature_names.extend([
            f"{col}__mean_48h",
            f"{col}__std_48h",
            f"{col}__min_48h",
            f"{col}__max_48h",
            f"{col}__anom_48h",
        ])

        # Multi-horizon causal deltas
        for lbl in ("6h", "24h", "48h"):
            if lbl in lag_cache:
                delta = (cur - lag_cache[lbl]).astype(np.float32)
                feature_arrays.append(delta[:, None])
                feature_names.append(f"{col}__delta_{lbl}")

    X = np.concatenate(feature_arrays, axis=1).astype(np.float32, copy=False)
    del feature_arrays
    return X, feature_names


# ==============================================================================
# FAST LOSS-DIVERSE GBDT LEARNERS (XGBOOST + LIGHTGBM)
# ==============================================================================

def _resolve_xgb_use_gpu(use_gpu: Optional[bool]) -> bool:
    """
    Resolves whether XGBoost should run with CUDA hist.
    - True / False: honors explicit caller choice (falling back to CPU if CUDA probe fails on auto).
    - None ('auto'): enables CUDA automatically when torch reports CUDA and a 1-tree XGBoost CUDA probe succeeds.
    """
    if use_gpu is False:
        return False

    try:
        import xgboost as xgb
    except ImportError:
        return False

    if use_gpu is None:
        try:
            import torch
            if not torch.cuda.is_available():
                return False
        except Exception:
            return False

    try:
        X_probe = np.zeros((8, 4), dtype=np.float32)
        y_probe = np.ones(8, dtype=np.float32)
        probe = xgb.XGBRegressor(
            n_estimators=1,
            max_depth=2,
            tree_method="hist",
            device="cuda",
            n_jobs=1,
        )
        probe.fit(X_probe, y_probe, verbose=False)
        del probe
        return True
    except Exception as exc:
        if use_gpu is True:
            logger.warning("Requested XGBoost GPU (--use-gpu), but CUDA probe failed (%s); falling back to CPU.", exc)
        else:
            logger.info("XGBoost CUDA auto-probe unavailable (%s); using CPU.", exc)
        return False


def _build_gbdt_learners(
    n_estimators: int = 1200,
    learning_rate: float = 0.03,
    tweedie_p: float = 1.3,
    seed: int = 42,
    n_jobs: int = -1,
    use_gpu: bool = False,
    xgb_max_depth: int = 7,
    lgb_num_leaves: int = 63,
    colsample_bytree: float = 0.7,
    early_stopping_rounds: int = 60,
) -> List[Tuple[str, str, Any]]:
    """
    Constructs the 4 loss-diverse GBDT base learners (XGBoost Tweedie/L1 + LightGBM Tweedie/L1).
    Falls back gracefully to scikit-learn HistGradientBoostingRegressor if XGB/LGB unavailable.
    """
    learners: List[Tuple[str, str, Any]] = []

    try:
        import xgboost as xgb

        xgb_common = dict(
            n_estimators=n_estimators,
            learning_rate=learning_rate,
            max_depth=xgb_max_depth,
            min_child_weight=20,
            subsample=0.8,
            colsample_bytree=colsample_bytree,
            reg_alpha=1.0,
            reg_lambda=5.0,
            tree_method="hist",
            device="cuda" if use_gpu else "cpu",
            random_state=seed,
            n_jobs=n_jobs,
            early_stopping_rounds=early_stopping_rounds,
        )
        learners.append((
            "xgb_tweedie",
            "XGBoost (Tweedie)",
            xgb.XGBRegressor(
                objective="reg:tweedie",
                tweedie_variance_power=tweedie_p,
                eval_metric="mae",
                **xgb_common,
            ),
        ))
        learners.append((
            "xgb_l1",
            "XGBoost (L1 MAE)",
            xgb.XGBRegressor(
                objective="reg:absoluteerror",
                eval_metric="mae",
                **xgb_common,
            ),
        ))
    except ImportError:
        logger.warning("xgboost not installed; skipping XGBoost learners.")

    try:
        import lightgbm as lgb

        lgb_common = dict(
            n_estimators=n_estimators,
            learning_rate=learning_rate,
            num_leaves=lgb_num_leaves,
            min_child_samples=40,
            subsample=0.8,
            subsample_freq=1,
            colsample_bytree=colsample_bytree,
            reg_alpha=1.0,
            reg_lambda=5.0,
            force_col_wise=True,
            random_state=seed,
            n_jobs=n_jobs,
            verbose=-1,
        )
        learners.append((
            "lgb_tweedie",
            "LightGBM (Tweedie)",
            lgb.LGBMRegressor(
                objective="tweedie",
                tweedie_variance_power=tweedie_p,
                metric="mae",
                **lgb_common,
            ),
        ))
        learners.append((
            "lgb_l1",
            "LightGBM (L1 MAE)",
            lgb.LGBMRegressor(
                objective="regression_l1",
                metric="mae",
                **lgb_common,
            ),
        ))
    except ImportError:
        logger.warning("lightgbm not installed; skipping LightGBM learners.")

    if not learners:
        from sklearn.ensemble import HistGradientBoostingRegressor

        learners.append((
            "hgb_l1",
            "HistGBR (L1 MAE)",
            HistGradientBoostingRegressor(
                loss="absolute_error",
                max_iter=min(n_estimators, 400),
                learning_rate=learning_rate,
                max_leaf_nodes=lgb_num_leaves,
                min_samples_leaf=30,
                l2_regularization=2.0,
                early_stopping=True,
                random_state=seed,
            ),
        ))
        learners.append((
            "hgb_l2",
            "HistGBR (Squared Error)",
            HistGradientBoostingRegressor(
                loss="squared_error",
                max_iter=min(n_estimators, 400),
                learning_rate=learning_rate,
                max_leaf_nodes=lgb_num_leaves,
                min_samples_leaf=30,
                l2_regularization=2.0,
                early_stopping=True,
                random_state=seed,
            ),
        ))

    return learners


def _fit_one_gbdt_fold(
    key: str,
    estimator: Any,
    X_tr: np.ndarray,
    y_tr: np.ndarray,
    X_va: np.ndarray,
    y_va: np.ndarray,
    early_stopping_rounds: int = 60,
) -> Any:
    """Fits a single GBDT fold with early stopping on validation MAE (auto-fallback CUDA -> CPU)."""
    y_tr_safe = np.maximum(y_tr, 1e-3) if "tweedie" in key else y_tr
    y_va_safe = np.maximum(y_va, 1e-3) if "tweedie" in key else y_va

    if key.startswith("xgb_"):
        try:
            estimator.fit(
                X_tr,
                y_tr_safe,
                eval_set=[(X_va, y_va_safe)],
                verbose=False,
            )
        except Exception as exc:
            if getattr(estimator, "device", "cpu") == "cuda":
                logger.warning("[%s] CUDA fit failed (%s); falling back to CPU for this fold.", key, exc)
                estimator.set_params(device="cpu")
                estimator.fit(
                    X_tr,
                    y_tr_safe,
                    eval_set=[(X_va, y_va_safe)],
                    verbose=False,
                )
            else:
                raise
    elif key.startswith("lgb_"):
        import lightgbm as lgb

        estimator.fit(
            X_tr,
            y_tr_safe,
            eval_set=[(X_va, y_va_safe)],
            callbacks=[lgb.early_stopping(stopping_rounds=early_stopping_rounds, verbose=False)],
        )
    else:
        estimator.fit(X_tr, y_tr_safe)
    return estimator


def _fit_simplex_mae_weights(
    P_oof: np.ndarray,
    y_oof: np.ndarray,
    reg_lambda: float = 0.05,
) -> np.ndarray:
    """Fits non-negative simplex weights minimizing normalized smooth MAE + mild L2 shrinkage."""
    k = int(P_oof.shape[1])
    u = np.full(k, 1.0 / k, dtype=np.float64)
    if k <= 1:
        return u
    scale = max(float(np.min(np.mean(np.abs(P_oof - y_oof[:, None]), axis=0))), 1e-6)
    n = float(P_oof.shape[0])
    eps = 0.05

    def _obj(w: np.ndarray) -> Tuple[float, np.ndarray]:
        r = P_oof @ w - y_oof
        d = np.sqrt(r * r + eps * eps)
        loss = float(np.mean(d)) / scale + reg_lambda * float(np.sum((w - u) ** 2))
        grad = (P_oof.T @ (r / d)) / (n * scale) + 2.0 * reg_lambda * (w - u)
        return loss, grad

    res = minimize(
        _obj,
        x0=u.copy(),
        jac=True,
        method="SLSQP",
        bounds=[(0.0, 1.0)] * k,
        constraints=[{"type": "eq", "fun": lambda w: float(np.sum(w) - 1.0), "jac": lambda w: np.ones(k)}],
        options={"ftol": 1e-8, "maxiter": 200},
    )
    w = np.clip(res.x if res.success and np.all(np.isfinite(res.x)) else u, 0.0, 1.0)
    return (w / float(w.sum())) if float(w.sum()) > 1e-9 else u


# ==============================================================================
# REGIME TRAINER & BENCHMARK RUNNER
# ==============================================================================

def _train_lag_gbdt_regime(
    regime_name: str,
    train_df_24h: pd.DataFrame,
    test_df_24h: pd.DataFrame,
    train_target_mask: np.ndarray,
    test_target_mask: np.ndarray,
    base_feature_cols: List[str],
    target_col: str,
    pollutant: str,
    save_dir: Path,
    train_timeline: CausalTimelineIndex,
    oot_timeline_pack: Tuple[CausalTimelineIndex, np.ndarray],
    cv: int,
    n_estimators: int,
    learning_rate: float,
    tweedie_p: float,
    seed: int,
    n_jobs: int,
    use_gpu: bool,
    resume: bool,
    xgb_max_depth: int = 7,
    lgb_num_leaves: int = 63,
    colsample_bytree: float = 0.7,
    early_stopping_rounds: int = 60,
) -> Dict[str, Any]:
    """Trains the 48h Lag-Enriched GBDT suite for one regime ('single24h', 'day', 'night')."""
    save_dir.mkdir(parents=True, exist_ok=True)
    tr_pos = np.flatnonzero(train_target_mask).astype(np.int64)
    te_pos = np.flatnonzero(test_target_mask).astype(np.int64)
    n_tr = len(tr_pos)
    n_te = len(te_pos)

    tr_df = train_df_24h.iloc[tr_pos].reset_index(drop=True)
    te_df = test_df_24h.iloc[te_pos].reset_index(drop=True) if n_te > 0 else pd.DataFrame()
    y_tr = tr_df[target_col].to_numpy(dtype=np.float32)

    groups_all = derive_groups(train_df_24h)
    splits = make_cv_splits(n_tr, groups_all[tr_pos], cv=cv, seed=seed)

    # Probe learner keys FIRST and attempt checkpoint resume BEFORE building 48h X_tr/X_te
    probe_learners = _build_gbdt_learners(
        n_estimators=n_estimators,
        learning_rate=learning_rate,
        tweedie_p=tweedie_p,
        seed=seed,
        n_jobs=n_jobs,
        use_gpu=use_gpu,
        xgb_max_depth=xgb_max_depth,
        lgb_num_leaves=lgb_num_leaves,
        colsample_bytree=colsample_bytree,
        early_stopping_rounds=early_stopping_rounds,
    )
    learner_keys = [k for k, _, _ in probe_learners]
    learner_names = {k: name for k, name, _ in probe_learners}
    del probe_learners

    oof_by_model: Dict[str, np.ndarray] = {}
    oot_by_model: Dict[str, np.ndarray] = {}
    fit_sec_by_model: Dict[str, float] = {}
    per_model_records: List[Dict[str, Any]] = []
    total_fit_sec = 0.0
    lag_feat_names: List[str] = []

    if resume:
        for l_key in learner_keys:
            ckpt_file = save_dir / f"{l_key}_cv.joblib"
            if not ckpt_file.exists():
                continue
            try:
                saved = joblib.load(ckpt_file)
                if len(saved.get("oof_preds", [])) == n_tr and len(saved.get("oot_preds", [])) == n_te:
                    oof_by_model[l_key] = np.asarray(saved["oof_preds"], dtype=np.float32)
                    oot_by_model[l_key] = np.asarray(saved["oot_preds"], dtype=np.float32)
                    fit_sec_by_model[l_key] = float(saved.get("fit_seconds", 0.0))
                    total_fit_sec += fit_sec_by_model[l_key]
                    if not lag_feat_names and saved.get("feature_names"):
                        lag_feat_names = list(saved["feature_names"])
                    logger.info("  ♻ [%s|%s] Resumed from %s", regime_name, l_key, ckpt_file.name)
                del saved
            except Exception as exc:
                logger.warning("  Could not resume %s (%s); will refit.", ckpt_file.name, exc)

    pending_keys = [k for k in learner_keys if k not in oof_by_model]

    # Build 48h causal lag features ONLY when at least one learner needs fitting
    X_tr: Optional[np.ndarray] = None
    X_te: Optional[np.ndarray] = None
    if pending_keys:
        t_fe = time.perf_counter()
        tr_tl_pos = train_timeline.map_orig_positions_to_timeline(tr_pos)
        X_tr, lag_feat_names = build_causal_lag_feature_matrix(
            tr_df, train_timeline, tr_tl_pos, base_feature_cols
        )
        if n_te > 0:
            oot_tl, oot_orig_pos_all = oot_timeline_pack
            te_tl_pos = oot_tl.map_orig_positions_to_timeline(oot_orig_pos_all[te_pos])
            X_te, _ = build_causal_lag_feature_matrix(
                te_df, oot_tl, te_tl_pos, base_feature_cols
            )
        else:
            X_te = np.zeros((0, X_tr.shape[1]), dtype=np.float32)
        logger.info(
            "  ⏱ [lag_gbdt|%s] Built %d causal 48h features (base=%d) in %.2fs | X_tr=%s X_te=%s",
            regime_name, len(lag_feat_names), len(base_feature_cols),
            time.perf_counter() - t_fe, X_tr.shape, X_te.shape,
        )

    for l_idx, l_key in enumerate(learner_keys):
        if l_key in oof_by_model:
            continue
        assert X_tr is not None and X_te is not None
        ckpt_file = save_dir / f"{l_key}_cv.joblib"
        oof_m = np.full(n_tr, np.nan, dtype=np.float32)
        oot_folds: List[np.ndarray] = []
        t0 = time.perf_counter()

        for fold_idx, (f_tr, f_va) in enumerate(splits):
            t_fold = time.perf_counter()
            X_tr_fold = X_tr[f_tr]
            X_va_fold = X_tr[f_va]
            fresh = dict(
                (k, est)
                for k, _, est in _build_gbdt_learners(
                    n_estimators=n_estimators,
                    learning_rate=learning_rate,
                    tweedie_p=tweedie_p,
                    seed=seed + fold_idx * 101 + l_idx * 17,
                    n_jobs=n_jobs,
                    use_gpu=use_gpu,
                    xgb_max_depth=xgb_max_depth,
                    lgb_num_leaves=lgb_num_leaves,
                    colsample_bytree=colsample_bytree,
                    early_stopping_rounds=early_stopping_rounds,
                )
            )
            est = _fit_one_gbdt_fold(
                l_key,
                fresh[l_key],
                X_tr_fold,
                y_tr[f_tr],
                X_va_fold,
                y_tr[f_va],
                early_stopping_rounds=early_stopping_rounds,
            )
            oof_m[f_va] = np.maximum(est.predict(X_va_fold), 0.0).astype(np.float32)
            if n_te > 0:
                oot_folds.append(np.maximum(est.predict(X_te), 0.0).astype(np.float32))
            best_it = getattr(est, "best_iteration", getattr(est, "best_iteration_", None))
            logger.info(
                "    ↳ [%s|%s] fold %d/%d done in %.1fs (best_iter=%s)",
                regime_name, l_key, fold_idx + 1, len(splits),
                time.perf_counter() - t_fold,
                best_it if best_it is not None else n_estimators,
            )
            del est, fresh, X_tr_fold, X_va_fold
            gc.collect()
            if use_gpu:
                try:
                    import torch
                    if torch.cuda.is_available():
                        torch.cuda.empty_cache()
                except Exception:
                    pass

        f_sec = time.perf_counter() - t0
        oot_m = np.mean(np.stack(oot_folds, axis=0), axis=0).astype(np.float32) if oot_folds else np.array([], dtype=np.float32)
        del oot_folds
        oof_by_model[l_key] = oof_m
        oot_by_model[l_key] = oot_m
        fit_sec_by_model[l_key] = round(f_sec, 1)
        total_fit_sec += f_sec

        joblib.dump(
            {
                "learner_key": l_key,
                "learner_name": learner_names[l_key],
                "feature_names": lag_feat_names,
                "oof_preds": oof_m,
                "oot_preds": oot_m,
                "fit_seconds": round(f_sec, 1),
            },
            ckpt_file,
            compress=3,
        )
        m_oof = compute_full_slice_metrics(y_tr, oof_m, pollutant=pollutant)
        logger.info(
            "  ✓ [%s|%s] OOF MAE=%.3f (R²=%.4f, AQI=%.2f%%) in %.1fs",
            regime_name, l_key, m_oof["mae"], m_oof["r2"], m_oof["aqi_acc"], f_sec,
        )

    del X_tr, X_te
    gc.collect()

    # Ensemble weights fit strictly on OOF
    P_oof = np.column_stack([oof_by_model[k].astype(np.float64) for k in learner_keys])
    valid = np.isfinite(y_tr) & np.all(np.isfinite(P_oof), axis=1)
    weights = _fit_simplex_mae_weights(P_oof[valid], y_tr[valid].astype(np.float64), reg_lambda=0.05)

    ens_oof = np.maximum(P_oof @ weights, 0.0).astype(np.float32)
    del P_oof
    if n_te > 0:
        P_oot = np.column_stack([oot_by_model[k].astype(np.float64) for k in learner_keys])
        ens_oot = np.maximum(P_oot @ weights, 0.0).astype(np.float32)
        del P_oot
    else:
        ens_oot = np.array([], dtype=np.float32)

    for k, w in zip(learner_keys, weights):
        m_oof = compute_full_slice_metrics(y_tr, oof_by_model[k], pollutant=pollutant)
        per_model_records.append({
            "regime": regime_name,
            "model": k,
            "model_name": learner_names[k],
            "weight": round(float(w), 4),
            "oof_mae": m_oof["mae"],
            "oof_rmse": m_oof["rmse"],
            "oof_r2": m_oof["r2"],
            "oof_aqi_acc": m_oof["aqi_acc"],
            "fit_seconds": fit_sec_by_model[k],
        })

    _save_prediction_parquet(save_dir / "oof_preds.parquet", tr_df, target_col, ens_oof, {})
    if n_te > 0:
        _save_prediction_parquet(save_dir / "oot_preds.parquet", te_df, target_col, ens_oot, {})

    n_lag_features = len(lag_feat_names) if lag_feat_names else len(base_feature_cols)
    manifest = {
        "arch_key": "lag_gbdt",
        "regime": regime_name,
        "pollutant": pollutant,
        "n_base_features": len(base_feature_cols),
        "n_lag_features": n_lag_features,
        "weights": {k: round(float(w), 4) for k, w in zip(learner_keys, weights)},
        "fit_total_seconds": round(total_fit_sec, 1),
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    with open(save_dir / "regime_manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    del tr_df, te_df, oof_by_model, oot_by_model
    gc.collect()

    return {
        "oof_preds": ens_oof,
        "oot_preds": ens_oot,
        "n_features": n_lag_features,
        "weights": manifest["weights"],
        "per_model_records": per_model_records,
        "fit_total_seconds": round(total_fit_sec, 1),
        "save_dir": str(save_dir),
    }


def _fmt(val: Any, digits: int = 3) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "N/A"
    return f"{float(val):.{digits}f}"


def run_lag_gbdt_benchmark(
    matrix_path: Path,
    pollutant: str = "pm25",
    providers: Optional[List[str]] = None,
    feature_sets: Optional[List[str]] = None,
    split_date: str = "2026-01-01",
    tz: str = "Asia/Bangkok",
    day_start_hour: int = 6,
    day_end_hour: int = 18,
    cv: int = 3,
    seq_len: int = 17,
    cadence_hours: float = 3.0,
    n_estimators: int = 1200,
    learning_rate: float = 0.03,
    tweedie_p: float = 1.3,
    include_day_night: bool = False,
    skip_single_24h: bool = False,
    n_jobs: int = -1,
    use_gpu: Optional[bool] = None,
    xgb_max_depth: int = 7,
    lgb_num_leaves: int = 63,
    colsample_bytree: float = 0.7,
    early_stopping_rounds: int = 60,
    resume: bool = True,
    seed: int = 42,
    models_root: Optional[Path] = None,
    report_dir: Optional[Path] = None,
    dry_run: bool = False,
) -> Dict[str, Any]:
    """Runs the 48h Causal Lag-Enriched GBDT benchmark (Single 24h by default)."""
    pol = pollutant.lower()
    pol_up = pol.upper()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"
    providers = providers or ["Air4Thai"]
    feature_sets = feature_sets or ["pure_satellite", "full"]
    for fs in feature_sets:
        if fs not in FEATURE_SET_MAP:
            raise ValueError(f"Unknown feature set '{fs}'. Valid: {sorted(FEATURE_SET_MAP)}")
    resolved_gpu = _resolve_xgb_use_gpu(use_gpu)

    models_out = models_root or (get_models_dir(pol) / "dl_v2" / "lag_gbdt")
    reports_out = report_dir or (get_reports_dir(pol) / "dl_v2" / "lag_gbdt")
    models_out.mkdir(parents=True, exist_ok=True)
    reports_out.mkdir(parents=True, exist_ok=True)

    logger.info("=" * 84)
    logger.info("🌲 07. 48H CAUSAL LAG-ENRICHED GBDT BENCHMARK (%s)", pol_up)
    logger.info("  • Matrix   : %s", matrix_path)
    logger.info("  • Lookback : T=%d (%.1fh) | n_est=%d | lr=%.3f | depth=%d | leaves=%d | tweedie_p=%.2f",
                seq_len, cadence_hours, n_estimators, learning_rate, xgb_max_depth, lgb_num_leaves, tweedie_p)
    logger.info("  • Hardware : XGBoost=%s | LightGBM=CPU (n_jobs=%s)",
                "CUDA (GPU)" if resolved_gpu else f"CPU (n_jobs={n_jobs})", n_jobs)
    eff_include_day_night = bool(include_day_night or skip_single_24h)
    regime_desc = (
        "Day/Night Split only"
        if skip_single_24h
        else ("Single 24h + Day/Night Split" if eff_include_day_night else "Single 24h only")
    )
    logger.info("  • Regimes  : %s", regime_desc)
    logger.info("  • Models   : %s | Reports: %s", models_out, reports_out)
    logger.info("=" * 84)

    needed_cols = {
        target_col, "station_code", "grid_id", "provider", "source", "timestamp", "timestamp_utc",
    }
    for fs_name in feature_sets:
        needed_cols.update(FEATURE_SET_MAP[fs_name])
    try:
        import pyarrow.parquet as pq
        avail_cols = set(pq.ParquetFile(matrix_path).schema_arrow.names)
        read_cols = [c for c in sorted(needed_cols) if c in avail_cols]
        df = pd.read_parquet(matrix_path, columns=read_cols if read_cols else None)
    except Exception:
        df = pd.read_parquet(matrix_path)

    df = df.dropna(subset=[target_col]).copy().reset_index(drop=True)
    df = resolve_dataset_providers(df, allowed_providers=AUTHORIZED_PROVIDERS)
    if "full_ecmwf" in feature_sets:
        df = attach_ecmwf_derived_features(df)

    ts_utc = get_timestamp_utc_series(df)
    split_ts = pd.to_datetime(split_date, utc=True)
    train_all = df[ts_utc < split_ts].copy().reset_index(drop=True)
    test_all = df[ts_utc >= split_ts].copy().reset_index(drop=True)
    del df, ts_utc
    gc.collect()

    payload: Dict[str, Any] = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "arch_key": "lag_gbdt",
        "arch_display_name": "07. 48h Lag-Enriched GBDT (XGB+LGB Tweedie/L1)",
        "input_mode": "lag_tabular_48h",
        "pollutant": pol,
        "config": {
            "matrix_path": str(matrix_path),
            "providers": providers,
            "feature_sets": feature_sets,
            "split_date": split_date,
            "cv": cv,
            "loss_name": "tweedie+l1",
            "seq_len": seq_len,
            "cadence_hours": cadence_hours,
            "n_estimators": n_estimators,
            "learning_rate": learning_rate,
            "tweedie_p": tweedie_p,
            "xgb_use_gpu": resolved_gpu,
            "xgb_max_depth": xgb_max_depth,
            "lgb_num_leaves": lgb_num_leaves,
            "colsample_bytree": colsample_bytree,
            "early_stopping_rounds": early_stopping_rounds,
            "include_day_night": eff_include_day_night,
            "skip_single_24h": bool(skip_single_24h),
            "models_root": str(models_out),
            "report_dir": str(reports_out),
        },
        "comparisons": {},
    }
    comp_rows: List[Dict[str, Any]] = []
    per_model_rows: List[Dict[str, Any]] = []

    for fs_name in feature_sets:
        active_cols = resolve_active_feature_columns(train_all, FEATURE_SET_MAP[fs_name])
        if not active_cols:
            continue
        if fs_name == "full_ecmwf":
            ecmwf_loaded = [c for c in (ECMWF_BONUS_FEATURE_COLUMNS + ECMWF_DERIVED_FEATURE_COLUMNS) if c in active_cols]
            if not ecmwf_loaded:
                logger.warning("⚠ [lag_gbdt] Feature set 'full_ecmwf' found 0 ECMWF bonus columns in %s.", matrix_path)
            else:
                logger.info("  ✓ [lag_gbdt|full_ecmwf] Unlocked %d ECMWF features: %s", len(ecmwf_loaded), ", ".join(ecmwf_loaded))
            hotspot_loaded = [c for c in HOTSPOT_FEATURE_COLUMNS if c in active_cols]
            if hotspot_loaded:
                logger.info("  ✓ [lag_gbdt|full_ecmwf] Unlocked %d causal FIRMS hotspot features: %s", len(hotspot_loaded), ", ".join(hotspot_loaded))
        for prov in providers:
            tr_p = filter_provider(train_all, prov)
            te_p = filter_provider(test_all, prov)
            if len(tr_p) < 10:
                continue

            combo_key = f"{fs_name}__{prov.lower()}"
            prov_slug = prov.lower()
            tr_day_mask = assign_day_night_mask(tr_p, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour).to_numpy(dtype=bool)
            te_day_mask = (
                assign_day_night_mask(te_p, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour).to_numpy(dtype=bool)
                if not te_p.empty else np.array([], dtype=bool)
            )
            if dry_run:
                payload["comparisons"][combo_key] = {
                    "feature_set": fs_name,
                    "provider": prov,
                    "n_base_features": len(active_cols),
                    "status": "dry-run",
                }
                continue

            # Build full 24h causal timelines on ALL active features (strictly non-target)
            train_tl = CausalTimelineIndex.build(
                tr_p, dynamic_cols=active_cols, static_cols=[], target_col=target_col,
                seq_len=seq_len, cadence_hours=cadence_hours,
            )
            oot_pack = _build_oot_timeline_with_history(
                train_df_24h=tr_p, test_df_24h=te_p, dynamic_cols=active_cols, static_cols=[],
                target_col=target_col, seq_len=seq_len, cadence_hours=cadence_hours,
            )
            y_tr_all = tr_p[target_col].to_numpy(dtype=np.float64)
            y_te_all = te_p[target_col].to_numpy(dtype=np.float64) if not te_p.empty else np.array([], dtype=np.float64)
            saved_paths: Dict[str, str] = {}
            single_summary: Dict[str, Any] = {}
            n_lag_feat_24h = 0

            # Single 24h
            if not skip_single_24h:
                s_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_single24h_{pol}"
                res_24h = _train_lag_gbdt_regime(
                    regime_name="single24h",
                    train_df_24h=tr_p,
                    test_df_24h=te_p,
                    train_target_mask=np.ones(len(tr_p), dtype=bool),
                    test_target_mask=np.ones(len(te_p), dtype=bool),
                    base_feature_cols=active_cols,
                    target_col=target_col,
                    pollutant=pol,
                    save_dir=s_dir,
                    train_timeline=train_tl,
                    oot_timeline_pack=oot_pack,
                    cv=cv,
                    n_estimators=n_estimators,
                    learning_rate=learning_rate,
                    tweedie_p=tweedie_p,
                    seed=seed,
                    n_jobs=n_jobs,
                    use_gpu=resolved_gpu,
                    resume=resume,
                    xgb_max_depth=xgb_max_depth,
                    lgb_num_leaves=lgb_num_leaves,
                    colsample_bytree=colsample_bytree,
                    early_stopping_rounds=early_stopping_rounds,
                )
                saved_paths["single_24h_model_dir"] = str(s_dir)
                for pm in res_24h["per_model_records"]:
                    pm.update({"feature_set": fs_name, "provider": prov})
                    per_model_rows.append(pm)

                oof_all_m = compute_full_slice_metrics(y_tr_all, res_24h["oof_preds"], pollutant=pol)
                if not te_p.empty:
                    oot_all_m = compute_full_slice_metrics(y_te_all, res_24h["oot_preds"], pollutant=pol)
                    oot_day_m = compute_full_slice_metrics(y_te_all[te_day_mask], res_24h["oot_preds"][te_day_mask], pollutant=pol)
                    oot_night_m = compute_full_slice_metrics(y_te_all[~te_day_mask], res_24h["oot_preds"][~te_day_mask], pollutant=pol)
                else:
                    oot_all_m = oot_day_m = oot_night_m = compute_full_slice_metrics([], [], pollutant=pol)

                single_summary = {
                    "n_features": res_24h["n_features"],
                    "weights": res_24h["weights"],
                    "fit_total_seconds": res_24h["fit_total_seconds"],
                    "oof_all": oof_all_m,
                    "oot_all": oot_all_m,
                    "oot_day": oot_day_m,
                    "oot_night": oot_night_m,
                }
                comp_rows.append({
                    "arch": "lag_gbdt",
                    "feature_set": fs_name,
                    "provider": prov,
                    "strategy": "Single 24h",
                    "loss": "tweedie+l1",
                    "n_features": res_24h["n_features"],
                    "oof_all_mae": oof_all_m["mae"],
                    "oof_all_r2": oof_all_m["r2"],
                    "oot_all_mae": oot_all_m["mae"],
                    "oot_all_rmse": oot_all_m["rmse"],
                    "oot_all_r2": oot_all_m["r2"],
                    "oot_all_pearson_r": oot_all_m["pearson_r"],
                    "oot_all_aqi_acc": oot_all_m["aqi_acc"],
                    "oot_all_high_risk_recall": oot_all_m["high_risk_recall"],
                    "oot_day_mae": oot_day_m["mae"],
                    "oot_night_mae": oot_night_m["mae"],
                    "fit_total_seconds": res_24h["fit_total_seconds"],
                })
                n_lag_feat_24h = res_24h["n_features"]
                del res_24h
                gc.collect()

            split_summary: Optional[Dict[str, Any]] = None
            if eff_include_day_night and int(tr_day_mask.sum()) >= 4 and int((~tr_day_mask).sum()) >= 4:
                d_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_day_{pol}"
                n_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_night_{pol}"
                res_day = _train_lag_gbdt_regime(
                    regime_name="day", train_df_24h=tr_p, test_df_24h=te_p,
                    train_target_mask=tr_day_mask, test_target_mask=te_day_mask,
                    base_feature_cols=active_cols, target_col=target_col, pollutant=pol,
                    save_dir=d_dir, train_timeline=train_tl, oot_timeline_pack=oot_pack,
                    cv=cv, n_estimators=n_estimators, learning_rate=learning_rate,
                    tweedie_p=tweedie_p, seed=seed, n_jobs=n_jobs, use_gpu=resolved_gpu, resume=resume,
                    xgb_max_depth=xgb_max_depth, lgb_num_leaves=lgb_num_leaves,
                    colsample_bytree=colsample_bytree, early_stopping_rounds=early_stopping_rounds,
                )
                res_night = _train_lag_gbdt_regime(
                    regime_name="night", train_df_24h=tr_p, test_df_24h=te_p,
                    train_target_mask=~tr_day_mask, test_target_mask=~te_day_mask,
                    base_feature_cols=active_cols, target_col=target_col, pollutant=pol,
                    save_dir=n_dir, train_timeline=train_tl, oot_timeline_pack=oot_pack,
                    cv=cv, n_estimators=n_estimators, learning_rate=learning_rate,
                    tweedie_p=tweedie_p, seed=seed, n_jobs=n_jobs, use_gpu=resolved_gpu, resume=resume,
                    xgb_max_depth=xgb_max_depth, lgb_num_leaves=lgb_num_leaves,
                    colsample_bytree=colsample_bytree, early_stopping_rounds=early_stopping_rounds,
                )
                saved_paths["day_model_dir"] = str(d_dir)
                saved_paths["night_model_dir"] = str(n_dir)

                st_oof = np.full(len(tr_p), np.nan, dtype=np.float32)
                st_oof[tr_day_mask] = res_day["oof_preds"]
                st_oof[~tr_day_mask] = res_night["oof_preds"]
                _save_prediction_parquet(
                    models_out / f"stitched_day_night_oof_{fs_name}_{prov_slug}_{pol}.parquet",
                    tr_p, target_col, st_oof, {},
                )
                sp_oof_all = compute_full_slice_metrics(y_tr_all, st_oof, pollutant=pol)
                st_oot = None
                if not te_p.empty:
                    st_oot = np.full(len(te_p), np.nan, dtype=np.float32)
                    if np.any(te_day_mask):
                        st_oot[te_day_mask] = res_day["oot_preds"]
                    if np.any(~te_day_mask):
                        st_oot[~te_day_mask] = res_night["oot_preds"]
                    _save_prediction_parquet(
                        models_out / f"stitched_day_night_oot_{fs_name}_{prov_slug}_{pol}.parquet",
                        te_p, target_col, st_oot, {},
                    )
                    sp_oot_all = compute_full_slice_metrics(y_te_all, st_oot, pollutant=pol)
                    sp_oot_day = compute_full_slice_metrics(y_te_all[te_day_mask], res_day["oot_preds"], pollutant=pol)
                    sp_oot_night = compute_full_slice_metrics(y_te_all[~te_day_mask], res_night["oot_preds"], pollutant=pol)
                else:
                    sp_oot_all = sp_oot_day = sp_oot_night = compute_full_slice_metrics([], [], pollutant=pol)
                sp_fit = round(res_day["fit_total_seconds"] + res_night["fit_total_seconds"], 1)
                split_summary = {
                    "n_features": res_day["n_features"],
                    "fit_total_seconds": sp_fit,
                    "oof_all": sp_oof_all,
                    "oot_all": sp_oot_all,
                    "oot_day": sp_oot_day,
                    "oot_night": sp_oot_night,
                }
                comp_rows.append({
                    "arch": "lag_gbdt",
                    "feature_set": fs_name,
                    "provider": prov,
                    "strategy": "Day/Night Split",
                    "loss": "tweedie+l1",
                    "n_features": res_day["n_features"],
                    "oof_all_mae": sp_oof_all["mae"],
                    "oof_all_r2": sp_oof_all["r2"],
                    "oot_all_mae": sp_oot_all["mae"],
                    "oot_all_rmse": sp_oot_all["rmse"],
                    "oot_all_r2": sp_oot_all["r2"],
                    "oot_all_pearson_r": sp_oot_all["pearson_r"],
                    "oot_all_aqi_acc": sp_oot_all["aqi_acc"],
                    "oot_all_high_risk_recall": sp_oot_all["high_risk_recall"],
                    "oot_day_mae": sp_oot_day["mae"],
                    "oot_night_mae": sp_oot_night["mae"],
                    "fit_total_seconds": sp_fit,
                })
                if n_lag_feat_24h == 0:
                    n_lag_feat_24h = res_day["n_features"]
                del res_day, res_night, st_oof, st_oot
                gc.collect()

            combo_entry: Dict[str, Any] = {
                "feature_set": fs_name,
                "provider": prov,
                "n_base_features": len(active_cols),
                "n_lag_features": n_lag_feat_24h,
                "single_24h": single_summary,
                "saved_paths": saved_paths,
            }
            if split_summary is not None:
                combo_entry["day_night_split"] = split_summary
            payload["comparisons"][combo_key] = combo_entry
            del train_tl, oot_pack, tr_p, te_p, y_tr_all, y_te_all, tr_day_mask, te_day_mask
            gc.collect()

    del train_all, test_all
    gc.collect()

    json_path = reports_out / f"dl_lag_gbdt_{pol}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, default=str)
    comp_csv = reports_out / f"dl_lag_gbdt_comparison_{pol}.csv"
    pd.DataFrame(comp_rows).to_csv(comp_csv, index=False)
    pm_csv = reports_out / f"dl_lag_gbdt_per_model_{pol}.csv"
    pd.DataFrame(per_model_rows).to_csv(pm_csv, index=False)

    md: List[str] = [
        f"# 🌲 07. 48h Causal Lag-Enriched GBDT Benchmark ({pol_up})",
        "",
        f"> Generated: `{payload['generated_at']}`",
        f"> Lookback: `seq_len={seq_len}` (`{cadence_hours}h` cadence, ZERO target history)",
        "",
        "| Feature Set | Provider | Regime | Features | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in comp_rows:
        md.append(
            f"| `{r['feature_set']}` | {r['provider']} | **{r['strategy']}** | {r['n_features']} | "
            f"{_fmt(r['oof_all_mae'], 3)} | {_fmt(r['oof_all_r2'], 4)} | "
            f"**{_fmt(r['oot_all_mae'], 3)}** | **{_fmt(r['oot_all_r2'], 4)}** | "
            f"{_fmt(r['oot_day_mae'], 3)} | {_fmt(r['oot_night_mae'], 3)} | "
            f"{_fmt(r['oot_all_aqi_acc'], 2)} | {_fmt(r['oot_all_high_risk_recall'], 2)} | "
            f"{_fmt(r['fit_total_seconds'], 1)} |"
        )
    md_path = reports_out / f"dl_lag_gbdt_{pol}.md"
    md_path.write_text("\n".join(md), encoding="utf-8")

    payload["report_paths"] = {
        "md": str(md_path),
        "json": str(json_path),
        "comparison_csv": str(comp_csv),
        "per_model_csv": str(pm_csv),
    }
    return payload


def run_lag_gbdt_cli(argv: Optional[List[str]] = None) -> Dict[str, Any]:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s - %(message)s")
    p = argparse.ArgumentParser(description="Sub-Pipeline 07: 48h Causal Lag-Enriched GBDT (XGB + LGB)")
    p.add_argument("--dir-data", "--data-dir", dest="dir_data", default=None)
    p.add_argument("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir", dest="dir_output", default=None)
    p.add_argument("--matrix", default=None)
    p.add_argument("--pollutant", default="pm25", choices=["pm25", "pm10"])
    p.add_argument("--providers", default="Air4Thai")
    p.add_argument("--feature-sets", default="pure_satellite,full",
                   help="Comma-separated feature sets: pure_satellite, full, full_ecmwf (default: pure_satellite,full)")
    p.add_argument("--split-date", default="2026-01-01")
    p.add_argument("--tz", default="Asia/Bangkok")
    p.add_argument("--day-start-hour", type=int, default=6)
    p.add_argument("--day-end-hour", type=int, default=18)
    p.add_argument("--cv", type=int, default=3)
    p.add_argument("--seq-len", type=int, default=17)
    p.add_argument("--cadence-hours", type=float, default=3.0)
    p.add_argument("--n-estimators", type=int, default=1200)
    p.add_argument("--lr", type=float, default=0.03)
    p.add_argument("--max-depth", type=int, default=7)
    p.add_argument("--num-leaves", type=int, default=63)
    p.add_argument("--colsample", type=float, default=0.7)
    p.add_argument("--early-stopping", type=int, default=60)
    p.add_argument("--fast", action="store_true", default=False,
                   help="Faster GBDT preset (n_estimators=800, lr=0.045, max_depth=6, num_leaves=48, early_stopping=40)")
    p.add_argument("--tweedie-p", type=float, default=1.3)
    p.add_argument("--include-day-night", action="store_true", default=False)
    p.add_argument("--skip-single-24h", action="store_true", default=False)
    p.add_argument("--n-jobs", type=int, default=-1)
    p.add_argument("--use-gpu", dest="use_gpu", action="store_true", default=None,
                   help="Force CUDA hist for XGBoost (default: auto-detect)")
    p.add_argument("--no-use-gpu", "--no-gpu", dest="use_gpu", action="store_false",
                   help="Disable CUDA and force CPU for XGBoost")
    p.add_argument("--resume", dest="resume", action="store_true", default=True)
    p.add_argument("--no-resume", dest="resume", action="store_false")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--models-root", default=None)
    p.add_argument("--report-dir", default=None)
    p.add_argument("--dry-run", action="store_true", default=False)
    args = p.parse_args(argv)

    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    ensure_directories(seed_reference_data=False)

    matrix_path = resolve_matrix_path(args.pollutant, args.matrix)
    providers = [x.strip() for x in args.providers.split(",") if x.strip()]
    feature_sets = [x.strip() for x in args.feature_sets.split(",") if x.strip()]

    n_estimators = 800 if args.fast and args.n_estimators == 1200 else args.n_estimators
    lr = 0.045 if args.fast and args.lr == 0.03 else args.lr
    max_depth = 6 if args.fast and args.max_depth == 7 else args.max_depth
    num_leaves = 48 if args.fast and args.num_leaves == 63 else args.num_leaves
    early_stopping = 40 if args.fast and args.early_stopping == 60 else args.early_stopping

    return run_lag_gbdt_benchmark(
        matrix_path=matrix_path,
        pollutant=args.pollutant,
        providers=providers,
        feature_sets=feature_sets,
        split_date=args.split_date,
        tz=args.tz,
        day_start_hour=args.day_start_hour,
        day_end_hour=args.day_end_hour,
        cv=args.cv,
        seq_len=args.seq_len,
        cadence_hours=args.cadence_hours,
        n_estimators=n_estimators,
        learning_rate=lr,
        tweedie_p=args.tweedie_p,
        include_day_night=args.include_day_night,
        skip_single_24h=args.skip_single_24h,
        n_jobs=args.n_jobs,
        use_gpu=args.use_gpu,
        xgb_max_depth=max_depth,
        lgb_num_leaves=num_leaves,
        colsample_bytree=args.colsample,
        early_stopping_rounds=early_stopping,
        resume=args.resume,
        seed=args.seed,
        models_root=Path(args.models_root) if args.models_root else None,
        report_dir=Path(args.report_dir) if args.report_dir else None,
        dry_run=args.dry_run,
    )
