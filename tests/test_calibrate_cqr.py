import sys
from pathlib import Path
import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.calibrate_cqr import (
    apply_cqr_margins,
    blend_center_shifted_quantiles,
    evaluate_interval_metrics,
    run_calibration,
)


def _make_df(n_rows: int, seed_offset: int) -> dict[str, pd.DataFrame]:
    r = np.random.default_rng(100 + seed_offset)
    ts = pd.date_range("2026-01-01", periods=n_rows, freq="h", tz="UTC")
    y_true = np.maximum(25.0 + r.normal(0.0, 6.0, n_rows), 1.0)
    return {
        "base": pd.DataFrame({
            "station_code": ["S1"] * n_rows,
            "timestamp": ts,
            "y_true": y_true.astype(np.float32),
        }),
        "noise_pin": r.normal(0.0, 4.0, n_rows),
        "noise_hyb": r.normal(0.0, 3.8, n_rows),
        "noise_tmp": r.normal(0.0, 4.1, n_rows),
        "noise_gnn": r.normal(0.0, 4.2, n_rows),
    }


def test_cqr_calibration_standalone_and_out_yaml(tmp_path: Path):
    n_cal, n_ev = 500, 500
    drive_dir = tmp_path / "outputs_v3" / "pm25" / "models"
    out_yaml = tmp_path / "outputs_v3" / "pm25" / "cqr_margins_pm25.yaml"
    optional_models_yaml = tmp_path / "models.yaml"
    optional_models_yaml.write_text(
        yaml.safe_dump(
            {
                "pollutant": "pm25",
                "provider": "Air4Thai",
                "feature_set": "full_ecmwf",
                "resolution": "2km",
                "models": [
                    {"name": "ir_pinball", "suite_subdir": "dl_v2", "pipeline_key": "ir_pinball", "routing": "day_night", "weight": 0.30, "enabled": True},
                    {"name": "ir_hybrid", "suite_subdir": "dl_v2", "pipeline_key": "ir_hybrid", "routing": "day_night", "weight": 0.25, "enabled": True},
                    {"name": "temporal_ir_net", "suite_subdir": "day_night_dl", "pipeline_key": "temporal_ir_net", "routing": "day_night", "weight": 0.15, "enabled": True},
                    {"name": "st_sat_gnn", "suite_subdir": "dl_v2", "pipeline_key": "st_sat_gnn", "routing": "day_night", "weight": 0.30, "enabled": True},
                ],
                "ensemble": {"quantile_method": "center_shifted", "clip_min": 0.0, "clip_max": 1000.0},
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )

    for regime in ("day", "night"):
        cal_raw = _make_df(n_cal, 1 if regime == "day" else 2)
        ev_raw = _make_df(n_ev, 3 if regime == "day" else 4)
        for name, suite, pk, is_q, n_key in (
            ("ir_pinball", "dl_v2", "ir_pinball", True, "noise_pin"),
            ("ir_hybrid", "dl_v2", "ir_hybrid", False, "noise_hyb"),
            ("temporal_ir_net", "day_night_dl", "temporal_ir_net", False, "noise_tmp"),
            ("st_sat_gnn", "dl_v2", "st_sat_gnn", True, "noise_gnn"),
        ):
            exp = drive_dir / suite / pk / f"exp_2km_full_ecmwf_Air4Thai_{regime}_pm25"
            exp.mkdir(parents=True, exist_ok=True)
            for split_name, raw_bundle in (("oof_preds.parquet", cal_raw), ("oot_preds.parquet", ev_raw)):
                df = raw_bundle["base"].copy()
                p50 = np.maximum(df["y_true"].to_numpy() + raw_bundle[n_key], 0.5)
                df["y_pred"] = p50.astype(np.float32)
                if is_q:
                    df["pred_p50"] = p50.astype(np.float32)
                    # Narrow interval (~4.0 width -> < 50% raw coverage for sigma=6)
                    df["pred_p10"] = np.maximum(p50 - 2.0, 0.0).astype(np.float32)
                    df["pred_p90"] = (p50 + 2.0).astype(np.float32)
                df.to_parquet(exp / split_name, index=False)

    # 1. Run with built-in DEFAULT_MODELS_CFG (no models_yaml_path needed) -> writes out_yaml
    res_builtin = run_calibration(
        drive_models_dir=drive_dir,
        models_yaml_path=None,
        pollutant="pm25",
        target_coverage=0.80,
        mode="asymmetric",
        cal_source="oof",
        out_yaml_path=out_yaml,
    )
    assert out_yaml.exists()
    saved_summary = yaml.safe_load(out_yaml.read_text(encoding="utf-8"))
    assert "ir_pinball" in saved_summary["models"] and "st_sat_gnn" in saved_summary["models"]
    assert "day" in saved_summary["ensemble"] and "night" in saved_summary["ensemble"]

    # 2. Verify empirical coverage rises from <65% into ~80% range without quantile crossing
    gnn_ev = pd.read_parquet(drive_dir / "dl_v2/st_sat_gnn/exp_2km_full_ecmwf_Air4Thai_day_pm25/oot_preds.parquet")
    raw_cov = evaluate_interval_metrics(gnn_ev["y_true"], gnn_ev["pred_p10"], gnn_ev["pred_p50"], gnn_ev["pred_p90"])
    c_gnn = res_builtin["models"]["st_sat_gnn"]["day"]
    cal_gnn = apply_cqr_margins(
        {"p10": gnn_ev["pred_p10"].to_numpy(), "p50": gnn_ev["pred_p50"].to_numpy(), "p90": gnn_ev["pred_p90"].to_numpy()},
        c_low=c_gnn["c_low"], c_high=c_gnn["c_high"],
    )
    assert np.all(cal_gnn["p10"] <= cal_gnn["p50"]) and np.all(cal_gnn["p50"] <= cal_gnn["p90"])
    cal_cov = evaluate_interval_metrics(gnn_ev["y_true"], cal_gnn["p10"], cal_gnn["p50"], cal_gnn["p90"])
    assert raw_cov["coverage_pct"] < 65.0
    assert 75.0 <= cal_cov["coverage_pct"] <= 88.0

    # Verify 4-model ensemble blend also achieves calibrated coverage (~84.6%)
    pin_ev = pd.read_parquet(drive_dir / "dl_v2/ir_pinball/exp_2km_full_ecmwf_Air4Thai_day_pm25/oot_preds.parquet")
    hyb_ev = pd.read_parquet(drive_dir / "dl_v2/ir_hybrid/exp_2km_full_ecmwf_Air4Thai_day_pm25/oot_preds.parquet")
    tmp_ev = pd.read_parquet(drive_dir / "day_night_dl/temporal_ir_net/exp_2km_full_ecmwf_Air4Thai_day_pm25/oot_preds.parquet")
    c_pin = res_builtin["models"]["ir_pinball"]["day"]
    cal_pin = apply_cqr_margins(
        {"p10": pin_ev["pred_p10"].to_numpy(), "p50": pin_ev["pred_p50"].to_numpy(), "p90": pin_ev["pred_p90"].to_numpy()},
        c_low=c_pin["c_low"], c_high=c_pin["c_high"],
    )
    ens_raw = blend_center_shifted_quantiles(
        {
            "ir_pinball": cal_pin,
            "ir_hybrid": {"p50": hyb_ev["y_pred"].to_numpy()},
            "temporal_ir_net": {"p50": tmp_ev["y_pred"].to_numpy()},
            "st_sat_gnn": cal_gnn,
        },
        {
            "ir_pinball": {"weight": 0.30},
            "ir_hybrid": {"weight": 0.25},
            "temporal_ir_net": {"weight": 0.15},
            "st_sat_gnn": {"weight": 0.30},
        },
    )
    c_ens = res_builtin["ensemble"]["day"]
    ens_cal = apply_cqr_margins(ens_raw, c_low=c_ens["c_low"], c_high=c_ens["c_high"])
    ens_cov = evaluate_interval_metrics(gnn_ev["y_true"], ens_cal["p10"], ens_cal["p50"], ens_cal["p90"])
    assert 75.0 <= ens_cov["coverage_pct"] <= 88.0

    # 3. Run with --write-config on explicit models.yaml
    run_calibration(
        drive_models_dir=drive_dir,
        models_yaml_path=optional_models_yaml,
        pollutant="pm25",
        target_coverage=0.80,
        write_config=True,
    )
    updated_cfg = yaml.safe_load(optional_models_yaml.read_text(encoding="utf-8"))
    assert "cqr" in updated_cfg["models"][0] and "cqr" in updated_cfg["ensemble"]
