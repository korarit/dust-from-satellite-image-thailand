"""
Tests for L4 GPU-Resident Fast Loaders, TF32/Fused Optimizer Helpers,
Day/Night CLI Forwarding, and Parallel Subprocess Orchestration in `scripts/benchmark_dl_v2.py`.
"""

from __future__ import annotations

import sys
import threading
import time
from pathlib import Path

import numpy as np
import pytest
import torch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts import benchmark_dl_day_night as bdn
from scripts import benchmark_dl_v2 as bv2
from src.models.dl.common import configure_torch_fast_math, should_use_gpu_resident
from src.models.dl.datasets import (
    CausalSequenceDataset,
    CausalTimelineIndex,
    DeviceCausalSequenceLoader,
    DeviceTabularLoader,
    GPUTimelineStore,
    TabularDustDataset,
)
from src.models.dl.spatiotemporal_gnn import (
    DeviceSpatioTemporalLoader,
    GPUSpatioTemporalStore,
    SpatioTemporalGraphIndex,
    SpatioTemporalSatDataset,
)


def _torch_from_numpy_available() -> bool:
    try:
        torch.from_numpy(np.zeros(1, dtype=np.float32))
        return True
    except RuntimeError:
        return False


def test_device_causal_sequence_and_tabular_loaders_exact_parity() -> None:
    n, t, c_dyn, c_stat = 35, 5, 4, 3
    rng = np.random.default_rng(7)
    dyn_scaled = rng.normal(size=(n, c_dyn)).astype(np.float32)
    stat_scaled = rng.normal(size=(n, c_stat)).astype(np.float32)
    # Include genuine missing lookback slots (-1) on early rows and scattered historical slots
    lookback_idx = np.clip(np.arange(n)[:, None] - np.arange(t - 1, -1, -1)[None, :], -1, n - 1).astype(np.int32)
    lookback_idx[5:12, 1] = -1
    lookback_mask = (lookback_idx >= 0).astype(np.float32)
    lookback_mask[:, -1] = 1.0
    targets = np.arange(n, dtype=np.float32) + 10.0

    store = GPUTimelineStore(dyn_scaled, stat_scaled, lookback_idx, lookback_mask, targets, torch.device("cpu"))
    assert store.nbytes() > 0

    sample_idx = np.arange(n, dtype=np.int64)
    eval_loader = DeviceCausalSequenceLoader(
        store, sample_idx, batch_size=12, shuffle=False, training=False
    )
    assert len(eval_loader) == 3
    batches = list(eval_loader)
    assert sum(b[0].shape[0] for b in batches) == n

    x_dyn_all = np.asarray(torch.cat([b[0] for b in batches], dim=0).tolist(), dtype=np.float32)
    x_stat_all = np.asarray(torch.cat([b[1] for b in batches], dim=0).tolist(), dtype=np.float32)
    mask_all = np.asarray(torch.cat([b[2] for b in batches], dim=0).tolist(), dtype=np.float32)
    y_out = np.asarray(torch.cat([b[3] for b in batches], dim=0).tolist(), dtype=np.float32)

    # Exact element-wise parity against reference causal gather (including -1 masked slots -> 0.0)
    ref_x_dyn = dyn_scaled[np.maximum(lookback_idx, 0)] * lookback_mask[:, :, None]
    assert np.allclose(x_dyn_all, ref_x_dyn, atol=1e-6)
    assert np.allclose(x_stat_all, stat_scaled, atol=1e-6)
    assert np.allclose(mask_all, lookback_mask, atol=1e-6)
    assert np.allclose(y_out, targets, atol=1e-6)
    # Missing slots must be strictly zeroed
    assert np.all(x_dyn_all[lookback_idx < 0] == 0.0)

    if _torch_from_numpy_available():
        cpu_ds = CausalSequenceDataset(
            dyn_scaled, stat_scaled, lookback_idx, lookback_mask, targets, sample_idx, training=False
        )
        for i in (0, 5, 11, n - 1):
            c_dyn_i, c_stat_i, c_mask_i, c_y_i = cpu_ds[i]
            assert np.allclose(x_dyn_all[i], c_dyn_i.numpy(), atol=1e-6)
            assert np.allclose(x_stat_all[i], c_stat_i.numpy(), atol=1e-6)
            assert np.allclose(mask_all[i], c_mask_i.numpy(), atol=1e-6)
            assert np.isclose(y_out[i], float(c_y_i.item()), atol=1e-6)

    # Training with step_dropout must never drop current step (T-1) and must never mutate stored mask
    mask_before = store.lookback_mask.clone()
    tr_loader = DeviceCausalSequenceLoader(
        store, sample_idx, batch_size=10, shuffle=True,
        step_dropout=0.5, input_noise_std=0.05, training=True,
    )
    for x_dyn, x_stat, mask, y in tr_loader:
        assert torch.all(mask[:, -1] == 1.0)
        assert x_dyn.shape[1:] == (t, c_dyn)
        assert x_stat.shape[1:] == (c_stat,)
        assert y.shape[0] == x_dyn.shape[0]
    assert torch.equal(store.lookback_mask, mask_before)

    # Tabular loader exact element-wise parity
    x_cont = rng.normal(size=(n, 6)).astype(np.float32)
    x_bin = (rng.random((n, 2)) > 0.5).astype(np.float32)
    tab_eval = DeviceTabularLoader(x_cont, x_bin, targets, torch.device("cpu"), batch_size=16, shuffle=False)
    tab_batches = list(tab_eval)
    assert len(tab_eval) == 3
    xc_out = np.asarray(torch.cat([b[0] for b in tab_batches], dim=0).tolist(), dtype=np.float32)
    xb_out = np.asarray(torch.cat([b[1] for b in tab_batches], dim=0).tolist(), dtype=np.float32)
    yt_out = np.asarray(torch.cat([b[2] for b in tab_batches], dim=0).tolist(), dtype=np.float32)
    assert np.allclose(xc_out, x_cont, atol=1e-6)
    assert np.allclose(xb_out, x_bin, atol=1e-6)
    assert np.allclose(yt_out, targets, atol=1e-6)
    if _torch_from_numpy_available():
        cpu_tab = TabularDustDataset(x_cont, x_bin, targets)
        for i in (0, 17, n - 1):
            cc, cb, cy = cpu_tab[i]
            assert np.allclose(xc_out[i], cc.numpy(), atol=1e-6)
            assert np.allclose(xb_out[i], cb.numpy(), atol=1e-6)
            assert np.isclose(yt_out[i], float(cy.item()), atol=1e-6)


