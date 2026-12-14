"""
Conformalized Quantile Regression (CQR) Calibration Script for Colab / Google Drive.

Computes exact finite-sample CQR margin offsets `(c_low, c_high)` from saved
`oof_preds.parquet` (and evaluates coverage/width/pinball before & after on `oot_preds.parquet`)
for `ir_pinball`, `st_sat_gnn`, and the blended multi-model `ensemble`.

Zero retraining required! Runs standalone inside `dust-prediction-satelite` on Colab
and outputs a clean `cqr_margins_<pollutant>.yaml` ready to paste into
`dust-from-satellite-image-inference/configs/models.yaml` (or update `--models-yaml` directly).

Colab Usage Example:
  from google.colab import drive
  drive.mount('/content/drive')

  !python scripts/calibrate_cqr.py \
      --dir-output /content/drive/MyDrive/dust_project/outputs_v3 \
      --pollutant pm25 \
      --target-coverage 0.80
"""

from __future__ import annotations

import argparse
import copy
import math
import sys
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import numpy as np
import pandas as pd
import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config.paths import get_models_dir, get_pollutant_dir


DEFAULT_MODELS_CFG: Dict[str, Any] = {
    "pollutant": "pm25",
    "provider": "Air4Thai",
    "feature_set": "full_ecmwf",
    "resolution": "2km",
    "models": [
        {
            "name": "ir_pinball",
            "suite_subdir": "dl_v2",
            "pipeline_key": "ir_pinball",
            "routing": "day_night",
            "has_quantiles": True,
            "weight": 0.30,
            "enabled": True,
        },
        {
            "name": "ir_hybrid",
            "suite_subdir": "dl_v2",
            "pipeline_key": "ir_hybrid",
            "routing": "day_night",
            "has_quantiles": False,
            "weight": 0.25,
            "enabled": True,
        },
        {
            "name": "temporal_ir_net",
            "suite_subdir": "day_night_dl",
            "pipeline_key": "temporal_ir_net",
            "routing": "day_night",
            "has_quantiles": False,
            "weight": 0.15,
            "enabled": True,
        },
        {
            "name": "st_sat_gnn",
            "suite_subdir": "dl_v2",
            "pipeline_key": "st_sat_gnn",
            "routing": "day_night",
            "has_quantiles": True,
            "weight": 0.30,
            "enabled": True,
        },
    ],
    "ensemble": {
        "quantile_method": "center_shifted",
        "clip_min": 0.0,
        "clip_max": 1000.0,
    },
}


def _finite_sample_quantile(scores: np.ndarray, level: float) -> float:
    """Computes conformal quantile at `ceil((n + 1) * level) / n` (clamped to max score)."""
    vals = np.sort(np.asarray(scores, dtype=np.float64))
    n = len(vals)
    if n == 0:
        return 0.0
    rank = min(n, max(1, int(math.ceil((n + 1) * level))))
    return float(vals[rank - 1])


def fit_cqr_margins(
    y_true: np.ndarray,
    p10: np.ndarray,
    p90: np.ndarray,
    target_coverage: float = 0.80,
    mode: str = "asymmetric",
) -> Tuple[float, float]:
    """
    Fits CQR adjustment margins `(c_low, c_high)` so `[max(0, p10 - c_low), p90 + c_high]`
    targets empirical coverage `target_coverage`.
    """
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
        c = _finite_sample_quantile(scores, 1.0 - alpha)
        return round(c, 4), round(c, 4)

    # Asymmetric CQR: calibrate lower tail (alpha/2) & upper tail (alpha/2) independently
    half_alpha = alpha / 2.0
    c_low = _finite_sample_quantile(q_lo - yt, 1.0 - half_alpha)
    c_high = _finite_sample_quantile(yt - q_hi, 1.0 - half_alpha)
    return round(c_low, 4), round(c_high, 4)


