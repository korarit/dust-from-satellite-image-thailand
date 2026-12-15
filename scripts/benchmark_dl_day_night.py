"""
Central Deep Learning Day / Night Benchmark Orchestrator & Leaderboard Aggregator
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Coordinates the 4 standalone DL sub-pipelines (ai-docs/dl-arc/01..04):
  01 / temporal_ir_net : scripts/dl/run_01_temporal_ir_net.py  (Default loss: tweedie)
  02 / tabm            : scripts/dl/run_02_tabm.py             (Default loss: tweedie)
  03 / itransformer    : scripts/dl/run_03_itransformer.py     (Default loss: tweedie)
  04 / tft_lite        : scripts/dl/run_04_tft_lite.py         (Default loss: pinball P10/P50/P90)

Does NOT run or overwrite scripts/benchmark_day_night.py (Core-4 trees).
Instead, if Core-4 Day/Night reports exist under <dir-output>/<pol>/reports/day_night/,
the aggregator automatically includes them as reference rows in the unified Leaderboard!

Usage (Google Colab):
  # 1) Run all 4 DL pipelines sequentially and build unified leaderboard:
  python scripts/benchmark_dl_day_night.py \
      --models all \
      --dir-data /content/drive/MyDrive/dust_project/data \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --pollutant pm25 \
      --providers Air4Thai \
      --feature-sets pure_satellite,full \
      --cv 3

  # 2) Run a subset (supports names or 01..04 shortcuts):
  python scripts/benchmark_dl_day_night.py --models 01,02 --dir-data ... --dir-output ...

  # 3) Aggregate already-finished sub-pipeline runs (e.g. after running 4 separate Colab tabs)
  #    + optional NNLS OOF/OOT blend across available DL architectures:
  python scripts/benchmark_dl_day_night.py \
      --aggregate-only \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --pollutant pm25
"""

from __future__ import annotations

import argparse
import gc
import json
import logging
import os
import subprocess
import sys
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

import numpy as np
import pandas as pd
import torch
from scipy.optimize import minimize, nnls

