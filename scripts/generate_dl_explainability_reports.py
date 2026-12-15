"""
Standalone Deep Learning Explainability & Attribution Report Generator
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Read-only post-hoc explainability engine over already-trained DL checkpoints from:
  - v1 suite (`scripts/benchmark_dl_day_night.py` -> <models_dir>/day_night_dl/)
      01. temporal_ir_net  02. tabm  03. itransformer  04. tft_lite
  - v2 suite (`scripts/benchmark_dl_v2.py`        -> <models_dir>/dl_v2/)
      01b. ir_pinball  01c. ir_hybrid  05. vsn_tcn_patch  06. ssm_gru_vsn  08. st_sat_gnn
      (07. lag_gbdt is detected and skipped gracefully when no tree estimators are stored.)

Exports per-model and cross-model interpretability artifacts (CSV + Markdown + PNG):
  1. Pure-PyTorch Expected Gradients (GradientSHAP) — K-fold ensemble averaged:
       - Global feature attribution (mean |SHAP|, mean signed SHAP, share, value-SHAP corr)
       - Physical feature-group attribution share
       - 48h Temporal Lag x Feature attribution heatmap (sequence models)
       - Context slices: Day vs Night, 5 Thai geographic regions, Normal vs High-Risk PM
       - ST-SatGNN component share: Self-Dynamic vs Self-Static vs Upwind Neighbors vs Edge
  2. Built-in Intrinsic Explanations (`forward(..., return_explain=True)`):
       - Dynamic & Static VSN weights (tft_lite, vsn_tcn_patch, ssm_gru_vsn)
       - 48h Temporal Attention profiles (overall / Day vs Night / High-Risk / Regional)
       - iTransformer Variate Readout & Cross-Variate Attention matrix
       - FiLM static topographic conditioning magnitude (gamma, beta) per region
       - ST-SatGNN Spatial Neighbor Attention concentration
  3. Exact K-Fold Ensemble Permutation Feature Importance (PFI) & Temporal/Spatial Ablation:
       - Physical Group PFI (delta MAE, delta RMSE, delta High-Risk Recall on OOT)
       - Single-Feature PFI (full 48h trajectory permuted for dynamic sequence features)
       - Temporal Horizon Ablation (masking -48h..-27h, -24h..-3h, and all history -> t0 only)
       - Spatial Neighbor Ablation for ST-SatGNN (zeroing upwind neighbor context)

Zero retraining required. Colab GPU/CPU ready with 1-fold-at-a-time VRAM management.

Usage (Google Colab / Local):
  # Auto-discover and explain ALL finished v1 + v2 DL models:
  python scripts/generate_dl_explainability_reports.py \
      --dir-data /content/drive/MyDrive/dust_project/data \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --pollutant pm25

  # Explain ONLY v2 models (or specific subset):
  python scripts/generate_dl_explainability_reports.py \
      --dir-data /content/drive/MyDrive/dust_project/data \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --suite v2 --models 05,06,08 --pollutant pm25
"""

from __future__ import annotations

