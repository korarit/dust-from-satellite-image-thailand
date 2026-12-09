#!/usr/bin/env python3
"""
Zero-Retraining Paper Revision Diagnostics Suite (Major Revision Reviewer Response)
===================================================================================

Generates all 6 missing empirical diagnostics requested in peer review directly from
existing `unified_pm25_matrix.parquet`, saved `oof_preds.parquet` / `oot_preds.parquet`,
and saved K-fold `.pt` checkpoints on Google Drive / local disk — with ZERO model retraining:

  1. Complete Dataset Audit (Critical 5):
     Exact min/max timestamps (Train & OOT 2026), per-year row & station counts (2020-2026),
     missingness, cloud_occluded_flag rate, imputed_flag rate, weather_source breakdown,
     PM2.5 distribution (mean, std, median, IQR, P90, P95, % >=37.5, % >75, % >150),
     and Air4Thai station overlap (train vs OOT vs brand-new unseen 2026 stations).

  2. Strict Spatio-Temporal Generalization (Critical 1 — Zero Retraining):
     Reconstructs exact 3-fold GroupKFold station partitions (`make_cv_splits`) and pairs
     each Fold k's saved `oot_preds` inside `fold_{k}.pt` strictly with OOT 2026 rows from
     stations held out in Fold k (plus brand-new 2026 stations via 3-fold mean).
     Outputs 3-way comparison: Spatial OOF vs Temporal OOT vs Strict Spatio-Temporal OOT.

  3. AQI 5-Tier Confusion Matrix, Per-Class Precision/Recall/F1, Extreme Event Analysis
     (>=37.5, >75, >150 ug/m3), Quantile Calibration (P10/P50/P90 80% PI Coverage, Width,
     Pinball Loss, Upper-Quantile High-Risk Alerting Sweep P50..P90), and Post-Hoc Southern
     Regional Bias Calibration (offset fit strictly on OOF South, evaluated on OOT South).

  4. ST-SatGNN Upwind Graph Counterfactual Ablation & Wind-Alignment Audit (Critical 3):
     Runs inference-only counterfactuals on saved ST-SatGNN fold checkpoints under 5 graph
     conditions: true_graph, random_neighbors, flipped_azimuth (negated dx,dy,sin,cos),
     zero_elev_diff (d_elev=0), and no_neighbors (all masked). Also extracts spatial attention
     weights (`return_explain=True`) and tests Upwind (cos > 0.5) vs Crosswind vs Downwind
     (cos < -0.5) attention alignment against ECMWF 10m wind vectors (with Welch t-test).

  5. External Cross-Network Zero-Shot Validation on AirGradient OOT 2026:
     Evaluates saved Air4Thai-trained checkpoints zero-shot on independent AirGradient OOT 2026
     observations (MAE, RMSE, R2, Pearson r, mean bias, day/night breakdown).

Usage (Colab / Local):
    python scripts/paper_revision_diagnostics.py \\
        --dir-data /content/drive/MyDrive/dust_project/data \\
        --models-dir /content/drive/MyDrive/dust_project/models \\
        --out-dir /content/drive/MyDrive/dust_project/reports/paper_revision_diagnostics \\
        --feature-set full_ecmwf
"""

from __future__ import annotations

import argparse
import gc
import json
import logging
import math
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

