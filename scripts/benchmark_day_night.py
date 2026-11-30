"""
Standalone Day / Night Split Benchmark & Model Persistence Script (Core-4 Suite)
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Compares on identical GroupKFold (by station) + Out-of-Time (2026) splits:
  1. Single 24h Ensemble (all hours together)
  2. Day / Night Split Ensembles:
       - Day Model   : 06:00 - 17:59 local time (ICT = Asia/Bangkok, UTC+7)
       - Night Model : 18:00 - 05:59 local time (ICT = Asia/Bangkok, UTC+7)
  3. [Optional] Topo-Only Baseline (8 static terrain features, no satellite)
     to quantify genuine Himawari-9 IR predictive skill above static geography.

Uses ONLY the production Core-4 base learners by default:
  xgboost, lightgbm, extra_trees, random_forest
(which received 100% of NNLS stacking weight across all 41 real multi-year &
seasonal experiments while cutting Colab runtime by ~60% vs 9 models).

Saves every trained ensemble cleanly under:
  <dir-output>/<pollutant>/models/day_night_core4/
and writes comparison reports (Markdown, JSON, CSV) under:
  <dir-output>/<pollutant>/reports/day_night/

Does NOT overwrite any legacy production checkpoints or reports.

Usage (Google Colab):
  python scripts/benchmark_day_night.py \
      --dir-data /content/drive/MyDrive/dust_project/data \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --pollutant pm25 \
      --providers Air4Thai \
      --feature-sets pure_satellite,full \
      --cv 3

  # Quick wiring / data split check (no training):
  python scripts/benchmark_day_night.py \
      --dir-data /content/drive/MyDrive/dust_project/data \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --dry-run
"""

from __future__ import annotations

import argparse
import copy
import gc
import json
import logging
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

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

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config.paths import (
    MODEL_CONFIG_PATH,
    configure_paths,
    ensure_directories,
    get_models_dir,
    get_reports_dir,
    get_tuned_params_default_path,
    get_tuned_params_path,
    load_yaml_config,
)
from src.evaluation.metrics import compute_aqi_classification_metrics
from src.features.feature_matrix_builder import (
    FULL_MULTIMODAL_COLUMNS,
    NO_WEATHER_FEATURE_COLUMNS,
    TOPO_SOLAR_COLUMNS,
    get_group_labels,
    resolve_dataset_providers,
)
from src.models.base_model import compute_dust_metrics
from src.models.ensemble_model import CORE_4_MODEL_KEYS, DustStackingEnsemble, MODEL_KEYS
from src.models.hyperparameter_tuner import REFERENCE_PROVIDER
from src.models.lgbm_model import LGBMDustModel

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("DayNightBenchmark")

AUTHORIZED_PROVIDERS = ("Air4Thai", "AirGradient")

FEATURE_SET_MAP: Dict[str, List[str]] = {
    "pure_satellite": list(NO_WEATHER_FEATURE_COLUMNS),
    "full": list(FULL_MULTIMODAL_COLUMNS),
}


# ==============================================================================
# TIMEZONE & DAY/NIGHT ROUTING HELPERS
# ==============================================================================

def get_timestamp_series(df: pd.DataFrame) -> pd.Series:
    """Returns UTC timezone-aware timestamp Series from timestamp / timestamp_utc."""
    for col in ("timestamp", "timestamp_utc"):
        if col in df.columns:
            return pd.to_datetime(df[col], utc=True, errors="coerce")
    raise KeyError("DataFrame has neither 'timestamp' nor 'timestamp_utc' column.")


def assign_day_night_mask(
    df: pd.DataFrame,
    tz: str = "Asia/Bangkok",
    day_start_hour: int = 6,
    day_end_hour: int = 18,
) -> pd.Series:
    """
    Returns boolean Series: True for Day [day_start_hour, day_end_hour) in local tz
    (default 06:00-17:59 ICT), False for Night (18:00-05:59 ICT).

    Used strictly for routing/slicing — never injected into model features.
    """
    ts_utc = get_timestamp_series(df)
    local_hours = ts_utc.dt.tz_convert(tz).dt.hour
    if day_start_hour < day_end_hour:
        return (local_hours >= day_start_hour) & (local_hours < day_end_hour)
    return (local_hours >= day_start_hour) | (local_hours < day_end_hour)


class DayNightDustPredictor:
    """
    Production inference router combining a saved Day ensemble (06:00-17:59 local)
    and a saved Night ensemble (18:00-05:59 local).

    Usage:
        router = DayNightDustPredictor.load(".../day_night_router_pure_satellite_air4thai_pm25.json")
        preds = router.predict(df_with_timestamp_and_features)
    """

    def __init__(
        self,
        day_ensemble: DustStackingEnsemble,
        night_ensemble: DustStackingEnsemble,
        tz: str = "Asia/Bangkok",
        day_start_hour: int = 6,
        day_end_hour: int = 18,
    ) -> None:
        self.day_ensemble = day_ensemble
        self.night_ensemble = night_ensemble
        self.tz = tz
        self.day_start_hour = int(day_start_hour)
        self.day_end_hour = int(day_end_hour)

    def predict(self, df: pd.DataFrame) -> np.ndarray:
        """Routes daytime rows to day_ensemble and nighttime rows to night_ensemble."""
        if df.empty:
            return np.array([], dtype=np.float64)
        day_mask = assign_day_night_mask(
            df, tz=self.tz, day_start_hour=self.day_start_hour, day_end_hour=self.day_end_hour
        ).to_numpy(dtype=bool)
        preds = np.zeros(len(df), dtype=np.float64)
        if np.any(day_mask):
            f_day = self.day_ensemble.feature_names_
            preds[day_mask] = self.day_ensemble.predict(df.loc[day_mask, f_day])
        night_mask = ~day_mask
        if np.any(night_mask):
            f_night = self.night_ensemble.feature_names_
            preds[night_mask] = self.night_ensemble.predict(df.loc[night_mask, f_night])
        return np.maximum(preds, 0.0)

    @classmethod
    def load(cls, router_manifest_path: str | Path) -> "DayNightDustPredictor":
        """Loads Day & Night ensembles from a saved router JSON manifest."""
        p = Path(router_manifest_path)
        with open(p, "r", encoding="utf-8") as f:
            meta = json.load(f)
        day_dir = Path(meta["day_model_dir"])
        night_dir = Path(meta["night_model_dir"])
        if not day_dir.exists():
            day_dir = p.parent / day_dir.name
        if not night_dir.exists():
            night_dir = p.parent / night_dir.name
        return cls(
            day_ensemble=DustStackingEnsemble.load(day_dir),
            night_ensemble=DustStackingEnsemble.load(night_dir),
            tz=meta.get("tz", "Asia/Bangkok"),
            day_start_hour=meta.get("day_start_hour", 6),
            day_end_hour=meta.get("day_end_hour", 18),
        )


