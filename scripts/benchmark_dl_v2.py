"""
Central Next-Gen v2 Benchmark Orchestrator & Hybrid DL + Lag-GBDT Leaderboard Aggregator
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Kept completely separate from the already-tested v1 suite (scripts/benchmark_dl_day_night.py).
Coordinates ALL 5 next-generation directions (2 loss ablations on 01 + 4 brand-new pipelines 05..08):
  Dir 1a / ir_pinball    : scripts/dl/run_01_temporal_ir_net.py (--loss pinball -> dl_v2/ir_pinball)
  Dir 1b / ir_hybrid     : scripts/dl/run_01_temporal_ir_net.py (--loss hybrid  -> dl_v2/ir_hybrid)
  Dir 2  / vsn_tcn_patch : scripts/dl/run_05_vsn_tcn_patch.py   (05. VSN + Dilated TCN + PatchAttn + IMHA)
  Dir 3  / ssm_gru_vsn   : scripts/dl/run_06_ssm_gru_vsn.py     (06. Cloud-Gated Selective-SSM / GRU + VSN)
  Dir 4  / lag_gbdt      : scripts/dl/run_07_lag_gbdt.py        (07. 48h Causal Lag-Enriched XGB+LGB)
  Dir 5  / st_sat_gnn    : scripts/dl/run_08_spatiotemporal_gnn.py (08. Spatio-Temporal Satellite GNN)

All outputs go cleanly under:
  - <dir-output>/<pol>/models/dl_v2/<pipeline>/
  - <dir-output>/<pol>/reports/dl_v2/<pipeline>/
  - <dir-output>/<pol>/reports/dl_v2/dl_v2_leaderboard_<pol>.{md,csv,json}

Never modifies or overwrites v1 reports/models under day_night/ or day_night_dl/.
Instead, if v1 reports & prediction parquets exist, the aggregator includes them as read-only
reference rows and builds v1+v2 All-DL and Hybrid (DL + Lag-GBDT) Meta-Stacks!

Usage (Google Colab):
  # 1) Run ALL 5 directions sequentially (Single 24h by default) & build v2 Master Leaderboard:
  python scripts/benchmark_dl_v2.py \
      --models all \
      --dir-data /content/drive/MyDrive/dust_project/data \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3

  # 2) Run ONLY the 4 brand-new pipelines (05, 06, 07, 08):
  python scripts/benchmark_dl_v2.py --models 05,06,07,08 --dir-data ... --dir-output ...

  # 3) Aggregate finished v2 + v1 runs into the unified v2 Master Leaderboard + Hybrid Meta-Stacks:
  python scripts/benchmark_dl_v2.py --aggregate-only --dir-output ... --pollutant pm25
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import gc
import json
import logging
import os
import subprocess
import sys
import threading
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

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
from scipy.optimize import nnls

from scripts.benchmark_dl_day_night import (
    _evaluate_blend_candidate,
    _extract_rows_from_report_json,
    _fit_regularized_mae_simplex_weights,
    _fmt,
    _parse_combo_stem,
)
from src.config.paths import (
    configure_paths,
    ensure_directories,
    get_models_dir,
    get_reports_dir,
)
from src.models.dl import DL_ARCH_KEYS, DL_ARCH_REGISTRY

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("DLV2Central")


@dataclass(frozen=True)
class V2PipelineSpec:
    key: str
    display_name: str
    family: str  # "dl_seq" | "dl_st" | "gbdt_lag"
    script_path: Path
    report_prefix: str  # e.g. dl_<report_prefix>_<pol>.json
    default_loss: str
    kind: str  # "v1_ir_override" | "v2_dl" | "lag_gbdt" | "st_gnn"


V2_PIPELINE_SPECS: Dict[str, V2PipelineSpec] = {
    "ir_pinball": V2PipelineSpec(
        key="ir_pinball",
        display_name="01b. Temporal IR-Net (Pinball P10/P50/P90 + Reg)",
        family="dl_seq",
        script_path=PROJECT_ROOT / "scripts" / "dl" / "run_01_temporal_ir_net.py",
        report_prefix="temporal_ir_net",
        default_loss="pinball",
        kind="v1_ir_override",
    ),
    "ir_hybrid": V2PipelineSpec(
        key="ir_hybrid",
        display_name="01c. Temporal IR-Net (Hybrid Huber+Tweedie + Reg)",
        family="dl_seq",
        script_path=PROJECT_ROOT / "scripts" / "dl" / "run_01_temporal_ir_net.py",
        report_prefix="temporal_ir_net",
        default_loss="hybrid",
        kind="v1_ir_override",
    ),
    "vsn_tcn_patch": V2PipelineSpec(
        key="vsn_tcn_patch",
        display_name="05. VSN-TCN-Patch Hybrid (VSN + TCN + PatchAttn + IMHA)",
        family="dl_seq",
        script_path=PROJECT_ROOT / "scripts" / "dl" / "run_05_vsn_tcn_patch.py",
        report_prefix="vsn_tcn_patch",
        default_loss="pinball",
        kind="v2_dl",
    ),
    "ssm_gru_vsn": V2PipelineSpec(
        key="ssm_gru_vsn",
        display_name="06. Cloud-Gated Selective-SSM / GRU + VSN",
        family="dl_seq",
        script_path=PROJECT_ROOT / "scripts" / "dl" / "run_06_ssm_gru_vsn.py",
        report_prefix="ssm_gru_vsn",
        default_loss="pinball",
        kind="v2_dl",
    ),
    "lag_gbdt": V2PipelineSpec(
        key="lag_gbdt",
        display_name="07. 48h Lag-Enriched GBDT (XGB+LGB Tweedie/L1)",
        family="gbdt_lag",
        script_path=PROJECT_ROOT / "scripts" / "dl" / "run_07_lag_gbdt.py",
        report_prefix="lag_gbdt",
        default_loss="tweedie+l1",
        kind="lag_gbdt",
    ),
    "st_sat_gnn": V2PipelineSpec(
        key="st_sat_gnn",
        display_name="08. Spatio-Temporal Satellite GNN (ST-SatGNN)",
        family="dl_st",
        script_path=PROJECT_ROOT / "scripts" / "dl" / "run_08_spatiotemporal_gnn.py",
        report_prefix="st_sat_gnn",
        default_loss="pinball",
        kind="st_gnn",
    ),
}

V2_PIPELINE_KEYS: Tuple[str, ...] = tuple(V2_PIPELINE_SPECS.keys())

V2_MODEL_ALIASES: Dict[str, str] = {
    "ir_pinball": "ir_pinball",
    "01b": "ir_pinball",
    "pinball": "ir_pinball",
    "ir_hybrid": "ir_hybrid",
    "01c": "ir_hybrid",
    "hybrid": "ir_hybrid",
    "05": "vsn_tcn_patch",
    "5": "vsn_tcn_patch",
    "vsn_tcn": "vsn_tcn_patch",
    "patch": "vsn_tcn_patch",
    "vsn_tcn_patch": "vsn_tcn_patch",
    "06": "ssm_gru_vsn",
    "6": "ssm_gru_vsn",
    "ssm": "ssm_gru_vsn",
    "mamba": "ssm_gru_vsn",
    "gru": "ssm_gru_vsn",
    "ssm_gru_vsn": "ssm_gru_vsn",
    "07": "lag_gbdt",
    "7": "lag_gbdt",
    "gbdt": "lag_gbdt",
    "lag": "lag_gbdt",
    "lag_gbdt": "lag_gbdt",
    "08": "st_sat_gnn",
    "8": "st_sat_gnn",
    "gnn": "st_sat_gnn",
    "stgnn": "st_sat_gnn",
    "st_sat_gnn": "st_sat_gnn",
}


def resolve_v2_models(models_arg: str) -> List[str]:
    """Resolves '--models all', '--models new4', or comma-separated aliases into canonical v2 keys."""
    raw = (models_arg or "all").strip().lower()
    if raw == "all":
        return list(V2_PIPELINE_KEYS)
    if raw in ("new4", "new", "05-08"):
        return ["vsn_tcn_patch", "ssm_gru_vsn", "lag_gbdt", "st_sat_gnn"]
    selected: List[str] = []
    for tok in raw.split(","):
        t = tok.strip().lower()
        if not t:
            continue
        if t not in V2_MODEL_ALIASES:
            raise ValueError(
                f"Unknown v2 selector '{t}'. Valid: all, new4, {', '.join(V2_PIPELINE_KEYS)}, or 05..08"
            )
        canon = V2_MODEL_ALIASES[t]
        if canon not in selected:
            selected.append(canon)
    if not selected:
        raise ValueError("No valid v2 pipelines selected.")
    return selected


# ==============================================================================
# PREDICTION PARQUET DISCOVERY & CROSS-FAMILY META-STACKING
# ==============================================================================

def _discover_prediction_parquets(
    root_dir: Path,
    model_key: str,
    pollutant: str,
    out_map: Dict[Tuple[str, str, str], Dict[str, Tuple[Path, Path]]],
) -> None:
    """Scans a model directory for Single 24h and Day/Night OOF/OOT prediction parquets."""
    if not root_dir.exists():
        return
    pol = pollutant.lower()

    # 1) Single 24h: exp_2km_<fs>_<prov>_single24h_<pol>/{oof,oot}_preds.parquet
    single_suffix = f"_single24h_{pol}"
    for s_dir in root_dir.glob(f"exp_2km_*{single_suffix}"):
        if not s_dir.is_dir():
            continue
        oof_p = s_dir / "oof_preds.parquet"
        oot_p = s_dir / "oot_preds.parquet"
        if oof_p.exists() and oot_p.exists():
            stem = s_dir.name[len("exp_2km_") : -len(single_suffix)]
            fs, prov = _parse_combo_stem(stem)
            out_map.setdefault(("Single 24h", fs, prov), {})[model_key] = (oof_p, oot_p)

    # 2) Day/Night Split: stitched_day_night_{oof,oot}_<fs>_<prov>_<pol>.parquet
    for oof_p in root_dir.glob(f"stitched_day_night_oof_*_{pol}.parquet"):
        stem = oof_p.name.replace("stitched_day_night_oof_", "").replace(f"_{pol}.parquet", "")
        oot_p = root_dir / f"stitched_day_night_oot_{stem}_{pol}.parquet"
        if oot_p.exists():
            fs, prov = _parse_combo_stem(stem)
            out_map.setdefault(("Day/Night Split", fs, prov), {})[model_key] = (oof_p, oot_p)


def _read_pred_parquet_minimal(path: Path) -> pd.DataFrame:
    """Loads only the columns required for OOF/OOT blending to cut peak RAM ~50%."""
    wanted = ("y_true", "y_pred", "timestamp", "timestamp_utc")
    try:
        import pyarrow.parquet as pq
        avail = set(pq.ParquetFile(path).schema_arrow.names)
        cols = [c for c in wanted if c in avail]
        return pd.read_parquet(path, columns=cols if cols else None)
    except Exception:
        return pd.read_parquet(path)


def _compute_v2_meta_blends(
    v2_models_root: Path,
    v1_models_root: Optional[Path],
    pollutant: str,
    blend_reg: float = 0.15,
) -> List[Dict[str, Any]]:
    """
    Computes strictly zero-leakage OOF-fitted blends across v2 (+ optional v1) pipelines:
      1. v2 DL-Only RegBlend       : regularized MAE simplex across v2 DL models
      2. v1+v2 All-Seq-DL RegBlend : regularized MAE simplex across v1 Sequence DL + v2 DL
      3. Hybrid DL + Lag-GBDT (RegBlend) : cross-family Sequence/ST DL + 48h Lag-GBDT
      4. Hybrid DL + Lag-GBDT (NNLS)     : unregularized OOF NNLS cross-family reference
    """
    pol = pollutant.lower()
    combo_files: Dict[Tuple[str, str, str], Dict[str, Tuple[Path, Path]]] = {}

    v2_dl_keys = {k for k, sp in V2_PIPELINE_SPECS.items() if sp.family in ("dl_seq", "dl_st")}
    v1_seq_keys = {f"v1_{k}" for k in DL_ARCH_KEYS if DL_ARCH_REGISTRY[k].input_mode == "sequence"}

    # Discover v2 predictions
    for key in V2_PIPELINE_KEYS:
        _discover_prediction_parquets(v2_models_root / key, key, pol, combo_files)

    # Discover optional v1 sequence DL predictions (read-only)
    if v1_models_root is not None and v1_models_root.exists():
        for arch in DL_ARCH_KEYS:
            if DL_ARCH_REGISTRY[arch].input_mode == "sequence":
                _discover_prediction_parquets(v1_models_root / arch, f"v1_{arch}", pol, combo_files)

    blend_results: List[Dict[str, Any]] = []

    def _run_subset_blend(
        strategy_label: str,
        fs: str,
        prov: str,
        subset_keys: List[str],
        oof_map: Dict[str, pd.DataFrame],
        oot_map: Dict[str, pd.DataFrame],
        method: str,
        label: str,
    ) -> None:
        if len(subset_keys) < 2:
            return
        oof_dfs = [oof_map[k] for k in subset_keys]
        oot_dfs = [oot_map[k] for k in subset_keys]
        n_oof, n_oot = len(oof_dfs[0]), len(oot_dfs[0])
        if any(len(d) != n_oof for d in oof_dfs) or any(len(d) != n_oot for d in oot_dfs):
            return
        if n_oof < 10 or n_oot < 2:
            return
        y_oof = oof_dfs[0]["y_true"].to_numpy(dtype=np.float64)
        P_oof = np.column_stack([d["y_pred"].to_numpy(dtype=np.float64) for d in oof_dfs])
        valid = np.isfinite(y_oof) & np.all(np.isfinite(P_oof), axis=1)
        if int(valid.sum()) < 10:
            return

        if method == "nnls":
            raw_w, _ = nnls(P_oof[valid], y_oof[valid])
            w_sum = float(raw_w.sum())
            w = raw_w / w_sum if w_sum > 1e-9 else np.full(len(subset_keys), 1.0 / len(subset_keys))
        else:
            w = _fit_regularized_mae_simplex_weights(P_oof[valid], y_oof[valid], reg_lambda=blend_reg)

        blend_results.append(
            _evaluate_blend_candidate(
                strategy_label=strategy_label,
                blend_method=method,
                model_label=label,
                fs=fs,
                prov=prov,
                archs=subset_keys,
                oof_dfs=oof_dfs,
                oot_dfs=oot_dfs,
                weights=w,
                pollutant=pol,
            )
        )

    for (strategy_label, fs, prov), k_map in sorted(combo_files.items()):
        all_keys = sorted(k_map.keys())
        if len(all_keys) < 2:
            continue
        oof_map = {k: _read_pred_parquet_minimal(k_map[k][0]) for k in all_keys}
        oot_map = {k: _read_pred_parquet_minimal(k_map[k][1]) for k in all_keys}

        avail_v2_dl = [k for k in all_keys if k in v2_dl_keys]
        avail_all_dl = [k for k in all_keys if k in v2_dl_keys or k in v1_seq_keys]
        has_lag_gbdt = "lag_gbdt" in k_map

        # 1) v2 DL-Only RegBlend
        if len(avail_v2_dl) >= 2:
            _run_subset_blend(
                strategy_label, fs, prov, avail_v2_dl, oof_map, oot_map,
                method="reg_mae",
                label=f"v2 DL-Only RegBlend ({len(avail_v2_dl)} DL)",
            )

        # 2) v1+v2 All-Seq-DL RegBlend (only emit if v1 models are actually present)
        if len(avail_all_dl) > len(avail_v2_dl) and len(avail_all_dl) >= 2:
            _run_subset_blend(
                strategy_label, fs, prov, avail_all_dl, oof_map, oot_map,
                method="reg_mae",
                label=f"v1+v2 All-DL RegBlend ({len(avail_all_dl)} DL)",
            )

        # 3 & 4) Hybrid DL + Lag-GBDT Meta-Stack (Tree + Sequence/ST DL)
        if has_lag_gbdt and len(avail_all_dl) >= 1:
            hybrid_keys = avail_all_dl + ["lag_gbdt"]
            _run_subset_blend(
                strategy_label, fs, prov, hybrid_keys, oof_map, oot_map,
                method="reg_mae",
                label=f"Hybrid DL + Lag-GBDT RegBlend ({len(avail_all_dl)} DL + GBDT)",
            )
            _run_subset_blend(
                strategy_label, fs, prov, hybrid_keys, oof_map, oot_map,
                method="nnls",
                label=f"Hybrid DL + Lag-GBDT NNLS ({len(avail_all_dl)} DL + GBDT)",
            )

        del oof_map, oot_map
        gc.collect()

    return blend_results


def aggregate_v2_leaderboard(
    pollutant: str = "pm25",
    v2_reports_root: Optional[Path] = None,
    v2_models_root: Optional[Path] = None,
    v1_reports_root: Optional[Path] = None,
    v1_models_root: Optional[Path] = None,
    core4_report_path: Optional[Path] = None,
    blend_reg: float = 0.15,
) -> Dict[str, Any]:
    """Aggregates all v2 pipelines + optional v1/Core-4 references + Hybrid Meta-Stacks."""
    pol = pollutant.lower()
    pol_up = pol.upper()
    v2_rep = v2_reports_root or (get_reports_dir(pol) / "dl_v2")
    v2_mod = v2_models_root or (get_models_dir(pol) / "dl_v2")
    v1_rep = v1_reports_root or (get_reports_dir(pol) / "day_night_dl")
    v1_mod = v1_models_root or (get_models_dir(pol) / "day_night_dl")
    c4_path = core4_report_path or (get_reports_dir(pol) / "day_night" / f"day_night_benchmark_{pol}.json")
    v2_rep.mkdir(parents=True, exist_ok=True)

    all_rows: List[Dict[str, Any]] = []
    sources_found: Dict[str, str] = {}

    # 1) Optional Core-4 ML Reference
    if c4_path.exists():
        try:
            with open(c4_path, "r", encoding="utf-8") as f:
                c4_data = json.load(f)
            all_rows.extend(_extract_rows_from_report_json(c4_data, "Core-4 Trees (v1 ML Ref)", "tweedie/mse"))
            sources_found["v1_core4_ref"] = str(c4_path)
        except Exception as exc:
            logger.warning("Could not read Core-4 ref %s: %s", c4_path, exc)

    # 2) Optional v1 DL Reference Reports (read-only)
    if v1_rep.exists():
        for arch in DL_ARCH_KEYS:
            rep_json = v1_rep / arch / f"dl_{arch}_{pol}.json"
            if not rep_json.exists():
                continue
            try:
                with open(rep_json, "r", encoding="utf-8") as f:
                    arch_data = json.load(f)
                loss_lbl = arch_data.get("config", {}).get("loss_name", DL_ARCH_REGISTRY[arch].default_loss)
                all_rows.extend(
                    _extract_rows_from_report_json(
                        arch_data,
                        model_family=f"[v1 Ref] {DL_ARCH_REGISTRY[arch].display_name}",
                        loss_label=loss_lbl,
                    )
                )
                sources_found[f"v1_{arch}"] = str(rep_json)
            except Exception as exc:
                logger.warning("Could not read v1 report %s: %s", rep_json, exc)

    # 3) All v2 Pipeline Reports
    for key, spec in V2_PIPELINE_SPECS.items():
        rep_json = v2_rep / key / f"dl_{spec.report_prefix}_{pol}.json"
        if not rep_json.exists():
            continue
        try:
            with open(rep_json, "r", encoding="utf-8") as f:
                v2_data = json.load(f)
            loss_lbl = v2_data.get("config", {}).get("loss_name", spec.default_loss)
            all_rows.extend(
                _extract_rows_from_report_json(
                    v2_data,
                    model_family=spec.display_name,
                    loss_label=loss_lbl,
                )
            )
            sources_found[key] = str(rep_json)
        except Exception as exc:
            logger.warning("Could not read v2 report %s: %s", rep_json, exc)

    # 4) Cross-Family Meta-Blends (v2 DL, v1+v2 DL, Hybrid DL + Lag-GBDT)
    blends = _compute_v2_meta_blends(
        v2_models_root=v2_mod,
        v1_models_root=v1_mod if v1_mod.exists() else None,
        pollutant=pol,
        blend_reg=blend_reg,
    )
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
        "meta_blends": blends,
    }

    json_path = v2_rep / f"dl_v2_leaderboard_{pol}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, default=str)
    csv_path = v2_rep / f"dl_v2_leaderboard_{pol}.csv"
    df_lb.to_csv(csv_path, index=False)

    md: List[str] = [
        f"# 🚀 Next-Gen v2 Master Leaderboard ({pol_up}) — All 5 Directions + Hybrid DL/GBDT Stacks",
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
        md.append("| *(no completed v2 reports found yet)* | | | | | | | | | | | | | |")

    if blends:
        md += ["", "## 2. Cross-Family Meta-Stack Weights (Fit Strictly on OOF)", ""]
        for b in blends:
            w_str = ", ".join(f"`{k}`: **{v:.4f}**" for k, v in b["weights"].items())
            md.append(
                f"- **`{b['feature_set']}` | `{b['provider']}` | {b['strategy']} | {b['model_label']} (`{b['blend_method']}`)**: "
                f"OOF MAE `{_fmt(b['oof_all']['mae'], 3)}` → **OOT MAE `{_fmt(b['oot_all']['mae'], 3)}`** "
                f"(R² `{_fmt(b['oot_all']['r2'], 4)}`, High-Risk Recall `{_fmt(b['oot_all']['high_risk_recall'], 2)}%`) | Weights: {w_str}"
            )

    md_path = v2_rep / f"dl_v2_leaderboard_{pol}.md"
    md_path.write_text("\n".join(md), encoding="utf-8")

    logger.info("\n" + "=" * 84)
    logger.info("🚀 NEXT-GEN V2 MASTER LEADERBOARD UPDATED (%s)", pol_up)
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
# SUBPROCESS COMMAND BUILDER & CLI
# ==============================================================================

def _build_v2_subprocess_cmd(
    spec: V2PipelineSpec,
    args: argparse.Namespace,
    v2_models_root: Path,
    v2_reports_root: Path,
) -> List[str]:
    cmd = [sys.executable, str(spec.script_path)]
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
        "--cadence-hours", str(args.cadence_hours),
        "--seed", str(args.seed),
        "--models-root", str(v2_models_root / spec.key),
        "--report-dir", str(v2_reports_root / spec.key),
    ]

    if args.seq_len is not None:
        cmd += ["--seq-len", str(args.seq_len)]
    if getattr(args, "gpu_resident", None) is True and spec.kind != "lag_gbdt":
        cmd.append("--gpu-resident")
    elif getattr(args, "gpu_resident", None) is False and spec.kind != "lag_gbdt":
        cmd.append("--no-gpu-resident")
    if not args.resume:
        cmd.append("--no-resume")
    if args.dry_run:
        cmd.append("--dry-run")

    eff_day_night = bool(args.include_day_night or args.skip_single_24h)

    if spec.kind == "lag_gbdt":
        if args.gbdt_estimators is not None:
            cmd += ["--n-estimators", str(args.gbdt_estimators)]
        if args.gbdt_use_gpu is True:
            cmd.append("--use-gpu")
        elif args.gbdt_use_gpu is False or str(args.device).strip().lower() == "cpu":
            cmd.append("--no-use-gpu")
        if args.gbdt_fast:
            cmd.append("--fast")
        if eff_day_night:
            cmd.append("--include-day-night")
        if args.skip_single_24h:
            cmd.append("--skip-single-24h")
        return cmd

    # PyTorch DL sub-pipelines (v1_ir_override, v2_dl, st_gnn)
    cmd += [
        "--size", str(args.size_preset),
        "--device", str(args.device),
        "--num-workers", str(args.num_workers),
    ]
    if not args.use_amp:
        cmd.append("--no-amp")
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

    if spec.kind == "v1_ir_override":
        cmd += ["--loss", spec.default_loss]
        if not eff_day_night:
            cmd.append("--skip-day-night")
        if args.skip_single_24h:
            cmd.append("--skip-single-24h")
    elif spec.kind == "v2_dl":
        if args.loss is not None:
            cmd += ["--loss", str(args.loss)]
        if eff_day_night:
            cmd.append("--include-day-night")
        if args.skip_single_24h:
            cmd.append("--skip-single-24h")
    else:
        if args.loss is not None:
            cmd += ["--loss", str(args.loss)]
        if eff_day_night:
            cmd.append("--include-day-night")
        if args.skip_single_24h:
            cmd.append("--skip-single-24h")

    if spec.kind == "st_gnn":
        cmd += [
            "--k-neighbors", str(args.k_neighbors),
            "--max-dist-km", str(args.max_dist_km),
            "--nbr-dropout", str(args.nbr_dropout),
        ]

    return cmd


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Central Next-Gen v2 Orchestrator (All 5 Directions + Hybrid DL/GBDT Meta-Stacking)"
    )
    p.add_argument(
        "--models",
        default="all",
        help=(
            "Pipelines to run: 'all' (all 5 directions), 'new4' (05,06,07,08 only), or comma-separated subset of "
            "ir_pinball,ir_hybrid,vsn_tcn_patch,ssm_gru_vsn,lag_gbdt,st_sat_gnn (or 05,06,07,08). Default: all"
        ),
    )
    p.add_argument("--aggregate-only", action="store_true", default=False,
                   help="Skip training; aggregate completed v2 (+ optional v1/Core-4 ref) into v2 Master Leaderboard")
    p.add_argument("--continue-on-error", action="store_true", default=False,
                   help="Continue remaining pipelines if one fails")
    p.add_argument("--include-day-night", action="store_true", default=False,
                   help="Also train Day/Night split models (v2 defaults to Single 24h only)")
    p.add_argument("--skip-single-24h", action="store_true", default=False,
                   help="Skip Single 24h baseline and train Day/Night Split models only")
    p.add_argument("--blend-reg", type=float, default=0.15,
                   help="L2 shrinkage strength toward uniform weights for RegBlend on OOF (default: 0.15)")

    # Common paths & protocol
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

    # DL shared overrides (None = let each pipeline use its own spec defaults)
    p.add_argument("--loss", default=None, choices=["pinball", "tweedie", "hybrid"])
    p.add_argument("--tweedie-p", type=float, default=1.3)
    p.add_argument("--size", dest="size_preset", default="base", choices=["compact", "base", "large"])
    p.add_argument("--seq-len", type=int, default=None)
    p.add_argument("--cadence-hours", type=float, default=3.0)
    p.add_argument("--epochs", type=int, default=None)
    p.add_argument("--batch-size", type=int, default=None)
    p.add_argument("--lr", type=float, default=None)
    p.add_argument("--weight-decay", type=float, default=None)
    p.add_argument("--patience", type=int, default=None)
    p.add_argument("--grad-clip", type=float, default=None)
    p.add_argument("--step-dropout", type=float, default=None)
    p.add_argument("--dropout", type=float, default=None)
    p.add_argument("--input-noise", type=float, default=None)
    p.add_argument("--device", default="auto")
    p.add_argument("--no-amp", dest="use_amp", action="store_false", default=True)
    p.add_argument("--gpu-resident", dest="gpu_resident", action="store_true", default=None,
                   help="Keep dataset/timeline tensors resident in GPU VRAM (default: auto when CUDA VRAM fits)")
    p.add_argument("--no-gpu-resident", dest="gpu_resident", action="store_false",
                   help="Disable GPU-resident fast loader and use CPU DataLoader")
    p.add_argument("--num-workers", type=int, default=2)
    p.add_argument("--parallel", type=int, default=1,
                   help="Max concurrent DL pipeline subprocesses on one GPU (e.g. 2 on 24GB L4; lag_gbdt still runs isolated)")

    # GBDT (07) & ST-GNN (08) specific knobs
    p.add_argument("--gbdt-estimators", type=int, default=None, help="Override n_estimators for 07_lag_gbdt")
    p.add_argument("--gbdt-use-gpu", dest="gbdt_use_gpu", action="store_true", default=None, help="Force CUDA hist for XGBoost in 07_lag_gbdt (default: auto when CUDA available)")
    p.add_argument("--gbdt-no-gpu", dest="gbdt_use_gpu", action="store_false", help="Disable CUDA for XGBoost in 07_lag_gbdt")
    p.add_argument("--gbdt-fast", action="store_true", default=False, help="Use faster GBDT preset (800 trees, lr=0.045, max_depth=6, num_leaves=48)")
    p.add_argument("--k-neighbors", type=int, default=6, help="Spatial k-NN neighbors for 08_st_sat_gnn (default: 6)")
    p.add_argument("--max-dist-km", type=float, default=250.0, help="Max spatial radius km for 08_st_sat_gnn (default: 250)")
    p.add_argument("--nbr-dropout", type=float, default=0.15, help="Neighbor edge dropout for 08_st_sat_gnn (default: 0.15)")

    p.add_argument("--resume", dest="resume", action="store_true", default=True)
    p.add_argument("--no-resume", dest="resume", action="store_false")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--dry-run", action="store_true", default=False)
    return p.parse_args(argv)


_PRINT_LOCK = threading.Lock()
_STREAM_LOG_KEYWORDS = (
    "Epoch",
    "✓",
    "🚀",
    "▶",
    "ERROR",
    "WARNING",
    "Traceback",
    "Exception",
    "OutOfMemory",
)


def _terminate_active_procs(
    active_procs: Set[subprocess.Popen],
    lock: threading.Lock,
) -> None:
    with lock:
        procs = list(active_procs)
    for proc in procs:
        if proc.poll() is None:
            try:
                proc.terminate()
            except Exception:
                pass
    for proc in procs:
        if proc.poll() is None:
            try:
                proc.wait(timeout=5)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass


def _run_single_v2_pipeline(
    key: str,
    idx: int,
    total: int,
    args: argparse.Namespace,
    v2_models_root: Path,
    v2_reports_root: Path,
    stream_to_log_only: bool = False,
    cancel_event: Optional[threading.Event] = None,
    active_procs: Optional[Set[subprocess.Popen]] = None,
    active_procs_lock: Optional[threading.Lock] = None,
) -> Optional[str]:
    if cancel_event is not None and cancel_event.is_set():
        return None
    spec = V2_PIPELINE_SPECS[key]
    logger.info("\n" + "#" * 84)
    logger.info("▶ V2 PIPELINE [%d/%d]: %s (%s)", idx, total, key, spec.display_name)
    logger.info("#" * 84)
    cmd = _build_v2_subprocess_cmd(spec, args, v2_models_root, v2_reports_root)
    logger.info("  Executing [%s]: %s", key, " ".join(cmd))
    child_env = {**os.environ, "PYTHONUNBUFFERED": "1"}
    if not stream_to_log_only:
        try:
            subprocess.run(cmd, check=True, env=child_env)
            return None
        except Exception as exc:
            logger.exception("V2 pipeline '%s' failed: %s", key, exc)
            return str(exc)

    log_dir = v2_reports_root / key
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / "subprocess.log"
    proc: Optional[subprocess.Popen] = None
    try:
        with open(log_path, "w", encoding="utf-8", errors="replace") as log_f:
            proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
                env=child_env,
            )
            if active_procs is not None and active_procs_lock is not None:
                with active_procs_lock:
                    active_procs.add(proc)
            assert proc.stdout is not None
            for line in proc.stdout:
                log_f.write(line)
                log_f.flush()
                stripped = line.rstrip()
                if stripped and any(tok in stripped for tok in _STREAM_LOG_KEYWORDS):
                    with _PRINT_LOCK:
                        print(f"[{key}] {stripped}", flush=True)
            rc = proc.wait()
        if cancel_event is not None and cancel_event.is_set():
            return f"Cancelled while running '{key}' (rc={rc})"
        if rc != 0:
            raise subprocess.CalledProcessError(rc, cmd)
        return None
    except Exception as exc:
        logger.exception("V2 pipeline '%s' failed (see %s): %s", key, log_path, exc)
        return str(exc)
    finally:
        if proc is not None and active_procs is not None and active_procs_lock is not None:
            with active_procs_lock:
                active_procs.discard(proc)


def main(argv: Optional[List[str]] = None) -> Dict[str, Any]:
    args = parse_args(argv)
    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    ensure_directories(seed_reference_data=False)

    pol = args.pollutant.lower()
    v2_models_root = get_models_dir(pol) / "dl_v2"
    v2_reports_root = get_reports_dir(pol) / "dl_v2"

    if args.aggregate_only:
        return aggregate_v2_leaderboard(
            pollutant=pol,
            v2_reports_root=v2_reports_root,
            v2_models_root=v2_models_root,
            blend_reg=args.blend_reg,
        )

    selected = resolve_v2_models(args.models)
    max_par = max(1, int(getattr(args, "parallel", 1)))
    logger.info("=" * 84)
    logger.info("🚀 NEXT-GEN V2 BENCHMARK SUITE (%s) | Selected (%d): %s",
                pol.upper(), len(selected), ", ".join(selected))
    eff_dn = bool(args.include_day_night or args.skip_single_24h)
    regime_label = (
        "Day/Night Split only"
        if args.skip_single_24h
        else ("Single 24h + Day/Night Split" if eff_dn else "Single 24h only")
    )
    logger.info("  • Regimes  : %s", regime_label)
    logger.info("  • Parallel : %d worker(s) (DL pool parallelized; GBDT always runs isolated)", max_par)
    logger.info("  • Outputs  : models=%s | reports=%s", v2_models_root, v2_reports_root)
    logger.info("=" * 84)

    failures: Dict[str, str] = {}
    dl_keys = [k for k in selected if V2_PIPELINE_SPECS[k].kind != "lag_gbdt"]
    gbdt_keys = [k for k in selected if V2_PIPELINE_SPECS[k].kind == "lag_gbdt"]

    if max_par <= 1 or len(dl_keys) <= 1:
        for idx, key in enumerate(selected, start=1):
            err = _run_single_v2_pipeline(key, idx, len(selected), args, v2_models_root, v2_reports_root, stream_to_log_only=False)
            if err is not None:
                failures[key] = err
                if not args.continue_on_error:
                    raise RuntimeError(f"V2 pipeline '{key}' failed: {err}")
            gc.collect()
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
                if hasattr(torch.cuda, "ipc_collect"):
                    torch.cuda.ipc_collect()
    else:
        # 1) Run DL pipelines in parallel pool of size `max_par`
        cancel_event = threading.Event()
        active_procs: Set[subprocess.Popen] = set()
        active_procs_lock = threading.Lock()
        pool = ThreadPoolExecutor(max_workers=max_par)
        aborted = False
        try:
            futs = {
                pool.submit(
                    _run_single_v2_pipeline,
                    key,
                    idx,
                    len(selected),
                    args,
                    v2_models_root,
                    v2_reports_root,
                    True,
                    cancel_event=cancel_event,
                    active_procs=active_procs,
                    active_procs_lock=active_procs_lock,
                ): key
                for idx, key in enumerate(dl_keys, start=1)
            }
            for fut in as_completed(futs):
                key = futs[fut]
                err = fut.result()
                if err is not None:
                    failures[key] = err
                    if not args.continue_on_error:
                        aborted = True
                        cancel_event.set()
                        _terminate_active_procs(active_procs, active_procs_lock)
                        raise RuntimeError(f"V2 pipeline '{key}' failed: {err}")
        except BaseException:
            aborted = True
            cancel_event.set()
            _terminate_active_procs(active_procs, active_procs_lock)
            raise
        finally:
            pool.shutdown(wait=not aborted, cancel_futures=aborted)
        # 2) Run GBDT isolated so it uses all CPU cores & RAM cleanly
        for offset, key in enumerate(gbdt_keys, start=len(dl_keys) + 1):
            err = _run_single_v2_pipeline(key, offset, len(selected), args, v2_models_root, v2_reports_root, stream_to_log_only=False)
            if err is not None:
                failures[key] = err
                if not args.continue_on_error:
                    raise RuntimeError(f"V2 pipeline '{key}' failed: {err}")

    leaderboard = aggregate_v2_leaderboard(
        pollutant=pol,
        v2_reports_root=v2_reports_root,
        v2_models_root=v2_models_root,
        blend_reg=args.blend_reg,
    )
    leaderboard["failures"] = failures
    return leaderboard


if __name__ == "__main__":
    main()