def apply_cqr_margins(
    preds: Dict[str, np.ndarray],
    c_low: float = 0.0,
    c_high: float = 0.0,
    clip_min: float = 0.0,
    clip_max: float = 1000.0,
) -> Dict[str, np.ndarray]:
    """
    Standalone NumPy parity helper matching runtime `apply_cqr_to_preds`.
    Applies symmetric or asymmetric CQR offsets `(c_low, c_high)` while enforcing strict non-crossing.
    """
    out: Dict[str, np.ndarray] = {k: np.asarray(v, dtype=np.float32).copy() for k, v in preds.items()}
    if "p50" in out:
        out["p50"] = np.clip(out["p50"], clip_min, clip_max).astype(np.float32)

    if "p10" in out:
        p10_adj = np.clip(out["p10"] - float(c_low), clip_min, clip_max)
        if "p50" in out:
            p10_adj = np.minimum(p10_adj, out["p50"])
        out["p10"] = p10_adj.astype(np.float32)

    if "p90" in out:
        p90_adj = np.clip(out["p90"] + float(c_high), clip_min, clip_max)
        if "p50" in out:
            p90_adj = np.maximum(p90_adj, out["p50"])
        elif "p10" in out:
            p90_adj = np.maximum(p90_adj, out["p10"])
        out["p90"] = p90_adj.astype(np.float32)

    return out


def blend_center_shifted_quantiles(
    per_model_preds: Dict[str, Dict[str, np.ndarray]],
    model_specs: Dict[str, Dict[str, Any]],
    quantile_method: str = "center_shifted",
    clip_min: float = 0.0,
    clip_max: float = 1000.0,
) -> Dict[str, np.ndarray]:
    """
    Standalone NumPy parity helper matching runtime `blend_predictions` (`center_shifted` mode).
    Blends P50 across all models and computes calibrated quantile bounds across quantile models.
    """
    active = {k: v for k, v in per_model_preds.items() if "p50" in v}
    if not active:
        raise ValueError("No valid model predictions available to blend")

    raw_w = {k: float(model_specs.get(k, {}).get("weight", 1.0)) for k in active}
    w_sum = sum(max(w, 0.0) for w in raw_w.values()) or float(len(active))
    norm_w = {k: max(raw_w[k], 0.0) / w_sum for k in active}

    p50_blend = np.zeros_like(next(iter(active.values()))["p50"], dtype=np.float64)
    for k, preds in active.items():
        p50_blend += norm_w[k] * np.asarray(preds["p50"], dtype=np.float64)
    p50_blend = np.clip(p50_blend, clip_min, clip_max)

    q_models = {k: v for k, v in active.items() if "p10" in v and "p90" in v}
    if not q_models:
        return {"p50": p50_blend.astype(np.float32)}

    qw_sum = sum(norm_w[k] for k in q_models) or float(len(q_models))
    q_norm_w = {k: norm_w[k] / qw_sum for k in q_models}

    if quantile_method == "center_shifted":
        low_offset = np.zeros_like(p50_blend)
        high_offset = np.zeros_like(p50_blend)
        for k, preds in q_models.items():
            p50_k = np.asarray(preds["p50"], dtype=np.float64)
            p10_k = np.asarray(preds["p10"], dtype=np.float64)
            p90_k = np.asarray(preds["p90"], dtype=np.float64)
            low_offset += q_norm_w[k] * np.maximum(p50_k - p10_k, 0.0)
            high_offset += q_norm_w[k] * np.maximum(p90_k - p50_k, 0.0)
        p10_blend = np.clip(p50_blend - low_offset, clip_min, p50_blend)
        p90_blend = np.clip(p50_blend + high_offset, p50_blend, clip_max)
    else:
        p10_blend = np.zeros_like(p50_blend)
        p90_blend = np.zeros_like(p50_blend)
        for k, preds in q_models.items():
            p10_blend += q_norm_w[k] * np.asarray(preds["p10"], dtype=np.float64)
            p90_blend += q_norm_w[k] * np.asarray(preds["p90"], dtype=np.float64)
        p10_blend = np.clip(p10_blend, clip_min, p50_blend)
        p90_blend = np.clip(p90_blend, p50_blend, clip_max)

    return {
        "p50": p50_blend.astype(np.float32),
        "p10": p10_blend.astype(np.float32),
        "p90": p90_blend.astype(np.float32),
    }


