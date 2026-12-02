"""
Deterministic Unit & End-to-End Tests for the Next-Gen v2 Suite (All 5 Directions):
  01b/c. Temporal IR-Net (Pinball / Hybrid loss variants under dl_v2/)
  05. VSN-TCN-Patch Hybrid (VSN + Dilated TCN + Patch Attention + IMHA)
  06. Cloud-Gated Selective-SSM / GRU + VSN
  07. 48h Causal Lag-Enriched GBDT (XGBoost + LightGBM Tweedie/L1)
  08. Spatio-Temporal Satellite Context GNN (ST-SatGNN, zero neighbor target leakage)
  Central: scripts/benchmark_dl_v2.py (Orchestrator + v2 Leaderboard + Hybrid DL/GBDT Stack)

Fast deterministic CPU execution (no network, no heavy data).
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.benchmark_dl_v2 import (
    V2_PIPELINE_KEYS,
    aggregate_v2_leaderboard,
    resolve_v2_models,
)
from src.models.dl import (
    CloudGatedSSMGRUDustNet,
    DL_ARCH_KEYS,
    DL_V2_ARCH_KEYS,
    VSNTCNPatchDustNet,
)
from src.models.dl.common import (
    compute_dust_dl_loss,
    count_parameters,
)
from src.models.dl.datasets import CausalTimelineIndex
from src.models.dl.spatiotemporal_gnn import (
    SpatioTemporalGraphIndex,
    SpatioTemporalSatGNN,
    run_st_gnn_benchmark,
)
from src.models.dl.trainer import run_dl_arch_benchmark
from src.models.lag_gbdt import (
    build_causal_lag_feature_matrix,
    run_lag_gbdt_benchmark,
)
from tests.test_dl_day_night_pipeline import _deterministic_matrix


def test_v1_registry_untouched_and_v2_aliases():
    """Ensures v1 DL_ARCH_KEYS remains strictly 4 models while v2 resolves all 5 directions."""
    assert len(DL_ARCH_KEYS) == 4
    assert set(DL_V2_ARCH_KEYS) == {"vsn_tcn_patch", "ssm_gru_vsn"}
    assert resolve_v2_models("all") == list(V2_PIPELINE_KEYS)
    assert resolve_v2_models("new4") == ["vsn_tcn_patch", "ssm_gru_vsn", "lag_gbdt", "st_sat_gnn"]
    assert resolve_v2_models("05,06,07,08") == ["vsn_tcn_patch", "ssm_gru_vsn", "lag_gbdt", "st_sat_gnn"]
    assert resolve_v2_models("ir_pinball,08") == ["ir_pinball", "st_sat_gnn"]


def test_v2_dl_architectures_forward_backward_and_budgets():
    """Verifies forward/backward pass, non-crossing quantiles, explainability, and lightweight budgets."""
    torch.manual_seed(42)
    B, T, C_dyn, C_stat = 6, 17, 26, 8
    K, L = 6, 4
    x_dyn = torch.randn(B, T, C_dyn)
    x_stat = torch.randn(B, C_stat)
    mask = torch.ones(B, T)
    mask[:, :4] = 0.0
    y = torch.linspace(10.0, 80.0, B)

    # 05. VSN-TCN-Patch Hybrid
    m5 = VSNTCNPatchDustNet(C_dyn, C_stat, d_model=64, d_vsn=32, head_mode="quantile")
    p5 = count_parameters(m5)
    assert 150_000 <= p5 <= 1_000_000
    out5, ex5 = m5(x_dyn, x_stat, mask, return_explain=True)
    assert out5.shape == (B, 3)
    assert torch.all(out5[:, 0] <= out5[:, 1]) and torch.all(out5[:, 1] <= out5[:, 2])
    assert ex5["dynamic_vsn_weights"].shape == (B, T, C_dyn + 1)
    assert ex5["temporal_attention"].shape == (B, T)
    compute_dust_dl_loss(out5, y, "pinball").backward()

    # 06. Cloud-Gated Selective-SSM / GRU + VSN
    m6 = CloudGatedSSMGRUDustNet(C_dyn, C_stat, d_model=64, d_vsn=32, d_state=16, head_mode="quantile")
    p6 = count_parameters(m6)
    assert 150_000 <= p6 <= 1_000_000
    out6, ex6 = m6(x_dyn, x_stat, mask, return_explain=True)
    assert out6.shape == (B, 3)
    assert torch.all(out6[:, 0] <= out6[:, 1]) and torch.all(out6[:, 1] <= out6[:, 2])
    assert ex6["dynamic_vsn_weights"].shape == (B, T, C_dyn + 1)
    assert ex6["temporal_attention"].shape == (B, T)
    compute_dust_dl_loss(out6, y, "pinball").backward()

    # 08. Spatio-Temporal Satellite GNN (ST-SatGNN)
    x_nbr = torch.randn(B, K, L, C_dyn)
    n_mask = torch.ones(B, K, L)
    n_mask[0, :, :] = 0.0  # Simulate an isolated offshore grid cell with 0 valid neighbors
    edge_feat = torch.randn(B, K, 6)
    m8 = SpatioTemporalSatGNN(C_dyn, C_stat, n_nbr_lags=L, d_model=96, head_mode="quantile")
    p8 = count_parameters(m8)
    assert 150_000 <= p8 <= 1_200_000
    out8, ex8 = m8(x_dyn, x_stat, mask, x_nbr, n_mask, edge_feat, return_explain=True)
    assert out8.shape == (B, 3)
    assert torch.all(torch.isfinite(out8))
    assert torch.all(out8[:, 0] <= out8[:, 1]) and torch.all(out8[:, 1] <= out8[:, 2])
    assert ex8["spatial_attention"].shape == (B, K)
    assert torch.allclose(ex8["spatial_attention"][0], torch.zeros(K))
    compute_dust_dl_loss(out8, y, "pinball").backward()


def test_causal_lag_features_and_st_graph_strict_causality():
    """Verifies both 48h Lag-GBDT features and ST-SatGNN neighbor indices obey strict causality."""
    df = _deterministic_matrix(n_stations=4)
    cols = ["bt_b13", "bt_b15", "btd_15_13", "cloud_occluded_flag", "elevation_m"]
    tl = CausalTimelineIndex.build(df, dynamic_cols=cols, static_cols=["elevation_m"], target_col="observed_pm25", seq_len=5, cadence_hours=3.0)

    # 07 Lag features
    tl_pos = tl.map_orig_positions_to_timeline(np.arange(len(df)))
    X_lag, feat_names = build_causal_lag_feature_matrix(df, tl, tl_pos, base_feature_cols=cols)
    assert X_lag.shape[0] == len(df)
    assert X_lag.shape[1] > len(cols)
    assert "lag_obs_cov_48h" in feat_names
    assert not any("observed_pm" in f for f in feat_names)

    # 08 ST-Graph causality: every valid neighbor index must have timestamp <= current row timestamp
    graph = SpatioTemporalGraphIndex.build(df, tl, k_neighbors=3, max_dist_km=500.0, nbr_lag_hours=(6.0, 0.0))
    ts_sorted = (pd.to_datetime(df["timestamp"], utc=True).astype("int64") // 1_000_000_000).to_numpy()[tl.orig_indices]
    valid = graph.nbr_indices >= 0
    assert valid.any()
    cur_ts_bcast = np.broadcast_to(ts_sorted[:, None, None], graph.nbr_indices.shape)
    nbr_ts = ts_sorted[np.maximum(graph.nbr_indices, 0)]
    assert np.all(nbr_ts[valid] <= cur_ts_bcast[valid])


def test_end_to_end_v2_suite_and_hybrid_dl_gbdt_stack(tmp_path: Path):
    """
    Runs all 5 v2 directions (ir_pinball, 05_vsn_tcn_patch, 06_ssm_gru_vsn, 07_lag_gbdt, 08_st_sat_gnn)
    end-to-end on synthetic CPU data and verifies unified v2 Leaderboard + Hybrid DL/GBDT stacking.
    """
    df = _deterministic_matrix(n_stations=4)
    matrix_path = tmp_path / "unified_pm25_matrix.parquet"
    df.to_parquet(matrix_path, index=False)

    v2_models = tmp_path / "models" / "dl_v2"
    v2_reports = tmp_path / "reports" / "dl_v2"

    # Dir 1: Temporal IR-Net with Pinball loss (Single 24h)
    run_dl_arch_benchmark(
        arch_key="temporal_ir_net",
        matrix_path=matrix_path,
        pollutant="pm25",
        providers=["Air4Thai"],
        feature_sets=["pure_satellite"],
        cv=2,
        loss_name="pinball",
        size_preset="compact",
        seq_len=5,
        epochs=2,
        batch_size=16,
        skip_day_night=True,
        device="cpu",
        use_amp=False,
        num_workers=0,
        models_root=v2_models / "ir_pinball",
        report_dir=v2_reports / "ir_pinball",
    )

    # Dir 2 & 3: 05 VSN-TCN-Patch + 06 SSM-GRU-VSN
    for key in ("vsn_tcn_patch", "ssm_gru_vsn"):
        run_dl_arch_benchmark(
            arch_key=key,
            matrix_path=matrix_path,
            pollutant="pm25",
            providers=["Air4Thai"],
            feature_sets=["pure_satellite"],
            cv=2,
            size_preset="compact",
            seq_len=5,
            epochs=2,
            batch_size=16,
            skip_day_night=True,
            device="cpu",
            use_amp=False,
            num_workers=0,
            models_root=v2_models / key,
            report_dir=v2_reports / key,
        )

    # Dir 4: 07 48h Lag-Enriched GBDT
    run_lag_gbdt_benchmark(
        matrix_path=matrix_path,
        pollutant="pm25",
        providers=["Air4Thai"],
        feature_sets=["pure_satellite"],
        cv=2,
        seq_len=5,
        n_estimators=20,
        models_root=v2_models / "lag_gbdt",
        report_dir=v2_reports / "lag_gbdt",
    )

    # Dir 5: 08 Spatio-Temporal Satellite GNN
    run_st_gnn_benchmark(
        matrix_path=matrix_path,
        pollutant="pm25",
        providers=["Air4Thai"],
        feature_sets=["pure_satellite"],
        cv=2,
        size_preset="compact",
        seq_len=5,
        k_neighbors=3,
        max_dist_km=500.0,
        epochs=2,
        batch_size=16,
        device="cpu",
        use_amp=False,
        num_workers=0,
        models_root=v2_models / "st_sat_gnn",
        report_dir=v2_reports / "st_sat_gnn",
    )

    # Aggregate into v2 Master Leaderboard + Hybrid DL + Lag-GBDT Meta-Stacks
    lb = aggregate_v2_leaderboard(
        pollutant="pm25",
        v2_reports_root=v2_reports,
        v2_models_root=v2_models,
        v1_reports_root=tmp_path / "nonexistent_v1_rep",
        v1_models_root=tmp_path / "nonexistent_v1_mod",
        core4_report_path=tmp_path / "nonexistent_c4.json",
    )
    assert set(lb["sources_found"].keys()) == {
        "ir_pinball",
        "vsn_tcn_patch",
        "ssm_gru_vsn",
        "lag_gbdt",
        "st_sat_gnn",
    }
    labels = [b["model_label"] for b in lb["meta_blends"]]
    assert any("v2 DL-Only RegBlend" in lbl for lbl in labels)
    assert any("Hybrid DL + Lag-GBDT RegBlend" in lbl for lbl in labels)
    assert any("Hybrid DL + Lag-GBDT NNLS" in lbl for lbl in labels)
    assert Path(lb["report_paths"]["md"]).exists()
    assert Path(lb["report_paths"]["csv"]).exists()
    assert Path(lb["report_paths"]["json"]).exists()
