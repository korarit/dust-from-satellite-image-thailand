"""
09. Stage-2 Topography-Aware Ground-Station Residual GNN / Cross-Attention Assimilator
(Inductive Log-Space Residual + Non-Crossing Multi-Quantile [P10, P50, P90] + Prior Sink)

Solves two core gaps revealed in live R2 vs Air4Thai vs GISTDA diagnostics:
  1. Low cross-station spatial correlation (Stage-1 pure satellite r~0.28 vs GISTDA r~0.89)
     and mountain-valley decoupling (high-elevation stations overpredicted when valley smoke pools).
  2. High-PM2.5 tail under-prediction and uncalibrated intervals when cloud cover / local trapping occurs.

Design Principles:
  - Stage-1 Anchor (P10, P50, P90): Operates as an additive/multiplicative residual correction
    in log1p space on top of Stage-1 Pure-Satellite / Weather / Hotspot / DEM priors, supporting
    both quantile Stage-1 models (ir_pinball, vsn_tcn_patch, ssm_gru_vsn, st_sat_gnn) and point
    Stage-1 models (ir_hybrid, temporal_ir_net, lag_gbdt) via center-shifted quantile blending.
  - Topography & Wind-Aware Edges: Computes causal upwind alignment, BLH-normalized elevation
    decoupling (|d_elev| / max(blh, 100)), and DEM mountain ridge barrier heights along the path
    between each target location and K active neighbor ground stations.
  - Learnable Prior Sink Token: Softmax attends over [PRIOR_SINK, nbr_1, ..., nbr_K]. When all
    neighbors are far away, behind mountain ridges, missing, or dropped out, attention flows smoothly
    to the Sink Token and predictions safely revert to the Stage-1 Satellite Prior.
  - Strict Zero-Leakage Training & Evaluation:
      * Self-station & co-located stations (< min_excl_km) are always excluded from neighbor slots.
      * Fold K training & validation mask out validation stations from neighbor pools.
      * Causal multi-lag neighbor residuals ([t, t-1h..t-6h]) use full 24h timeline before Day/Night split.
      * Aggressive station/distance dropout during training enforces safe pure-prior fallback.
  - Native Non-Crossing [P10, P50, P90] Quantiles + Post-Hoc CQR + CPU ONNX Export.
"""

from __future__ import annotations

import argparse
import gc
import inspect
import json
import logging
import math
import time
import warnings
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

import numpy as np
import pandas as pd
import pyproj
import torch
import torch.nn as nn
import torch.nn.functional as F
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from torch.utils.data import DataLoader, Dataset

from src.config.paths import (
    GEO_DIR,
    configure_paths,
    ensure_directories,
    get_models_dir,
    get_reports_dir,
)
from src.features.feature_matrix_builder import (
    attach_ecmwf_derived_features,
    resolve_dataset_providers,
)
from src.models.dl.common import (
    DEFAULT_QUANTILES,
    FoldFeatureScaler,
    compute_all_season_tail_weights,
    count_parameters,
    quantile_pinball_loss,
    resolve_amp_dtype,
    resolve_device,
    set_deterministic_seed,
)
from src.models.dl.datasets import get_timestamp_utc_series, resolve_station_series
from src.models.dl.trainer import (
    AUTHORIZED_PROVIDERS,
    _build_optimizer,
    _build_warmup_cosine_scheduler,
    _release_memory,
    _resolve_dataloader_mp_kwargs,
    _safe_torch_load,
    _save_prediction_parquet,
    _shutdown_dataloader,
    assign_day_night_mask,
    compute_full_slice_metrics,
    derive_groups,
    filter_provider,
    make_cv_splits,
    resolve_matrix_path,
)

logger = logging.getLogger(__name__)

# ==============================================================================
# FEATURE SCHEMAS (A1+A2 COMPLIANT: NO CALENDAR/TIME SHORTCUTS)
# ==============================================================================

STAGE2_QUERY_COLS: Tuple[str, ...] = (
    "prior_log_p50",
    "prior_log_p10",
    "prior_log_p90",
    "prior_log_width",
    "prior_asym_ratio",
    "has_stage1_quantiles",
    "cloud_occluded_flag",
    "imputed_flag",
    "cloud_cover_pct",
    "elevation_m",
    "tpi_index",
    "relief_m",
    "slope_deg",
    "dist_coast_km",
    "blh_m",
    "wind_speed_10m",
    "wind_u10",
    "wind_v10",
    "dewpoint_depression",
    "humidity_mean_surround",
    "hotspot_upwind_frp_200km_48h",
)

STAGE2_NBR_COLS: Tuple[str, ...] = (
    "r_lag0",
    "r_lag3h",
    "r_lag6h",
    "r_trend",
    "age_hours_norm",
    "nbr_log_obs",
    "nbr_log_p50",
    "nbr_log_width",
    "nbr_elev_m",
    "nbr_cloud_flag",
)

STAGE2_EDGE_COLS: Tuple[str, ...] = (
    "dx_norm",
    "dy_norm",
    "dist_norm",
    "log_dist_norm",
    "sin_az",
    "cos_az",
    "delta_elev_km",
    "abs_delta_elev_over_blh",
    "ridge_barrier_km",
    "upwind_alignment",
)

DEFAULT_STAGE2_LAG_HOURS: Tuple[float, ...] = (0.0, 3.0, 6.0)
LOG1P_PM_MAX: float = math.log1p(1000.0)
STAGE2_ARCH_VERSION: str = "2.0"


def _np_to_tensor(arr: np.ndarray, dtype: torch.dtype = torch.float32) -> torch.Tensor:
    """Converts NumPy array to PyTorch Tensor cleanly, with Python-list fallback if NumPy ABI mismatches locally."""
    try:
        t = torch.from_numpy(np.ascontiguousarray(arr))
        return t.to(dtype=dtype) if t.dtype != dtype else t
    except RuntimeError:
        return torch.tensor(arr.tolist(), dtype=dtype)


def _tensor_to_np(t: torch.Tensor) -> np.ndarray:
    """Fast zero-copy Tensor -> float32 NumPy conversion with `.tolist()` fallback on local NumPy ABI mismatch."""
    t_cpu = t.float().detach().cpu()
    try:
        return np.asarray(t_cpu.numpy(), dtype=np.float32)
    except RuntimeError:
        return np.asarray(t_cpu.tolist(), dtype=np.float32)


def _finite_sample_conformal_q(scores: np.ndarray, level: float) -> float:
    vals = np.sort(np.asarray(scores, dtype=np.float64))
    n = len(vals)
    if n == 0:
        return 0.0
    rank = min(n, max(1, int(math.ceil((n + 1) * level))))
    return float(vals[rank - 1])


def fit_cqr_margins_stage2(
    y_true: np.ndarray,
    p10: np.ndarray,
    p90: np.ndarray,
    target_coverage: float = 0.80,
    mode: str = "asymmetric",
) -> Tuple[float, float]:
    """Fits finite-sample CQR margins `(c_low, c_high)` so `[max(0, p10 - c_low), p90 + c_high]` meets coverage."""
    yt = np.asarray(y_true, dtype=np.float64)
    q_lo = np.asarray(p10, dtype=np.float64)
    q_hi = np.asarray(p90, dtype=np.float64)
    valid = np.isfinite(yt) & np.isfinite(q_lo) & np.isfinite(q_hi)
    yt, q_lo, q_hi = yt[valid], q_lo[valid], q_hi[valid]
    if len(yt) == 0:
        return 0.0, 0.0
    alpha = 1.0 - float(target_coverage)
    if mode.strip().lower() == "symmetric":
        scores = np.maximum(q_lo - yt, yt - q_hi)
        c = _finite_sample_conformal_q(scores, 1.0 - alpha)
        return round(c, 4), round(c, 4)
    half_alpha = alpha / 2.0
    c_low = _finite_sample_conformal_q(q_lo - yt, 1.0 - half_alpha)
    c_high = _finite_sample_conformal_q(yt - q_hi, 1.0 - half_alpha)
    return round(c_low, 4), round(c_high, 4)