def evaluate_interval_metrics(
    y_true: np.ndarray,
    p10: np.ndarray,
    p50: np.ndarray,
    p90: np.ndarray,
) -> Dict[str, float]:
    yt = np.asarray(y_true, dtype=np.float64)
    lo = np.asarray(p10, dtype=np.float64)
    mid = np.asarray(p50, dtype=np.float64)
    hi = np.asarray(p90, dtype=np.float64)
    valid = np.isfinite(yt) & np.isfinite(lo) & np.isfinite(mid) & np.isfinite(hi)
    yt, lo, mid, hi = yt[valid], lo[valid], mid[valid], hi[valid]
    if len(yt) == 0:
        return {"n": 0, "coverage_pct": 0.0, "mean_width": 0.0, "pinball": 0.0}

    cov = float(np.mean((yt >= lo) & (yt <= hi)) * 100.0)
    width = float(np.mean(np.maximum(hi - lo, 0.0)))
    pb_losses = []
    for q_val, q_pred in ((0.10, lo), (0.50, mid), (0.90, hi)):
        diff = yt - q_pred
        pb_losses.append(np.maximum(q_val * diff, (q_val - 1.0) * diff))
    pinball = float(np.mean(pb_losses))
    return {
        "n": int(len(yt)),
        "coverage_pct": round(cov, 2),
        "mean_width": round(width, 3),
        "pinball": round(pinball, 4),
    }


def _find_regime_exp_dir(
    drive_models_dir: Path,
    suite_subdir: str,
    pipeline_key: str,
    regime: str,
    feature_set: str = "full_ecmwf",
    provider: str = "Air4Thai",
    resolution: str = "2km",
    pollutant: str = "pm25",
) -> Optional[Path]:
    pipe_dir = Path(drive_models_dir) / suite_subdir / pipeline_key
    if not pipe_dir.exists():
        return None
    target = f"exp_{resolution}_{feature_set}_{provider}_{regime}_{pollutant}".lower()
    for d in sorted(pipe_dir.iterdir()):
        if d.is_dir() and d.name.lower() == target:
            return d
    for d in sorted(pipe_dir.iterdir()):
        name = d.name.lower()
        if (
            d.is_dir()
            and f"_{feature_set.lower()}_" in name
            and f"_{resolution.lower()}_" in name
            and f"_{regime.lower()}_" in name
            and name.endswith(f"_{pollutant.lower()}")
        ):
            return d
    return None


def _load_preds_frame(parquet_path: Path) -> pd.DataFrame:
    df = pd.read_parquet(parquet_path).copy()
    ts_col = "timestamp_utc" if "timestamp_utc" in df.columns else ("timestamp" if "timestamp" in df.columns else None)
    if ts_col is None or "station_code" not in df.columns:
        raise ValueError(f"Expected station_code + timestamp columns in {parquet_path}")
    df["_ts_key"] = pd.to_datetime(df[ts_col], utc=True)
    df["_sid_key"] = df["station_code"].astype(str)
    if "pred_p50" not in df.columns and "y_pred" in df.columns:
        df["pred_p50"] = df["y_pred"]
    return df.drop_duplicates(subset=["_sid_key", "_ts_key"]).sort_values(["_ts_key", "_sid_key"]).reset_index(drop=True)