# ==============================================================================
# CONFIG / DATA / METRIC HELPERS
# ==============================================================================

def load_tuned_params(pollutant: str, explicit_path: Optional[Path] = None) -> Dict[str, Any]:
    """Loads Optuna-tuned params from explicit path, outputs dir, or configs fallback."""
    candidates: List[Path] = []
    if explicit_path is not None:
        candidates.append(Path(explicit_path))
    candidates.extend([
        get_tuned_params_path(pollutant),
        get_tuned_params_default_path(pollutant),
    ])
    for path in candidates:
        if not path.exists():
            continue
        try:
            data = load_yaml_config(path)
            if data and data.get("tuned"):
                logger.info("Loaded tuned hyper-parameters from %s", path)
                return data["tuned"]
        except Exception as exc:
            logger.warning("Could not load tuned params from %s: %s", path, exc)
    logger.info("No tuned hyper-parameters found — using configs/model_config.yaml defaults.")
    return {}


def build_ensemble_config(
    base_config: Dict[str, Any],
    tuned_params: Dict[str, Any],
    feature_set: str,
    provider: str,
    model_keys: List[str],
) -> Dict[str, Any]:
    """Merges tuned parameters (Air4Thai reference preferred) into base_config."""
    cfg = copy.deepcopy(base_config)
    if not tuned_params:
        return cfg
    ref_key = f"{feature_set}__{REFERENCE_PROVIDER.lower()}"
    exact_key = f"{feature_set}__{provider.lower()}"
    override = tuned_params.get(ref_key) or tuned_params.get(exact_key)
    if not override:
        return cfg
    models_cfg = cfg.setdefault("models", {})
    applied = []
    for mk in model_keys:
        if mk in override:
            models_cfg.setdefault(mk, {}).update(override[mk])
            applied.append(mk)
    if applied:
        logger.info("Applied tuned params (%s) for: %s", ref_key if ref_key in tuned_params else exact_key, applied)
    return cfg


def compute_full_slice_metrics(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    pollutant: str = "pm25",
) -> Dict[str, Any]:
    """Computes continuous + PCD AQI + High-Risk Recall metrics for a slice."""
    y_t = np.asarray(y_true, dtype=np.float64).ravel()
    y_p = np.asarray(y_pred, dtype=np.float64).ravel()
    valid = (~np.isnan(y_t)) & (~np.isnan(y_p))
    n = int(valid.sum())
    if n < 2:
        return {
            "n": n,
            "mae": float("nan"),
            "rmse": float("nan"),
            "r2": float("nan"),
            "pearson_r": float("nan"),
            "mean_bias": float("nan"),
            "aqi_acc": float("nan"),
            "high_risk_recall": float("nan"),
        }
    m = compute_dust_metrics(y_t[valid], y_p[valid], pollutant=pollutant)
    aqi = compute_aqi_classification_metrics(y_t[valid], y_p[valid], pollutant=pollutant)
    bias = float(np.mean(y_p[valid] - y_t[valid]))
    return {
        "n": n,
        "mae": round(float(m["mae"]), 4),
        "rmse": round(float(m["rmse"]), 4),
        "r2": round(float(m["r2"]), 4),
        "pearson_r": round(float(m["pearson_r"]), 4),
        "mean_bias": round(bias, 4),
        "aqi_acc": round(float(aqi["accuracy"]), 2),
        "high_risk_recall": (
            round(float(aqi["high_risk_recall"]), 2)
            if not np.isnan(aqi["high_risk_recall"]) else float("nan")
        ),
    }


def cleanup_temp_fold_checkpoints(ckpt_dir: Path) -> int:
    """Removes per-fold intermediate checkpoint files after final save to save Drive space."""
    removed = 0
    for pattern in ("*_fold*_model_*.joblib", "oof_*_fold*_*.npz"):
        for f in ckpt_dir.glob(pattern):
            try:
                f.unlink()
                removed += 1
            except Exception:
                pass
    return removed


def resolve_matrix_path(pollutant: str, explicit_matrix: Optional[str]) -> Path:
    """Locates the unified feature matrix parquet."""
    import src.config.paths as _paths

    if explicit_matrix:
        p = Path(explicit_matrix)
        if not p.exists():
            raise FileNotFoundError(f"Matrix not found: {p}")
        return p
    candidates = [
        _paths.FEATURES_DIR / f"unified_{pollutant}_matrix.parquet",
        _paths.FEATURES_DIR / f"unified_{pollutant}_matrix_repaired.parquet",
        PROJECT_ROOT / "data" / "features" / f"unified_{pollutant}_matrix.parquet",
    ]
    for c in candidates:
        if c.exists() and c.stat().st_size > 0:
            return c
    raise FileNotFoundError(
        f"Unified feature matrix for '{pollutant}' not found in {[str(c) for c in candidates]}. "
        "Pass --matrix or --dir-data."
    )


def filter_provider(df: pd.DataFrame, provider: str) -> pd.DataFrame:
    """Filters rows to Air4Thai, AirGradient, or Combined."""
    if df.empty:
        return df.copy()
    if provider.lower() == "combined":
        return df[df["provider"].isin(AUTHORIZED_PROVIDERS)].copy().reset_index(drop=True)
    return df[df["provider"] == provider].copy().reset_index(drop=True)


def derive_groups(df: pd.DataFrame) -> Optional[np.ndarray]:
    """Derives GroupKFold group labels prioritizing station_code."""
    if "station_code" in df.columns and df["station_code"].notna().any():
        return get_group_labels(df, group_col="station_code")
    return get_group_labels(df)