def apply_cqr_margins_stage2(
    p10: np.ndarray,
    p50: np.ndarray,
    p90: np.ndarray,
    c_low: float,
    c_high: float,
    clip_min: float = 0.0,
    clip_max: float = 1000.0,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Applies asymmetric CQR margins while preserving strict non-crossing `0 <= p10 <= p50 <= p90`."""
    mid = np.clip(np.asarray(p50, dtype=np.float32), clip_min, clip_max)
    lo = np.minimum(np.clip(np.asarray(p10, dtype=np.float32) - float(c_low), clip_min, clip_max), mid)
    hi = np.maximum(np.clip(np.asarray(p90, dtype=np.float32) + float(c_high), clip_min, clip_max), mid)
    return lo.astype(np.float32), mid.astype(np.float32), hi.astype(np.float32)


def evaluate_quantile_metrics(
    y_true: np.ndarray,
    p10: np.ndarray,
    p50: np.ndarray,
    p90: np.ndarray,
) -> Dict[str, float]:
    """Computes empirical 80% PI coverage, mean width, and joint multi-quantile pinball loss."""
    yt = np.asarray(y_true, dtype=np.float64)
    lo = np.asarray(p10, dtype=np.float64)
    mid = np.asarray(p50, dtype=np.float64)
    hi = np.asarray(p90, dtype=np.float64)
    valid = np.isfinite(yt) & np.isfinite(lo) & np.isfinite(mid) & np.isfinite(hi)
    yt, lo, mid, hi = yt[valid], lo[valid], mid[valid], hi[valid]
    if len(yt) == 0:
        return {"coverage_pct": float("nan"), "mean_width": float("nan"), "pinball": float("nan")}
    cov = float(np.mean((yt >= lo) & (yt <= hi)) * 100.0)
    width = float(np.mean(np.maximum(hi - lo, 0.0)))
    pb = []
    for q_val, q_pred in ((0.10, lo), (0.50, mid), (0.90, hi)):
        diff = yt - q_pred
        pb.append(np.maximum(q_val * diff, (q_val - 1.0) * diff))
    return {
        "coverage_pct": round(cov, 2),
        "mean_width": round(width, 3),
        "pinball": round(float(np.mean(pb)), 4),
    }


# ==============================================================================
# STAGE-1 PRIOR DISCOVERY & CENTER-SHIFTED QUANTILE BLENDING
# ==============================================================================

def parse_stage1_models_arg(spec_str: str) -> Tuple[bool, List[Tuple[str, Optional[float]]]]:
    """
    Parses `--stage1-models`:
      - 'auto' -> auto-discover all available Stage-1 models under models/{dl_v2,day_night_dl}
      - 'ir_pinball:0.3,ir_hybrid:0.25,temporal_ir_net:0.15,st_sat_gnn:0.3' -> explicit models & weights
      - 'vsn_tcn_patch,ssm_gru_vsn,st_sat_gnn' -> explicit models, weights fit/equal
    """
    raw = (spec_str or "auto").strip()
    if raw.lower() == "auto":
        return True, []
    items: List[Tuple[str, Optional[float]]] = []
    for tok in raw.split(","):
        t = tok.strip()
        if not t:
            continue
        if ":" in t:
            name, w_str = t.split(":", 1)
            items.append((name.strip().lower(), float(w_str.strip())))
        else:
            items.append((t.lower(), None))
    if not items:
        return True, []
    return False, items


def _normalize_pred_df(df: pd.DataFrame) -> pd.DataFrame:
    out = pd.DataFrame()
    ts_col = "timestamp_utc" if "timestamp_utc" in df.columns else ("timestamp" if "timestamp" in df.columns else None)
    if ts_col is None or "station_code" not in df.columns:
        raise ValueError(f"Prediction parquet missing station_code/timestamp columns: {df.columns.tolist()}")
    out["_sid_key"] = df["station_code"].astype(str)
    out["_ts_key"] = pd.to_datetime(df[ts_col], utc=True)
    if "y_true" in df.columns:
        out["y_true"] = pd.to_numeric(df["y_true"], errors="coerce").to_numpy(dtype=np.float32)
    p50_col = "pred_p50" if "pred_p50" in df.columns else ("y_pred" if "y_pred" in df.columns else None)
    if p50_col is None:
        raise ValueError(f"Prediction parquet missing pred_p50 / y_pred: {df.columns.tolist()}")
    out["pred_p50"] = np.maximum(pd.to_numeric(df[p50_col], errors="coerce").to_numpy(dtype=np.float32), 0.0)
    if "pred_p10" in df.columns and "pred_p90" in df.columns:
        out["pred_p10"] = np.maximum(pd.to_numeric(df["pred_p10"], errors="coerce").to_numpy(dtype=np.float32), 0.0)
        out["pred_p90"] = np.maximum(pd.to_numeric(df["pred_p90"], errors="coerce").to_numpy(dtype=np.float32), 0.0)
    return out.drop_duplicates(subset=["_sid_key", "_ts_key"]).reset_index(drop=True)


def _find_model_regime_parquets(
    pipe_dir: Path,
    feature_set: str,
    provider: str,
    regime: str,
    pollutant: str,
) -> Optional[Tuple[List[Path], List[Path]]]:
    """
    Finds Stage-1 `(oof_paths, oot_paths)` for a pipeline directory matching (feature_set, provider, regime, pollutant).
    Prioritizes exact `exp_2km_<fs>_<prov>_<regime>_<pol>/{oof,oot}_preds.parquet` (which preserve `pred_p10`/`pred_p90`),
    stitching day+night automatically when `regime == 'single24h'` and Stage-1 was trained Day/Night only.
    """
    if not pipe_dir.exists() or not pipe_dir.is_dir():
        return None
    fs_l = feature_set.lower()
    prov_l = provider.lower()
    pol_l = pollutant.lower()
    reg_l = regime.lower()

    def _find_exact_exp(r_tok: str) -> Optional[Tuple[Path, Path]]:
        target = f"exp_2km_{fs_l}_{prov_l}_{r_tok}_{pol_l}"
        for d in sorted(pipe_dir.iterdir()):
            if not d.is_dir():
                continue
            name_l = d.name.lower()
            matched = name_l == target or (
                d.name.startswith("exp_")
                and f"_{fs_l}_" in name_l
                and f"_{prov_l}_" in name_l
                and f"_{r_tok}_" in name_l
                and name_l.endswith(f"_{pol_l}")
            )
            if matched:
                oof_p = d / "oof_preds.parquet"
                oot_p = d / "oot_preds.parquet"
                if oof_p.exists():
                    return oof_p, oot_p
        return None

    exact = _find_exact_exp(reg_l)
    if exact is not None:
        oof_list = [exact[0]]
        oot_list = [exact[1]] if exact[1].exists() else []
        return oof_list, oot_list

    # Cross-regime fallback: single24h <- day + night, or day/night <- single24h
    if reg_l == "single24h":
        d_pair = _find_exact_exp("day")
        n_pair = _find_exact_exp("night")
        if d_pair is not None and n_pair is not None:
            oofs = [d_pair[0], n_pair[0]]
            oots = [p for p in (d_pair[1], n_pair[1]) if p.exists()]
            return oofs, oots
    else:
        s_pair = _find_exact_exp("single24h")
        if s_pair is not None:
            oofs = [s_pair[0]]
            oots = [s_pair[1]] if s_pair[1].exists() else []
            return oofs, oots

    # Last fallback: stitched_day_night_* parquets (note: may lack pred_p10/pred_p90)
    st_oof = pipe_dir / f"stitched_day_night_oof_{fs_l}_{prov_l}_{pol_l}.parquet"
    if st_oof.exists():
        st_oot = pipe_dir / f"stitched_day_night_oot_{fs_l}_{prov_l}_{pol_l}.parquet"
        return [st_oof], ([st_oot] if st_oot.exists() else [])
    return None


def _fit_simplex_mae_weights(P: np.ndarray, y: np.ndarray, reg_lambda: float = 0.15) -> np.ndarray:
    k = P.shape[1]
    if k == 1:
        return np.ones(1, dtype=np.float64)
    w0 = np.full(k, 1.0 / k, dtype=np.float64)

    def _obj(w: np.ndarray) -> float:
        pred = P @ w
        mae = float(np.mean(np.abs(y - pred)))
        pen = float(reg_lambda) * float(np.sum((w - w0) ** 2))
        return mae + pen

    res = minimize(
        _obj,
        w0,
        method="SLSQP",
        bounds=[(0.0, 1.0)] * k,
        constraints={"type": "eq", "fun": lambda w: float(np.sum(w) - 1.0)},
        options={"maxiter": 200, "ftol": 1e-6},
    )
    if res.success and np.all(np.isfinite(res.x)):
        w = np.maximum(res.x, 0.0)
        s = float(w.sum())
        if s > 1e-9:
            return w / s
    return w0


def blend_center_shifted_quantiles_np(
    per_model: Dict[str, Dict[str, np.ndarray]],
    weights: Dict[str, float],
    clip_min: float = 0.0,
    clip_max: float = 1000.0,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, bool]:
    """
    Blends Stage-1 `[p10, p50, p90]` predictions using center-shifted quantile averaging:
      - `p50` is the weighted average over all active models.
      - `p10 = p50 - sum(q_w_k * max(p50_k - p10_k, 0))` over models that provide quantiles.
      - `p90 = p50 + sum(q_w_k * max(p90_k - p50_k, 0))` over models that provide quantiles.
    If no Stage-1 model provides `p10/p90`, synthesizes a neutral fallback band `+- (0.25*p50 + 3.0)` and
    returns `has_quantiles=False` so Stage-2 learns interval calibration cleanly from Pinball loss.
    """
    keys = [k for k in per_model if "p50" in per_model[k]]
    if not keys:
        raise ValueError("No Stage-1 model contains valid 'p50' predictions.")
    w_sum = sum(max(float(weights.get(k, 1.0)), 0.0) for k in keys) or float(len(keys))
    norm_w = {k: max(float(weights.get(k, 1.0)), 0.0) / w_sum for k in keys}

    p50_blend = np.zeros_like(per_model[keys[0]]["p50"], dtype=np.float64)
    for k in keys:
        p50_blend += norm_w[k] * np.asarray(per_model[k]["p50"], dtype=np.float64)
    p50_blend = np.clip(p50_blend, clip_min, clip_max)

    q_keys = [k for k in keys if "p10" in per_model[k] and "p90" in per_model[k]]
    if not q_keys:
        spread = 0.25 * p50_blend + 3.0
        p10_fb = np.clip(p50_blend - spread, clip_min, p50_blend)
        p90_fb = np.clip(p50_blend + spread, p50_blend, clip_max)
        return p10_fb.astype(np.float32), p50_blend.astype(np.float32), p90_fb.astype(np.float32), False

    qw_sum = sum(norm_w[k] for k in q_keys) or float(len(q_keys))
    q_norm_w = {k: norm_w[k] / qw_sum for k in q_keys}
    low_off = np.zeros_like(p50_blend, dtype=np.float64)
    high_off = np.zeros_like(p50_blend, dtype=np.float64)
    for k in q_keys:
        m = per_model[k]
        mid_k = np.asarray(m["p50"], dtype=np.float64)
        lo_k = np.asarray(m["p10"], dtype=np.float64)
        hi_k = np.asarray(m["p90"], dtype=np.float64)
        low_off += q_norm_w[k] * np.maximum(mid_k - lo_k, 0.0)
        high_off += q_norm_w[k] * np.maximum(hi_k - mid_k, 0.0)

    p10_b = np.clip(p50_blend - low_off, clip_min, p50_blend)
    p90_b = np.clip(p50_blend + high_off, p50_blend, clip_max)
    return p10_b.astype(np.float32), p50_blend.astype(np.float32), p90_b.astype(np.float32), True


def load_stage1_priors_for_regime(
    output_root: Path,
    pollutant: str,
    feature_set: str,
    provider: str,
    regime: str,
    stage1_models_spec: str = "auto",
    stage1_blend: str = "reg_mae",
    explicit_oof: Optional[Path] = None,
    explicit_oot: Optional[Path] = None,
) -> Tuple[pd.DataFrame, pd.DataFrame, Dict[str, Any]]:
    """
    Loads & blends Stage-1 OOF + OOT predictions (including `pred_p10`, `pred_p50`, `pred_p90`)
    aligned on `(_sid_key, _ts_key)`.
    """
    pol = pollutant.lower()
    if explicit_oof is not None:
        oof_df = _normalize_pred_df(pd.read_parquet(explicit_oof))
        oot_df = _normalize_pred_df(pd.read_parquet(explicit_oot)) if explicit_oot and explicit_oot.exists() else pd.DataFrame()
        has_q = "pred_p10" in oof_df.columns and "pred_p90" in oof_df.columns
        p10_tr, p50_tr, p90_tr, has_q = blend_center_shifted_quantiles_np(
            {"explicit": {c.replace("pred_", ""): oof_df[c].to_numpy() for c in oof_df.columns if c.startswith("pred_")}},
            {"explicit": 1.0},
        )
        oof_out = pd.DataFrame({
            "_sid_key": oof_df["_sid_key"],
            "_ts_key": oof_df["_ts_key"],
            "prior_p10": p10_tr,
            "prior_p50": p50_tr,
            "prior_p90": p90_tr,
            "has_stage1_quantiles": np.full(len(oof_df), 1.0 if has_q else 0.0, dtype=np.float32),
        })
        if not oot_df.empty:
            p10_te, p50_te, p90_te, _ = blend_center_shifted_quantiles_np(
                {"explicit": {c.replace("pred_", ""): oot_df[c].to_numpy() for c in oot_df.columns if c.startswith("pred_")}},
                {"explicit": 1.0},
            )
            oot_out = pd.DataFrame({
                "_sid_key": oot_df["_sid_key"],
                "_ts_key": oot_df["_ts_key"],
                "prior_p10": p10_te,
                "prior_p50": p50_te,
                "prior_p90": p90_te,
                "has_stage1_quantiles": np.full(len(oot_df), 1.0 if has_q else 0.0, dtype=np.float32),
            })
        else:
            oot_out = pd.DataFrame(columns=oof_out.columns)
        return oof_out, oot_out, {"models": {"explicit": 1.0}, "has_stage1_quantiles": has_q, "blend_mode": "explicit"}

    is_auto, requested = parse_stage1_models_arg(stage1_models_spec)
    models_base = output_root / pol / "models"
    candidate_roots = [models_base / "dl_v2", models_base / "day_night_dl"]

    discovered_dirs: Dict[str, Path] = {}
    for suite_root in candidate_roots:
        if not suite_root.exists():
            continue
        for pipe_dir in sorted(suite_root.iterdir()):
            if not pipe_dir.is_dir():
                continue
            k_l = pipe_dir.name.lower()
            if k_l == "stage2_assimilator":
                continue
            if k_l not in discovered_dirs:
                discovered_dirs[k_l] = pipe_dir

    requested_weights: Dict[str, Optional[float]] = {}
    if is_auto:
        selected_keys = sorted(discovered_dirs.keys())
        requested_weights = {k: None for k in selected_keys}
    else:
        selected_keys = []
        for k_l, w_val in requested:
            if k_l in discovered_dirs:
                selected_keys.append(k_l)
                requested_weights[k_l] = w_val
            else:
                logger.warning("Requested Stage-1 model '%s' not found under %s; skipping.", k_l, models_base)

    oof_frames: Dict[str, pd.DataFrame] = {}
    oot_frames: Dict[str, pd.DataFrame] = {}
    for k_l in selected_keys:
        found = _find_model_regime_parquets(discovered_dirs[k_l], feature_set, provider, regime, pol)
        if found is None:
            continue
        oof_paths, oot_paths = found
        oof_df = pd.concat([_normalize_pred_df(pd.read_parquet(p)) for p in oof_paths], ignore_index=True)
        oof_df = oof_df.drop_duplicates(subset=["_sid_key", "_ts_key"]).reset_index(drop=True)
        oof_frames[k_l] = oof_df
        if oot_paths:
            oot_df = pd.concat([_normalize_pred_df(pd.read_parquet(p)) for p in oot_paths], ignore_index=True)
            oot_df = oot_df.drop_duplicates(subset=["_sid_key", "_ts_key"]).reset_index(drop=True)
            oot_frames[k_l] = oot_df

    if not oof_frames:
        raise FileNotFoundError(
            f"No Stage-1 OOF prediction parquets found for feature_set='{feature_set}', provider='{provider}', "
            f"regime='{regime}', pollutant='{pol}' under {models_base}. "
            "Train Stage-1 first or pass --stage1-oof / --stage1-oot explicitly."
        )

    def _align_frames(frames: Dict[str, pd.DataFrame]) -> Tuple[pd.DataFrame, Dict[str, Dict[str, np.ndarray]]]:
        names = sorted(frames.keys())
        base = frames[names[0]][["_sid_key", "_ts_key"]].copy()
        if "y_true" in frames[names[0]].columns:
            base["y_true"] = frames[names[0]]["y_true"].values
        for name in names:
            sub = frames[name]
            cols = ["_sid_key", "_ts_key", "pred_p50"]
            if "pred_p10" in sub.columns and "pred_p90" in sub.columns:
                cols.extend(["pred_p10", "pred_p90"])
            ren = {c: f"{name}__{c}" for c in cols if c not in ("_sid_key", "_ts_key")}
            base = base.merge(sub[cols].rename(columns=ren), on=["_sid_key", "_ts_key"], how="inner")
        base = base.sort_values(["_ts_key", "_sid_key"]).reset_index(drop=True)
        per_m: Dict[str, Dict[str, np.ndarray]] = {}
        for name in names:
            d: Dict[str, np.ndarray] = {"p50": base[f"{name}__pred_p50"].to_numpy(dtype=np.float32)}
            if f"{name}__pred_p10" in base.columns and f"{name}__pred_p90" in base.columns:
                d["p10"] = base[f"{name}__pred_p10"].to_numpy(dtype=np.float32)
                d["p90"] = base[f"{name}__pred_p90"].to_numpy(dtype=np.float32)
            per_m[name] = d
        return base, per_m

    oof_base, oof_per_m = _align_frames(oof_frames)
    active_names = sorted(oof_per_m.keys())

    # Determine Stage-1 blend weights
    if all(requested_weights.get(k) is not None for k in active_names):
        w_dict = {k: float(requested_weights[k]) for k in active_names}
        w_tot = sum(max(v, 0.0) for v in w_dict.values()) or 1.0
        w_dict = {k: round(max(v, 0.0) / w_tot, 4) for k, v in w_dict.items()}
        blend_mode = "explicit"
    elif stage1_blend.lower() == "reg_mae" and "y_true" in oof_base.columns and len(active_names) >= 2:
        P_oof = np.column_stack([oof_per_m[k]["p50"] for k in active_names]).astype(np.float64)
        y_oof = oof_base["y_true"].to_numpy(dtype=np.float64)
        valid = np.isfinite(y_oof) & np.all(np.isfinite(P_oof), axis=1)
        if int(valid.sum()) >= 20:
            w_arr = _fit_simplex_mae_weights(P_oof[valid], y_oof[valid], reg_lambda=0.15)
            w_dict = {k: round(float(w_arr[i]), 4) for i, k in enumerate(active_names)}
            blend_mode = "oof_reg_mae"
        else:
            w_dict = {k: round(1.0 / len(active_names), 4) for k in active_names}
            blend_mode = "equal"
    else:
        w_dict = {k: round(1.0 / len(active_names), 4) for k in active_names}
        blend_mode = "equal"

    p10_tr, p50_tr, p90_tr, has_q = blend_center_shifted_quantiles_np(oof_per_m, w_dict)
    oof_out = pd.DataFrame({
        "_sid_key": oof_base["_sid_key"],
        "_ts_key": oof_base["_ts_key"],
        "prior_p10": p10_tr,
        "prior_p50": p50_tr,
        "prior_p90": p90_tr,
        "has_stage1_quantiles": np.full(len(oof_base), 1.0 if has_q else 0.0, dtype=np.float32),
    })

    oot_out = pd.DataFrame(columns=oof_out.columns)
    oot_avail = [k for k in active_names if k in oot_frames and not oot_frames[k].empty]
    if oot_avail:
        if len(oot_avail) < len(active_names):
            missing_oot = [k for k in active_names if k not in oot_avail]
            logger.warning(
                "Stage-1 OOT predictions missing for %s; aligning OOT over available models %s (renormalized weights).",
                missing_oot, oot_avail,
            )
        oot_base, oot_per_m = _align_frames({k: oot_frames[k] for k in oot_avail})
        if not oot_base.empty:
            oot_w = {k: w_dict[k] for k in oot_avail}
            p10_te, p50_te, p90_te, _ = blend_center_shifted_quantiles_np(oot_per_m, oot_w)
            oot_out = pd.DataFrame({
                "_sid_key": oot_base["_sid_key"],
                "_ts_key": oot_base["_ts_key"],
                "prior_p10": p10_te,
                "prior_p50": p50_te,
                "prior_p90": p90_te,
                "has_stage1_quantiles": np.full(len(oot_base), 1.0 if has_q else 0.0, dtype=np.float32),
            })

    meta = {
        "models": w_dict,
        "blend_mode": blend_mode,
        "has_stage1_quantiles": bool(has_q),
        "quantile_models": [k for k in active_names if "p10" in oof_per_m[k] and "p90" in oof_per_m[k]],
        "n_oof": int(len(oof_out)),
        "n_oot": int(len(oot_out)),
    }
    return oof_out, oot_out, meta


# ==============================================================================
# TOPOGRAPHY & DEM RIDGE BARRIER PHYSICS ENGINE
# ==============================================================================

def _extract_xy_km(df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
    if "utm_x" in df.columns and "utm_y" in df.columns:
        ux = pd.to_numeric(df["utm_x"], errors="coerce").to_numpy(dtype=np.float64)
        uy = pd.to_numeric(df["utm_y"], errors="coerce").to_numpy(dtype=np.float64)
        if np.isfinite(ux).mean() > 0.95 and np.isfinite(uy).mean() > 0.95:
            return ux / 1000.0, uy / 1000.0
    lat_col = "lat" if "lat" in df.columns else ("centroid_lat" if "centroid_lat" in df.columns else "latitude")
    lon_col = "lon" if "lon" in df.columns else ("centroid_lon" if "centroid_lon" in df.columns else "longitude")
    to_utm = pyproj.Transformer.from_crs("EPSG:4326", "EPSG:32647", always_xy=True)
    ux, uy = to_utm.transform(
        pd.to_numeric(df[lon_col], errors="coerce").to_numpy(dtype=np.float64),
        pd.to_numeric(df[lat_col], errors="coerce").to_numpy(dtype=np.float64),
    )
    return np.asarray(ux, dtype=np.float64) / 1000.0, np.asarray(uy, dtype=np.float64) / 1000.0


def compute_ridge_barriers_for_pairs(
    src_xy_km: np.ndarray,
    src_elev_m: np.ndarray,
    dst_xy_km: np.ndarray,
    dst_elev_m: np.ndarray,
    master_grid_df: Optional[pd.DataFrame],
    n_samples: int = 16,
) -> np.ndarray:
    """
    Computes terrain ridge barrier prominence (meters) along the straight line between
    each target point `src[i]` and neighbor station `dst[i]`:
        h_barrier = max(0, max_{p along path} DEM(p) - max(elev_src, elev_dst))
    Returns array of shape `(N_pairs,)` float32 in meters.
    """
    n_pairs = len(src_xy_km)
    if n_pairs == 0 or master_grid_df is None or master_grid_df.empty:
        return np.zeros(n_pairs, dtype=np.float32)
    if "elevation_m" not in master_grid_df.columns:
        return np.zeros(n_pairs, dtype=np.float32)

    gx_km, gy_km = _extract_xy_km(master_grid_df)
    g_elev = pd.to_numeric(master_grid_df["elevation_m"], errors="coerce").fillna(0.0).to_numpy(dtype=np.float64)
    grid_coords = np.column_stack([gx_km, gy_km])
    tree = cKDTree(grid_coords)

    # Sample interior points t in (0, 1) along segment src -> dst
    alphas = np.linspace(0.0, 1.0, int(n_samples) + 2, dtype=np.float64)[1:-1]  # (S,)
    # Expand (N_pairs, S, 2)
    px = src_xy_km[:, None, 0] + alphas[None, :] * (dst_xy_km[:, None, 0] - src_xy_km[:, None, 0])
    py = src_xy_km[:, None, 1] + alphas[None, :] * (dst_xy_km[:, None, 1] - src_xy_km[:, None, 1])
    pts = np.column_stack([px.ravel(), py.ravel()])

    _, nn_idx = tree.query(pts, k=1)
    path_elev = g_elev[nn_idx].reshape(n_pairs, len(alphas))
    max_path_elev = np.max(path_elev, axis=1)
    endpoint_max = np.maximum(np.asarray(src_elev_m, dtype=np.float64), np.asarray(dst_elev_m, dtype=np.float64))
    barrier = np.maximum(0.0, max_path_elev - endpoint_max)
    return barrier.astype(np.float32)


def _load_master_grid(master_grid_path: Optional[Path]) -> Optional[pd.DataFrame]:
    candidates: List[Path] = []
    if master_grid_path is not None:
        candidates.append(Path(master_grid_path))
    candidates.extend([
        GEO_DIR / "thailand_2km_master_grid.parquet",
        Path(__file__).resolve().parent.parent.parent.parent / "data" / "geo" / "thailand_2km_master_grid.parquet",
    ])
    for c in candidates:
        if c.exists() and c.stat().st_size > 0:
            try:
                avail = None
                try:
                    import pyarrow.parquet as pq
                    avail = set(pq.ParquetFile(c).schema_arrow.names)
                except Exception:
                    pass
                wanted = ["grid_id", "utm_x", "utm_y", "centroid_lat", "centroid_lon", "elevation_m"]
                cols = [col for col in wanted if avail is None or col in avail]
                return pd.read_parquet(c, columns=cols if cols else None)
            except Exception as exc:
                logger.warning("Could not read master grid %s (%s); barrier heights will default to 0.", c, exc)
    return None


# ==============================================================================
# ZERO-LEAKAGE STAGE-2 SPATIAL & CAUSAL RESIDUAL INDEX
# ==============================================================================

def _safe_col(df: pd.DataFrame, col: str, default: float = 0.0) -> np.ndarray:
    if col in df.columns:
        arr = pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=np.float32)
        return np.where(np.isfinite(arr), arr, np.float32(default)).astype(np.float32)
    return np.full(len(df), np.float32(default), dtype=np.float32)


@dataclass
class Stage2SpatialGraphIndex:
    """
    Precomputed full-24h station timeline & candidate K_pool spatial neighbor lookup table.

    Every sample row (sorted by `(station, timestamp)`) stores ONLY scalar indices/arrays;
    zero multi-GB materialization and fold-aware neighbor filtering in `__getitem__`.
    """

    query_raw: np.ndarray           # (N, C_q) raw query features
    prior_q_raw: np.ndarray         # (N, 3) raw [prior_p10, prior_p50, prior_p90] ug/m3
    targets: np.ndarray             # (N,) observed PM2.5 / PM10
    obs_log_res: np.ndarray         # (N,) log1p(obs) - log1p(prior_p50) (NaN where obs or prior missing)
    obs_log_val: np.ndarray         # (N,) log1p(obs)
    cloud_flags: np.ndarray         # (N,) cloud_occluded_flag
    blh_vals: np.ndarray            # (N,) blh_m
    u10_vals: np.ndarray            # (N,) wind_u10
    v10_vals: np.ndarray            # (N,) wind_v10
    row_station_idx: np.ndarray     # (N,) int32 station index in 0..N_stn-1
    orig_indices: np.ndarray        # (N,) int64 mapping sorted pos -> input df pos
    inv_order: np.ndarray           # (N,) int64 mapping input df pos -> sorted pos

    # Candidate spatial pool per station (N_stn, K_pool)
    stn_codes: List[str]
    stn_elev: np.ndarray            # (N_stn,) float32
    stn_nbr_ids: np.ndarray         # (N_stn, K_pool) int32 (-1 if none)
    stn_edge_base: np.ndarray       # (N_stn, K_pool, 8) [dx_norm, dy_norm, dist_norm, log_dist_norm, sin_az, cos_az, delta_elev_km, ridge_barrier_km]
    stn_dist_km: np.ndarray         # (N_stn, K_pool) float32
    stn_nbr_valid: np.ndarray       # (N_stn, K_pool) float32

    # Causal temporal lookup into candidate station slots (N, K_pool, L) where L=[0h, 1h, 3h, 6h]
    nbr_row_idx: np.ndarray         # (N, K_pool, L) int32 (-1 if missing)
    nbr_age_hours: np.ndarray       # (N, K_pool) float32 age of latest valid residual (0..max_lag_hours)
    nbr_latest_idx: np.ndarray      # (N, K_pool) int32 row index of latest valid observation <= t

    k_select: int
    k_pool: int
    max_dist_km: float
    min_excl_km: float
    max_lag_hours: float

    @classmethod
    def build(
        cls,
        df: pd.DataFrame,
        target_col: str,
        master_grid_df: Optional[pd.DataFrame] = None,
        k_select: int = 10,
        k_pool: int = 24,
        min_excl_km: float = 3.0,
        max_dist_km: float = 200.0,
        max_lag_hours: float = 6.0,
        lag_hours: Sequence[float] = DEFAULT_STAGE2_LAG_HOURS,
    ) -> "Stage2SpatialGraphIndex":
        n = len(df)
        kp = max(int(k_pool), int(k_select))
        lags = [float(h) for h in lag_hours]
        n_lags = len(lags)

        if n == 0:
            return cls(
                query_raw=np.zeros((0, len(STAGE2_QUERY_COLS)), dtype=np.float32),
                prior_q_raw=np.zeros((0, 3), dtype=np.float32),
                targets=np.zeros((0,), dtype=np.float32),
                obs_log_res=np.zeros((0,), dtype=np.float32),
                obs_log_val=np.zeros((0,), dtype=np.float32),
                cloud_flags=np.zeros((0,), dtype=np.float32),
                blh_vals=np.zeros((0,), dtype=np.float32),
                u10_vals=np.zeros((0,), dtype=np.float32),
                v10_vals=np.zeros((0,), dtype=np.float32),
                row_station_idx=np.zeros((0,), dtype=np.int32),
                orig_indices=np.zeros((0,), dtype=np.int64),
                inv_order=np.zeros((0,), dtype=np.int64),
                stn_codes=[],
                stn_elev=np.zeros((0,), dtype=np.float32),
                stn_nbr_ids=np.zeros((0, kp), dtype=np.int32),
                stn_edge_base=np.zeros((0, kp, 8), dtype=np.float32),
                stn_dist_km=np.zeros((0, kp), dtype=np.float32),
                stn_nbr_valid=np.zeros((0, kp), dtype=np.float32),
                nbr_row_idx=np.zeros((0, kp, n_lags), dtype=np.int32),
                nbr_age_hours=np.zeros((0, kp), dtype=np.float32),
                nbr_latest_idx=np.zeros((0, kp), dtype=np.int32),
                k_select=int(k_select),
                k_pool=kp,
                max_dist_km=float(max_dist_km),
                min_excl_km=float(min_excl_km),
                max_lag_hours=float(max_lag_hours),
            )

        ts_utc = get_timestamp_utc_series(df)
        # Resolution-safe conversion to Unix epoch seconds (handles ns, us, ms, s cleanly across pandas/pyarrow)
        ts_sec = ((ts_utc - pd.Timestamp("1970-01-01", tz="UTC")) // pd.Timedelta(seconds=1)).to_numpy(dtype=np.int64)
        stations = resolve_station_series(df).to_numpy()
        order = np.lexsort((ts_sec, stations)).astype(np.int64)
        inv_order = np.empty(n, dtype=np.int64)
        inv_order[order] = np.arange(n, dtype=np.int64)

        s_stations = stations[order]
        s_ts = ts_sec[order]
        x_km, y_km = _extract_xy_km(df)
        x_km = x_km[order]
        y_km = y_km[order]

        prior_p10 = np.clip(_safe_col(df, "prior_p10", 0.0)[order], 0.0, 1000.0)
        prior_p50 = np.clip(_safe_col(df, "prior_p50", 0.0)[order], 0.0, 1000.0)
        prior_p90 = np.maximum(np.clip(_safe_col(df, "prior_p90", 0.0)[order], 0.0, 1000.0), prior_p50)
        prior_p10 = np.minimum(prior_p10, prior_p50)
        prior_q_raw = np.column_stack([prior_p10, prior_p50, prior_p90]).astype(np.float32)

        l10 = np.log1p(prior_p10)
        l50 = np.log1p(prior_p50)
        l90 = np.log1p(prior_p90)
        lwidth = np.maximum(l90 - l10, 0.0).astype(np.float32)
        lasym = ((l90 - l50) / (lwidth + 0.05)).astype(np.float32)

        has_q = _safe_col(df, "has_stage1_quantiles", 0.0)[order]
        cloud_flag = _safe_col(df, "cloud_occluded_flag", 0.0)[order]
        imp_flag = _safe_col(df, "imputed_flag", 0.0)[order]
        cloud_pct = _safe_col(df, "cloud_cover_pct", 0.0)[order]
        elev = _safe_col(df, "elevation_m", 0.0)[order]
        tpi = _safe_col(df, "tpi_index", 0.0)[order]
        relief = _safe_col(df, "relief_m", 0.0)[order]
        slope = _safe_col(df, "slope_deg", 0.0)[order]
        coast = _safe_col(df, "dist_coast_km", 0.0)[order]
        blh = np.maximum(_safe_col(df, "blh_m", 500.0)[order], 50.0)
        wspd = _safe_col(df, "wind_speed_10m", 0.0)[order]
        u10 = _safe_col(df, "wind_u10", 0.0)[order]
        v10 = _safe_col(df, "wind_v10", 0.0)[order]
        dep = _safe_col(df, "dewpoint_depression", 5.0)[order]
        rh_surr = _safe_col(df, "humidity_mean_surround", 70.0)[order]
        hotspot = _safe_col(df, "hotspot_upwind_frp_200km_48h", 0.0)[order]

        query_raw = np.column_stack([
            l50, l10, l90, lwidth, lasym,
            has_q, cloud_flag, imp_flag, cloud_pct,
            elev, tpi, relief, slope, coast,
            blh, wspd, u10, v10, dep, rh_surr, hotspot,
        ]).astype(np.float32)

        if target_col in df.columns:
            targets = pd.to_numeric(df[target_col], errors="coerce").to_numpy(dtype=np.float32)[order]
        else:
            targets = np.full(n, np.nan, dtype=np.float32)

        valid_obs = np.isfinite(targets) & (targets >= 0.0) & np.isfinite(prior_p50)
        obs_log_val = np.where(valid_obs, np.log1p(np.clip(targets, 0.0, 1000.0)), np.nan).astype(np.float32)
        obs_log_res = np.where(valid_obs, obs_log_val - l50, np.nan).astype(np.float32)

        # Group contiguous station slices
        if n > 1:
            change_pts = np.flatnonzero(s_stations[1:] != s_stations[:-1]) + 1
            starts = np.concatenate(([0], change_pts))
            ends = np.concatenate((change_pts, [n]))
        else:
            starts = np.array([0], dtype=np.int64)
            ends = np.array([1], dtype=np.int64)

        n_stn = len(starts)
        row_station_idx = np.empty(n, dtype=np.int32)
        stn_codes: List[str] = []
        stn_xy = np.zeros((n_stn, 2), dtype=np.float64)
        stn_elev = np.zeros(n_stn, dtype=np.float32)
        for s_i, (s, e) in enumerate(zip(starts, ends)):
            row_station_idx[s:e] = s_i
            stn_codes.append(str(s_stations[s]))
            stn_xy[s_i, 0] = float(np.nanmedian(x_km[s:e])) if np.isfinite(x_km[s:e]).any() else 0.0
            stn_xy[s_i, 1] = float(np.nanmedian(y_km[s:e])) if np.isfinite(y_km[s:e]).any() else 0.0
            stn_elev[s_i] = np.float32(np.nanmedian(elev[s:e])) if np.isfinite(elev[s:e]).any() else np.float32(0.0)

        # Build static K_pool station-to-station spatial graph + DEM ridge barriers
        stn_nbr_ids = np.full((n_stn, kp), -1, dtype=np.int32)
        stn_edge_base = np.zeros((n_stn, kp, 8), dtype=np.float32)
        stn_dist_km = np.full((n_stn, kp), np.float32(max_dist_km), dtype=np.float32)
        stn_nbr_valid = np.zeros((n_stn, kp), dtype=np.float32)

        pair_src_idx: List[int] = []
        pair_slot: List[int] = []
        pair_dst_idx: List[int] = []

        if n_stn > 1:
            tree = cKDTree(stn_xy)
            # Over-query generously so dense urban clusters (e.g. Bangkok) still get full K_pool after min_excl_km filter
            q_k = min(n_stn, max(kp * 2, kp + 32))
            dists, idxs = tree.query(stn_xy, k=q_k)
            if q_k == 1:
                dists = dists[:, None]
                idxs = idxs[:, None]
            dist_scale = max(float(max_dist_km), 1.0)
            log_dist_scale = max(math.log1p(dist_scale), 1e-6)
            for s_i in range(n_stn):
                slot = 0
                for d_val, n_id in zip(dists[s_i], idxs[s_i]):
                    n_id_int = int(n_id)
                    if n_id_int == s_i or not np.isfinite(d_val):
                        continue
                    if d_val < float(min_excl_km) or d_val > float(max_dist_km):
                        continue
                    dx = stn_xy[n_id_int, 0] - stn_xy[s_i, 0]
                    dy = stn_xy[n_id_int, 1] - stn_xy[s_i, 1]
                    # Unit bearing vector from target -> neighbor
                    inv_d = 1.0 / max(float(d_val), 1e-6)
                    sin_az = dx * inv_d
                    cos_az = dy * inv_d
                    d_el_km = np.clip((float(stn_elev[s_i]) - float(stn_elev[n_id_int])) / 1000.0, -3.0, 3.0)
                    stn_nbr_ids[s_i, slot] = n_id_int
                    stn_dist_km[s_i, slot] = np.float32(d_val)
                    stn_nbr_valid[s_i, slot] = 1.0
                    stn_edge_base[s_i, slot, :7] = [
                        dx / dist_scale,
                        dy / dist_scale,
                        d_val / dist_scale,
                        math.log1p(d_val) / log_dist_scale,
                        sin_az,
                        cos_az,
                        d_el_km,
                    ]
                    pair_src_idx.append(s_i)
                    pair_slot.append(slot)
                    pair_dst_idx.append(n_id_int)
                    slot += 1
                    if slot >= kp:
                        break

        if pair_src_idx:
            src_arr = np.asarray(pair_src_idx, dtype=np.int64)
            dst_arr = np.asarray(pair_dst_idx, dtype=np.int64)
            barriers_m = compute_ridge_barriers_for_pairs(
                src_xy_km=stn_xy[src_arr],
                src_elev_m=stn_elev[src_arr],
                dst_xy_km=stn_xy[dst_arr],
                dst_elev_m=stn_elev[dst_arr],
                master_grid_df=master_grid_df,
                n_samples=16,
            )
            barriers_km = np.clip(barriers_m / 1000.0, 0.0, 3.0).astype(np.float32)
            for idx_p, (s_i, sl) in enumerate(zip(pair_src_idx, pair_slot)):
                stn_edge_base[s_i, sl, 7] = barriers_km[idx_p]

        # Build causal multi-lag lookup into each candidate neighbor's observed residuals (strictly obs_t <= cur_t)
        nbr_row_idx = np.full((n, kp, n_lags), -1, dtype=np.int32)
        nbr_age_hours = np.full((n, kp), float(max_lag_hours), dtype=np.float32)
        nbr_latest_idx = np.full((n, kp), -1, dtype=np.int32)

        lag_sec = np.array([int(round(h * 3600.0)) for h in lags], dtype=np.int64)
        max_lag_sec = int(round(float(max_lag_hours) * 3600.0))
        tol_sec = int(round(1.4 * 3600.0))

        # Pre-extract valid observation timestamps per station
        stn_valid_obs_global: List[np.ndarray] = []
        stn_valid_obs_ts: List[np.ndarray] = []
        for s_i, (s, e) in enumerate(zip(starts, ends)):
            local_ok = np.flatnonzero(np.isfinite(obs_log_res[s:e]))
            g_ok = (local_ok + s).astype(np.int32)
            stn_valid_obs_global.append(g_ok)
            stn_valid_obs_ts.append(s_ts[g_ok])

        for s_i in range(n_stn):
            s_a, e_a = int(starts[s_i]), int(ends[s_i])
            cur_ts = s_ts[s_a:e_a]  # (M_a,)
            query_mat = cur_ts[:, None] - lag_sec[None, :]  # (M_a, L)
            cur_col = cur_ts[:, None]

            for slot in range(kp):
                n_id = int(stn_nbr_ids[s_i, slot])
                if n_id < 0:
                    continue
                nbr_g = stn_valid_obs_global[n_id]
                nbr_ts = stn_valid_obs_ts[n_id]
                m_b = len(nbr_ts)
                if m_b == 0:
                    continue

                # 1) Latest valid observation within [t - max_lag_hours, t]
                pos_r_lat = np.searchsorted(nbr_ts, cur_ts, side="right") - 1
                pos_lat_c = np.clip(pos_r_lat, 0, m_b - 1)
                ts_lat = nbr_ts[pos_lat_c]
                age_sec = cur_ts - ts_lat
                lat_valid = (pos_r_lat >= 0) & (age_sec >= 0) & (age_sec <= max_lag_sec)
                nbr_latest_idx[s_a:e_a, slot] = np.where(lat_valid, nbr_g[pos_lat_c], -1).astype(np.int32)
                nbr_age_hours[s_a:e_a, slot] = np.where(
                    lat_valid, age_sec / 3600.0, float(max_lag_hours)
                ).astype(np.float32)

                # 2) Causal specific lag slots
                pos_r = np.searchsorted(nbr_ts, query_mat, side="left")
                pos_l = np.clip(pos_r - 1, 0, m_b - 1)
                pos_r_c = np.clip(pos_r, 0, m_b - 1)
                ts_l = nbr_ts[pos_l]
                ts_r = nbr_ts[pos_r_c]

                val_l = (ts_l <= cur_col) & (np.abs(ts_l - query_mat) <= tol_sec)
                val_r = (ts_r <= cur_col) & (np.abs(ts_r - query_mat) <= tol_sec)
                err_l = np.where(val_l, np.abs(ts_l - query_mat), np.iinfo(np.int64).max)
                err_r = np.where(val_r, np.abs(ts_r - query_mat), np.iinfo(np.int64).max)
                use_r = err_r < err_l
                chosen = np.where(use_r, pos_r_c, pos_l)
                chosen_val = val_l | val_r
                nbr_row_idx[s_a:e_a, slot, :] = np.where(chosen_val, nbr_g[chosen], -1).astype(np.int32)

        return cls(
            query_raw=query_raw,
            prior_q_raw=prior_q_raw,
            targets=targets,
            obs_log_res=obs_log_res,
            obs_log_val=obs_log_val,
            cloud_flags=cloud_flag,
            blh_vals=blh,
            u10_vals=u10,
            v10_vals=v10,
            row_station_idx=row_station_idx,
            orig_indices=order,
            inv_order=inv_order,
            stn_codes=stn_codes,
            stn_elev=stn_elev,
            stn_nbr_ids=stn_nbr_ids,
            stn_edge_base=stn_edge_base,
            stn_dist_km=stn_dist_km,
            stn_nbr_valid=stn_nbr_valid,
            nbr_row_idx=nbr_row_idx,
            nbr_age_hours=nbr_age_hours,
            nbr_latest_idx=nbr_latest_idx,
            k_select=int(k_select),
            k_pool=kp,
            max_dist_km=float(max_dist_km),
            min_excl_km=float(min_excl_km),
            max_lag_hours=float(max_lag_hours),
        )

    def map_orig_positions_to_timeline(self, orig_positions: np.ndarray) -> np.ndarray:
        return self.inv_order[np.asarray(orig_positions, dtype=np.int64)]


class Stage2ResidualDataset(Dataset):
    """
    Zero-leakage PyTorch Dataset for Stage-2 Ground-Station Residual Assimilation.

    Enforces:
      - Only stations in `allowed_station_mask` may supply residual values as neighbors
        (so Fold K training & validation NEVER leak held-out validation stations).
      - Picks top `K` active valid neighbors from the precomputed `K_pool` closest stations.
      - Optional training-time `station_dropout` (both per-neighbor Bernoulli dropout and
        random local-radius sparsity simulation so the Sink fallback stays calibrated at 20..200 km).
    """

    def __init__(
        self,
        graph_index: Stage2SpatialGraphIndex,
        query_scaled: np.ndarray,
        nbr_center: np.ndarray,
        nbr_scale: np.ndarray,
        sample_timeline_indices: np.ndarray,
        allowed_station_mask: np.ndarray,
        station_dropout: float = 0.0,
        training: bool = False,
        force_drop_all: bool = False,
        prior_perturb_prob: float = 0.0,
        prior_perturb_log_bound: float = 0.55,
        query_scaler: Optional[FoldFeatureScaler] = None,
    ) -> None:
        self.g = graph_index
        self.query_scaled = np.ascontiguousarray(query_scaled, dtype=np.float32)
        self.prior_q_raw = np.ascontiguousarray(graph_index.prior_q_raw, dtype=np.float32)
        self.targets = np.ascontiguousarray(graph_index.targets, dtype=np.float32)
        self.nbr_center = np.asarray(nbr_center, dtype=np.float32)
        self.nbr_scale = np.maximum(np.asarray(nbr_scale, dtype=np.float32), 1e-5)
        self.sample_indices = np.ascontiguousarray(sample_timeline_indices, dtype=np.int64)
        self.allowed_station_mask = np.asarray(allowed_station_mask, dtype=bool)
        self.station_dropout = float(station_dropout)
        self.training = bool(training)
        self.force_drop_all = bool(force_drop_all)
        self.prior_perturb_prob = float(prior_perturb_prob)
        self.prior_perturb_log_bound = float(prior_perturb_log_bound)
        if query_scaler is not None:
            self.q_center5: Optional[np.ndarray] = np.asarray(query_scaler.center[:5], dtype=np.float32)
            self.q_scale5: Optional[np.ndarray] = np.maximum(np.asarray(query_scaler.scale[:5], dtype=np.float32), 1e-5)
            self.q_clip: float = float(query_scaler.clip_value)
        else:
            self.q_center5 = None
            self.q_scale5 = None
            self.q_clip = 25.0

    def __len__(self) -> int:
        return int(self.sample_indices.shape[0])

    def _assemble_item_np(
        self, row: int
    ) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, float]:
        g = self.g
        k_sel = g.k_select
        c_nbr = len(STAGE2_NBR_COLS)
        c_edge = len(STAGE2_EDGE_COLS)

        prior_q = self.prior_q_raw[row]
        x_q = self.query_scaled[row]
        y = float(self.targets[row])

        x_nbr = np.zeros((k_sel, c_nbr), dtype=np.float32)
        edge_feat = np.zeros((k_sel, c_edge), dtype=np.float32)
        nbr_valid = np.zeros((k_sel,), dtype=np.float32)

        if self.force_drop_all:
            return prior_q, x_q, x_nbr, edge_feat, nbr_valid, y

        s_i = int(g.row_station_idx[row])
        cand_ids = g.stn_nbr_ids[s_i]
        cand_latest = g.nbr_latest_idx[row]
        cand_valid = (cand_ids >= 0) & (cand_latest >= 0)
        if np.any(cand_valid):
            safe_ids = np.maximum(cand_ids, 0)
            cand_valid = cand_valid & self.allowed_station_mask[safe_ids]

        if self.training and np.any(cand_valid) and self.station_dropout > 0.0:
            # 4% pure-sink drop-all + 10% sparse-network radius drop so distant stations / sink stay calibrated
            u_mode = np.random.random()
            if u_mode < 0.04:
                cand_valid[:] = False
            elif u_mode < 0.14:
                # Drop nearby stations within a random radius [20, 90] km
                rad = np.random.uniform(20.0, 90.0)
                cand_valid = cand_valid & (g.stn_dist_km[s_i] >= rad)
            if np.any(cand_valid):
                drop = np.random.random(cand_valid.shape[0]) < self.station_dropout
                cand_valid = cand_valid & (~drop)

        active_slots = np.flatnonzero(cand_valid)[:k_sel]
        if len(active_slots) == 0:
            return prior_q, x_q, x_nbr, edge_feat, nbr_valid, y

        blh_i = float(g.blh_vals[row])
        u_i = float(g.u10_vals[row])
        v_i = float(g.v10_vals[row])
        wspd_i = math.hypot(u_i, v_i)
        max_lag_h = max(g.max_lag_hours, 1.0)

        # Vectorized neighbor & edge feature assembly across active_slots (zero inner Python loop)
        n_ids = cand_ids[active_slots]               # (M,)
        lat_idxs = cand_latest[active_slots]         # (M,)
        r0 = g.obs_log_res[lat_idxs]                 # (M,)
        ok_r0 = np.isfinite(r0)
        if not np.any(ok_r0):
            return prior_q, x_q, x_nbr, edge_feat, nbr_valid, y

        active_slots = active_slots[ok_r0]
        n_ids = n_ids[ok_r0]
        lat_idxs = lat_idxs[ok_r0]
        r0 = r0[ok_r0]
        m_act = len(active_slots)

        lags_mat = g.nbr_row_idx[row, active_slots]  # (M, L) where L=[0h, 3h, 6h]
        n_lags = lags_mat.shape[1]

        # 3h lag (slot 1) with fallback to r0
        if n_lags > 1:
            idx_3h = lags_mat[:, 1]
            v3 = idx_3h >= 0
            r3_raw = np.where(v3, g.obs_log_res[np.maximum(idx_3h, 0)], np.nan)
            r1 = np.where(np.isfinite(r3_raw), r3_raw, r0)
        else:
            r1 = r0

        # 6h lag (slot 2) with fallback to r1
        if n_lags > 2:
            idx_6h = lags_mat[:, 2]
            v6 = idx_6h >= 0
            r6_raw = np.where(v6, g.obs_log_res[np.maximum(idx_6h, 0)], np.nan)
            r2 = np.where(np.isfinite(r6_raw), r6_raw, r1)
        else:
            r2 = r1

        nbr_log_p50 = g.query_raw[lat_idxs, 0]

        # Symmetric regional Stage-1 prior perturbation (training only, when active neighbors exist):
        # bridges OOF-to-live prior bias in BOTH directions (pulling down monsoon/valley overpredictions
        # and lifting winter/burning-season underpredictions without seasonal bias).
        if (
            self.training
            and self.prior_perturb_prob > 0.0
            and self.prior_perturb_log_bound > 0.0
            and np.random.random() < self.prior_perturb_prob
        ):
            log_s = float(np.random.uniform(-self.prior_perturb_log_bound, self.prior_perturb_log_bound))
            s = math.exp(log_s)
            prior_q = np.clip(prior_q * s, 0.0, 1000.0).astype(np.float32)
            if self.q_center5 is not None and self.q_scale5 is not None:
                l10_p = math.log1p(float(prior_q[0]))
                l50_p = math.log1p(float(prior_q[1]))
                l90_p = math.log1p(float(prior_q[2]))
                lw_p = max(l90_p - l10_p, 0.0)
                la_p = (l90_p - l50_p) / (lw_p + 0.05)
                raw_q5 = np.array([l50_p, l10_p, l90_p, lw_p, la_p], dtype=np.float32)
                x_q = x_q.copy()
                x_q[:5] = np.clip((raw_q5 - self.q_center5) / self.q_scale5, -self.q_clip, self.q_clip)
            nbr_log_p50_new = np.log1p(
                np.clip(np.expm1(nbr_log_p50.astype(np.float64)) * s, 0.0, 1000.0)
            ).astype(np.float32)
            delta_l_nbr = nbr_log_p50_new - nbr_log_p50
            r0 = r0 - delta_l_nbr
            r1 = r1 - delta_l_nbr
            r2 = r2 - delta_l_nbr
            nbr_log_p50 = nbr_log_p50_new

        raw_nbr = np.column_stack([
            r0,
            r1,
            r2,
            r0 - r2,
            g.nbr_age_hours[row, active_slots] / max_lag_h,
            g.obs_log_val[lat_idxs],
            nbr_log_p50,
            g.query_raw[lat_idxs, 3],
            g.stn_elev[n_ids],
            g.cloud_flags[lat_idxs],
        ]).astype(np.float32)
        x_nbr[:m_act] = np.clip((raw_nbr - self.nbr_center) / self.nbr_scale, -10.0, 10.0).astype(np.float32)

        eb = g.stn_edge_base[s_i, active_slots]      # (M, 8)
        d_el_abs = np.abs(eb[:, 6]) * 1000.0
        elev_over_blh = np.minimum(d_el_abs / max(blh_i, 100.0), 5.0).astype(np.float32)
        if wspd_i > 0.3:
            upwind_align = ((u_i * (-eb[:, 4]) + v_i * (-eb[:, 5])) / wspd_i).astype(np.float32)
        else:
            upwind_align = np.zeros(m_act, dtype=np.float32)

        edge_feat[:m_act, :7] = eb[:, :7]
        edge_feat[:m_act, 7] = elev_over_blh
        edge_feat[:m_act, 8] = eb[:, 7]
        edge_feat[:m_act, 9] = upwind_align
        nbr_valid[:m_act] = 1.0

        return prior_q, x_q, x_nbr, edge_feat, nbr_valid, y

    def __getitem__(
        self, idx: int
    ) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
        row = int(self.sample_indices[idx])
        prior_q, x_q, x_nbr, edge_feat, nbr_valid, y = self._assemble_item_np(row)
        return (
            _np_to_tensor(prior_q, torch.float32),
            _np_to_tensor(x_q, torch.float32),
            _np_to_tensor(x_nbr, torch.float32),
            _np_to_tensor(edge_feat, torch.float32),
            _np_to_tensor(nbr_valid, torch.float32),
            torch.tensor(y, dtype=torch.float32),
        )


def compute_nbr_scaler_from_train_rows(
    graph_index: Stage2SpatialGraphIndex,
    train_tl_rows: np.ndarray,
    allowed_station_mask: np.ndarray,
    max_samples: int = 20000,
) -> Tuple[np.ndarray, np.ndarray]:
    """Fits robust neighbor feature `(center, scale)` strictly on fold training rows (zero leakage)."""
    c_nbr = len(STAGE2_NBR_COLS)
    step = max(1, len(train_tl_rows) // max_samples)
    sub_rows = train_tl_rows[::step]
    samples: List[np.ndarray] = []

    for row in sub_rows:
        s_i = int(graph_index.row_station_idx[row])
        c_ids = graph_index.stn_nbr_ids[s_i]
        c_lat = graph_index.nbr_latest_idx[row]
        ok = (c_ids >= 0) & (c_lat >= 0)
        if not np.any(ok):
            continue
        ok = ok & allowed_station_mask[np.maximum(c_ids, 0)]
        slots = np.flatnonzero(ok)[: graph_index.k_select]
        for sl in slots:
            n_id = int(c_ids[sl])
            li = int(c_lat[sl])
            r0 = float(graph_index.obs_log_res[li])
            if not math.isfinite(r0):
                continue
            lags = graph_index.nbr_row_idx[row, sl]
            r1 = float(graph_index.obs_log_res[int(lags[1])]) if len(lags) > 1 and lags[1] >= 0 and math.isfinite(graph_index.obs_log_res[int(lags[1])]) else r0
            r2 = float(graph_index.obs_log_res[int(lags[2])]) if len(lags) > 2 and lags[2] >= 0 and math.isfinite(graph_index.obs_log_res[int(lags[2])]) else r1
            samples.append([
                r0,
                r1,
                r2,
                r0 - r2,
                float(graph_index.nbr_age_hours[row, sl]) / max(graph_index.max_lag_hours, 1.0),
                float(graph_index.obs_log_val[li]),
                float(graph_index.query_raw[li, 0]),
                float(graph_index.query_raw[li, 3]),
                float(graph_index.stn_elev[n_id]),
                float(graph_index.cloud_flags[li]),
            ])
        if len(samples) >= max_samples:
            break

    center = np.zeros(c_nbr, dtype=np.float32)
    scale = np.ones(c_nbr, dtype=np.float32)
    if len(samples) < 10:
        return center, scale

    mat = np.asarray(samples, dtype=np.float64)
    # Keep residuals zero-centered (sign matters!) and cloud/age_norm unshifted
    zero_center_idxs = {0, 1, 2, 3, 4, 9}
    for j in range(c_nbr):
        col = mat[:, j]
        col = col[np.isfinite(col)]
        if col.size == 0:
            continue
        if j == 4 or j == 9:
            center[j] = 0.0
            scale[j] = 1.0
            continue
        center[j] = 0.0 if j in zero_center_idxs else np.float32(np.median(col))
        q25, q75 = np.percentile(col, [25.0, 75.0])
        iqr = float(q75 - q25)
        std = float(np.std(col))
        s = iqr if iqr > 1e-4 else (std if std > 1e-4 else 1.0)
        # Keep residual scales >= 0.25 so [-10, 10] clipping in training & inference ONNX
        # never truncates extreme log1p residuals up to +/-2.5 (~12x ratio) even if Stage-1 OOF is tight.
        if j in (0, 1, 2, 3):
            s = max(s, 0.25)
        scale[j] = np.float32(s)
    return center, scale


# ==============================================================================
# PYTORCH MODEL: TOPOGRAPHY-AWARE RESIDUAL CROSS-ATTENTION WITH SINK TOKEN
# ==============================================================================

class PriorSinkCrossAttention(nn.Module):
    """
    Edge-Conditioned Multi-Head Cross-Attention with a Learnable Prior Sink Token.

    Attends over `K + 1` tokens `[PRIOR_SINK, nbr_1, ..., nbr_K]`.
    Uses `-1e4` masking for fp16/bf16 AMP safety and ONNX export compatibility.
    """

    def __init__(
        self,
        d_model: int = 96,
        n_heads: int = 4,
        dropout: float = 0.15,
    ) -> None:
        super().__init__()
        if d_model % n_heads != 0:
            raise ValueError(f"d_model ({d_model}) must be divisible by n_heads ({n_heads})")
        self.d_model = int(d_model)
        self.n_heads = int(n_heads)
        self.d_head = d_model // n_heads
        self.scale = 1.0 / math.sqrt(self.d_head)

        self.q_proj = nn.Linear(d_model, d_model)
        self.k_proj = nn.Linear(2 * d_model, d_model)
        self.v_proj = nn.Linear(2 * d_model, d_model)
        self.edge_gate_attn = nn.Linear(d_model, n_heads)
        self.out_proj = nn.Linear(d_model, d_model)
        self.attn_drop = nn.Dropout(dropout)

        # Learnable Prior Sink Token (represents zero-residual satellite prior)
        self.sink_key = nn.Parameter(torch.randn(1, 1, n_heads, self.d_head) * 0.02)
        self.sink_val = nn.Parameter(torch.zeros(1, 1, n_heads, self.d_head))
        self.sink_bias = nn.Parameter(torch.zeros(1, n_heads, 1))

    def forward(
        self,
        h_q: torch.Tensor,
        h_nbr: torch.Tensor,
        h_edge: torch.Tensor,
        nbr_valid: torch.Tensor,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        # h_q: (B, D), h_nbr: (B, K, D), h_edge: (B, K, D), nbr_valid: (B, K)
        bsz, k, _ = h_nbr.shape
        q = self.q_proj(h_q).view(bsz, self.n_heads, self.d_head)  # (B, H, d)

        nbr_edge = torch.cat([h_nbr, h_edge], dim=-1)  # (B, K, 2D)
        k_n = self.k_proj(nbr_edge).view(bsz, k, self.n_heads, self.d_head)  # (B, K, H, d)
        v_n = self.v_proj(nbr_edge).view(bsz, k, self.n_heads, self.d_head)  # (B, K, H, d)

        # Bilinear score + learned edge penalty/boost logit
        nbr_scores = torch.einsum("bhd,bkhd->bhk", q, k_n) * self.scale
        nbr_scores = nbr_scores + self.edge_gate_attn(h_edge).permute(0, 2, 1)  # (B, H, K)

        sink_k = self.sink_key.expand(bsz, -1, -1, -1)  # (B, 1, H, d)
        sink_v = self.sink_val.expand(bsz, -1, -1, -1)  # (B, 1, H, d)
        sink_score = torch.einsum("bhd,bkhd->bhk", q, sink_k) * self.scale + self.sink_bias  # (B, H, 1)

        all_scores = torch.cat([sink_score, nbr_scores], dim=-1)  # (B, H, K+1)
        ones = torch.ones((bsz, 1), dtype=nbr_valid.dtype, device=nbr_valid.device)
        all_valid = torch.cat([ones, nbr_valid], dim=-1).unsqueeze(1)  # (B, 1, K+1)
        masked_scores = all_scores.masked_fill(all_valid < 0.5, -1e4)

        attn = F.softmax(masked_scores, dim=-1)  # (B, H, K+1)
        attn_d = self.attn_drop(attn)

        v_all = torch.cat([sink_v, v_n], dim=1)  # (B, K+1, H, d)
        ctx = torch.einsum("bhk,bkhd->bhd", attn_d, v_all).reshape(bsz, self.d_model)
        out = self.out_proj(ctx)
        attn_mean = attn.mean(dim=1)  # (B, K+1); [:, 0] is Prior Sink weight
        return out, attn_mean


class TopographyResidualCrossAttentionNet(nn.Module):
    """
    Stage-2 Topography-Aware Ground-Station Residual Network (Native Non-Crossing P10, P50, P90).

    Takes incoming Stage-1 `[P10, P50, P90]` priors + atmospheric/topographic context +
    K causal ground-station residuals connected via DEM-barrier/wind-aware edges, and outputs
    guaranteed monotonic non-crossing `[P10, P50, P90]` predictions in ug/m3.
    """

    def __init__(
        self,
        n_query_features: int = len(STAGE2_QUERY_COLS),
        n_nbr_features: int = len(STAGE2_NBR_COLS),
        n_edge_features: int = len(STAGE2_EDGE_COLS),
        d_model: int = 96,
        n_heads: int = 4,
        dropout: float = 0.18,
        r0_scale: float = 1.0,
        use_linear_residual_skip: bool = True,
    ) -> None:
        super().__init__()
        self.n_query_features = int(n_query_features)
        self.n_nbr_features = int(n_nbr_features)
        self.n_edge_features = int(n_edge_features)
        self.d_model = int(d_model)
        self.n_heads = int(n_heads)
        self.use_linear_residual_skip = bool(use_linear_residual_skip)
        self.register_buffer("r0_scale", torch.tensor(max(float(r0_scale), 1e-5), dtype=torch.float32))

        self.query_encoder = nn.Sequential(
            nn.Linear(self.n_query_features, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
        )
        self.nbr_encoder = nn.Sequential(
            nn.Linear(self.n_nbr_features + 1, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
        )
        self.edge_encoder = nn.Sequential(
            nn.Linear(self.n_edge_features, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Linear(d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
        )

        self.cross_attn = PriorSinkCrossAttention(d_model=d_model, n_heads=n_heads, dropout=dropout)

        # Zero-initialized residual fusion gate
        self.fusion_gate = nn.Linear(2 * d_model, d_model)
        nn.init.zeros_(self.fusion_gate.weight)
        nn.init.zeros_(self.fusion_gate.bias)
        self.fusion_norm = nn.LayerNorm(d_model)

        self.post_mlp = nn.Sequential(
            nn.Linear(d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(d_model, 64),
            nn.LayerNorm(64),
            nn.SiLU(),
        )
        # Predicts 5 quantile control scalars: [delta_mid, log_s_lo, log_s_hi, a_lo, a_hi]
        self.delta_head = nn.Linear(64, 5)
        nn.init.zeros_(self.delta_head.weight)
        nn.init.zeros_(self.delta_head.bias)

    def forward_with_explain(
        self,
        prior_q_raw: torch.Tensor,
        x_query: torch.Tensor,
        x_nbr: torch.Tensor,
        edge_feat: torch.Tensor,
        nbr_valid: torch.Tensor,
    ) -> Dict[str, torch.Tensor]:
        # Encode Query, Neighbor, Topography-Wind Edges
        h_q = self.query_encoder(x_query)  # (B, D)
        nbr_cat = torch.cat([x_nbr, nbr_valid.unsqueeze(-1)], dim=-1)  # (B, K, C_n + 1)
        h_n = self.nbr_encoder(nbr_cat) * nbr_valid.unsqueeze(-1)
        h_e = self.edge_encoder(edge_feat) * nbr_valid.unsqueeze(-1)

        h_ctx, attn_with_sink = self.cross_attn(h_q, h_n, h_e, nbr_valid)
        gate = torch.tanh(self.fusion_gate(torch.cat([h_q, h_ctx], dim=-1)))
        z = self.fusion_norm(h_q + gate * h_ctx)

        # Hard-gate midpoint residual shift by (1 - sink_weight) so nbr_valid == 0 (sink_weight == 1)
        # mathematically preserves Stage-1 P50 exactly, while allowing interval heads to calibrate width.
        sink_weight = attn_with_sink[:, 0]
        nbr_mass = torch.clamp(1.0 - sink_weight, min=0.0, max=1.0)

        ctrl = self.delta_head(self.post_mlp(z))  # (B, 5)
        if self.use_linear_residual_skip:
            # Direct attention-weighted linear residual skip in log1p space:
            # reconstructs raw r_lag0 from x_nbr[:, :, 0] (zero-centered, scaled by r0_scale),
            # eliminating the LayerNorm/tanh saturation ceiling while strictly preserving Pure-Sink.
            raw_r0 = torch.clamp(x_nbr[:, :, 0] * self.r0_scale, min=-2.5, max=2.5)
            nbr_attn = attn_with_sink[:, 1:] * nbr_valid  # (B, K); exact 0 on masked slots
            linear_delta = torch.sum(nbr_attn * raw_r0, dim=-1)  # (B,)
            nonlinear_delta = nbr_mass * (1.2 * torch.tanh(ctrl[:, 0]))
            delta_mid = torch.clamp(linear_delta + nonlinear_delta, min=-3.0, max=3.0)
        else:
            linear_delta = torch.zeros_like(sink_weight)
            delta_mid = nbr_mass * (2.5 * torch.tanh(ctrl[:, 0]))
        scale_lo = torch.exp(1.1 * torch.tanh(ctrl[:, 1]))
        scale_hi = torch.exp(1.1 * torch.tanh(ctrl[:, 2]))
        add_lo = F.softplus(ctrl[:, 3] - 2.5)
        add_hi = F.softplus(ctrl[:, 4] - 2.5)

        # Log1p anchor on incoming Stage-1 [P10, P50, P90] (strictly non-crossing & ONNX opset-17 safe)
        pq = torch.clamp(prior_q_raw.float(), min=0.0, max=1000.0)
        l_raw = torch.log(pq + 1.0)
        l10_raw = l_raw[:, 0]
        l50_raw = l_raw[:, 1]
        l90_raw = l_raw[:, 2]
        l50_1 = torch.maximum(l50_raw, l10_raw)
        l90_1 = torch.maximum(l90_raw, l50_1)

        w_lo_1 = torch.clamp(l50_1 - l10_raw, min=0.005)
        w_hi_1 = torch.clamp(l90_1 - l50_1, min=0.005)

        l50_out = torch.clamp(l50_1 + delta_mid, min=0.0, max=LOG1P_PM_MAX)
        w_lo_out = scale_lo * w_lo_1 + add_lo
        w_hi_out = scale_hi * w_hi_1 + add_hi

        l10_out = torch.minimum(torch.clamp(l50_out - w_lo_out, min=0.0), l50_out)
        l90_out = torch.maximum(torch.clamp(l50_out + w_hi_out, max=LOG1P_PM_MAX), l50_out)

        q_out = torch.exp(torch.stack([l10_out, l50_out, l90_out], dim=-1)) - 1.0
        q_out = torch.clamp(q_out, min=0.0, max=1000.0)

        return {
            "preds": q_out,
            "attn_with_sink": attn_with_sink,
            "sink_weight": attn_with_sink[:, 0],
            "gate": gate.mean(dim=-1),
            "linear_delta": linear_delta,
        }

    def forward(
        self,
        prior_q_raw: torch.Tensor,
        x_query: torch.Tensor,
        x_nbr: torch.Tensor,
        edge_feat: torch.Tensor,
        nbr_valid: torch.Tensor,
    ) -> torch.Tensor:
        return self.forward_with_explain(prior_q_raw, x_query, x_nbr, edge_feat, nbr_valid)["preds"]


# ==============================================================================
# TRAINING, EVALUATION, CQR & ONNX EXPORT HELPERS
# ==============================================================================

def _forward_s2_batch(
    model: TopographyResidualCrossAttentionNet,
    batch: Tuple[torch.Tensor, ...],
    device: torch.device,
) -> Tuple[Dict[str, torch.Tensor], torch.Tensor]:
    prior_q, x_q, x_n, e_f, n_val, y = batch
    exp = model.forward_with_explain(
        prior_q.to(device, non_blocking=True),
        x_q.to(device, non_blocking=True),
        x_n.to(device, non_blocking=True),
        e_f.to(device, non_blocking=True),
        n_val.to(device, non_blocking=True),
    )
    return exp, y.to(device, non_blocking=True)


def _compute_stage2_loss(
    preds_q: torch.Tensor,
    y_true: torch.Tensor,
    loss_name: str = "pinball",
    p50_mae_weight: float = 0.25,
    tail_weight_strength: float = 1.0,
) -> torch.Tensor:
    w = (
        compute_all_season_tail_weights(y_true, strength=tail_weight_strength)
        if float(tail_weight_strength) > 0.0
        else None
    )
    pb = quantile_pinball_loss(preds_q, y_true, quantiles=DEFAULT_QUANTILES, sample_weight=w)
    if loss_name.lower() == "hybrid_pinball":
        if w is not None:
            sl1_raw = F.smooth_l1_loss(preds_q[:, 1].float(), y_true.float(), beta=2.0, reduction="none")
            sl1 = torch.sum(sl1_raw * w) / torch.clamp(torch.sum(w), min=1e-6)
        else:
            sl1 = F.smooth_l1_loss(preds_q[:, 1].float(), y_true.float(), beta=2.0)
        return pb + float(p50_mae_weight) * sl1
    return pb


@torch.no_grad()
def _predict_s2_loader(
    model: TopographyResidualCrossAttentionNet,
    loader: DataLoader,
    device: torch.device,
    amp_dtype: Optional[torch.dtype],
    return_targets: bool = False,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, Optional[np.ndarray]]:
    model.eval()
    p10_l: List[np.ndarray] = []
    p50_l: List[np.ndarray] = []
    p90_l: List[np.ndarray] = []
    sink_l: List[np.ndarray] = []
    ys: List[np.ndarray] = []
    use_amp = amp_dtype is not None and device.type == "cuda"

    for batch in loader:
        with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
            exp, y_b = _forward_s2_batch(model, batch, device)
        q = _tensor_to_np(exp["preds"])
        sw = _tensor_to_np(exp["sink_weight"])
        p10_l.append(q[:, 0])
        p50_l.append(q[:, 1])
        p90_l.append(q[:, 2])
        sink_l.append(sw)
        if return_targets:
            ys.append(_tensor_to_np(y_b))

    if not p50_l:
        e = np.array([], dtype=np.float32)
        return e, e, e, e, (e if return_targets else None)

    return (
        np.concatenate(p10_l, axis=0),
        np.concatenate(p50_l, axis=0),
        np.concatenate(p90_l, axis=0),
        np.concatenate(sink_l, axis=0),
        (np.concatenate(ys, axis=0) if return_targets else None),
    )


def _train_s2_single_fold(
    model: TopographyResidualCrossAttentionNet,
    train_loader: DataLoader,
    val_loader: DataLoader,
    device: torch.device,
    amp_dtype: Optional[torch.dtype],
    loss_name: str,
    epochs: int,
    lr: float,
    weight_decay: float,
    patience: int,
    grad_clip: float,
    min_epochs: int = 8,
    tail_weight_strength: float = 1.0,
    log_prefix: str = "",
) -> Tuple[Dict[str, torch.Tensor], float, int, float]:
    model = model.to(device)
    optimizer = _build_optimizer(model, lr=lr, weight_decay=weight_decay)
    warmup_epochs = max(1, int(round(epochs * 0.10)))
    scheduler = _build_warmup_cosine_scheduler(optimizer, total_epochs=epochs, warmup_epochs=warmup_epochs)

    use_amp = amp_dtype is not None and device.type == "cuda"
    use_grad_scaler = use_amp and (amp_dtype == torch.float16)
    scaler = torch.amp.GradScaler("cuda", enabled=use_grad_scaler)

    best_val_score = float("inf")
    best_val_mae = float("inf")
    best_epoch = 0
    best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
    no_improve = 0
    eff_min_epochs = min(max(1, int(min_epochs)), int(epochs))
    t0 = time.perf_counter()

    for epoch in range(1, epochs + 1):
        model.train()
        loss_sum = 0.0
        n_batches = 0
        for batch in train_loader:
            optimizer.zero_grad(set_to_none=True)
            with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                exp, y = _forward_s2_batch(model, batch, device)
                loss = _compute_stage2_loss(
                    exp["preds"],
                    y,
                    loss_name=loss_name,
                    tail_weight_strength=tail_weight_strength,
                )
            if not torch.isfinite(loss):
                continue
            if use_grad_scaler:
                scaler.scale(loss).backward()
                scaler.unscale_(optimizer)
                if grad_clip > 0:
                    torch.nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
                scaler.step(optimizer)
                scaler.update()
            else:
                loss.backward()
                if grad_clip > 0:
                    torch.nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
                optimizer.step()
            loss_sum += float(loss.detach().item())
            n_batches += 1

        scheduler.step()
        _, vp50, _, _, y_val = _predict_s2_loader(model, val_loader, device, amp_dtype, return_targets=True)
        assert y_val is not None
        valid_m = np.isfinite(y_val) & np.isfinite(vp50)
        val_mae = float(np.mean(np.abs(y_val[valid_m] - vp50[valid_m]))) if np.any(valid_m) else float("inf")
        hi_m = valid_m & (y_val >= 37.5)
        val_mae_hi = float(np.mean(np.abs(y_val[hi_m] - vp50[hi_m]))) if np.any(hi_m) else val_mae
        # All-season balanced checkpoint score: 75% overall MAE + 25% Orange/Red (>=37.5) MAE
        val_score = 0.75 * val_mae + 0.25 * val_mae_hi

        improved = val_score < (best_val_score - 1e-4)
        if improved:
            best_val_score = val_score
            best_val_mae = val_mae
            best_epoch = epoch
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            no_improve = 0
        else:
            no_improve += 1

        if epoch == 1 or epoch % 5 == 0 or improved or epoch == epochs:
            logger.info(
                "%s Epoch %02d/%02d | loss=%.4f | val_mae=%.3f | hi37=%.3f | score=%.3f | best=%.3f (ep %d) | lr=%.2e%s",
                log_prefix, epoch, epochs, loss_sum / max(1, n_batches),
                val_mae, val_mae_hi, val_score, best_val_score, best_epoch, optimizer.param_groups[0]["lr"],
                " *" if improved else "",
            )
        if epoch >= eff_min_epochs and no_improve >= patience:
            logger.info(
                "%s Early stopping at ep %d (best score=%.3f, val_mae=%.3f @ ep %d)",
                log_prefix, epoch, best_val_score, best_val_mae, best_epoch,
            )
            break

    elapsed = time.perf_counter() - t0
    optimizer.zero_grad(set_to_none=True)
    del optimizer, scheduler, scaler
    model.cpu()
    _release_memory(device)
    return best_state, best_val_mae, best_epoch, elapsed


def export_stage2_regime_to_onnx(
    save_dir: Path,
    regime_name: str,
    fold_ckpts: List[Path],
    graph_index: Stage2SpatialGraphIndex,
    cqr_info: Dict[str, Any],
    opset: int = 17,
) -> Optional[Path]:
    """Exports Stage-2 fold checkpoints to ONNX with dynamic batch axis and CPU parity verification."""
    try:
        import onnx
        import onnxruntime as ort
    except ImportError:
        logger.warning("onnx / onnxruntime not installed; skipping Stage-2 ONNX export for %s.", regime_name)
        return None

    onnx_dir = save_dir / "onnx"
    onnx_dir.mkdir(parents=True, exist_ok=True)
    ordered_inputs = ["prior_q_raw", "x_query", "x_nbr", "edge_feat", "nbr_valid"]

    k_sel = graph_index.k_select
    b_sample = 3
    sample_np = {
        "prior_q_raw": np.array([[15.0, 22.0, 35.0]] * b_sample, dtype=np.float32),
        "x_query": np.zeros((b_sample, len(STAGE2_QUERY_COLS)), dtype=np.float32),
        "x_nbr": np.zeros((b_sample, k_sel, len(STAGE2_NBR_COLS)), dtype=np.float32),
        "edge_feat": np.zeros((b_sample, k_sel, len(STAGE2_EDGE_COLS)), dtype=np.float32),
        "nbr_valid": np.ones((b_sample, k_sel), dtype=np.float32),
    }
    # Populate non-zero positive/negative r_lag0 so ONNX parity checks actively verify linear residual skip
    sample_np["x_nbr"][0, :, 0] = 2.0
    sample_np["x_nbr"][1, :, 0] = -1.5
    sample_np["x_nbr"][2, :, 0] = 3.0
    sample_np["nbr_valid"][2, :] = 0.0  # test pure-sink path as well

    folds_meta: List[Dict[str, Any]] = []
    first_schema: Optional[Dict[str, Any]] = None

    for ckpt_p in fold_ckpts:
        ckpt = _safe_torch_load(ckpt_p)
        model = TopographyResidualCrossAttentionNet(**ckpt["model_kwargs"])
        model.load_state_dict(ckpt["model_state_dict"])
        model.eval()
        model.cpu()

        onnx_path = onnx_dir / f"{ckpt_p.stem}.onnx"
        dummy_tensors = tuple(_np_to_tensor(sample_np[nm], torch.float32) for nm in ordered_inputs)
        dynamic_axes = {nm: {0: "batch"} for nm in ordered_inputs}
        dynamic_axes["output"] = {0: "batch"}
        export_kwargs: Dict[str, Any] = {
            "input_names": ordered_inputs,
            "output_names": ["output"],
            "dynamic_axes": dynamic_axes,
            "opset_version": int(opset),
            "do_constant_folding": True,
            "export_params": True,
        }
        if "dynamo" in inspect.signature(torch.onnx.export).parameters:
            export_kwargs["dynamo"] = False

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            with torch.no_grad():
                torch.onnx.export(model, dummy_tensors, str(onnx_path), **export_kwargs)

        onnx_model = onnx.load(str(onnx_path))
        onnx.checker.check_model(onnx_model)
        del onnx_model

        # Verify CPU parity on batch=1 and batch=3 (including sink-only row)
        sess_opts = ort.SessionOptions()
        sess_opts.intra_op_num_threads = 1
        sess = ort.InferenceSession(str(onnx_path), sess_options=sess_opts, providers=["CPUExecutionProvider"])
        max_abs_diff = 0.0
        for sl in (slice(0, 1), slice(0, b_sample)):
            pt_args = tuple(_np_to_tensor(sample_np[nm][sl], torch.float32) for nm in ordered_inputs)
            with torch.no_grad():
                pt_out = _tensor_to_np(model(*pt_args))
            feed = {nm: np.ascontiguousarray(sample_np[nm][sl], dtype=np.float32) for nm in ordered_inputs}
            ort_out = np.asarray(sess.run(["output"], feed)[0], dtype=np.float32)
            if not np.all(np.isfinite(ort_out)):
                raise RuntimeError(f"Non-finite ONNX output detected for {onnx_path}")
            # Check strict non-crossing on ORT output
            if np.any(ort_out[:, 0] > ort_out[:, 1] + 1e-4) or np.any(ort_out[:, 1] > ort_out[:, 2] + 1e-4):
                raise RuntimeError(f"Quantile crossing detected in ONNX output for {onnx_path}")
            max_abs_diff = max(max_abs_diff, float(np.max(np.abs(pt_out - ort_out))))
        del sess

        if first_schema is None:
            first_schema = {
                "model_kwargs": ckpt["model_kwargs"],
                "k_neighbors": int(k_sel),
                "max_dist_km": float(graph_index.max_dist_km),
                "min_excl_km": float(graph_index.min_excl_km),
                "max_lag_hours": float(graph_index.max_lag_hours),
                "lag_hours": list(DEFAULT_STAGE2_LAG_HOURS),
            }
        folds_meta.append({
            "fold": int(ckpt["fold"]),
            "onnx_file": onnx_path.name,
            "query_scaler": ckpt["scalers"]["query_scaler"],
            "nbr_center": ckpt["scalers"]["nbr_center"],
            "nbr_scale": ckpt["scalers"]["nbr_scale"],
            "parity_max_abs_diff": round(max_abs_diff, 6),
        })
        logger.info("  ✓ ONNX Exported %s | parity max_diff=%.2e", onnx_path.name, max_abs_diff)

    manifest = {
        "schema_version": "1.0",
        "arch_version": STAGE2_ARCH_VERSION,
        "arch_key": "stage2_assimilator",
        "regime": regime_name,
        "quantiles": list(DEFAULT_QUANTILES),
        "output_columns": ["p10", "p50", "p90"],
        "input_specs": [
            {"name": "prior_q_raw", "shape": [None, 3], "dtype": "float32"},
            {"name": "x_query", "shape": [None, len(STAGE2_QUERY_COLS)], "dtype": "float32"},
            {"name": "x_nbr", "shape": [None, k_sel, len(STAGE2_NBR_COLS)], "dtype": "float32"},
            {"name": "edge_feat", "shape": [None, k_sel, len(STAGE2_EDGE_COLS)], "dtype": "float32"},
            {"name": "nbr_valid", "shape": [None, k_sel], "dtype": "float32"},
        ],
        "query_cols": list(STAGE2_QUERY_COLS),
        "nbr_cols": list(STAGE2_NBR_COLS),
        "edge_cols": list(STAGE2_EDGE_COLS),
        "graph": first_schema,
        "cqr": cqr_info,
        "folds": folds_meta,
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    m_path = onnx_dir / "onnx_manifest.json"
    with open(m_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    return m_path


# ==============================================================================
# REGIME BENCHMARK RUNNER (SINGLE 24H / DAY / NIGHT)
# ==============================================================================

def _train_stage2_regime_cv(
    regime_name: str,
    full_df_24h: pd.DataFrame,
    graph_index: Stage2SpatialGraphIndex,
    train_mask_orig: np.ndarray,
    oot_mask_orig: np.ndarray,
    target_col: str,
    pollutant: str,
    save_dir: Path,
    cv: int,
    loss_name: str,
    d_model: int,
    n_heads: int,
    epochs: int,
    batch_size: int,
    lr: float,
    weight_decay: float,
    patience: int,
    grad_clip: float,
    dropout: float,
    station_dropout: float,
    device: torch.device,
    amp_dtype: Optional[torch.dtype],
    num_workers: int,
    seed: int,
    resume: bool,
    export_onnx: bool,
    target_coverage: float,
    min_epochs: int = 8,
    prior_perturb_prob: float = 0.30,
    tail_weight_strength: float = 1.0,
    use_linear_residual_skip: bool = True,
) -> Dict[str, Any]:
    save_dir.mkdir(parents=True, exist_ok=True)
    tr_pos = np.flatnonzero(train_mask_orig).astype(np.int64)
    te_pos = np.flatnonzero(oot_mask_orig).astype(np.int64)
    n_tr, n_te = len(tr_pos), len(te_pos)

    tr_regime_df = full_df_24h.iloc[tr_pos].reset_index(drop=True)
    te_regime_df = full_df_24h.iloc[te_pos].reset_index(drop=True) if n_te > 0 else pd.DataFrame()

    groups_tr = derive_groups(tr_regime_df)
    splits = make_cv_splits(n_tr, groups_tr, cv=cv, seed=seed)

    tr_tl_all = graph_index.map_orig_positions_to_timeline(tr_pos)
    te_tl_all = graph_index.map_orig_positions_to_timeline(te_pos) if n_te > 0 else np.array([], dtype=np.int64)
    row_to_stn = graph_index.row_station_idx
    n_stn = len(graph_index.stn_codes)

    base_model_kwargs = {
        "n_query_features": len(STAGE2_QUERY_COLS),
        "n_nbr_features": len(STAGE2_NBR_COLS),
        "n_edge_features": len(STAGE2_EDGE_COLS),
        "d_model": int(d_model),
        "n_heads": int(n_heads),
        "dropout": float(dropout),
        "use_linear_residual_skip": bool(use_linear_residual_skip),
    }

    oof_p10 = np.full(n_tr, np.nan, dtype=np.float32)
    oof_p50 = np.full(n_tr, np.nan, dtype=np.float32)
    oof_p90 = np.full(n_tr, np.nan, dtype=np.float32)
    oof_sink = np.full(n_tr, np.nan, dtype=np.float32)

    oot_fold_p10: List[np.ndarray] = []
    oot_fold_p50: List[np.ndarray] = []
    oot_fold_p90: List[np.ndarray] = []
    oot_fold_sink: List[np.ndarray] = []
    oot_sink_only_p50: List[np.ndarray] = []

    fold_records: List[Dict[str, Any]] = []
    fold_ckpt_paths: List[Path] = []
    total_fit_sec = 0.0
    n_params = 0
    pin_mem = device.type == "cuda"

    for fold_idx, (f_tr_local, f_val_local) in enumerate(splits):
        ckpt_path = save_dir / f"fold_{fold_idx}.pt"
        fold_ckpt_paths.append(ckpt_path)
        log_prefix = f"  [stage2|{regime_name}|F{fold_idx + 1}/{len(splits)}]"

        tr_tl_f = tr_tl_all[f_tr_local]
        va_tl_f = tr_tl_all[f_val_local]
        tr_stn_ids = np.unique(row_to_stn[tr_tl_f])
        allowed_fold_stn = np.zeros(n_stn, dtype=bool)
        allowed_fold_stn[tr_stn_ids] = True

        # Check resume
        if resume and ckpt_path.exists():
            ckpt = None
            resumed_ok = False
            try:
                ckpt = _safe_torch_load(ckpt_path)
                if (
                    ckpt.get("arch_key") == "stage2_assimilator"
                    and ckpt.get("arch_version") == STAGE2_ARCH_VERSION
                    and ckpt.get("model_kwargs", {}).get("use_linear_residual_skip") == bool(use_linear_residual_skip)
                    and ckpt.get("loss_name") == loss_name
                    and len(ckpt.get("val_p50", [])) == len(f_val_local)
                    and len(ckpt.get("oot_p50", [])) == n_te
                ):
                    oof_p10[f_val_local] = np.asarray(ckpt["val_p10"], dtype=np.float32)
                    oof_p50[f_val_local] = np.asarray(ckpt["val_p50"], dtype=np.float32)
                    oof_p90[f_val_local] = np.asarray(ckpt["val_p90"], dtype=np.float32)
                    oof_sink[f_val_local] = np.asarray(ckpt["val_sink"], dtype=np.float32)
                    if n_te > 0:
                        oot_fold_p10.append(np.asarray(ckpt["oot_p10"], dtype=np.float32))
                        oot_fold_p50.append(np.asarray(ckpt["oot_p50"], dtype=np.float32))
                        oot_fold_p90.append(np.asarray(ckpt["oot_p90"], dtype=np.float32))
                        oot_fold_sink.append(np.asarray(ckpt["oot_sink"], dtype=np.float32))
                        if "oot_sink_only_p50" in ckpt:
                            oot_sink_only_p50.append(np.asarray(ckpt["oot_sink_only_p50"], dtype=np.float32))
                    n_params = int(ckpt.get("n_params", n_params))
                    f_sec = float(ckpt.get("fit_seconds", 0.0))
                    total_fit_sec += f_sec
                    fold_records.append({
                        "arch": "stage2_assimilator",
                        "regime": regime_name,
                        "fold": fold_idx,
                        "n_params": n_params,
                        "best_epoch": int(ckpt.get("best_epoch", 0)),
                        "val_mae": float(ckpt.get("best_val_mae", float("nan"))),
                        "fit_seconds": round(f_sec, 1),
                        "resumed": True,
                    })
                    logger.info("%s ♻ Resumed from %s", log_prefix, ckpt_path.name)
                    resumed_ok = True
            except Exception as exc:
                logger.warning("%s Could not resume %s (%s); retraining.", log_prefix, ckpt_path.name, exc)
            finally:
                del ckpt
            if resumed_ok:
                continue

        set_deterministic_seed(seed + fold_idx * 101)
        train_loader = val_loader = oot_loader = None
        model = best_state = None
        try:
            q_scaler = FoldFeatureScaler.fit(
                graph_index.query_raw[tr_tl_f],
                list(STAGE2_QUERY_COLS),
                clip_value=25.0,
            )
            query_scaled_all = q_scaler.transform(graph_index.query_raw)
            nbr_center, nbr_scale = compute_nbr_scaler_from_train_rows(
                graph_index, tr_tl_f, allowed_fold_stn
            )
            fold_model_kwargs = {
                **base_model_kwargs,
                "r0_scale": float(nbr_scale[0]),
            }

            train_ds = Stage2ResidualDataset(
                graph_index=graph_index,
                query_scaled=query_scaled_all,
                nbr_center=nbr_center,
                nbr_scale=nbr_scale,
                sample_timeline_indices=tr_tl_f,
                allowed_station_mask=allowed_fold_stn,
                station_dropout=station_dropout,
                training=True,
                prior_perturb_prob=prior_perturb_prob,
                query_scaler=q_scaler,
            )
            val_ds = Stage2ResidualDataset(
                graph_index=graph_index,
                query_scaled=query_scaled_all,
                nbr_center=nbr_center,
                nbr_scale=nbr_scale,
                sample_timeline_indices=va_tl_f,
                allowed_station_mask=allowed_fold_stn,
                station_dropout=0.0,
                training=False,
            )

            eff_bs = min(batch_size, max(8, len(train_ds)))
            train_loader = DataLoader(
                train_ds, batch_size=eff_bs, shuffle=True, num_workers=num_workers,
                pin_memory=pin_mem, **_resolve_dataloader_mp_kwargs(num_workers),
            )
            val_loader = DataLoader(val_ds, batch_size=max(eff_bs, 256), shuffle=False, num_workers=0, pin_memory=pin_mem)

            model = TopographyResidualCrossAttentionNet(**fold_model_kwargs)
            n_params = count_parameters(model)
            if fold_idx == 0:
                logger.info(
                    "%s Model built: %s params (%.2f MB fp32) | K=%d active / K_pool=%d | linear_skip=%s (r0_scale=%.4f)",
                    log_prefix, f"{n_params:,}", n_params * 4 / (1024 * 1024),
                    graph_index.k_select, graph_index.k_pool,
                    use_linear_residual_skip, float(nbr_scale[0]),
                )

            best_state, best_val_mae, best_epoch, f_sec = _train_s2_single_fold(
                model=model,
                train_loader=train_loader,
                val_loader=val_loader,
                device=device,
                amp_dtype=amp_dtype,
                loss_name=loss_name,
                epochs=epochs,
                lr=lr,
                weight_decay=weight_decay,
                patience=patience,
                grad_clip=grad_clip,
                min_epochs=min_epochs,
                tail_weight_strength=tail_weight_strength,
                log_prefix=log_prefix,
            )
            _shutdown_dataloader(train_loader)
            train_loader = None

            model.load_state_dict(best_state)
            model.to(device)
            vp10, vp50, vp90, vsink, _ = _predict_s2_loader(model, val_loader, device, amp_dtype)
            oof_p10[f_val_local] = vp10
            oof_p50[f_val_local] = vp50
            oof_p90[f_val_local] = vp90
            oof_sink[f_val_local] = vsink

            if n_te > 0:
                # On OOT (>= split_date), all active network stations except self (enforced by min_excl_km) are live!
                all_stn_mask = np.ones(n_stn, dtype=bool)
                oot_ds = Stage2ResidualDataset(
                    graph_index=graph_index,
                    query_scaled=query_scaled_all,
                    nbr_center=nbr_center,
                    nbr_scale=nbr_scale,
                    sample_timeline_indices=te_tl_all,
                    allowed_station_mask=all_stn_mask,
                    station_dropout=0.0,
                    training=False,
                )
                oot_loader = DataLoader(oot_ds, batch_size=max(eff_bs, 256), shuffle=False, num_workers=0, pin_memory=pin_mem)
                ep10, ep50, ep90, esink, _ = _predict_s2_loader(model, oot_loader, device, amp_dtype)
                oot_fold_p10.append(ep10)
                oot_fold_p50.append(ep50)
                oot_fold_p90.append(ep90)
                oot_fold_sink.append(esink)

                # Also evaluate 100% station-drop (Pure Sink fallback safety check)
                sink_ds = Stage2ResidualDataset(
                    graph_index=graph_index,
                    query_scaled=query_scaled_all,
                    nbr_center=nbr_center,
                    nbr_scale=nbr_scale,
                    sample_timeline_indices=te_tl_all,
                    allowed_station_mask=all_stn_mask,
                    station_dropout=0.0,
                    training=False,
                    force_drop_all=True,
                )
                sink_loader = DataLoader(sink_ds, batch_size=max(eff_bs, 256), shuffle=False, num_workers=0, pin_memory=pin_mem)
                _, sp50, _, _, _ = _predict_s2_loader(model, sink_loader, device, amp_dtype)
                oot_sink_only_p50.append(sp50)
            else:
                ep10 = ep50 = ep90 = esink = sp50 = np.array([], dtype=np.float32)

            torch.save(
                {
                    "arch_key": "stage2_assimilator",
                    "arch_version": STAGE2_ARCH_VERSION,
                    "regime": regime_name,
                    "fold": fold_idx,
                    "loss_name": loss_name,
                    "quantiles": list(DEFAULT_QUANTILES),
                    "model_kwargs": fold_model_kwargs,
                    "model_state_dict": best_state,
                    "scalers": {
                        "query_scaler": q_scaler.state_dict(),
                        "nbr_center": nbr_center.tolist(),
                        "nbr_scale": nbr_scale.tolist(),
                    },
                    "n_params": n_params,
                    "best_val_mae": float(best_val_mae),
                    "best_epoch": int(best_epoch),
                    "fit_seconds": float(f_sec),
                    "val_p10": vp10,
                    "val_p50": vp50,
                    "val_p90": vp90,
                    "val_sink": vsink,
                    "oot_p10": ep10,
                    "oot_p50": ep50,
                    "oot_p90": ep90,
                    "oot_sink": esink,
                    "oot_sink_only_p50": sp50,
                },
                ckpt_path,
            )
            total_fit_sec += f_sec
            fold_records.append({
                "arch": "stage2_assimilator",
                "regime": regime_name,
                "fold": fold_idx,
                "n_params": n_params,
                "best_epoch": int(best_epoch),
                "val_mae": round(float(best_val_mae), 4),
                "fit_seconds": round(float(f_sec), 1),
                "resumed": False,
            })
        finally:
            _shutdown_dataloader(train_loader)
            if model is not None:
                model.cpu()
            del model, best_state, train_loader, val_loader, oot_loader
            _release_memory(device)

    # Ensemble OOT folds cleanly preserving non-crossing
    oot_p10 = np.mean(np.stack(oot_fold_p10, axis=0), axis=0).astype(np.float32) if oot_fold_p10 else np.array([], dtype=np.float32)
    oot_p50 = np.mean(np.stack(oot_fold_p50, axis=0), axis=0).astype(np.float32) if oot_fold_p50 else np.array([], dtype=np.float32)
    oot_p90 = np.mean(np.stack(oot_fold_p90, axis=0), axis=0).astype(np.float32) if oot_fold_p90 else np.array([], dtype=np.float32)
    oot_sink = np.mean(np.stack(oot_fold_sink, axis=0), axis=0).astype(np.float32) if oot_fold_sink else np.array([], dtype=np.float32)
    oot_sink_fb = np.mean(np.stack(oot_sink_only_p50, axis=0), axis=0).astype(np.float32) if oot_sink_only_p50 else np.array([], dtype=np.float32)
    if len(oot_p50) > 0:
        oot_p10 = np.minimum(oot_p10, oot_p50)
        oot_p90 = np.maximum(oot_p90, oot_p50)

    # Prior references aligned to tr_regime_df and te_regime_df
    tr_prior = graph_index.prior_q_raw[tr_tl_all]
    te_prior = graph_index.prior_q_raw[te_tl_all] if n_te > 0 else np.zeros((0, 3), dtype=np.float32)

    oof_aux = {
        "pred_p10": oof_p10,
        "pred_p50": oof_p50,
        "pred_p90": oof_p90,
        "prior_p10": tr_prior[:, 0],
        "prior_p50": tr_prior[:, 1],
        "prior_p90": tr_prior[:, 2],
        "sink_weight": oof_sink,
    }
    _save_prediction_parquet(save_dir / "oof_preds.parquet", tr_regime_df, target_col, oof_p50, oof_aux)

    y_tr = tr_regime_df[target_col].to_numpy(dtype=np.float64)
    y_te = te_regime_df[target_col].to_numpy(dtype=np.float64) if n_te > 0 else np.array([], dtype=np.float64)

    # Fit asymmetric & symmetric CQR on Stage-2 OOF
    asym_low, asym_high = fit_cqr_margins_stage2(y_tr, oof_p10, oof_p90, target_coverage=target_coverage, mode="asymmetric")
    sym_low, sym_high = fit_cqr_margins_stage2(y_tr, oof_p10, oof_p90, target_coverage=target_coverage, mode="symmetric")
    cqr_info = {
        "enabled": True,
        "target_coverage": float(target_coverage),
        "asymmetric": {"c_low": asym_low, "c_high": asym_high},
        "symmetric": {"c_low": sym_low, "c_high": sym_high},
    }

    oot_aux: Dict[str, np.ndarray] = {}
    if n_te > 0:
        oot_aux = {
            "pred_p10": oot_p10,
            "pred_p50": oot_p50,
            "pred_p90": oot_p90,
            "prior_p10": te_prior[:, 0],
            "prior_p50": te_prior[:, 1],
            "prior_p90": te_prior[:, 2],
            "sink_weight": oot_sink,
        }
        _save_prediction_parquet(save_dir / "oot_preds.parquet", te_regime_df, target_col, oot_p50, oot_aux)

    oof_metrics = {
        **compute_full_slice_metrics(y_tr, oof_p50, pollutant=pol if (pol := pollutant) else "pm25"),
        **evaluate_quantile_metrics(y_tr, oof_p10, oof_p50, oof_p90),
        "mean_sink_weight": round(float(np.nanmean(oof_sink)), 4) if len(oof_sink) > 0 else float("nan"),
    }
    prior_oof_metrics = {
        **compute_full_slice_metrics(y_tr, tr_prior[:, 1], pollutant=pollutant),
        **evaluate_quantile_metrics(y_tr, tr_prior[:, 0], tr_prior[:, 1], tr_prior[:, 2]),
    }

    if n_te > 0:
        cqr_lo, cqr_mid, cqr_hi = apply_cqr_margins_stage2(oot_p10, oot_p50, oot_p90, asym_low, asym_high)
        oot_metrics = {
            **compute_full_slice_metrics(y_te, oot_p50, pollutant=pollutant),
            **evaluate_quantile_metrics(y_te, oot_p10, oot_p50, oot_p90),
            "cqr_coverage_pct": evaluate_quantile_metrics(y_te, cqr_lo, cqr_mid, cqr_hi)["coverage_pct"],
            "cqr_mean_width": evaluate_quantile_metrics(y_te, cqr_lo, cqr_mid, cqr_hi)["mean_width"],
            "mean_sink_weight": round(float(np.nanmean(oot_sink)), 4),
            "sink_only_mae": compute_full_slice_metrics(y_te, oot_sink_fb, pollutant=pollutant)["mae"] if len(oot_sink_fb) > 0 else float("nan"),
        }
        prior_oot_metrics = {
            **compute_full_slice_metrics(y_te, te_prior[:, 1], pollutant=pollutant),
            **evaluate_quantile_metrics(y_te, te_prior[:, 0], te_prior[:, 1], te_prior[:, 2]),
        }
    else:
        oot_metrics = {
            **compute_full_slice_metrics([], [], pollutant=pollutant),
            "coverage_pct": float("nan"), "mean_width": float("nan"), "pinball": float("nan"),
            "cqr_coverage_pct": float("nan"), "cqr_mean_width": float("nan"),
            "mean_sink_weight": float("nan"), "sink_only_mae": float("nan"),
        }
        prior_oot_metrics = {
            **compute_full_slice_metrics([], [], pollutant=pollutant),
            "coverage_pct": float("nan"), "mean_width": float("nan"), "pinball": float("nan"),
        }

    onnx_manifest_path: Optional[Path] = None
    if export_onnx:
        onnx_manifest_path = export_stage2_regime_to_onnx(
            save_dir=save_dir,
            regime_name=regime_name,
            fold_ckpts=fold_ckpt_paths,
            graph_index=graph_index,
            cqr_info=cqr_info,
        )

    summary = {
        "regime": regime_name,
        "n_params": n_params,
        "fit_total_seconds": round(total_fit_sec, 1),
        "stage1_prior_oof": prior_oof_metrics,
        "stage2_oof": oof_metrics,
        "stage1_prior_oot": prior_oot_metrics,
        "stage2_oot": oot_metrics,
        "cqr": cqr_info,
        "onnx_manifest": str(onnx_manifest_path) if onnx_manifest_path else None,
        "fold_records": fold_records,
    }
    with open(save_dir / "regime_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, default=str)

    return {
        **summary,
        "tr_df": tr_regime_df,
        "te_df": te_regime_df,
        "oof_p10": oof_p10,
        "oof_p50": oof_p50,
        "oof_p90": oof_p90,
        "oof_aux": oof_aux,
        "oot_p10": oot_p10,
        "oot_p50": oot_p50,
        "oot_p90": oot_p90,
        "oot_sink_fb": oot_sink_fb,
        "oot_aux": oot_aux,
        "save_dir": str(save_dir),
    }


# ==============================================================================
# MASTER PIPELINE RUNNER
# ==============================================================================

def run_stage2_benchmark(
    matrix_path: Path,
    pollutant: str = "pm25",
    providers: Optional[List[str]] = None,
    feature_sets: Optional[List[str]] = None,
    stage1_models_spec: str = "auto",
    stage1_blend: str = "reg_mae",
    explicit_stage1_oof: Optional[Path] = None,
    explicit_stage1_oot: Optional[Path] = None,
    stage1_output_root: Optional[Path] = None,
    master_grid_path: Optional[Path] = None,
    split_date: str = "2026-01-01",
    tz: str = "Asia/Bangkok",
    day_start_hour: int = 6,
    day_end_hour: int = 18,
    cv: int = 3,
    loss_name: str = "pinball",
    d_model: int = 96,
    n_heads: int = 4,
    k_neighbors: int = 10,
    k_pool: int = 24,
    min_excl_km: float = 3.0,
    max_dist_km: float = 200.0,
    max_lag_hours: float = 6.0,
    epochs: int = 30,
    batch_size: int = 512,
    lr: float = 5e-4,
    weight_decay: float = 1e-2,
    patience: int = 8,
    min_epochs: int = 8,
    grad_clip: float = 1.0,
    dropout: float = 0.18,
    station_dropout: float = 0.25,
    prior_perturb_prob: float = 0.30,
    tail_weight_strength: float = 1.0,
    use_linear_residual_skip: bool = True,
    target_coverage: float = 0.80,
    device: str = "auto",
    use_amp: bool = True,
    num_workers: int = 2,
    skip_single_24h: bool = False,
    skip_day_night: bool = False,
    export_onnx: bool = True,
    resume: bool = True,
    seed: int = 42,
    models_root: Optional[Path] = None,
    report_dir: Optional[Path] = None,
    dry_run: bool = False,
) -> Dict[str, Any]:
    if skip_single_24h and skip_day_night:
        raise ValueError("Cannot pass both --skip-single-24h and --skip-day-night; at least one regime must run.")

    pol = pollutant.lower()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"
    providers = providers or ["Air4Thai"]
    feature_sets = feature_sets or ["full_ecmwf"]

    torch_device = resolve_device(device)
    amp_dtype = resolve_amp_dtype(torch_device, use_amp=use_amp)
    eff_workers = int(num_workers) if torch_device.type == "cuda" else 0

    models_out = models_root or (get_models_dir(pol) / "dl_v2" / "stage2_assimilator")
    reports_out = report_dir or (get_reports_dir(pol) / "dl_v2" / "stage2_assimilator")
    import src.config.paths as _paths
    output_base_root = Path(stage1_output_root) if stage1_output_root else Path(_paths.OUTPUTS_DIR)
    models_out.mkdir(parents=True, exist_ok=True)
    reports_out.mkdir(parents=True, exist_ok=True)

    logger.info("=" * 84)
    logger.info("🛰️  STAGE-2 TOPOGRAPHY-AWARE GROUND-STATION RESIDUAL CROSS-ATTENTION (%s)", pol.upper())
    logger.info("  • Matrix       : %s", matrix_path)
    logger.info("  • Stage-1 Spec : %s (blend=%s)", stage1_models_spec, stage1_blend)
    logger.info("  • Quantiles    : [0.10, 0.50, 0.90] (loss=%s, CQR target=%.0f%%)", loss_name, target_coverage * 100)
    logger.info("  • Graph Physics: K=%d / pool=%d, excl=%.1fkm, max_r=%.0fkm, max_lag=%.0fh, stn_drop=%.2f, prior_perturb=%.2f, tail_w=%.2f, lin_skip=%s",
                k_neighbors, k_pool, min_excl_km, max_dist_km, max_lag_hours,
                station_dropout, prior_perturb_prob, tail_weight_strength, use_linear_residual_skip)
    logger.info("  • Models Dir   : %s", models_out)
    logger.info("  • Reports Dir  : %s", reports_out)
    logger.info("=" * 84)

    # Load required matrix columns cleanly
    needed_cols = {
        target_col, "station_code", "grid_id", "provider", "source", "timestamp", "timestamp_utc",
        "lat", "lon", "centroid_lat", "centroid_lon", "utm_x", "utm_y",
        "cloud_occluded_flag", "imputed_flag", "cloud_cover_pct",
        "elevation_m", "tpi_index", "relief_m", "slope_deg", "dist_coast_km",
        "blh_m", "wind_speed_10m", "wind_u10", "wind_v10",
        "temp_2m_c", "dewpoint_2m_c", "dewpoint_depression", "humidity_mean_surround",
        "bt_b13", "hotspot_upwind_frp_200km_48h",
    }
    try:
        import pyarrow.parquet as pq
        avail = set(pq.ParquetFile(matrix_path).schema_arrow.names)
        read_cols = [c for c in sorted(needed_cols) if c in avail]
        df_raw = pd.read_parquet(matrix_path, columns=read_cols if read_cols else None)
    except Exception:
        df_raw = pd.read_parquet(matrix_path)

    if target_col not in df_raw.columns:
        raise ValueError(f"Target column '{target_col}' not found in {matrix_path}.")
    df_raw = df_raw.dropna(subset=[target_col]).copy().reset_index(drop=True)
    df_raw = resolve_dataset_providers(df_raw, allowed_providers=AUTHORIZED_PROVIDERS)
    df_raw = attach_ecmwf_derived_features(df_raw)
    df_raw["_sid_key"] = resolve_station_series(df_raw).astype(str)
    df_raw["_ts_key"] = get_timestamp_utc_series(df_raw)

    master_grid_df = _load_master_grid(master_grid_path)
    if master_grid_df is not None:
        logger.info("  ✓ Loaded master grid DEM (%d cells) for ridge barrier height physics.", len(master_grid_df))
    else:
        logger.warning("  ⚠ Master grid parquet not found; ridge_barrier_km will default to 0.0.")

    split_ts = pd.to_datetime(split_date, utc=True)
    cqr_summary_all: Dict[str, Any] = {}
    comparison_rows: List[Dict[str, Any]] = []
    all_fold_rows: List[Dict[str, Any]] = []
    payload: Dict[str, Any] = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "arch_key": "stage2_assimilator",
        "arch_version": STAGE2_ARCH_VERSION,
        "pollutant": pol,
        "config": {
            "matrix_path": str(matrix_path),
            "stage1_models_spec": stage1_models_spec,
            "stage1_blend": stage1_blend,
            "k_neighbors": int(k_neighbors),
            "k_pool": int(k_pool),
            "min_excl_km": float(min_excl_km),
            "max_dist_km": float(max_dist_km),
            "max_lag_hours": float(max_lag_hours),
            "station_dropout": float(station_dropout),
            "prior_perturb_prob": float(prior_perturb_prob),
            "tail_weight_strength": float(tail_weight_strength),
            "use_linear_residual_skip": bool(use_linear_residual_skip),
            "min_epochs": int(min_epochs),
            "lr": float(lr),
            "loss_name": loss_name,
            "quantiles": list(DEFAULT_QUANTILES),
            "target_coverage": float(target_coverage),
            "split_date": split_date,
        },
        "comparisons": {},
    }

    for fs_name in feature_sets:
        for prov in providers:
            df_p = filter_provider(df_raw, prov)
            if len(df_p) < 10:
                logger.warning("[%s | %s] Too few rows (%d); skipping.", fs_name, prov, len(df_p))
                continue

            prov_slug = prov.lower()
            combo_key = f"{fs_name}__{prov_slug}"
            if dry_run:
                dry_info: Dict[str, Any] = {"status": "dry-run", "n_matrix_rows": int(len(df_p))}
                for reg_chk in ([r for r, skip in (("single24h", skip_single_24h), ("day", skip_day_night), ("night", skip_day_night)) if not skip]):
                    oof_chk, oot_chk, p_meta_chk = load_stage1_priors_for_regime(
                        output_root=output_base_root, pollutant=pol, feature_set=fs_name, provider=prov,
                        regime=reg_chk, stage1_models_spec=stage1_models_spec, stage1_blend=stage1_blend,
                        explicit_oof=explicit_stage1_oof, explicit_oot=explicit_stage1_oot,
                    )
                    dry_info[reg_chk] = {
                        "stage1_models": p_meta_chk["models"],
                        "has_stage1_quantiles": p_meta_chk["has_stage1_quantiles"],
                        "n_oof_priors": int(len(oof_chk)),
                        "n_oot_priors": int(len(oot_chk)),
                    }
                    logger.info("  [dry-run | %s | %s] Stage-1 priors=%s (has_q=%s, oof=%d, oot=%d)",
                                combo_key, reg_chk, p_meta_chk["models"], p_meta_chk["has_stage1_quantiles"],
                                len(oof_chk), len(oot_chk))
                payload["comparisons"][combo_key] = dry_info
                continue

            def _attach_priors_and_build_graph(regime_hint: str) -> Tuple[pd.DataFrame, Stage2SpatialGraphIndex, Dict[str, Any]]:
                oof_p_df, oot_p_df, p_meta = load_stage1_priors_for_regime(
                    output_root=output_base_root,
                    pollutant=pol,
                    feature_set=fs_name,
                    provider=prov,
                    regime=regime_hint,
                    stage1_models_spec=stage1_models_spec,
                    stage1_blend=stage1_blend,
                    explicit_oof=explicit_stage1_oof,
                    explicit_oot=explicit_stage1_oot,
                )
                prior_all = pd.concat([oof_p_df, oot_p_df], ignore_index=True).drop_duplicates(subset=["_sid_key", "_ts_key"])
                merged = df_p.merge(prior_all, on=["_sid_key", "_ts_key"], how="inner").reset_index(drop=True)
                if merged.empty:
                    raise ValueError(f"[{combo_key} | {regime_hint}] Zero rows matched between matrix and Stage-1 priors.")
                g_idx = Stage2SpatialGraphIndex.build(
                    merged,
                    target_col=target_col,
                    master_grid_df=master_grid_df,
                    k_select=k_neighbors,
                    k_pool=k_pool,
                    min_excl_km=min_excl_km,
                    max_dist_km=max_dist_km,
                    max_lag_hours=max_lag_hours,
                )
                return merged, g_idx, p_meta

            combo_out: Dict[str, Any] = {}

            # 1) Optional Single 24h
            if not skip_single_24h:
                df_24, g_24, p_meta_24 = _attach_priors_and_build_graph("single24h")
                logger.info("▶ [%s | Single 24h] matched=%d | Stage-1 priors=%s (has_q=%s)",
                            combo_key, len(df_24), p_meta_24["models"], p_meta_24["has_stage1_quantiles"])
                ts_24 = get_timestamp_utc_series(df_24)
                tr_m = (ts_24 < split_ts).to_numpy(dtype=bool)
                te_m = (ts_24 >= split_ts).to_numpy(dtype=bool)
                s_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_single24h_{pol}"
                res_24 = _train_stage2_regime_cv(
                    regime_name="single24h",
                    full_df_24h=df_24,
                    graph_index=g_24,
                    train_mask_orig=tr_m,
                    oot_mask_orig=te_m,
                    target_col=target_col,
                    pollutant=pol,
                    save_dir=s_dir,
                    cv=cv, loss_name=loss_name, d_model=d_model, n_heads=n_heads,
                    epochs=epochs, batch_size=batch_size, lr=lr, weight_decay=weight_decay,
                    patience=patience, grad_clip=grad_clip, dropout=dropout, station_dropout=station_dropout,
                    device=torch_device, amp_dtype=amp_dtype, num_workers=eff_workers,
                    seed=seed, resume=resume, export_onnx=export_onnx, target_coverage=target_coverage,
                    min_epochs=min_epochs, prior_perturb_prob=prior_perturb_prob,
                    tail_weight_strength=tail_weight_strength, use_linear_residual_skip=use_linear_residual_skip,
                )
                for fr in res_24["fold_records"]:
                    fr.update({"feature_set": fs_name, "provider": prov})
                    all_fold_rows.append(fr)
                comparison_rows.append({
                    "strategy": "Single 24h",
                    "feature_set": fs_name,
                    "provider": prov,
                    "stage1_oot_mae": res_24["stage1_prior_oot"]["mae"],
                    "stage2_oot_mae": res_24["stage2_oot"]["mae"],
                    "stage2_oot_r2": res_24["stage2_oot"]["r2"],
                    "stage2_oot_pearson_r": res_24["stage2_oot"]["pearson_r"],
                    "stage2_oot_cov80": res_24["stage2_oot"]["coverage_pct"],
                    "stage2_cqr_cov80": res_24["stage2_oot"]["cqr_coverage_pct"],
                    "stage2_oot_pinball": res_24["stage2_oot"]["pinball"],
                    "sink_only_oot_mae": res_24["stage2_oot"]["sink_only_mae"],
                })
                cqr_summary_all[f"{combo_key}__single24h"] = res_24["cqr"]
                combo_out["single24h"] = {"stage1_meta": p_meta_24, **{k: res_24[k] for k in ("stage1_prior_oot", "stage2_oot", "cqr", "onnx_manifest", "save_dir")}}
                logger.info(
                    "  ✓ [Stage-2 Single 24h] Stage-1 OOT MAE=%.3f (r=%.3f) -> Stage-2 OOT MAE=%.3f (r=%.3f, cov80=%.1f%%, CQR=%.1f%%) | Sink-only MAE=%.3f",
                    res_24["stage1_prior_oot"]["mae"], res_24["stage1_prior_oot"]["pearson_r"],
                    res_24["stage2_oot"]["mae"], res_24["stage2_oot"]["pearson_r"],
                    res_24["stage2_oot"]["coverage_pct"], res_24["stage2_oot"]["cqr_coverage_pct"],
                    res_24["stage2_oot"]["sink_only_mae"],
                )
                del df_24, g_24
                _release_memory(torch_device)

            # 2) Optional Day / Night Split (built on continuous 24h neighbor residual timeline!)
            if not skip_day_night:
                # Try stitching Stage-1 day & night priors first so Day and Night both align on full 24h history
                try:
                    oof_d, oot_d, p_meta_d = load_stage1_priors_for_regime(
                        output_base_root, pol, fs_name, prov, "day",
                        stage1_models_spec, stage1_blend, explicit_stage1_oof, explicit_stage1_oot,
                    )
                    oof_n, oot_n, p_meta_n = load_stage1_priors_for_regime(
                        output_base_root, pol, fs_name, prov, "night",
                        stage1_models_spec, stage1_blend, explicit_stage1_oof, explicit_stage1_oot,
                    )
                    prior_dn = pd.concat([oof_d, oot_d, oof_n, oot_n], ignore_index=True).drop_duplicates(subset=["_sid_key", "_ts_key"])
                    p_meta_dn = {"day": p_meta_d, "night": p_meta_n}
                except FileNotFoundError:
                    oof_fb, oot_fb, p_meta_dn = load_stage1_priors_for_regime(
                        output_base_root, pol, fs_name, prov, "single24h",
                        stage1_models_spec, stage1_blend, explicit_stage1_oof, explicit_stage1_oot,
                    )
                    prior_dn = pd.concat([oof_fb, oot_fb], ignore_index=True).drop_duplicates(subset=["_sid_key", "_ts_key"])

                df_dn = df_p.merge(prior_dn, on=["_sid_key", "_ts_key"], how="inner").reset_index(drop=True)
                if df_dn.empty:
                    raise ValueError(f"[{combo_key} | Day/Night] Zero rows matched Stage-1 priors.")
                g_dn = Stage2SpatialGraphIndex.build(
                    df_dn, target_col=target_col, master_grid_df=master_grid_df,
                    k_select=k_neighbors, k_pool=k_pool, min_excl_km=min_excl_km,
                    max_dist_km=max_dist_km, max_lag_hours=max_lag_hours,
                )
                ts_dn = get_timestamp_utc_series(df_dn)
                is_day = assign_day_night_mask(df_dn, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour).to_numpy(dtype=bool)
                is_tr = (ts_dn < split_ts).to_numpy(dtype=bool)
                is_te = (ts_dn >= split_ts).to_numpy(dtype=bool)

                logger.info("▶ [%s | Day/Night Split] full24h=%d | Day(tr=%d, oot=%d) | Night(tr=%d, oot=%d)",
                            combo_key, len(df_dn),
                            int((is_tr & is_day).sum()), int((is_te & is_day).sum()),
                            int((is_tr & ~is_day).sum()), int((is_te & ~is_day).sum()))

                d_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_day_{pol}"
                n_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_night_{pol}"
                res_day = _train_stage2_regime_cv(
                    regime_name="day", full_df_24h=df_dn, graph_index=g_dn,
                    train_mask_orig=is_tr & is_day, oot_mask_orig=is_te & is_day,
                    target_col=target_col, pollutant=pol, save_dir=d_dir,
                    cv=cv, loss_name=loss_name, d_model=d_model, n_heads=n_heads,
                    epochs=epochs, batch_size=batch_size, lr=lr, weight_decay=weight_decay,
                    patience=patience, grad_clip=grad_clip, dropout=dropout, station_dropout=station_dropout,
                    device=torch_device, amp_dtype=amp_dtype, num_workers=eff_workers,
                    seed=seed, resume=resume, export_onnx=export_onnx, target_coverage=target_coverage,
                    min_epochs=min_epochs, prior_perturb_prob=prior_perturb_prob,
                    tail_weight_strength=tail_weight_strength, use_linear_residual_skip=use_linear_residual_skip,
                )
                res_night = _train_stage2_regime_cv(
                    regime_name="night", full_df_24h=df_dn, graph_index=g_dn,
                    train_mask_orig=is_tr & (~is_day), oot_mask_orig=is_te & (~is_day),
                    target_col=target_col, pollutant=pol, save_dir=n_dir,
                    cv=cv, loss_name=loss_name, d_model=d_model, n_heads=n_heads,
                    epochs=epochs, batch_size=batch_size, lr=lr, weight_decay=weight_decay,
                    patience=patience, grad_clip=grad_clip, dropout=dropout, station_dropout=station_dropout,
                    device=torch_device, amp_dtype=amp_dtype, num_workers=eff_workers,
                    seed=seed, resume=resume, export_onnx=export_onnx, target_coverage=target_coverage,
                    min_epochs=min_epochs, prior_perturb_prob=prior_perturb_prob,
                    tail_weight_strength=tail_weight_strength, use_linear_residual_skip=use_linear_residual_skip,
                )

                for res_part in (res_day, res_night):
                    for fr in res_part["fold_records"]:
                        fr.update({"feature_set": fs_name, "provider": prov})
                        all_fold_rows.append(fr)

                # Stitch Day + Night OOF and OOT (preserving pred_p10, pred_p50, pred_p90, prior_*, sink_weight!)
                tr_all_dn = df_dn[is_tr].reset_index(drop=True)
                tr_day_local = is_day[is_tr]
                stitched_oof_p10 = np.full(len(tr_all_dn), np.nan, dtype=np.float32)
                stitched_oof_p50 = np.full(len(tr_all_dn), np.nan, dtype=np.float32)
                stitched_oof_p90 = np.full(len(tr_all_dn), np.nan, dtype=np.float32)
                stitched_oof_prior50 = np.full(len(tr_all_dn), np.nan, dtype=np.float32)
                stitched_oof_prior10 = np.full(len(tr_all_dn), np.nan, dtype=np.float32)
                stitched_oof_prior90 = np.full(len(tr_all_dn), np.nan, dtype=np.float32)
                stitched_oof_sink = np.full(len(tr_all_dn), np.nan, dtype=np.float32)

                stitched_oof_p10[tr_day_local] = res_day["oof_p10"]
                stitched_oof_p50[tr_day_local] = res_day["oof_p50"]
                stitched_oof_p90[tr_day_local] = res_day["oof_p90"]
                stitched_oof_p10[~tr_day_local] = res_night["oof_p10"]
                stitched_oof_p50[~tr_day_local] = res_night["oof_p50"]
                stitched_oof_p90[~tr_day_local] = res_night["oof_p90"]
                stitched_oof_prior10[tr_day_local] = res_day["oof_aux"]["prior_p10"]
                stitched_oof_prior50[tr_day_local] = res_day["oof_aux"]["prior_p50"]
                stitched_oof_prior90[tr_day_local] = res_day["oof_aux"]["prior_p90"]
                stitched_oof_prior10[~tr_day_local] = res_night["oof_aux"]["prior_p10"]
                stitched_oof_prior50[~tr_day_local] = res_night["oof_aux"]["prior_p50"]
                stitched_oof_prior90[~tr_day_local] = res_night["oof_aux"]["prior_p90"]
                stitched_oof_sink[tr_day_local] = res_day["oof_aux"]["sink_weight"]
                stitched_oof_sink[~tr_day_local] = res_night["oof_aux"]["sink_weight"]

                _save_prediction_parquet(
                    models_out / f"stitched_day_night_oof_{fs_name}_{prov_slug}_{pol}.parquet",
                    tr_all_dn,
                    target_col,
                    stitched_oof_p50,
                    {
                        "pred_p10": stitched_oof_p10,
                        "pred_p50": stitched_oof_p50,
                        "pred_p90": stitched_oof_p90,
                        "prior_p10": stitched_oof_prior10,
                        "prior_p50": stitched_oof_prior50,
                        "prior_p90": stitched_oof_prior90,
                        "sink_weight": stitched_oof_sink,
                    },
                )

                te_all_dn = df_dn[is_te].reset_index(drop=True)
                te_day_local = is_day[is_te]
                stitched_oot_metrics: Dict[str, Any] = {}
                stitched_prior_oot_metrics: Dict[str, Any] = {}
                stitched_cqr_cov80 = float("nan")
                stitched_sink_only_mae = float("nan")
                if not te_all_dn.empty:
                    stitched_oot_p10 = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_oot_p50 = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_oot_p90 = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_oot_prior10 = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_oot_prior50 = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_oot_prior90 = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_oot_sink = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_oot_sink_fb = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_cqr_p10 = np.full(len(te_all_dn), np.nan, dtype=np.float32)
                    stitched_cqr_p90 = np.full(len(te_all_dn), np.nan, dtype=np.float32)

                    if np.any(te_day_local):
                        stitched_oot_p10[te_day_local] = res_day["oot_p10"]
                        stitched_oot_p50[te_day_local] = res_day["oot_p50"]
                        stitched_oot_p90[te_day_local] = res_day["oot_p90"]
                        stitched_oot_prior10[te_day_local] = res_day["oot_aux"]["prior_p10"]
                        stitched_oot_prior50[te_day_local] = res_day["oot_aux"]["prior_p50"]
                        stitched_oot_prior90[te_day_local] = res_day["oot_aux"]["prior_p90"]
                        stitched_oot_sink[te_day_local] = res_day["oot_aux"]["sink_weight"]
                        if len(res_day["oot_sink_fb"]) == int(te_day_local.sum()):
                            stitched_oot_sink_fb[te_day_local] = res_day["oot_sink_fb"]
                        d_cqr = res_day["cqr"]["asymmetric"]
                        d_lo, _, d_hi = apply_cqr_margins_stage2(
                            res_day["oot_p10"], res_day["oot_p50"], res_day["oot_p90"], d_cqr["c_low"], d_cqr["c_high"]
                        )
                        stitched_cqr_p10[te_day_local] = d_lo
                        stitched_cqr_p90[te_day_local] = d_hi
                    if np.any(~te_day_local):
                        stitched_oot_p10[~te_day_local] = res_night["oot_p10"]
                        stitched_oot_p50[~te_day_local] = res_night["oot_p50"]
                        stitched_oot_p90[~te_day_local] = res_night["oot_p90"]
                        stitched_oot_prior10[~te_day_local] = res_night["oot_aux"]["prior_p10"]
                        stitched_oot_prior50[~te_day_local] = res_night["oot_aux"]["prior_p50"]
                        stitched_oot_prior90[~te_day_local] = res_night["oot_aux"]["prior_p90"]
                        stitched_oot_sink[~te_day_local] = res_night["oot_aux"]["sink_weight"]
                        if len(res_night["oot_sink_fb"]) == int((~te_day_local).sum()):
                            stitched_oot_sink_fb[~te_day_local] = res_night["oot_sink_fb"]
                        n_cqr = res_night["cqr"]["asymmetric"]
                        n_lo, _, n_hi = apply_cqr_margins_stage2(
                            res_night["oot_p10"], res_night["oot_p50"], res_night["oot_p90"], n_cqr["c_low"], n_cqr["c_high"]
                        )
                        stitched_cqr_p10[~te_day_local] = n_lo
                        stitched_cqr_p90[~te_day_local] = n_hi

                    _save_prediction_parquet(
                        models_out / f"stitched_day_night_oot_{fs_name}_{prov_slug}_{pol}.parquet",
                        te_all_dn,
                        target_col,
                        stitched_oot_p50,
                        {
                            "pred_p10": stitched_oot_p10,
                            "pred_p50": stitched_oot_p50,
                            "pred_p90": stitched_oot_p90,
                            "prior_p10": stitched_oot_prior10,
                            "prior_p50": stitched_oot_prior50,
                            "prior_p90": stitched_oot_prior90,
                            "sink_weight": stitched_oot_sink,
                        },
                    )
                    y_te_dn = te_all_dn[target_col].to_numpy(dtype=np.float64)
                    stitched_cqr_m = evaluate_quantile_metrics(y_te_dn, stitched_cqr_p10, stitched_oot_p50, stitched_cqr_p90)
                    stitched_cqr_cov80 = stitched_cqr_m["coverage_pct"]
                    stitched_sink_only_mae = compute_full_slice_metrics(y_te_dn, stitched_oot_sink_fb, pollutant=pol)["mae"]
                    stitched_oot_metrics = {
                        **compute_full_slice_metrics(y_te_dn, stitched_oot_p50, pollutant=pol),
                        **evaluate_quantile_metrics(y_te_dn, stitched_oot_p10, stitched_oot_p50, stitched_oot_p90),
                        "cqr_coverage_pct": stitched_cqr_cov80,
                        "cqr_mean_width": stitched_cqr_m["mean_width"],
                        "sink_only_mae": stitched_sink_only_mae,
                    }
                    stitched_prior_oot_metrics = {
                        **compute_full_slice_metrics(y_te_dn, stitched_oot_prior50, pollutant=pol),
                        **evaluate_quantile_metrics(y_te_dn, stitched_oot_prior10, stitched_oot_prior50, stitched_oot_prior90),
                    }

                cqr_summary_all[f"{combo_key}__day"] = res_day["cqr"]
                cqr_summary_all[f"{combo_key}__night"] = res_night["cqr"]
                comparison_rows.append({
                    "strategy": f"Day/Night ({day_start_hour:02d}-{day_end_hour:02d} ICT)",
                    "feature_set": fs_name,
                    "provider": prov,
                    "stage1_oot_mae": stitched_prior_oot_metrics.get("mae", float("nan")),
                    "stage2_oot_mae": stitched_oot_metrics.get("mae", float("nan")),
                    "stage2_oot_r2": stitched_oot_metrics.get("r2", float("nan")),
                    "stage2_oot_pearson_r": stitched_oot_metrics.get("pearson_r", float("nan")),
                    "stage2_oot_cov80": stitched_oot_metrics.get("coverage_pct", float("nan")),
                    "stage2_cqr_cov80": stitched_cqr_cov80,
                    "stage2_oot_pinball": stitched_oot_metrics.get("pinball", float("nan")),
                    "sink_only_oot_mae": stitched_sink_only_mae,
                })
                combo_out["day_night"] = {
                    "stage1_meta": p_meta_dn,
                    "day": {k: res_day[k] for k in ("stage1_prior_oot", "stage2_oot", "cqr", "onnx_manifest", "save_dir")},
                    "night": {k: res_night[k] for k in ("stage1_prior_oot", "stage2_oot", "cqr", "onnx_manifest", "save_dir")},
                    "stitched_oot": stitched_oot_metrics,
                    "stitched_prior_oot": stitched_prior_oot_metrics,
                }
                logger.info(
                    "  ✓ [Stage-2 Day/Night] Stage-1 OOT MAE=%.3f (r=%.3f) -> Stage-2 OOT MAE=%.3f (r=%.3f, cov80=%.1f%%)",
                    stitched_prior_oot_metrics.get("mae", float("nan")),
                    stitched_prior_oot_metrics.get("pearson_r", float("nan")),
                    stitched_oot_metrics.get("mae", float("nan")),
                    stitched_oot_metrics.get("pearson_r", float("nan")),
                    stitched_oot_metrics.get("coverage_pct", float("nan")),
                )
                del df_dn, g_dn
                _release_memory(torch_device)

            payload["comparisons"][combo_key] = combo_out

    # Save CQR summary JSON & YAML + Benchmark Report
    cqr_json_path = models_out / f"stage2_cqr_margins_{pol}.json"
    with open(cqr_json_path, "w", encoding="utf-8") as f:
        json.dump(cqr_summary_all, f, indent=2)

    try:
        import yaml
        cqr_yaml_path = models_out / f"stage2_cqr_margins_{pol}.yaml"
        with open(cqr_yaml_path, "w", encoding="utf-8") as f:
            yaml.safe_dump(cqr_summary_all, f, sort_keys=False)
    except Exception:
        pass

    with open(reports_out / f"stage2_assimilator_{pol}.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, default=str)
    pd.DataFrame(comparison_rows).to_csv(reports_out / f"stage2_comparison_{pol}.csv", index=False)
    pd.DataFrame(all_fold_rows).to_csv(reports_out / f"stage2_folds_{pol}.csv", index=False)

    md = [
        f"# Stage-2 Topography-Aware Ground-Station Residual Assimilator ({pol.upper()})",
        "",
        f"> Generated: `{payload['generated_at']}`",
        f"> Matrix: `{matrix_path}`",
        f"> Stage-1 Spec: `{stage1_models_spec}` (blend=`{stage1_blend}`)",
        "",
        "| Strategy | Feature Set | Provider | Stage-1 OOT MAE | **Stage-2 OOT MAE** | **Stage-2 OOT R²** | **Pearson r** | 80% PI Cov | CQR Cov | Pinball | Sink-Only MAE |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in comparison_rows:
        md.append(
            f"| {r['strategy']} | `{r['feature_set']}` | {r['provider']} | "
            f"{r['stage1_oot_mae']:.3f} | **{r['stage2_oot_mae']:.3f}** | **{r['stage2_oot_r2']:.4f}** | "
            f"**{r['stage2_oot_pearson_r']:.4f}** | {r['stage2_oot_cov80']:.1f}% | {r['stage2_cqr_cov80']:.1f}% | "
            f"{r['stage2_oot_pinball']:.4f} | {r['sink_only_oot_mae']:.3f} |"
        )
    (reports_out / f"stage2_assimilator_{pol}.md").write_text("\n".join(md), encoding="utf-8")
    return payload


def run_stage2_cli(argv: Optional[Sequence[str]] = None) -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s - %(message)s")
    parser = argparse.ArgumentParser(
        description="Stage-2 Topography-Aware Ground-Station Residual GNN / Cross-Attention (P10, P50, P90)"
    )
    parser.add_argument("--dir-data", "--data-dir", dest="dir_data", type=str, default=None)
    parser.add_argument("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir", dest="dir_output", type=str, default=None)
    parser.add_argument("--matrix", type=str, default=None)
    parser.add_argument("--master-grid", type=str, default=None, help="Optional path to thailand_2km_master_grid.parquet for ridge barriers")
    parser.add_argument("--pollutant", type=str, default="pm25", choices=["pm25", "pm10"])
    parser.add_argument("--providers", type=str, default="Air4Thai")
    parser.add_argument("--feature-sets", type=str, default="full_ecmwf")
    parser.add_argument("--stage1-models", type=str, default="auto", help="'auto' or comma list e.g. 'ir_pinball:0.3,ir_hybrid:0.25,temporal_ir_net:0.15,st_sat_gnn:0.3'")
    parser.add_argument("--stage1-blend", type=str, default="reg_mae", choices=["reg_mae", "equal"])
    parser.add_argument("--stage1-oof", type=str, default=None, help="Optional explicit Stage-1 OOF parquet")
    parser.add_argument("--stage1-oot", type=str, default=None, help="Optional explicit Stage-1 OOT parquet")
    parser.add_argument("--stage1-dir-output", type=str, default=None, help="Optional Stage-1 outputs directory (defaults to --dir-output)")
    parser.add_argument("--split-date", type=str, default="2026-01-01")
    parser.add_argument("--tz", type=str, default="Asia/Bangkok")
    parser.add_argument("--day-start-hour", type=int, default=6)
    parser.add_argument("--day-end-hour", type=int, default=18)
    parser.add_argument("--cv", type=int, default=3)
    parser.add_argument("--loss", type=str, default="pinball", choices=["pinball", "hybrid_pinball"])
    parser.add_argument("--d-model", type=int, default=96)
    parser.add_argument("--n-heads", type=int, default=4)
    parser.add_argument("--k-neighbors", type=int, default=10)
    parser.add_argument("--k-pool", type=int, default=24)
    parser.add_argument("--min-excl-km", type=float, default=3.0)
    parser.add_argument("--max-dist-km", type=float, default=200.0)
    parser.add_argument("--max-lag-hours", type=float, default=6.0)
    parser.add_argument("--epochs", type=int, default=30)
    parser.add_argument("--batch-size", type=int, default=512)
    parser.add_argument("--lr", type=float, default=5e-4)
    parser.add_argument("--weight-decay", type=float, default=1e-2)
    parser.add_argument("--patience", type=int, default=8)
    parser.add_argument("--min-epochs", type=int, default=8)
    parser.add_argument("--grad-clip", type=float, default=1.0)
    parser.add_argument("--dropout", type=float, default=0.18)
    parser.add_argument("--station-dropout", type=float, default=0.25)
    parser.add_argument("--prior-perturb-prob", type=float, default=0.30)
    parser.add_argument("--tail-weight-strength", type=float, default=1.0)
    parser.add_argument("--no-linear-residual-skip", action="store_true", default=False)
    parser.add_argument("--target-coverage", type=float, default=0.80)
    parser.add_argument("--device", type=str, default="auto")
    parser.add_argument("--no-amp", action="store_true", default=False)
    parser.add_argument("--num-workers", type=int, default=2)
    parser.add_argument("--skip-single-24h", action="store_true", default=False)
    parser.add_argument("--skip-day-night", action="store_true", default=False)
    parser.add_argument("--no-export-onnx", action="store_true", default=False)
    parser.add_argument("--models-root", type=str, default=None)
    parser.add_argument("--report-dir", type=str, default=None)
    parser.add_argument("--resume", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--dry-run", action="store_true", default=False)

    args = parser.parse_args(argv)
    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    ensure_directories()

    matrix_path = resolve_matrix_path(args.pollutant, args.matrix)
    providers = [p.strip() for p in args.providers.split(",") if p.strip()]
    feature_sets = [f.strip() for f in args.feature_sets.split(",") if f.strip()]

    run_stage2_benchmark(
        matrix_path=matrix_path,
        pollutant=args.pollutant,
        providers=providers,
        feature_sets=feature_sets,
        stage1_models_spec=args.stage1_models,
        stage1_blend=args.stage1_blend,
        explicit_stage1_oof=Path(args.stage1_oof) if args.stage1_oof else None,
        explicit_stage1_oot=Path(args.stage1_oot) if args.stage1_oot else None,
        stage1_output_root=Path(args.stage1_dir_output) if args.stage1_dir_output else None,
        master_grid_path=Path(args.master_grid) if args.master_grid else None,
        split_date=args.split_date,
        tz=args.tz,
        day_start_hour=args.day_start_hour,
        day_end_hour=args.day_end_hour,
        cv=args.cv,
        loss_name=args.loss,
        d_model=args.d_model,
        n_heads=args.n_heads,
        k_neighbors=args.k_neighbors,
        k_pool=args.k_pool,
        min_excl_km=args.min_excl_km,
        max_dist_km=args.max_dist_km,
        max_lag_hours=args.max_lag_hours,
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        weight_decay=args.weight_decay,
        patience=args.patience,
        min_epochs=args.min_epochs,
        grad_clip=args.grad_clip,
        dropout=args.dropout,
        station_dropout=args.station_dropout,
        prior_perturb_prob=args.prior_perturb_prob,
        tail_weight_strength=args.tail_weight_strength,
        use_linear_residual_skip=not args.no_linear_residual_skip,
        target_coverage=args.target_coverage,
        device=args.device,
        use_amp=not args.no_amp,
        num_workers=args.num_workers,
        skip_single_24h=args.skip_single_24h,
        skip_day_night=args.skip_day_night,
        export_onnx=not args.no_export_onnx,
        resume=args.resume,
        seed=args.seed,
        models_root=Path(args.models_root) if args.models_root else None,
        report_dir=Path(args.report_dir) if args.report_dir else None,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    run_stage2_cli()