def _align_regime_models(
    frames: Dict[str, pd.DataFrame],
) -> Tuple[np.ndarray, np.ndarray, Dict[str, Dict[str, np.ndarray]]]:
    """Inner-joins model prediction frames on `(station_code, timestamp)` cleanly."""
    names = list(frames.keys())
    base = frames[names[0]][["_sid_key", "_ts_key", "y_true"]].copy()
    for name in names:
        sub = frames[name]
        keep = ["_sid_key", "_ts_key", "pred_p50"]
        if "pred_p10" in sub.columns and "pred_p90" in sub.columns:
            keep.extend(["pred_p10", "pred_p90"])
        ren = {c: f"{name}__{c}" for c in keep if c not in ("_sid_key", "_ts_key")}
        base = base.merge(sub[keep].rename(columns=ren), on=["_sid_key", "_ts_key"], how="inner")

    base = base.sort_values(["_ts_key", "_sid_key"]).reset_index(drop=True)
    y_true = base["y_true"].to_numpy(dtype=np.float32)
    ts_vals = base["_ts_key"].to_numpy()
    per_model: Dict[str, Dict[str, np.ndarray]] = {}
    for name in names:
        d: Dict[str, np.ndarray] = {"p50": base[f"{name}__pred_p50"].to_numpy(dtype=np.float32)}
        if f"{name}__pred_p10" in base.columns and f"{name}__pred_p90" in base.columns:
            d["p10"] = base[f"{name}__pred_p10"].to_numpy(dtype=np.float32)
            d["p90"] = base[f"{name}__pred_p90"].to_numpy(dtype=np.float32)
        per_model[name] = d
    return ts_vals, y_true, per_model


