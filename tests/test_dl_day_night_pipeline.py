"""
Deterministic Unit & End-to-End Tests for the 4+1 Deep Learning Day / Night Suite:
  01. Physics-Gated Temporal IR-Net (TCN + PLR + FiLM)
  02. TabM (BatchEnsemble k=32 + PLE)
  03. iTransformer (Inverted Variate-Token Transformer)
  04. TFT-Lite (Static/Dynamic VSN + LSTM + Interpretable MHA + Non-Crossing Quantiles)
  Central: scripts/benchmark_dl_day_night.py (Orchestrator + Leaderboard + NNLS Blend)

Fast deterministic CPU execution (no network, no heavy data).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import torch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.models.dl import (
    DL_ARCH_KEYS,
    DL_ARCH_REGISTRY,
    ITransformerDustNet,
    PhysicsGatedTemporalIRNet,
    TFTLiteDustNet,
    TabMDustNet,
)
from src.models.dl.common import (
    FoldFeatureScaler,
    compute_dust_dl_loss,
    compute_ple_bin_edges,
    count_parameters,
    extract_point_and_aux_predictions,
)
from src.models.dl.datasets import CausalTimelineIndex
from src.models.dl.trainer import (
    DayNightDLPredictor,
    assign_day_night_mask,
    run_dl_arch_benchmark,
)
from scripts.benchmark_dl_day_night import (
    aggregate_dl_leaderboard,
    resolve_selected_models,
)


def _deterministic_matrix(n_stations: int = 4) -> pd.DataFrame:
    """Builds a small deterministic 24h train (2025) + OOT (2026) DataFrame."""
    rows = []
    utc_hours = [0, 3, 6, 9, 12, 15, 18, 21]  # ICT: 07,10,13,16 (Day) & 19,22,01,04 (Night)
    dates = [
        "2025-12-29",
        "2025-12-30",
        "2025-12-31",
        "2026-01-01",
        "2026-01-02",
    ]
    for stn_i in range(n_stations):
        elev = 50.0 + stn_i * 90.0
        coast = 15.0 + stn_i * 35.0
        for d_idx, date_str in enumerate(dates):
            for h_idx, h in enumerate(utc_hours):
                ts = pd.Timestamp(f"{date_str} {h:02d}:00:00", tz="UTC")
                is_day = h in (0, 3, 6, 9)
                bt13 = (302.0 if is_day else 291.0) - stn_i * 0.5 + h_idx * 0.3 + d_idx * 0.2
                btd15_13 = -1.4 + 0.3 * ((stn_i + h_idx) % 5)
                bt15 = bt13 + btd15_13
                bt07 = bt13 + (4.5 if is_day else 0.7)
                bt10 = bt13 - 21.0
                bt11 = bt13 - 1.1
                pm25 = max(
                    5.0,
                    16.0
                    + (0.0 if is_day else 9.0)
                    + 5.5 * (btd15_13 + 1.4)
                    + 0.03 * elev
                    + 0.02 * coast,
                )
                rows.append({
                    "grid_id": f"G{stn_i}",
                    "station_code": f"STN_{stn_i}",
                    "provider": "Air4Thai",
                    "timestamp": ts,
                    "lat": 14.0 + stn_i * 0.8,
                    "lon": 100.0 + stn_i * 0.2,
                    "utm_x": 600000.0 + stn_i * 10000.0,
                    "utm_y": 1550000.0 + stn_i * 80000.0,
                    "bt_b07": np.float32(bt07),
                    "bt_b10": np.float32(bt10),
                    "bt_b11": np.float32(bt11),
                    "bt_b13": np.float32(bt13),
                    "bt_b15": np.float32(bt15),
                    "btd_15_13": np.float32(btd15_13),
                    "btd_13_07": np.float32(bt13 - bt07),
                    "btd_13_10": np.float32(bt13 - bt10),
                    "btd_13_11": np.float32(bt13 - bt11),
                    "b13_mean_3x3": np.float32(bt13),
                    "b13_std_3x3": np.float32(0.5 + 0.1 * stn_i),
                    "b13_min_3x3": np.float32(bt13 - 0.8),
                    "b13_max_3x3": np.float32(bt13 + 0.8),
                    "b15_mean_3x3": np.float32(bt15),
                    "b15_std_3x3": np.float32(0.5 + 0.1 * stn_i),
                    "btd_15_13_mean_3x3": np.float32(btd15_13),
                    "btd_15_13_std_3x3": np.float32(0.2),
                    "b13_mean_rad3": np.float32(bt13),
                    "b13_std_rad3": np.float32(0.7),
                    "btd_15_13_mean_rad3": np.float32(btd15_13),
                    "btd_15_13_std_rad3": np.float32(0.25),
                    "delta_bt13_rate_per_hour": np.float32(0.4 if is_day else -0.5),
                    "delta_btd15_13_rate_per_hour": np.float32(0.05),
                    "elevation_m": np.float32(elev),
                    "tpi_index": np.float32(-10.0 + stn_i * 5.0),
                    "slope_deg": np.float32(1.0 + stn_i * 0.5),
                    "aspect_sin": np.float32(0.2),
                    "aspect_cos": np.float32(0.8),
                    "elevation_std": np.float32(3.0 + stn_i),
                    "relief_m": np.float32(15.0 + stn_i * 4.0),
                    "dist_coast_km": np.float32(coast),
                    "temporal_delta_valid": np.float32(1.0),
                    "imputed_flag": np.int32(0),
                    "cloud_occluded_flag": np.int32(0),
                    "observed_pm25": np.float32(pm25),
                })
    return pd.DataFrame(rows)


def test_all_four_architectures_forward_backward_and_param_budgets():
    """Verifies forward/backward pass, loss modes, explainability, and 200k-1M budget."""
    torch.manual_seed(42)
    B, T, C_dyn, C_stat = 6, 17, 26, 8
    x_dyn = torch.randn(B, T, C_dyn)
    x_stat = torch.randn(B, C_stat)
    mask = torch.ones(B, T)
    mask[:, :4] = 0.0
    y = torch.linspace(10.0, 80.0, B)

    # 01 Temporal IR-Net
    m1 = PhysicsGatedTemporalIRNet(C_dyn, C_stat, d_model=96, head_mode="point")
    p1 = count_parameters(m1)
    assert 200_000 <= p1 <= 1_000_000
    out1, ex1 = m1(x_dyn, x_stat, mask, return_explain=True)
    assert out1.shape == (B,)
    assert ex1["temporal_attention"].shape == (B, T)
    compute_dust_dl_loss(out1, y, "tweedie").backward()

    # 02 TabM + PLE
    edges = torch.linspace(-3, 3, 25).unsqueeze(0).repeat(31, 1)
    m2 = TabMDustNet(edges, n_bin_features=3, k=32, ple_dim=16, hidden_dims=(384, 384, 256), head_mode="point")
    p2 = count_parameters(m2)
    assert 200_000 <= p2 <= 1_000_000
    out2 = m2(torch.randn(B, 31), torch.zeros(B, 3))
    assert out2.shape == (B, 32)
    pt2, aux2 = extract_point_and_aux_predictions(out2, "tweedie")
    assert pt2.shape == (B,) and "pred_std_epistemic" in aux2
    compute_dust_dl_loss(out2, y, "hybrid").backward()

    # 03 iTransformer
    m3 = ITransformerDustNet(C_dyn, C_stat, seq_len=T, d_model=128, n_layers=3, n_heads=4, d_ff=256, head_mode="point")
    p3 = count_parameters(m3)
    assert 200_000 <= p3 <= 1_000_000
    out3, ex3 = m3(x_dyn, x_stat, mask, return_explain=True)
    assert out3.shape == (B,)
    assert ex3["cross_variate_attention"].shape == (B, 4, 1 + C_dyn + C_stat, 1 + C_dyn + C_stat)
    compute_dust_dl_loss(out3, y, "tweedie").backward()

    # 04 TFT-Lite (Non-Crossing Multi-Quantile Pinball P10/P50/P90)
    m4 = TFTLiteDustNet(C_dyn, C_stat, d_model=64, d_vsn=32, n_heads=4, head_mode="quantile")
    p4 = count_parameters(m4)
    assert 200_000 <= p4 <= 1_000_000
    out4, ex4 = m4(x_dyn, x_stat, mask, return_explain=True)
    assert out4.shape == (B, 3)
    assert torch.all(out4[:, 0] <= out4[:, 1]) and torch.all(out4[:, 1] <= out4[:, 2])
    assert ex4["dynamic_vsn_weights"].shape == (B, T, C_dyn + 1)
    assert ex4["temporal_attention"].shape == (B, T)
    compute_dust_dl_loss(out4, y, "pinball").backward()


def test_causal_timeline_preserves_24h_history_across_day_night_boundary():
    """Verifies 07:00 ICT (Day) lookback includes 04:00 ICT (Night) and strictly forbids future steps."""
    df = _deterministic_matrix(n_stations=2)
    dyn_cols = ["bt_b13", "btd_15_13", "cloud_occluded_flag"]
    stat_cols = ["elevation_m", "dist_coast_km"]
    tl = CausalTimelineIndex.build(df, dyn_cols, stat_cols, "observed_pm25", seq_len=5, cadence_hours=3.0)

    # Strict causality: every non-negative lookback index must be <= current timeline row index
    n = len(df)
    row_idx = np.arange(n)[:, None]
    valid = tl.lookback_indices >= 0
    assert np.all(tl.lookback_indices[valid] <= np.broadcast_to(row_idx, tl.lookback_indices.shape)[valid])
    # Last slot always maps to self with mask == 1.0
    assert np.array_equal(tl.lookback_indices[:, -1], np.arange(n))
    assert np.all(tl.lookback_mask[:, -1] == 1.0)

    # Check a Day row (2025-12-30 00:00 UTC = 07:00 ICT) has full 5-step lookback including night steps
    day_row_orig = df.index[
        (df["station_code"] == "STN_0") & (df["timestamp"] == pd.Timestamp("2025-12-30 00:00:00", tz="UTC"))
    ][0]
    tl_pos = int(tl.map_orig_positions_to_timeline(np.array([day_row_orig]))[0])
    assert np.all(tl.lookback_mask[tl_pos] == 1.0)
    # Previous step (T-2) must be 2025-12-29 21:00 UTC (04:00 ICT, Night!)
    prev_orig = int(tl.orig_indices[tl.lookback_indices[tl_pos, -2]])
    assert df.loc[prev_orig, "timestamp"] == pd.Timestamp("2025-12-29 21:00:00", tz="UTC")


def test_fold_scaler_and_ple_edges_zero_leakage():
    """Verifies FoldFeatureScaler keeps binary flags intact and serializes cleanly."""
    X = np.array([
        [300.0, np.nan, 1.0],
        [295.0, -1.0, 0.0],
        [290.0, -2.0, 1.0],
        [305.0, 0.5, 0.0],
    ], dtype=np.float32)
    cols = ["bt_b13", "btd_15_13", "cloud_occluded_flag"]
    sc = FoldFeatureScaler.fit(X, cols)
    sc2 = FoldFeatureScaler.from_state_dict(sc.state_dict())
    Xt = sc2.transform(X)
    assert np.all(np.isfinite(Xt))
    assert np.array_equal(Xt[:, 2], np.array([1.0, 0.0, 1.0, 0.0], dtype=np.float32))

    edges = compute_ple_bin_edges(Xt[:, :2], n_bins=8)
    assert edges.shape == (2, 9)
    assert np.all(np.diff(edges, axis=1) > 0)


def test_resolve_model_aliases():
    assert resolve_selected_models("all") == list(DL_ARCH_KEYS)
    assert resolve_selected_models("01,04") == ["temporal_ir_net", "tft_lite"]
    assert resolve_selected_models("tabm,03") == ["tabm", "itransformer"]


def test_end_to_end_subpipelines_resume_router_and_leaderboard(tmp_path: Path):
    """
    Runs all 4 DL architectures end-to-end (Single 24h + Day + Night) for 2 tiny CPU epochs,
    verifies checkpoint resume, DayNightDLPredictor inference, and central Leaderboard + NNLS blend.
    """
    df = _deterministic_matrix(n_stations=4)
    matrix_path = tmp_path / "unified_pm25_matrix.parquet"
    df.to_parquet(matrix_path, index=False)

    models_base = tmp_path / "models" / "day_night_dl"
    reports_base = tmp_path / "reports" / "day_night_dl"

    for arch_key in DL_ARCH_KEYS:
        res = run_dl_arch_benchmark(
            arch_key=arch_key,
            matrix_path=matrix_path,
            pollutant="pm25",
            providers=["Air4Thai"],
            feature_sets=["pure_satellite"],
            split_date="2026-01-01",
            cv=2,
            size_preset="compact",
            seq_len=5 if DL_ARCH_REGISTRY[arch_key].input_mode == "sequence" else 1,
            epochs=2,
            batch_size=16,
            patience=2,
            device="cpu",
            use_amp=False,
            num_workers=0,
            resume=True,
            models_root=models_base / arch_key,
            report_dir=reports_base / arch_key,
        )
        combo = res["comparisons"]["pure_satellite__air4thai"]
        assert "single_24h" in combo and "day_night_split" in combo
        assert np.isfinite(combo["day_night_split"]["oot_all"]["mae"])

        # Verify DayNightDLPredictor round-trip inference from saved router manifest
        router_path = Path(combo["saved_paths"]["router_manifest"])
        assert router_path.exists()
        router = DayNightDLPredictor.load(router_path, device="cpu")
        oot_df = df[df["timestamp"] >= pd.Timestamp("2026-01-01", tz="UTC")].reset_index(drop=True)
        preds = router.predict(oot_df, batch_size=16)
        assert preds.shape == (len(oot_df),)
        assert np.all(np.isfinite(preds)) and np.all(preds >= 0.0)

    # Verify instant Resume on tabm (all folds skipped from checkpoints)
    res_resume = run_dl_arch_benchmark(
        arch_key="tabm",
        matrix_path=matrix_path,
        pollutant="pm25",
        providers=["Air4Thai"],
        feature_sets=["pure_satellite"],
        split_date="2026-01-01",
        cv=2,
        size_preset="compact",
        epochs=2,
        batch_size=16,
        device="cpu",
        use_amp=False,
        num_workers=0,
        resume=True,
        models_root=models_base / "tabm",
        report_dir=reports_base / "tabm",
    )
    assert "pure_satellite__air4thai" in res_resume["comparisons"]

    # Verify central Leaderboard aggregation + Single 24h & Day/Night NNLS + RegBlend
    lb = aggregate_dl_leaderboard(
        pollutant="pm25",
        dl_reports_root=reports_base,
        dl_models_root=models_base,
    )
    assert len(lb["sources_found"]) == 4
    blends = lb["dl_nnls_blends"]
    # 2 regimes (Single 24h, Day/Night Split) x 2 methods (nnls across 4 archs, reg_mae across 3 seq archs)
    assert len(blends) == 4
    by_key = {(b["strategy"], b["blend_method"]): b for b in blends}
    for strat in ("Single 24h", "Day/Night Split"):
        assert set(by_key[(strat, "nnls")]["architectures"]) == set(DL_ARCH_KEYS)
        assert set(by_key[(strat, "reg_mae")]["architectures"]) == {
            "temporal_ir_net",
            "itransformer",
            "tft_lite",
        }
        w_sum = sum(by_key[(strat, "reg_mae")]["weights"].values())
        assert abs(w_sum - 1.0) < 1e-2
        assert np.isfinite(by_key[(strat, "reg_mae")]["oot_all"]["mae"])
    assert Path(lb["report_paths"]["md"]).exists()
    assert Path(lb["report_paths"]["csv"]).exists()
    assert Path(lb["report_paths"]["json"]).exists()


def test_temporal_ir_net_regularization_and_skip_day_night(tmp_path: Path):
    """Verifies Temporal IR-Net regularization preserves state_dict compatibility and supports --skip-day-night."""
    base_model = PhysicsGatedTemporalIRNet(26, 8, d_model=64)
    reg_model = PhysicsGatedTemporalIRNet(
        26,
        8,
        d_model=64,
        dropout=0.25,
        channel_dropout=0.10,
        plr_sigma=0.3,
        static_dropout=0.30,
    )
    assert list(base_model.state_dict().keys()) == list(reg_model.state_dict().keys())

    # Verify skip_day_night=True trains Single 24h cleanly with custom regularization overrides
    df = _deterministic_matrix(n_stations=4)
    matrix_path = tmp_path / "unified_pm25_matrix.parquet"
    df.to_parquet(matrix_path, index=False)

    res = run_dl_arch_benchmark(
        arch_key="temporal_ir_net",
        matrix_path=matrix_path,
        pollutant="pm25",
        providers=["Air4Thai"],
        feature_sets=["pure_satellite"],
        split_date="2026-01-01",
        cv=2,
        size_preset="compact",
        seq_len=5,
        epochs=2,
        batch_size=16,
        dropout=0.25,
        input_noise=0.03,
        skip_day_night=True,
        device="cpu",
        use_amp=False,
        num_workers=0,
        resume=False,
        models_root=tmp_path / "m_ir",
        report_dir=tmp_path / "r_ir",
    )
    combo = res["comparisons"]["pure_satellite__air4thai"]
    assert "single_24h" in combo and "day_night_split" not in combo
    assert np.isfinite(combo["single_24h"]["oot_all"]["mae"])
    assert res["config"]["dropout"] == 0.25
    assert res["config"]["input_noise"] == 0.03
