"""
Shared ONNX Export, Discovery, Preprocessing & CPU Inference Utilities
for DL v1 (day_night_dl) and DL v2 (dl_v2) Models.
"""

from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import torch
import torch.nn as nn

from src.features.feature_matrix_builder import attach_ecmwf_derived_features
from src.models.dl import ALL_DL_ARCH_REGISTRY
from src.models.dl.common import (
    DEFAULT_QUANTILES,
    FoldFeatureScaler,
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
)
from src.models.dl.trainer import (
    FEATURE_SET_MAP,
    _build_oot_timeline_with_history,
    _safe_torch_load,
    assign_day_night_mask,
    build_dl_model,
    filter_provider,
)

logger = logging.getLogger("DLOnnxUtils")

SUITE_SUBDIRS: Tuple[Tuple[str, str], ...] = (
    ("v1", "day_night_dl"),
    ("v2", "dl_v2"),
)

EXP_DIR_RE = re.compile(
    r"^exp_(?P<res>[^_]+)_(?P<fs>pure_satellite|full_ecmwf|full)_(?P<prov>.+?)_(?P<regime>single24h|day|night)_(?P<pol>pm25|pm10)$"
)

MODEL_ALIASES: Dict[str, Tuple[str, ...]] = {
    "01": ("temporal_ir_net",),
    "1": ("temporal_ir_net",),
    "tcn": ("temporal_ir_net",),
    "irnet": ("temporal_ir_net",),
    "01b": ("ir_pinball",),
    "pinball": ("ir_pinball",),
    "01c": ("ir_hybrid",),
    "hybrid": ("ir_hybrid",),
    "02": ("tabm",),
    "2": ("tabm",),
    "03": ("itransformer",),
    "3": ("itransformer",),
    "itrans": ("itransformer",),
    "04": ("tft_lite",),
    "4": ("tft_lite",),
    "tft": ("tft_lite",),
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


def _detect_torch_numpy() -> bool:
    try:
        _ = torch.from_numpy(np.zeros(1, dtype=np.float32)).numpy()
        return True
    except Exception:
        return False


TORCH_HAS_NUMPY: bool = _detect_torch_numpy()


def to_tensor_cpu(arr: np.ndarray, dtype: Optional[torch.dtype] = None) -> torch.Tensor:
    """Converts a NumPy array to a CPU torch.Tensor even when PyTorch lacks NumPy ABI compatibility."""
    if TORCH_HAS_NUMPY:
        t = torch.from_numpy(np.ascontiguousarray(arr))
        return t.to(dtype=dtype) if dtype is not None else t
    t_dtype = dtype or (torch.int64 if np.issubdtype(arr.dtype, np.integer) else torch.float32)
    return torch.tensor(arr.tolist(), dtype=t_dtype)


def to_numpy_f32(t: torch.Tensor) -> np.ndarray:
    """Converts a torch.Tensor to float32 ndarray safely across NumPy 1.x/2.x ABI setups."""
    t_cpu = t.detach().cpu()
    if TORCH_HAS_NUMPY:
        return np.asarray(t_cpu.numpy(), dtype=np.float32)
    return np.asarray(t_cpu.tolist(), dtype=np.float32)


def resolve_suites(suite_arg: str) -> List[Tuple[str, str]]:
    s = (suite_arg or "auto").strip().lower()
    if s in ("auto", "all"):
        return list(SUITE_SUBDIRS)
    if s == "v1":
        return [("v1", "day_night_dl")]
    if s == "v2":
        return [("v2", "dl_v2")]
    raise ValueError(f"Unsupported suite '{suite_arg}'. Expected auto, all, v1, or v2.")


def expand_model_filter(raw_models: Optional[str]) -> Optional[List[str]]:
    if not raw_models or raw_models.strip().lower() == "all":
        return None
    expanded: List[str] = []
    for tok in raw_models.split(","):
        t = tok.strip()
        if not t:
            continue
        low = t.lower()
        if low in MODEL_ALIASES:
            for target in MODEL_ALIASES[low]:
                if target not in expanded:
                    expanded.append(target)
        elif t not in expanded:
            expanded.append(t)
    return expanded or None


def matches_model_filter(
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


def canonical_provider_name(prov_slug: str) -> str:
    low = prov_slug.strip().lower()
    if low == "air4thai":
        return "Air4Thai"
    if low == "airgradient":
        return "AirGradient"
    if low == "combined":
        return "Combined"
    return prov_slug


def parse_exp_dir(exp_dir: Path, pipeline_key: str) -> Dict[str, Any]:
    m = EXP_DIR_RE.match(exp_dir.name)
    meta: Dict[str, Any] = {
        "pipeline_key": pipeline_key,
        "feature_set": m.group("fs") if m else "unknown",
        "provider": canonical_provider_name(m.group("prov")) if m else "Air4Thai",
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


def read_pipeline_report_config(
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


def _fold_sort_key(path: Path) -> int:
    parts = path.stem.split("_")
    return int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 999


def discover_pt_runs(
    models_root: Path,
    reports_root: Path,
    pollutant: str,
    suite: str,
    model_filter: Optional[List[str]],
    fs_filter: Optional[List[str]],
    regime_filter: Optional[List[str]],
    provider_filter: Optional[List[str]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, str]]]:
    """Discovers saved PyTorch fold_*.pt runs across day_night_dl/ (v1) and dl_v2/ (v2)."""
    runs: List[Dict[str, Any]] = []
    skipped: List[Dict[str, str]] = []

    for suite_label, subdir_name in resolve_suites(suite):
        suite_root = models_root / subdir_name
        if not suite_root.exists():
            continue

        for pipe_dir in sorted(suite_root.iterdir()):
            if not pipe_dir.is_dir():
                continue
            pipeline_key = pipe_dir.name
            if not matches_model_filter(suite_label, subdir_name, pipeline_key, model_filter):
                continue

            rep_cfg = read_pipeline_report_config(reports_root, subdir_name, pipeline_key, pollutant)

            for exp_dir in sorted(pipe_dir.iterdir()):
                if not exp_dir.is_dir() or not exp_dir.name.startswith("exp_"):
                    continue
                if not exp_dir.name.endswith(f"_{pollutant}"):
                    continue

                meta = parse_exp_dir(exp_dir, pipeline_key)
                if fs_filter and meta["feature_set"].lower() not in fs_filter:
                    continue
                if regime_filter and meta["regime"].lower() not in regime_filter:
                    continue
                if provider_filter and meta["provider"].lower() not in provider_filter:
                    continue

                fold_ckpts = sorted(exp_dir.glob("fold_*.pt"), key=_fold_sort_key)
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


def discover_onnx_runs(
    onnx_root: Path,
    pollutant: str,
    suite: str,
    model_filter: Optional[List[str]],
    fs_filter: Optional[List[str]],
    regime_filter: Optional[List[str]],
    provider_filter: Optional[List[str]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, str]]]:
    """Discovers exported ONNX experiment manifests under <onnx_root>/<suite_subdir>/<pipeline>/<exp_dir>/."""
    runs: List[Dict[str, Any]] = []
    skipped: List[Dict[str, str]] = []

    for suite_label, subdir_name in resolve_suites(suite):
        suite_root = onnx_root / subdir_name
        if not suite_root.exists():
            continue

        for pipe_dir in sorted(suite_root.iterdir()):
            if not pipe_dir.is_dir():
                continue
            pipeline_key = pipe_dir.name
            if not matches_model_filter(suite_label, subdir_name, pipeline_key, model_filter):
                continue

            for exp_dir in sorted(pipe_dir.iterdir()):
                if not exp_dir.is_dir() or not exp_dir.name.startswith("exp_"):
                    continue
                if not exp_dir.name.endswith(f"_{pollutant}"):
                    continue

                manifest_path = exp_dir / "onnx_manifest.json"
                if not manifest_path.exists():
                    skipped.append({
                        "suite": suite_label,
                        "pipeline": pipeline_key,
                        "exp_dir": exp_dir.name,
                        "reason": "missing onnx_manifest.json",
                    })
                    continue

                try:
                    with open(manifest_path, "r", encoding="utf-8") as f:
                        manifest = json.load(f)
                except Exception as exc:
                    skipped.append({
                        "suite": suite_label,
                        "pipeline": pipeline_key,
                        "exp_dir": exp_dir.name,
                        "reason": f"invalid onnx_manifest.json ({exc})",
                    })
                    continue

                fs = str(manifest.get("feature_set", "unknown"))
                regime = str(manifest.get("regime", "unknown"))
                provider = str(manifest.get("provider", "Air4Thai"))
                if fs_filter and fs.lower() not in fs_filter:
                    continue
                if regime_filter and regime.lower() not in regime_filter:
                    continue
                if provider_filter and provider.lower() not in provider_filter:
                    continue

                folds = manifest.get("folds", [])
                valid_folds = []
                for f_entry in folds:
                    onnx_file = exp_dir / Path(f_entry["onnx_file"]).name
                    if onnx_file.exists():
                        entry = dict(f_entry)
                        entry["onnx_path"] = onnx_file
                        valid_folds.append(entry)

                if not valid_folds:
                    skipped.append({
                        "suite": suite_label,
                        "pipeline": pipeline_key,
                        "exp_dir": exp_dir.name,
                        "reason": "no fold_*.onnx files found",
                    })
                    continue

                runs.append({
                    "suite": suite_label,
                    "suite_subdir": subdir_name,
                    "pipeline_key": pipeline_key,
                    "exp_dir": exp_dir,
                    "manifest_path": manifest_path,
                    "manifest": manifest,
                    "folds": valid_folds,
                    "feature_set": fs,
                    "provider": provider,
                    "regime": regime,
                    "resolution": str(manifest.get("resolution", "2km")),
                })

    return runs, skipped


def extract_checkpoint_schema(
    first_ckpt: Dict[str, Any],
    run: Dict[str, Any],
    default_split_date: str = "2026-01-01",
) -> Dict[str, Any]:
    """Recovers arch_key, input_mode, loss_name, quantiles, feature roles & graph/seq config."""
    arch_key = str(first_ckpt.get("arch_key") or run.get("arch_key") or run["pipeline_key"]).lower()
    loss_name = str(first_ckpt.get("loss_name", "tweedie")).lower()
    quantiles = [float(q) for q in first_ckpt.get("quantiles", DEFAULT_QUANTILES)]
    rep_cfg = run.get("report_config", {}) or {}
    manifest = run.get("manifest", {}) or {}

    if arch_key == "st_sat_gnn":
        input_mode = "spatiotemporal_graph"
        scalers = first_ckpt.get("scalers", {})
        dyn_cols = list((scalers.get("dyn_scaler") or {}).get("columns", []))
        stat_cols = list((scalers.get("stat_scaler") or {}).get("columns", []))
        feature_cols = dyn_cols + stat_cols
        roles = split_feature_roles(feature_cols)
        roles["dynamic_cols"] = dyn_cols
        roles["static_cols"] = stat_cols
        seq_len = int(rep_cfg.get("seq_len", 17))
        cadence_hours = float(rep_cfg.get("cadence_hours", 3.0))
        k_neighbors = int(rep_cfg.get("k_neighbors", 6))
        max_dist_km = float(rep_cfg.get("max_dist_km", 250.0))
        n_nbr_lags = int((first_ckpt.get("model_kwargs") or {}).get("n_nbr_lags", len(DEFAULT_NBR_LAG_HOURS)))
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
        n_nbr_lags = 0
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
        "n_nbr_lags": n_nbr_lags,
        "split_date": split_date,
    }


def instantiate_model_from_ckpt(arch_key: str, ckpt: Dict[str, Any]) -> nn.Module:
    """Builds and loads PyTorch DL model on CPU in eval mode."""
    if arch_key == "st_sat_gnn":
        model = SpatioTemporalSatGNN(**ckpt["model_kwargs"])
    else:
        model = build_dl_model(arch_key, ckpt["model_kwargs"])
    model.load_state_dict(ckpt["model_state_dict"])
    model.cpu()
    model.eval()
    return model


def build_synthetic_inputs(
    input_mode: str,
    batch_size: int,
    seq_len: int,
    roles: Dict[str, List[str]],
    k_neighbors: int = 6,
    n_nbr_lags: int = 4,
    seed: int = 42,
) -> Dict[str, np.ndarray]:
    """Creates deterministic float32 input arrays matching exact model architecture dimensions."""
    rng = np.random.default_rng(seed)
    b = int(batch_size)

    if input_mode == "tabular":
        n_cont = len(roles.get("continuous_cols", []))
        n_bin = len(roles.get("binary_cols", []))
        return {
            "x_cont": rng.standard_normal((b, n_cont), dtype=np.float32),
            "x_bin": rng.integers(0, 2, size=(b, n_bin)).astype(np.float32),
        }

    n_dyn = len(roles.get("dynamic_cols", []))
    n_stat = len(roles.get("static_cols", []))
    obs_mask = np.ones((b, seq_len), dtype=np.float32)
    if seq_len > 2:
        obs_mask[:, :2] = 0.0

    arrays: Dict[str, np.ndarray] = {
        "x_dyn": rng.standard_normal((b, seq_len, n_dyn), dtype=np.float32) * obs_mask[:, :, None],
        "x_stat": rng.standard_normal((b, n_stat), dtype=np.float32),
        "obs_mask": obs_mask,
    }

    if input_mode == "spatiotemporal_graph":
        k = max(1, int(k_neighbors))
        l = max(1, int(n_nbr_lags))
        nbr_mask = np.ones((b, k, l), dtype=np.float32)
        arrays["x_nbr"] = rng.standard_normal((b, k, l, n_dyn), dtype=np.float32) * nbr_mask[:, :, :, None]
        arrays["nbr_mask"] = nbr_mask
        arrays["edge_feat"] = rng.standard_normal((b, k, 6), dtype=np.float32)

    return arrays


def load_unified_matrix_for_eval(matrix_path: Path, target_col: str) -> pd.DataFrame:
    """Loads minimal columns from unified_<pol>_matrix.parquet needed for DL v1/v2 inference."""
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
    df = pd.read_parquet(matrix_path, columns=read_cols)
    df = df.dropna(subset=[target_col]).reset_index(drop=True)
    if "provider" not in df.columns and "source" in df.columns:
        df["provider"] = df["source"]
    df = attach_ecmwf_derived_features(df)
    return df


def prepare_oot_context_for_run(
    df_matrix: pd.DataFrame,
    provider: str,
    regime: str,
    split_date: str,
    target_col: str,
    input_mode: str,
    roles: Dict[str, List[str]],
    seq_len: int,
    cadence_hours: float,
    k_neighbors: int = 6,
    max_dist_km: float = 250.0,
    n_nbr_lags: int = 4,
    tz: str = "Asia/Bangkok",
    day_start_hour: int = 6,
    day_end_hour: int = 18,
    max_rows: Optional[int] = None,
) -> Optional[Dict[str, Any]]:
    """Builds OOT subset + unscaled timeline/graph context once per run for fold scaling & inference."""
    df_p = filter_provider(df_matrix, provider)
    if df_p.empty:
        return None

    ts_utc = get_timestamp_utc_series(df_p)
    split_ts = pd.Timestamp(split_date)
    if split_ts.tzinfo is None:
        split_ts = split_ts.tz_localize("UTC")
    else:
        split_ts = split_ts.tz_convert("UTC")

    train_df_24h = df_p[ts_utc < split_ts].reset_index(drop=True)
    test_df_24h = df_p[ts_utc >= split_ts].reset_index(drop=True)
    if test_df_24h.empty:
        return None

    if regime in ("day", "night"):
        te_is_day = assign_day_night_mask(
            test_df_24h, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour
        ).to_numpy()
        te_pos = np.flatnonzero(te_is_day if regime == "day" else ~te_is_day)
    else:
        te_pos = np.arange(len(test_df_24h), dtype=np.int64)

    if len(te_pos) == 0:
        return None

    if max_rows is not None and max_rows > 0 and len(te_pos) > max_rows:
        idx = np.unique(np.linspace(0, len(te_pos) - 1, max_rows).astype(np.int64))
        te_pos = te_pos[idx]

    y_true = test_df_24h.iloc[te_pos][target_col].to_numpy(dtype=np.float32)

    if input_mode == "tabular":
        return {
            "input_mode": input_mode,
            "df_oot_sub": test_df_24h.iloc[te_pos].reset_index(drop=True),
            "y_true": y_true,
        }

    oot_tl, oot_orig_pos_all = _build_oot_timeline_with_history(
        train_df_24h=train_df_24h,
        test_df_24h=test_df_24h,
        dynamic_cols=roles["dynamic_cols"],
        static_cols=roles["static_cols"],
        target_col=target_col,
        seq_len=seq_len,
        cadence_hours=cadence_hours,
    )
    sample_tl_indices = oot_tl.map_orig_positions_to_timeline(oot_orig_pos_all[te_pos])

    graph: Optional[SpatioTemporalGraphIndex] = None
    if input_mode == "spatiotemporal_graph":
        if not train_df_24h.empty:
            _, _, hist_tail_df = _build_history_tail_df(
                train_df_24h, test_df_24h, seq_len=seq_len, cadence_hours=cadence_hours
            )
            combined_df = pd.concat([hist_tail_df, test_df_24h], ignore_index=True)
        else:
            combined_df = test_df_24h.reset_index(drop=True)
        lags = DEFAULT_NBR_LAG_HOURS[:n_nbr_lags] if n_nbr_lags <= len(DEFAULT_NBR_LAG_HOURS) else tuple(float(i * 3) for i in range(n_nbr_lags))[::-1]
        graph = SpatioTemporalGraphIndex.build(
            df=combined_df,
            timeline=oot_tl,
            k_neighbors=k_neighbors,
            max_dist_km=max_dist_km,
            nbr_lag_hours=lags,
        )

    return {
        "input_mode": input_mode,
        "timeline": oot_tl,
        "graph": graph,
        "sample_tl_indices": sample_tl_indices,
        "y_true": y_true,
    }


def _build_history_tail_df(
    train_df_24h: pd.DataFrame,
    test_df_24h: pd.DataFrame,
    seq_len: int,
    cadence_hours: float,
) -> Tuple[pd.Timestamp, int, pd.DataFrame]:
    test_ts = get_timestamp_utc_series(test_df_24h)
    first_test_ts = test_ts.min()
    lookback_hours = max(float(seq_len) * float(cadence_hours) + 24.0, 48.0)
    hist_start = first_test_ts - pd.Timedelta(hours=lookback_hours)
    train_ts = get_timestamp_utc_series(train_df_24h)
    hist_tail_df = train_df_24h[train_ts >= hist_start].reset_index(drop=True)
    return first_test_ts, len(hist_tail_df), hist_tail_df


def materialize_fold_inputs(
    oot_ctx: Dict[str, Any],
    roles: Dict[str, List[str]],
    scalers: Dict[str, Any],
) -> Dict[str, np.ndarray]:
    """Applies fold-specific scalers and materializes exact NumPy input tensors for ONNX/PyTorch."""
    input_mode = oot_ctx["input_mode"]
    if input_mode == "tabular":
        df_sub = oot_ctx["df_oot_sub"]
        cont_scaler = FoldFeatureScaler.from_state_dict(scalers["cont_scaler"])
        x_cont = cont_scaler.transform(df_sub[roles["continuous_cols"]].to_numpy(dtype=np.float32))
        bin_cols = roles.get("binary_cols", [])
        if bin_cols:
            x_bin = np.clip(
                np.nan_to_num(df_sub[bin_cols].to_numpy(dtype=np.float32), nan=0.0),
                0.0,
                1.0,
            ).astype(np.float32)
        else:
            x_bin = np.zeros((len(df_sub), 0), dtype=np.float32)
        return {"x_cont": x_cont, "x_bin": x_bin}

    tl: CausalTimelineIndex = oot_ctx["timeline"]
    sample_idx: np.ndarray = oot_ctx["sample_tl_indices"]
    dyn_scaler = FoldFeatureScaler.from_state_dict(scalers["dyn_scaler"])
    stat_sc_state = scalers.get("stat_scaler")
    stat_scaler = FoldFeatureScaler.from_state_dict(stat_sc_state) if stat_sc_state else None
    dyn_s, stat_s = build_scaled_timeline_arrays(tl, dyn_scaler, stat_scaler)

    seq_idx = tl.lookback_indices[sample_idx]
    obs_mask = tl.lookback_mask[sample_idx].astype(np.float32, copy=True)
    x_dyn = dyn_s[np.maximum(seq_idx, 0)].astype(np.float32, copy=True)
    x_dyn *= obs_mask[:, :, None]
    x_stat = stat_s[sample_idx].astype(np.float32, copy=True)

    out: Dict[str, np.ndarray] = {
        "x_dyn": x_dyn,
        "x_stat": x_stat,
        "obs_mask": obs_mask,
    }

    if input_mode == "spatiotemporal_graph":
        graph: SpatioTemporalGraphIndex = oot_ctx["graph"]
        n_idx = graph.nbr_indices[sample_idx]
        n_mask = graph.nbr_mask[sample_idx].astype(np.float32, copy=True)
        stn_ids = graph.row_station_idx[sample_idx]
        edge_feat = graph.station_edge_feat[stn_ids].astype(np.float32, copy=True)
        edge_valid = graph.station_edge_valid[stn_ids].astype(np.float32, copy=True)
        n_mask *= edge_valid[:, :, None]
        x_nbr = dyn_s[np.maximum(n_idx, 0)].astype(np.float32, copy=True)
        x_nbr *= n_mask[:, :, :, None]
        out["x_nbr"] = x_nbr
        out["nbr_mask"] = n_mask
        out["edge_feat"] = edge_feat

    return out


def extract_point_and_aux_np(
    output: np.ndarray,
    loss_name: str = "tweedie",
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
) -> Tuple[np.ndarray, Dict[str, np.ndarray]]:
    """NumPy equivalent of extract_point_and_aux_predictions for ONNX outputs."""
    arr = np.asarray(output, dtype=np.float32)
    ln = loss_name.lower()
    aux: Dict[str, np.ndarray] = {}

    if ln == "pinball":
        if arr.ndim == 3:
            q_mean = arr.mean(axis=1)
            mid_idx = int(np.argmin([abs(float(q) - 0.5) for q in quantiles]))
            aux["pred_std_epistemic"] = arr[:, :, mid_idx].std(axis=1)
        else:
            q_mean = arr
            mid_idx = int(np.argmin([abs(float(q) - 0.5) for q in quantiles]))
        for qi, qval in enumerate(quantiles):
            aux[f"pred_p{int(round(float(qval) * 100)):02d}"] = q_mean[:, qi]
        point = np.maximum(q_mean[:, mid_idx], 0.0).astype(np.float32)
        return point, aux

    if arr.ndim == 2:
        point = np.maximum(arr.mean(axis=1), 0.0).astype(np.float32)
        aux["pred_std_epistemic"] = arr.std(axis=1).astype(np.float32)
        return point, aux

    return np.maximum(arr, 0.0).astype(np.float32), aux
