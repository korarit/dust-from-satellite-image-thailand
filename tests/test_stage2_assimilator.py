"""
Tests for 09. Stage-2 Topography-Aware Ground-Station Residual GNN / Cross-Attention
(`src/models/dl/stage2_assimilator.py` & `scripts/dl/run_09_stage2_assimilator.py`).
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import List

import numpy as np
import pandas as pd
import pytest
import torch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.dl.run_09_stage2_assimilator import main as run_09_cli_main
from src.models.dl.common import (
    FoldFeatureScaler,
    compute_all_season_tail_weights,
    quantile_pinball_loss,
)
from src.models.dl.stage2_assimilator import (
    STAGE2_ARCH_VERSION,
    STAGE2_EDGE_COLS,
    STAGE2_NBR_COLS,
    STAGE2_QUERY_COLS,
    Stage2ResidualDataset,
    Stage2SpatialGraphIndex,
    TopographyResidualCrossAttentionNet,
    compute_ridge_barriers_for_pairs,
    load_stage1_priors_for_regime,
    run_stage2_benchmark,
)


def _build_synthetic_matrix_and_grid(tmp_path: Path):
    """Creates 6 stations (1 co-located pair <2km, plus 4 spaced valley/mountain stations) + 2km grid."""
    station_specs = [
        # (sid, lat, lon, utm_x, utm_y, elev_m)
        ("STN_A", 18.80, 98.98, 500000.0, 2078000.0, 310.0),
        ("STN_A_NEAR", 18.805, 98.985, 501200.0, 2078500.0, 315.0),  # 1.3 km from STN_A (< 3km min_excl)
        ("STN_B", 18.85, 99.10, 515000.0, 2085000.0, 320.0),          # ~16.5 km NE from STN_A
        ("STN_C", 19.05, 99.30, 540000.0, 2110000.0, 1250.0),         # ~51 km mountain peak
        ("STN_D", 18.70, 98.80, 480000.0, 2065000.0, 300.0),          # ~24 km SW
        ("STN_E", 19.20, 99.00, 505000.0, 2125000.0, 340.0),          # ~47 km N across ridge
    ]
    rows = []
    dates = ["2025-12-28", "2025-12-29", "2025-12-30", "2025-12-31", "2026-01-01", "2026-01-02"]
    hours = [0, 3, 6, 9, 12, 15, 18, 21]
    for s_idx, (sid, lat, lon, ux, uy, elev) in enumerate(station_specs):
        for d_i, d_str in enumerate(dates):
            for h in hours:
                ts = pd.Timestamp(f"{d_str} {h:02d}:00:00", tz="UTC")
                is_day = h in (0, 3, 6, 9)  # 07..16 ICT
                true_pm = max(5.0, 28.0 + 4.0 * (d_i % 3) + (0.0 if is_day else 8.0) - 0.012 * (elev - 300.0))
                rows.append({
                    "station_code": sid,
                    "grid_id": f"G_{sid}",
                    "provider": "Air4Thai",
                    "timestamp": ts,
                    "lat": lat,
                    "lon": lon,
                    "utm_x": ux,
                    "utm_y": uy,
                    "elevation_m": np.float32(elev),
                    "tpi_index": np.float32(-10.0 if elev < 400 else 180.0),
                    "relief_m": np.float32(20.0 if elev < 400 else 450.0),
                    "slope_deg": np.float32(1.5 if elev < 400 else 18.0),
                    "dist_coast_km": np.float32(550.0),
                    "cloud_occluded_flag": np.int32(0),
                    "imputed_flag": np.int32(0),
                    "cloud_cover_pct": np.float32(15.0),
                    "blh_m": np.float32(900.0 if is_day else 250.0),
                    "wind_speed_10m": np.float32(2.5),
                    "wind_u10": np.float32(1.5),
                    "wind_v10": np.float32(2.0),
                    "temp_2m_c": np.float32(28.0 if is_day else 18.0),
                    "dewpoint_2m_c": np.float32(16.0),
                    "humidity_mean_surround": np.float32(55.0),
                    "hotspot_upwind_frp_200km_48h": np.float32(3.2),
                    "observed_pm25": np.float32(true_pm + 0.5 * s_idx),
                })

    df_mat = pd.DataFrame(rows)
    mat_path = tmp_path / "unified_pm25_matrix_enriched.parquet"
    df_mat.to_parquet(mat_path, index=False)

    # Synthetic grid with ridge between STN_A (y=2078 km) and STN_E (y=2125 km) at y=2102 km
    gx_km = np.arange(470.0, 550.0, 4.0)
    gy_km = np.arange(2060.0, 2135.0, 4.0)
    grid_rows = []
    for xk in gx_km:
        for yk in gy_km:
            # Mountain ridge peaking at ~1400m around yk in [2098, 2106]
            ridge = 1400.0 if 2098.0 <= yk <= 2106.0 else 310.0
            grid_rows.append({
                "grid_id": f"{int(xk)}_{int(yk)}",
                "utm_x": xk * 1000.0,
                "utm_y": yk * 1000.0,
                "centroid_lat": 18.8,
                "centroid_lon": 99.0,
                "elevation_m": np.float32(ridge),
            })
    grid_df = pd.DataFrame(grid_rows)
    grid_path = tmp_path / "thailand_2km_master_grid.parquet"
    grid_df.to_parquet(grid_path, index=False)
    return df_mat, mat_path, grid_df, grid_path


def _write_mock_stage1_outputs(df_mat: pd.DataFrame, out_root: Path) -> None:
    """Writes realistic Stage-1 Day/Night parquets for `ir_pinball` (with quantiles) & `ir_hybrid` (point)."""
    ts_utc = pd.to_datetime(df_mat["timestamp"], utc=True)
    ts_ict_hr = ts_utc.dt.tz_convert("Asia/Bangkok").dt.hour
    is_day = (ts_ict_hr >= 6) & (ts_ict_hr < 18)
    split_ts = pd.Timestamp("2026-01-01 00:00:00", tz="UTC")

    models_dir = out_root / "pm25" / "models" / "dl_v2"
    for reg_name, reg_mask in [("day", is_day), ("night", ~is_day)]:
        for m_key, has_q, bias in [("ir_pinball", True, -4.0), ("ir_hybrid", False, -2.5)]:
            exp_dir = models_dir / m_key / f"exp_2km_full_ecmwf_Air4Thai_{reg_name}_pm25"
            exp_dir.mkdir(parents=True, exist_ok=True)
            for split_name, split_mask in [("oof_preds.parquet", ts_utc < split_ts), ("oot_preds.parquet", ts_utc >= split_ts)]:
                sub = df_mat[reg_mask & split_mask].copy().reset_index(drop=True)
                p50 = np.clip(sub["observed_pm25"].to_numpy(dtype=np.float32) + bias, 1.0, 500.0)
                out = pd.DataFrame({
                    "station_code": sub["station_code"].values,
                    "grid_id": sub["grid_id"].values,
                    "provider": sub["provider"].values,
                    "timestamp": sub["timestamp"].values,
                    "y_true": sub["observed_pm25"].to_numpy(dtype=np.float32),
                    "y_pred": p50,
                })
                if has_q:
                    out["pred_p50"] = p50
                    out["pred_p10"] = np.clip(p50 - 6.0, 0.0, p50)
                    out["pred_p90"] = np.clip(p50 + 8.0, p50, 500.0)
                out.to_parquet(exp_dir / split_name, index=False)


def test_ridge_barrier_physics(tmp_path: Path) -> None:
    _, _, grid_df, _ = _build_synthetic_matrix_and_grid(tmp_path)
    src_xy = np.array([[500.0, 2078.0], [500.0, 2078.0]], dtype=np.float64)
    src_el = np.array([310.0, 310.0], dtype=np.float64)
    # Pair 0 crosses the 1400m ridge at y=2102 -> high barrier; Pair 1 stays in valley -> 0 barrier
    dst_xy = np.array([[505.0, 2125.0], [515.0, 2085.0]], dtype=np.float64)
    dst_el = np.array([340.0, 320.0], dtype=np.float64)

    barriers = compute_ridge_barriers_for_pairs(src_xy, src_el, dst_xy, dst_el, grid_df, n_samples=16)
    assert barriers[0] > 900.0, f"Expected mountain ridge barrier > 900m, got {barriers[0]}"
    assert barriers[1] < 50.0, f"Expected valley-to-valley barrier ~0m, got {barriers[1]}"


def test_stage1_prior_loader_and_zero_leakage_graph(tmp_path: Path) -> None:
    df_mat, _, grid_df, _ = _build_synthetic_matrix_and_grid(tmp_path)
    out_root = tmp_path / "outputs"
    _write_mock_stage1_outputs(df_mat, out_root)

    oof_p, oot_p, meta = load_stage1_priors_for_regime(
        output_root=out_root,
        pollutant="pm25",
        feature_set="full_ecmwf",
        provider="Air4Thai",
        regime="day",
        stage1_models_spec="ir_pinball:0.6,ir_hybrid:0.4",
    )
    assert meta["has_stage1_quantiles"] is True
    assert len(oof_p) > 0 and len(oot_p) > 0
    assert np.all(oof_p["prior_p10"] <= oof_p["prior_p50"])
    assert np.all(oof_p["prior_p50"] <= oof_p["prior_p90"])

    # Merge priors onto matrix and verify co-located exclusion + fold masking
    df_mat["_sid_key"] = df_mat["station_code"].astype(str)
    df_mat["_ts_key"] = pd.to_datetime(df_mat["timestamp"], utc=True)
    priors = pd.concat([oof_p, oot_p], ignore_index=True)
    merged = df_mat.merge(priors, on=["_sid_key", "_ts_key"], how="inner").reset_index(drop=True)

    g_idx = Stage2SpatialGraphIndex.build(
        merged, target_col="observed_pm25", master_grid_df=grid_df,
        k_select=4, k_pool=8, min_excl_km=3.0, max_dist_km=200.0, max_lag_hours=6.0,
    )
    idx_a = g_idx.stn_codes.index("STN_A")
    idx_near = g_idx.stn_codes.index("STN_A_NEAR")
    # STN_A_NEAR (~1.3 km) must NEVER appear in STN_A's neighbor pool
    assert idx_near not in g_idx.stn_nbr_ids[idx_a].tolist()
    assert idx_a not in g_idx.stn_nbr_ids[idx_a].tolist()

    # Check 3h and 6h causal lags are actually matched (not all -1) on a 3-hourly matrix
    assert np.any(g_idx.nbr_row_idx[:, :, 1] >= 0), "Expected 3h lag slot to populate on 3h matrix"
    assert np.any(g_idx.nbr_row_idx[:, :, 2] >= 0), "Expected 6h lag slot to populate on 3h matrix"

    # Check held-out station isolation + vectorized item assembly
    allowed = np.ones(len(g_idx.stn_codes), dtype=bool)
    idx_b = g_idx.stn_codes.index("STN_B")
    allowed[idx_b] = False  # pretend STN_B is in validation fold

    q_scaled = np.zeros_like(g_idx.query_raw)
    ds = Stage2ResidualDataset(
        g_idx, q_scaled,
        nbr_center=np.zeros(len(STAGE2_NBR_COLS), dtype=np.float32),
        nbr_scale=np.ones(len(STAGE2_NBR_COLS), dtype=np.float32),
        sample_timeline_indices=np.arange(len(merged), dtype=np.int64),
        allowed_station_mask=allowed,
        training=False,
    )
    prior_q, x_q, x_n, e_f, n_val, y = ds[len(merged) - 1]
    assert prior_q.shape == (3,)
    assert x_q.shape == (len(STAGE2_QUERY_COLS),)
    assert x_n.shape == (4, len(STAGE2_NBR_COLS))
    assert e_f.shape == (4, len(STAGE2_EDGE_COLS))
    assert n_val.shape == (4,)


def test_model_non_crossing_and_sink_exact_prior_preservation() -> None:
    model = TopographyResidualCrossAttentionNet(d_model=32, n_heads=4, dropout=0.0)
    # Perturb readout and fusion gate to simulate a fully trained model
    with torch.no_grad():
        model.delta_head.weight.fill_(0.35)
        model.delta_head.bias.fill_(0.40)
        model.fusion_gate.weight.fill_(0.25)
    model.eval()
    bsz, k = 5, 6
    prior_q = torch.tensor([
        [10.0, 15.0, 25.0],
        [30.0, 42.0, 60.0],
        [5.0, 8.0, 12.0],
        [80.0, 110.0, 150.0],
        [0.0, 2.0, 6.0],
    ], dtype=torch.float32)
    x_q = torch.randn(bsz, len(STAGE2_QUERY_COLS))
    x_n = torch.randn(bsz, k, len(STAGE2_NBR_COLS))
    e_f = torch.randn(bsz, k, len(STAGE2_EDGE_COLS))
    nbr_valid = torch.ones(bsz, k)
    nbr_valid[2, :] = 0.0  # pure-sink row (zero neighbors)

    with torch.no_grad():
        exp = model.forward_with_explain(prior_q, x_q, x_n, e_f, nbr_valid)
    preds = exp["preds"]
    sink_w = exp["sink_weight"]
    assert preds.shape == (bsz, 3)
    # Row 2 has 0 active neighbors => 100% attention to sink & P50 MUST equal prior_p50 even after training!
    assert float(sink_w[2].item()) > 0.9999
    assert torch.allclose(preds[2, 1], prior_q[2, 1], atol=1e-4)
    # Rows with active neighbors should actually shift away from prior_p50 when trained weights are non-zero
    assert not torch.allclose(preds[0, 1], prior_q[0, 1], atol=1e-3)
    # Strict monotonic non-crossing quantiles everywhere
    assert torch.all(preds[:, 0] >= 0.0)
    assert torch.all(preds[:, 0] <= preds[:, 1] + 1e-5)
    assert torch.all(preds[:, 1] <= preds[:, 2] + 1e-5)


def test_stage2_cli_guards_and_dry_run(tmp_path: Path) -> None:
    df_mat, mat_path, _, grid_path = _build_synthetic_matrix_and_grid(tmp_path)
    out_root = tmp_path / "outputs_dry"
    _write_mock_stage1_outputs(df_mat, out_root)

    with pytest.raises(ValueError, match="Cannot pass both"):
        run_stage2_benchmark(
            matrix_path=mat_path,
            stage1_output_root=out_root,
            master_grid_path=grid_path,
            skip_single_24h=True,
            skip_day_night=True,
            models_root=out_root / "pm25" / "models" / "dl_v2" / "stage2_assimilator",
            report_dir=out_root / "pm25" / "reports" / "dl_v2" / "stage2_assimilator",
        )

    dry_res = run_stage2_benchmark(
        matrix_path=mat_path,
        stage1_output_root=out_root,
        master_grid_path=grid_path,
        skip_single_24h=True,
        dry_run=True,
        models_root=out_root / "pm25" / "models" / "dl_v2" / "stage2_assimilator",
        report_dir=out_root / "pm25" / "reports" / "dl_v2" / "stage2_assimilator",
    )
    info = dry_res["comparisons"]["full_ecmwf__air4thai"]
    assert info["status"] == "dry-run"
    assert info["day"]["has_stage1_quantiles"] is True
    assert info["night"]["n_oof_priors"] > 0


def test_end_to_end_stage2_day_night_with_onnx_and_cqr(tmp_path: Path, monkeypatch) -> None:
    df_mat, mat_path, _, grid_path = _build_synthetic_matrix_and_grid(tmp_path)
    out_root = tmp_path / "outputs_v4"
    _write_mock_stage1_outputs(df_mat, out_root)

    # Test end-to-end via CLI wrapper (`scripts/dl/run_09_stage2_assimilator.py`)
    cli_args: List[str] = [
        "run_09_stage2_assimilator.py",
        "--dir-data", str(tmp_path),
        "--dir-output", str(out_root),
        "--matrix", str(mat_path),
        "--master-grid", str(grid_path),
        "--feature-sets", "full_ecmwf",
        "--providers", "Air4Thai",
        "--stage1-models", "ir_pinball:0.6,ir_hybrid:0.4",
        "--skip-single-24h",
        "--cv", "2",
        "--d-model", "32",
        "--k-neighbors", "4",
        "--epochs", "3",
        "--batch-size", "32",
        "--device", "cpu",
        "--no-amp",
        "--num-workers", "0",
        "--no-resume",
    ]
    monkeypatch.setattr(sys, "argv", cli_args)
    run_09_cli_main()

    s2_dir = out_root / "pm25" / "models" / "dl_v2" / "stage2_assimilator"
    assert (s2_dir / "stage2_cqr_margins_pm25.json").exists()
    assert (s2_dir / "stitched_day_night_oof_full_ecmwf_air4thai_pm25.parquet").exists()
    assert (s2_dir / "stitched_day_night_oot_full_ecmwf_air4thai_pm25.parquet").exists()

    st_oot = pd.read_parquet(s2_dir / "stitched_day_night_oot_full_ecmwf_air4thai_pm25.parquet")
    for col in ("y_true", "y_pred", "pred_p10", "pred_p50", "pred_p90", "prior_p10", "prior_p50", "prior_p90", "sink_weight"):
        assert col in st_oot.columns, f"Missing {col} in stitched OOT parquet"
        assert st_oot[col].notna().all(), f"NaNs found in {col}"

    assert (st_oot["pred_p10"] <= st_oot["pred_p50"] + 1e-4).all()
    assert (st_oot["pred_p50"] <= st_oot["pred_p90"] + 1e-4).all()

    # Check ONNX export & manifest for day and night
    for reg in ("day", "night"):
        reg_dir = s2_dir / f"exp_2km_full_ecmwf_air4thai_{reg}_pm25"
        m_path = reg_dir / "onnx" / "onnx_manifest.json"
        assert m_path.exists(), f"Missing Stage-2 ONNX manifest for {reg}"
        manifest = json.loads(m_path.read_text(encoding="utf-8"))
        assert manifest["arch_version"] == STAGE2_ARCH_VERSION
        assert manifest["output_columns"] == ["p10", "p50", "p90"]
        assert manifest["graph"]["lag_hours"] == [0.0, 3.0, 6.0]
        assert manifest["graph"]["model_kwargs"]["use_linear_residual_skip"] is True
        assert manifest["graph"]["model_kwargs"]["r0_scale"] > 0.0
        assert manifest["folds"][0]["query_scaler"]["clip_value"] == 25.0
        assert len(manifest["folds"]) == 2
        assert (reg_dir / "onnx" / manifest["folds"][0]["onnx_file"]).exists()

    rep_dir = out_root / "pm25" / "reports" / "dl_v2" / "stage2_assimilator"
    assert (rep_dir / "stage2_assimilator_pm25.md").exists()
    comp_df = pd.read_csv(rep_dir / "stage2_comparison_pm25.csv")
    assert len(comp_df) == 1
    # Pure-sink stitched Day/Night MAE must match Stage-1 stitched OOT MAE closely (since P50 reverts to prior)
    assert abs(float(comp_df["sink_only_oot_mae"].iloc[0]) - float(comp_df["stage1_oot_mae"].iloc[0])) < 1e-2


def test_linear_residual_skip_extrapolates_up_and_down_without_ceiling() -> None:
    """
    Verifies Stage-2 v2 linear residual skip removes the ~40 ug/m3 LayerNorm saturation ceiling:
    - Upward lift (Winter/Burning): Prior=25, neighbors observe 85 / 120 -> P50 lifts strongly above 70 / 95.
    - Downward pull (Monsoon/Valley): Prior=45, neighbors observe 12 -> P50 pulls smoothly below 18.
    - Pure-sink (nbr_valid=0): exact Stage-1 P50 preserved even with large garbage x_nbr values.
    """
    r0_scale = 0.32
    model = TopographyResidualCrossAttentionNet(
        d_model=32, n_heads=4, dropout=0.0, r0_scale=r0_scale, use_linear_residual_skip=True
    )
    model.eval()
    k = 10
    prior_q = torch.tensor([
        [18.0, 25.0, 36.0],  # row 0: upward lift to ~85
        [18.0, 25.0, 36.0],  # row 1: upward lift to ~120
        [32.0, 45.0, 62.0],  # row 2: downward pull to ~12
        [18.0, 25.0, 36.0],  # row 3: pure-sink with garbage r0
    ], dtype=torch.float32)
    x_q = torch.zeros(4, len(STAGE2_QUERY_COLS), dtype=torch.float32)
    x_n = torch.zeros(4, k, len(STAGE2_NBR_COLS), dtype=torch.float32)
    e_f = torch.zeros(4, k, len(STAGE2_EDGE_COLS), dtype=torch.float32)
    nbr_valid = torch.ones(4, k, dtype=torch.float32)

    r_85 = (np.log1p(85.0) - np.log1p(25.0)) / r0_scale
    r_120 = (np.log1p(120.0) - np.log1p(25.0)) / r0_scale
    r_12 = (np.log1p(12.0) - np.log1p(45.0)) / r0_scale
    x_n[0, :, 0] = float(r_85)
    x_n[1, :, 0] = float(r_120)
    x_n[2, :, 0] = float(r_12)
    x_n[3, :, 0] = 9.0
    nbr_valid[3, :] = 0.0

    with torch.no_grad():
        exp = model.forward_with_explain(prior_q, x_q, x_n, e_f, nbr_valid)
    p50 = exp["preds"][:, 1]
    assert float(p50[0]) > 70.0, f"Expected strong upward lift toward 85, got {float(p50[0]):.2f}"
    assert float(p50[1]) > 95.0, f"Expected strong upward lift toward 120, got {float(p50[1]):.2f}"
    assert float(p50[1]) > float(p50[0]) + 15.0, "Prediction must keep increasing monotonically with neighbor obs"
    assert float(p50[2]) < 18.0, f"Expected symmetric downward pull toward 12, got {float(p50[2]):.2f}"
    assert torch.allclose(p50[3], prior_q[3, 1], atol=1e-4)
    assert float(exp["linear_delta"][3].abs().item()) < 1e-6


def test_prior_perturbation_and_all_season_weights_and_zero_inflated_scaler(tmp_path: Path) -> None:
    # 1) All-season gentle tail weights: strictly 1.0 for clean/monsoon/south (<= 37.5), ramps up to 3.5
    y = torch.tensor([5.0, 15.0, 37.5, 87.5, 162.5, 250.0], dtype=torch.float32)
    w = compute_all_season_tail_weights(y, strength=1.0)
    assert torch.allclose(w[:3], torch.ones(3))
    assert abs(float(w[3]) - 2.0) < 1e-5
    assert abs(float(w[4]) - 3.5) < 1e-5
    assert abs(float(w[5]) - 3.5) < 1e-5

    preds_q = torch.stack([y - 2.0, y + 3.0, y + 8.0], dim=-1)
    loss_w = quantile_pinball_loss(preds_q, y, sample_weight=w)
    loss_u = quantile_pinball_loss(preds_q, y, sample_weight=torch.ones_like(y))
    loss_plain = quantile_pinball_loss(preds_q, y)
    assert torch.isfinite(loss_w)
    assert torch.allclose(loss_u, loss_plain, atol=1e-6)

    # 2) Zero-inflated feature scaling (like v6 hotspot_upwind_frp_200km_48h): must not collapse to tiny IQR
    rng = np.random.default_rng(7)
    zero_inflated = np.concatenate([np.zeros(800, dtype=np.float32), rng.uniform(0.1, 6.0, size=200).astype(np.float32)])
    normal_col = rng.normal(25.0, 4.0, size=1000).astype(np.float32)
    X_sc = np.column_stack([zero_inflated, normal_col])
    sc = FoldFeatureScaler.fit(X_sc, ["hotspot_upwind_frp_200km_48h", "temp_2m_c"], clip_value=25.0)
    assert float(sc.scale[0]) > 0.5, f"Expected std fallback > 0.5 on zero-inflated column, got {float(sc.scale[0])}"
    Xt = sc.transform(np.array([[0.3, 25.0], [5.5, 25.0]], dtype=np.float32))
    assert float(Xt[1, 0]) > float(Xt[0, 0]) + 2.0, "Burning-season peak must remain cleanly separated from small fire"

    # 3) Symmetric prior perturbation in Stage2ResidualDataset keeps r_lag0 mathematically exact
    df_mat, _, grid_df, _ = _build_synthetic_matrix_and_grid(tmp_path)
    out_root = tmp_path / "outputs_p"
    _write_mock_stage1_outputs(df_mat, out_root)
    oof_p, oot_p, _ = load_stage1_priors_for_regime(
        out_root, "pm25", "full_ecmwf", "Air4Thai", "day", "ir_pinball:0.6,ir_hybrid:0.4"
    )
    df_mat["_sid_key"] = df_mat["station_code"].astype(str)
    df_mat["_ts_key"] = pd.to_datetime(df_mat["timestamp"], utc=True)
    merged = df_mat.merge(pd.concat([oof_p, oot_p], ignore_index=True), on=["_sid_key", "_ts_key"], how="inner").reset_index(drop=True)
    g_idx = Stage2SpatialGraphIndex.build(
        merged, target_col="observed_pm25", master_grid_df=grid_df,
        k_select=4, k_pool=8, min_excl_km=3.0, max_dist_km=200.0, max_lag_hours=6.0,
    )
    q_sc = FoldFeatureScaler.fit(g_idx.query_raw, list(STAGE2_QUERY_COLS), clip_value=25.0)
    q_scaled = q_sc.transform(g_idx.query_raw)
    allowed = np.ones(len(g_idx.stn_codes), dtype=bool)
    nbr_c = np.zeros(len(STAGE2_NBR_COLS), dtype=np.float32)
    nbr_s = np.ones(len(STAGE2_NBR_COLS), dtype=np.float32)

    np.random.seed(123)
    ds_p = Stage2ResidualDataset(
        g_idx, q_scaled, nbr_c, nbr_s,
        sample_timeline_indices=np.arange(len(merged), dtype=np.int64),
        allowed_station_mask=allowed,
        station_dropout=0.0,
        training=True,
        prior_perturb_prob=1.0,
        prior_perturb_log_bound=0.5,
        query_scaler=q_sc,
    )
    prior_q, x_q, x_n, _, n_val, y_t = ds_p[len(merged) - 1]
    assert float(n_val[0]) == 1.0
    # Unscaled (nbr_c=0, nbr_s=1): r_lag0 (col 0) MUST equal nbr_log_obs (col 5) - nbr_log_p50 (col 6)
    r0_val = float(x_n[0, 0])
    l_obs_val = float(x_n[0, 5])
    l_p50_val = float(x_n[0, 6])
    assert abs(r0_val - (l_obs_val - l_p50_val)) < 1e-4
    # Query x_q[0] MUST match perturbed prior_q[1]
    exp_xq0 = (math.log1p(float(prior_q[1])) - float(q_sc.center[0])) / float(q_sc.scale[0])
    assert abs(float(x_q[0]) - exp_xq0) < 1e-4
    # Ground-truth y must remain unchanged
    assert abs(float(y_t) - float(g_idx.targets[len(merged) - 1])) < 1e-5