from src.config.paths import (
    configure_paths,
    ensure_directories,
    get_models_dir,
    get_reports_dir,
)
from src.models.dl import DL_ARCH_KEYS, DL_ARCH_REGISTRY
from src.models.dl.trainer import (
    add_common_dl_cli_args,
    assign_day_night_mask,
    compute_full_slice_metrics,
    resolve_matrix_path,
    run_dl_arch_benchmark,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("DLDayNightCentral")

SUBPIPELINE_SCRIPTS: Dict[str, Path] = {
    "temporal_ir_net": PROJECT_ROOT / "scripts" / "dl" / "run_01_temporal_ir_net.py",
    "tabm": PROJECT_ROOT / "scripts" / "dl" / "run_02_tabm.py",
    "itransformer": PROJECT_ROOT / "scripts" / "dl" / "run_03_itransformer.py",
    "tft_lite": PROJECT_ROOT / "scripts" / "dl" / "run_04_tft_lite.py",
}

MODEL_ALIASES: Dict[str, str] = {
    "01": "temporal_ir_net",
    "1": "temporal_ir_net",
    "tcn": "temporal_ir_net",
    "irnet": "temporal_ir_net",
    "temporal_ir_net": "temporal_ir_net",
    "02": "tabm",
    "2": "tabm",
    "tabm": "tabm",
    "03": "itransformer",
    "3": "itransformer",
    "itrans": "itransformer",
    "itransformer": "itransformer",
    "04": "tft_lite",
    "4": "tft_lite",
    "tft": "tft_lite",
    "tft_lite": "tft_lite",
}


def resolve_selected_models(models_arg: str) -> List[str]:
    """Resolves '--models all' or comma-separated names/aliases into canonical arch keys."""
    raw = (models_arg or "all").strip().lower()
    if raw == "all":
        return list(DL_ARCH_KEYS)
    selected: List[str] = []
    for tok in raw.split(","):
        t = tok.strip().lower()
        if not t:
            continue
        if t not in MODEL_ALIASES:
            raise ValueError(
                f"Unknown model selector '{t}'. Valid: all, {', '.join(DL_ARCH_KEYS)}, or 01..04"
            )
        canon = MODEL_ALIASES[t]
        if canon not in selected:
            selected.append(canon)
    if not selected:
        raise ValueError("No valid DL models selected.")
    return selected


# ==============================================================================
# LEADERBOARD AGGREGATOR & OPTIONAL DL-ONLY NNLS BLEND
# ==============================================================================

def _fmt(val: Any, digits: int = 3) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "N/A"
    return f"{float(val):.{digits}f}"


def _extract_rows_from_report_json(
    data: Dict[str, Any],
    model_family: str,
    loss_label: str,
) -> List[Dict[str, Any]]:
    """Normalizes both DL report JSONs and Core-4 Day/Night JSON into uniform leaderboard rows."""
    rows: List[Dict[str, Any]] = []
    for combo_key, combo in data.get("comparisons", {}).items():
        if combo.get("status") == "dry-run":
            continue
        fs = combo.get("feature_set", "")
        prov = combo.get("provider", "")
        for strat_key, strat_label in (("single_24h", "Single 24h"), ("day_night_split", "Day/Night Split")):
            block = combo.get(strat_key)
            if not isinstance(block, dict) or "oot_all" not in block:
                continue
            oof_all = block.get("oof_all", {})
            oot_all = block.get("oot_all", {})
            oot_day = block.get("oot_day", {})
            oot_night = block.get("oot_night", {})
            rows.append({
                "model": model_family,
                "loss": loss_label,
                "feature_set": fs,
                "provider": prov,
                "strategy": strat_label,
                "n_params": block.get("n_params", block.get("n_params_per_model", None)),
                "oof_all_mae": oof_all.get("mae", float("nan")),
                "oof_all_r2": oof_all.get("r2", float("nan")),
                "oot_all_mae": oot_all.get("mae", float("nan")),
                "oot_all_rmse": oot_all.get("rmse", float("nan")),
                "oot_all_r2": oot_all.get("r2", float("nan")),
                "oot_all_pearson_r": oot_all.get("pearson_r", float("nan")),
                "oot_all_aqi_acc": oot_all.get("aqi_acc", float("nan")),
                "oot_all_high_risk_recall": oot_all.get("high_risk_recall", float("nan")),
                "oot_day_mae": oot_day.get("mae", float("nan")),
                "oot_night_mae": oot_night.get("mae", float("nan")),
                "oot_oof_gap": (
                    round(float(oot_all["mae"]) - float(oof_all["mae"]), 4)
                    if oot_all.get("mae") is not None
                    and oof_all.get("mae") is not None
                    and not np.isnan(float(oot_all["mae"]))
                    and not np.isnan(float(oof_all["mae"]))
                    else float("nan")
                ),
                "fit_total_seconds": block.get("fit_total_seconds", float("nan")),
            })
    return rows


def _parse_combo_stem(stem: str) -> Tuple[str, str]:
    """Splits a combo stem like 'pure_satellite_air4thai' or 'full_ecmwf_air4thai' into (feature_set, provider)."""
    if stem.startswith("pure_satellite_"):
        fs, prov = "pure_satellite", stem[len("pure_satellite_"):]
    elif stem.startswith("full_ecmwf_"):
        fs, prov = "full_ecmwf", stem[len("full_ecmwf_"):]
    elif stem.startswith("full_"):
        fs, prov = "full", stem[len("full_"):]
    else:
        parts = stem.rsplit("_", 1)
        fs, prov = (parts[0], parts[1]) if len(parts) == 2 else (stem, "unknown")
    prov_norm = {
        "air4thai": "Air4Thai",
        "airgradient": "AirGradient",
        "combined": "Combined",
    }.get(prov.lower(), prov)
    return fs, prov_norm


def _fit_regularized_mae_simplex_weights(
    P_oof: np.ndarray,
    y_oof: np.ndarray,
    reg_lambda: float = 0.15,
    smooth_eps: float = 0.05,
) -> np.ndarray:
    """
    Fits non-negative simplex weights (w >= 0, sum(w) = 1) strictly on OOF by minimizing
    scale-normalized smooth MAE plus L2 shrinkage toward uniform weights (1/K).
    This directly targets MAE while preventing an OOF-overfitting architecture from
    monopolizing ensemble weight over better-generalizing peers.
    """
    k = int(P_oof.shape[1])
    u = np.full(k, 1.0 / k, dtype=np.float64)
    if k <= 1:
        return u

    per_model_mae = np.mean(np.abs(P_oof - y_oof[:, None]), axis=0)
    best_mae = float(np.min(per_model_mae))
    scale = max(best_mae, 1e-6)
    n = float(P_oof.shape[0])
    lam = max(float(reg_lambda), 0.0)

    def _obj_and_grad(w: np.ndarray) -> Tuple[float, np.ndarray]:
        resid = P_oof @ w - y_oof
        denom = np.sqrt(resid * resid + smooth_eps * smooth_eps)
        loss = float(np.mean(denom)) / scale + lam * float(np.sum((w - u) ** 2))
        grad = (P_oof.T @ (resid / denom)) / (n * scale) + 2.0 * lam * (w - u)
        return loss, grad

    res = minimize(
        _obj_and_grad,
        x0=u.copy(),
        jac=True,
        method="SLSQP",
        bounds=[(0.0, 1.0)] * k,
        constraints=[{"type": "eq", "fun": lambda w: float(np.sum(w) - 1.0), "jac": lambda w: np.ones(k)}],
        options={"ftol": 1e-8, "maxiter": 200},
    )
    w = np.clip(res.x if res.success and np.all(np.isfinite(res.x)) else u, 0.0, 1.0)
    w_sum = float(w.sum())
    return (w / w_sum) if w_sum > 1e-9 else u


def _evaluate_blend_candidate(
    strategy_label: str,
    blend_method: str,
    model_label: str,
    fs: str,
    prov: str,
    archs: List[str],
    oof_dfs: List[pd.DataFrame],
    oot_dfs: List[pd.DataFrame],
    weights: np.ndarray,
    pollutant: str,
) -> Dict[str, Any]:
    """Evaluates a fitted OOF blend weight vector on both OOF and OOT 2026."""
    y_oof = oof_dfs[0]["y_true"].to_numpy(dtype=np.float64)
    P_oof = np.column_stack([d["y_pred"].to_numpy(dtype=np.float64) for d in oof_dfs])
    oof_blend = np.maximum(P_oof @ weights, 0.0)

    y_oot = oot_dfs[0]["y_true"].to_numpy(dtype=np.float64)
    P_oot = np.column_stack([d["y_pred"].to_numpy(dtype=np.float64) for d in oot_dfs])
    oot_blend = np.maximum(P_oot @ weights, 0.0)

    oof_m = compute_full_slice_metrics(y_oof, oof_blend, pollutant=pollutant)
    oot_m = compute_full_slice_metrics(y_oot, oot_blend, pollutant=pollutant)
    if "timestamp" in oot_dfs[0].columns or "timestamp_utc" in oot_dfs[0].columns:
        dm_oot = assign_day_night_mask(oot_dfs[0]).to_numpy(dtype=bool)
        oot_day_m = compute_full_slice_metrics(y_oot[dm_oot], oot_blend[dm_oot], pollutant=pollutant)
        oot_night_m = compute_full_slice_metrics(y_oot[~dm_oot], oot_blend[~dm_oot], pollutant=pollutant)
    else:
        oot_day_m = oot_night_m = compute_full_slice_metrics([], [], pollutant=pollutant)

    return {
        "strategy": strategy_label,
        "blend_method": blend_method,
        "model_label": model_label,
        "feature_set": fs,
        "provider": prov,
        "architectures": archs,
        "weights": {a: round(float(w), 4) for a, w in zip(archs, weights)},
        "oof_all": oof_m,
        "oot_all": oot_m,
        "oot_day": oot_day_m,
        "oot_night": oot_night_m,
    }


def _compute_dl_nnls_blends(
    dl_models_root: Path,
    pollutant: str,
    blend_reg: float = 0.15,
) -> List[Dict[str, Any]]:
    """
    Discovers saved OOF/OOT prediction parquets for BOTH:
      1. Single 24h      : <arch>/exp_2km_<fs>_<prov>_single24h_<pol>/{oof,oot}_preds.parquet
      2. Day/Night Split : <arch>/stitched_day_night_{oof,oot}_<fs>_<prov>_<pol>.parquet

    For every (regime, feature_set, provider) with >= 2 aligned DL architectures, computes:
      - Standard OOF NNLS Blend across all available architectures (`nnls`)
      - Regularized Sequence MAE Simplex Blend (`reg_mae`) across sequence architectures only
        (excluding tabular TabM, with L2 shrinkage toward uniform to prevent OOF-overfit dominance)
    """
    pol = pollutant.lower()
    # Map (strategy_label, feature_set, provider) -> {arch: (oof_path, oot_path)}
    combo_arch_files: Dict[Tuple[str, str, str], Dict[str, Tuple[Path, Path]]] = {}

    for arch in DL_ARCH_KEYS:
        arch_dir = dl_models_root / arch
        if not arch_dir.exists():
            continue

        # 1) Single 24h prediction parquets saved by _train_regime_cv
        single_suffix = f"_single24h_{pol}"
        for single_dir in arch_dir.glob(f"exp_2km_*{single_suffix}"):
            if not single_dir.is_dir():
                continue
            oof_p = single_dir / "oof_preds.parquet"
            oot_p = single_dir / "oot_preds.parquet"
            if not (oof_p.exists() and oot_p.exists()):
                continue
            stem = single_dir.name[len("exp_2km_") : -len(single_suffix)]
            fs, prov_norm = _parse_combo_stem(stem)
            combo_arch_files.setdefault(("Single 24h", fs, prov_norm), {})[arch] = (oof_p, oot_p)

        # 2) Stitched Day/Night prediction parquets
        for oof_p in arch_dir.glob(f"stitched_day_night_oof_*_{pol}.parquet"):
            stem = oof_p.name.replace("stitched_day_night_oof_", "").replace(f"_{pol}.parquet", "")
            oot_p = arch_dir / f"stitched_day_night_oot_{stem}_{pol}.parquet"
            if not oot_p.exists():
                continue
            fs, prov_norm = _parse_combo_stem(stem)
            combo_arch_files.setdefault(("Day/Night Split", fs, prov_norm), {})[arch] = (oof_p, oot_p)

    blend_results: List[Dict[str, Any]] = []
    for (strategy_label, fs, prov), arch_map in sorted(combo_arch_files.items()):
        if len(arch_map) < 2:
            continue
        archs = sorted(arch_map.keys())
        oof_dfs_map = {a: pd.read_parquet(arch_map[a][0]) for a in archs}
        oot_dfs_map = {a: pd.read_parquet(arch_map[a][1]) for a in archs}

        oof_dfs = [oof_dfs_map[a] for a in archs]
        oot_dfs = [oot_dfs_map[a] for a in archs]

        # Verify aligned lengths
        n_oof = len(oof_dfs[0])
        n_oot = len(oot_dfs[0])
        if any(len(d) != n_oof for d in oof_dfs) or any(len(d) != n_oot for d in oot_dfs):
            continue
        if n_oof < 10 or n_oot < 2:
            continue

        y_oof = oof_dfs[0]["y_true"].to_numpy(dtype=np.float64)
        P_oof = np.column_stack([d["y_pred"].to_numpy(dtype=np.float64) for d in oof_dfs])
        valid = np.isfinite(y_oof) & np.all(np.isfinite(P_oof), axis=1)
        if int(valid.sum()) < 10:
            continue

        # A) Standard OOF NNLS across all available architectures
        raw_w, _ = nnls(P_oof[valid], y_oof[valid])
        w_sum = float(raw_w.sum())
        w_nnls = raw_w / w_sum if w_sum > 1e-9 else np.full(len(archs), 1.0 / len(archs))
        blend_results.append(
            _evaluate_blend_candidate(
                strategy_label=strategy_label,
                blend_method="nnls",
                model_label=f"DL-NNLS Blend ({len(archs)} archs)",
                fs=fs,
                prov=prov,
                archs=archs,
                oof_dfs=oof_dfs,
                oot_dfs=oot_dfs,
                weights=w_nnls,
                pollutant=pol,
            )
        )

        # B) Regularized Sequence MAE Simplex Blend (sequence architectures only)
        seq_archs = [a for a in archs if DL_ARCH_REGISTRY[a].input_mode == "sequence"]
        if len(seq_archs) >= 2:
            seq_oof_dfs = [oof_dfs_map[a] for a in seq_archs]
            seq_oot_dfs = [oot_dfs_map[a] for a in seq_archs]
            P_seq_oof = np.column_stack([d["y_pred"].to_numpy(dtype=np.float64) for d in seq_oof_dfs])
            seq_valid = np.isfinite(y_oof) & np.all(np.isfinite(P_seq_oof), axis=1)
            if int(seq_valid.sum()) >= 10:
                w_reg = _fit_regularized_mae_simplex_weights(
                    P_seq_oof[seq_valid],
                    y_oof[seq_valid],
                    reg_lambda=blend_reg,
                )
                blend_results.append(
                    _evaluate_blend_candidate(
                        strategy_label=strategy_label,
                        blend_method="reg_mae",
                        model_label=f"DL-Seq RegBlend ({len(seq_archs)} seq archs)",
                        fs=fs,
                        prov=prov,
                        archs=seq_archs,
                        oof_dfs=seq_oof_dfs,
                        oot_dfs=seq_oot_dfs,
                        weights=w_reg,
                        pollutant=pol,
                    )
                )
    return blend_results


def aggregate_dl_leaderboard(
    pollutant: str = "pm25",
    dl_reports_root: Optional[Path] = None,
    dl_models_root: Optional[Path] = None,
    core4_report_path: Optional[Path] = None,
    blend_reg: float = 0.15,
) -> Dict[str, Any]:
    """
    Aggregates all finished DL sub-pipeline reports (plus Core-4 Day/Night reference if present)
    into a unified Markdown, JSON, and CSV Leaderboard.
    """
    pol = pollutant.lower()
    pol_up = pol.upper()
    reports_root = dl_reports_root or (get_reports_dir(pol) / "day_night_dl")
    models_root = dl_models_root or (get_models_dir(pol) / "day_night_dl")
    reports_root.mkdir(parents=True, exist_ok=True)

    all_rows: List[Dict[str, Any]] = []
    sources_found: Dict[str, str] = {}

    # 1) Optional Core-4 Day/Night reference (read-only — never executed here!)
    c4_path = core4_report_path or (get_reports_dir(pol) / "day_night" / f"day_night_benchmark_{pol}.json")
    if c4_path.exists():
        try:
            with open(c4_path, "r", encoding="utf-8") as f:
                c4_data = json.load(f)
            c4_rows = _extract_rows_from_report_json(c4_data, model_family="Core-4 Trees (Ref)", loss_label="tweedie/mse")
            all_rows.extend(c4_rows)
            sources_found["core4_reference"] = str(c4_path)
        except Exception as exc:
            logger.warning("Could not read Core-4 reference report %s: %s", c4_path, exc)

    # 2) All 4 DL sub-pipeline JSON reports
    for arch in DL_ARCH_KEYS:
        rep_json = reports_root / arch / f"dl_{arch}_{pol}.json"
        if not rep_json.exists():
            continue
        try:
            with open(rep_json, "r", encoding="utf-8") as f:
                arch_data = json.load(f)
            loss_lbl = arch_data.get("config", {}).get("loss_name", DL_ARCH_REGISTRY[arch].default_loss)
            arch_rows = _extract_rows_from_report_json(
                arch_data,
                model_family=DL_ARCH_REGISTRY[arch].display_name,
                loss_label=loss_lbl,
            )
            all_rows.extend(arch_rows)
            sources_found[arch] = str(rep_json)
        except Exception as exc:
            logger.warning("Could not read DL report %s: %s", rep_json, exc)

    # 3) Multi-architecture DL blends (both Single 24h and Day/Night Split, NNLS + Regularized Sequence Blend)
    blends = _compute_dl_nnls_blends(models_root, pollutant=pol, blend_reg=blend_reg)
    for b in blends:
        all_rows.append({
            "model": b["model_label"],
            "loss": b["blend_method"],
            "feature_set": b["feature_set"],
            "provider": b["provider"],
            "strategy": b["strategy"],
            "n_params": None,
            "oof_all_mae": b["oof_all"]["mae"],
            "oof_all_r2": b["oof_all"]["r2"],
            "oot_all_mae": b["oot_all"]["mae"],
            "oot_all_rmse": b["oot_all"]["rmse"],
            "oot_all_r2": b["oot_all"]["r2"],
            "oot_all_pearson_r": b["oot_all"]["pearson_r"],
            "oot_all_aqi_acc": b["oot_all"]["aqi_acc"],
            "oot_all_high_risk_recall": b["oot_all"]["high_risk_recall"],
            "oot_day_mae": b.get("oot_day", {}).get("mae", float("nan")),
            "oot_night_mae": b.get("oot_night", {}).get("mae", float("nan")),
            "oot_oof_gap": (
                round(b["oot_all"]["mae"] - b["oof_all"]["mae"], 4)
                if not np.isnan(b["oot_all"]["mae"]) and not np.isnan(b["oof_all"]["mae"])
                else float("nan")
            ),
            "fit_total_seconds": 0.0,
        })

    # Sort leaderboard cleanly by (feature_set, provider, oot_all_mae ascending)
    df_lb = pd.DataFrame(all_rows)
    if not df_lb.empty:
        df_lb = df_lb.sort_values(
            by=["feature_set", "provider", "oot_all_mae", "oof_all_mae"],
            ascending=[True, True, True, True],
            na_position="last",
        ).reset_index(drop=True)

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "pollutant": pol,
        "sources_found": sources_found,
        "n_rows": len(df_lb),
        "rows": df_lb.to_dict(orient="records") if not df_lb.empty else [],
        "dl_nnls_blends": blends,
    }

    json_path = reports_root / f"dl_day_night_leaderboard_{pol}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, default=str)

    csv_path = reports_root / f"dl_day_night_leaderboard_{pol}.csv"
    df_lb.to_csv(csv_path, index=False)

    md: List[str] = [
        f"# 🏆 Deep Learning Day / Night Leaderboard ({pol_up})",
        "",
        f"> Generated: `{payload['generated_at']}`",
        f"> Sources aggregated ({len(sources_found)}): `{', '.join(sources_found.keys()) or 'none'}`",
        "",
        "## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)",
        "",
        "| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |",
        "| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    if not df_lb.empty:
        for _, r in df_lb.iterrows():
            md.append(
                f"| `{r['feature_set']}` | {r['provider']} | {r['model']} | **{r['strategy']}** | `{r['loss']}` | "
                f"{_fmt(r['oof_all_mae'], 3)} | **{_fmt(r['oot_all_mae'], 3)}** | **{_fmt(r['oot_all_r2'], 4)}** | "
                f"{_fmt(r['oot_day_mae'], 3)} | {_fmt(r['oot_night_mae'], 3)} | "
                f"{_fmt(r['oot_all_aqi_acc'], 2)} | {_fmt(r['oot_all_high_risk_recall'], 2)} | "
                f"{_fmt(r['oot_oof_gap'], 3)} | {_fmt(r['fit_total_seconds'], 1)} |"
            )
    else:
        md.append("| *(no completed DL reports found yet)* | | | | | | | | | | | | | |")

    if blends:
        md += ["", "## 2. Multi-Architecture DL Stacking Weights (Fit Strictly on OOF — Single 24h & Day/Night)", ""]
        for b in blends:
            w_str = ", ".join(f"`{k}`: **{v:.4f}**" for k, v in b["weights"].items())
            md.append(
                f"- **`{b['feature_set']}` | `{b['provider']}` | {b['strategy']} | {b['model_label']} (`{b['blend_method']}`)**: "
                f"OOF MAE `{_fmt(b['oof_all']['mae'], 3)}` → **OOT MAE `{_fmt(b['oot_all']['mae'], 3)}`** "
                f"(R² `{_fmt(b['oot_all']['r2'], 4)}`, High-Risk Recall `{_fmt(b['oot_all']['high_risk_recall'], 2)}%`) | Weights: {w_str}"
            )

    md_path = reports_root / f"dl_day_night_leaderboard_{pol}.md"
    md_path.write_text("\n".join(md), encoding="utf-8")

    logger.info("\n" + "=" * 84)
    logger.info("🏆 UNIFIED DL LEADERBOARD UPDATED (%s)", pol_up)
    logger.info("  • Markdown : %s", md_path)
    logger.info("  • CSV      : %s", csv_path)
    logger.info("  • JSON     : %s", json_path)
    logger.info("=" * 84)

    payload["report_paths"] = {
        "md": str(md_path),
        "csv": str(csv_path),
        "json": str(json_path),
    }
    return payload


# ==============================================================================
# CENTRAL CLI ORCHESTRATOR
# ==============================================================================

def _build_subprocess_cmd(arch_key: str, args: argparse.Namespace) -> List[str]:
    """Builds exact CLI invocation for a standalone sub-pipeline script."""
    script_path = SUBPIPELINE_SCRIPTS[arch_key]
    cmd = [sys.executable, str(script_path)]
    if args.dir_data:
        cmd += ["--dir-data", str(args.dir_data)]
    if args.dir_output:
        cmd += ["--dir-output", str(args.dir_output)]
    if args.matrix:
        cmd += ["--matrix", str(args.matrix)]
    cmd += [
        "--pollutant", str(args.pollutant),
        "--providers", str(args.providers),
        "--feature-sets", str(args.feature_sets),
        "--split-date", str(args.split_date),
        "--tz", str(args.tz),
        "--day-start-hour", str(args.day_start_hour),
        "--day-end-hour", str(args.day_end_hour),
        "--cv", str(args.cv),
        "--tweedie-p", str(args.tweedie_p),
        "--size", str(args.size_preset),
        "--cadence-hours", str(args.cadence_hours),
        "--device", str(args.device),
        "--num-workers", str(args.num_workers),
        "--seed", str(args.seed),
    ]
    # Forward optional explicit overrides (otherwise let each sub-pipeline use its own spec defaults!)
    if args.loss is not None:
        cmd += ["--loss", str(args.loss)]
    if args.seq_len is not None:
        cmd += ["--seq-len", str(args.seq_len)]
    if args.epochs is not None:
        cmd += ["--epochs", str(args.epochs)]
    if args.batch_size is not None:
        cmd += ["--batch-size", str(args.batch_size)]
    if args.lr is not None:
        cmd += ["--lr", str(args.lr)]
    if args.weight_decay is not None:
        cmd += ["--weight-decay", str(args.weight_decay)]
    if args.patience is not None:
        cmd += ["--patience", str(args.patience)]
    if args.grad_clip is not None:
        cmd += ["--grad-clip", str(args.grad_clip)]
    if args.step_dropout is not None:
        cmd += ["--step-dropout", str(args.step_dropout)]
    if args.dropout is not None:
        cmd += ["--dropout", str(args.dropout)]
    if args.input_noise is not None:
        cmd += ["--input-noise", str(args.input_noise)]
    if not args.use_amp:
        cmd.append("--no-amp")
    if getattr(args, "gpu_resident", None) is True:
        cmd.append("--gpu-resident")
    elif getattr(args, "gpu_resident", None) is False:
        cmd.append("--no-gpu-resident")
    if args.skip_single_24h:
        cmd.append("--skip-single-24h")
    if args.skip_day_night:
        cmd.append("--skip-day-night")
    if not args.resume:
        cmd.append("--no-resume")
    if args.dry_run:
        cmd.append("--dry-run")
    return cmd


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Central Orchestrator & Leaderboard Aggregator for 4 DL Day/Night Sub-Pipelines"
    )
    p.add_argument(
        "--models",
        default="all",
        help=(
            "Models to run: 'all' or comma-separated subset of "
            "temporal_ir_net,tabm,itransformer,tft_lite (or shortcuts 01,02,03,04). Default: all"
        ),
    )
    p.add_argument(
        "--aggregate-only",
        action="store_true",
        default=False,
        help="Skip training; aggregate completed DL sub-pipeline reports (+ Core-4 ref if present) into Leaderboard",
    )
    p.add_argument(
        "--subprocess",
        dest="use_subprocess",
        action="store_true",
        default=None,
        help="Run each sub-pipeline in an isolated child Python process (default automatically enabled when running >1 model)",
    )
    p.add_argument(
        "--in-process",
        dest="use_subprocess",
        action="store_false",
        help="Force running selected sub-pipelines inside the current Python process instead of isolated subprocesses",
    )
    p.add_argument(
        "--continue-on-error",
        action="store_true",
        default=False,
        help="Continue running remaining sub-pipelines even if one fails",
    )
    p.add_argument(
        "--blend-reg",
        type=float,
        default=0.15,
        help="L2 shrinkage strength toward uniform weights for DL-Seq RegBlend on OOF (default: 0.15)",
    )
    add_common_dl_cli_args(p, spec=None)
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> Dict[str, Any]:
    args = parse_args(argv)
    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    ensure_directories(seed_reference_data=False)

    if args.aggregate_only:
        return aggregate_dl_leaderboard(pollutant=args.pollutant, blend_reg=args.blend_reg)

    selected_models = resolve_selected_models(args.models)
    matrix_path = resolve_matrix_path(args.pollutant, args.matrix)
    providers = [x.strip() for x in args.providers.split(",") if x.strip()]
    feature_sets = [x.strip() for x in args.feature_sets.split(",") if x.strip()]

    # Automatically isolate each architecture in its own subprocess when running >1 model
    # so the OS reclaims 100% of CUDA allocator cache and glibc heap between architectures.
    eff_subprocess = args.use_subprocess if args.use_subprocess is not None else (len(selected_models) > 1)

    logger.info("=" * 84)
    logger.info("🚀 CENTRAL DL DAY/NIGHT SUITE (%s) | Selected (%d): %s",
                args.pollutant.upper(), len(selected_models), ", ".join(selected_models))
    logger.info("  • Mode: %s", "isolated subprocesses (full RAM/VRAM reclaim)" if eff_subprocess else "in-process")
    logger.info("=" * 84)

    failures: Dict[str, str] = {}
    for idx, arch_key in enumerate(selected_models, start=1):
        spec = DL_ARCH_REGISTRY[arch_key]
        logger.info("\n" + "#" * 84)
        logger.info("▶ SUB-PIPELINE [%d/%d]: %s (%s)", idx, len(selected_models), arch_key, spec.display_name)
        logger.info("#" * 84)
        try:
            if eff_subprocess:
                cmd = _build_subprocess_cmd(arch_key, args)
                logger.info("  Executing: %s", " ".join(cmd))
                subprocess.run(cmd, check=True)
            else:
                run_dl_arch_benchmark(
                    arch_key=arch_key,
                    matrix_path=matrix_path,
                    pollutant=args.pollutant,
                    providers=providers,
                    feature_sets=feature_sets,
                    split_date=args.split_date,
                    tz=args.tz,
                    day_start_hour=args.day_start_hour,
                    day_end_hour=args.day_end_hour,
                    cv=args.cv,
                    loss_name=args.loss,
                    tweedie_p=args.tweedie_p,
                    size_preset=args.size_preset,
                    seq_len=args.seq_len,
                    cadence_hours=args.cadence_hours,
                    epochs=args.epochs,
                    batch_size=args.batch_size,
                    lr=args.lr,
                    weight_decay=args.weight_decay,
                    patience=args.patience,
                    grad_clip=args.grad_clip,
                    step_dropout=args.step_dropout,
                    dropout=args.dropout,
                    input_noise=args.input_noise,
                    device=args.device,
                    use_amp=args.use_amp,
                    num_workers=args.num_workers,
                    skip_single_24h=args.skip_single_24h,
                    skip_day_night=args.skip_day_night,
                    resume=args.resume,
                    seed=args.seed,
                    dry_run=args.dry_run,
                    gpu_resident=args.gpu_resident,
                )
        except Exception as exc:
            logger.exception("Sub-pipeline '%s' failed: %s", arch_key, exc)
            failures[arch_key] = str(exc)
            if not args.continue_on_error:
                raise
        finally:
            gc.collect()
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
                if hasattr(torch.cuda, "ipc_collect"):
                    torch.cuda.ipc_collect()

    leaderboard = aggregate_dl_leaderboard(pollutant=args.pollutant, blend_reg=args.blend_reg)
    leaderboard["failures"] = failures
    return leaderboard


if __name__ == "__main__":
    main()