def run_calibration(
    drive_models_dir: Path,
    models_yaml_path: Optional[Path] = None,
    pollutant: Optional[str] = None,
    target_coverage: float = 0.80,
    mode: str = "asymmetric",
    cal_source: str = "oof",
    oot_cal_frac: float = 0.30,
    out_yaml_path: Optional[Path] = None,
    write_config: bool = False,
) -> Dict[str, Any]:
    if models_yaml_path is not None and Path(models_yaml_path).exists():
        with open(models_yaml_path, "r", encoding="utf-8") as f:
            m_cfg = yaml.safe_load(f) or {}
    else:
        m_cfg = copy.deepcopy(DEFAULT_MODELS_CFG)

    ens_cfg = m_cfg.get("ensemble", {})
    q_method = str(ens_cfg.get("quantile_method", "center_shifted"))
    clip_min = float(ens_cfg.get("clip_min", 0.0))
    clip_max = float(ens_cfg.get("clip_max", 1000.0))

    models_list = [m for m in m_cfg.get("models", []) if m.get("enabled", True)]
    active_pollutant = str(pollutant or m_cfg.get("pollutant", "pm25"))
    feature_set = str(m_cfg.get("feature_set", "full_ecmwf"))
    provider = str(m_cfg.get("provider", "Air4Thai"))
    resolution = str(m_cfg.get("resolution", "2km"))

    model_cqr_results: Dict[str, Dict[str, Dict[str, float]]] = {}
    ens_cqr_results: Dict[str, Dict[str, float]] = {}

    for regime in ("day", "night"):
        oof_frames: Dict[str, pd.DataFrame] = {}
        oot_frames: Dict[str, pd.DataFrame] = {}
        model_specs: Dict[str, Dict[str, Any]] = {}

        for m in models_list:
            name = m["name"]
            exp_dir = _find_regime_exp_dir(
                drive_models_dir,
                suite_subdir=m["suite_subdir"],
                pipeline_key=m["pipeline_key"],
                regime=regime if m.get("routing", "day_night") == "day_night" else "single24h",
                feature_set=feature_set,
                provider=provider,
                resolution=resolution,
                pollutant=active_pollutant,
            )
            if exp_dir is None:
                print(f"[WARN] Missing dir for {name} ({regime}) under {drive_models_dir}; skipping.")
                continue
            oof_p = exp_dir / "oof_preds.parquet"
            oot_p = exp_dir / "oot_preds.parquet"
            if oof_p.exists():
                oof_frames[name] = _load_preds_frame(oof_p)
            if oot_p.exists():
                oot_frames[name] = _load_preds_frame(oot_p)
            model_specs[name] = m

        if not oof_frames and not oot_frames:
            continue

        print(f"\n=== Regime: {regime.upper()} (mode={mode}, target={target_coverage*100:.0f}%) ===")

        cal_frames = oof_frames if (cal_source == "oof" and oof_frames) else oot_frames
        eval_frames = oot_frames if oot_frames else oof_frames

        _, y_cal, cal_preds = _align_regime_models(cal_frames)
        _, y_ev, ev_preds = _align_regime_models(eval_frames)

        if cal_source == "oot_head" and cal_frames is eval_frames:
            n_cut = max(100, int(len(y_cal) * oot_cal_frac))
            y_cal_slice = y_cal[:n_cut]
            cal_preds_slice = {k: {qk: qv[:n_cut] for qk, qv in vd.items()} for k, vd in cal_preds.items()}
            y_ev_slice = y_ev[n_cut:]
            ev_preds_slice = {k: {qk: qv[n_cut:] for qk, qv in vd.items()} for k, vd in ev_preds.items()}
        else:
            y_cal_slice, cal_preds_slice = y_cal, cal_preds
            y_ev_slice, ev_preds_slice = y_ev, ev_preds

        cal_preds_adjusted: Dict[str, Dict[str, np.ndarray]] = {}
        ev_preds_adjusted: Dict[str, Dict[str, np.ndarray]] = {}
        for m_name, cp in cal_preds_slice.items():
            ep = ev_preds_slice[m_name]
            if "p10" in cp and "p90" in cp:
                c_lo, c_hi = fit_cqr_margins(y_cal_slice, cp["p10"], cp["p90"], target_coverage, mode)
                model_cqr_results.setdefault(m_name, {})[regime] = {"c_low": c_lo, "c_high": c_hi}

                raw_m = evaluate_interval_metrics(y_ev_slice, ep["p10"], ep["p50"], ep["p90"])
                ep_cal = apply_cqr_margins(ep, c_low=c_lo, c_high=c_hi, clip_min=clip_min, clip_max=clip_max)
                cal_m = evaluate_interval_metrics(y_ev_slice, ep_cal["p10"], ep_cal["p50"], ep_cal["p90"])
                print(
                    f"  {m_name:16s} | c_low={c_lo:+7.3f}, c_high={c_hi:+7.3f} | "
                    f"Eval Cov: {raw_m['coverage_pct']:5.2f}% -> {cal_m['coverage_pct']:5.2f}% | "
                    f"Width: {raw_m['mean_width']:6.2f} -> {cal_m['mean_width']:6.2f}"
                )
                cal_preds_adjusted[m_name] = apply_cqr_margins(cp, c_low=c_lo, c_high=c_hi, clip_min=clip_min, clip_max=clip_max)
                ev_preds_adjusted[m_name] = ep_cal
            else:
                cal_preds_adjusted[m_name] = cp
                ev_preds_adjusted[m_name] = ep

        ens_cal = blend_center_shifted_quantiles(
            cal_preds_adjusted, model_specs, quantile_method=q_method, clip_min=clip_min, clip_max=clip_max
        )
        ens_ev_raw = blend_center_shifted_quantiles(
            ev_preds_adjusted, model_specs, quantile_method=q_method, clip_min=clip_min, clip_max=clip_max
        )
        if "p10" in ens_cal and "p90" in ens_cal:
            ec_lo, ec_hi = fit_cqr_margins(y_cal_slice, ens_cal["p10"], ens_cal["p90"], target_coverage, mode)
            ens_cqr_results[regime] = {"c_low": ec_lo, "c_high": ec_hi}

            raw_e = evaluate_interval_metrics(y_ev_slice, ens_ev_raw["p10"], ens_ev_raw["p50"], ens_ev_raw["p90"])
            ens_ev_cal = apply_cqr_margins(ens_ev_raw, c_low=ec_lo, c_high=ec_hi, clip_min=clip_min, clip_max=clip_max)
            cal_e = evaluate_interval_metrics(y_ev_slice, ens_ev_cal["p10"], ens_ev_cal["p50"], ens_ev_cal["p90"])
            print(
                f"  {'ensemble':16s} | c_low={ec_lo:+7.3f}, c_high={ec_hi:+7.3f} | "
                f"Eval Cov: {raw_e['coverage_pct']:5.2f}% -> {cal_e['coverage_pct']:5.2f}% | "
                f"Width: {raw_e['mean_width']:6.2f} -> {cal_e['mean_width']:6.2f}"
            )

    summary_payload: Dict[str, Any] = {
        "pollutant": active_pollutant,
        "target_coverage": float(target_coverage),
        "mode": mode,
        "cal_source": cal_source,
        "models": model_cqr_results,
        "ensemble": {
            "target_coverage": float(target_coverage),
            **ens_cqr_results,
        },
    }

    if out_yaml_path is not None and (model_cqr_results or ens_cqr_results):
        out_yaml_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_yaml_path, "w", encoding="utf-8") as f:
            yaml.safe_dump(summary_payload, f, sort_keys=False, allow_unicode=True)
        print(f"\nSaved calibrated CQR summary to {out_yaml_path}")

    if write_config and models_yaml_path is not None and (model_cqr_results or ens_cqr_results):
        for m in m_cfg.get("models", []):
            if m["name"] in model_cqr_results:
                m["cqr"] = model_cqr_results[m["name"]]
        if ens_cqr_results:
            m_cfg.setdefault("ensemble", {})["cqr"] = {
                "target_coverage": float(target_coverage),
                **ens_cqr_results,
            }
        models_yaml_path.parent.mkdir(parents=True, exist_ok=True)
        with open(models_yaml_path, "w", encoding="utf-8") as f:
            yaml.safe_dump(m_cfg, f, sort_keys=False, allow_unicode=True)
        print(f"Updated {models_yaml_path} with calibrated CQR margins.")

    return {"models": model_cqr_results, "ensemble": ens_cqr_results}