# Early --dir-data / --dir-output intercept before importing src.config.paths
for _idx, _arg in enumerate(sys.argv):
    if _arg == "--dir-data" and _idx + 1 < len(sys.argv):
        os.environ["DUST_DATA_DIR"] = str(Path(sys.argv[_idx + 1]).resolve())
    elif _arg.startswith("--dir-data="):
        os.environ["DUST_DATA_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())
    elif _arg in ("--dir-output", "--output-dir") and _idx + 1 < len(sys.argv):
        os.environ["DUST_OUTPUTS_DIR"] = str(Path(sys.argv[_idx + 1]).resolve())
    elif _arg.startswith("--dir-output=") or _arg.startswith("--output-dir="):
        os.environ["DUST_OUTPUTS_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())

import numpy as np
import pandas as pd
from scipy import stats

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config.paths import configure_paths, get_models_dir, get_reports_dir
from src.features.feature_matrix_builder import (
    attach_ecmwf_derived_features,
    resolve_active_feature_columns,
    resolve_dataset_providers,
)
from src.models.dl.common import (
    DEFAULT_QUANTILES,
    FoldFeatureScaler,
    extract_point_and_aux_predictions,
    resolve_amp_dtype,
    resolve_device,
    split_feature_roles,
)
from src.models.dl.datasets import (
    CausalTimelineIndex,
    build_scaled_timeline_arrays,
    get_timestamp_utc_series,
)
from src.models.dl.spatiotemporal_gnn import (
    DEFAULT_NBR_LAG_HOURS,
    SpatioTemporalGraphIndex,
    SpatioTemporalSatDataset,
    SpatioTemporalSatGNN,
    _build_st_oot_pack,
)
from src.models.dl.trainer import (
    AUTHORIZED_PROVIDERS,
    FEATURE_SET_MAP,
    _safe_torch_load,
    assign_day_night_mask,
    build_dl_model,
    compute_full_slice_metrics,
    derive_groups,
    filter_provider,
    make_cv_splits,
    resolve_matrix_path,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("PaperRevisionDiagnostics")

# Thailand 5-tier PM2.5 AQI breakpoints (PCD standard)
AQI_EDGES = [0.0, 15.0, 25.0, 37.5, 75.0, float("inf")]
AQI_LABELS = [
    "Very Good (0-15)",
    "Good (15-25)",
    "Moderate (25-37.5)",
    "Unhealthy-Sens (37.5-75)",
    "Unhealthy (>75)",
]

# Pipeline discovery specification: (suite, pipeline_key, arch_key, input_mode, rel_subdir)
PIPELINE_SPECS: List[Tuple[str, str, str, str, str]] = [
    ("v1", "temporal_ir_net", "temporal_ir_net", "sequence", "day_night_dl/temporal_ir_net"),
    ("v1", "tabm", "tabm", "tabular", "day_night_dl/tabm"),
    ("v1", "itransformer", "itransformer", "sequence", "day_night_dl/itransformer"),
    ("v1", "tft_lite", "tft_lite", "sequence", "day_night_dl/tft_lite"),
    ("v2", "ir_pinball", "temporal_ir_net", "sequence", "dl_v2/ir_pinball"),
    ("v2", "ir_hybrid", "temporal_ir_net", "sequence", "dl_v2/ir_hybrid"),
    ("v2", "vsn_tcn_patch", "vsn_tcn_patch", "sequence", "dl_v2/vsn_tcn_patch"),
    ("v2", "ssm_gru_vsn", "ssm_gru_vsn", "sequence", "dl_v2/ssm_gru_vsn"),
    ("v2", "st_sat_gnn", "st_sat_gnn", "spatiotemporal_graph", "dl_v2/st_sat_gnn"),
    ("v2", "lag_gbdt", "lag_gbdt", "lag_gbdt", "dl_v2/lag_gbdt"),
]

# Known 2026-12-9 Hybrid DL + Lag-GBDT NNLS weights (Day/Night Split, full_ecmwf)
DEFAULT_HYBRID_NNLS_DN_WEIGHTS: Dict[str, float] = {
    "ir_pinball": 0.0915,
    "ssm_gru_vsn": 0.1589,
    "st_sat_gnn": 0.3831,
    "itransformer": 0.0878,
    "tft_lite": 0.0429,
    "lag_gbdt": 0.2357,
}


# ==============================================================================
# HELPER UTILITIES
# ==============================================================================

def _assign_thailand_region(lat: np.ndarray, lon: np.ndarray) -> np.ndarray:
    """Matches scripts/generate_regional_station_reports.py 5-region geographic boundaries."""
    reg = np.full(len(lat), "central", dtype=object)
    reg[lat < 11.0] = "south"
    reg[(lat >= 17.2) & (lon < 101.2)] = "north"
    reg[(lat >= 14.3) & (lon >= 101.2)] = "northeast"
    reg[(lat >= 11.5) & (lat < 14.3) & (lon >= 100.9)] = "east"
    return reg


def _basic_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, Any]:
    mask = np.isfinite(y_true) & np.isfinite(y_pred)
    yt = np.asarray(y_true[mask], dtype=np.float64)
    yp = np.asarray(y_pred[mask], dtype=np.float64)
    n = int(len(yt))
    if n == 0:
        return {"n": 0}
    err = yp - yt
    mae = float(np.mean(np.abs(err)))
    rmse = float(np.sqrt(np.mean(err ** 2)))
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((yt - np.mean(yt)) ** 2))
    r2 = float(1.0 - ss_res / ss_tot) if ss_tot > 1e-12 else float("nan")
    r = float(np.corrcoef(yt, yp)[0, 1]) if n > 2 and np.std(yt) > 1e-12 and np.std(yp) > 1e-12 else float("nan")
    bias = float(np.mean(err))
    hr_mask = yt >= 37.5
    hr_rec = float(np.mean(yp[hr_mask] >= 37.5) * 100.0) if hr_mask.any() else float("nan")
    hr_pred = yp >= 37.5
    hr_prec = float(np.mean(yt[hr_pred] >= 37.5) * 100.0) if hr_pred.any() else float("nan")
    yt_cls = np.digitize(yt, AQI_EDGES[1:-1], right=False)
    yp_cls = np.digitize(yp, AQI_EDGES[1:-1], right=False)
    aqi_acc = float(np.mean(yt_cls == yp_cls) * 100.0)
    return {
        "n": n,
        "mae": round(mae, 4),
        "rmse": round(rmse, 4),
        "r2": round(r2, 4),
        "pearson_r": round(r, 4),
        "mean_bias": round(bias, 4),
        "aqi_acc_pct": round(aqi_acc, 2),
        "high_risk_recall_pct": round(hr_rec, 2),
        "high_risk_precision_pct": round(hr_prec, 2),
    }


def _aqi_confusion_and_extremes(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, Any]:
    mask = np.isfinite(y_true) & np.isfinite(y_pred)
    yt = np.asarray(y_true[mask], dtype=np.float64)
    yp = np.asarray(y_pred[mask], dtype=np.float64)
    n_cls = len(AQI_LABELS)
    yt_c = np.digitize(yt, AQI_EDGES[1:-1], right=False)
    yp_c = np.digitize(yp, AQI_EDGES[1:-1], right=False)

    cm = np.zeros((n_cls, n_cls), dtype=np.int64)
    for t_i, p_i in zip(yt_c, yp_c):
        cm[t_i, p_i] += 1

    per_class = []
    for c in range(n_cls):
        tp = int(cm[c, c])
        support = int(cm[c, :].sum())
        pred_cnt = int(cm[:, c].sum())
        rec = (tp / support * 100.0) if support > 0 else float("nan")
        prec = (tp / pred_cnt * 100.0) if pred_cnt > 0 else float("nan")
        f1 = (2.0 * prec * rec / (prec + rec)) if (np.isfinite(prec) and np.isfinite(rec) and (prec + rec) > 0) else float("nan")
        per_class.append({
            "class_idx": c,
            "label": AQI_LABELS[c],
            "support": support,
            "predicted": pred_cnt,
            "tp": tp,
            "precision_pct": round(prec, 2) if np.isfinite(prec) else None,
            "recall_pct": round(rec, 2) if np.isfinite(rec) else None,
            "f1_pct": round(f1, 2) if np.isfinite(f1) else None,
        })

    # Binary high-risk metrics at 37.5, 75.0, 150.0 ug/m3
    extremes = {}
    for thr in (37.5, 75.0, 150.0):
        m = yt >= thr
        cnt = int(m.sum())
        if cnt == 0:
            extremes[f"ge_{thr}"] = {"n": 0}
            continue
        sub_err = yp[m] - yt[m]
        tp = int(np.sum(yp[m] >= thr))
        pred_pos = int(np.sum(yp >= thr))
        rec = tp / cnt * 100.0
        prec = (tp / pred_pos * 100.0) if pred_pos > 0 else float("nan")
        f1 = (2.0 * prec * rec / (prec + rec)) if (np.isfinite(prec) and (prec + rec) > 0) else float("nan")
        extremes[f"ge_{thr}"] = {
            "n": cnt,
            "pct_of_oot": round(cnt / len(yt) * 100.0, 3),
            "obs_mean": round(float(np.mean(yt[m])), 2),
            "pred_mean": round(float(np.mean(yp[m])), 2),
            "mae": round(float(np.mean(np.abs(sub_err))), 3),
            "rmse": round(float(np.sqrt(np.mean(sub_err ** 2))), 3),
            "mean_bias": round(float(np.mean(sub_err)), 3),
            "recall_pct": round(rec, 2),
            "precision_pct": round(prec, 2) if np.isfinite(prec) else None,
            "f1_pct": round(f1, 2) if np.isfinite(f1) else None,
        }

    return {
        "overall_aqi_acc_pct": round(float(np.trace(cm) / max(1, cm.sum()) * 100.0), 2),
        "labels": AQI_LABELS,
        "confusion_matrix": cm.tolist(),
        "per_class": per_class,
        "extremes": extremes,
    }


def _quantile_calibration_and_alerting(
    y_true: np.ndarray,
    p10: np.ndarray,
    p50: np.ndarray,
    p90: np.ndarray,
) -> Dict[str, Any]:
    mask = np.isfinite(y_true) & np.isfinite(p10) & np.isfinite(p50) & np.isfinite(p90)
    yt = y_true[mask].astype(np.float64)
    q10 = p10[mask].astype(np.float64)
    q50 = p50[mask].astype(np.float64)
    q90 = p90[mask].astype(np.float64)
    if len(yt) == 0:
        return {}

    def pinball(y, yh, q):
        d = y - yh
        return float(np.mean(np.maximum(q * d, (q - 1.0) * d)))

    cov80 = float(np.mean((yt >= q10) & (yt <= q90)) * 100.0)
    below10 = float(np.mean(yt < q10) * 100.0)
    above90 = float(np.mean(yt > q90) * 100.0)
    width = q90 - q10

    # Linearly interpolated upper-quantile sweep between P50 and P90 for high-risk alerting (>=37.5)
    hr_true = yt >= 37.5
    alert_sweep = []
    for q_target in (0.50, 0.60, 0.70, 0.75, 0.80, 0.90):
        alpha = (q_target - 0.50) / 0.40
        q_hat = q50 + alpha * (q90 - q50)
        hr_pred = q_hat >= 37.5
        tp = int(np.sum(hr_true & hr_pred))
        fp = int(np.sum((~hr_true) & hr_pred))
        fn = int(np.sum(hr_true & (~hr_pred)))
        rec = tp / max(1, tp + fn) * 100.0
        prec = tp / max(1, tp + fp) * 100.0
        f1 = (2.0 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
        far = fp / max(1, fp + int(np.sum((~hr_true) & (~hr_pred)))) * 100.0
        alert_sweep.append({
            "quantile": q_target,
            "high_risk_recall_pct": round(rec, 2),
            "high_risk_precision_pct": round(prec, 2),
            "high_risk_f1_pct": round(f1, 2),
            "false_alarm_rate_pct": round(far, 2),
        })

    return {
        "n": int(len(yt)),
        "pi80_empirical_coverage_pct": round(cov80, 2),
        "below_p10_pct": round(below10, 2),
        "above_p90_pct": round(above90, 2),
        "pi80_mean_width": round(float(np.mean(width)), 3),
        "pi80_median_width": round(float(np.median(width)), 3),
        "pinball_p10": round(pinball(yt, q10, 0.10), 4),
        "pinball_p50": round(pinball(yt, q50, 0.50), 4),
        "pinball_p90": round(pinball(yt, q90, 0.90), 4),
        "mean_pinball_loss": round((pinball(yt, q10, 0.10) + pinball(yt, q50, 0.50) + pinball(yt, q90, 0.90)) / 3.0, 4),
        "upper_quantile_alert_sweep_ge_37_5": alert_sweep,
    }


def _find_exp_dir(models_root: Path, rel_subdir: str, feature_set: str, provider_slug: str, regime: str, pollutant: str) -> Optional[Path]:
    base = models_root / rel_subdir
    if not base.exists():
        return None
    exact = base / f"exp_2km_{feature_set}_{provider_slug}_{regime}_{pollutant}"
    if exact.exists():
        return exact
    # Fallback glob across any resolution tag
    cands = sorted(base.glob(f"exp_*_{feature_set}_{provider_slug}_{regime}_{pollutant}"))
    return cands[0] if cands else None


# ==============================================================================
# PART 1: COMPLETE DATASET AUDIT (CRITICAL 5)
# ==============================================================================

def run_part1_dataset_audit(
    df_all: pd.DataFrame,
    target_col: str,
    split_date: str,
    feature_set: str,
) -> Dict[str, Any]:
    logger.info("=== [Part 1/5] Running Complete Dataset Audit ===")
    ts_utc = get_timestamp_utc_series(df_all)
    split_ts = pd.to_datetime(split_date, utc=True)

    df_a4t = filter_provider(df_all, "Air4Thai").copy()
    ts_a4t = get_timestamp_utc_series(df_a4t)
    tr_a4t = df_a4t[ts_a4t < split_ts].copy()
    te_a4t = df_a4t[ts_a4t >= split_ts].copy()

    def _dist_stats(sub: pd.DataFrame) -> Dict[str, Any]:
        if sub.empty:
            return {"n": 0}
        t = get_timestamp_utc_series(sub)
        y = pd.to_numeric(sub[target_col], errors="coerce").dropna().to_numpy(dtype=np.float64)
        stns = sub["station_code"].astype(str).nunique() if "station_code" in sub.columns else 0
        day_m = assign_day_night_mask(sub).to_numpy(dtype=bool)
        q25, q50, q75, q90, q95 = np.percentile(y, [25, 50, 75, 90, 95])
        out: Dict[str, Any] = {
            "n": int(len(sub)),
            "n_day": int(day_m.sum()),
            "n_night": int((~day_m).sum()),
            "n_stations": int(stns),
            "date_min_utc": str(t.min()),
            "date_max_utc": str(t.max()),
            "pm25_mean": round(float(np.mean(y)), 3),
            "pm25_std": round(float(np.std(y)), 3),
            "pm25_median": round(float(q50), 3),
            "pm25_q25": round(float(q25), 3),
            "pm25_q75": round(float(q75), 3),
            "pm25_iqr": round(float(q75 - q25), 3),
            "pm25_p90": round(float(q90), 3),
            "pm25_p95": round(float(q95), 3),
            "pm25_max": round(float(np.max(y)), 2),
            "pct_ge_37_5": round(float(np.mean(y >= 37.5) * 100.0), 3),
            "pct_gt_75": round(float(np.mean(y > 75.0) * 100.0), 3),
            "pct_gt_150": round(float(np.mean(y > 150.0) * 100.0), 3),
        }
        for flag in ("cloud_occluded_flag", "imputed_flag", "temporal_delta_valid"):
            if flag in sub.columns:
                out[f"{flag}_pct"] = round(float(pd.to_numeric(sub[flag], errors="coerce").mean() * 100.0), 3)
        return out

    # Per-year breakdown (Air4Thai)
    per_year: Dict[str, Any] = {}
    years = ts_a4t.dt.year
    for y_val in sorted(years.dropna().unique()):
        sub_y = df_a4t[years == y_val]
        per_year[str(int(y_val))] = _dist_stats(sub_y)

    # Station overlap between Train and OOT 2026
    tr_stns = set(tr_a4t["station_code"].astype(str).unique())
    te_stns = set(te_a4t["station_code"].astype(str).unique())
    overlap_stns = tr_stns & te_stns
    brand_new_oot_stns = te_stns - tr_stns
    train_only_stns = tr_stns - te_stns
    new_oot_rows = int(te_a4t["station_code"].astype(str).isin(brand_new_oot_stns).sum())

    # Feature missingness & weather_source breakdown
    fs_cols = FEATURE_SET_MAP.get(feature_set, FEATURE_SET_MAP["full_ecmwf"])
    present_cols = [c for c in fs_cols if c in df_a4t.columns]
    missing_rates = {
        c: round(float(pd.to_numeric(df_a4t[c], errors="coerce").isna().mean() * 100.0), 4)
        for c in present_cols
    }
    weather_sources = (
        {str(k): int(v) for k, v in df_a4t["weather_source"].fillna("legacy_or_missing").value_counts().to_dict().items()}
        if "weather_source" in df_a4t.columns
        else {"note": "weather_source column not present in matrix"}
    )
    provider_counts_all = (
        {str(k): int(v) for k, v in df_all["provider"].astype(str).value_counts().to_dict().items()}
        if "provider" in df_all.columns
        else {}
    )

    return {
        "split_date": split_date,
        "provider_counts_all_rows": provider_counts_all,
        "air4thai_train": _dist_stats(tr_a4t),
        "air4thai_oot": _dist_stats(te_a4t),
        "air4thai_per_year": per_year,
        "station_overlap": {
            "train_unique_stations": len(tr_stns),
            "oot_unique_stations": len(te_stns),
            "shared_stations": len(overlap_stns),
            "brand_new_oot_only_stations": len(brand_new_oot_stns),
            "brand_new_oot_only_rows": new_oot_rows,
            "train_only_retired_stations": len(train_only_stns),
        },
        "weather_source_breakdown_air4thai": weather_sources,
        "feature_missing_rate_pct_nonzero": {k: v for k, v in missing_rates.items() if v > 0.0},
        "n_features_checked": len(present_cols),
    }


# ==============================================================================
# PART 2: STRICT SPATIO-TEMPORAL HOLDOUT (CRITICAL 1 — ZERO RETRAINING!)
# ==============================================================================

def run_part2_spatiotemporal_holdout(
    tr_a4t: pd.DataFrame,
    te_a4t: pd.DataFrame,
    models_root: Path,
    feature_set: str,
    pollutant: str,
    target_col: str,
    cv: int = 3,
) -> Dict[str, Any]:
    """
    Uses exact GroupKFold station assignments (make_cv_splits) + per-fold `oot_preds`
    stored inside `fold_{k}.pt` to evaluate STRICT SPATIO-TEMPORAL GENERALIZATION
    (Unseen Station x Unseen Year 2026) with ZERO retraining.

    For any OOT 2026 row belonging to station `s`:
      - If `s` appeared in training Fold k's held-out validation set: predict using ONLY
        Fold k's checkpoint (which NEVER saw station `s` during training AND never saw 2026!).
      - If `s` is a brand-new 2026 station never seen in training at all: predict using the
        mean of all K fold checkpoints (none of which ever saw `s` or 2026!).
    """
    logger.info("=== [Part 2/5] Running Strict Spatio-Temporal Holdout (Fold-k Unseen Stations x 2026) ===")
    tr_day_mask = assign_day_night_mask(tr_a4t).to_numpy(dtype=bool)
    te_day_mask = assign_day_night_mask(te_a4t).to_numpy(dtype=bool)

    regime_masks = {
        "single24h": (np.ones(len(tr_a4t), dtype=bool), np.ones(len(te_a4t), dtype=bool)),
        "day": (tr_day_mask, te_day_mask),
        "night": (~tr_day_mask, ~te_day_mask),
    }

    # Precompute exact fold->heldout_stations map per regime
    regime_fold_station_maps: Dict[str, Dict[str, int]] = {}
    for regime_name, (tr_m, _) in regime_masks.items():
        tr_sub = tr_a4t.loc[tr_m].reset_index(drop=True)
        groups = derive_groups(tr_sub)
        splits = make_cv_splits(len(tr_sub), groups, cv=cv, seed=42)
        stn_to_fold: Dict[str, int] = {}
        stns_arr = tr_sub["station_code"].astype(str).to_numpy()
        for f_idx, (_, val_idx) in enumerate(splits):
            for s in np.unique(stns_arr[val_idx]):
                stn_to_fold[str(s)] = f_idx
        regime_fold_station_maps[regime_name] = stn_to_fold

    results: Dict[str, Any] = {}
    for suite, pipe_key, arch_key, input_mode, rel_subdir in PIPELINE_SPECS:
        if input_mode == "lag_gbdt":
            continue  # lag_gbdt stores ensemble OOF/OOT joblib, not per-fold .pt checkpoints

        pipe_res: Dict[str, Any] = {}
        dn_st_preds = np.full(len(te_a4t), np.nan, dtype=np.float32)
        dn_ens_preds = np.full(len(te_a4t), np.nan, dtype=np.float32)
        dn_ok = True

        for regime_name in ("single24h", "day", "night"):
            exp_dir = _find_exp_dir(models_root, rel_subdir, feature_set, "air4thai", regime_name, pollutant)
            if exp_dir is None:
                if regime_name in ("day", "night"):
                    dn_ok = False
                continue

            fold_ckpts = sorted(
                exp_dir.glob("fold_*.pt"),
                key=lambda p: int(p.stem.split("_")[1]) if p.stem.split("_")[1].isdigit() else 999,
            )
            if len(fold_ckpts) < cv:
                if regime_name in ("day", "night"):
                    dn_ok = False
                continue

            _, te_m = regime_masks[regime_name]
            te_sub = te_a4t.loc[te_m].reset_index(drop=True)
            y_te = te_sub[target_col].to_numpy(dtype=np.float32)
            te_stns = te_sub["station_code"].astype(str).to_numpy()
            stn_to_fold = regime_fold_station_maps[regime_name]

            fold_oot_list: List[np.ndarray] = []
            oof_val_maes: List[float] = []
            valid_ckpts = True
            for ck_p in fold_ckpts[:cv]:
                ck = _safe_torch_load(ck_p)
                op = np.asarray(ck.get("oot_preds", []), dtype=np.float32)
                if len(op) != len(te_sub):
                    logger.warning("  [%s|%s] Length mismatch in %s: %d vs %d", pipe_key, regime_name, ck_p.name, len(op), len(te_sub))
                    valid_ckpts = False
                    break
                fold_oot_list.append(op)
                if "best_val_mae" in ck:
                    oof_val_maes.append(round(float(ck["best_val_mae"]), 4))
                del ck
            if not valid_ckpts:
                if regime_name in ("day", "night"):
                    dn_ok = False
                continue

            fold_stack = np.stack(fold_oot_list, axis=0)  # (K, N_te)
            ens_oot = np.mean(fold_stack, axis=0)

            # Strict Spatio-Temporal Holdout prediction vector
            st_pred = np.empty(len(te_sub), dtype=np.float32)
            seen_in_any_fold = np.zeros(len(te_sub), dtype=bool)
            for i_row, s_code in enumerate(te_stns):
                fk = stn_to_fold.get(s_code, -1)
                if 0 <= fk < len(fold_oot_list):
                    st_pred[i_row] = fold_stack[fk, i_row]
                    seen_in_any_fold[i_row] = True
                else:
                    # Brand-new 2026 station never seen by ANY fold -> 3-fold mean is 100% unseen!
                    st_pred[i_row] = ens_oot[i_row]

            # Also compute OOF spatial metrics from oof_preds.parquet if present
            oof_pq = exp_dir / "oof_preds.parquet"
            oof_metrics = None
            if oof_pq.exists():
                df_oof = pd.read_parquet(oof_pq)
                oof_metrics = _basic_metrics(df_oof["y_true"].to_numpy(), df_oof["y_pred"].to_numpy())

            # Sub-metrics specifically on brand-new 2026 stations (if any exist)
            brand_new_mask = ~seen_in_any_fold
            brand_new_metrics = (
                _basic_metrics(y_te[brand_new_mask], st_pred[brand_new_mask])
                if brand_new_mask.any()
                else {"n": 0}
            )

            pipe_res[regime_name] = {
                "spatial_oof_unseen_stations": oof_metrics,
                "fold_val_maes": oof_val_maes,
                "temporal_oot_2026_ensemble": _basic_metrics(y_te, ens_oot),
                "strict_spatiotemporal_oot_2026_unseen_station": _basic_metrics(y_te, st_pred),
                "brand_new_2026_stations_only": brand_new_metrics,
            }

            if regime_name == "day":
                dn_st_preds[te_m] = st_pred
                dn_ens_preds[te_m] = ens_oot
            elif regime_name == "night":
                dn_st_preds[te_m] = st_pred
                dn_ens_preds[te_m] = ens_oot

        if dn_ok and np.isfinite(dn_st_preds).all():
            y_all = te_a4t[target_col].to_numpy(dtype=np.float32)
            pipe_res["day_night_stitched"] = {
                "temporal_oot_2026_ensemble": _basic_metrics(y_all, dn_ens_preds),
                "strict_spatiotemporal_oot_2026_unseen_station": _basic_metrics(y_all, dn_st_preds),
            }

        if pipe_res:
            results[f"{suite}__{pipe_key}"] = pipe_res
            s_ref = pipe_res.get("day_night_stitched") or pipe_res.get("single24h")
            if s_ref:
                logger.info(
                    "  [%s|%s] Temporal OOT MAE=%.3f | Strict Spatio-Temporal (Unseen Stn x 2026) MAE=%.3f (R2=%.4f)",
                    suite, pipe_key,
                    s_ref["temporal_oot_2026_ensemble"]["mae"],
                    s_ref["strict_spatiotemporal_oot_2026_unseen_station"]["mae"],
                    s_ref["strict_spatiotemporal_oot_2026_unseen_station"]["r2"],
                )

    return results


# ==============================================================================
# PART 3: AQI CONFUSION MATRIX, EXTREMES, QUANTILE CALIBRATION & SOUTH CAL
# ==============================================================================

def run_part3_aqi_extremes_quantiles(
    tr_a4t: pd.DataFrame,
    te_a4t: pd.DataFrame,
    models_root: Path,
    feature_set: str,
    pollutant: str,
    target_col: str,
) -> Dict[str, Any]:
    logger.info("=== [Part 3/5] Running AQI Confusion Matrix, Extremes, Quantile Calibration & South Calibration ===")
    te_day_mask = assign_day_night_mask(te_a4t).to_numpy(dtype=bool)
    tr_day_mask = assign_day_night_mask(tr_a4t).to_numpy(dtype=bool)

    lat_c = "lat" if "lat" in te_a4t.columns else "latitude"
    lon_c = "lon" if "lon" in te_a4t.columns else "longitude"
    te_regions = _assign_thailand_region(
        pd.to_numeric(te_a4t[lat_c], errors="coerce").to_numpy(),
        pd.to_numeric(te_a4t[lon_c], errors="coerce").to_numpy(),
    )
    tr_regions = _assign_thailand_region(
        pd.to_numeric(tr_a4t[lat_c], errors="coerce").to_numpy(),
        pd.to_numeric(tr_a4t[lon_c], errors="coerce").to_numpy(),
    )

    out_models: Dict[str, Any] = {}
    # Store stitched Day/Night OOT predictions to reconstruct Hybrid NNLS
    stitched_oot_by_pipe: Dict[str, np.ndarray] = {}
    stitched_oof_by_pipe: Dict[str, np.ndarray] = {}

    for suite, pipe_key, _, _, rel_subdir in PIPELINE_SPECS:
        # Check single24h and day/night stitched
        day_dir = _find_exp_dir(models_root, rel_subdir, feature_set, "air4thai", "day", pollutant)
        night_dir = _find_exp_dir(models_root, rel_subdir, feature_set, "air4thai", "night", pollutant)
        s24_dir = _find_exp_dir(models_root, rel_subdir, feature_set, "air4thai", "single24h", pollutant)

        # Evaluate Day/Night stitched if available
        if day_dir and night_dir and (day_dir / "oot_preds.parquet").exists() and (night_dir / "oot_preds.parquet").exists():
            d_oot = pd.read_parquet(day_dir / "oot_preds.parquet")
            n_oot = pd.read_parquet(night_dir / "oot_preds.parquet")
            if len(d_oot) == int(te_day_mask.sum()) and len(n_oot) == int((~te_day_mask).sum()):
                y_true = te_a4t[target_col].to_numpy(dtype=np.float32)
                y_pred = np.empty(len(te_a4t), dtype=np.float32)
                y_pred[te_day_mask] = d_oot["y_pred"].to_numpy(dtype=np.float32)
                y_pred[~te_day_mask] = n_oot["y_pred"].to_numpy(dtype=np.float32)
                stitched_oot_by_pipe[pipe_key] = y_pred

                rec: Dict[str, Any] = {
                    "metrics": _basic_metrics(y_true, y_pred),
                    "aqi_and_extremes": _aqi_confusion_and_extremes(y_true, y_pred),
                }

                # Quantile calibration + Split-Conformalized Quantile Regression (CQR, fit strictly on OOF!)
                if all(c in d_oot.columns and c in n_oot.columns for c in ("pred_p10", "pred_p50", "pred_p90")):
                    p10 = np.empty(len(te_a4t), dtype=np.float32)
                    p50 = np.empty(len(te_a4t), dtype=np.float32)
                    p90 = np.empty(len(te_a4t), dtype=np.float32)
                    p10[te_day_mask], p10[~te_day_mask] = d_oot["pred_p10"].to_numpy(), n_oot["pred_p10"].to_numpy()
                    p50[te_day_mask], p50[~te_day_mask] = d_oot["pred_p50"].to_numpy(), n_oot["pred_p50"].to_numpy()
                    p90[te_day_mask], p90[~te_day_mask] = d_oot["pred_p90"].to_numpy(), n_oot["pred_p90"].to_numpy()
                    qc_rec = _quantile_calibration_and_alerting(y_true, p10, p50, p90)
                    if (day_dir / "oof_preds.parquet").exists() and (night_dir / "oof_preds.parquet").exists():
                        d_oof_q = pd.read_parquet(day_dir / "oof_preds.parquet")
                        n_oof_q = pd.read_parquet(night_dir / "oof_preds.parquet")
                        if all(c in d_oof_q.columns and c in n_oof_q.columns for c in ("pred_p10", "pred_p90")) and len(d_oof_q) == int(tr_day_mask.sum()) and len(n_oof_q) == int((~tr_day_mask).sum()):
                            oof_yt = tr_a4t[target_col].to_numpy(dtype=np.float64)
                            oof_p10 = np.empty(len(tr_a4t), dtype=np.float64)
                            oof_p90 = np.empty(len(tr_a4t), dtype=np.float64)
                            oof_p10[tr_day_mask], oof_p10[~tr_day_mask] = d_oof_q["pred_p10"].to_numpy(), n_oof_q["pred_p10"].to_numpy()
                            oof_p90[tr_day_mask], oof_p90[~tr_day_mask] = d_oof_q["pred_p90"].to_numpy(), n_oof_q["pred_p90"].to_numpy()
                            scores = np.maximum(oof_p10 - oof_yt, oof_yt - oof_p90)
                            q_hat = float(np.quantile(scores, min(1.0, 0.80 * (1.0 + 1.0 / len(scores)))))
                            lo_c = np.clip(p10.astype(np.float64) - q_hat, 0.0, None)
                            hi_c = p90.astype(np.float64) + q_hat
                            yt_f = y_true.astype(np.float64)
                            qc_rec["split_conformal_cqr_80"] = {
                                "oof_q_hat": round(q_hat, 3),
                                "oot_coverage_before_pct": qc_rec["pi80_empirical_coverage_pct"],
                                "oot_coverage_after_pct": round(float(np.mean((yt_f >= lo_c) & (yt_f <= hi_c)) * 100.0), 2),
                                "oot_mean_width_before": qc_rec["pi80_mean_width"],
                                "oot_mean_width_after": round(float(np.mean(hi_c - lo_c)), 3),
                            }
                    rec["quantile_calibration"] = qc_rec

                # Post-hoc Southern Regional Bias Calibration (fit strictly on OOF South!)
                if (day_dir / "oof_preds.parquet").exists() and (night_dir / "oof_preds.parquet").exists():
                    d_oof = pd.read_parquet(day_dir / "oof_preds.parquet")
                    n_oof = pd.read_parquet(night_dir / "oof_preds.parquet")
                    if len(d_oof) == int(tr_day_mask.sum()) and len(n_oof) == int((~tr_day_mask).sum()):
                        oof_pred = np.empty(len(tr_a4t), dtype=np.float32)
                        oof_pred[tr_day_mask] = d_oof["y_pred"].to_numpy(dtype=np.float32)
                        oof_pred[~tr_day_mask] = n_oof["y_pred"].to_numpy(dtype=np.float32)
                        stitched_oof_by_pipe[pipe_key] = oof_pred

                        oof_south = tr_regions == "south"
                        oot_south = te_regions == "south"
                        if oof_south.any() and oot_south.any():
                            oof_yt_s = tr_a4t.loc[oof_south, target_col].to_numpy(dtype=np.float64)
                            oof_yp_s = oof_pred[oof_south].astype(np.float64)
                            # Zero-leakage affine + additive bias offset fit strictly on OOF South
                            south_bias = float(np.mean(oof_yp_s - oof_yt_s))
                            oot_yt_s = y_true[oot_south]
                            oot_yp_s_raw = y_pred[oot_south]
                            oot_yp_s_cal = np.clip(oot_yp_s_raw - south_bias, 0.0, None)
                            rec["south_posthoc_calibration"] = {
                                "oof_south_bias_offset": round(south_bias, 3),
                                "oot_south_before": _basic_metrics(oot_yt_s, oot_yp_s_raw),
                                "oot_south_after_offset": _basic_metrics(oot_yt_s, oot_yp_s_cal),
                            }

                out_models[f"{pipe_key}__day_night"] = rec

        # Also evaluate single24h for ST-SatGNN and VSN-TCN-Patch (top single models)
        if pipe_key in ("st_sat_gnn", "vsn_tcn_patch") and s24_dir and (s24_dir / "oot_preds.parquet").exists():
            s_oot = pd.read_parquet(s24_dir / "oot_preds.parquet")
            yt = s_oot["y_true"].to_numpy(dtype=np.float32)
            yp = s_oot["y_pred"].to_numpy(dtype=np.float32)
            s_rec: Dict[str, Any] = {
                "metrics": _basic_metrics(yt, yp),
                "aqi_and_extremes": _aqi_confusion_and_extremes(yt, yp),
            }
            if all(c in s_oot.columns for c in ("pred_p10", "pred_p50", "pred_p90")):
                p10_s, p50_s, p90_s = s_oot["pred_p10"].to_numpy(), s_oot["pred_p50"].to_numpy(), s_oot["pred_p90"].to_numpy()
                qc_s = _quantile_calibration_and_alerting(yt, p10_s, p50_s, p90_s)
                if (s24_dir / "oof_preds.parquet").exists():
                    s_oof = pd.read_parquet(s24_dir / "oof_preds.parquet")
                    if all(c in s_oof.columns for c in ("y_true", "pred_p10", "pred_p90")):
                        oyt = s_oof["y_true"].to_numpy(dtype=np.float64)
                        op10 = s_oof["pred_p10"].to_numpy(dtype=np.float64)
                        op90 = s_oof["pred_p90"].to_numpy(dtype=np.float64)
                        sc = np.maximum(op10 - oyt, oyt - op90)
                        qh = float(np.quantile(sc, min(1.0, 0.80 * (1.0 + 1.0 / len(sc)))))
                        lo_c = np.clip(p10_s.astype(np.float64) - qh, 0.0, None)
                        hi_c = p90_s.astype(np.float64) + qh
                        yt_f = yt.astype(np.float64)
                        qc_s["split_conformal_cqr_80"] = {
                            "oof_q_hat": round(qh, 3),
                            "oot_coverage_before_pct": qc_s["pi80_empirical_coverage_pct"],
                            "oot_coverage_after_pct": round(float(np.mean((yt_f >= lo_c) & (yt_f <= hi_c)) * 100.0), 2),
                            "oot_mean_width_before": qc_s["pi80_mean_width"],
                            "oot_mean_width_after": round(float(np.mean(hi_c - lo_c)), 3),
                        }
                s_rec["quantile_calibration"] = qc_s
            out_models[f"{pipe_key}__single24h"] = s_rec

    # Reconstruct Hybrid DL + Lag-GBDT NNLS (Day/Night) directly from available base parquets
    avail_w = {k: w for k, w in DEFAULT_HYBRID_NNLS_DN_WEIGHTS.items() if k in stitched_oot_by_pipe}
    if len(avail_w) == len(DEFAULT_HYBRID_NNLS_DN_WEIGHTS):
        w_sum = sum(avail_w.values())
        y_true = te_a4t[target_col].to_numpy(dtype=np.float32)
        hyb_oot = sum((w / w_sum) * stitched_oot_by_pipe[k] for k, w in avail_w.items())
        hyb_rec: Dict[str, Any] = {
            "weights_used": avail_w,
            "metrics": _basic_metrics(y_true, hyb_oot),
            "aqi_and_extremes": _aqi_confusion_and_extremes(y_true, hyb_oot),
        }
        if all(k in stitched_oof_by_pipe for k in avail_w):
            hyb_oof = sum((w / w_sum) * stitched_oof_by_pipe[k] for k, w in avail_w.items())
            oof_south = tr_regions == "south"
            oot_south = te_regions == "south"
            if oof_south.any() and oot_south.any():
                s_bias = float(np.mean(hyb_oof[oof_south] - tr_a4t.loc[oof_south, target_col].to_numpy(dtype=np.float64)))
                hyb_rec["south_posthoc_calibration"] = {
                    "oof_south_bias_offset": round(s_bias, 3),
                    "oot_south_before": _basic_metrics(y_true[oot_south], hyb_oot[oot_south]),
                    "oot_south_after_offset": _basic_metrics(y_true[oot_south], np.clip(hyb_oot[oot_south] - s_bias, 0.0, None)),
                }
        out_models["hybrid_dl_lag_gbdt_nnls__day_night"] = hyb_rec
        logger.info(
            "  [Hybrid NNLS D/N] OOT MAE=%.3f | AQI=%.2f%% | HR Recall=%.2f%% | HR Prec=%.2f%%",
            hyb_rec["metrics"]["mae"],
            hyb_rec["metrics"]["aqi_acc_pct"],
            hyb_rec["metrics"]["high_risk_recall_pct"],
            hyb_rec["metrics"]["high_risk_precision_pct"],
        )

    return out_models


# ==============================================================================
# PART 4: ST-SatGNN UPWIND COUNTERFACTUAL & WIND-ALIGNMENT AUDIT (CRITICAL 3)
# ==============================================================================

def run_part4_st_sat_gnn_upwind_audit(
    tr_a4t: pd.DataFrame,
    te_a4t: pd.DataFrame,
    models_root: Path,
    feature_set: str,
    pollutant: str,
    target_col: str,
    device_str: str = "auto",
    batch_size: int = 512,
    max_samples: int = 0,
    seed: int = 42,
) -> Dict[str, Any]:
    import torch
    from torch.utils.data import DataLoader

    logger.info("=== [Part 4/5] Running ST-SatGNN Upwind Graph Counterfactual & Wind-Alignment Audit ===")
    device = resolve_device(device_str)
    amp_dtype = resolve_amp_dtype(device, use_amp=True)
    use_amp = amp_dtype is not None and device.type == "cuda"

    fs_schema = FEATURE_SET_MAP[feature_set]
    active_cols = resolve_active_feature_columns(tr_a4t, fs_schema)
    roles = split_feature_roles(active_cols)
    dyn_cols, stat_cols = roles["dynamic_cols"], roles["static_cols"]

    oot_tl, oot_graph, oot_orig_pos_all = _build_st_oot_pack(
        train_df_24h=tr_a4t,
        test_df_24h=te_a4t,
        dynamic_cols=dyn_cols,
        static_cols=stat_cols,
        target_col=target_col,
        seq_len=17,
        cadence_hours=3.0,
        k_neighbors=6,
        max_dist_km=250.0,
        nbr_lag_hours=DEFAULT_NBR_LAG_HOURS,
    )

    te_day_mask = assign_day_night_mask(te_a4t).to_numpy(dtype=bool)
    regimes = {
        "single24h": np.ones(len(te_a4t), dtype=bool),
        "day": te_day_mask,
        "night": ~te_day_mask,
    }

    has_wind = "wind_u10" in te_a4t.columns and "wind_v10" in te_a4t.columns
    rng = np.random.default_rng(seed)
    results: Dict[str, Any] = {}

    for regime_name, te_m in regimes.items():
        exp_dir = _find_exp_dir(models_root, "dl_v2/st_sat_gnn", feature_set, "air4thai", regime_name, pollutant)
        if exp_dir is None:
            continue
        fold_ckpts = sorted(
            exp_dir.glob("fold_*.pt"),
            key=lambda p: int(p.stem.split("_")[1]) if p.stem.split("_")[1].isdigit() else 999,
        )
        if not fold_ckpts:
            continue

        te_pos = np.flatnonzero(te_m)
        if max_samples > 0 and len(te_pos) > max_samples:
            te_pos = np.sort(rng.choice(te_pos, size=max_samples, replace=False))

        oot_tl_idx = oot_tl.map_orig_positions_to_timeline(oot_orig_pos_all[te_pos])
        y_te = te_a4t.iloc[te_pos][target_col].to_numpy(dtype=np.float32)

        # Wind vectors at self-station (t=0h) for upwind alignment check
        u10 = pd.to_numeric(te_a4t.iloc[te_pos]["wind_u10"], errors="coerce").to_numpy(dtype=np.float32) if has_wind else None
        v10 = pd.to_numeric(te_a4t.iloc[te_pos]["wind_v10"], errors="coerce").to_numpy(dtype=np.float32) if has_wind else None

        conditions = ("true_graph", "random_neighbors", "flipped_azimuth", "zero_elev_diff", "no_neighbors")
        pred_sums = {c: np.zeros(len(te_pos), dtype=np.float64) for c in conditions}
        sp_attn_sum = np.zeros((len(te_pos), oot_graph.k_neighbors), dtype=np.float64)
        edge_ref = np.zeros((len(te_pos), oot_graph.k_neighbors, 6), dtype=np.float32)
        nbr_valid_ref = np.zeros((len(te_pos), oot_graph.k_neighbors), dtype=np.float32)

        # Fixed deterministic random permutation for random_neighbors across folds
        rand_perm = rng.permutation(len(te_pos))

        for f_idx, ck_p in enumerate(fold_ckpts):
            ck = _safe_torch_load(ck_p)
            loss_name = ck.get("loss_name", "pinball")
            quantiles = tuple(ck.get("quantiles", DEFAULT_QUANTILES))
            dyn_scaler = FoldFeatureScaler.from_state_dict(ck["scalers"]["dyn_scaler"])
            st_sc = ck["scalers"].get("stat_scaler")
            stat_scaler = FoldFeatureScaler.from_state_dict(st_sc) if st_sc else None

            oot_dyn_s, oot_stat_s = build_scaled_timeline_arrays(oot_tl, dyn_scaler, stat_scaler)
            ds = SpatioTemporalSatDataset(
                dyn_scaled=oot_dyn_s,
                stat_scaled=oot_stat_s,
                lookback_indices=oot_tl.lookback_indices,
                lookback_mask=oot_tl.lookback_mask,
                targets=oot_tl.targets,
                graph_index=oot_graph,
                sample_timeline_indices=oot_tl_idx,
                training=False,
            )
            loader = DataLoader(ds, batch_size=batch_size, shuffle=False, num_workers=0)

            model = SpatioTemporalSatGNN(**ck["model_kwargs"]).to(device)
            model.load_state_dict(ck["model_state_dict"])
            model.eval()

            offset = 0
            with torch.no_grad():
                for batch in loader:
                    xd, xs, xm, xn, nm, ef, _ = batch
                    bsz = xd.shape[0]
                    sl = slice(offset, offset + bsz)

                    xd_d = xd.to(device)
                    xs_d = xs.to(device)
                    xm_d = xm.to(device)
                    xn_d = xn.to(device)
                    nm_d = nm.to(device)
                    ef_d = ef.to(device)

                    # 1) True graph + extract spatial attention
                    with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                        out_true, expl = model(xd_d, xs_d, xm_d, xn_d, nm_d, ef_d, return_explain=True)
                    pt_true, _ = extract_point_and_aux_predictions(out_true.float(), loss_name=loss_name, quantiles=quantiles)
                    pred_sums["true_graph"][sl] += pt_true.cpu().numpy()
                    sp_attn_sum[sl] += expl["spatial_attention"].float().cpu().numpy()
                    if f_idx == 0:
                        edge_ref[sl] = ef.numpy()
                        nbr_valid_ref[sl] = (nm.max(dim=-1).values > 0.5).float().numpy()

                    # 2) Random neighbors (within-batch cyclic/random roll across samples)
                    perm_b = torch.roll(torch.arange(bsz, device=device), shifts=max(1, bsz // 3))
                    with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                        out_rnd = model(xd_d, xs_d, xm_d, xn_d[perm_b], nm_d[perm_b], ef_d[perm_b])
                    pt_rnd, _ = extract_point_and_aux_predictions(out_rnd.float(), loss_name=loss_name, quantiles=quantiles)
                    pred_sums["random_neighbors"][sl] += pt_rnd.cpu().numpy()

                    # 3) Flipped azimuth (negate dx, dy, sin_az, cos_az -> indices 0, 1, 3, 4)
                    ef_flip = ef_d.clone()
                    ef_flip[:, :, [0, 1, 3, 4]] = -ef_flip[:, :, [0, 1, 3, 4]]
                    with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                        out_flip = model(xd_d, xs_d, xm_d, xn_d, nm_d, ef_flip)
                    pt_flip, _ = extract_point_and_aux_predictions(out_flip.float(), loss_name=loss_name, quantiles=quantiles)
                    pred_sums["flipped_azimuth"][sl] += pt_flip.cpu().numpy()

                    # 4) Zero elevation diff (d_elev -> index 5 = 0)
                    ef_zel = ef_d.clone()
                    ef_zel[:, :, 5] = 0.0
                    with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                        out_zel = model(xd_d, xs_d, xm_d, xn_d, nm_d, ef_zel)
                    pt_zel, _ = extract_point_and_aux_predictions(out_zel.float(), loss_name=loss_name, quantiles=quantiles)
                    pred_sums["zero_elev_diff"][sl] += pt_zel.cpu().numpy()

                    # 5) No neighbors (all masked)
                    with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                        out_no = model(xd_d, xs_d, xm_d, torch.zeros_like(xn_d), torch.zeros_like(nm_d), torch.zeros_like(ef_d))
                    pt_no, _ = extract_point_and_aux_predictions(out_no.float(), loss_name=loss_name, quantiles=quantiles)
                    pred_sums["no_neighbors"][sl] += pt_no.cpu().numpy()

                    offset += bsz

            del model, ck, oot_dyn_s, oot_stat_s, ds, loader
            gc.collect()
            if device.type == "cuda":
                torch.cuda.empty_cache()

        n_folds = float(len(fold_ckpts))
        base_m = _basic_metrics(y_te, pred_sums["true_graph"] / n_folds)
        cf_summary = {}
        for c in conditions:
            m = _basic_metrics(y_te, pred_sums[c] / n_folds)
            m["delta_mae_vs_true"] = round(m["mae"] - base_m["mae"], 4)
            m["delta_r2_vs_true"] = round(m["r2"] - base_m["r2"], 4)
            cf_summary[c] = m

        # Upwind vs Downwind Attention Alignment Analysis
        wind_align: Dict[str, Any] = {}
        if has_wind and u10 is not None and v10 is not None:
            sp_attn = (sp_attn_sum / n_folds).astype(np.float64)  # (N, K)
            wspd = np.sqrt(u10 ** 2 + v10 ** 2)  # (N,)
            # edge_ref[..., 3]=sin_az, [..., 4]=cos_az points self -> nbr
            # Transport direction nbr -> self is (-sin_az, -cos_az)
            sin_az = edge_ref[:, :, 3].astype(np.float64)
            cos_az = edge_ref[:, :, 4].astype(np.float64)
            u_exp = u10[:, None].astype(np.float64)
            v_exp = v10[:, None].astype(np.float64)
            w_exp = np.maximum(wspd[:, None].astype(np.float64), 1e-6)
            upwind_cos = (-sin_az * u_exp - cos_az * v_exp) / w_exp  # +1 = strictly upwind, -1 = downwind

            for tag, min_wspd in (("all_wind_ge_0.5ms", 0.5), ("moderate_wind_ge_2.5ms", 2.5)):
                valid_e = (nbr_valid_ref > 0.5) & (wspd[:, None] >= min_wspd) & np.isfinite(upwind_cos) & np.isfinite(sp_attn)
                up_m = valid_e & (upwind_cos > 0.5)
                cross_m = valid_e & (np.abs(upwind_cos) <= 0.5)
                down_m = valid_e & (upwind_cos < -0.5)
                up_vals = sp_attn[up_m]
                cr_vals = sp_attn[cross_m]
                dn_vals = sp_attn[down_m]
                if len(up_vals) > 10 and len(dn_vals) > 10:
                    t_stat, p_val = stats.ttest_ind(up_vals, dn_vals, equal_var=False)
                    r_corr, r_p = stats.pearsonr(upwind_cos[valid_e], sp_attn[valid_e])
                    wind_align[tag] = {
                        "n_upwind_edges": int(len(up_vals)),
                        "n_crosswind_edges": int(len(cr_vals)),
                        "n_downwind_edges": int(len(dn_vals)),
                        "mean_attn_upwind": round(float(np.mean(up_vals)), 5),
                        "mean_attn_crosswind": round(float(np.mean(cr_vals)), 5) if len(cr_vals) else None,
                        "mean_attn_downwind": round(float(np.mean(dn_vals)), 5),
                        "upwind_minus_downwind": round(float(np.mean(up_vals) - np.mean(dn_vals)), 5),
                        "upwind_over_downwind_ratio": round(float(np.mean(up_vals) / max(1e-9, float(np.mean(dn_vals)))), 4),
                        "welch_t_stat": round(float(t_stat), 3),
                        "welch_p_value": float(f"{p_val:.3e}"),
                        "pearson_r_cos_vs_attn": round(float(r_corr), 4),
                    }

        results[regime_name] = {
            "n_evaluated": int(len(te_pos)),
            "counterfactuals": cf_summary,
            "wind_alignment_attention": wind_align,
        }
        logger.info(
            "  [ST-SatGNN|%s] True=%.3f | RandomNbr=%.3f (%+.3f) | FlipAz=%.3f (%+.3f) | ZeroElev=%.3f (%+.3f) | NoNbr=%.3f (%+.3f)",
            regime_name,
            cf_summary["true_graph"]["mae"],
            cf_summary["random_neighbors"]["mae"], cf_summary["random_neighbors"]["delta_mae_vs_true"],
            cf_summary["flipped_azimuth"]["mae"], cf_summary["flipped_azimuth"]["delta_mae_vs_true"],
            cf_summary["zero_elev_diff"]["mae"], cf_summary["zero_elev_diff"]["delta_mae_vs_true"],
            cf_summary["no_neighbors"]["mae"], cf_summary["no_neighbors"]["delta_mae_vs_true"],
        )

    return results


# ==============================================================================
# PART 5: EXTERNAL ZERO-SHOT VALIDATION ON AIRGRADIENT OOT 2026
# ==============================================================================

def run_part5_external_airgradient(
    df_all: pd.DataFrame,
    tr_a4t: pd.DataFrame,
    models_root: Path,
    feature_set: str,
    pollutant: str,
    target_col: str,
    split_date: str,
    device_str: str = "auto",
    batch_size: int = 512,
) -> Dict[str, Any]:
    import torch
    from torch.utils.data import DataLoader
    from src.models.dl.datasets import CausalSequenceDataset

    logger.info("=== [Part 5/5] Running External Cross-Network Validation (Air4Thai -> AirGradient OOT 2026) ===")
    df_ag = filter_provider(df_all, "AirGradient").copy()
    if df_ag.empty:
        return {"status": "no_airgradient_rows_in_matrix"}

    ts_ag = get_timestamp_utc_series(df_ag)
    split_ts = pd.to_datetime(split_date, utc=True)
    tr_ag = df_ag[ts_ag < split_ts].copy().reset_index(drop=True)
    te_ag = df_ag[ts_ag >= split_ts].copy().reset_index(drop=True)
    if te_ag.empty:
        return {"status": "no_airgradient_oot_rows"}

    device = resolve_device(device_str)
    amp_dtype = resolve_amp_dtype(device, use_amp=True)
    use_amp = amp_dtype is not None and device.type == "cuda"

    fs_schema = FEATURE_SET_MAP[feature_set]
    active_cols = resolve_active_feature_columns(tr_a4t, fs_schema)
    roles = split_feature_roles(active_cols)
    dyn_cols, stat_cols = roles["dynamic_cols"], roles["static_cols"]

    ag_tl, ag_graph, ag_orig_pos_all = _build_st_oot_pack(
        train_df_24h=tr_ag,
        test_df_24h=te_ag,
        dynamic_cols=dyn_cols,
        static_cols=stat_cols,
        target_col=target_col,
        seq_len=17,
        cadence_hours=3.0,
        k_neighbors=6,
        max_dist_km=250.0,
        nbr_lag_hours=DEFAULT_NBR_LAG_HOURS,
    )

    ag_day_mask = assign_day_night_mask(te_ag).to_numpy(dtype=bool)
    y_ag = te_ag[target_col].to_numpy(dtype=np.float32)
    out: Dict[str, Any] = {
        "airgradient_oot_n": int(len(te_ag)),
        "airgradient_oot_stations": int(te_ag["station_code"].astype(str).nunique()) if "station_code" in te_ag.columns else 0,
        "airgradient_obs_mean": round(float(np.mean(y_ag)), 3),
        "airgradient_obs_median": round(float(np.median(y_ag)), 3),
        "models": {},
    }

    # Evaluate top representative Air4Thai-trained DL models zero-shot on AirGradient OOT 2026
    target_pipes = [
        ("v2", "st_sat_gnn", "st_sat_gnn", "spatiotemporal_graph", "dl_v2/st_sat_gnn"),
        ("v2", "vsn_tcn_patch", "vsn_tcn_patch", "sequence", "dl_v2/vsn_tcn_patch"),
        ("v2", "ir_pinball", "temporal_ir_net", "sequence", "dl_v2/ir_pinball"),
    ]

    for _, pipe_key, arch_key, input_mode, rel_subdir in target_pipes:
        exp_dir = _find_exp_dir(models_root, rel_subdir, feature_set, "air4thai", "single24h", pollutant)
        if exp_dir is None:
            continue
        fold_ckpts = sorted(
            exp_dir.glob("fold_*.pt"),
            key=lambda p: int(p.stem.split("_")[1]) if p.stem.split("_")[1].isdigit() else 999,
        )
        if not fold_ckpts:
            continue

        tl_idx = ag_tl.map_orig_positions_to_timeline(ag_orig_pos_all)
        pred_sum = np.zeros(len(te_ag), dtype=np.float64)

        for ck_p in fold_ckpts:
            ck = _safe_torch_load(ck_p)
            loss_name = ck.get("loss_name", "pinball")
            quantiles = tuple(ck.get("quantiles", DEFAULT_QUANTILES))
            dyn_scaler = FoldFeatureScaler.from_state_dict(ck["scalers"]["dyn_scaler"])
            st_sc = ck["scalers"].get("stat_scaler")
            stat_scaler = FoldFeatureScaler.from_state_dict(st_sc) if st_sc else None
            ag_dyn_s, ag_stat_s = build_scaled_timeline_arrays(ag_tl, dyn_scaler, stat_scaler)

            if input_mode == "spatiotemporal_graph":
                ds = SpatioTemporalSatDataset(
                    dyn_scaled=ag_dyn_s, stat_scaled=ag_stat_s,
                    lookback_indices=ag_tl.lookback_indices, lookback_mask=ag_tl.lookback_mask,
                    targets=ag_tl.targets, graph_index=ag_graph,
                    sample_timeline_indices=tl_idx, training=False,
                )
                model = SpatioTemporalSatGNN(**ck["model_kwargs"]).to(device)
            else:
                ds = CausalSequenceDataset(
                    dyn_scaled=ag_dyn_s, stat_scaled=ag_stat_s,
                    lookback_indices=ag_tl.lookback_indices, lookback_mask=ag_tl.lookback_mask,
                    targets=ag_tl.targets, sample_timeline_indices=tl_idx, training=False,
                )
                model = build_dl_model(arch_key, ck["model_kwargs"]).to(device)

            model.load_state_dict(ck["model_state_dict"])
            model.eval()
            loader = DataLoader(ds, batch_size=batch_size, shuffle=False, num_workers=0)

            preds_f = []
            with torch.no_grad():
                for batch in loader:
                    with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                        if input_mode == "spatiotemporal_graph":
                            xd, xs, xm, xn, nm, ef, _ = batch
                            raw = model(xd.to(device), xs.to(device), xm.to(device), xn.to(device), nm.to(device), ef.to(device))
                        else:
                            xd, xs, xm, _ = batch
                            raw = model(xd.to(device), xs.to(device), xm.to(device))
                    pt, _ = extract_point_and_aux_predictions(raw.float(), loss_name=loss_name, quantiles=quantiles)
                    preds_f.append(pt.cpu().numpy())
            pred_sum += np.concatenate(preds_f, axis=0)
            del model, ck, ag_dyn_s, ag_stat_s, ds, loader
            gc.collect()
            if device.type == "cuda":
                torch.cuda.empty_cache()

        yp = (pred_sum / len(fold_ckpts)).astype(np.float32)
        out["models"][f"{pipe_key}__single24h"] = {
            "all": _basic_metrics(y_ag, yp),
            "day": _basic_metrics(y_ag[ag_day_mask], yp[ag_day_mask]),
            "night": _basic_metrics(y_ag[~ag_day_mask], yp[~ag_day_mask]),
        }
        logger.info(
            "  [External AirGradient|%s] MAE=%.3f | R2=%.4f | r=%.4f | Bias=%+.2f",
            pipe_key,
            out["models"][f"{pipe_key}__single24h"]["all"]["mae"],
            out["models"][f"{pipe_key}__single24h"]["all"]["r2"],
            out["models"][f"{pipe_key}__single24h"]["all"]["pearson_r"],
            out["models"][f"{pipe_key}__single24h"]["all"]["mean_bias"],
        )

    return out


# ==============================================================================
# PART 6: ECMWF FORECAST-ERROR SENSITIVITY STRESS TEST (OPERATIONAL NWP ROBUSTNESS)
# ==============================================================================

def run_part6_ecmwf_forecast_noise_stress_test(
    tr_a4t: pd.DataFrame,
    te_a4t: pd.DataFrame,
    models_root: Path,
    feature_set: str,
    pollutant: str,
    target_col: str,
    device_str: str = "auto",
    batch_size: int = 512,
    seed: int = 42,
) -> Dict[str, Any]:
    """
    Zero-retraining operational NWP sensitivity test: injects realistic 6h / 12h / 24h
    ECMWF HRES forecast-error Gaussian perturbations into OOT meteorological fields
    (Temp, Dewpoint, Wind u/v, BLH relative %, Pressure, Humidity) and recomputes
    derived thermodynamic indices before running inference on saved ST-SatGNN checkpoints.
    """
    import torch
    from torch.utils.data import DataLoader

    if feature_set != "full_ecmwf":
        return {"status": "skipped_not_full_ecmwf"}

    logger.info("=== [Part 6/6] Running ECMWF Operational Forecast-Noise Sensitivity Stress Test ===")
    exp_dir = _find_exp_dir(models_root, "dl_v2/st_sat_gnn", feature_set, "air4thai", "single24h", pollutant)
    if exp_dir is None:
        return {"status": "st_sat_gnn_single24h_not_found"}
    fold_ckpts = sorted(
        exp_dir.glob("fold_*.pt"),
        key=lambda p: int(p.stem.split("_")[1]) if p.stem.split("_")[1].isdigit() else 999,
    )
    if not fold_ckpts:
        return {"status": "no_fold_checkpoints"}

    device = resolve_device(device_str)
    amp_dtype = resolve_amp_dtype(device, use_amp=True)
    use_amp = amp_dtype is not None and device.type == "cuda"

    fs_schema = FEATURE_SET_MAP[feature_set]
    active_cols = resolve_active_feature_columns(tr_a4t, fs_schema)
    roles = split_feature_roles(active_cols)
    dyn_cols, stat_cols = roles["dynamic_cols"], roles["static_cols"]

    # Realistic ECMWF HRES short-range forecast-error standard deviations
    noise_tiers = {
        "clean_archive": {},
        "hres_6h_noise": {"temp_c": 0.5, "dew_c": 0.7, "wind_ms": 0.6, "blh_rel": 0.12, "pres_hpa": 0.4, "rh_pct": 3.0},
        "hres_12h_noise": {"temp_c": 1.0, "dew_c": 1.3, "wind_ms": 1.1, "blh_rel": 0.20, "pres_hpa": 0.8, "rh_pct": 5.5},
        "hres_24h_severe": {"temp_c": 1.6, "dew_c": 2.0, "wind_ms": 1.7, "blh_rel": 0.30, "pres_hpa": 1.3, "rh_pct": 8.5},
    }

    y_te = te_a4t[target_col].to_numpy(dtype=np.float32)
    out: Dict[str, Any] = {}
    base_mae: Optional[float] = None

    for tier_name, spec in noise_tiers.items():
        te_pert = te_a4t.copy()
        if spec:
            rng = np.random.default_rng(seed + abs(hash(tier_name)) % 10000)
            n = len(te_pert)
            if "temp_2m_c" in te_pert.columns:
                te_pert["temp_2m_c"] = pd.to_numeric(te_pert["temp_2m_c"], errors="coerce") + rng.normal(0.0, spec["temp_c"], n)
            if "dewpoint_2m_c" in te_pert.columns:
                te_pert["dewpoint_2m_c"] = pd.to_numeric(te_pert["dewpoint_2m_c"], errors="coerce") + rng.normal(0.0, spec["dew_c"], n)
            if "wind_u10" in te_pert.columns and "wind_v10" in te_pert.columns:
                u = pd.to_numeric(te_pert["wind_u10"], errors="coerce").to_numpy(dtype=np.float64) + rng.normal(0.0, spec["wind_ms"], n)
                v = pd.to_numeric(te_pert["wind_v10"], errors="coerce").to_numpy(dtype=np.float64) + rng.normal(0.0, spec["wind_ms"], n)
                te_pert["wind_u10"] = u.astype(np.float32)
                te_pert["wind_v10"] = v.astype(np.float32)
                if "wind_speed_10m" in te_pert.columns:
                    te_pert["wind_speed_10m"] = np.sqrt(u ** 2 + v ** 2).astype(np.float32)
            if "blh_m" in te_pert.columns:
                blh = pd.to_numeric(te_pert["blh_m"], errors="coerce").to_numpy(dtype=np.float64)
                te_pert["blh_m"] = np.clip(blh * (1.0 + rng.normal(0.0, spec["blh_rel"], n)), 20.0, None).astype(np.float32)
            for pc in ("p_north", "p_south", "p_east", "p_west", "pressure_mean_surround"):
                if pc in te_pert.columns:
                    te_pert[pc] = pd.to_numeric(te_pert[pc], errors="coerce") + rng.normal(0.0, spec["pres_hpa"], n)
            if "humidity_mean_surround" in te_pert.columns:
                te_pert["humidity_mean_surround"] = np.clip(
                    pd.to_numeric(te_pert["humidity_mean_surround"], errors="coerce") + rng.normal(0.0, spec["rh_pct"], n),
                    0.0, 100.0,
                )
            te_pert = attach_ecmwf_derived_features(te_pert)

        oot_tl, oot_graph, oot_orig_pos = _build_st_oot_pack(
            train_df_24h=tr_a4t, test_df_24h=te_pert,
            dynamic_cols=dyn_cols, static_cols=stat_cols, target_col=target_col,
            seq_len=17, cadence_hours=3.0, k_neighbors=6, max_dist_km=250.0,
            nbr_lag_hours=DEFAULT_NBR_LAG_HOURS,
        )
        tl_idx = oot_tl.map_orig_positions_to_timeline(oot_orig_pos)
        pred_sum = np.zeros(len(te_a4t), dtype=np.float64)

        for ck_p in fold_ckpts:
            ck = _safe_torch_load(ck_p)
            loss_name = ck.get("loss_name", "pinball")
            quantiles = tuple(ck.get("quantiles", DEFAULT_QUANTILES))
            dyn_scaler = FoldFeatureScaler.from_state_dict(ck["scalers"]["dyn_scaler"])
            st_sc = ck["scalers"].get("stat_scaler")
            stat_scaler = FoldFeatureScaler.from_state_dict(st_sc) if st_sc else None
            oot_dyn_s, oot_stat_s = build_scaled_timeline_arrays(oot_tl, dyn_scaler, stat_scaler)
            ds = SpatioTemporalSatDataset(
                dyn_scaled=oot_dyn_s, stat_scaled=oot_stat_s,
                lookback_indices=oot_tl.lookback_indices, lookback_mask=oot_tl.lookback_mask,
                targets=oot_tl.targets, graph_index=oot_graph,
                sample_timeline_indices=tl_idx, training=False,
            )
            loader = DataLoader(ds, batch_size=batch_size, shuffle=False, num_workers=0)
            model = SpatioTemporalSatGNN(**ck["model_kwargs"]).to(device)
            model.load_state_dict(ck["model_state_dict"])
            model.eval()
            preds_f = []
            with torch.no_grad():
                for batch in loader:
                    xd, xs, xm, xn, nm, ef, _ = batch
                    with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                        raw = model(xd.to(device), xs.to(device), xm.to(device), xn.to(device), nm.to(device), ef.to(device))
                    pt, _ = extract_point_and_aux_predictions(raw.float(), loss_name=loss_name, quantiles=quantiles)
                    preds_f.append(pt.cpu().numpy())
            pred_sum += np.concatenate(preds_f, axis=0)
            del model, ck, oot_dyn_s, oot_stat_s, ds, loader
            gc.collect()
            if device.type == "cuda":
                torch.cuda.empty_cache()

        m = _basic_metrics(y_te, (pred_sum / len(fold_ckpts)).astype(np.float32))
        if base_mae is None:
            base_mae = m["mae"]
        m["delta_mae_vs_clean"] = round(m["mae"] - base_mae, 4)
        m["rel_mae_increase_pct"] = round((m["mae"] - base_mae) / max(base_mae, 1e-6) * 100.0, 2)
        m["noise_spec"] = spec
        out[tier_name] = m
        logger.info("  [ECMWF Noise|%s] MAE=%.4f (%+.4f, %+.2f%%) | R2=%.4f", tier_name, m["mae"], m["delta_mae_vs_clean"], m["rel_mae_increase_pct"], m["r2"])

    return out


# ==============================================================================
# MARKDOWN REPORT GENERATOR
# ==============================================================================

def _write_markdown_report(payload: Dict[str, Any], md_path: Path) -> None:
    lines: List[str] = [
        "# Paper Revision Diagnostics Report (Zero-Retraining Peer-Review Audit)",
        "",
        f"> Generated: `{payload['generated_at']}`",
        f"> Feature Set: `{payload['config']['feature_set']}` | Matrix: `{payload['config']['matrix_path']}`",
        "",
    ]

    # Part 1
    p1 = payload.get("part1_dataset_audit", {})
    if p1:
        lines += ["## 1. Complete Dataset Audit (Table 1/2 Replacement)", ""]
        tr, te = p1["air4thai_train"], p1["air4thai_oot"]
        lines += [
            "| Partition | Stations | N | Day / Night | Date Range (UTC) | PM2.5 Mean ± SD | Median (IQR) | P95 | >=37.5 (%) | >75 (%) | >150 (%) | Cloud (%) | Imputed (%) |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
            f"| Train | {tr.get('n_stations')} | {tr.get('n'):,} | {tr.get('n_day'):,} / {tr.get('n_night'):,} | `{tr.get('date_min_utc')}` .. `{tr.get('date_max_utc')}` | {tr.get('pm25_mean')} ± {tr.get('pm25_std')} | {tr.get('pm25_median')} ({tr.get('pm25_iqr')}) | {tr.get('pm25_p95')} | {tr.get('pct_ge_37_5')} | {tr.get('pct_gt_75')} | {tr.get('pct_gt_150')} | {tr.get('cloud_occluded_flag_pct')} | {tr.get('imputed_flag_pct')} |",
            f"| OOT 2026 | {te.get('n_stations')} | {te.get('n'):,} | {te.get('n_day'):,} / {te.get('n_night'):,} | `{te.get('date_min_utc')}` .. `{te.get('date_max_utc')}` | {te.get('pm25_mean')} ± {te.get('pm25_std')} | {te.get('pm25_median')} ({te.get('pm25_iqr')}) | {te.get('pm25_p95')} | {te.get('pct_ge_37_5')} | {te.get('pct_gt_75')} | {te.get('pct_gt_150')} | {te.get('cloud_occluded_flag_pct')} | {te.get('imputed_flag_pct')} |",
            "",
            f"- **Station Overlap**: `{p1['station_overlap']}`",
            f"- **weather_source Breakdown (Air4Thai)**: `{p1['weather_source_breakdown_air4thai']}`",
            "",
            "### Per-Year Breakdown (Air4Thai)",
            "| Year | Stations | N | PM2.5 Mean | Median | P95 | >=37.5 (%) | Cloud (%) | Imputed (%) |",
            "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
        for yr, st in sorted(p1.get("air4thai_per_year", {}).items()):
            lines.append(
                f"| {yr} | {st.get('n_stations')} | {st.get('n'):,} | {st.get('pm25_mean')} | {st.get('pm25_median')} | {st.get('pm25_p95')} | {st.get('pct_ge_37_5')} | {st.get('cloud_occluded_flag_pct')} | {st.get('imputed_flag_pct')} |"
            )
        lines.append("")

    # Part 2
    p2 = payload.get("part2_spatiotemporal_holdout", {})
    if p2:
        lines += [
            "## 2. Strict Spatio-Temporal Generalization (Unseen Station × Unseen Year 2026)",
            "",
            "| Pipeline | Regime | Spatial OOF MAE (Unseen Stn) | Temporal OOT MAE (2026 Ens) | **Strict Spatio-Temporal MAE** | **Strict ST R²** | **Strict ST r** |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
        for k, v in sorted(p2.items()):
            for reg in ("day_night_stitched", "single24h"):
                if reg not in v:
                    continue
                b = v[reg]
                oof_m = v.get("single24h", {}).get("spatial_oof_unseen_stations") or {}
                t_m = b["temporal_oot_2026_ensemble"]
                st_m = b["strict_spatiotemporal_oot_2026_unseen_station"]
                lines.append(
                    f"| `{k}` | `{reg}` | {oof_m.get('mae', '—')} | {t_m['mae']} | **{st_m['mae']}** | **{st_m['r2']}** | {st_m['pearson_r']} |"
                )
        lines.append("")

    # Part 3
    p3 = payload.get("part3_aqi_extremes_quantiles", {})
    if p3:
        lines += ["## 3. AQI Confusion Matrix, Extreme Events, Quantile Calibration & Southern Calibration", ""]
        for mkey in ("hybrid_dl_lag_gbdt_nnls__day_night", "st_sat_gnn__single24h", "st_sat_gnn__day_night", "vsn_tcn_patch__single24h"):
            if mkey not in p3:
                continue
            d = p3[mkey]
            lines.append(f"### Model: `{mkey}`")
            aqi = d["aqi_and_extremes"]
            lines += [
                "| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |",
                "| :--- | :---: | :---: | :---: | :---: | :---: |",
            ]
            for c in aqi["per_class"]:
                lines.append(f"| {c['label']} | {c['support']:,} | {c['predicted']:,} | {c['precision_pct']} | {c['recall_pct']} | {c['f1_pct']} |")
            lines += ["", "**Extreme Events**:"]
            for ek, ev in aqi["extremes"].items():
                lines.append(f"- `{ek}`: {ev}")
            if "quantile_calibration" in d:
                qc = d["quantile_calibration"]
                lines.append(f"- **Quantile Calibration (80% PI)**: Coverage=`{qc.get('pi80_empirical_coverage_pct')}%`, Mean Width=`{qc.get('pi80_mean_width')}`, Pinball=`{qc.get('mean_pinball_loss')}`")
                if "split_conformal_cqr_80" in qc:
                    cqr = qc["split_conformal_cqr_80"]
                    lines.append(f"- **Split-Conformal CQR (OOF q_hat={cqr['oof_q_hat']})**: Coverage `{cqr['oot_coverage_before_pct']}%` -> **`{cqr['oot_coverage_after_pct']}%`** | Width `{cqr['oot_mean_width_before']}` -> `{cqr['oot_mean_width_after']}`")
                lines.append(f"- **Upper-Quantile Alert Sweep (>=37.5)**: `{qc.get('upper_quantile_alert_sweep_ge_37_5')}`")
            if "south_posthoc_calibration" in d:
                sc = d["south_posthoc_calibration"]
                lines.append(f"- **South Post-Hoc Calibration (OOF offset={sc['oof_south_bias_offset']})**: Before MAE=`{sc['oot_south_before']['mae']}` (R²=`{sc['oot_south_before']['r2']}`, Bias=`{sc['oot_south_before']['mean_bias']}`) -> After MAE=`{sc['oot_south_after_offset']['mae']}` (R²=`{sc['oot_south_after_offset']['r2']}`, Bias=`{sc['oot_south_after_offset']['mean_bias']}`)")
            lines.append("")

    # Part 4
    p4 = payload.get("part4_st_sat_gnn_upwind_audit", {})
    if p4:
        lines += ["## 4. ST-SatGNN Upwind Graph Counterfactual Ablation & Wind Alignment", ""]
        for reg, rv in p4.items():
            lines += [
                f"### Regime: `{reg}` (N={rv['n_evaluated']:,})",
                "| Graph Condition | MAE | ΔMAE vs True | R² | ΔR² vs True |",
                "| :--- | :---: | :---: | :---: | :---: |",
            ]
            for ck, cv_m in rv["counterfactuals"].items():
                lines.append(f"| `{ck}` | {cv_m['mae']} | {cv_m['delta_mae_vs_true']:+.4f} | {cv_m['r2']} | {cv_m['delta_r2_vs_true']:+.4f} |")
            lines += ["", "**Wind-Alignment Attention Weights**:"]
            for wk, wv in rv.get("wind_alignment_attention", {}).items():
                lines.append(f"- `{wk}`: {wv}")
            lines.append("")

    # Part 5
    p5 = payload.get("part5_external_airgradient", {})
    if p5:
        lines += [
            "## 5. External Cross-Network Zero-Shot Validation (Air4Thai -> AirGradient OOT 2026)",
            "",
            f"- AirGradient OOT N=`{p5.get('airgradient_oot_n')}`, Stations=`{p5.get('airgradient_oot_stations')}`, Obs Mean=`{p5.get('airgradient_obs_mean')}`",
            "",
        ]
        for mk, mv in p5.get("models", {}).items():
            lines.append(f"- `{mk}`: All={mv['all']} | Day={mv['day']} | Night={mv['night']}")
        lines.append("")

    # Part 6
    p6 = payload.get("part6_ecmwf_forecast_noise", {})
    if p6 and "clean_archive" in p6:
        lines += [
            "## 6. ECMWF Operational Forecast-Noise Sensitivity Stress Test (`ST-SatGNN` Single 24h)",
            "",
            "| Perturbation Tier | OOT MAE | ΔMAE vs Archive | Rel. Δ (%) | OOT R² | AQI (%) |",
            "| :--- | :---: | :---: | :---: | :---: | :---: |",
        ]
        for tk, tv in p6.items():
            lines.append(f"| `{tk}` | {tv['mae']} | {tv['delta_mae_vs_clean']:+.4f} | {tv['rel_mae_increase_pct']:+.2f}% | {tv['r2']} | {tv['aqi_acc_pct']}% |")
        lines.append("")

    md_path.write_text("\n".join(lines), encoding="utf-8")


# ==============================================================================
# MAIN CLI
# ==============================================================================

def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Zero-retraining peer-review diagnostics for dust-nowcast-thailand paper.")
    p.add_argument("--dir-data", default=None, help="Root data directory (sets DUST_DATA_DIR).")
    p.add_argument("--dir-output", "--output-dir", dest="dir_output", default=None, help="Root outputs directory (sets DUST_OUTPUTS_DIR; auto-resolves pm25/models and pm25/reports).")
    p.add_argument("--matrix", default=None, help="Explicit path to unified_pm25_matrix.parquet.")
    p.add_argument("--models-dir", default=None, help="Explicit models directory containing day_night_dl/ and dl_v2/.")
    p.add_argument("--out-dir", default=None, help="Explicit output directory for JSON + Markdown report.")
    p.add_argument("--feature-set", default="full_ecmwf", choices=["pure_satellite", "full", "full_ecmwf"])
    p.add_argument("--pollutant", "--target", dest="pollutant", default="pm25", choices=["pm25", "pm10"])
    p.add_argument("--split-date", default="2026-01-01")
    p.add_argument("--cv", type=int, default=3)
    p.add_argument("--device", default="auto")
    p.add_argument("--batch-size", type=int, default=512)
    p.add_argument("--max-gnn-samples", type=int, default=0, help="0 = all OOT rows; >0 subsamples for fast CPU test.")
    p.add_argument("--skip-gnn-counterfactual", action="store_true")
    p.add_argument("--skip-external", action="store_true")
    p.add_argument("--skip-ecmwf-noise", action="store_true")
    p.add_argument("--only-quick-wins", action="store_true", help="Run only Part 3 (with CQR) + Part 6 (ECMWF forecast-noise stress test) in ~20s.")
    return p.parse_args()


def main() -> None:
    t0 = time.time()
    args = parse_args()
    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)

    matrix_path = resolve_matrix_path(args.pollutant, args.matrix)
    models_root = Path(args.models_dir) if args.models_dir else get_models_dir(args.pollutant)
    out_dir = Path(args.out_dir) if args.out_dir else (get_reports_dir(args.pollutant) / "paper_revision_diagnostics")
    out_dir.mkdir(parents=True, exist_ok=True)
    target_col = f"observed_{args.pollutant}"

    logger.info("Matrix: %s", matrix_path)
    logger.info("Models: %s", models_root)
    logger.info("Output: %s", out_dir)

    df_all = pd.read_parquet(matrix_path)
    df_all = df_all.dropna(subset=[target_col]).copy().reset_index(drop=True)
    df_all = resolve_dataset_providers(df_all, allowed_providers=AUTHORIZED_PROVIDERS)
    if args.feature_set == "full_ecmwf":
        df_all = attach_ecmwf_derived_features(df_all)

    split_ts = pd.to_datetime(args.split_date, utc=True)
    df_a4t = filter_provider(df_all, "Air4Thai").copy().reset_index(drop=True)
    ts_a4t = get_timestamp_utc_series(df_a4t)
    tr_a4t = df_a4t[ts_a4t < split_ts].copy().reset_index(drop=True)
    te_a4t = df_a4t[ts_a4t >= split_ts].copy().reset_index(drop=True)

    payload: Dict[str, Any] = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "config": {
            "matrix_path": str(matrix_path),
            "models_root": str(models_root),
            "feature_set": args.feature_set,
            "pollutant": args.pollutant,
            "split_date": args.split_date,
            "cv": args.cv,
        },
    }

    if not args.only_quick_wins:
        payload["part1_dataset_audit"] = run_part1_dataset_audit(df_all, target_col, args.split_date, args.feature_set)
        payload["part2_spatiotemporal_holdout"] = run_part2_spatiotemporal_holdout(
            tr_a4t, te_a4t, models_root, args.feature_set, args.pollutant, target_col, cv=args.cv
        )
    payload["part3_aqi_extremes_quantiles"] = run_part3_aqi_extremes_quantiles(
        tr_a4t, te_a4t, models_root, args.feature_set, args.pollutant, target_col
    )
    if not args.only_quick_wins and not args.skip_gnn_counterfactual:
        payload["part4_st_sat_gnn_upwind_audit"] = run_part4_st_sat_gnn_upwind_audit(
            tr_a4t, te_a4t, models_root, args.feature_set, args.pollutant, target_col,
            device_str=args.device, batch_size=args.batch_size, max_samples=args.max_gnn_samples,
        )
    if not args.only_quick_wins and not args.skip_external:
        payload["part5_external_airgradient"] = run_part5_external_airgradient(
            df_all, tr_a4t, models_root, args.feature_set, args.pollutant, target_col,
            split_date=args.split_date, device_str=args.device, batch_size=args.batch_size,
        )
    if not args.skip_ecmwf_noise:
        payload["part6_ecmwf_forecast_noise"] = run_part6_ecmwf_forecast_noise_stress_test(
            tr_a4t, te_a4t, models_root, args.feature_set, args.pollutant, target_col,
            device_str=args.device, batch_size=args.batch_size,
        )

    payload["elapsed_seconds"] = round(time.time() - t0, 1)
    suffix = "_quickwins" if args.only_quick_wins else ""
    json_path = out_dir / f"paper_revision_diagnostics_{args.feature_set}_{args.pollutant}{suffix}.json"
    md_path = out_dir / f"paper_revision_diagnostics_{args.feature_set}_{args.pollutant}{suffix}.md"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    _write_markdown_report(payload, md_path)
    logger.info("Done in %.1fs -> %s & %s", payload["elapsed_seconds"], json_path, md_path)


if __name__ == "__main__":
    main()