def test_device_spatiotemporal_loader_parity() -> None:
    n, t, c_dyn, c_stat, k, n_lags, n_stn = 24, 4, 3, 2, 3, 2, 4
    rng = np.random.default_rng(11)
    dyn_scaled = rng.normal(size=(n, c_dyn)).astype(np.float32)
    stat_scaled = rng.normal(size=(n, c_stat)).astype(np.float32)
    lookback_idx = np.clip(np.arange(n)[:, None] - np.arange(t - 1, -1, -1)[None, :], -1, n - 1).astype(np.int32)
    lookback_mask = (lookback_idx >= 0).astype(np.float32)
    lookback_mask[:, -1] = 1.0
    targets = np.arange(n, dtype=np.float32)

    nbr_idx = rng.integers(0, n, size=(n, k, n_lags), dtype=np.int32)
    nbr_idx[:, -1, 0] = -1  # missing neighbor lag slot
    nbr_mask = (nbr_idx >= 0).astype(np.float32)
    station_edge_feat = rng.normal(size=(n_stn, k, 6)).astype(np.float32)
    station_edge_valid = np.ones((n_stn, k), dtype=np.float32)
    station_edge_valid[2, -1] = 0.0  # missing edge for station 2
    row_station_idx = (np.arange(n, dtype=np.int32) % n_stn)

    tl = CausalTimelineIndex(
        dyn_raw=dyn_scaled, stat_raw=stat_scaled, targets=targets,
        lookback_indices=lookback_idx, lookback_mask=lookback_mask,
        orig_indices=np.arange(n, dtype=np.int64), inv_order=np.arange(n, dtype=np.int64),
        dynamic_cols=["c0", "c1", "c2"], static_cols=["s0", "s1"],
        seq_len=t, cadence_hours=3.0,
    )
    g_idx = SpatioTemporalGraphIndex(
        nbr_indices=nbr_idx,
        nbr_mask=nbr_mask,
        station_edge_feat=station_edge_feat,
        station_edge_valid=station_edge_valid,
        row_station_idx=row_station_idx,
        k_neighbors=k, n_lags=n_lags, max_dist_km=200.0,
    )
    store = GPUSpatioTemporalStore(dyn_scaled, stat_scaled, tl, g_idx, torch.device("cpu"))
    sample_idx = np.arange(n, dtype=np.int64)

    # 1) Exact element-wise eval parity (including -1 neighbor slots & edge_valid == 0 masking)
    eval_loader = DeviceSpatioTemporalLoader(store, sample_idx, batch_size=10, shuffle=False, training=False)
    eval_batches = list(eval_loader)
    assert len(eval_batches) == 3
    xd_out = np.asarray(torch.cat([b[0] for b in eval_batches], dim=0).tolist(), dtype=np.float32)
    xs_out = np.asarray(torch.cat([b[1] for b in eval_batches], dim=0).tolist(), dtype=np.float32)
    mk_out = np.asarray(torch.cat([b[2] for b in eval_batches], dim=0).tolist(), dtype=np.float32)
    xn_out = np.asarray(torch.cat([b[3] for b in eval_batches], dim=0).tolist(), dtype=np.float32)
    nm_out = np.asarray(torch.cat([b[4] for b in eval_batches], dim=0).tolist(), dtype=np.float32)
    ef_out = np.asarray(torch.cat([b[5] for b in eval_batches], dim=0).tolist(), dtype=np.float32)
    y_out = np.asarray(torch.cat([b[6] for b in eval_batches], dim=0).tolist(), dtype=np.float32)

    ref_xd = dyn_scaled[np.maximum(lookback_idx, 0)] * lookback_mask[:, :, None]
    ref_nm = nbr_mask * station_edge_valid[row_station_idx][:, :, None]
    ref_xn = dyn_scaled[np.maximum(nbr_idx, 0)] * ref_nm[:, :, :, None]
    ref_ef = station_edge_feat[row_station_idx]
    assert np.allclose(xd_out, ref_xd, atol=1e-6)
    assert np.allclose(xs_out, stat_scaled, atol=1e-6)
    assert np.allclose(mk_out, lookback_mask, atol=1e-6)
    assert np.allclose(nm_out, ref_nm, atol=1e-6)
    assert np.allclose(xn_out, ref_xn, atol=1e-6)
    assert np.allclose(ef_out, ref_ef, atol=1e-6)
    assert np.allclose(y_out, targets, atol=1e-6)
    assert np.all(xn_out[nbr_idx < 0] == 0.0)
    assert np.all(xn_out[row_station_idx == 2, -1] == 0.0)

    if _torch_from_numpy_available():
        cpu_st = SpatioTemporalSatDataset(
            dyn_scaled, stat_scaled, lookback_idx, lookback_mask, targets, g_idx, sample_idx, training=False
        )
        for i in (0, 2, 10, n - 1):
            c_xd, c_xs, c_mk, c_xn, c_nm, c_ef, c_y = cpu_st[i]
            assert np.allclose(xd_out[i], c_xd.numpy(), atol=1e-6)
            assert np.allclose(xs_out[i], c_xs.numpy(), atol=1e-6)
            assert np.allclose(mk_out[i], c_mk.numpy(), atol=1e-6)
            assert np.allclose(xn_out[i], c_xn.numpy(), atol=1e-6)
            assert np.allclose(nm_out[i], c_nm.numpy(), atol=1e-6)
            assert np.allclose(ef_out[i], c_ef.numpy(), atol=1e-6)
            assert np.isclose(y_out[i], float(c_y.item()), atol=1e-6)

    # 2) Training mode with dropout/noise preserves current step and never mutates store
    edge_valid_before = store.station_edge_valid.clone()
    tr_loader = DeviceSpatioTemporalLoader(
        store, sample_idx, batch_size=10, shuffle=True,
        step_dropout=0.2, nbr_dropout=0.25, input_noise_std=0.02, training=True,
    )
    batches = list(tr_loader)
    assert len(batches) == 3
    assert sum(b[6].shape[0] for b in batches) == n
    x_dyn, x_stat, mask, x_nbr, n_mask, edge_feat, y = batches[0]
    assert x_nbr.shape[1:] == (k, n_lags, c_dyn)
    assert n_mask.shape[1:] == (k, n_lags)
    assert edge_feat.shape[1:] == (k, 6)
    assert torch.all(mask[:, -1] == 1.0)
    assert torch.equal(store.station_edge_valid, edge_valid_before)