def _resolve_drive_models_dir(
    drive_models_dir: Optional[Path],
    dir_output: Optional[Path],
    pollutant: str,
) -> Path:
    if drive_models_dir is not None:
        return Path(drive_models_dir)
    if dir_output is not None:
        return Path(dir_output) / pollutant.lower() / "models"
    return get_models_dir(pollutant)


def main() -> None:
    parser = argparse.ArgumentParser(description="Calibrate Conformal Quantile (CQR) margins from Colab OOF/OOT parquets")
    parser.add_argument("--dir-output", type=Path, default=None, help="Root output directory on Drive (e.g. .../outputs_v3)")
    parser.add_argument("--drive-models-dir", type=Path, default=None, help="Explicit path to .../outputs_v3/<pollutant>/models")
    parser.add_argument("--pollutant", default="pm25", choices=["pm25", "pm10"])
    parser.add_argument("--models-yaml", type=Path, default=None, help="Optional path to inference configs/models.yaml")
    parser.add_argument("--out-yaml", type=Path, default=None, help="Where to save calibrated CQR summary YAML")
    parser.add_argument("--target-coverage", type=float, default=0.80)
    parser.add_argument("--mode", choices=["asymmetric", "symmetric"], default="asymmetric")
    parser.add_argument("--cal-source", choices=["oof", "oot_head"], default="oof")
    parser.add_argument("--oot-cal-frac", type=float, default=0.30)
    parser.add_argument("--write-config", action="store_true", help="Also write calibrated CQR margins directly into --models-yaml")
    args = parser.parse_args()

    resolved_models_dir = _resolve_drive_models_dir(args.drive_models_dir, args.dir_output, args.pollutant)
    default_out_yaml = (
        (Path(args.dir_output) / args.pollutant / f"cqr_margins_{args.pollutant}.yaml")
        if args.dir_output is not None
        else (get_pollutant_dir(args.pollutant) / f"cqr_margins_{args.pollutant}.yaml")
    )
    out_yaml = args.out_yaml if args.out_yaml is not None else default_out_yaml

    out = run_calibration(
        drive_models_dir=resolved_models_dir,
        models_yaml_path=args.models_yaml,
        pollutant=args.pollutant,
        target_coverage=args.target_coverage,
        mode=args.mode,
        cal_source=args.cal_source,
        oot_cal_frac=args.oot_cal_frac,
        out_yaml_path=out_yaml,
        write_config=args.write_config,
    )
    print("\n--- CQR YAML Summary ---")
    print(yaml.safe_dump(out, sort_keys=False))


if __name__ == "__main__":
    main()