import argparse
import gc
import json
import logging
import math
import os
import re
import sys
import time
from contextlib import nullcontext
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Early intercept for --dir-data / --dir-output BEFORE importing src.config.paths
for _i, _arg in enumerate(sys.argv):
    if _arg in ("--dir-data", "--data-dir") and _i + 1 < len(sys.argv):
        os.environ["DUST_DATA_DIR"] = str(Path(sys.argv[_i + 1]).resolve())
    elif _arg.startswith(("--dir-data=", "--data-dir=")):
        os.environ["DUST_DATA_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())
    elif _arg in ("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir") and _i + 1 < len(sys.argv):
        os.environ["DUST_OUTPUTS_DIR"] = str(Path(sys.argv[_i + 1]).resolve())
    elif _arg.startswith(("--dir-output=", "--output-dir=", "--dir-outputs=", "--outputs-dir=")):
        os.environ["DUST_OUTPUTS_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

import src.config.paths as _paths
from src.config.paths import configure_paths, get_models_dir, get_reports_dir
from src.evaluation.spatial_cv import REGION_LABELS_TH, THAILAND_REGIONS, assign_thailand_region
from src.features.feature_matrix_builder import (
    AUXILIARY_FEATURE_COLUMNS,
    HOTSPOT_FEATURE_COLUMNS,
    SAT_BT_COLUMNS,
    SAT_BTD_COLUMNS,
    SAT_TEMPORAL_COLUMNS,
    SAT_TEXTURE_COLUMNS,
    TOPO_SOLAR_COLUMNS,
    WEATHER_HUMIDITY_COLUMNS,
    WEATHER_PRESSURE_COLUMNS,
    attach_ecmwf_derived_features,
)
from src.models.dl import ALL_DL_ARCH_REGISTRY
from src.models.dl.common import (
    DEFAULT_QUANTILES,
    FoldFeatureScaler,
    extract_point_and_aux_predictions,
    resolve_device,
    set_deterministic_seed,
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
    SpatioTemporalSatGNN,
    _build_st_oot_pack,
)
from src.models.dl.trainer import (
    FEATURE_SET_MAP,
    _build_oot_timeline_with_history,
    _release_memory,
    _safe_torch_load,
    assign_day_night_mask,
    build_dl_model,
    compute_full_slice_metrics,
    filter_provider,
    resolve_matrix_path,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("DLExplainability")

# ==============================================================================
# CONSTANTS, PALETTE & PHYSICAL FEATURE GROUPS
# ==============================================================================

_EXP_DIR_RE = re.compile(
    r"^exp_(?P<res>[^_]+)_(?P<fs>pure_satellite|full_ecmwf|full)_(?P<prov>.+?)_(?P<regime>single24h|day|night)_(?P<pol>pm25|pm10)$"
)

_SUITE_SUBDIRS: Tuple[Tuple[str, str], ...] = (
    ("v1", "day_night_dl"),
    ("v2", "dl_v2"),
)

_MODEL_ALIASES: Dict[str, Tuple[str, ...]] = {
    "01": ("temporal_ir_net",),
    "1": ("temporal_ir_net",),
    "01b": ("ir_pinball",),
    "pinball": ("ir_pinball",),
    "01c": ("ir_hybrid",),
    "hybrid": ("ir_hybrid",),
    "02": ("tabm",),
    "2": ("tabm",),
    "03": ("itransformer",),
    "3": ("itransformer",),
    "04": ("tft_lite",),
    "4": ("tft_lite",),
    "05": ("vsn_tcn_patch",),
    "5": ("vsn_tcn_patch",),
    "vsn_tcn": ("vsn_tcn_patch",),
    "patch": ("vsn_tcn_patch",),
    "06": ("ssm_gru_vsn",),
    "6": ("ssm_gru_vsn",),
    "ssm": ("ssm_gru_vsn",),
    "gru": ("ssm_gru_vsn",),
    "07": ("lag_gbdt",),
    "7": ("lag_gbdt",),
    "gbdt": ("lag_gbdt",),
    "08": ("st_sat_gnn",),
    "8": ("st_sat_gnn",),
    "gnn": ("st_sat_gnn",),
    "stgnn": ("st_sat_gnn",),
    "new4": ("vsn_tcn_patch", "ssm_gru_vsn", "lag_gbdt", "st_sat_gnn"),
}

_RNN_ARCHS = frozenset({"tft_lite", "ssm_gru_vsn"})

_EDGE_FEATURE_NAMES: Tuple[str, ...] = (
    "edge_dx_norm",
    "edge_dy_norm",
    "edge_dist_norm",
    "edge_sin_az",
    "edge_cos_az",
    "edge_delta_elev_km",
)

# Dark theme matching src.evaluation.shap_engine
BG_COLOR = "#0f172a"
PANEL_COLOR = "#1e293b"
GRID_COLOR = "#334155"
TEXT_COLOR = "#f8fafc"
MUTED_TEXT = "#94a3b8"
POS_COLOR = "#f59e0b"
NEG_COLOR = "#38bdf8"
ACCENT_PURPLE = "#a78bfa"
ACCENT_GREEN = "#34d399"
ACCENT_ROSE = "#fb7185"

_PHYSICAL_GROUP_SPECS: Tuple[Tuple[str, Sequence[str]], ...] = (
    ("Satellite IR Bands (BT)", SAT_BT_COLUMNS),
    ("Satellite BTD / Dust", SAT_BTD_COLUMNS),
    ("Spatial Texture (3x3/Rad3)", SAT_TEXTURE_COLUMNS),
    ("Temporal IR Tendency", SAT_TEMPORAL_COLUMNS),
    ("Weather: Pressure", WEATHER_PRESSURE_COLUMNS),
    ("Weather: Humidity", WEATHER_HUMIDITY_COLUMNS),
    ("Weather: Wind (ECMWF)", ("wind_speed_10m", "wind_u10", "wind_v10")),
    ("Weather: Temp & Thermal (ECMWF)", ("temp_2m_c", "dewpoint_2m_c", "dewpoint_depression", "bt13_minus_t2m")),
    ("Weather: Rain & Cloud (ECMWF)", ("precip_mm", "cloud_cover_pct")),
    ("Weather: Boundary Layer (ECMWF)", ("blh_m",)),
    ("Static DEM / Topography", TOPO_SOLAR_COLUMNS),
    ("Fire Hotspots (FIRMS)", HOTSPOT_FEATURE_COLUMNS),
    ("Cloud & Quality Flags", AUXILIARY_FEATURE_COLUMNS),
)

_FEATURE_TO_GROUP: Dict[str, str] = {}
for _g_name, _g_cols in _PHYSICAL_GROUP_SPECS:
    for _c in _g_cols:
        _FEATURE_TO_GROUP[_c] = _g_name


def get_feature_group(col: str) -> str:
    if col in _FEATURE_TO_GROUP:
        return _FEATURE_TO_GROUP[col]
    if col == "obs_present_mask":
        return "Cloud & Quality Flags"
    low = col.lower()
    if low.startswith("bt_"):
        return "Satellite IR Bands (BT)"
    if low.startswith("btd_"):
        return "Satellite BTD / Dust"
    if "3x3" in low or "rad3" in low:
        return "Spatial Texture (3x3/Rad3)"
    if low.startswith("delta_"):
        return "Temporal IR Tendency"
    if "pressure" in low or low.startswith("p_"):
        return "Weather: Pressure"
    if "humidity" in low or "rh" in low:
        return "Weather: Humidity"
    if "wind" in low:
        return "Weather: Wind (ECMWF)"
    if "temp" in low or "dewpoint" in low or "t2m" in low:
        return "Weather: Temp & Thermal (ECMWF)"
    if "precip" in low or "cloud_cover" in low:
        return "Weather: Rain & Cloud (ECMWF)"
    if low == "blh_m" or "boundary_layer" in low:
        return "Weather: Boundary Layer (ECMWF)"
    if low in ("elevation_m", "tpi_index", "slope_deg", "aspect_sin", "aspect_cos", "elevation_std", "relief_m", "dist_coast_km"):
        return "Static DEM / Topography"
    if "hotspot" in low:
        return "Fire Hotspots (FIRMS)"
    return "Other"


def _apply_dark_style() -> None:
    plt.style.use("default")
    plt.rcParams.update({
        "figure.facecolor": BG_COLOR,
        "axes.facecolor": PANEL_COLOR,
        "axes.edgecolor": GRID_COLOR,
        "axes.labelcolor": TEXT_COLOR,
        "xtick.color": MUTED_TEXT,
        "ytick.color": MUTED_TEXT,
        "text.color": TEXT_COLOR,
        "grid.color": GRID_COLOR,
        "axes.grid": False,
        "savefig.facecolor": BG_COLOR,
    })


def _fmt(val: Any, digits: int = 3) -> str:
    if val is None or (isinstance(val, float) and (math.isnan(val) or math.isinf(val))):
        return "—"
    return f"{float(val):.{digits}f}"


def _stride_indices(n: int, cap: int) -> np.ndarray:
    """Deterministic evenly-spaced index selection (Zero-Mock / reproducible)."""
    if n <= 0:
        return np.zeros((0,), dtype=np.int64)
    if cap <= 0 or n <= cap:
        return np.arange(n, dtype=np.int64)
    return np.unique(np.linspace(0, n - 1, cap).astype(np.int64))


def _safe_corr(x: np.ndarray, y: np.ndarray) -> float:
    x_a = np.asarray(x, dtype=np.float64).ravel()
    y_a = np.asarray(y, dtype=np.float64).ravel()
    m = np.isfinite(x_a) & np.isfinite(y_a)
    if int(m.sum()) < 5:
        return float("nan")
    xs = x_a[m] - x_a[m].mean()
    ys = y_a[m] - y_a[m].mean()
    denom = float(np.sqrt(np.sum(xs * xs) * np.sum(ys * ys)))
    if denom < 1e-12:
        return 0.0
    return float(np.sum(xs * ys) / denom)


# ==============================================================================
# SUITE, RUN & STATION METADATA DISCOVERY
# ==============================================================================

def _resolve_suites(suite_arg: str) -> List[Tuple[str, str]]:
    s = (suite_arg or "auto").strip().lower()
    if s in ("auto", "all"):
        return list(_SUITE_SUBDIRS)
    if s == "v1":
        return [("v1", "day_night_dl")]
    if s == "v2":
        return [("v2", "dl_v2")]
    raise ValueError(f"Unsupported suite '{suite_arg}'. Expected auto, all, v1, or v2.")


def _expand_model_filter(raw_models: Optional[str]) -> Optional[List[str]]:
    if not raw_models or raw_models.strip().lower() == "all":
        return None
    expanded: List[str] = []
    for tok in raw_models.split(","):
        t = tok.strip()
        if not t:
            continue
        low = t.lower()
        if low in _MODEL_ALIASES:
            for target in _MODEL_ALIASES[low]:
                if target not in expanded:
                    expanded.append(target)
        elif t not in expanded:
            expanded.append(t)
    return expanded or None


def _matches_model_filter(
    suite_label: str,
    subdir_name: str,
    pipeline_key: str,
    model_filter: Optional[List[str]],
) -> bool:
    if not model_filter:
        return True
    cands = {
        pipeline_key.lower(),
        f"{suite_label}/{pipeline_key}".lower(),
        f"{suite_label}:{pipeline_key}".lower(),
        f"{subdir_name}/{pipeline_key}".lower(),
    }
    return any(f.lower() in cands for f in model_filter)


def _canonical_provider_name(prov_slug: str) -> str:
    low = prov_slug.strip().lower()
    if low == "air4thai":
        return "Air4Thai"
    if low == "airgradient":
        return "AirGradient"
    if low == "combined":
        return "Combined"
    return prov_slug


def _parse_exp_dir(exp_dir: Path, pipeline_key: str) -> Dict[str, Any]:
    m = _EXP_DIR_RE.match(exp_dir.name)
    meta: Dict[str, Any] = {
        "pipeline_key": pipeline_key,
        "feature_set": m.group("fs") if m else "unknown",
        "provider": _canonical_provider_name(m.group("prov")) if m else "Air4Thai",
        "regime": m.group("regime") if m else exp_dir.name,
        "resolution": m.group("res") if m else "2km",
    }
    manifest_path = exp_dir / "regime_manifest.json"
    if manifest_path.exists():
        try:
            with open(manifest_path, "r", encoding="utf-8") as f:
                man = json.load(f)
            meta["manifest"] = man
            if "arch_key" in man:
                meta["arch_key"] = str(man["arch_key"])
            if "regime" in man:
                meta["regime"] = str(man["regime"])
        except Exception as exc:
            logger.warning("Could not parse %s: %s", manifest_path, exc)
    return meta


def _read_pipeline_report_config(
    reports_root: Path,
    suite_subdir: str,
    pipeline_key: str,
    pollutant: str,
) -> Dict[str, Any]:
    """Reads config dict from dl_<arch>_<pol>.json if available (used for ST-SatGNN / split_date)."""
    rep_dir = reports_root / suite_subdir / pipeline_key
    if not rep_dir.exists():
        return {}
    candidates = sorted(rep_dir.glob(f"dl_*_{pollutant}.json"))
    for p in candidates:
        try:
            with open(p, "r", encoding="utf-8") as f:
                data = json.load(f)
            cfg = data.get("config", {})
            if isinstance(cfg, dict):
                return cfg
        except Exception:
            pass
    return {}


def _discover_explainable_runs(
    models_root: Path,
    reports_root: Path,
    pollutant: str,
    suite: str,
    model_filter: Optional[List[str]],
    fs_filter: Optional[List[str]],
    regime_filter: Optional[List[str]],
    provider_filter: Optional[List[str]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, str]]]:
    """
    Discovers all saved checkpoint experiment directories across day_night_dl/ and dl_v2/.
    Returns (run_specs, skipped_specs).
    """
    runs: List[Dict[str, Any]] = []
    skipped: List[Dict[str, str]] = []

    for suite_label, subdir_name in _resolve_suites(suite):
        suite_root = models_root / subdir_name
        if not suite_root.exists():
            continue

        for pipe_dir in sorted(suite_root.iterdir()):
            if not pipe_dir.is_dir():
                continue
            pipeline_key = pipe_dir.name
            if not _matches_model_filter(suite_label, subdir_name, pipeline_key, model_filter):
                continue

            rep_cfg = _read_pipeline_report_config(reports_root, subdir_name, pipeline_key, pollutant)

            for exp_dir in sorted(pipe_dir.iterdir()):
                if not exp_dir.is_dir() or not exp_dir.name.startswith("exp_"):
                    continue
                if not exp_dir.name.endswith(f"_{pollutant}"):
                    continue

                meta = _parse_exp_dir(exp_dir, pipeline_key)
                if fs_filter and meta["feature_set"].lower() not in fs_filter:
                    continue
                if regime_filter and meta["regime"].lower() not in regime_filter:
                    continue
                if provider_filter and meta["provider"].lower() not in provider_filter:
                    continue

                fold_ckpts = sorted(
                    exp_dir.glob("fold_*.pt"),
                    key=lambda p: int(p.stem.split("_")[1]) if p.stem.split("_")[1].isdigit() else 999,
                )
                if not fold_ckpts:
                    has_joblib = any(exp_dir.glob("*_cv.joblib"))
                    reason = (
                        "lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators"
                        if (pipeline_key == "lag_gbdt" or has_joblib)
                        else "no fold_*.pt checkpoints found"
                    )
                    skipped.append({
                        "suite": suite_label,
                        "pipeline": pipeline_key,
                        "exp_dir": exp_dir.name,
                        "reason": reason,
                    })
                    continue

                runs.append({
                    "suite": suite_label,
                    "suite_subdir": subdir_name,
                    "pipeline_key": pipeline_key,
                    "exp_dir": exp_dir,
                    "fold_ckpts": fold_ckpts,
                    "report_config": rep_cfg,
                    **meta,
                })

    return runs, skipped


def _load_station_region_map(
    df_matrix: pd.DataFrame,
) -> Dict[str, str]:
    """Maps station_code -> Thailand region ('North', 'Northeast', 'Central', 'East', 'South', 'unknown')."""
    records: List[pd.DataFrame] = []
    data_dir = _paths.DATA_DIR
    meta_dir = _paths.METADATA_DIR
    for path in (
        meta_dir / "openaq_thailand_stations.parquet",
        meta_dir / "openaq_thailand_stations.csv",
        data_dir / "metadata" / "openaq_thailand_stations.parquet",
        data_dir / "metadata" / "openaq_thailand_stations.csv",
        PROJECT_ROOT / "data" / "metadata" / "openaq_thailand_stations.parquet",
        PROJECT_ROOT / "data" / "metadata" / "openaq_thailand_stations.csv",
    ):
        if not path.exists():
            continue
        try:
            mdf = pd.read_parquet(path) if path.suffix == ".parquet" else pd.read_csv(path)
            if "station_code" in mdf.columns:
                keep = [c for c in ("station_code", "latitude", "longitude", "lat", "lon") if c in mdf.columns]
                records.append(mdf[keep].copy())
        except Exception:
            pass

    if "station_code" in df_matrix.columns:
        keep = [c for c in ("station_code", "latitude", "longitude", "lat", "lon", "region") if c in df_matrix.columns]
        if len(keep) >= 2:
            records.append(df_matrix[keep].drop_duplicates(subset=["station_code"]).copy())

    if not records:
        return {}

    merged = pd.concat(records, ignore_index=True)
    if "latitude" not in merged.columns and "lat" in merged.columns:
        merged["latitude"] = merged["lat"]
    elif "lat" in merged.columns:
        merged["latitude"] = merged["latitude"].fillna(merged["lat"])
    if "longitude" not in merged.columns and "lon" in merged.columns:
        merged["longitude"] = merged["lon"]
    elif "lon" in merged.columns:
        merged["longitude"] = merged["longitude"].fillna(merged["lon"])

    merged["station_code"] = merged["station_code"].astype(str)
    merged = (
        merged.sort_values(by=["latitude", "longitude"], na_position="last")
        .drop_duplicates(subset=["station_code"], keep="first")
    )

    out: Dict[str, str] = {}
    for _, row in merged.iterrows():
        lat = row.get("latitude")
        lon = row.get("longitude")
        if pd.notna(lat) and pd.notna(lon):
            reg = assign_thailand_region(float(lat), float(lon))
        elif pd.notna(row.get("region")) and str(row.get("region")) in THAILAND_REGIONS:
            reg = str(row.get("region"))
        else:
            reg = "unknown"
        out[str(row["station_code"])] = reg
    return out


# ==============================================================================
# DATA LOADING & TIMELINE / GRAPH CACHE
# ==============================================================================

def _load_unified_matrix_once(
    matrix_path: Path,
    target_col: str,
) -> pd.DataFrame:
    import pyarrow.parquet as pq

    avail_cols = set(pq.read_schema(matrix_path).names)
    needed = {
        target_col,
        "station_code",
        "grid_id",
        "provider",
        "source",
        "timestamp",
        "timestamp_utc",
        "utm_x",
        "utm_y",
        "lat",
        "lon",
        "latitude",
        "longitude",
        "region",
        "elevation_m",
    }
    for cols in FEATURE_SET_MAP.values():
        needed.update(cols)
    read_cols = [c for c in sorted(needed) if c in avail_cols]
    logger.info("Loading unified feature matrix (%d cols) from %s ...", len(read_cols), matrix_path)
    df = pd.read_parquet(matrix_path, columns=read_cols)
    df = df.dropna(subset=[target_col]).reset_index(drop=True)
    if "provider" not in df.columns and "source" in df.columns:
        df["provider"] = df["source"]
    df = attach_ecmwf_derived_features(df)
    logger.info("Loaded %d valid rows from unified matrix.", len(df))
    return df


def _extract_checkpoint_schema(
    first_ckpt: Dict[str, Any],
    run: Dict[str, Any],
    default_split_date: str,
) -> Dict[str, Any]:
    """Recovers arch_key, input_mode, loss_name, quantiles, feature roles & graph/seq config."""
    arch_key = str(first_ckpt.get("arch_key") or run.get("arch_key") or run["pipeline_key"]).lower()
    loss_name = str(first_ckpt.get("loss_name", "tweedie")).lower()
    quantiles = list(first_ckpt.get("quantiles", DEFAULT_QUANTILES))
    rep_cfg = run.get("report_config", {}) or {}
    manifest = run.get("manifest", {}) or {}

    if arch_key == "st_sat_gnn":
        input_mode = "spatiotemporal_graph"
        scalers = first_ckpt.get("scalers", {})
        dyn_cols = list((scalers.get("dyn_scaler") or {}).get("columns", []))
        stat_cols = list((scalers.get("stat_scaler") or {}).get("columns", []))
        feature_cols = dyn_cols + stat_cols
        roles = split_feature_roles(feature_cols)
        # Preserve exact saved scaler column ordering
        roles["dynamic_cols"] = dyn_cols
        roles["static_cols"] = stat_cols
        seq_len = int(rep_cfg.get("seq_len", 17))
        cadence_hours = float(rep_cfg.get("cadence_hours", 3.0))
        k_neighbors = int(rep_cfg.get("k_neighbors", 6))
        max_dist_km = float(rep_cfg.get("max_dist_km", 250.0))
        split_date = str(rep_cfg.get("split_date", default_split_date))
    else:
        input_mode = str(
            first_ckpt.get("input_mode")
            or manifest.get("input_mode")
            or (ALL_DL_ARCH_REGISTRY[arch_key].input_mode if arch_key in ALL_DL_ARCH_REGISTRY else "sequence")
        )
        feature_cols = list(first_ckpt.get("feature_cols") or manifest.get("feature_cols") or [])
        roles = first_ckpt.get("roles") or split_feature_roles(feature_cols)
        if not feature_cols and roles:
            feature_cols = list(roles.get("all_cols", []))
        seq_len = int(first_ckpt.get("seq_len") or manifest.get("seq_len") or rep_cfg.get("seq_len", 17))
        cadence_hours = float(first_ckpt.get("cadence_hours") or manifest.get("cadence_hours") or rep_cfg.get("cadence_hours", 3.0))
        k_neighbors = 0
        max_dist_km = 0.0
        split_date = str(rep_cfg.get("split_date", default_split_date))

    return {
        "arch_key": arch_key,
        "input_mode": input_mode,
        "loss_name": loss_name,
        "quantiles": quantiles,
        "feature_cols": feature_cols,
        "roles": roles,
        "seq_len": seq_len,
        "cadence_hours": cadence_hours,
        "k_neighbors": k_neighbors,
        "max_dist_km": max_dist_km,
        "split_date": split_date,
    }


def _instantiate_model_from_ckpt(arch_key: str, ckpt: Dict[str, Any], device: torch.device) -> nn.Module:
    if arch_key == "st_sat_gnn":
        model = SpatioTemporalSatGNN(**ckpt["model_kwargs"])
    else:
        model = build_dl_model(arch_key, ckpt["model_kwargs"])
    model.load_state_dict(ckpt["model_state_dict"])
    model.to(device)
    model.eval()
    return model


def _gather_sequence_arrays(
    dyn_scaled: np.ndarray,
    stat_scaled: np.ndarray,
    tl: CausalTimelineIndex,
    sample_tl_indices: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Materializes exact (N, T, C_dyn), (N, C_stat), (N, T) arrays for a selected subset."""
    seq_idx = tl.lookback_indices[sample_tl_indices]          # (N, T)
    mask = tl.lookback_mask[sample_tl_indices].astype(np.float32, copy=True)  # (N, T)
    x_dyn = dyn_scaled[np.maximum(seq_idx, 0)].astype(np.float32, copy=True)  # (N, T, C_dyn)
    x_dyn *= mask[:, :, None]
    x_stat = stat_scaled[sample_tl_indices].astype(np.float32, copy=True)     # (N, C_stat)
    return x_dyn, x_stat, mask


def _gather_st_gnn_arrays(
    dyn_scaled: np.ndarray,
    stat_scaled: np.ndarray,
    tl: CausalTimelineIndex,
    graph: SpatioTemporalGraphIndex,
    sample_tl_indices: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Materializes exact 6 ST-SatGNN tensors for a selected subset."""
    x_dyn, x_stat, mask = _gather_sequence_arrays(dyn_scaled, stat_scaled, tl, sample_tl_indices)
    n_idx = graph.nbr_indices[sample_tl_indices]                        # (N, K, L)
    n_mask = graph.nbr_mask[sample_tl_indices].astype(np.float32, copy=True)
    stn_ids = graph.row_station_idx[sample_tl_indices]                  # (N,)
    edge_feat = graph.station_edge_feat[stn_ids].astype(np.float32, copy=True)   # (N, K, 6)
    edge_valid = graph.station_edge_valid[stn_ids].astype(np.float32, copy=True) # (N, K)
    n_mask *= edge_valid[:, :, None]
    x_nbr = dyn_scaled[np.maximum(n_idx, 0)].astype(np.float32, copy=True)       # (N, K, L, C_dyn)
    x_nbr *= n_mask[:, :, :, None]
    return x_dyn, x_stat, mask, x_nbr, n_mask, edge_feat


def _gather_tabular_arrays(
    df_sub: pd.DataFrame,
    roles: Dict[str, List[str]],
    cont_scaler: FoldFeatureScaler,
) -> Tuple[np.ndarray, np.ndarray]:
    cont_cols = roles["continuous_cols"]
    bin_cols = roles["binary_cols"]
    x_cont = cont_scaler.transform(df_sub[cont_cols].to_numpy(dtype=np.float32))
    if bin_cols:
        x_bin = np.clip(
            np.nan_to_num(df_sub[bin_cols].to_numpy(dtype=np.float32), nan=0.0),
            0.0,
            1.0,
        ).astype(np.float32)
    else:
        x_bin = np.zeros((len(df_sub), 0), dtype=np.float32)
    return x_cont, x_bin


# ==============================================================================
# ENGINE A: PURE-PYTORCH EXPECTED GRADIENTS (GRADIENTSHAP)
# ==============================================================================

def _detect_torch_numpy() -> bool:
    try:
        _ = torch.from_numpy(np.zeros(1, dtype=np.float32)).numpy()
        return True
    except Exception:
        return False


_TORCH_HAS_NUMPY: bool = _detect_torch_numpy()


def _to_tensor(
    arr: np.ndarray,
    device: torch.device,
    dtype: Optional[torch.dtype] = None,
) -> torch.Tensor:
    if _TORCH_HAS_NUMPY:
        t = torch.from_numpy(np.ascontiguousarray(arr))
        if dtype is not None:
            t = t.to(dtype=dtype)
        return t.to(device)
    t_dtype = dtype or (torch.int64 if np.issubdtype(arr.dtype, np.integer) else torch.float32)
    return torch.tensor(arr.tolist(), dtype=t_dtype, device=device)


def _to_numpy(t: torch.Tensor, dtype: Any = np.float32) -> np.ndarray:
    t_cpu = t.detach().cpu()
    if _TORCH_HAS_NUMPY:
        return t_cpu.numpy().astype(dtype, copy=False)
    return np.asarray(t_cpu.tolist(), dtype=dtype)


def _cudnn_safe_grad_ctx(arch_key: str, device: torch.device):
    """Disables cuDNN RNN kernel during eval-mode backward for LSTM/GRU architectures."""
    if device.type == "cuda" and arch_key in _RNN_ARCHS:
        return torch.backends.cudnn.flags(enabled=False)
    return nullcontext()


def _compute_expected_gradients_tabular(
    model: nn.Module,
    arch_key: str,
    loss_name: str,
    quantiles: Sequence[float],
    x_cont: np.ndarray,
    x_bin: np.ndarray,
    bg_cont: np.ndarray,
    bg_bin: np.ndarray,
    n_steps: int,
    batch_size: int,
    device: torch.device,
    seed: int,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Pure-PyTorch Expected Gradients (GradientSHAP) for TabM.
    Returns (attr_cont [N, F_cont], attr_bin [N, F_bin], preds [N]).
    """
    n = len(x_cont)
    m = len(bg_cont)
    has_bin = x_bin.shape[1] > 0
    attr_cont = np.zeros_like(x_cont, dtype=np.float64)
    attr_bin = np.zeros_like(x_bin, dtype=np.float64)
    preds = np.zeros(n, dtype=np.float32)
    rng = np.random.default_rng(seed)

    bg_c_t = _to_tensor(bg_cont, device, torch.float32)
    bg_b_t = _to_tensor(bg_bin, device, torch.float32) if has_bin else None

    model.eval()
    with _cudnn_safe_grad_ctx(arch_key, device):
        for start in range(0, n, batch_size):
            end = min(start + batch_size, n)
            bsz = end - start
            xc = _to_tensor(x_cont[start:end], device, torch.float32)
            xb = _to_tensor(x_bin[start:end], device, torch.float32) if has_bin else torch.zeros((bsz, 0), device=device)

            with torch.no_grad():
                out0 = model(xc, xb)
                p0, _ = extract_point_and_aux_predictions(out0.float(), loss_name=loss_name, quantiles=quantiles)
                preds[start:end] = _to_numpy(p0, np.float32)

            acc_c = torch.zeros_like(xc, dtype=torch.float32)
            acc_b = torch.zeros_like(xb, dtype=torch.float32) if has_bin else None

            for _ in range(n_steps):
                bg_idx = _to_tensor(rng.integers(0, m, size=bsz), device, torch.long)
                alpha = _to_tensor(rng.uniform(0.0, 1.0, size=(bsz, 1)).astype(np.float32), device, torch.float32)

                bc = bg_c_t[bg_idx]
                diff_c = xc - bc
                in_c = (bc + alpha * diff_c).detach().requires_grad_(True)

                if has_bin and bg_b_t is not None:
                    bb = bg_b_t[bg_idx]
                    diff_b = xb - bb
                    in_b = (bb + alpha * diff_b).detach().requires_grad_(True)
                    grad_inputs = (in_c, in_b)
                else:
                    in_b = xb
                    diff_b = None
                    grad_inputs = (in_c,)

                out = model(in_c, in_b)
                pt, _ = extract_point_and_aux_predictions(out.float(), loss_name=loss_name, quantiles=quantiles)
                grads = torch.autograd.grad(pt.sum(), grad_inputs, allow_unused=True)

                if grads[0] is not None:
                    acc_c += diff_c * grads[0].detach()
                if has_bin and acc_b is not None and diff_b is not None and len(grads) > 1 and grads[1] is not None:
                    acc_b += diff_b * grads[1].detach()

            attr_cont[start:end] = _to_numpy(acc_c / float(n_steps), np.float64)
            if has_bin and acc_b is not None:
                attr_bin[start:end] = _to_numpy(acc_b / float(n_steps), np.float64)

    return attr_cont, attr_bin, preds


def _compute_expected_gradients_sequence(
    model: nn.Module,
    arch_key: str,
    loss_name: str,
    quantiles: Sequence[float],
    x_dyn: np.ndarray,
    x_stat: np.ndarray,
    obs_mask: np.ndarray,
    bg_dyn: np.ndarray,
    bg_stat: np.ndarray,
    n_steps: int,
    batch_size: int,
    device: torch.device,
    seed: int,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Pure-PyTorch Expected Gradients (GradientSHAP) for 48h Sequence DL models.
    obs_mask is strictly frozen to each sample's real observation mask; missing steps get 0 attribution.
    Returns (attr_dyn [N, T, C_dyn], attr_stat [N, C_stat], preds [N]).
    """
    n = len(x_dyn)
    m = len(bg_dyn)
    has_stat = x_stat.shape[1] > 0
    attr_dyn = np.zeros_like(x_dyn, dtype=np.float64)
    attr_stat = np.zeros_like(x_stat, dtype=np.float64)
    preds = np.zeros(n, dtype=np.float32)
    rng = np.random.default_rng(seed)

    bg_d_t = _to_tensor(bg_dyn, device, torch.float32)
    bg_s_t = _to_tensor(bg_stat, device, torch.float32) if has_stat else None

    model.eval()
    with _cudnn_safe_grad_ctx(arch_key, device):
        for start in range(0, n, batch_size):
            end = min(start + batch_size, n)
            bsz = end - start
            xd = _to_tensor(x_dyn[start:end], device, torch.float32)
            xs = _to_tensor(x_stat[start:end], device, torch.float32) if has_stat else torch.zeros((bsz, 0), device=device)
            xm = _to_tensor(obs_mask[start:end], device, torch.float32)
            xm_3d = xm.unsqueeze(-1)

            with torch.no_grad():
                out0 = model(xd, xs, xm)
                p0, _ = extract_point_and_aux_predictions(out0.float(), loss_name=loss_name, quantiles=quantiles)
                preds[start:end] = _to_numpy(p0, np.float32)

            acc_d = torch.zeros_like(xd, dtype=torch.float32)
            acc_s = torch.zeros_like(xs, dtype=torch.float32) if has_stat else None

            for _ in range(n_steps):
                bg_idx = _to_tensor(rng.integers(0, m, size=bsz), device, torch.long)
                alpha = _to_tensor(rng.uniform(0.0, 1.0, size=(bsz,)).astype(np.float32), device, torch.float32)

                # Mask background to target's valid steps so missing steps have zero diff & zero attribution
                bd = bg_d_t[bg_idx] * xm_3d
                diff_d = (xd - bd) * xm_3d
                in_d = (bd + alpha[:, None, None] * diff_d).detach().requires_grad_(True)

                if has_stat and bg_s_t is not None:
                    bs_t = bg_s_t[bg_idx]
                    diff_s = xs - bs_t
                    in_s = (bs_t + alpha[:, None] * diff_s).detach().requires_grad_(True)
                    grad_inputs = (in_d, in_s)
                else:
                    in_s = xs
                    diff_s = None
                    grad_inputs = (in_d,)

                out = model(in_d, in_s, xm)
                pt, _ = extract_point_and_aux_predictions(out.float(), loss_name=loss_name, quantiles=quantiles)
                grads = torch.autograd.grad(pt.sum(), grad_inputs, allow_unused=True)

                if grads[0] is not None:
                    acc_d += diff_d * grads[0].detach() * xm_3d
                if has_stat and acc_s is not None and diff_s is not None and len(grads) > 1 and grads[1] is not None:
                    acc_s += diff_s * grads[1].detach()

            attr_dyn[start:end] = _to_numpy(acc_d / float(n_steps), np.float64)
            if has_stat and acc_s is not None:
                attr_stat[start:end] = _to_numpy(acc_s / float(n_steps), np.float64)

    return attr_dyn, attr_stat, preds


def _compute_expected_gradients_st_gnn(
    model: nn.Module,
    loss_name: str,
    quantiles: Sequence[float],
    x_dyn: np.ndarray,
    x_stat: np.ndarray,
    obs_mask: np.ndarray,
    x_nbr: np.ndarray,
    nbr_mask: np.ndarray,
    edge_feat: np.ndarray,
    bg_dyn: np.ndarray,
    bg_stat: np.ndarray,
    bg_nbr: np.ndarray,
    bg_edge: np.ndarray,
    n_steps: int,
    batch_size: int,
    device: torch.device,
    seed: int,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Pure-PyTorch Expected Gradients (GradientSHAP) for ST-SatGNN.
    Returns (attr_dyn [N,T,C], attr_stat [N,S], attr_nbr [N,K,L,C], attr_edge [N,K,6], preds [N]).
    """
    n = len(x_dyn)
    m = len(bg_dyn)
    has_stat = x_stat.shape[1] > 0
    attr_dyn = np.zeros_like(x_dyn, dtype=np.float64)
    attr_stat = np.zeros_like(x_stat, dtype=np.float64)
    attr_nbr = np.zeros_like(x_nbr, dtype=np.float64)
    attr_edge = np.zeros_like(edge_feat, dtype=np.float64)
    preds = np.zeros(n, dtype=np.float32)
    rng = np.random.default_rng(seed)

    bg_d_t = _to_tensor(bg_dyn, device, torch.float32)
    bg_s_t = _to_tensor(bg_stat, device, torch.float32) if has_stat else None
    bg_n_t = _to_tensor(bg_nbr, device, torch.float32)
    bg_e_t = _to_tensor(bg_edge, device, torch.float32)

    model.eval()
    for start in range(0, n, batch_size):
        end = min(start + batch_size, n)
        bsz = end - start
        xd = _to_tensor(x_dyn[start:end], device, torch.float32)
        xs = _to_tensor(x_stat[start:end], device, torch.float32) if has_stat else torch.zeros((bsz, 0), device=device)
        xm = _to_tensor(obs_mask[start:end], device, torch.float32)
        xn = _to_tensor(x_nbr[start:end], device, torch.float32)
        nm = _to_tensor(nbr_mask[start:end], device, torch.float32)
        ef = _to_tensor(edge_feat[start:end], device, torch.float32)

        xm_3d = xm.unsqueeze(-1)
        nm_4d = nm.unsqueeze(-1)
        nv_3d = (nm.max(dim=-1).values > 0.5).float().unsqueeze(-1)  # (B, K, 1)

        with torch.no_grad():
            out0 = model(xd, xs, xm, xn, nm, ef)
            p0, _ = extract_point_and_aux_predictions(out0.float(), loss_name=loss_name, quantiles=quantiles)
            preds[start:end] = _to_numpy(p0, np.float32)

        acc_d = torch.zeros_like(xd, dtype=torch.float32)
        acc_s = torch.zeros_like(xs, dtype=torch.float32) if has_stat else None
        acc_n = torch.zeros_like(xn, dtype=torch.float32)
        acc_e = torch.zeros_like(ef, dtype=torch.float32)

        for _ in range(n_steps):
            bg_idx = _to_tensor(rng.integers(0, m, size=bsz), device, torch.long)
            alpha = _to_tensor(rng.uniform(0.0, 1.0, size=(bsz,)).astype(np.float32), device, torch.float32)

            bd = bg_d_t[bg_idx] * xm_3d
            diff_d = (xd - bd) * xm_3d
            in_d = (bd + alpha[:, None, None] * diff_d).detach().requires_grad_(True)

            bn = bg_n_t[bg_idx] * nm_4d
            diff_n = (xn - bn) * nm_4d
            in_n = (bn + alpha[:, None, None, None] * diff_n).detach().requires_grad_(True)

            be = bg_e_t[bg_idx] * nv_3d
            diff_e = (ef - be) * nv_3d
            in_e = (be + alpha[:, None, None] * diff_e).detach().requires_grad_(True)

            if has_stat and bg_s_t is not None:
                bs_t = bg_s_t[bg_idx]
                diff_s = xs - bs_t
                in_s = (bs_t + alpha[:, None] * diff_s).detach().requires_grad_(True)
                grad_inputs = (in_d, in_s, in_n, in_e)
            else:
                in_s = xs
                diff_s = None
                grad_inputs = (in_d, in_n, in_e)

            out = model(in_d, in_s, xm, in_n, nm, in_e)
            pt, _ = extract_point_and_aux_predictions(out.float(), loss_name=loss_name, quantiles=quantiles)
            grads = torch.autograd.grad(pt.sum(), grad_inputs, allow_unused=True)

            if has_stat:
                gd, gs, gn, ge = grads
            else:
                gd, gn, ge = grads
                gs = None

            if gd is not None:
                acc_d += diff_d * gd.detach() * xm_3d
            if has_stat and acc_s is not None and diff_s is not None and gs is not None:
                acc_s += diff_s * gs.detach()
            if gn is not None:
                acc_n += diff_n * gn.detach() * nm_4d
            if ge is not None:
                acc_e += diff_e * ge.detach() * nv_3d

        attr_dyn[start:end] = _to_numpy(acc_d / float(n_steps), np.float64)
        if has_stat and acc_s is not None:
            attr_stat[start:end] = _to_numpy(acc_s / float(n_steps), np.float64)
        attr_nbr[start:end] = _to_numpy(acc_n / float(n_steps), np.float64)
        attr_edge[start:end] = _to_numpy(acc_e / float(n_steps), np.float64)

    return attr_dyn, attr_stat, attr_nbr, attr_edge, preds


# ==============================================================================
# ENGINE B: BUILT-IN INTRINSIC EXPLANATIONS (return_explain=True)
# ==============================================================================

@torch.no_grad()
def _collect_intrinsic_explanations_fold(
    model: nn.Module,
    input_mode: str,
    arrays: Tuple[np.ndarray, ...],
    batch_size: int,
    device: torch.device,
) -> Dict[str, np.ndarray]:
    """Runs fast no-grad forward with return_explain=True and collects all exposed tensors."""
    if input_mode == "tabular":
        return {}
    model.eval()
    n = len(arrays[0])
    collected: Dict[str, List[np.ndarray]] = {}

    for start in range(0, n, batch_size):
        end = min(start + batch_size, n)
        if input_mode == "spatiotemporal_graph":
            xd, xs, xm, xn, nm, ef = (_to_tensor(a[start:end], device, torch.float32) for a in arrays)
            res = model(xd, xs, xm, xn, nm, ef, return_explain=True)
        else:
            xd, xs, xm = (_to_tensor(a[start:end], device, torch.float32) for a in arrays)
            res = model(xd, xs, xm, return_explain=True)

        if not isinstance(res, tuple) or len(res) < 2 or not isinstance(res[1], dict):
            return {}
        exp_dict = res[1]
        for k, v in exp_dict.items():
            if isinstance(v, torch.Tensor):
                collected.setdefault(k, []).append(_to_numpy(v.float(), np.float32))

    return {k: np.concatenate(vs, axis=0) for k, vs in collected.items() if vs}


# ==============================================================================
# ENGINE C: EXACT K-FOLD ENSEMBLE PFI & TEMPORAL / SPATIAL ABLATION
# ==============================================================================

@torch.no_grad()
def _predict_arrays_batched(
    model: nn.Module,
    input_mode: str,
    loss_name: str,
    quantiles: Sequence[float],
    arrays: Tuple[np.ndarray, ...],
    batch_size: int,
    device: torch.device,
) -> np.ndarray:
    model.eval()
    n = len(arrays[0])
    out_preds = np.zeros(n, dtype=np.float32)
    for start in range(0, n, batch_size):
        end = min(start + batch_size, n)
        if input_mode == "tabular":
            xc = _to_tensor(arrays[0][start:end], device, torch.float32)
            xb = _to_tensor(arrays[1][start:end], device, torch.float32)
            raw = model(xc, xb)
        elif input_mode == "spatiotemporal_graph":
            xd, xs, xm, xn, nm, ef = (_to_tensor(a[start:end], device, torch.float32) for a in arrays)
            raw = model(xd, xs, xm, xn, nm, ef)
        else:
            xd, xs, xm = (_to_tensor(a[start:end], device, torch.float32) for a in arrays)
            raw = model(xd, xs, xm)
        pt, _ = extract_point_and_aux_predictions(raw.float(), loss_name=loss_name, quantiles=quantiles)
        out_preds[start:end] = _to_numpy(pt, np.float32)
    return out_preds


def _build_pfi_feature_groups(feature_cols: Sequence[str]) -> Dict[str, List[str]]:
    groups: Dict[str, List[str]] = {}
    for col in feature_cols:
        g = get_feature_group(col)
        groups.setdefault(g, []).append(col)
    return groups


def _accumulate_pfi_and_ablation_fold(
    model: nn.Module,
    input_mode: str,
    loss_name: str,
    quantiles: Sequence[float],
    roles: Dict[str, List[str]],
    arrays: Tuple[np.ndarray, ...],
    seq_len: int,
    cadence_hours: float,
    perm_orders: List[np.ndarray],
    batch_size: int,
    device: torch.device,
    pred_sums: Dict[str, np.ndarray],
) -> None:
    """
    Runs baseline, physical group PFI, single-feature PFI, and temporal/spatial ablation
    for one fold and accumulates predictions into `pred_sums` (exact K-fold ensemble averaging).
    """
    def _add(key: str, arr: np.ndarray) -> None:
        if key not in pred_sums:
            pred_sums[key] = arr.astype(np.float64)
        else:
            pred_sums[key] += arr.astype(np.float64)

    # 1) Baseline prediction
    base_p = _predict_arrays_batched(model, input_mode, loss_name, quantiles, arrays, batch_size, device)
    _add("baseline", base_p)

    # Map feature names -> index positions
    if input_mode == "tabular":
        cont_idx = {c: i for i, c in enumerate(roles["continuous_cols"])}
        bin_idx = {c: i for i, c in enumerate(roles["binary_cols"])}
        all_cols = list(roles["continuous_cols"]) + list(roles["binary_cols"])
    else:
        dyn_idx = {c: i for i, c in enumerate(roles["dynamic_cols"])}
        stat_idx = {c: i for i, c in enumerate(roles["static_cols"])}
        all_cols = list(roles["dynamic_cols"]) + list(roles["static_cols"])

    groups = _build_pfi_feature_groups(all_cols)

    def _run_permuted(cols_to_perm: Sequence[str], key_prefix: str) -> None:
        for rep_i, p_order in enumerate(perm_orders):
            key = f"{key_prefix}__rep{rep_i}"
            if input_mode == "tabular":
                xc, xb = arrays
                c_ids = [cont_idx[c] for c in cols_to_perm if c in cont_idx]
                b_ids = [bin_idx[c] for c in cols_to_perm if c in bin_idx]
                xc_p = xc.copy() if c_ids else xc
                xb_p = xb.copy() if b_ids else xb
                if c_ids:
                    xc_p[:, c_ids] = xc[p_order][:, c_ids]
                if b_ids:
                    xb_p[:, b_ids] = xb[p_order][:, b_ids]
                p = _predict_arrays_batched(model, input_mode, loss_name, quantiles, (xc_p, xb_p), batch_size, device)
            elif input_mode == "spatiotemporal_graph":
                xd, xs, xm, xn, nm, ef = arrays
                d_ids = [dyn_idx[c] for c in cols_to_perm if c in dyn_idx]
                s_ids = [stat_idx[c] for c in cols_to_perm if c in stat_idx]
                xd_p = xd.copy() if d_ids else xd
                xs_p = xs.copy() if s_ids else xs
                xn_p = xn.copy() if d_ids else xn
                if d_ids:
                    # Permute full 48h trajectory & neighbor multi-lag trajectory, keeping sample mask
                    xd_p[:, :, d_ids] = xd[p_order][:, :, d_ids] * xm[:, :, None]
                    xn_p[:, :, :, d_ids] = xn[p_order][:, :, :, d_ids] * nm[:, :, :, None]
                if s_ids:
                    xs_p[:, s_ids] = xs[p_order][:, s_ids]
                p = _predict_arrays_batched(
                    model, input_mode, loss_name, quantiles, (xd_p, xs_p, xm, xn_p, nm, ef), batch_size, device
                )
            else:
                xd, xs, xm = arrays
                d_ids = [dyn_idx[c] for c in cols_to_perm if c in dyn_idx]
                s_ids = [stat_idx[c] for c in cols_to_perm if c in stat_idx]
                xd_p = xd.copy() if d_ids else xd
                xs_p = xs.copy() if s_ids else xs
                if d_ids:
                    xd_p[:, :, d_ids] = xd[p_order][:, :, d_ids] * xm[:, :, None]
                if s_ids:
                    xs_p[:, s_ids] = xs[p_order][:, s_ids]
                p = _predict_arrays_batched(model, input_mode, loss_name, quantiles, (xd_p, xs_p, xm), batch_size, device)
            _add(key, p)

    # 2) Group PFI
    for g_name, g_cols in groups.items():
        _run_permuted(g_cols, f"group::{g_name}")

    # 3) Single-Feature PFI
    for col in all_cols:
        _run_permuted([col], f"feat::{col}")

    # 4) Temporal Horizon Ablation (for 48h sequence & ST-GNN models)
    if input_mode in ("sequence", "spatiotemporal_graph") and seq_len > 1:
        lag_hours = np.array([-(seq_len - 1 - t) * cadence_hours for t in range(seq_len)], dtype=np.float64)
        ablation_masks = {
            "drop_far_history_24_48h": lag_hours < -24.0,
            "drop_recent_history_3_24h": (lag_hours >= -24.0) & (lag_hours < 0.0),
            "drop_all_history_t0_only": lag_hours < 0.0,
        }
        for abl_name, drop_slots in ablation_masks.items():
            if not np.any(drop_slots):
                continue
            if input_mode == "spatiotemporal_graph":
                xd, xs, xm, xn, nm, ef = arrays
                xd_a = xd.copy()
                xm_a = xm.copy()
                xd_a[:, drop_slots, :] = 0.0
                xm_a[:, drop_slots] = 0.0
                p = _predict_arrays_batched(
                    model, input_mode, loss_name, quantiles, (xd_a, xs, xm_a, xn, nm, ef), batch_size, device
                )
            else:
                xd, xs, xm = arrays
                xd_a = xd.copy()
                xm_a = xm.copy()
                xd_a[:, drop_slots, :] = 0.0
                xm_a[:, drop_slots] = 0.0
                p = _predict_arrays_batched(model, input_mode, loss_name, quantiles, (xd_a, xs, xm_a), batch_size, device)
            _add(f"ablation::{abl_name}", p)

    # 5) Spatial Neighbor Ablation (ST-SatGNN only)
    if input_mode == "spatiotemporal_graph":
        xd, xs, xm, xn, nm, ef = arrays
        p = _predict_arrays_batched(
            model,
            input_mode,
            loss_name,
            quantiles,
            (xd, xs, xm, np.zeros_like(xn), np.zeros_like(nm), np.zeros_like(ef)),
            batch_size,
            device,
        )
        _add("ablation::drop_spatial_neighbors", p)


# ==============================================================================
# PLOTTING HELPERS (ENGLISH LABELS FOR CLEAN COLAB FONT RENDERING)
# ==============================================================================

def _plot_grad_shap_bar(
    df_global: pd.DataFrame,
    out_path: Path,
    title: str,
    top_n: int = 20,
) -> None:
    if df_global.empty:
        return
    _apply_dark_style()
    top = df_global.head(top_n).sort_values("mean_abs_shap", ascending=True)
    # Color by correlation between feature value and SHAP (positive -> higher feature pushes PM up)
    dir_vals = top["value_shap_corr"].fillna(top["mean_signed_shap"]).to_numpy(dtype=np.float64)
    colors = [POS_COLOR if v >= 0.0 else NEG_COLOR for v in dir_vals]

    fig, ax = plt.subplots(figsize=(10.5, max(5.5, 0.36 * len(top) + 1.5)), facecolor=BG_COLOR)
    ax.set_facecolor(PANEL_COLOR)
    bars = ax.barh(top["feature"], top["mean_abs_shap"], color=colors, edgecolor="#ffffff", linewidth=0.5, alpha=0.92)
    ax.set_xlabel("Mean |GradientSHAP| (ug/m3) — K-Fold Ensemble", fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Feature", fontsize=10.5, fontweight="bold")
    ax.set_title(title, fontsize=11.5, fontweight="bold", pad=10)
    ax.grid(axis="x", color=GRID_COLOR, linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)

    max_v = float(top["mean_abs_shap"].max()) if len(top) else 1.0
    for bar, (_, r) in zip(bars, top.iterrows()):
        share_pct = float(r["shap_share"]) * 100.0
        ax.text(
            bar.get_width() + max_v * 0.012,
            bar.get_y() + bar.get_height() / 2.0,
            f"{bar.get_width():.3f} ({share_pct:.1f}%)",
            va="center",
            ha="left",
            fontsize=8.5,
            color=TEXT_COLOR,
        )
    ax.set_xlim(0.0, max_v * 1.24 if max_v > 0 else 1.0)

    from matplotlib.patches import Patch
    legend_handles = [
        Patch(facecolor=POS_COLOR, label="Higher value -> Higher PM (+)"),
        Patch(facecolor=NEG_COLOR, label="Higher value -> Lower PM (-)"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", facecolor=BG_COLOR, edgecolor=GRID_COLOR, fontsize=9)
    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def _plot_lag_heatmap(
    df_lag: pd.DataFrame,
    out_path: Path,
    title: str,
    top_n: int = 15,
) -> None:
    if df_lag.empty:
        return
    _apply_dark_style()
    top_feats = (
        df_lag.groupby("feature")["mean_abs_shap"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
        .index.tolist()
    )
    piv = (
        df_lag[df_lag["feature"].isin(top_feats)]
        .pivot(index="feature", columns="lag_hours", values="mean_abs_shap")
        .reindex(index=top_feats)
    )
    piv = piv[sorted(piv.columns)]

    fig, ax = plt.subplots(figsize=(11.5, max(5.0, 0.38 * len(piv) + 1.8)), facecolor=BG_COLOR)
    ax.set_facecolor(PANEL_COLOR)
    im = ax.imshow(piv.to_numpy(dtype=np.float64), aspect="auto", cmap="inferno")
    ax.set_yticks(np.arange(len(piv.index)))
    ax.set_yticklabels(piv.index, fontsize=9)
    ax.set_xticks(np.arange(len(piv.columns)))
    ax.set_xticklabels([f"{int(c)}h" for c in piv.columns], fontsize=8.5, rotation=45, ha="right")
    ax.set_xlabel("Causal Lookback Lag (Hours before Nowcast t0)", fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Dynamic Feature", fontsize=10.5, fontweight="bold")
    ax.set_title(title, fontsize=11.5, fontweight="bold", pad=10)
    cbar = fig.colorbar(im, ax=ax, pad=0.02)
    cbar.set_label("Mean |GradientSHAP| (ug/m3)", fontsize=9.5, color=TEXT_COLOR)
    cbar.ax.yaxis.set_tick_params(color=MUTED_TEXT)
    plt.setp(cbar.ax.get_yticklabels(), color=MUTED_TEXT)
    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def _plot_group_comparison(
    df_groups_shap: pd.DataFrame,
    df_groups_pfi: pd.DataFrame,
    out_path: Path,
    title: str,
) -> None:
    if df_groups_shap.empty and df_groups_pfi.empty:
        return
    _apply_dark_style()
    n_panels = int(not df_groups_shap.empty) + int(not df_groups_pfi.empty)
    fig, axes = plt.subplots(1, n_panels, figsize=(6.2 * n_panels, 5.2), facecolor=BG_COLOR)
    if n_panels == 1:
        axes = [axes]
    idx = 0
    if not df_groups_shap.empty:
        ax = axes[idx]
        idx += 1
        sub = df_groups_shap.sort_values("shap_share", ascending=True)
        ax.set_facecolor(PANEL_COLOR)
        bars = ax.barh(sub["group"], sub["shap_share"] * 100.0, color=NEG_COLOR, edgecolor="#ffffff", linewidth=0.5)
        ax.set_xlabel("GradientSHAP Share (%)", fontsize=10, fontweight="bold")
        ax.set_title("Physical Group Attribution Share", fontsize=10.5, fontweight="bold")
        ax.grid(axis="x", color=GRID_COLOR, linestyle="--", alpha=0.4)
        ax.set_axisbelow(True)
        mv = float((sub["shap_share"] * 100.0).max()) if len(sub) else 1.0
        for b in bars:
            ax.text(b.get_width() + mv * 0.02, b.get_y() + b.get_height() / 2, f"{b.get_width():.1f}%", va="center", fontsize=8.5)
        ax.set_xlim(0.0, mv * 1.22 if mv > 0 else 1.0)

    if not df_groups_pfi.empty:
        ax = axes[idx]
        sub = df_groups_pfi.sort_values("delta_mae", ascending=True)
        ax.set_facecolor(PANEL_COLOR)
        colors = [POS_COLOR if v >= 0 else MUTED_TEXT for v in sub["delta_mae"]]
        bars = ax.barh(sub["group"], sub["delta_mae"], color=colors, edgecolor="#ffffff", linewidth=0.5)
        ax.axvline(0.0, color=MUTED_TEXT, linewidth=0.9)
        ax.set_xlabel("OOT Delta MAE (+ug/m3 when permuted)", fontsize=10, fontweight="bold")
        ax.set_title("Group Permutation Importance (OOT)", fontsize=10.5, fontweight="bold")
        ax.grid(axis="x", color=GRID_COLOR, linestyle="--", alpha=0.4)
        ax.set_axisbelow(True)
        mv = float(sub["delta_mae"].abs().max()) if len(sub) else 1.0
        for b in bars:
            w = b.get_width()
            ax.text(w + (mv * 0.02 if w >= 0 else -mv * 0.02), b.get_y() + b.get_height() / 2,
                    f"{w:+.3f}", va="center", ha="left" if w >= 0 else "right", fontsize=8.5)
        lo = min(0.0, float(sub["delta_mae"].min()) * 1.25)
        hi = max(0.1, float(sub["delta_mae"].max()) * 1.25)
        ax.set_xlim(lo, hi)

    fig.suptitle(title, fontsize=12, fontweight="bold", y=1.01)
    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def _plot_temporal_attention(
    df_attn: pd.DataFrame,
    out_path: Path,
    title: str,
) -> None:
    if df_attn.empty:
        return
    _apply_dark_style()
    fig, ax = plt.subplots(figsize=(9.5, 4.6), facecolor=BG_COLOR)
    ax.set_facecolor(PANEL_COLOR)
    style_map = {
        "overall": ("Overall OOT", "#ffffff", 2.4, "-"),
        "day": ("Day (06-18 ICT)", POS_COLOR, 1.9, "--"),
        "night": ("Night (18-06 ICT)", NEG_COLOR, 1.9, "--"),
        "high_risk": ("High-Risk PM", ACCENT_ROSE, 2.0, "-."),
        "normal": ("Normal PM", ACCENT_GREEN, 1.5, ":"),
    }
    for sl_key, (lbl, col, lw, ls) in style_map.items():
        sub = df_attn[df_attn["slice"] == sl_key].sort_values("lag_hours")
        if sub.empty:
            continue
        ax.plot(sub["lag_hours"], sub["mean_attention"], label=lbl, color=col, linewidth=lw, linestyle=ls, marker="o", markersize=4)

    ax.set_xlabel("Causal Lookback Lag (Hours before Nowcast t0)", fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Mean Temporal Attention Weight", fontsize=10.5, fontweight="bold")
    ax.set_title(title, fontsize=11.5, fontweight="bold", pad=10)
    ax.grid(True, color=GRID_COLOR, linestyle="--", alpha=0.45)
    ax.legend(facecolor=BG_COLOR, edgecolor=GRID_COLOR, fontsize=9)
    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def _plot_vsn_weights(
    df_dyn_vsn: pd.DataFrame,
    df_stat_vsn: pd.DataFrame,
    out_path: Path,
    title: str,
    top_n: int = 18,
) -> None:
    if df_dyn_vsn.empty and df_stat_vsn.empty:
        return
    _apply_dark_style()
    has_s = not df_stat_vsn.empty
    fig, axes = plt.subplots(1, 2 if has_s else 1, figsize=(13.5 if has_s else 8.5, 6.0), facecolor=BG_COLOR)
    if not has_s:
        axes = [axes]

    ax0 = axes[0]
    sub_d = df_dyn_vsn.head(top_n).sort_values("mean_vsn_weight", ascending=True)
    ax0.set_facecolor(PANEL_COLOR)
    ax0.barh(sub_d["feature"], sub_d["mean_vsn_weight"] * 100.0, color=ACCENT_PURPLE, edgecolor="#ffffff", linewidth=0.5)
    ax0.set_xlabel("Mean Dynamic VSN Softmax Weight (%)", fontsize=10, fontweight="bold")
    ax0.set_title(f"Top {len(sub_d)} Dynamic Features (VSN)", fontsize=10.5, fontweight="bold")
    ax0.grid(axis="x", color=GRID_COLOR, linestyle="--", alpha=0.4)
    ax0.set_axisbelow(True)

    if has_s:
        ax1 = axes[1]
        sub_s = df_stat_vsn.sort_values("mean_vsn_weight", ascending=True)
        ax1.set_facecolor(PANEL_COLOR)
        ax1.barh(sub_s["feature"], sub_s["mean_vsn_weight"] * 100.0, color=ACCENT_GREEN, edgecolor="#ffffff", linewidth=0.5)
        ax1.set_xlabel("Mean Static VSN Softmax Weight (%)", fontsize=10, fontweight="bold")
        ax1.set_title("Static Topography Features (VSN)", fontsize=10.5, fontweight="bold")
        ax1.grid(axis="x", color=GRID_COLOR, linestyle="--", alpha=0.4)
        ax1.set_axisbelow(True)

    fig.suptitle(title, fontsize=12, fontweight="bold", y=1.01)
    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def _plot_cross_model_group_heatmap(
    df_cross: pd.DataFrame,
    out_path: Path,
    pollutant: str,
) -> None:
    if df_cross.empty or "shap_share" not in df_cross.columns:
        return
    _apply_dark_style()
    df_c = df_cross.copy()
    df_c["model_tag"] = df_c["suite"] + ":" + df_c["pipeline"] + " (" + df_c["feature_set"] + "/" + df_c["regime"] + ")"
    piv = df_c.pivot_table(index="model_tag", columns="group", values="shap_share", aggfunc="mean").fillna(0.0) * 100.0
    if piv.empty:
        return
    col_order = piv.mean(axis=0).sort_values(ascending=False).index.tolist()
    piv = piv[col_order]

    fig, ax = plt.subplots(figsize=(max(9.0, 1.3 * len(piv.columns) + 3.0), max(4.5, 0.48 * len(piv) + 2.0)), facecolor=BG_COLOR)
    ax.set_facecolor(PANEL_COLOR)
    vals = piv.to_numpy(dtype=np.float64)
    im = ax.imshow(vals, aspect="auto", cmap="YlGnBu", vmin=0.0, vmax=max(35.0, float(vals.max())))
    ax.set_yticks(np.arange(len(piv.index)))
    ax.set_yticklabels(piv.index, fontsize=8.5)
    ax.set_xticks(np.arange(len(piv.columns)))
    ax.set_xticklabels(piv.columns, fontsize=8.5, rotation=30, ha="right")
    for i in range(vals.shape[0]):
        for j in range(vals.shape[1]):
            v = vals[i, j]
            if v >= 0.5:
                txt_col = "#0f172a" if v > vals.max() * 0.55 else TEXT_COLOR
                ax.text(j, i, f"{v:.1f}%", ha="center", va="center", fontsize=8, color=txt_col, fontweight="bold")
    ax.set_title(f"Cross-Model Physical Group GradientSHAP Share (%) — {pollutant.upper()}", fontsize=11.5, fontweight="bold", pad=10)
    cbar = fig.colorbar(im, ax=ax, pad=0.02)
    cbar.set_label("Attribution Share (%)", color=TEXT_COLOR)
    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


# ==============================================================================
# PER-RUN EXPLAINABILITY ORCHESTRATOR
# ==============================================================================

def _build_slice_masks(
    df_meta: pd.DataFrame,
    y_true: np.ndarray,
    station_region_map: Dict[str, str],
    pollutant: str,
    tz: str,
    day_start_hour: int,
    day_end_hour: int,
) -> Dict[str, np.ndarray]:
    n = len(df_meta)
    masks: Dict[str, np.ndarray] = {"overall": np.ones(n, dtype=bool)}
    try:
        is_day = assign_day_night_mask(df_meta, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour).to_numpy(dtype=bool)
        masks["day"] = is_day
        masks["night"] = ~is_day
    except Exception:
        pass

    hr_thresh = 120.0 if pollutant.lower() == "pm10" else 37.5
    valid_y = np.isfinite(y_true)
    masks["high_risk"] = valid_y & (y_true >= hr_thresh)
    masks["normal"] = valid_y & (y_true < hr_thresh)

    if "station_code" in df_meta.columns and station_region_map:
        regs = df_meta["station_code"].astype(str).map(lambda c: station_region_map.get(c, "unknown")).to_numpy()
        for reg in THAILAND_REGIONS:
            m = regs == reg
            if int(m.sum()) >= 5:
                masks[f"region:{reg}"] = m
    return masks


def _explain_single_run(
    run: Dict[str, Any],
    df_matrix: pd.DataFrame,
    station_region_map: Dict[str, str],
    timeline_cache: Dict[Tuple[Any, ...], Any],
    out_root: Path,
    args: argparse.Namespace,
    device: torch.device,
) -> Optional[Dict[str, Any]]:
    pol = args.pollutant.lower()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"
    suite_lbl = run["suite"]
    pipe_key = run["pipeline_key"]
    fs_name = run["feature_set"]
    prov = run["provider"]
    regime = run["regime"]
    run_id = f"{suite_lbl}__{pipe_key}__{fs_name}__{prov.lower()}__{regime}"
    run_out = out_root / run_id
    summary_path = run_out / "run_summary.json"

    if args.resume and summary_path.exists():
        try:
            with open(summary_path, "r", encoding="utf-8") as f:
                cached = json.load(f)
            logger.info("♻ Resuming cached explainability run: %s", run_id)
            return cached
        except Exception:
            pass

    fold_ckpts: List[Path] = list(run["fold_ckpts"])
    if args.max_folds is not None and args.max_folds > 0:
        fold_ckpts = fold_ckpts[: int(args.max_folds)]

    first_ckpt = _safe_torch_load(fold_ckpts[0])
    schema = _extract_checkpoint_schema(first_ckpt, run, default_split_date=args.split_date)
    del first_ckpt
    gc.collect()

    arch_key = schema["arch_key"]
    input_mode = schema["input_mode"]
    loss_name = schema["loss_name"]
    quantiles = schema["quantiles"]
    roles = schema["roles"]
    seq_len = schema["seq_len"]
    cadence_hours = schema["cadence_hours"]
    split_date = schema["split_date"]

    # Validate required columns exist in matrix
    req_cols = list(roles["continuous_cols"]) + list(roles["binary_cols"]) if input_mode == "tabular" else list(roles["dynamic_cols"]) + list(roles["static_cols"])
    missing_cols = [c for c in req_cols if c not in df_matrix.columns]
    if missing_cols:
        logger.warning("Skipping %s: unified matrix missing %d feature columns (e.g. %s).", run_id, len(missing_cols), missing_cols[:4])
        return None

    t0 = time.perf_counter()
    logger.info("=" * 80)
    logger.info("🔍 Explaining [%s] %s (arch=%s, mode=%s, loss=%s) | %s | %s | %s | folds=%d",
                suite_lbl, pipe_key, arch_key, input_mode, loss_name, fs_name, prov, regime, len(fold_ckpts))

    # Split Train / OOT and filter provider + regime
    split_ts = pd.Timestamp(split_date, tz="UTC")
    df_prov = filter_provider(df_matrix, prov)
    if df_prov.empty:
        logger.warning("Skipping %s: no rows for provider '%s'.", run_id, prov)
        return None
    ts_utc = get_timestamp_utc_series(df_prov)
    tr_df = df_prov[ts_utc < split_ts].reset_index(drop=True)
    te_df = df_prov[ts_utc >= split_ts].reset_index(drop=True)
    if te_df.empty or tr_df.empty:
        logger.warning("Skipping %s: empty train (%d) or OOT (%d) split at %s.", run_id, len(tr_df), len(te_df), split_date)
        return None

    tr_day_mask = assign_day_night_mask(tr_df, tz=args.tz, day_start_hour=args.day_start_hour, day_end_hour=args.day_end_hour).to_numpy(dtype=bool)
    te_day_mask = assign_day_night_mask(te_df, tz=args.tz, day_start_hour=args.day_start_hour, day_end_hour=args.day_end_hour).to_numpy(dtype=bool)

    if regime == "day":
        tr_regime_pos = np.flatnonzero(tr_day_mask)
        te_regime_pos = np.flatnonzero(te_day_mask)
    elif regime == "night":
        tr_regime_pos = np.flatnonzero(~tr_day_mask)
        te_regime_pos = np.flatnonzero(~te_day_mask)
    else:
        tr_regime_pos = np.arange(len(tr_df), dtype=np.int64)
        te_regime_pos = np.arange(len(te_df), dtype=np.int64)

    if len(te_regime_pos) < 5 or len(tr_regime_pos) < 5:
        logger.warning("Skipping %s: insufficient samples (train=%d, oot=%d).", run_id, len(tr_regime_pos), len(te_regime_pos))
        return None

    # Deterministic stride subsamples
    exp_sub_local = _stride_indices(len(te_regime_pos), args.n_explain)
    pfi_sub_local = _stride_indices(len(te_regime_pos), args.n_pfi)
    bg_sub_local = _stride_indices(len(tr_regime_pos), args.n_background)

    te_exp_pos = te_regime_pos[exp_sub_local]
    te_pfi_pos = te_regime_pos[pfi_sub_local]
    tr_bg_pos = tr_regime_pos[bg_sub_local]

    te_exp_meta = te_df.iloc[te_exp_pos].reset_index(drop=True)
    y_exp = te_exp_meta[target_col].to_numpy(dtype=np.float64)
    y_pfi = te_df.iloc[te_pfi_pos][target_col].to_numpy(dtype=np.float64)
    slice_masks_exp = _build_slice_masks(
        te_exp_meta, y_exp, station_region_map, pol, args.tz, args.day_start_hour, args.day_end_hour
    )

    # Build or fetch cached timelines / graphs
    train_tl = oot_tl = oot_orig_pos_all = None
    train_graph = oot_graph = None
    if input_mode == "sequence":
        cache_key = ("seq", prov, split_date, tuple(roles["dynamic_cols"]), tuple(roles["static_cols"]), seq_len, cadence_hours)
        if cache_key not in timeline_cache:
            logger.info("  Building cached 24h CausalTimelineIndex (T=%d, %.1fh)...", seq_len, cadence_hours)
            t_tl = CausalTimelineIndex.build(
                tr_df, roles["dynamic_cols"], roles["static_cols"], target_col, seq_len=seq_len, cadence_hours=cadence_hours
            )
            o_tl, o_pos = _build_oot_timeline_with_history(
                tr_df, te_df, roles["dynamic_cols"], roles["static_cols"], target_col, seq_len=seq_len, cadence_hours=cadence_hours
            )
            timeline_cache[cache_key] = (t_tl, o_tl, o_pos)
        train_tl, oot_tl, oot_orig_pos_all = timeline_cache[cache_key]
    elif input_mode == "spatiotemporal_graph":
        k_nbr = schema["k_neighbors"]
        max_km = schema["max_dist_km"]
        cache_key = ("st", prov, split_date, tuple(roles["dynamic_cols"]), tuple(roles["static_cols"]), seq_len, cadence_hours, k_nbr, max_km)
        if cache_key not in timeline_cache:
            logger.info("  Building cached ST-SatGNN Timeline + SpatialNeighborGraph (K=%d, <=%.0f km)...", k_nbr, max_km)
            t_tl = CausalTimelineIndex.build(
                tr_df, roles["dynamic_cols"], roles["static_cols"], target_col, seq_len=seq_len, cadence_hours=cadence_hours
            )
            t_gr = SpatioTemporalGraphIndex.build(
                tr_df, t_tl, k_neighbors=k_nbr, max_dist_km=max_km, nbr_lag_hours=DEFAULT_NBR_LAG_HOURS
            )
            o_tl, o_gr, o_pos = _build_st_oot_pack(
                tr_df, te_df, roles["dynamic_cols"], roles["static_cols"], target_col,
                seq_len=seq_len, cadence_hours=cadence_hours, k_neighbors=k_nbr, max_dist_km=max_km,
                nbr_lag_hours=DEFAULT_NBR_LAG_HOURS,
            )
            timeline_cache[cache_key] = (t_tl, t_gr, o_tl, o_gr, o_pos)
        train_tl, train_graph, oot_tl, oot_graph, oot_orig_pos_all = timeline_cache[cache_key]

    # Pre-generate deterministic PFI permutation orders shared across ALL folds (exact ensemble PFI!)
    pfi_rng = np.random.default_rng(args.seed + 777)
    perm_orders = [pfi_rng.permutation(len(te_pfi_pos)) for _ in range(max(1, int(args.pfi_repeats)))]

    # K-fold accumulators
    n_folds = len(fold_ckpts)
    attr_dyn_sum = attr_stat_sum = attr_cont_sum = attr_bin_sum = None
    attr_nbr_sum = attr_edge_sum = None
    exp_preds_sum = np.zeros(len(te_exp_pos), dtype=np.float64)
    intrinsic_sums: Dict[str, np.ndarray] = {}
    pfi_pred_sums: Dict[str, np.ndarray] = {}
    exp_obs_mask_ref: Optional[np.ndarray] = None

    for f_idx, ckpt_path in enumerate(fold_ckpts):
        ckpt = model = None
        try:
            ckpt = _safe_torch_load(ckpt_path)
            model = _instantiate_model_from_ckpt(arch_key, ckpt, device)
            logger.info("  • Fold %d/%d (%s)...", f_idx + 1, n_folds, ckpt_path.name)

            if input_mode == "tabular":
                cont_scaler = FoldFeatureScaler.from_state_dict(ckpt["scalers"]["cont_scaler"])
                x_c_exp, x_b_exp = _gather_tabular_arrays(te_exp_meta, roles, cont_scaler)
                bg_c, bg_b = _gather_tabular_arrays(tr_df.iloc[tr_bg_pos], roles, cont_scaler)

                if not args.skip_grad_shap:
                    ac, ab, fp = _compute_expected_gradients_tabular(
                        model, arch_key, loss_name, quantiles, x_c_exp, x_b_exp, bg_c, bg_b,
                        n_steps=args.n_ig_steps, batch_size=args.batch_size, device=device, seed=args.seed + f_idx * 31,
                    )
                    attr_cont_sum = ac if attr_cont_sum is None else attr_cont_sum + ac
                    attr_bin_sum = ab if attr_bin_sum is None else attr_bin_sum + ab
                    exp_preds_sum += fp

                if not args.skip_pfi:
                    x_c_pfi, x_b_pfi = _gather_tabular_arrays(te_df.iloc[te_pfi_pos], roles, cont_scaler)
                    _accumulate_pfi_and_ablation_fold(
                        model, input_mode, loss_name, quantiles, roles, (x_c_pfi, x_b_pfi),
                        seq_len=1, cadence_hours=cadence_hours, perm_orders=perm_orders,
                        batch_size=args.batch_size, device=device, pred_sums=pfi_pred_sums,
                    )

            elif input_mode == "sequence":
                assert train_tl is not None and oot_tl is not None and oot_orig_pos_all is not None
                dyn_scaler = FoldFeatureScaler.from_state_dict(ckpt["scalers"]["dyn_scaler"])
                st_sc_dict = ckpt["scalers"].get("stat_scaler")
                stat_scaler = FoldFeatureScaler.from_state_dict(st_sc_dict) if st_sc_dict else None

                tr_dyn_s, tr_stat_s = build_scaled_timeline_arrays(train_tl, dyn_scaler, stat_scaler)
                oot_dyn_s, oot_stat_s = build_scaled_timeline_arrays(oot_tl, dyn_scaler, stat_scaler)

                bg_tl_idx = train_tl.map_orig_positions_to_timeline(tr_bg_pos)
                exp_tl_idx = oot_tl.map_orig_positions_to_timeline(oot_orig_pos_all[te_exp_pos])

                bg_d, bg_s, _ = _gather_sequence_arrays(tr_dyn_s, tr_stat_s, train_tl, bg_tl_idx)
                xd_exp, xs_exp, xm_exp = _gather_sequence_arrays(oot_dyn_s, oot_stat_s, oot_tl, exp_tl_idx)
                exp_obs_mask_ref = xm_exp

                if not args.skip_grad_shap:
                    ad, ast, fp = _compute_expected_gradients_sequence(
                        model, arch_key, loss_name, quantiles, xd_exp, xs_exp, xm_exp, bg_d, bg_s,
                        n_steps=args.n_ig_steps, batch_size=args.batch_size, device=device, seed=args.seed + f_idx * 31,
                    )
                    attr_dyn_sum = ad if attr_dyn_sum is None else attr_dyn_sum + ad
                    attr_stat_sum = ast if attr_stat_sum is None else attr_stat_sum + ast
                    exp_preds_sum += fp

                if not args.skip_intrinsic:
                    intr = _collect_intrinsic_explanations_fold(
                        model, input_mode, (xd_exp, xs_exp, xm_exp), batch_size=max(args.batch_size, 256), device=device
                    )
                    for k, v in intr.items():
                        intrinsic_sums[k] = v.astype(np.float64) if k not in intrinsic_sums else intrinsic_sums[k] + v.astype(np.float64)

                if not args.skip_pfi:
                    pfi_tl_idx = oot_tl.map_orig_positions_to_timeline(oot_orig_pos_all[te_pfi_pos])
                    xd_pfi, xs_pfi, xm_pfi = _gather_sequence_arrays(oot_dyn_s, oot_stat_s, oot_tl, pfi_tl_idx)
                    _accumulate_pfi_and_ablation_fold(
                        model, input_mode, loss_name, quantiles, roles, (xd_pfi, xs_pfi, xm_pfi),
                        seq_len=seq_len, cadence_hours=cadence_hours, perm_orders=perm_orders,
                        batch_size=max(args.batch_size, 256), device=device, pred_sums=pfi_pred_sums,
                    )
                del tr_dyn_s, tr_stat_s, oot_dyn_s, oot_stat_s

            elif input_mode == "spatiotemporal_graph":
                assert train_tl is not None and train_graph is not None and oot_tl is not None and oot_graph is not None and oot_orig_pos_all is not None
                dyn_scaler = FoldFeatureScaler.from_state_dict(ckpt["scalers"]["dyn_scaler"])
                st_sc_dict = ckpt["scalers"].get("stat_scaler")
                stat_scaler = FoldFeatureScaler.from_state_dict(st_sc_dict) if st_sc_dict else None

                tr_dyn_s, tr_stat_s = build_scaled_timeline_arrays(train_tl, dyn_scaler, stat_scaler)
                oot_dyn_s, oot_stat_s = build_scaled_timeline_arrays(oot_tl, dyn_scaler, stat_scaler)

                bg_tl_idx = train_tl.map_orig_positions_to_timeline(tr_bg_pos)
                exp_tl_idx = oot_tl.map_orig_positions_to_timeline(oot_orig_pos_all[te_exp_pos])

                bg_d, bg_s, _, bg_n, _, bg_e = _gather_st_gnn_arrays(tr_dyn_s, tr_stat_s, train_tl, train_graph, bg_tl_idx)
                exp_pack = _gather_st_gnn_arrays(oot_dyn_s, oot_stat_s, oot_tl, oot_graph, exp_tl_idx)
                xd_exp, xs_exp, xm_exp, xn_exp, nm_exp, ef_exp = exp_pack
                exp_obs_mask_ref = xm_exp

                if not args.skip_grad_shap:
                    ad, ast, an, ae, fp = _compute_expected_gradients_st_gnn(
                        model, loss_name, quantiles, xd_exp, xs_exp, xm_exp, xn_exp, nm_exp, ef_exp,
                        bg_d, bg_s, bg_n, bg_e,
                        n_steps=args.n_ig_steps, batch_size=args.batch_size, device=device, seed=args.seed + f_idx * 31,
                    )
                    attr_dyn_sum = ad if attr_dyn_sum is None else attr_dyn_sum + ad
                    attr_stat_sum = ast if attr_stat_sum is None else attr_stat_sum + ast
                    attr_nbr_sum = an if attr_nbr_sum is None else attr_nbr_sum + an
                    attr_edge_sum = ae if attr_edge_sum is None else attr_edge_sum + ae
                    exp_preds_sum += fp

                if not args.skip_intrinsic:
                    intr = _collect_intrinsic_explanations_fold(
                        model, input_mode, exp_pack, batch_size=max(args.batch_size, 256), device=device
                    )
                    for k, v in intr.items():
                        intrinsic_sums[k] = v.astype(np.float64) if k not in intrinsic_sums else intrinsic_sums[k] + v.astype(np.float64)

                if not args.skip_pfi:
                    pfi_tl_idx = oot_tl.map_orig_positions_to_timeline(oot_orig_pos_all[te_pfi_pos])
                    pfi_pack = _gather_st_gnn_arrays(oot_dyn_s, oot_stat_s, oot_tl, oot_graph, pfi_tl_idx)
                    _accumulate_pfi_and_ablation_fold(
                        model, input_mode, loss_name, quantiles, roles, pfi_pack,
                        seq_len=seq_len, cadence_hours=cadence_hours, perm_orders=perm_orders,
                        batch_size=max(args.batch_size, 256), device=device, pred_sums=pfi_pred_sums,
                    )
                del tr_dyn_s, tr_stat_s, oot_dyn_s, oot_stat_s
        finally:
            if model is not None:
                model.cpu()
            del model, ckpt
            _release_memory(device)

    run_out.mkdir(parents=True, exist_ok=True)
    artifacts: Dict[str, str] = {}
    base_tag = {
        "suite": suite_lbl,
        "pipeline": pipe_key,
        "arch": arch_key,
        "input_mode": input_mode,
        "loss": loss_name,
        "feature_set": fs_name,
        "provider": prov,
        "regime": regime,
    }

    # ------------------------------------------------------------------
    # EXPORT 1: GRADIENTSHAP (GLOBAL, GROUP, LAG HEATMAP, SLICES, ST-GNN)
    # ------------------------------------------------------------------
    df_gs_global = pd.DataFrame()
    df_gs_groups = pd.DataFrame()
    df_gs_lag = pd.DataFrame()
    df_gs_slices = pd.DataFrame()
    st_comp_shares: Dict[str, float] = {}

    if not args.skip_grad_shap:
        if input_mode == "tabular" and attr_cont_sum is not None:
            ac_avg = attr_cont_sum / float(n_folds)
            ab_avg = attr_bin_sum / float(n_folds) if attr_bin_sum is not None else np.zeros((len(te_exp_pos), 0))
            feat_names = list(roles["continuous_cols"]) + list(roles["binary_cols"])
            feat_roles = ["continuous"] * len(roles["continuous_cols"]) + ["binary"] * len(roles["binary_cols"])
            total_attr = np.concatenate([ac_avg, ab_avg], axis=1)  # (N, F)
            lag_abs_sum = np.abs(total_attr)
        elif attr_dyn_sum is not None:
            ad_avg = attr_dyn_sum / float(n_folds)  # (N, T, C_dyn)
            ast_avg = (attr_stat_sum / float(n_folds)) if (attr_stat_sum is not None and attr_stat_sum.shape[1] > 0) else np.zeros((len(te_exp_pos), 0))
            dyn_net = ad_avg.sum(axis=1)            # (N, C_dyn) additive across 48h window
            dyn_step_abs = np.abs(ad_avg).sum(axis=1)  # (N, C_dyn) step-wise magnitude
            feat_names = list(roles["dynamic_cols"]) + list(roles["static_cols"])
            feat_roles = ["dynamic_48h"] * len(roles["dynamic_cols"]) + ["static_topo"] * len(roles["static_cols"])
            total_attr = np.concatenate([dyn_net, ast_avg], axis=1) if ast_avg.shape[1] > 0 else dyn_net
            lag_abs_sum = np.concatenate([dyn_step_abs, np.abs(ast_avg)], axis=1) if ast_avg.shape[1] > 0 else dyn_step_abs

            # Lag x Feature Heatmap table
            lag_hours = [-(seq_len - 1 - t) * cadence_hours for t in range(seq_len)]
            mean_abs_tl = np.mean(np.abs(ad_avg), axis=0)  # (T, C_dyn)
            mean_sgn_tl = np.mean(ad_avg, axis=0)          # (T, C_dyn)
            lag_rows: List[Dict[str, Any]] = []
            for t_i, lh in enumerate(lag_hours):
                for c_i, col in enumerate(roles["dynamic_cols"]):
                    lag_rows.append({
                        **base_tag,
                        "lag_idx": t_i,
                        "lag_hours": float(lh),
                        "feature": col,
                        "group": get_feature_group(col),
                        "mean_abs_shap": float(mean_abs_tl[t_i, c_i]),
                        "mean_signed_shap": float(mean_sgn_tl[t_i, c_i]),
                    })
            df_gs_lag = pd.DataFrame(lag_rows)
            p_lag = run_out / "grad_shap_lag_heatmap.csv"
            df_gs_lag.to_csv(p_lag, index=False)
            artifacts["grad_shap_lag_csv"] = str(p_lag)

            if input_mode == "spatiotemporal_graph" and attr_nbr_sum is not None and attr_edge_sum is not None:
                an_avg = attr_nbr_sum / float(n_folds)   # (N, K, L, C_dyn)
                ae_avg = attr_edge_sum / float(n_folds)  # (N, K, 6)
                s_dyn = float(np.mean(np.abs(ad_avg.sum(axis=1)).sum(axis=1)))
                s_stat = float(np.mean(np.abs(ast_avg).sum(axis=1))) if ast_avg.shape[1] > 0 else 0.0
                s_nbr = float(np.mean(np.abs(an_avg.sum(axis=(1, 2))).sum(axis=1)))
                s_edge = float(np.mean(np.abs(ae_avg.sum(axis=1)).sum(axis=1)))
                s_tot = max(s_dyn + s_stat + s_nbr + s_edge, 1e-12)
                st_comp_shares = {
                    "self_dynamic_48h_share": round(s_dyn / s_tot, 4),
                    "self_static_topo_share": round(s_stat / s_tot, 4),
                    "upwind_neighbor_ir_share": round(s_nbr / s_tot, 4),
                    "edge_geometry_share": round(s_edge / s_tot, 4),
                }
                # Neighbor per-feature breakdown
                nbr_net = an_avg.sum(axis=(1, 2))  # (N, C_dyn)
                nbr_abs = np.mean(np.abs(nbr_net), axis=0)
                nbr_sgn = np.mean(nbr_net, axis=0)
                nbr_tot = max(float(nbr_abs.sum()), 1e-12)
                df_nbr_attr = pd.DataFrame([
                    {
                        **base_tag,
                        "feature": col,
                        "group": get_feature_group(col),
                        "neighbor_mean_abs_shap": float(nbr_abs[i]),
                        "neighbor_mean_signed_shap": float(nbr_sgn[i]),
                        "neighbor_share": float(nbr_abs[i] / nbr_tot),
                    }
                    for i, col in enumerate(roles["dynamic_cols"])
                ]).sort_values("neighbor_mean_abs_shap", ascending=False).reset_index(drop=True)
                p_nbr = run_out / "grad_shap_st_gnn_neighbors.csv"
                df_nbr_attr.to_csv(p_nbr, index=False)
                artifacts["grad_shap_st_gnn_neighbors_csv"] = str(p_nbr)

                # Edge geometry breakdown
                edge_net = ae_avg.sum(axis=1)  # (N, 6)
                edge_abs = np.mean(np.abs(edge_net), axis=0)
                df_edge_attr = pd.DataFrame([
                    {
                        **base_tag,
                        "edge_feature": _EDGE_FEATURE_NAMES[i] if i < len(_EDGE_FEATURE_NAMES) else f"edge_{i}",
                        "mean_abs_shap": float(edge_abs[i]),
                        "mean_signed_shap": float(np.mean(edge_net[:, i])),
                    }
                    for i in range(edge_net.shape[1])
                ]).sort_values("mean_abs_shap", ascending=False).reset_index(drop=True)
                p_edge = run_out / "grad_shap_st_gnn_edges.csv"
                df_edge_attr.to_csv(p_edge, index=False)
                artifacts["grad_shap_st_gnn_edges_csv"] = str(p_edge)
        else:
            feat_names = []
            feat_roles = []
            total_attr = np.zeros((len(te_exp_pos), 0))
            lag_abs_sum = total_attr

        if len(feat_names) > 0:
            mean_abs = np.mean(np.abs(total_attr), axis=0)
            mean_sgn = np.mean(total_attr, axis=0)
            mean_step_abs = np.mean(lag_abs_sum, axis=0)
            tot_abs = max(float(mean_abs.sum()), 1e-12)

            rows_g: List[Dict[str, Any]] = []
            for i, col in enumerate(feat_names):
                raw_vals = te_exp_meta[col].to_numpy(dtype=np.float64) if col in te_exp_meta.columns else np.full(len(te_exp_meta), np.nan)
                rows_g.append({
                    **base_tag,
                    "feature": col,
                    "group": get_feature_group(col),
                    "role": feat_roles[i],
                    "mean_abs_shap": float(mean_abs[i]),
                    "mean_signed_shap": float(mean_sgn[i]),
                    "shap_share": float(mean_abs[i] / tot_abs),
                    "mean_abs_lag_sum_shap": float(mean_step_abs[i]),
                    "value_shap_corr": _safe_corr(raw_vals, total_attr[:, i]),
                })
            df_gs_global = (
                pd.DataFrame(rows_g)
                .sort_values("mean_abs_shap", ascending=False)
                .reset_index(drop=True)
            )
            df_gs_global.insert(len(base_tag), "rank", df_gs_global.index + 1)
            p_gs = run_out / "grad_shap_global.csv"
            df_gs_global.to_csv(p_gs, index=False)
            artifacts["grad_shap_global_csv"] = str(p_gs)

            # Physical Group aggregation (exact additive group attribution per sample!)
            grp_rows: List[Dict[str, Any]] = []
            grp_map = _build_pfi_feature_groups(feat_names)
            f_to_i = {c: idx for idx, c in enumerate(feat_names)}
            raw_grp_abs: Dict[str, float] = {}
            for g_name, g_cols in grp_map.items():
                idxs = [f_to_i[c] for c in g_cols]
                # Additive group SHAP per sample: sum of feature SHAPs within the group
                g_sample_shap = total_attr[:, idxs].sum(axis=1)
                raw_grp_abs[g_name] = float(np.mean(np.abs(g_sample_shap)))
            tot_g_feat = max(float(df_gs_global["mean_abs_shap"].sum()), 1e-12)
            tot_g_net = max(sum(raw_grp_abs.values()), 1e-12)
            for g_name, g_cols in grp_map.items():
                idxs = [f_to_i[c] for c in g_cols]
                feat_sum_abs = float(mean_abs[idxs].sum())
                grp_rows.append({
                    **base_tag,
                    "group": g_name,
                    "n_features": len(g_cols),
                    "sum_feature_mean_abs_shap": feat_sum_abs,
                    "shap_share": float(feat_sum_abs / tot_g_feat),
                    "net_group_mean_abs_shap": raw_grp_abs[g_name],
                    "net_group_share": float(raw_grp_abs[g_name] / tot_g_net),
                })
            df_gs_groups = pd.DataFrame(grp_rows).sort_values("shap_share", ascending=False).reset_index(drop=True)
            p_grp = run_out / "grad_shap_groups.csv"
            df_gs_groups.to_csv(p_grp, index=False)
            artifacts["grad_shap_groups_csv"] = str(p_grp)

            # Slice breakdown (Day/Night, Normal/High-Risk, 5 Thai Regions)
            sl_rows: List[Dict[str, Any]] = []
            for sl_name, sl_m in slice_masks_exp.items():
                n_sl = int(sl_m.sum())
                if n_sl < 5:
                    continue
                sub_a = total_attr[sl_m]
                m_abs = np.mean(np.abs(sub_a), axis=0)
                m_sgn = np.mean(sub_a, axis=0)
                s_tot = max(float(m_abs.sum()), 1e-12)
                order = np.argsort(-m_abs)
                for rk, i in enumerate(order, start=1):
                    sl_rows.append({
                        **base_tag,
                        "slice": sl_name,
                        "n_samples": n_sl,
                        "rank": rk,
                        "feature": feat_names[i],
                        "group": get_feature_group(feat_names[i]),
                        "mean_abs_shap": float(m_abs[i]),
                        "mean_signed_shap": float(m_sgn[i]),
                        "shap_share": float(m_abs[i] / s_tot),
                    })
            df_gs_slices = pd.DataFrame(sl_rows)
            p_sl = run_out / "grad_shap_slices.csv"
            df_gs_slices.to_csv(p_sl, index=False)
            artifacts["grad_shap_slices_csv"] = str(p_sl)

    # ------------------------------------------------------------------
    # EXPORT 2: INTRINSIC EXPLANATIONS (VSN, TEMPORAL ATTN, iTRANS, FiLM, GNN)
    # ------------------------------------------------------------------
    df_vsn_dyn = pd.DataFrame()
    df_vsn_stat = pd.DataFrame()
    df_temp_attn = pd.DataFrame()

    if not args.skip_intrinsic and intrinsic_sums:
        intr_avg = {k: v / float(n_folds) for k, v in intrinsic_sums.items()}

        # 2a) Dynamic VSN weights: (N, T, C_dyn + 1) where last channel is obs_present_mask
        if "dynamic_vsn_weights" in intr_avg:
            w_dyn = intr_avg["dynamic_vsn_weights"]  # (N, T, V_dyn_ext)
            vsn_cols = list(roles["dynamic_cols"]) + (["obs_present_mask"] if w_dyn.shape[-1] == len(roles["dynamic_cols"]) + 1 else [])
            if len(vsn_cols) == w_dyn.shape[-1]:
                # Mask-weighted average over valid observed timesteps
                if exp_obs_mask_ref is not None and exp_obs_mask_ref.shape == w_dyn.shape[:2]:
                    m_w = exp_obs_mask_ref[:, :, None]  # (N, T, 1)
                    denom = np.maximum(m_w.sum(axis=(0, 1)), 1.0)
                    mean_vsn = (w_dyn * m_w).sum(axis=(0, 1)) / denom
                    t0_vsn = w_dyn[:, -1, :].mean(axis=0)
                else:
                    mean_vsn = w_dyn.mean(axis=(0, 1))
                    t0_vsn = w_dyn[:, -1, :].mean(axis=0)
                df_vsn_dyn = pd.DataFrame([
                    {
                        **base_tag,
                        "feature": col,
                        "group": get_feature_group(col),
                        "mean_vsn_weight": float(mean_vsn[i]),
                        "t0_vsn_weight": float(t0_vsn[i]),
                    }
                    for i, col in enumerate(vsn_cols)
                ]).sort_values("mean_vsn_weight", ascending=False).reset_index(drop=True)
                p_vd = run_out / "intrinsic_vsn_dynamic.csv"
                df_vsn_dyn.to_csv(p_vd, index=False)
                artifacts["intrinsic_vsn_dynamic_csv"] = str(p_vd)

        # 2b) Static VSN weights: (N, C_stat)
        if "static_vsn_weights" in intr_avg and roles["static_cols"]:
            w_stat = intr_avg["static_vsn_weights"]
            if w_stat.shape[-1] == len(roles["static_cols"]):
                mean_vs = w_stat.mean(axis=0)
                std_vs = w_stat.std(axis=0)
                df_vsn_stat = pd.DataFrame([
                    {
                        **base_tag,
                        "feature": col,
                        "mean_vsn_weight": float(mean_vs[i]),
                        "std_vsn_weight": float(std_vs[i]),
                    }
                    for i, col in enumerate(roles["static_cols"])
                ]).sort_values("mean_vsn_weight", ascending=False).reset_index(drop=True)
                p_vs = run_out / "intrinsic_vsn_static.csv"
                df_vsn_stat.to_csv(p_vs, index=False)
                artifacts["intrinsic_vsn_static_csv"] = str(p_vs)

        # 2c) Temporal Attention: (N, T)
        if "temporal_attention" in intr_avg:
            ta = intr_avg["temporal_attention"]
            if ta.ndim == 3:
                ta = ta.mean(axis=1)
            t_len = ta.shape[-1]
            lag_hours = [-(t_len - 1 - t) * cadence_hours for t in range(t_len)]
            ta_rows: List[Dict[str, Any]] = []
            for sl_name, sl_m in slice_masks_exp.items():
                n_sl = int(sl_m.sum())
                if n_sl < 5:
                    continue
                sub_ta = ta[sl_m]
                m_ta = sub_ta.mean(axis=0)
                s_ta = sub_ta.std(axis=0)
                for t_i, lh in enumerate(lag_hours):
                    ta_rows.append({
                        **base_tag,
                        "slice": sl_name,
                        "n_samples": n_sl,
                        "lag_idx": t_i,
                        "lag_hours": float(lh),
                        "mean_attention": float(m_ta[t_i]),
                        "std_attention": float(s_ta[t_i]),
                    })
            df_temp_attn = pd.DataFrame(ta_rows)
            p_ta = run_out / "intrinsic_temporal_attention.csv"
            df_temp_attn.to_csv(p_ta, index=False)
            artifacts["intrinsic_temporal_attention_csv"] = str(p_ta)

        # 2d) iTransformer Variate Readout & Cross-Variate Attention
        if "variate_readout_weights" in intr_avg:
            vw = intr_avg["variate_readout_weights"]  # (N, V_dyn + V_stat)
            var_names = list(roles["dynamic_cols"]) + list(roles["static_cols"])
            if vw.shape[-1] == len(var_names):
                df_vr = pd.DataFrame([
                    {
                        **base_tag,
                        "feature": col,
                        "group": get_feature_group(col),
                        "mean_readout_weight": float(vw[:, i].mean()),
                        "std_readout_weight": float(vw[:, i].std()),
                    }
                    for i, col in enumerate(var_names)
                ]).sort_values("mean_readout_weight", ascending=False).reset_index(drop=True)
                p_vr = run_out / "intrinsic_itransformer_readout.csv"
                df_vr.to_csv(p_vr, index=False)
                artifacts["intrinsic_itransformer_readout_csv"] = str(p_vr)

        if "cross_variate_attention" in intr_avg:
            ca = intr_avg["cross_variate_attention"]  # (N, H, V+1, V+1) or (N, V+1, V+1)
            ca_mean = ca.mean(axis=(0, 1)) if ca.ndim == 4 else ca.mean(axis=0)
            tok_names = ["[NOWCAST]"] + list(roles["dynamic_cols"]) + list(roles["static_cols"])
            if ca_mean.shape[0] == len(tok_names):
                df_ca = pd.DataFrame(ca_mean, index=tok_names, columns=tok_names)
                p_ca = run_out / "intrinsic_itransformer_cross_attn.csv"
                df_ca.to_csv(p_ca)
                artifacts["intrinsic_itransformer_cross_attn_csv"] = str(p_ca)

        # 2e) FiLM Static Conditioning Strength per slice/region
        if "film_gamma" in intr_avg and "film_beta" in intr_avg:
            fg = intr_avg["film_gamma"]  # (N, D)
            fb = intr_avg["film_beta"]   # (N, D)
            film_rows: List[Dict[str, Any]] = []
            for sl_name, sl_m in slice_masks_exp.items():
                n_sl = int(sl_m.sum())
                if n_sl < 5:
                    continue
                film_rows.append({
                    **base_tag,
                    "slice": sl_name,
                    "n_samples": n_sl,
                    "mean_abs_tanh_gamma": float(np.mean(np.abs(np.tanh(fg[sl_m])))),
                    "mean_abs_beta": float(np.mean(np.abs(fb[sl_m]))),
                    "l2_gamma": float(np.mean(np.linalg.norm(np.tanh(fg[sl_m]), axis=-1))),
                    "l2_beta": float(np.mean(np.linalg.norm(fb[sl_m], axis=-1))),
                })
            df_film = pd.DataFrame(film_rows)
            p_fm = run_out / "intrinsic_film_conditioning.csv"
            df_film.to_csv(p_fm, index=False)
            artifacts["intrinsic_film_csv"] = str(p_fm)

        # 2f) ST-SatGNN Spatial Neighbor Attention
        if "spatial_attention" in intr_avg:
            sa = intr_avg["spatial_attention"]  # (N, K) or (N, H, K)
            if sa.ndim == 3:
                sa = sa.mean(axis=1)
            sa_rows: List[Dict[str, Any]] = []
            for sl_name, sl_m in slice_masks_exp.items():
                n_sl = int(sl_m.sum())
                if n_sl < 5:
                    continue
                sub_sa = sa[sl_m]
                row_d: Dict[str, Any] = {
                    **base_tag,
                    "slice": sl_name,
                    "n_samples": n_sl,
                    "top1_neighbor_weight_mean": float(sub_sa.max(axis=-1).mean()),
                    "entropy_mean": float((-sub_sa * np.log(np.clip(sub_sa, 1e-8, 1.0))).sum(axis=-1).mean()),
                }
                for k_i in range(sub_sa.shape[-1]):
                    row_d[f"nbr_slot_{k_i + 1}_mean_attn"] = float(sub_sa[:, k_i].mean())
                sa_rows.append(row_d)
            df_sa = pd.DataFrame(sa_rows)
            p_sa = run_out / "intrinsic_spatial_attention.csv"
            df_sa.to_csv(p_sa, index=False)
            artifacts["intrinsic_spatial_attention_csv"] = str(p_sa)

    # ------------------------------------------------------------------
    # EXPORT 3: EXACT K-FOLD ENSEMBLE PFI & TEMPORAL / SPATIAL ABLATION
    # ------------------------------------------------------------------
    df_pfi_groups = pd.DataFrame()
    df_pfi_feats = pd.DataFrame()
    df_ablation = pd.DataFrame()
    baseline_metrics: Dict[str, Any] = {}

    if not args.skip_pfi and "baseline" in pfi_pred_sums:
        base_ens = pfi_pred_sums["baseline"] / float(n_folds)
        baseline_metrics = compute_full_slice_metrics(y_pfi, base_ens, pollutant=pol)
        base_mae = float(baseline_metrics["mae"])
        base_rmse = float(baseline_metrics["rmse"])
        base_hrr = float(baseline_metrics["high_risk_recall"])

        n_rep = max(1, int(args.pfi_repeats))

        def _summarize_perm(prefix: str, item_col: str) -> pd.DataFrame:
            items = sorted({k[len(prefix):].rsplit("__rep", 1)[0] for k in pfi_pred_sums if k.startswith(prefix)})
            rows_p: List[Dict[str, Any]] = []
            for item in items:
                d_maes, d_rmses, d_hrrs = [], [], []
                for r_i in range(n_rep):
                    k = f"{prefix}{item}__rep{r_i}"
                    if k not in pfi_pred_sums:
                        continue
                    p_ens = pfi_pred_sums[k] / float(n_folds)
                    m = compute_full_slice_metrics(y_pfi, p_ens, pollutant=pol)
                    d_maes.append(float(m["mae"]) - base_mae)
                    d_rmses.append(float(m["rmse"]) - base_rmse)
                    if not math.isnan(base_hrr) and not math.isnan(float(m["high_risk_recall"])):
                        d_hrrs.append(float(m["high_risk_recall"]) - base_hrr)
                if not d_maes:
                    continue
                mean_dm = float(np.mean(d_maes))
                row_p: Dict[str, Any] = {
                    **base_tag,
                    item_col: item,
                    "baseline_mae": base_mae,
                    "delta_mae": round(mean_dm, 5),
                    "delta_mae_std": round(float(np.std(d_maes)), 5) if len(d_maes) > 1 else 0.0,
                    "rel_mae_increase_pct": round(100.0 * mean_dm / max(base_mae, 1e-6), 3),
                    "delta_rmse": round(float(np.mean(d_rmses)), 5),
                    "delta_high_risk_recall": round(float(np.mean(d_hrrs)), 3) if d_hrrs else float("nan"),
                }
                if item_col == "feature":
                    row_p["group"] = get_feature_group(item)
                rows_p.append(row_p)
            if not rows_p:
                return pd.DataFrame()
            return pd.DataFrame(rows_p).sort_values("delta_mae", ascending=False).reset_index(drop=True)

        df_pfi_groups = _summarize_perm("group::", "group")
        if not df_pfi_groups.empty:
            p_pg = run_out / "pfi_groups.csv"
            df_pfi_groups.to_csv(p_pg, index=False)
            artifacts["pfi_groups_csv"] = str(p_pg)

        df_pfi_feats = _summarize_perm("feat::", "feature")
        if not df_pfi_feats.empty:
            p_pf = run_out / "pfi_features.csv"
            df_pfi_feats.to_csv(p_pf, index=False)
            artifacts["pfi_features_csv"] = str(p_pf)

        abl_rows: List[Dict[str, Any]] = []
        for k, arr_sum in sorted(pfi_pred_sums.items()):
            if not k.startswith("ablation::"):
                continue
            abl_name = k[len("ablation::"):]
            p_ens = arr_sum / float(n_folds)
            m = compute_full_slice_metrics(y_pfi, p_ens, pollutant=pol)
            dm = float(m["mae"]) - base_mae
            abl_rows.append({
                **base_tag,
                "ablation": abl_name,
                "baseline_mae": base_mae,
                "ablated_mae": float(m["mae"]),
                "delta_mae": round(dm, 5),
                "rel_mae_increase_pct": round(100.0 * dm / max(base_mae, 1e-6), 3),
                "baseline_r2": float(baseline_metrics["r2"]),
                "ablated_r2": float(m["r2"]),
                "delta_high_risk_recall": (
                    round(float(m["high_risk_recall"]) - base_hrr, 3)
                    if not math.isnan(base_hrr) and not math.isnan(float(m["high_risk_recall"]))
                    else float("nan")
                ),
            })
        if abl_rows:
            df_ablation = pd.DataFrame(abl_rows).sort_values("delta_mae", ascending=False).reset_index(drop=True)
            p_ab = run_out / "temporal_spatial_ablation.csv"
            df_ablation.to_csv(p_ab, index=False)
            artifacts["ablation_csv"] = str(p_ab)

    # ------------------------------------------------------------------
    # EXPORT 4: PUBLICATION-READY PLOTS
    # ------------------------------------------------------------------
    if not args.skip_plots:
        plot_title_prefix = f"[{suite_lbl}] {pipe_key} | {fs_name} | {prov} | {regime} ({pol.upper()})"
        if not df_gs_global.empty:
            p = run_out / "plot_grad_shap_bar.png"
            _plot_grad_shap_bar(df_gs_global, p, f"GradientSHAP Feature Attribution — {plot_title_prefix}")
            artifacts["plot_grad_shap_bar"] = str(p)
        if not df_gs_lag.empty:
            p = run_out / "plot_grad_shap_lag_heatmap.png"
            _plot_lag_heatmap(df_gs_lag, p, f"48h Lag x Feature GradientSHAP — {plot_title_prefix}")
            artifacts["plot_grad_shap_lag_heatmap"] = str(p)
        if not df_gs_groups.empty or not df_pfi_groups.empty:
            p = run_out / "plot_group_importance.png"
            _plot_group_comparison(df_gs_groups, df_pfi_groups, p, f"Physical Group Importance — {plot_title_prefix}")
            artifacts["plot_group_importance"] = str(p)
        if not df_temp_attn.empty:
            p = run_out / "plot_temporal_attention.png"
            _plot_temporal_attention(df_temp_attn, p, f"48h Temporal Attention Profile — {plot_title_prefix}")
            artifacts["plot_temporal_attention"] = str(p)
        if not df_vsn_dyn.empty or not df_vsn_stat.empty:
            p = run_out / "plot_vsn_weights.png"
            _plot_vsn_weights(df_vsn_dyn, df_vsn_stat, p, f"Variable Selection Network Weights — {plot_title_prefix}")
            artifacts["plot_vsn_weights"] = str(p)

    # ------------------------------------------------------------------
    # RUN SUMMARY JSON
    # ------------------------------------------------------------------
    elapsed = round(time.perf_counter() - t0, 2)
    exp_metrics = (
        compute_full_slice_metrics(y_exp, exp_preds_sum / float(n_folds), pollutant=pol)
        if not args.skip_grad_shap
        else {}
    )
    summary_payload: Dict[str, Any] = {
        **base_tag,
        "run_id": run_id,
        "n_folds_averaged": n_folds,
        "n_explain_samples": len(te_exp_pos),
        "n_background_samples": len(tr_bg_pos),
        "n_ig_steps": int(args.n_ig_steps),
        "n_pfi_samples": len(te_pfi_pos),
        "split_date": split_date,
        "seq_len": seq_len,
        "cadence_hours": cadence_hours,
        "oot_explain_subsample_metrics": exp_metrics,
        "oot_pfi_subsample_metrics": baseline_metrics,
        "top5_grad_shap_features": df_gs_global["feature"].head(5).tolist() if not df_gs_global.empty else [],
        "top3_grad_shap_groups": df_gs_groups[["group", "shap_share"]].head(3).to_dict(orient="records") if not df_gs_groups.empty else [],
        "top5_pfi_features": df_pfi_feats[["feature", "delta_mae"]].head(5).to_dict(orient="records") if not df_pfi_feats.empty else [],
        "top3_pfi_groups": df_pfi_groups[["group", "delta_mae"]].head(3).to_dict(orient="records") if not df_pfi_groups.empty else [],
        "ablation_summary": df_ablation[["ablation", "delta_mae", "rel_mae_increase_pct"]].to_dict(orient="records") if not df_ablation.empty else [],
        "st_gnn_component_shares": st_comp_shares,
        "artifacts": artifacts,
        "elapsed_seconds": elapsed,
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary_payload, f, indent=2, default=str)

    logger.info("  ✓ Finished %s in %.1fs | Top-3 GradientSHAP: %s",
                run_id, elapsed, ", ".join(summary_payload["top5_grad_shap_features"][:3]) or "N/A")
    return summary_payload


# ==============================================================================
# MASTER CROSS-MODEL AGGREGATOR & MARKDOWN REPORT
# ==============================================================================

def _build_master_outputs(
    out_dir: Path,
    summaries: List[Dict[str, Any]],
    skipped: List[Dict[str, str]],
    pollutant: str,
    skip_plots: bool,
) -> Path:
    pol = pollutant.lower()

    def _concat_artifact(key: str) -> pd.DataFrame:
        frames = []
        for s in summaries:
            p_str = s.get("artifacts", {}).get(key)
            if p_str and Path(p_str).exists():
                try:
                    frames.append(pd.read_csv(p_str))
                except Exception:
                    pass
        return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()

    df_all_gs = _concat_artifact("grad_shap_global_csv")
    df_all_gs_grp = _concat_artifact("grad_shap_groups_csv")
    df_all_pfi_grp = _concat_artifact("pfi_groups_csv")
    df_all_pfi_feat = _concat_artifact("pfi_features_csv")
    df_all_ta = _concat_artifact("intrinsic_temporal_attention_csv")
    df_all_abl = _concat_artifact("ablation_csv")

    if not df_all_gs.empty:
        df_all_gs.to_csv(out_dir / f"cross_model_grad_shap_{pol}.csv", index=False)
    if not df_all_pfi_feat.empty:
        df_all_pfi_feat.to_csv(out_dir / f"cross_model_pfi_features_{pol}.csv", index=False)
    if not df_all_ta.empty:
        df_all_ta.to_csv(out_dir / f"cross_model_temporal_attention_{pol}.csv", index=False)
    if not df_all_abl.empty:
        df_all_abl.to_csv(out_dir / f"cross_model_ablation_{pol}.csv", index=False)

    # Merge Group GradientSHAP + Group PFI into unified cross-model table
    df_grp_merged = pd.DataFrame()
    if not df_all_gs_grp.empty and not df_all_pfi_grp.empty:
        merge_keys = ["suite", "pipeline", "arch", "input_mode", "loss", "feature_set", "provider", "regime", "group"]
        df_grp_merged = pd.merge(
            df_all_gs_grp,
            df_all_pfi_grp[merge_keys + ["delta_mae", "rel_mae_increase_pct", "delta_rmse", "delta_high_risk_recall"]],
            on=merge_keys,
            how="outer",
        )
    elif not df_all_gs_grp.empty:
        df_grp_merged = df_all_gs_grp.copy()
    elif not df_all_pfi_grp.empty:
        df_grp_merged = df_all_pfi_grp.copy()

    if not df_grp_merged.empty:
        df_grp_merged.to_csv(out_dir / f"cross_model_group_importance_{pol}.csv", index=False)
        if not skip_plots:
            _plot_cross_model_group_heatmap(
                df_grp_merged,
                out_dir / f"plot_cross_model_group_heatmap_{pol}.png",
                pollutant=pol,
            )

    # Master JSON manifest
    master_json = out_dir / f"dl_explainability_manifest_{pol}.json"
    with open(master_json, "w", encoding="utf-8") as f:
        json.dump(
            {
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "pollutant": pol,
                "n_explained_runs": len(summaries),
                "skipped_runs": skipped,
                "runs": summaries,
            },
            f,
            indent=2,
            default=str,
        )

    # Comprehensive Markdown Report
    md: List[str] = [
        f"# Deep Learning Explainability & Attribution Report ({pol.upper()})",
        "",
        f"> Generated: `{datetime.now(timezone.utc).isoformat()}`",
        f"> Evaluated runs: **{len(summaries)}** | Skipped runs: **{len(skipped)}**",
        "> Methods: Pure-PyTorch Expected Gradients (GradientSHAP, K-Fold averaged) + Intrinsic `return_explain=True` + Exact K-Fold Ensemble Group/Feature PFI & Temporal/Spatial Ablation.",
        "",
        "## 1. Executive Summary (Top Features per Model)",
        "",
        "| Suite | Pipeline | Feature Set | Regime | Loss | Folds | OOT Subsample MAE | Top-5 GradientSHAP Features | Top-3 Group PFI (+MAE) |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |",
    ]
    for s in summaries:
        mae_v = s.get("oot_pfi_subsample_metrics", {}).get("mae") or s.get("oot_explain_subsample_metrics", {}).get("mae")
        top5_gs = ", ".join(f"`{c}`" for c in s.get("top5_grad_shap_features", [])[:5]) or "—"
        top3_pfi = ", ".join(
            f"{g['group']} (`+{_fmt(g['delta_mae'], 2)}`)"
            for g in s.get("top3_pfi_groups", [])[:3]
        ) or "—"
        md.append(
            f"| `{s['suite']}` | `{s['pipeline']}` | `{s['feature_set']}` | `{s['regime']}` | `{s['loss']}` | "
            f"{s['n_folds_averaged']} | **{_fmt(mae_v, 3)}** | {top5_gs} | {top3_pfi} |"
        )

    if not df_grp_merged.empty:
        md += [
            "",
            "## 2. Physical Feature-Group Importance (GradientSHAP Share vs OOT Group PFI)",
            "",
            "| Suite | Pipeline | Feature Set | Regime | Physical Group | GradientSHAP Share (%) | Group PFI Delta MAE | Rel MAE Increase (%) |",
            "| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: |",
        ]
        sort_cols = ["suite", "pipeline", "feature_set", "regime"]
        if "shap_share" in df_grp_merged.columns:
            df_show = df_grp_merged.sort_values(sort_cols + ["shap_share"], ascending=[True, True, True, True, False])
        else:
            df_show = df_grp_merged.sort_values(sort_cols + ["delta_mae"], ascending=[True, True, True, True, False])
        for _, r in df_show.iterrows():
            gs_pct = _fmt(float(r["shap_share"]) * 100.0, 2) if "shap_share" in r and pd.notna(r["shap_share"]) else "—"
            dm = _fmt(r["delta_mae"], 3) if "delta_mae" in r and pd.notna(r["delta_mae"]) else "—"
            rel = _fmt(r["rel_mae_increase_pct"], 2) if "rel_mae_increase_pct" in r and pd.notna(r["rel_mae_increase_pct"]) else "—"
            md.append(
                f"| `{r['suite']}` | `{r['pipeline']}` | `{r['feature_set']}` | `{r['regime']}` | "
                f"{r['group']} | **{gs_pct}%** | `{dm}` | `{rel}%` |"
            )

    if not df_all_abl.empty:
        md += [
            "",
            "## 3. Temporal 48h Horizon & Spatial Neighbor Ablation (Exact OOT Impact)",
            "",
            "| Suite | Pipeline | Feature Set | Regime | Ablation | Baseline MAE | Ablated MAE | Delta MAE | Rel Increase (%) |",
            "| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |",
        ]
        for _, r in df_all_abl.sort_values(["suite", "pipeline", "feature_set", "regime", "delta_mae"], ascending=[True, True, True, True, False]).iterrows():
            md.append(
                f"| `{r['suite']}` | `{r['pipeline']}` | `{r['feature_set']}` | `{r['regime']}` | "
                f"`{r['ablation']}` | {_fmt(r['baseline_mae'], 3)} | {_fmt(r['ablated_mae'], 3)} | "
                f"**+{_fmt(r['delta_mae'], 3)}** | +{_fmt(r['rel_mae_increase_pct'], 2)}% |"
            )

    st_runs = [s for s in summaries if s.get("st_gnn_component_shares")]
    if st_runs:
        md += [
            "",
            "## 4. ST-SatGNN Component Attribution Share (Self vs Upwind Neighbors vs Edge Geometry)",
            "",
            "| Feature Set | Regime | Self 48h IR (%) | Self Static Topo (%) | Upwind Neighbor IR (%) | Edge Geometry (%) |",
            "| :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
        for s in st_runs:
            sh = s["st_gnn_component_shares"]
            md.append(
                f"| `{s['feature_set']}` | `{s['regime']}` | "
                f"**{sh['self_dynamic_48h_share'] * 100:.1f}%** | {sh['self_static_topo_share'] * 100:.1f}% | "
                f"**{sh['upwind_neighbor_ir_share'] * 100:.1f}%** | {sh['edge_geometry_share'] * 100:.1f}% |"
            )

    if skipped:
        md += [
            "",
            "## 5. Skipped Directories",
            "",
        ]
        for sk in skipped:
            md.append(f"- `[{sk['suite']}] {sk['pipeline']}/{sk['exp_dir']}`: {sk['reason']}")

    md_path = out_dir / f"dl_explainability_report_{pol}.md"
    md_path.write_text("\n".join(md) + "\n", encoding="utf-8")
    return md_path


# ==============================================================================
# CLI ENTRYPOINT
# ==============================================================================

def _resolve_default_report_dir(
    pollutant: str,
    suite_arg: str,
    runs: Sequence[Dict[str, Any]],
) -> Path:
    reports_root = get_reports_dir(pollutant)
    suites_found = {str(r.get("suite", "")) for r in runs} - {""}
    if suite_arg == "v1" or suites_found == {"v1"}:
        return reports_root / "day_night_dl" / "explainability"
    if suite_arg == "v2" or suites_found == {"v2"}:
        return reports_root / "dl_v2" / "explainability"
    return reports_root / "explainability"


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Generate GradientSHAP, Intrinsic (VSN/Attention/FiLM), and PFI explainability reports for v1 & v2 DL models."
    )
    p.add_argument("--dir-data", "--data-dir", dest="dir_data", default=None, help="External data directory")
    p.add_argument("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir", dest="dir_output", default=None, help="External outputs directory")
    p.add_argument("--matrix", default=None, help="Optional explicit path to unified_<pol>_matrix.parquet")
    p.add_argument("--pollutant", choices=["pm25", "pm10"], default="pm25", help="Target pollutant (default: pm25)")
    p.add_argument("--suite", choices=["auto", "all", "v1", "v2"], default="auto", help="Which suite(s) to scan (default: auto)")
    p.add_argument("--models", default="all", help="Comma-separated models/aliases (e.g. 01,04,05,06,08 or vsn_tcn_patch,st_sat_gnn) or 'all'")
    p.add_argument("--feature-sets", default=None, help="Optional comma filter: pure_satellite,full,full_ecmwf")
    p.add_argument("--regimes", default=None, help="Optional comma filter: single24h,day,night")
    p.add_argument("--providers", default=None, help="Optional comma filter: Air4Thai,AirGradient,Combined")
    p.add_argument("--split-date", default="2026-01-01", help="Fallback OOT split date when not in report JSON (default: 2026-01-01)")
    p.add_argument("--tz", default="Asia/Bangkok", help="Local timezone for Day/Night slicing (default: Asia/Bangkok)")
    p.add_argument("--day-start-hour", type=int, default=6)
    p.add_argument("--day-end-hour", type=int, default=18)

    # Sampling & compute controls
    p.add_argument("--n-explain", type=int, default=1024, help="OOT samples for GradientSHAP & Intrinsic explanations (default: 1024)")
    p.add_argument("--n-background", type=int, default=64, help="Train background samples for Expected Gradients (default: 64)")
    p.add_argument("--n-ig-steps", type=int, default=16, help="Expected Gradients interpolation steps per sample (default: 16)")
    p.add_argument("--n-pfi", type=int, default=4096, help="OOT samples for exact K-fold Group/Feature PFI & Ablation (default: 4096)")
    p.add_argument("--pfi-repeats", type=int, default=1, help="Number of permutation repeats for PFI (default: 1)")
    p.add_argument("--max-folds", type=int, default=None, help="Optional cap on folds per run (default: all folds)")
    p.add_argument("--batch-size", type=int, default=128, help="Batch size for GradientSHAP/inference (default: 128)")
    p.add_argument("--device", default="auto", help="Compute device: auto, cuda, cpu (default: auto)")
    p.add_argument("--seed", type=int, default=42)

    # Module toggles
    p.add_argument("--skip-grad-shap", action="store_true", default=False, help="Skip Expected Gradients (GradientSHAP)")
    p.add_argument("--skip-intrinsic", action="store_true", default=False, help="Skip built-in VSN/Attention/FiLM exports")
    p.add_argument("--skip-pfi", action="store_true", default=False, help="Skip Permutation Feature Importance & Ablation")
    p.add_argument("--skip-plots", action="store_true", default=False, help="Skip generating PNG plots (export CSV/MD only)")
    p.add_argument("--resume", dest="resume", action="store_true", default=True, help="Reuse finished run_summary.json folders (default: True)")
    p.add_argument("--no-resume", dest="resume", action="store_false", help="Recompute all runs from scratch")
    p.add_argument("--report-dir", default=None, help="Override output directory for explainability reports")
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> None:
    args = parse_args(argv)
    configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    set_deterministic_seed(args.seed)

    pol = args.pollutant.lower()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"
    device = resolve_device(args.device)

    model_filter = _expand_model_filter(args.models)
    fs_filter = [x.strip().lower() for x in args.feature_sets.split(",") if x.strip()] if args.feature_sets else None
    regime_filter = [x.strip().lower() for x in args.regimes.split(",") if x.strip()] if args.regimes else None
    prov_filter = [x.strip().lower() for x in args.providers.split(",") if x.strip()] if args.providers else None

    models_root = get_models_dir(pol)
    reports_root = get_reports_dir(pol)
    runs, skipped = _discover_explainable_runs(
        models_root=models_root,
        reports_root=reports_root,
        pollutant=pol,
        suite=args.suite,
        model_filter=model_filter,
        fs_filter=fs_filter,
        regime_filter=regime_filter,
        provider_filter=prov_filter,
    )

    for sk in skipped:
        logger.info("⏭ Skipping [%s] %s/%s: %s", sk["suite"], sk["pipeline"], sk["exp_dir"], sk["reason"])

    if not runs:
        scanned = ", ".join(str(models_root / sub) for _, sub in _resolve_suites(args.suite))
        logger.warning("No explainable DL fold_*.pt checkpoints found under [%s].", scanned)
        return

    out_dir = Path(args.report_dir) if args.report_dir else _resolve_default_report_dir(pol, args.suite, runs)
    out_dir.mkdir(parents=True, exist_ok=True)

    logger.info("=" * 80)
    logger.info("🧠 DL EXPLAINABILITY SUITE (%s) | Device=%s | Discovered %d run(s)", pol.upper(), device, len(runs))
    logger.info("  • Output Dir : %s", out_dir)
    logger.info("  • Sampling   : n_explain=%d | n_bg=%d | ig_steps=%d | n_pfi=%d (repeats=%d)",
                args.n_explain, args.n_background, args.n_ig_steps, args.n_pfi, args.pfi_repeats)
    logger.info("=" * 80)

    matrix_path = resolve_matrix_path(pol, args.matrix)
    df_matrix = _load_unified_matrix_once(matrix_path, target_col=target_col)
    station_region_map = _load_station_region_map(df_matrix)
    timeline_cache: Dict[Tuple[Any, ...], Any] = {}

    summaries: List[Dict[str, Any]] = []
    for idx, run in enumerate(runs, start=1):
        logger.info("\n▶ Run [%d/%d]: [%s] %s / %s", idx, len(runs), run["suite"], run["pipeline_key"], run["exp_dir"].name)
        try:
            res = _explain_single_run(
                run=run,
                df_matrix=df_matrix,
                station_region_map=station_region_map,
                timeline_cache=timeline_cache,
                out_root=out_dir,
                args=args,
                device=device,
            )
            if res is not None:
                summaries.append(res)
        except Exception as exc:
            logger.exception("Failed explaining [%s] %s/%s: %s", run["suite"], run["pipeline_key"], run["exp_dir"].name, exc)
        finally:
            _release_memory(device)

    md_path = _build_master_outputs(out_dir, summaries, skipped, pollutant=pol, skip_plots=args.skip_plots)
    logger.info("\n" + "=" * 80)
    logger.info("✅ DL EXPLAINABILITY COMPLETE (%s): %d/%d runs exported", pol.upper(), len(summaries), len(runs))
    logger.info("  • Master Report : %s", md_path)
    logger.info("  • Output Folder : %s", out_dir)
    logger.info("=" * 80)


if __name__ == "__main__":
    main()