def test_cuda_helpers_cli_forwarding_and_v2_parallel_dispatch(tmp_path: Path, monkeypatch) -> None:
    cpu = torch.device("cpu")
    configure_torch_fast_math(cpu)
    assert should_use_gpu_resident(cpu, 1024) is False

    # 1) Day/Night v1 orchestrator CLI forwarding for --gpu-resident / --no-gpu-resident
    dn_default = bdn.parse_args(["--models", "01"])
    dn_on = bdn.parse_args(["--models", "01", "--gpu-resident"])
    dn_off = bdn.parse_args(["--models", "01", "--no-gpu-resident"])
    cmd_dn_def = bdn._build_subprocess_cmd("temporal_ir_net", dn_default)
    cmd_dn_on = bdn._build_subprocess_cmd("temporal_ir_net", dn_on)
    cmd_dn_off = bdn._build_subprocess_cmd("temporal_ir_net", dn_off)
    assert "--gpu-resident" not in cmd_dn_def and "--no-gpu-resident" not in cmd_dn_def
    assert "--gpu-resident" in cmd_dn_on
    assert "--no-gpu-resident" in cmd_dn_off

    # 2) V2 orchestrator CLI forwarding & parallel dispatch
    args = bv2.parse_args([
        "--models", "all", "--parallel", "2", "--gpu-resident", "--skip-single-24h",
        "--dir-data", str(tmp_path), "--dir-output", str(tmp_path),
    ])
    assert args.parallel == 2
    assert args.gpu_resident is True

    cmd_dl = bv2._build_v2_subprocess_cmd(bv2.V2_PIPELINE_SPECS["ir_pinball"], args, tmp_path, tmp_path)
    cmd_gbdt = bv2._build_v2_subprocess_cmd(bv2.V2_PIPELINE_SPECS["lag_gbdt"], args, tmp_path, tmp_path)
    assert "--gpu-resident" in cmd_dl
    assert "--gpu-resident" not in cmd_gbdt

    executed_calls = []

    def _fake_run(key, idx, total, args_in, m_root, r_root, stream_to_log_only=False, **kwargs):
        executed_calls.append((key, stream_to_log_only))
        return None

    monkeypatch.setattr(bv2, "_run_single_v2_pipeline", _fake_run)
    monkeypatch.setattr(bv2, "aggregate_v2_leaderboard", lambda **kw: {"ok": True})

    out = bv2.main([
        "--models", "all", "--parallel", "2", "--skip-single-24h",
        "--dir-data", str(tmp_path), "--dir-output", str(tmp_path),
    ])
    assert out["ok"] is True and out["failures"] == {}
    assert len(executed_calls) == 6
    assert executed_calls[-1] == ("lag_gbdt", False)
    dl_flags = {k: flg for k, flg in executed_calls[:-1]}
    assert all(flg is True for flg in dl_flags.values())

    # 3) Fail-fast under --parallel 2 cancels remaining queued tasks and skips lag_gbdt
    seen_cancel_events = []
    started_keys = []
    lock = threading.Lock()

    def _fake_fail_fast(key, idx, total, args_in, m_root, r_root, stream_to_log_only=False, cancel_event=None, **kwargs):
        if cancel_event is not None:
            seen_cancel_events.append(cancel_event)
            if cancel_event.is_set():
                return None
        with lock:
            started_keys.append(key)
        if key == "ir_pinball":
            return "boom"
        time.sleep(0.05)
        return None

    monkeypatch.setattr(bv2, "_run_single_v2_pipeline", _fake_fail_fast)
    with pytest.raises(RuntimeError, match="ir_pinball"):
        bv2.main([
            "--models", "all", "--parallel", "2", "--skip-single-24h",
            "--dir-data", str(tmp_path), "--dir-output", str(tmp_path),
        ])
    assert seen_cancel_events and seen_cancel_events[0].is_set()
    assert "lag_gbdt" not in started_keys