def train_and_save_ensemble(
    train_df: pd.DataFrame,
    feature_cols: List[str],
    target_col: str,
    pollutant: str,
    config: Dict[str, Any],
    model_keys: List[str],
    cv: int,
    experiment_id: str,
    save_dir: Path,
    per_model_checkpoint: bool,
    cleanup_fold_ckpts: bool,
) -> Tuple[DustStackingEnsemble, List[Dict[str, Any]], float]:
    """Trains a Core-4 (or custom) DustStackingEnsemble, saves it, and returns records."""
    valid_df = train_df.dropna(subset=[target_col]).copy().reset_index(drop=True)
    X = valid_df[feature_cols].copy()
    y = valid_df[target_col].astype(float)
    groups = derive_groups(valid_df)

    save_dir.mkdir(parents=True, exist_ok=True)
    ensemble = DustStackingEnsemble(
        config=config,
        name=experiment_id,
        pollutant=pollutant,
        target_col=target_col,
        model_keys=model_keys,
    )

    per_model_rows: List[Dict[str, Any]] = []

    def _on_model_done(rec: Dict[str, Any]) -> None:
        row = dict(rec)
        row["experiment"] = experiment_id
        row["pollutant"] = pollutant
        per_model_rows.append(row)

    t0 = time.perf_counter()
    ensemble.fit(
        X=X,
        y=y,
        feature_names=feature_cols,
        cv=cv,
        random_state=config.get("general", {}).get("random_state", 42),
        benchmark_callback=_on_model_done,
        groups=groups,
        checkpoint_dir=save_dir if per_model_checkpoint else None,
        resume_from_checkpoint=per_model_checkpoint,
    )
    total_sec = time.perf_counter() - t0

    ensemble.save(save_dir)
    if per_model_checkpoint and cleanup_fold_ckpts:
        n_rm = cleanup_temp_fold_checkpoints(save_dir)
        if n_rm:
            logger.info("  🧹 Cleaned %d intermediate fold checkpoint files in %s", n_rm, save_dir.name)

    del X, y, groups, valid_df
    gc.collect()
    return ensemble, per_model_rows, total_sec


def run_topo_only_baseline(
    train_df: pd.DataFrame,
    test_df: pd.DataFrame,
    target_col: str,
    pollutant: str,
    tz: str,
    day_start_hour: int,
    day_end_hour: int,
) -> Dict[str, Any]:
    """
    Fast LightGBM baseline using ONLY static topography features (no satellite IR)
    to verify how much true predictive skill the satellite bands contribute.
    """
    topo_cols = [c for c in TOPO_SOLAR_COLUMNS if c in train_df.columns and c in test_df.columns]
    if not topo_cols or test_df.empty:
        return {"status": "skipped", "features": topo_cols}

    tr = train_df.dropna(subset=[target_col]).reset_index(drop=True)
    te = test_df.dropna(subset=[target_col]).reset_index(drop=True)
    if len(tr) < 10 or len(te) < 2:
        return {"status": "skipped-sparse", "features": topo_cols}

    model = LGBMDustModel(model_params={
        "objective": "tweedie",
        "tweedie_variance_power": 1.3,
        "metric": "mae",
        "learning_rate": 0.05,
        "num_leaves": 63,
        "n_estimators": 300,
        "random_state": 42,
        "n_jobs": -1,
        "verbose": -1,
    })
    t0 = time.perf_counter()
    model.fit(tr[topo_cols], tr[target_col].astype(float), feature_names=topo_cols)
    fit_s = time.perf_counter() - t0

    preds = model.predict(te[topo_cols])
    y_true = te[target_col].to_numpy(dtype=float)
    day_mask = assign_day_night_mask(te, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour).to_numpy(bool)

    return {
        "status": "ok",
        "n_features": len(topo_cols),
        "features": topo_cols,
        "fit_seconds": round(fit_s, 1),
        "oot_all": compute_full_slice_metrics(y_true, preds, pollutant=pollutant),
        "oot_day": compute_full_slice_metrics(y_true[day_mask], preds[day_mask], pollutant=pollutant),
        "oot_night": compute_full_slice_metrics(y_true[~day_mask], preds[~day_mask], pollutant=pollutant),
    }


# ==============================================================================
# REPORT WRITERS
# ==============================================================================

def _fmt(val: Any, digits: int = 3) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "N/A"
    return f"{float(val):.{digits}f}"


