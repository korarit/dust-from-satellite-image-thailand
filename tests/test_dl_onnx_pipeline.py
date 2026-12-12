"""
End-to-End Tests for DL v1 & DL v2 ONNX Export (`scripts/create_dl_onnx.py`)
and CPU-Only Resource Benchmarking (`scripts/benchmark_dl_onnx.py`).

Creates realistic fold_*.pt checkpoints for ALL v1 (01..04) and v2 (01b, 01c, 05, 06, 08)
architectures plus a mock 07 lag_gbdt joblib (verifying graceful skip) and a deterministic
unified_pm25_matrix.parquet under temporary --dir-data and --dir-output paths.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import joblib
import numpy as np
import pandas as pd
import torch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.benchmark_dl_onnx import main as benchmark_onnx_main
from scripts.create_dl_onnx import main as create_onnx_main
from src.models.dl.common import (
    DEFAULT_QUANTILES,
    FoldFeatureScaler,
    compute_ple_bin_edges,
    count_parameters,
    split_feature_roles,
)
from src.models.dl.spatiotemporal_gnn import SpatioTemporalSatGNN
from src.models.dl.trainer import FEATURE_SET_MAP, build_dl_model, get_arch_model_kwargs


def _build_deterministic_matrix(n_stations: int = 4) -> pd.DataFrame:
    rows = []
    utc_hours = [0, 3, 6, 9, 12, 15, 18, 21]
    dates = ["2025-12-27", "2025-12-28", "2025-12-29", "2025-12-30", "2025-12-31", "2026-01-01", "2026-01-02"]
    for stn_i in range(n_stations):
        elev = 50.0 + stn_i * 80.0
        coast = 20.0 + stn_i * 30.0
        for d_idx, date_str in enumerate(dates):
            for h_idx, h in enumerate(utc_hours):
                ts = pd.Timestamp(f"{date_str} {h:02d}:00:00", tz="UTC")
                is_day = h in (0, 3, 6, 9)
                bt13 = (301.0 if is_day else 291.0) - stn_i * 0.4 + h_idx * 0.2 + d_idx * 0.1
                btd15_13 = -1.2 + 0.2 * ((stn_i + h_idx) % 4)
                bt15 = bt13 + btd15_13
                bt07 = bt13 + (4.0 if is_day else 0.8)
                bt10 = bt13 - 20.0
                bt11 = bt13 - 1.0
                rows.append({
                    "grid_id": f"G{stn_i}",
                    "station_code": f"STN_{stn_i}",
                    "provider": "Air4Thai",
                    "timestamp": ts,
                    "lat": 14.0 + stn_i * 0.5,
                    "lon": 100.0 + stn_i * 0.3,
                    "utm_x": 600000.0 + stn_i * 10000.0,
                    "utm_y": 1550000.0 + stn_i * 50000.0,
                    "bt_b07": np.float32(bt07),
                    "bt_b08": np.float32(bt10 - 5.0),
                    "bt_b09": np.float32(bt10 - 2.0),
                    "bt_b10": np.float32(bt10),
                    "bt_b11": np.float32(bt11),
                    "bt_b12": np.float32(bt11 - 3.0),
                    "bt_b13": np.float32(bt13),
                    "bt_b14": np.float32(bt13 - 0.5),
                    "bt_b15": np.float32(bt15),
                    "bt_b16": np.float32(bt15 - 6.0),
                    "btd_15_13": np.float32(btd15_13),
                    "btd_14_11": np.float32(0.5),
                    "btd_13_07": np.float32(bt13 - bt07),
                    "btd_13_10": np.float32(bt13 - bt10),
                    "btd_13_11": np.float32(bt13 - bt11),
                    "btd_10_08": np.float32(5.0),
                    "dust_rgb_red": np.float32(btd15_13),
                    "b13_mean_3x3": np.float32(bt13),
                    "b13_std_3x3": np.float32(0.4),
                    "b13_min_3x3": np.float32(bt13 - 0.6),
                    "b13_max_3x3": np.float32(bt13 + 0.6),
                    "b15_mean_3x3": np.float32(bt15),
                    "b15_std_3x3": np.float32(0.4),
                    "btd_15_13_mean_3x3": np.float32(btd15_13),
                    "btd_15_13_std_3x3": np.float32(0.2),
                    "b13_mean_rad3": np.float32(bt13),
                    "b13_std_rad3": np.float32(0.5),
                    "btd_15_13_mean_rad3": np.float32(btd15_13),
                    "btd_15_13_std_rad3": np.float32(0.2),
                    "delta_bt13_10m": np.float32(0.1),
                    "delta_bt13_30m": np.float32(0.2),
                    "delta_btd15_13_10m": np.float32(0.01),
                    "delta_btd15_13_30m": np.float32(0.02),
                    "delta_bt13_rate_per_hour": np.float32(0.3 if is_day else -0.4),
                    "delta_btd15_13_rate_per_hour": np.float32(0.04),
                    "elevation_m": np.float32(elev),
                    "tpi_index": np.float32(-5.0 + stn_i * 4.0),
                    "slope_deg": np.float32(1.0 + stn_i * 0.5),
                    "aspect_sin": np.float32(0.1),
                    "aspect_cos": np.float32(0.9),
                    "elevation_std": np.float32(8.0),
                    "relief_m": np.float32(25.0),
                    "dist_coast_km": np.float32(coast),
                    "solar_zenith_deg": np.float32(30.0 if is_day else 130.0),
                    "solar_azimuth_deg": np.float32(150.0),
                    "is_daytime": np.int32(1 if is_day else 0),
                    "cloud_occluded_flag": np.int32(0),
                    "spatial_fallback_flag": np.int32(0),
                    "observed_pm25": np.float32(22.0 + 4.0 * stn_i + (0.0 if is_day else 6.0)),
                })
    return pd.DataFrame(rows)


def _save_mock_dl_run(
    exp_dir: Path,
    arch_key: str,
    loss_name: str,
    df: pd.DataFrame,
    feature_cols: List[str],
    regime: str = "single24h",
    seq_len: int = 5,
    n_folds: int = 2,
) -> None:
    exp_dir.mkdir(parents=True, exist_ok=True)
    roles = split_feature_roles(feature_cols)

    for fold_idx in range(n_folds):
        torch.manual_seed(100 + fold_idx)
        if arch_key == "tabm":
            cont_cols = roles["continuous_cols"]
            x_cont_np = df[cont_cols].to_numpy(dtype=np.float32)
            cont_scaler = FoldFeatureScaler.fit(x_cont_np, cont_cols)
            x_scaled = cont_scaler.transform(x_cont_np)
            ple_edges = compute_ple_bin_edges(x_scaled, n_bins=8)
            model_kwargs = get_arch_model_kwargs(
                arch_key="tabm",
                roles=roles,
                loss_name=loss_name,
                seq_len=1,
                size_preset="compact",
                ple_bin_edges=ple_edges,
                quantiles=DEFAULT_QUANTILES,
            )
            model = build_dl_model("tabm", model_kwargs)
            scaler_state: Dict[str, Any] = {"cont_scaler": cont_scaler.state_dict()}
            input_mode = "tabular"
        elif arch_key == "st_sat_gnn":
            dyn_cols = roles["dynamic_cols"]
            stat_cols = roles["static_cols"]
            dyn_scaler = FoldFeatureScaler.fit(df[dyn_cols].to_numpy(dtype=np.float32), dyn_cols)
            stat_scaler = FoldFeatureScaler.fit(df[stat_cols].to_numpy(dtype=np.float32), stat_cols) if stat_cols else None
            model_kwargs = {
                "n_dyn_features": len(dyn_cols),
                "n_stat_features": len(stat_cols),
                "n_nbr_lags": 2,
                "d_model": 48,
                "dilations": [1, 2],
                "kernel_size": 3,
                "n_heads": 4,
                "dropout": 0.15,
                "channel_dropout": 0.05,
                "plr_frequencies": 4,
                "plr_dim": 8,
                "static_hidden": 48,
                "head_mode": "quantile" if loss_name == "pinball" else "point",
                "quantiles": list(DEFAULT_QUANTILES),
            }
            model = SpatioTemporalSatGNN(**model_kwargs)
            scaler_state = {
                "dyn_scaler": dyn_scaler.state_dict(),
                "stat_scaler": stat_scaler.state_dict() if stat_scaler else None,
            }
            input_mode = "spatiotemporal_graph"
        else:
            dyn_cols = roles["dynamic_cols"]
            stat_cols = roles["static_cols"]
            dyn_scaler = FoldFeatureScaler.fit(df[dyn_cols].to_numpy(dtype=np.float32), dyn_cols)
            stat_scaler = FoldFeatureScaler.fit(df[stat_cols].to_numpy(dtype=np.float32), stat_cols) if stat_cols else None
            model_kwargs = get_arch_model_kwargs(
                arch_key=arch_key,
                roles=roles,
                loss_name=loss_name,
                seq_len=seq_len,
                size_preset="compact",
                quantiles=DEFAULT_QUANTILES,
            )
            model = build_dl_model(arch_key, model_kwargs)
            scaler_state = {
                "dyn_scaler": dyn_scaler.state_dict(),
                "stat_scaler": stat_scaler.state_dict() if stat_scaler else None,
            }
            input_mode = "sequence"

        ckpt = {
            "arch_key": arch_key,
            "regime": regime,
            "fold": fold_idx,
            "input_mode": input_mode,
            "loss_name": loss_name,
            "quantiles": list(DEFAULT_QUANTILES),
            "seq_len": 1 if input_mode == "tabular" else seq_len,
            "cadence_hours": 3.0,
            "feature_cols": list(feature_cols),
            "roles": roles,
            "model_kwargs": model_kwargs,
            "model_state_dict": model.state_dict(),
            "scalers": scaler_state,
            "n_params": count_parameters(model),
            "best_val_mae": 5.0,
            "best_epoch": 1,
            "fit_seconds": 1.0,
            "val_preds": [20.0],
            "oot_preds": [20.0],
        }
        torch.save(ckpt, exp_dir / f"fold_{fold_idx}.pt")

    if arch_key != "st_sat_gnn":
        with open(exp_dir / "regime_manifest.json", "w", encoding="utf-8") as f:
            json.dump({
                "arch_key": arch_key,
                "regime": regime,
                "pollutant": "pm25",
                "input_mode": input_mode,
                "loss_name": loss_name,
                "quantiles": list(DEFAULT_QUANTILES),
                "seq_len": 1 if input_mode == "tabular" else seq_len,
                "cadence_hours": 3.0,
                "feature_cols": list(feature_cols),
                "n_folds": n_folds,
            }, f, indent=2)


def test_create_and_benchmark_onnx_all_dl_v1_and_v2(tmp_path: Path):
    data_dir = tmp_path / "data"
    out_dir = tmp_path / "outputs"
    (data_dir / "features").mkdir(parents=True, exist_ok=True)

    df = _build_deterministic_matrix(n_stations=4)
    matrix_path = data_dir / "features" / "unified_pm25_matrix.parquet"
    df.to_parquet(matrix_path, index=False)

    feature_cols = [c for c in FEATURE_SET_MAP["pure_satellite"] if c in df.columns]
    models_root = out_dir / "pm25" / "models"
    reports_root = out_dir / "pm25" / "reports"

    # DL v1 (all 4 architectures)
    v1_specs = [
        ("temporal_ir_net", "temporal_ir_net", "tweedie", "day"),
        ("tabm", "tabm", "tweedie", "single24h"),
        ("itransformer", "itransformer", "tweedie", "night"),
        ("tft_lite", "tft_lite", "pinball", "single24h"),
    ]
    for pipe_key, arch_key, loss_name, regime in v1_specs:
        exp_dir = models_root / "day_night_dl" / pipe_key / f"exp_2km_pure_satellite_air4thai_{regime}_pm25"
        _save_mock_dl_run(exp_dir, arch_key, loss_name, df, feature_cols, regime=regime, seq_len=5, n_folds=2)

    # DL v2 (all 5 DL architectures + lag_gbdt skip verification)
    v2_specs = [
        ("ir_pinball", "temporal_ir_net", "pinball", "single24h"),
        ("ir_hybrid", "temporal_ir_net", "hybrid", "single24h"),
        ("vsn_tcn_patch", "vsn_tcn_patch", "pinball", "single24h"),
        ("ssm_gru_vsn", "ssm_gru_vsn", "pinball", "single24h"),
        ("st_sat_gnn", "st_sat_gnn", "pinball", "single24h"),
    ]
    for pipe_key, arch_key, loss_name, regime in v2_specs:
        exp_dir = models_root / "dl_v2" / pipe_key / f"exp_2km_pure_satellite_air4thai_{regime}_pm25"
        _save_mock_dl_run(exp_dir, arch_key, loss_name, df, feature_cols, regime=regime, seq_len=5, n_folds=2)

    # Write ST-SatGNN report config so seq_len=5 and k_neighbors=3 are picked up
    st_rep_dir = reports_root / "dl_v2" / "st_sat_gnn"
    st_rep_dir.mkdir(parents=True, exist_ok=True)
    with open(st_rep_dir / "dl_st_sat_gnn_pm25.json", "w", encoding="utf-8") as f:
        json.dump({"config": {"seq_len": 5, "cadence_hours": 3.0, "k_neighbors": 3, "max_dist_km": 250.0, "split_date": "2026-01-01"}}, f)

    # Write mock lag_gbdt checkpoint (should be skipped gracefully)
    lag_dir = models_root / "dl_v2" / "lag_gbdt" / "exp_2km_pure_satellite_air4thai_single24h_pm25"
    lag_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump({"oof_preds": np.zeros(10), "oot_preds": np.zeros(10)}, lag_dir / "xgb_tweedie_cv.joblib")

    # 1) Run create_dl_onnx.py
    create_onnx_main([
        "--dir-data", str(data_dir),
        "--dir-output", str(out_dir),
        "--pollutant", "pm25",
        "--suite", "all",
        "--models", "all",
        "--verify-samples", "8",
        "--no-resume",
    ])

    onnx_root = models_root / "onnx"
    summary_json = onnx_root / "onnx_export_summary_pm25.json"
    assert summary_json.exists()
    with open(summary_json, "r", encoding="utf-8") as f:
        exp_summary = json.load(f)

    assert exp_summary["exported_runs"] == 9
    assert any(s["pipeline"] == "lag_gbdt" for s in exp_summary["skipped_runs"])
    for r in exp_summary["runs"]:
        assert r["n_folds"] == 2
        assert r["max_parity_diff"] < 1e-4, f"{r['pipeline_key']} parity diff too large: {r['max_parity_diff']}"

    # 2) Run benchmark_dl_onnx.py strictly on CPU
    benchmark_onnx_main([
        "--dir-data", str(data_dir),
        "--dir-output", str(out_dir),
        "--pollutant", "pm25",
        "--suite", "all",
        "--models", "all",
        "--batch-sizes", "1,8",
        "--warmup", "2",
        "--iters", "5",
        "--min-bench-sec", "0.1",
        "--threads", "1",
        "--compare-pytorch",
    ])

    bench_dir = reports_root / "onnx_benchmark"
    csv_path = bench_dir / "onnx_cpu_benchmark_pm25.csv"
    op_csv_path = bench_dir / "onnx_cpu_op_profile_pm25.csv"
    json_path = bench_dir / "onnx_cpu_benchmark_pm25.json"
    md_path = bench_dir / "onnx_cpu_benchmark_pm25.md"
    assert csv_path.exists()
    assert op_csv_path.exists()
    assert json_path.exists()
    assert md_path.exists()

    with open(json_path, "r", encoding="utf-8") as f:
        bench_data = json.load(f)
    assert bench_data["system"]["forced_provider"] == "CPUExecutionProvider"
    assert bench_data["system"]["cpu_brand"]
    assert bench_data["system"]["logical_cpus"] >= 1
    assert bench_data["system"]["cpu_simd_capability"]
    assert len(bench_data["run_summaries"]) == 9
    assert len(bench_data["rows"]) == 18  # 9 runs x 2 batch sizes
    assert len(bench_data["optimization_insights"]) >= 1

    df_res = pd.read_csv(csv_path)
    assert set(df_res["suite"]) == {"v1", "v2"}
    assert set(df_res["batch_size"]) == {1, 8}
    assert (df_res["lat_mean_ms"] > 0).all()
    assert (df_res["cpu_util_pct"] > 0).all()
    assert (df_res["throughput_samples_sec"] > 0).all()
    assert (df_res["peak_rss_mb"] > 0).all()
    assert (df_res["onnx_node_count"] > 0).all()
    assert df_res["ort_arena_peak_mb"].notna().all()
    assert df_res["cpu_brand"].notna().all()
    assert df_res["oot_prep_share_pct"].notna().all()
    assert (df_res["pt_onnx_max_diff"] < 1e-4).all()
    assert df_res["oot_mae"].notna().all()

    df_ops = pd.read_csv(op_csv_path)
    assert not df_ops.empty
    assert {"op_name", "cpu_time_share_pct", "dur_us_per_infer"}.issubset(df_ops.columns)

    md_text = md_path.read_text(encoding="utf-8")
    assert "Hardware & CPU Specifications" in md_text
    assert "ONNX Graph & Operator CPU Bottleneck Breakdown" in md_text
    assert "CPU Optimization Findings & Next Steps" in md_text


def test_create_and_benchmark_zero_static_features_synthetic_fallback(tmp_path: Path):
    """Verifies ONNX export + CPU benchmark work cleanly even when x_stat/x_bin is empty and no matrix exists."""
    data_dir = tmp_path / "empty_data"
    out_dir = tmp_path / "outputs"
    df = _build_deterministic_matrix(n_stations=2)

    # Zero-static sequence model (only dynamic IR bands)
    seq_cols = ["bt_b13", "bt_b15", "btd_15_13"]
    exp_seq = out_dir / "pm25" / "models" / "day_night_dl" / "itransformer" / "exp_2km_pure_satellite_air4thai_single24h_pm25"
    _save_mock_dl_run(exp_seq, "itransformer", "tweedie", df, seq_cols, regime="single24h", seq_len=5, n_folds=1)

    # Zero-binary tabular model (continuous cols only)
    tab_cols = ["bt_b13", "bt_b15", "elevation_m"]
    exp_tab = out_dir / "pm25" / "models" / "day_night_dl" / "tabm" / "exp_2km_pure_satellite_air4thai_single24h_pm25"
    _save_mock_dl_run(exp_tab, "tabm", "tweedie", df, tab_cols, regime="single24h", seq_len=1, n_folds=1)

    create_onnx_main([
        "--dir-data", str(data_dir),
        "--dir-output", str(out_dir),
        "--pollutant", "pm25",
        "--suite", "v1",
        "--models", "02,03",
        "--verify-samples", "4",
        "--no-resume",
    ])
    benchmark_onnx_main([
        "--dir-data", str(data_dir),
        "--dir-output", str(out_dir),
        "--pollutant", "pm25",
        "--suite", "v1",
        "--models", "02,03",
        "--batch-sizes", "1,4",
        "--warmup", "1",
        "--iters", "3",
        "--synthetic-only",
    ])

    csv_path = out_dir / "pm25" / "reports" / "onnx_benchmark" / "onnx_cpu_benchmark_pm25.csv"
    assert csv_path.exists()
    df_res = pd.read_csv(csv_path)
    assert len(df_res) == 4
    assert (df_res["input_source"] == "synthetic").all()