def write_reports(
    report_dir: Path,
    pollutant: str,
    payload: Dict[str, Any],
    comparison_rows: List[Dict[str, Any]],
    per_model_rows: List[Dict[str, Any]],
) -> Dict[str, Path]:
    """Writes Markdown, JSON, and CSV benchmark reports."""
    report_dir.mkdir(parents=True, exist_ok=True)
    pol = pollutant.lower()
    pol_up = pol.upper()

    json_path = report_dir / f"day_night_benchmark_{pol}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, default=str)

    comp_csv = report_dir / f"day_night_comparison_{pol}.csv"
    comp_df = pd.DataFrame(comparison_rows)
    comp_df.to_csv(comp_csv, index=False)

    pm_csv = report_dir / f"day_night_per_model_{pol}.csv"
    pm_df = pd.DataFrame(per_model_rows)
    pm_df.to_csv(pm_csv, index=False)

    cfg = payload["config"]
    md: List[str] = [
        f"# 🌗 Day / Night Split Benchmark Report ({pol_up} — Core-{len(cfg['model_keys'])})",
        "",
        f"> Generated: `{payload['generated_at']}`",
        f"> Matrix: `{cfg['matrix_path']}`",
        f"> Models ({len(cfg['model_keys'])}): `{', '.join(cfg['model_keys'])}`",
        f"> Split: **Day** = `{cfg['day_start_hour']:02d}:00–{cfg['day_end_hour'] - 1:02d}:59 {cfg['tz']}` | "
        f"**Night** = `{cfg['day_end_hour']:02d}:00–{(cfg['day_start_hour'] - 1) % 24:02d}:59 {cfg['tz']}`",
        f"> Validation: GroupKFold (`cv={cfg['cv']}` by `station_code`) + Strict Out-of-Time (`>= {cfg['split_date']}`)",
        "",
        "## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)",
        "",
        "| Feature Set | Provider | Regime | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Day R² | OOT Night MAE | OOT Night R² | AQI Acc (%) | High-Risk Recall (%) |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in comparison_rows:
        md.append(
            f"| `{r['feature_set']}` | {r['provider']} | **{r['strategy']}** | "
            f"{_fmt(r['oof_all_mae'], 3)} | {_fmt(r['oof_all_r2'], 4)} | "
            f"**{_fmt(r['oot_all_mae'], 3)}** | **{_fmt(r['oot_all_r2'], 4)}** | "
            f"{_fmt(r['oot_day_mae'], 3)} | {_fmt(r['oot_day_r2'], 4)} | "
            f"{_fmt(r['oot_night_mae'], 3)} | {_fmt(r['oot_night_r2'], 4)} | "
            f"{_fmt(r['oot_all_aqi_acc'], 2)} | {_fmt(r['oot_all_high_risk_recall'], 2)} |"
        )

    md += [
        "",
        "## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)",
        "",
        "> Negative `ΔMAE` and positive `ΔR²` mean the **Day/Night Split wins**.",
        "",
        "| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for combo_key, combo_res in payload.get("comparisons", {}).items():
        d = combo_res.get("delta_split_minus_single", {})
        if not d:
            continue
        md.append(
            f"| `{combo_res['feature_set']}` | {combo_res['provider']} | "
            f"{d.get('oot_all_mae', 0.0):+.3f} | {d.get('oot_all_r2', 0.0):+.4f} | "
            f"{d.get('oot_day_mae', 0.0):+.3f} | {d.get('oot_night_mae', 0.0):+.3f} | "
            f"{_fmt(d.get('single_oot_oof_gap'), 3)} | {_fmt(d.get('split_oot_oof_gap'), 3)} | "
            f"**{d.get('verdict', 'N/A')}** |"
        )

    # Topo-only sanity baseline
    topo_items = [
        (k, v.get("topo_only_baseline"))
        for k, v in payload.get("comparisons", {}).items()
        if isinstance(v.get("topo_only_baseline"), dict) and v["topo_only_baseline"].get("status") == "ok"
    ]
    if topo_items:
        md += [
            "",
            "## 3. Satellite Skill Sanity Gate (Topo-Only 8 Features vs Pure/Full Models on OOT 2026)",
            "",
            "| Combo | Topo-Only OOT All MAE | Topo-Only OOT All R² | Topo Day MAE | Topo Night MAE | Fit (s) |",
            "| :--- | :---: | :---: | :---: | :---: | :---: |",
        ]
        for k, tb in topo_items:
            md.append(
                f"| `{k}` | {_fmt(tb['oot_all']['mae'], 3)} | {_fmt(tb['oot_all']['r2'], 4)} | "
                f"{_fmt(tb['oot_day']['mae'], 3)} | {_fmt(tb['oot_night']['mae'], 3)} | {_fmt(tb['fit_seconds'], 1)} |"
            )

    # Per-model breakdown
    if not pm_df.empty:
        md += ["", "## 4. Per-Model OOF Metrics, NNLS Weights & Fit Times", ""]
        for exp_id, grp in pm_df.groupby("experiment", sort=False):
            md.append(f"### {exp_id}")
            md.append("")
            md.append("| Model | OOF MAE | OOF RMSE | OOF R² | Pearson r | AQI Acc (%) | Weight | 100% Fit (s) |")
            md.append("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |")
            for _, r in grp.iterrows():
                md.append(
                    f"| {r.get('model_name', r.get('model', ''))} | {_fmt(r.get('mae'), 3)} | "
                    f"{_fmt(r.get('rmse'), 3)} | {_fmt(r.get('r2'), 4)} | {_fmt(r.get('pearson_r'), 4)} | "
                    f"{_fmt(r.get('aqi_acc'), 2)} | {_fmt(r.get('weight'), 4)} | {_fmt(r.get('fit_seconds'), 1)} |"
                )
            md.append("")

    # Saved models & router manifests
    md += ["## 5. Saved Models & Router Manifests", ""]
    for combo_key, combo_res in payload.get("comparisons", {}).items():
        paths = combo_res.get("saved_paths", {})
        md.append(f"### `{combo_key}`")
        for label, pth in paths.items():
            md.append(f"- **{label}**: `{pth}`")
        md.append("")

    md_path = report_dir / f"day_night_benchmark_{pol}.md"
    md_path.write_text("\n".join(md), encoding="utf-8")

    return {
        "md": md_path,
        "json": json_path,
        "comparison_csv": comp_csv,
        "per_model_csv": pm_csv,
    }


# ==============================================================================
# MAIN BENCHMARK ENGINE
# ==============================================================================

def run_day_night_benchmark(
    matrix_path: Path,
    pollutant: str = "pm25",
    providers: Optional[List[str]] = None,
    feature_sets: Optional[List[str]] = None,
    model_keys: Optional[List[str]] = None,
    split_date: str = "2026-01-01",
    tz: str = "Asia/Bangkok",
    day_start_hour: int = 6,
    day_end_hour: int = 18,
    cv: int = 3,
    per_model_checkpoint: bool = True,
    cleanup_fold_ckpts: bool = True,
    include_topo_baseline: bool = True,
    skip_single_24h: bool = False,
    tuned_params_path: Optional[Path] = None,
    models_root: Optional[Path] = None,
    report_dir: Optional[Path] = None,
    dry_run: bool = False,
) -> Dict[str, Any]:
    """Orchestrates the full Single-24h vs Day/Night Split benchmark."""
    pol = pollutant.lower()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"
    providers = providers or ["Air4Thai"]
    feature_sets = feature_sets or ["pure_satellite", "full"]
    model_keys = model_keys or list(CORE_4_MODEL_KEYS)

    # Validate inputs
    for mk in model_keys:
        if mk not in MODEL_KEYS:
            raise ValueError(f"Unknown model key '{mk}'. Valid: {MODEL_KEYS}")
    for fs in feature_sets:
        if fs not in FEATURE_SET_MAP:
            raise ValueError(f"Unknown feature set '{fs}'. Valid: {list(FEATURE_SET_MAP)}")

    models_out = models_root or (get_models_dir(pol) / "day_night_core4")
    reports_out = report_dir or (get_reports_dir(pol) / "day_night")
    models_out.mkdir(parents=True, exist_ok=True)
    reports_out.mkdir(parents=True, exist_ok=True)

    logger.info("=" * 80)
    logger.info("🌗 DAY / NIGHT SPLIT BENCHMARK (%s) — Core-%d Models", pol.upper(), len(model_keys))
    logger.info("  • Matrix       : %s", matrix_path)
    logger.info("  • Models       : %s", model_keys)
    logger.info("  • Providers    : %s", providers)
    logger.info("  • Feature Sets : %s", feature_sets)
    logger.info("  • Day Window   : %02d:00–%02d:59 %s (Night: %02d:00–%02d:59)",
                day_start_hour, day_end_hour - 1, tz, day_end_hour, (day_start_hour - 1) % 24)
    logger.info("  • CV / OOT     : GroupKFold cv=%d | OOT split >= %s", cv, split_date)
    logger.info("  • Models Dir   : %s", models_out)
    logger.info("  • Reports Dir  : %s", reports_out)
    logger.info("=" * 80)

    df = pd.read_parquet(matrix_path)
    if target_col not in df.columns:
        raise ValueError(f"Target column '{target_col}' not found in {matrix_path}.")
    df = df.dropna(subset=[target_col]).copy().reset_index(drop=True)
    df = resolve_dataset_providers(df, allowed_providers=AUTHORIZED_PROVIDERS)

    ts_utc = get_timestamp_series(df)
    split_ts = pd.to_datetime(split_date, utc=True)
    train_all = df[ts_utc < split_ts].copy().reset_index(drop=True)
    test_all = df[ts_utc >= split_ts].copy().reset_index(drop=True)
    del df
    gc.collect()

    base_config = load_yaml_config(MODEL_CONFIG_PATH) if MODEL_CONFIG_PATH.exists() else {}
    tuned_params = load_tuned_params(pol, explicit_path=tuned_params_path)

    payload: Dict[str, Any] = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "pollutant": pol,
        "config": {
            "matrix_path": str(matrix_path),
            "providers": providers,
            "feature_sets": feature_sets,
            "model_keys": model_keys,
            "split_date": split_date,
            "tz": tz,
            "day_start_hour": day_start_hour,
            "day_end_hour": day_end_hour,
            "cv": cv,
            "models_root": str(models_out),
            "report_dir": str(reports_out),
        },
        "comparisons": {},
    }
    comparison_rows: List[Dict[str, Any]] = []
    all_per_model_rows: List[Dict[str, Any]] = []

    for fs_name in feature_sets:
        fs_schema = FEATURE_SET_MAP[fs_name]
        active_cols = [c for c in fs_schema if c in train_all.columns]
        if not active_cols:
            logger.warning("Feature set '%s' has no matching columns in matrix; skipping.", fs_name)
            continue

        for prov in providers:
            tr_p = filter_provider(train_all, prov)
            te_p = filter_provider(test_all, prov)
            if len(tr_p) < 10:
                logger.warning("[%s | %s] Too few training rows (%d); skipping.", fs_name, prov, len(tr_p))
                continue

            tr_day_mask = assign_day_night_mask(tr_p, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour)
            tr_day = tr_p[tr_day_mask].copy().reset_index(drop=True)
            tr_night = tr_p[~tr_day_mask].copy().reset_index(drop=True)

            te_day_mask = (
                assign_day_night_mask(te_p, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour)
                if not te_p.empty else pd.Series(dtype=bool)
            )
            te_day = te_p[te_day_mask].copy().reset_index(drop=True) if not te_p.empty else pd.DataFrame()
            te_night = te_p[~te_day_mask].copy().reset_index(drop=True) if not te_p.empty else pd.DataFrame()

            n_groups = int(len(set(derive_groups(tr_p)))) if len(tr_p) else 0
            logger.info("\n" + "-" * 78)
            logger.info(
                "▶ [%s | %s] features=%d | stations/groups=%d | "
                "Train(All=%d, Day=%d, Night=%d) | OOT(All=%d, Day=%d, Night=%d)",
                fs_name, prov, len(active_cols), n_groups,
                len(tr_p), len(tr_day), len(tr_night),
                len(te_p), len(te_day), len(te_night),
            )
            logger.info("-" * 78)

            combo_key = f"{fs_name}__{prov.lower()}"
            if dry_run:
                payload["comparisons"][combo_key] = {
                    "feature_set": fs_name,
                    "provider": prov,
                    "n_features": len(active_cols),
                    "n_groups": n_groups,
                    "train_counts": {"all": len(tr_p), "day": len(tr_day), "night": len(tr_night)},
                    "oot_counts": {"all": len(te_p), "day": len(te_day), "night": len(te_night)},
                    "status": "dry-run",
                }
                continue

            ens_cfg = build_ensemble_config(base_config, tuned_params, fs_name, prov, model_keys)
            prov_slug = prov.lower()
            saved_paths: Dict[str, str] = {}

            # ------------------------------------------------------------------
            # A. Single 24h Ensemble (Baseline with identical Core-4 models)
            # ------------------------------------------------------------------
            single_summary: Dict[str, Any] = {}
            if not skip_single_24h:
                s_exp = f"EXP-2KM-{fs_name.upper()}-{prov.upper()}-SINGLE24H"
                s_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_single24h_{pol}"
                logger.info("  [1/3] Training Single 24h Ensemble -> %s", s_dir.name)
                ens_24h, pm_24h, sec_24h = train_and_save_ensemble(
                    train_df=tr_p,
                    feature_cols=active_cols,
                    target_col=target_col,
                    pollutant=pol,
                    config=ens_cfg,
                    model_keys=model_keys,
                    cv=cv,
                    experiment_id=s_exp,
                    save_dir=s_dir,
                    per_model_checkpoint=per_model_checkpoint,
                    cleanup_fold_ckpts=cleanup_fold_ckpts,
                )
                all_per_model_rows.extend(pm_24h)
                saved_paths["single_24h_model_dir"] = str(s_dir)

                # OOF breakdown (All / Day / Night)
                oof_p = ens_24h.oof_predictions_["oof_ensemble"].to_numpy(dtype=float)
                y_tr_all = tr_p[target_col].to_numpy(dtype=float)
                tr_dm = tr_day_mask.to_numpy(dtype=bool)
                oof_all_m = compute_full_slice_metrics(y_tr_all, oof_p, pollutant=pol)
                oof_day_m = compute_full_slice_metrics(y_tr_all[tr_dm], oof_p[tr_dm], pollutant=pol)
                oof_night_m = compute_full_slice_metrics(y_tr_all[~tr_dm], oof_p[~tr_dm], pollutant=pol)

                # OOT 2026 breakdown (All / Day / Night)
                if not te_p.empty:
                    oot_p = ens_24h.predict(te_p[active_cols])
                    y_te_all = te_p[target_col].to_numpy(dtype=float)
                    te_dm = te_day_mask.to_numpy(dtype=bool)
                    oot_all_m = compute_full_slice_metrics(y_te_all, oot_p, pollutant=pol)
                    oot_day_m = compute_full_slice_metrics(y_te_all[te_dm], oot_p[te_dm], pollutant=pol)
                    oot_night_m = compute_full_slice_metrics(y_te_all[~te_dm], oot_p[~te_dm], pollutant=pol)
                else:
                    oot_all_m = oot_day_m = oot_night_m = compute_full_slice_metrics([], [], pollutant=pol)

                single_summary = {
                    "experiment": s_exp,
                    "fit_total_seconds": round(sec_24h, 1),
                    "weights": dict(ens_24h.weights),
                    "oof_all": oof_all_m,
                    "oof_day": oof_day_m,
                    "oof_night": oof_night_m,
                    "oot_all": oot_all_m,
                    "oot_day": oot_day_m,
                    "oot_night": oot_night_m,
                }
                comparison_rows.append({
                    "feature_set": fs_name,
                    "provider": prov,
                    "strategy": "Single 24h",
                    "n_features": len(active_cols),
                    "n_train": len(tr_p),
                    "n_oot": len(te_p),
                    "oof_all_mae": oof_all_m["mae"],
                    "oof_all_r2": oof_all_m["r2"],
                    "oof_day_mae": oof_day_m["mae"],
                    "oof_night_mae": oof_night_m["mae"],
                    "oot_all_mae": oot_all_m["mae"],
                    "oot_all_rmse": oot_all_m["rmse"],
                    "oot_all_r2": oot_all_m["r2"],
                    "oot_all_pearson_r": oot_all_m["pearson_r"],
                    "oot_all_aqi_acc": oot_all_m["aqi_acc"],
                    "oot_all_high_risk_recall": oot_all_m["high_risk_recall"],
                    "oot_day_mae": oot_day_m["mae"],
                    "oot_day_r2": oot_day_m["r2"],
                    "oot_night_mae": oot_night_m["mae"],
                    "oot_night_r2": oot_night_m["r2"],
                    "fit_total_seconds": round(sec_24h, 1),
                })
                logger.info(
                    "  ✓ [Single 24h] OOF MAE=%.3f (R²=%.4f) | OOT All MAE=%.3f (R²=%.4f) | "
                    "OOT Day=%.3f | OOT Night=%.3f",
                    oof_all_m["mae"], oof_all_m["r2"], oot_all_m["mae"], oot_all_m["r2"],
                    oot_day_m["mae"], oot_night_m["mae"],
                )
                del ens_24h
                gc.collect()

            # ------------------------------------------------------------------
            # B. Day Ensemble (06:00-17:59 local) + Night Ensemble (18:00-05:59)
            # ------------------------------------------------------------------
            if len(tr_day) < 10 or len(tr_night) < 10:
                logger.warning("[%s | %s] Insufficient Day (%d) or Night (%d) rows; skipping split.",
                               fs_name, prov, len(tr_day), len(tr_night))
                continue

            d_exp = f"EXP-2KM-{fs_name.upper()}-{prov.upper()}-DAY"
            d_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_day_{pol}"
            logger.info("  [2/3] Training DAY Ensemble (%02d-%02d %s) -> %s",
                        day_start_hour, day_end_hour, tz, d_dir.name)
            ens_day, pm_day, sec_day = train_and_save_ensemble(
                train_df=tr_day,
                feature_cols=active_cols,
                target_col=target_col,
                pollutant=pol,
                config=ens_cfg,
                model_keys=model_keys,
                cv=cv,
                experiment_id=d_exp,
                save_dir=d_dir,
                per_model_checkpoint=per_model_checkpoint,
                cleanup_fold_ckpts=cleanup_fold_ckpts,
            )
            all_per_model_rows.extend(pm_day)
            saved_paths["day_model_dir"] = str(d_dir)

            n_exp = f"EXP-2KM-{fs_name.upper()}-{prov.upper()}-NIGHT"
            n_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_night_{pol}"
            logger.info("  [3/3] Training NIGHT Ensemble (%02d-%02d %s) -> %s",
                        day_end_hour, day_start_hour, tz, n_dir.name)
            ens_night, pm_night, sec_night = train_and_save_ensemble(
                train_df=tr_night,
                feature_cols=active_cols,
                target_col=target_col,
                pollutant=pol,
                config=ens_cfg,
                model_keys=model_keys,
                cv=cv,
                experiment_id=n_exp,
                save_dir=n_dir,
                per_model_checkpoint=per_model_checkpoint,
                cleanup_fold_ckpts=cleanup_fold_ckpts,
            )
            all_per_model_rows.extend(pm_night)
            saved_paths["night_model_dir"] = str(n_dir)

            # Save router manifest so production inference can load Day+Night with one call
            router_path = models_out / f"day_night_router_{fs_name}_{prov_slug}_{pol}.json"
            router_meta = {
                "pollutant": pol,
                "target_col": target_col,
                "feature_set": fs_name,
                "provider": prov,
                "model_keys": list(model_keys),
                "feature_names": list(active_cols),
                "tz": tz,
                "day_start_hour": day_start_hour,
                "day_end_hour": day_end_hour,
                "day_model_dir": str(d_dir),
                "night_model_dir": str(n_dir),
                "day_weights": dict(ens_day.weights),
                "night_weights": dict(ens_night.weights),
                "generated_at": datetime.now(timezone.utc).isoformat(),
            }
            with open(router_path, "w", encoding="utf-8") as f:
                json.dump(router_meta, f, indent=2)
            saved_paths["router_manifest"] = str(router_path)

            # Stitched OOF metrics (Day OOF + Night OOF combined)
            oof_d_pred = ens_day.oof_predictions_["oof_ensemble"].to_numpy(dtype=float)
            oof_n_pred = ens_night.oof_predictions_["oof_ensemble"].to_numpy(dtype=float)
            y_tr_d = tr_day[target_col].to_numpy(dtype=float)
            y_tr_n = tr_night[target_col].to_numpy(dtype=float)
            sp_oof_day = compute_full_slice_metrics(y_tr_d, oof_d_pred, pollutant=pol)
            sp_oof_night = compute_full_slice_metrics(y_tr_n, oof_n_pred, pollutant=pol)
            sp_oof_all = compute_full_slice_metrics(
                np.concatenate([y_tr_d, y_tr_n]),
                np.concatenate([oof_d_pred, oof_n_pred]),
                pollutant=pol,
            )

            # Routed OOT 2026 metrics via DayNightDustPredictor
            router = DayNightDustPredictor(
                day_ensemble=ens_day,
                night_ensemble=ens_night,
                tz=tz,
                day_start_hour=day_start_hour,
                day_end_hour=day_end_hour,
            )
            if not te_p.empty:
                sp_oot_preds = router.predict(te_p)
                y_te_all = te_p[target_col].to_numpy(dtype=float)
                te_dm = te_day_mask.to_numpy(dtype=bool)
                sp_oot_all = compute_full_slice_metrics(y_te_all, sp_oot_preds, pollutant=pol)
                sp_oot_day = compute_full_slice_metrics(y_te_all[te_dm], sp_oot_preds[te_dm], pollutant=pol)
                sp_oot_night = compute_full_slice_metrics(y_te_all[~te_dm], sp_oot_preds[~te_dm], pollutant=pol)
            else:
                sp_oot_all = sp_oot_day = sp_oot_night = compute_full_slice_metrics([], [], pollutant=pol)

            split_summary = {
                "day_experiment": d_exp,
                "night_experiment": n_exp,
                "fit_total_seconds": round(sec_day + sec_night, 1),
                "day_fit_seconds": round(sec_day, 1),
                "night_fit_seconds": round(sec_night, 1),
                "day_weights": dict(ens_day.weights),
                "night_weights": dict(ens_night.weights),
                "oof_all": sp_oof_all,
                "oof_day": sp_oof_day,
                "oof_night": sp_oof_night,
                "oot_all": sp_oot_all,
                "oot_day": sp_oot_day,
                "oot_night": sp_oot_night,
            }
            comparison_rows.append({
                "feature_set": fs_name,
                "provider": prov,
                "strategy": f"Day/Night ({day_start_hour:02d}-{day_end_hour:02d} ICT)",
                "n_features": len(active_cols),
                "n_train": len(tr_p),
                "n_oot": len(te_p),
                "oof_all_mae": sp_oof_all["mae"],
                "oof_all_r2": sp_oof_all["r2"],
                "oof_day_mae": sp_oof_day["mae"],
                "oof_night_mae": sp_oof_night["mae"],
                "oot_all_mae": sp_oot_all["mae"],
                "oot_all_rmse": sp_oot_all["rmse"],
                "oot_all_r2": sp_oot_all["r2"],
                "oot_all_pearson_r": sp_oot_all["pearson_r"],
                "oot_all_aqi_acc": sp_oot_all["aqi_acc"],
                "oot_all_high_risk_recall": sp_oot_all["high_risk_recall"],
                "oot_day_mae": sp_oot_day["mae"],
                "oot_day_r2": sp_oot_day["r2"],
                "oot_night_mae": sp_oot_night["mae"],
                "oot_night_r2": sp_oot_night["r2"],
                "fit_total_seconds": round(sec_day + sec_night, 1),
            })
            logger.info(
                "  ✓ [Day/Night]  OOF MAE=%.3f (R²=%.4f) | OOT All MAE=%.3f (R²=%.4f) | "
                "OOT Day=%.3f | OOT Night=%.3f",
                sp_oof_all["mae"], sp_oof_all["r2"], sp_oot_all["mae"], sp_oot_all["r2"],
                sp_oot_day["mae"], sp_oot_night["mae"],
            )

            del ens_day, ens_night, router
            gc.collect()

            # Compute Delta (Day/Night Split minus Single 24h)
            delta: Dict[str, Any] = {}
            if single_summary and not np.isnan(sp_oot_all["mae"]) and not np.isnan(single_summary["oot_all"]["mae"]):
                d_mae = round(sp_oot_all["mae"] - single_summary["oot_all"]["mae"], 4)
                d_r2 = round(sp_oot_all["r2"] - single_summary["oot_all"]["r2"], 4)
                d_day_mae = round(sp_oot_day["mae"] - single_summary["oot_day"]["mae"], 4)
                d_night_mae = round(sp_oot_night["mae"] - single_summary["oot_night"]["mae"], 4)
                s_gap = round(single_summary["oot_all"]["mae"] - single_summary["oof_all"]["mae"], 4)
                sp_gap = round(sp_oot_all["mae"] - sp_oof_all["mae"], 4)
                if d_mae < -0.02 and sp_gap <= s_gap + 0.15:
                    verdict = "DAY/NIGHT WINS"
                elif d_mae > 0.02:
                    verdict = "SINGLE 24H WINS"
                else:
                    verdict = "TIE (~EQUAL)"
                delta = {
                    "oot_all_mae": d_mae,
                    "oot_all_r2": d_r2,
                    "oot_day_mae": d_day_mae,
                    "oot_night_mae": d_night_mae,
                    "single_oot_oof_gap": s_gap,
                    "split_oot_oof_gap": sp_gap,
                    "verdict": verdict,
                }
                logger.info(
                    "  📊 [VERDICT %s] ΔOOT MAE=%+.3f | ΔOOT R²=%+.4f | ΔDay=%+.3f | ΔNight=%+.3f -> %s",
                    combo_key, d_mae, d_r2, d_day_mae, d_night_mae, verdict,
                )

            # Optional Topo-Only Sanity Baseline (run once per provider)
            topo_baseline: Dict[str, Any] = {}
            if include_topo_baseline:
                logger.info("  [Sanity] Running Topo-Only LightGBM baseline (8 terrain features, no satellite)...")
                topo_baseline = run_topo_only_baseline(
                    train_df=tr_p,
                    test_df=te_p,
                    target_col=target_col,
                    pollutant=pol,
                    tz=tz,
                    day_start_hour=day_start_hour,
                    day_end_hour=day_end_hour,
                )
                if topo_baseline.get("status") == "ok":
                    logger.info(
                        "  ✓ [Topo-Only]  OOT All MAE=%.3f (R²=%.4f) | Day=%.3f | Night=%.3f",
                        topo_baseline["oot_all"]["mae"], topo_baseline["oot_all"]["r2"],
                        topo_baseline["oot_day"]["mae"], topo_baseline["oot_night"]["mae"],
                    )

            payload["comparisons"][combo_key] = {
                "feature_set": fs_name,
                "provider": prov,
                "n_features": len(active_cols),
                "n_groups": n_groups,
                "train_counts": {"all": len(tr_p), "day": len(tr_day), "night": len(tr_night)},
                "oot_counts": {"all": len(te_p), "day": len(te_day), "night": len(te_night)},
                "single_24h": single_summary,
                "day_night_split": split_summary,
                "delta_split_minus_single": delta,
                "topo_only_baseline": topo_baseline,
                "saved_paths": saved_paths,
            }

            # Crash-safe incremental report write after every combo
            write_reports(reports_out, pol, payload, comparison_rows, all_per_model_rows)

    written = write_reports(reports_out, pol, payload, comparison_rows, all_per_model_rows)
    logger.info("\n" + "=" * 80)
    logger.info("🎉 DAY / NIGHT BENCHMARK COMPLETE (%s)", pol.upper())
    for k, p in written.items():
        logger.info("  • %-16s -> %s", k, p)
    logger.info("=" * 80)
    payload["report_paths"] = {k: str(v) for k, v in written.items()}
    return payload


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Standalone Day/Night Split Benchmark (06:00-17:59 vs 18:00-05:59 ICT) with Core-4 Models"
    )
    p.add_argument("--dir-data", "--data-dir", dest="dir_data", default=None,
                   help="Data directory (e.g. /content/drive/MyDrive/dust_project/data)")
    p.add_argument("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir", dest="dir_output", default=None,
                   help="Outputs directory (e.g. /content/drive/MyDrive/dust_project/outputs)")
    p.add_argument("--matrix", default=None,
                   help="Explicit path to unified_<pollutant>_matrix.parquet (overrides auto-discovery)")
    p.add_argument("--pollutant", default="pm25", choices=["pm25", "pm10"])
    p.add_argument("--providers", default="Air4Thai",
                   help="Comma-separated providers: Air4Thai, AirGradient, Combined (default: Air4Thai)")
    p.add_argument("--feature-sets", default="pure_satellite,full",
                   help="Comma-separated feature sets: pure_satellite, full (default: pure_satellite,full)")
    p.add_argument("--models", default=",".join(CORE_4_MODEL_KEYS),
                   help=f"Comma-separated base learners (default: {','.join(CORE_4_MODEL_KEYS)})")
    p.add_argument("--split-date", default="2026-01-01",
                   help="Out-of-Time train/test cutoff date (default: 2026-01-01)")
    p.add_argument("--tz", default="Asia/Bangkok",
                   help="Local timezone for Day/Night boundary (default: Asia/Bangkok)")
    p.add_argument("--day-start-hour", type=int, default=6,
                   help="Day window start hour inclusive in local tz (default: 6 -> 06:00)")
    p.add_argument("--day-end-hour", type=int, default=18,
                   help="Day window end hour exclusive in local tz (default: 18 -> 17:59)")
    p.add_argument("--cv", type=int, default=3,
                   help="GroupKFold CV splits by station_code (default: 3)")
    p.add_argument("--checkpoint", dest="checkpoint", action="store_true", default=True,
                   help="Enable per-(model,fold) crash-safe checkpoint/resume (default: True)")
    p.add_argument("--no-checkpoint", dest="checkpoint", action="store_false",
                   help="Disable per-(model,fold) checkpoint/resume")
    p.add_argument("--cleanup-fold-ckpts", dest="cleanup_fold_ckpts", action="store_true", default=True,
                   help="Delete intermediate *_fold*.joblib files after final ensemble save (default: True)")
    p.add_argument("--keep-fold-ckpts", dest="cleanup_fold_ckpts", action="store_false",
                   help="Keep intermediate *_fold*.joblib files on disk")
    p.add_argument("--include-topo-baseline", dest="include_topo_baseline", action="store_true", default=True,
                   help="Include fast Topo-Only (8 features) OOT sanity baseline (default: True)")
    p.add_argument("--no-topo-baseline", dest="include_topo_baseline", action="store_false",
                   help="Skip Topo-Only sanity baseline")
    p.add_argument("--skip-single-24h", action="store_true", default=False,
                   help="Skip training Single 24h baseline (train Day & Night models only)")
    p.add_argument("--tuned-params", default=None,
                   help="Optional path to tuned_params_<pollutant>.yaml")
    p.add_argument("--dry-run", action="store_true", default=False,
                   help="Inspect split counts and schema without training")
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> None:
    args = parse_args(argv)
    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    ensure_directories(seed_reference_data=False)

    matrix_path = resolve_matrix_path(args.pollutant, args.matrix)
    providers = [x.strip() for x in args.providers.split(",") if x.strip()]
    feature_sets = [x.strip() for x in args.feature_sets.split(",") if x.strip()]
    model_keys = [x.strip().lower() for x in args.models.split(",") if x.strip()]

    run_day_night_benchmark(
        matrix_path=matrix_path,
        pollutant=args.pollutant,
        providers=providers,
        feature_sets=feature_sets,
        model_keys=model_keys,
        split_date=args.split_date,
        tz=args.tz,
        day_start_hour=args.day_start_hour,
        day_end_hour=args.day_end_hour,
        cv=args.cv,
        per_model_checkpoint=args.checkpoint,
        cleanup_fold_ckpts=args.cleanup_fold_ckpts,
        include_topo_baseline=args.include_topo_baseline,
        skip_single_24h=args.skip_single_24h,
        tuned_params_path=Path(args.tuned_params) if args.tuned_params else None,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    main()
