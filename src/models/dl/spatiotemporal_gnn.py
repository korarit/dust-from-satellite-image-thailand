"""
08. Spatio-Temporal Satellite Context GNN (ST-SatGNN)
(48h Causal Self-Station TCN + Edge-Conditioned Upwind Spatial Satellite Graph Attention)

Motivation from 2026-12-1 Benchmark Report:
  - All v1 models (Core-4 ML and DL 01..04) operate on a single isolated station's timeline
    with only 3x3 / rad3 local scalar texture, blind to regional smoke plume transport
    across 20–250 km (e.g., northern hotspots advecting downwind into valleys/basins).
  - ST-SatGNN builds a 100% Zero-Leakage Spatio-Temporal k-NN Satellite Graph directly from
    `unified_pm25_matrix.parquet`:
      * STRICTLY ZERO neighbor target history (observed PM2.5/PM10 NEVER enters neighbor nodes).
      * Neighbor nodes carry ONLY causal multi-lag satellite IR & weather features
        at [t-24h, t-12h, t-6h, t] + relative geometry [dx, dy, dist, sin_az, cos_az, d_elev].
      * Edge-Conditioned Spatial Graph Attention (GATv2-style) learns upwind advection &
        mountain-basin trapping with a zero-initialized residual gate (safely degrades to
        self-station prediction for isolated/offshore grid cells with 0 valid neighbors).
      * RAM-safe int32 index tables (~60 MB for 311k rows) + Colab crash-safe fold resume.
"""

from __future__ import annotations

import argparse
import json
import logging
import math
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple, Union

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F
from scipy.spatial import cKDTree
from torch.utils.data import DataLoader, Dataset

from src.config.paths import (
    configure_paths,
    ensure_directories,
    get_models_dir,
    get_reports_dir,
)
from src.features.feature_matrix_builder import (
    ECMWF_BONUS_FEATURE_COLUMNS,
    ECMWF_DERIVED_FEATURE_COLUMNS,
    HOTSPOT_FEATURE_COLUMNS,
    attach_ecmwf_derived_features,
    resolve_active_feature_columns,
    resolve_dataset_providers,
)
from src.models.dl.common import (
    DEFAULT_QUANTILES,
    DustOutputHead,
    FoldFeatureScaler,
    PeriodicNumericalEmbedding,
    compute_dust_dl_loss,
    configure_torch_fast_math,
    count_parameters,
    extract_point_and_aux_predictions,
    resolve_amp_dtype,
    resolve_device,
    set_deterministic_seed,
    should_use_gpu_resident,
    split_feature_roles,
)
from src.models.dl.datasets import (
    CausalTimelineIndex,
    _safe_from_numpy,
    build_scaled_timeline_arrays,
    get_timestamp_utc_series,
    resolve_station_series,
)
from src.models.dl.temporal_ir_net import (
    MaskedTemporalAttentionPool,
    ResidualDilatedTCNBlock,
)
from src.models.dl.trainer import (
    AUTHORIZED_PROVIDERS,
    FEATURE_SET_MAP,
    _build_oot_timeline_with_history,
    _build_optimizer,
    _build_warmup_cosine_scheduler,
    _release_memory,
    _resolve_dataloader_mp_kwargs,
    _safe_torch_load,
    _save_prediction_parquet,
    _shutdown_dataloader,
    assign_day_night_mask,
    compute_full_slice_metrics,
    derive_groups,
    filter_provider,
    make_cv_splits,
    resolve_matrix_path,
)

logger = logging.getLogger("STSatGNN")

DEFAULT_NBR_LAG_HOURS: Tuple[float, ...] = (24.0, 12.0, 6.0, 0.0)


# ==============================================================================
# RAM-SAFE SPATIO-TEMPORAL K-NN SATELLITE GRAPH INDEX & DATASET
# ==============================================================================

def _extract_xy_km(df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
    """Extracts planar (x_km, y_km) coordinates from utm_x/utm_y or lat/lon fallback."""
    if "utm_x" in df.columns and "utm_y" in df.columns:
        ux = pd.to_numeric(df["utm_x"], errors="coerce").to_numpy(dtype=np.float64)
        uy = pd.to_numeric(df["utm_y"], errors="coerce").to_numpy(dtype=np.float64)
        if np.isfinite(ux).mean() > 0.9 and np.isfinite(uy).mean() > 0.9:
            return ux / 1000.0, uy / 1000.0
    if "lat" in df.columns and "lon" in df.columns:
        lat = pd.to_numeric(df["lat"], errors="coerce").to_numpy(dtype=np.float64)
        lon = pd.to_numeric(df["lon"], errors="coerce").to_numpy(dtype=np.float64)
        lat0 = float(np.nanmedian(lat)) if np.isfinite(lat).any() else 15.0
        x_km = lon * 111.32 * math.cos(math.radians(lat0))
        y_km = lat * 110.574
        return x_km, y_km
    return np.zeros(len(df), dtype=np.float64), np.zeros(len(df), dtype=np.float64)


@dataclass
class SpatioTemporalGraphIndex:
    """
    RAM-safe spatial-temporal index pairing each row in a CausalTimelineIndex with
    K nearest surrounding spatial grid/station locations at L causal lag timestamps.

    ZERO target values are ever indexed through `nbr_indices`.
    """

    nbr_indices: np.ndarray      # (N, K, L) int32 timeline positions (-1 if missing)
    nbr_mask: np.ndarray         # (N, K, L) float32 (1.0 present, 0.0 missing)
    station_edge_feat: np.ndarray  # (S, K, 6) float32 [dx, dy, dist, sin_az, cos_az, d_elev]
    station_edge_valid: np.ndarray  # (S, K) float32 (1.0 valid neighbor within max_dist_km)
    row_station_idx: np.ndarray  # (N,) int32 station index in [0..S-1] for each timeline row
    k_neighbors: int
    n_lags: int
    max_dist_km: float

    @classmethod
    def build(
        cls,
        df: pd.DataFrame,
        timeline: CausalTimelineIndex,
        k_neighbors: int = 6,
        max_dist_km: float = 250.0,
        nbr_lag_hours: Sequence[float] = DEFAULT_NBR_LAG_HOURS,
        tolerance_hours: float = 1.5,
    ) -> "SpatioTemporalGraphIndex":
        n = len(df)
        k = max(1, int(k_neighbors))
        lags = tuple(float(h) for h in nbr_lag_hours)
        n_lags = len(lags)
        if n == 0:
            return cls(
                nbr_indices=np.full((0, k, n_lags), -1, dtype=np.int32),
                nbr_mask=np.zeros((0, k, n_lags), dtype=np.float32),
                station_edge_feat=np.zeros((0, k, 6), dtype=np.float32),
                station_edge_valid=np.zeros((0, k), dtype=np.float32),
                row_station_idx=np.zeros((0,), dtype=np.int32),
                k_neighbors=k,
                n_lags=n_lags,
                max_dist_km=float(max_dist_km),
            )

        # Align metadata to timeline's sorted row order (orig_indices)
        order = timeline.orig_indices
        ts_sec = (get_timestamp_utc_series(df).astype("int64") // 1_000_000_000).to_numpy(dtype=np.int64)[order]
        stations = resolve_station_series(df).to_numpy()[order]
        x_km, y_km = _extract_xy_km(df)
        x_km = x_km[order]
        y_km = y_km[order]
        if "elevation_m" in df.columns:
            elev = pd.to_numeric(df["elevation_m"], errors="coerce").fillna(0.0).to_numpy(dtype=np.float64)[order]
        else:
            elev = np.zeros(n, dtype=np.float64)

        # Contiguous station slices in timeline order
        if n > 1:
            change_pts = np.flatnonzero(stations[1:] != stations[:-1]) + 1
            starts = np.concatenate(([0], change_pts))
            ends = np.concatenate((change_pts, [n]))
        else:
            starts = np.array([0], dtype=np.int64)
            ends = np.array([n], dtype=np.int64)

        n_stn = len(starts)
        row_station_idx = np.empty(n, dtype=np.int32)
        stn_xy = np.zeros((n_stn, 2), dtype=np.float64)
        stn_elev = np.zeros(n_stn, dtype=np.float64)
        for s_i, (s, e) in enumerate(zip(starts, ends)):
            row_station_idx[s:e] = s_i
            stn_xy[s_i, 0] = float(np.nanmedian(x_km[s:e])) if np.isfinite(x_km[s:e]).any() else 0.0
            stn_xy[s_i, 1] = float(np.nanmedian(y_km[s:e])) if np.isfinite(y_km[s:e]).any() else 0.0
            stn_elev[s_i] = float(np.nanmedian(elev[s:e])) if np.isfinite(elev[s:e]).any() else 0.0

        # Static spatial k-NN graph over stations (excluding self)
        stn_nbr_ids = np.full((n_stn, k), -1, dtype=np.int32)
        stn_edge_feat = np.zeros((n_stn, k, 6), dtype=np.float32)
        stn_edge_valid = np.zeros((n_stn, k), dtype=np.float32)

        if n_stn > 1:
            tree = cKDTree(stn_xy)
            q_k = min(n_stn, k + 1)
            dists, idxs = tree.query(stn_xy, k=q_k)
            if q_k == 1:
                dists = dists[:, None]
                idxs = idxs[:, None]
            dist_scale = max(float(max_dist_km), 1.0)
            for s_i in range(n_stn):
                slot = 0
                for d_val, n_id in zip(dists[s_i], idxs[s_i]):
                    n_id_int = int(n_id)
                    if n_id_int == s_i or not np.isfinite(d_val):
                        continue
                    if d_val > max_dist_km or d_val < 1e-6:
                        continue
                    dx = stn_xy[n_id_int, 0] - stn_xy[s_i, 0]
                    dy = stn_xy[n_id_int, 1] - stn_xy[s_i, 1]
                    az = math.atan2(dx, dy)  # meteorological bearing (0=N, pi/2=E)
                    d_el = stn_elev[n_id_int] - stn_elev[s_i]
                    stn_nbr_ids[s_i, slot] = n_id_int
                    stn_edge_feat[s_i, slot] = [
                        dx / dist_scale,
                        dy / dist_scale,
                        d_val / dist_scale,
                        math.sin(az),
                        math.cos(az),
                        np.clip(d_el / 1000.0, -3.0, 3.0),
                    ]
                    stn_edge_valid[s_i, slot] = 1.0
                    slot += 1
                    if slot >= k:
                        break

        # Build causal multi-lag neighbor timeline lookup (N, K, L)
        nbr_indices = np.full((n, k, n_lags), -1, dtype=np.int32)
        nbr_mask = np.zeros((n, k, n_lags), dtype=np.float32)
        lag_sec = np.array([int(round(h * 3600.0)) for h in lags], dtype=np.int64)
        tol_sec = int(round(tolerance_hours * 3600.0))

        for s_i in range(n_stn):
            s_a, e_a = int(starts[s_i]), int(ends[s_i])
            cur_ts = ts_sec[s_a:e_a]  # (M_a,)
            query_mat = cur_ts[:, None] - lag_sec[None, :]  # (M_a, L)
            cur_ts_col = cur_ts[:, None]

            for slot in range(k):
                n_id = int(stn_nbr_ids[s_i, slot])
                if n_id < 0:
                    continue
                s_b, e_b = int(starts[n_id]), int(ends[n_id])
                nbr_ts = ts_sec[s_b:e_b]
                m_b = e_b - s_b
                if m_b == 0:
                    continue

                pos_r = np.searchsorted(nbr_ts, query_mat, side="left")
                pos_l = np.clip(pos_r - 1, 0, m_b - 1)
                pos_r_c = np.clip(pos_r, 0, m_b - 1)

                ts_l = nbr_ts[pos_l]
                ts_r = nbr_ts[pos_r_c]

                # Strict causality: neighbor observation timestamp must be <= current timestamp
                val_l = (ts_l <= cur_ts_col) & (np.abs(ts_l - query_mat) <= tol_sec)
                val_r = (ts_r <= cur_ts_col) & (np.abs(ts_r - query_mat) <= tol_sec)

                err_l = np.where(val_l, np.abs(ts_l - query_mat), np.iinfo(np.int64).max)
                err_r = np.where(val_r, np.abs(ts_r - query_mat), np.iinfo(np.int64).max)

                use_r = err_r < err_l
                chosen = np.where(use_r, pos_r_c, pos_l)
                chosen_val = val_l | val_r

                nbr_indices[s_a:e_a, slot, :] = np.where(chosen_val, chosen + s_b, -1).astype(np.int32)
                nbr_mask[s_a:e_a, slot, :] = chosen_val.astype(np.float32)

        return cls(
            nbr_indices=nbr_indices,
            nbr_mask=nbr_mask,
            station_edge_feat=stn_edge_feat,
            station_edge_valid=stn_edge_valid,
            row_station_idx=row_station_idx,
            k_neighbors=k,
            n_lags=n_lags,
            max_dist_km=float(max_dist_km),
        )


class SpatioTemporalSatDataset(Dataset):
    """
    RAM-safe PyTorch Dataset returning self-station 48h causal sequence +
    K spatial neighbors' multi-lag causal satellite features + edge geometry.
    """

    def __init__(
        self,
        dyn_scaled: np.ndarray,
        stat_scaled: np.ndarray,
        lookback_indices: np.ndarray,
        lookback_mask: np.ndarray,
        targets: np.ndarray,
        graph_index: SpatioTemporalGraphIndex,
        sample_timeline_indices: np.ndarray,
        step_dropout: float = 0.0,
        nbr_dropout: float = 0.0,
        input_noise_std: float = 0.0,
        training: bool = False,
    ) -> None:
        self.dyn_scaled = np.ascontiguousarray(dyn_scaled, dtype=np.float32)
        self.stat_scaled = np.ascontiguousarray(stat_scaled, dtype=np.float32)
        self.lookback_indices = np.ascontiguousarray(lookback_indices, dtype=np.int32)
        self.lookback_mask = np.ascontiguousarray(lookback_mask, dtype=np.float32)
        self.targets = np.ascontiguousarray(targets, dtype=np.float32)
        self.nbr_indices = graph_index.nbr_indices
        self.nbr_mask = graph_index.nbr_mask
        self.station_edge_feat = graph_index.station_edge_feat
        self.station_edge_valid = graph_index.station_edge_valid
        self.row_station_idx = graph_index.row_station_idx
        self.sample_indices = np.ascontiguousarray(sample_timeline_indices, dtype=np.int64)
        self.step_dropout = float(step_dropout)
        self.nbr_dropout = float(nbr_dropout)
        self.input_noise_std = float(input_noise_std)
        self.training = bool(training)

    def __len__(self) -> int:
        return int(self.sample_indices.shape[0])

    def __getitem__(
        self, idx: int
    ) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
        row = int(self.sample_indices[idx])

        # 1) Self 48h causal sequence
        seq_idx = self.lookback_indices[row]
        mask = self.lookback_mask[row].copy()
        x_dyn = self.dyn_scaled[np.maximum(seq_idx, 0)]
        if self.training and self.step_dropout > 0.0 and mask.shape[0] > 1:
            drop = np.random.random(mask.shape[0] - 1) < self.step_dropout
            mask[:-1] = np.where(drop, 0.0, mask[:-1])
        if self.training and self.input_noise_std > 0.0:
            x_dyn = x_dyn + np.random.normal(0.0, self.input_noise_std, size=x_dyn.shape).astype(np.float32)
        x_dyn *= mask[:, None]
        x_stat = self.stat_scaled[row]

        # 2) Neighbor multi-lag causal satellite features (ZERO target history!)
        n_idx = self.nbr_indices[row]       # (K, L)
        n_mask = self.nbr_mask[row].copy()  # (K, L)
        s_i = int(self.row_station_idx[row])
        edge_feat = self.station_edge_feat[s_i].copy()    # (K, 6)
        edge_valid = self.station_edge_valid[s_i].copy()  # (K,)

        if self.training and self.nbr_dropout > 0.0:
            drop_n = np.random.random(edge_valid.shape[0]) < self.nbr_dropout
            edge_valid = np.where(drop_n, 0.0, edge_valid)

        n_mask *= edge_valid[:, None]
        x_nbr = self.dyn_scaled[np.maximum(n_idx, 0)]  # (K, L, C_dyn)
        if self.training and self.input_noise_std > 0.0:
            x_nbr = x_nbr + np.random.normal(0.0, self.input_noise_std, size=x_nbr.shape).astype(np.float32)
        x_nbr *= n_mask[:, :, None]

        y = self.targets[row]
        return (
            torch.from_numpy(x_dyn),
            torch.from_numpy(x_stat),
            torch.from_numpy(mask),
            torch.from_numpy(x_nbr),
            torch.from_numpy(n_mask),
            torch.from_numpy(edge_feat),
            torch.tensor(y, dtype=torch.float32),
        )


class GPUSpatioTemporalStore:
    """
    Holds scaled timeline + ST-SatGNN neighbor index tables on GPU VRAM once per fold
    (~0.6-0.9 GB total VRAM), eliminating CPU DataLoader starvation on L4/A100.
    """

    def __init__(
        self,
        dyn_scaled: np.ndarray,
        stat_scaled: np.ndarray,
        timeline: CausalTimelineIndex,
        graph_index: SpatioTemporalGraphIndex,
        device: torch.device,
    ) -> None:
        self.device = device
        self.dyn_scaled = _safe_from_numpy(np.asarray(dyn_scaled, dtype=np.float32), torch.float32).to(device)
        self.stat_scaled = _safe_from_numpy(np.asarray(stat_scaled, dtype=np.float32), torch.float32).to(device)
        self.safe_lookback_idx = _safe_from_numpy(
            np.maximum(np.asarray(timeline.lookback_indices, dtype=np.int32), 0), torch.int32
        ).to(device)
        self.lookback_mask = _safe_from_numpy(np.asarray(timeline.lookback_mask, dtype=np.float32), torch.float32).to(device)
        self.targets = _safe_from_numpy(np.asarray(timeline.targets, dtype=np.float32), torch.float32).to(device)

        self.safe_nbr_idx = _safe_from_numpy(
            np.maximum(np.asarray(graph_index.nbr_indices, dtype=np.int32), 0), torch.int32
        ).to(device)
        self.nbr_mask = _safe_from_numpy(np.asarray(graph_index.nbr_mask, dtype=np.float32), torch.float32).to(device)
        self.station_edge_feat = _safe_from_numpy(
            np.asarray(graph_index.station_edge_feat, dtype=np.float32), torch.float32
        ).to(device)
        self.station_edge_valid = _safe_from_numpy(
            np.asarray(graph_index.station_edge_valid, dtype=np.float32), torch.float32
        ).to(device)
        self.row_station_idx = _safe_from_numpy(
            np.asarray(graph_index.row_station_idx, dtype=np.int32), torch.int32
        ).to(device)

    @staticmethod
    def estimate_bytes(
        dyn_scaled: np.ndarray,
        stat_scaled: np.ndarray,
        timeline: CausalTimelineIndex,
        graph_index: SpatioTemporalGraphIndex,
    ) -> int:
        return (
            int(dyn_scaled.nbytes)
            + int(stat_scaled.nbytes)
            + int(timeline.lookback_indices.size) * 4
            + int(timeline.lookback_mask.nbytes)
            + int(timeline.targets.nbytes)
            + int(graph_index.nbr_indices.size) * 4
            + int(graph_index.nbr_mask.nbytes)
            + int(graph_index.station_edge_feat.nbytes)
            + int(graph_index.station_edge_valid.nbytes)
            + int(graph_index.row_station_idx.nbytes)
        )

    def nbytes(self) -> int:
        return sum(
            t.numel() * t.element_size()
            for t in (
                self.dyn_scaled, self.stat_scaled, self.safe_lookback_idx, self.lookback_mask, self.targets,
                self.safe_nbr_idx, self.nbr_mask, self.station_edge_feat, self.station_edge_valid, self.row_station_idx,
            )
        )


class DeviceSpatioTemporalLoader:
    """Drop-in GPU-resident batch generator matching `DataLoader(SpatioTemporalSatDataset)`."""

    def __init__(
        self,
        store: GPUSpatioTemporalStore,
        sample_timeline_indices: np.ndarray,
        batch_size: int = 512,
        shuffle: bool = False,
        step_dropout: float = 0.0,
        nbr_dropout: float = 0.0,
        input_noise_std: float = 0.0,
        training: bool = False,
    ) -> None:
        self.store = store
        self.device = store.device
        self.sample_indices = _safe_from_numpy(
            np.asarray(sample_timeline_indices, dtype=np.int64), torch.int64
        ).to(self.device)
        self.batch_size = max(1, int(batch_size))
        self.shuffle = bool(shuffle)
        self.step_dropout = float(step_dropout)
        self.nbr_dropout = float(nbr_dropout)
        self.input_noise_std = float(input_noise_std)
        self.training = bool(training)

    def __len__(self) -> int:
        n = int(self.sample_indices.shape[0])
        return max(1, math.ceil(n / self.batch_size)) if n > 0 else 0

    def __iter__(
        self,
    ) -> Iterator[Tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]]:
        n = int(self.sample_indices.shape[0])
        if n == 0:
            return
        if self.shuffle:
            perm = torch.randperm(n, device=self.device)
            idx_all = self.sample_indices[perm]
        else:
            idx_all = self.sample_indices

        st = self.store
        bs = self.batch_size
        do_step_drop = self.training and self.step_dropout > 0.0 and st.lookback_mask.shape[1] > 1
        do_nbr_drop = self.training and self.nbr_dropout > 0.0
        do_noise = self.training and self.input_noise_std > 0.0

        for start in range(0, n, bs):
            b_rows = idx_all[start : start + bs]
            x_dyn = st.dyn_scaled[st.safe_lookback_idx[b_rows].long()]  # (B, T, C_dyn)
            mask = st.lookback_mask[b_rows]
            if do_step_drop:
                mask = mask.clone()
                keep = torch.rand((mask.shape[0], mask.shape[1] - 1), device=self.device) >= self.step_dropout
                mask[:, :-1] = mask[:, :-1] * keep.to(mask.dtype)
            if do_noise:
                x_dyn = x_dyn + torch.randn_like(x_dyn) * self.input_noise_std
            x_dyn = x_dyn * mask.unsqueeze(-1)
            x_stat = st.stat_scaled[b_rows]

            s_i = st.row_station_idx[b_rows].long()
            edge_feat = st.station_edge_feat[s_i]
            edge_valid = st.station_edge_valid[s_i]
            if do_nbr_drop:
                keep_n = torch.rand(edge_valid.shape, device=self.device) >= self.nbr_dropout
                edge_valid = edge_valid * keep_n.to(edge_valid.dtype)

            n_mask = st.nbr_mask[b_rows] * edge_valid.unsqueeze(-1)
            x_nbr = st.dyn_scaled[st.safe_nbr_idx[b_rows].long()]  # (B, K, L, C_dyn)
            if do_noise:
                x_nbr = x_nbr + torch.randn_like(x_nbr) * self.input_noise_std
            x_nbr = x_nbr * n_mask.unsqueeze(-1)
            y = st.targets[b_rows]
            yield x_dyn, x_stat, mask, x_nbr, n_mask, edge_feat, y


# ==============================================================================
# SPATIO-TEMPORAL SATELLITE GNN ARCHITECTURE (ST-SatGNN)
# ==============================================================================

class EdgeConditionedSpatialAttention(nn.Module):
    """
    GATv2-style Edge-Conditioned Cross-Attention from self-station temporal state
    to K spatial neighbors conditioned on [dx, dy, dist, sin_az, cos_az, d_elev].
    Returns (spatial_context: (B, D), spatial_attn: (B, K)).
    """

    def __init__(
        self,
        d_model: int = 96,
        edge_dim: int = 6,
        n_heads: int = 4,
        dropout: float = 0.20,
    ) -> None:
        super().__init__()
        if d_model % n_heads != 0:
            raise ValueError(f"d_model ({d_model}) must be divisible by n_heads ({n_heads})")
        self.d_model = int(d_model)
        self.n_heads = int(n_heads)
        self.d_head = d_model // n_heads

        self.edge_mlp = nn.Sequential(
            nn.Linear(edge_dim, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Linear(d_model, d_model),
        )
        self.q_proj = nn.Linear(d_model, d_model)
        self.k_proj = nn.Linear(2 * d_model, d_model)
        self.v_proj = nn.Linear(2 * d_model, d_model)
        self.out_proj = nn.Linear(d_model, d_model)
        self.attn_drop = nn.Dropout(dropout)

    def forward(
        self,
        h_self: torch.Tensor,
        h_nbr: torch.Tensor,
        edge_feat: torch.Tensor,
        nbr_valid: torch.Tensor,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        # h_self: (B, D), h_nbr: (B, K, D), edge_feat: (B, K, 6), nbr_valid: (B, K)
        bsz, k, _ = h_nbr.shape
        e_emb = self.edge_mlp(edge_feat)  # (B, K, D)
        nbr_edge = torch.cat([h_nbr, e_emb], dim=-1)  # (B, K, 2D)

        q = self.q_proj(h_self).view(bsz, 1, self.n_heads, self.d_head).transpose(1, 2)  # (B, H, 1, Dh)
        k_t = self.k_proj(nbr_edge).view(bsz, k, self.n_heads, self.d_head).transpose(1, 2)  # (B, H, K, Dh)
        v_t = self.v_proj(nbr_edge).view(bsz, k, self.n_heads, self.d_head).transpose(1, 2)  # (B, H, K, Dh)

        scores = torch.matmul(q, k_t.transpose(-2, -1)) / math.sqrt(self.d_head)  # (B, H, 1, K)
        valid_f = (nbr_valid > 0.5).to(dtype=scores.dtype)  # (B, K)
        any_valid_f = (valid_f.sum(dim=-1, keepdim=True) > 0.5).to(dtype=scores.dtype)  # (B, 1)
        safe_valid_f = valid_f + (1.0 - any_valid_f) * (1.0 - valid_f)

        scores = scores * safe_valid_f[:, None, None, :] + (-1e4) * (1.0 - safe_valid_f[:, None, None, :])
        attn = torch.softmax(scores, dim=-1)  # (B, H, 1, K)
        attn_out = torch.matmul(self.attn_drop(attn), v_t)  # (B, H, 1, Dh)
        ctx = attn_out.transpose(1, 2).reshape(bsz, self.d_model)  # (B, D)
        ctx = self.out_proj(ctx)

        # If a grid cell has ZERO valid spatial neighbors (e.g. offshore), zero out spatial residual
        ctx = ctx * any_valid_f
        attn_mean = attn.mean(dim=1).squeeze(1) * any_valid_f  # (B, K)
        return ctx, attn_mean


class SpatioTemporalSatGNN(nn.Module):
    """
    08. Spatio-Temporal Satellite Context GNN (ST-SatGNN).

    Combines:
      1. Self-station 48h Causal Dilated 1D-TCN + Masked Temporal Attention + PLR Static FiLM
      2. Multi-lag Causal Spatial Neighbor Satellite Encoder (K=6 neighbors x L=4 lags)
      3. Edge-Conditioned Spatial Graph Attention (GATv2) with zero-init gated residual fusion
      4. Non-Crossing Multi-Quantile [P10, P50, P90] (default) or Point output head
    """

    def __init__(
        self,
        n_dyn_features: int,
        n_stat_features: int,
        n_nbr_lags: int = 4,
        d_model: int = 96,
        dilations: Sequence[int] = (1, 2, 4),
        kernel_size: int = 3,
        n_heads: int = 4,
        dropout: float = 0.20,
        channel_dropout: float = 0.08,
        plr_frequencies: int = 8,
        plr_dim: int = 12,
        static_hidden: int = 96,
        head_mode: str = "quantile",
        quantiles: Sequence[float] = DEFAULT_QUANTILES,
    ) -> None:
        super().__init__()
        self.n_dyn_features = int(n_dyn_features)
        self.n_stat_features = int(n_stat_features)
        self.n_nbr_lags = int(n_nbr_lags)
        self.d_model = int(d_model)
        self.head_mode = head_mode

        norm_groups = 8 if d_model % 8 == 0 else 1

        # 1. Self-Station 48h Causal TCN Encoder
        self.stem = nn.Sequential(
            nn.Conv1d(self.n_dyn_features + 1, d_model, kernel_size=1),
            nn.GroupNorm(norm_groups, d_model),
            nn.SiLU(),
        )
        self.tcn_blocks = nn.ModuleList([
            ResidualDilatedTCNBlock(
                channels=d_model,
                kernel_size=kernel_size,
                dilation=int(d),
                dropout=dropout,
                norm_groups=norm_groups,
                channel_dropout=channel_dropout,
            )
            for d in dilations
        ])
        self.attn_pool = MaskedTemporalAttentionPool(d_model, attn_dim=max(32, d_model // 2))
        self.self_proj = nn.Sequential(
            nn.Linear(2 * d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Dropout(dropout),
        )

        # 2. Multi-Lag Spatial Neighbor Satellite Encoder
        nbr_in_dim = self.n_nbr_lags * (self.n_dyn_features + 1)
        self.nbr_encoder = nn.Sequential(
            nn.Linear(nbr_in_dim, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
        )

        # 3. Edge-Conditioned Spatial Graph Attention + Zero-Init Gated Residual
        self.spatial_attn = EdgeConditionedSpatialAttention(
            d_model=d_model,
            edge_dim=6,
            n_heads=n_heads,
            dropout=dropout,
        )
        self.spatial_gate = nn.Linear(2 * d_model, d_model)
        nn.init.zeros_(self.spatial_gate.weight)
        nn.init.zeros_(self.spatial_gate.bias)
        self.spatial_norm = nn.LayerNorm(d_model)

        # 4. Static Topography PLR + Bounded FiLM Fusion
        self.use_static = self.n_stat_features > 0
        if self.use_static:
            self.static_plr = PeriodicNumericalEmbedding(
                num_features=self.n_stat_features,
                n_frequencies=plr_frequencies,
                out_dim=plr_dim,
                sigma=0.3,
                flatten=True,
            )
            self.static_mlp = nn.Sequential(
                nn.Linear(self.n_stat_features * plr_dim, static_hidden),
                nn.LayerNorm(static_hidden),
                nn.SiLU(),
                nn.Dropout(dropout),
                nn.Linear(static_hidden, static_hidden),
                nn.LayerNorm(static_hidden),
                nn.SiLU(),
                nn.Dropout(dropout),
            )
            self.film_gen = nn.Linear(static_hidden, 2 * d_model)
            nn.init.zeros_(self.film_gen.weight)
            nn.init.zeros_(self.film_gen.bias)
        else:
            self.static_plr = None
            self.static_mlp = None
            self.film_gen = None

        # 5. Post-Fusion Readout Head
        self.post_mlp = nn.Sequential(
            nn.Linear(d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(d_model, 64),
            nn.LayerNorm(64),
            nn.SiLU(),
        )
        self.out_head = DustOutputHead(64, mode=head_mode, quantiles=quantiles)

    def forward(
        self,
        x_dyn: torch.Tensor,
        x_stat: torch.Tensor,
        obs_mask: torch.Tensor,
        x_nbr: torch.Tensor,
        nbr_mask: torch.Tensor,
        edge_feat: torch.Tensor,
        return_explain: bool = False,
    ) -> Union[torch.Tensor, Tuple[torch.Tensor, Dict[str, torch.Tensor]]]:
        bsz = x_dyn.shape[0]
        k, n_lags = x_nbr.shape[1], x_nbr.shape[2]

        # Self-station 48h TCN
        x_cat = torch.cat([x_dyn, obs_mask.unsqueeze(-1)], dim=-1).transpose(1, 2)  # (B, C+1, T)
        h = self.stem(x_cat)
        for blk in self.tcn_blocks:
            h = blk(h)
        h_last = h[:, :, -1]
        h_att, temp_attn = self.attn_pool(h, obs_mask)
        h_self = self.self_proj(torch.cat([h_last, h_att], dim=-1))  # (B, D)

        # Neighbor multi-lag satellite encoding
        nbr_cat = torch.cat([x_nbr, nbr_mask.unsqueeze(-1)], dim=-1)  # (B, K, L, C+1)
        nbr_flat = nbr_cat.reshape(bsz, k, n_lags * (self.n_dyn_features + 1))
        h_nbr = self.nbr_encoder(nbr_flat)  # (B, K, D)
        nbr_valid = (nbr_mask.max(dim=-1).values > 0.5).float()  # (B, K)

        # Edge-Conditioned Spatial Attention with zero-init gated residual
        h_sp, sp_attn = self.spatial_attn(h_self, h_nbr, edge_feat, nbr_valid)
        gate = torch.tanh(self.spatial_gate(torch.cat([h_self, h_sp], dim=-1)))
        h_st = self.spatial_norm(h_self + gate * h_sp)

        # Static Topography Bounded FiLM
        gamma = beta = None
        if self.use_static and x_stat is not None and x_stat.shape[-1] > 0:
            h_stat = self.static_mlp(self.static_plr(x_stat))
            gamma, beta = torch.chunk(self.film_gen(h_stat), 2, dim=-1)
            z = (1.0 + torch.tanh(gamma)) * h_st + beta
        else:
            z = h_st

        pred = self.out_head(self.post_mlp(z))
        if return_explain:
            explain = {
                "temporal_attention": temp_attn,
                "spatial_attention": sp_attn,
            }
            if gamma is not None and beta is not None:
                explain["film_gamma"] = gamma
                explain["film_beta"] = beta
            return pred, explain
        return pred


# ==============================================================================
# TRAINING & BENCHMARK RUNNER FOR ST-SatGNN
# ==============================================================================

def _forward_st_batch(
    model: nn.Module,
    batch: Tuple[torch.Tensor, ...],
    device: torch.device,
) -> Tuple[torch.Tensor, torch.Tensor]:
    x_dyn, x_stat, mask, x_nbr, n_mask, edge_feat, y = batch
    out = model(
        x_dyn.to(device, non_blocking=True),
        x_stat.to(device, non_blocking=True),
        mask.to(device, non_blocking=True),
        x_nbr.to(device, non_blocking=True),
        n_mask.to(device, non_blocking=True),
        edge_feat.to(device, non_blocking=True),
    )
    return out, y.to(device, non_blocking=True)


@torch.no_grad()
def _predict_st_loader(
    model: nn.Module,
    loader: DataLoader,
    device: torch.device,
    amp_dtype: Optional[torch.dtype],
    loss_name: str,
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
    return_targets: bool = False,
) -> Tuple[Any, ...]:
    model.eval()
    pts: List[np.ndarray] = []
    ys: List[np.ndarray] = []
    aux_lists: Dict[str, List[np.ndarray]] = {}
    use_amp = amp_dtype is not None and device.type == "cuda"

    for batch in loader:
        with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
            out, y_b = _forward_st_batch(model, batch, device)
        point, aux = extract_point_and_aux_predictions(out.float(), loss_name=loss_name, quantiles=quantiles)
        pts.append(point.detach().cpu().numpy())
        if return_targets:
            ys.append(y_b.detach().cpu().numpy())
        for k, v in aux.items():
            aux_lists.setdefault(k, []).append(v.detach().cpu().numpy())

    if not pts:
        empty = np.array([], dtype=np.float32)
        return (empty, {}, empty) if return_targets else (empty, {})
    point_arr = np.concatenate(pts, axis=0).astype(np.float32)
    aux_arr = {k: np.concatenate(vs, axis=0).astype(np.float32) for k, vs in aux_lists.items()}
    if return_targets:
        return point_arr, aux_arr, np.concatenate(ys, axis=0).astype(np.float32)
    return point_arr, aux_arr


def _train_st_single_fold(
    model: nn.Module,
    train_loader: DataLoader,
    val_loader: DataLoader,
    device: torch.device,
    amp_dtype: Optional[torch.dtype],
    loss_name: str,
    tweedie_p: float,
    quantiles: Sequence[float],
    epochs: int,
    lr: float,
    weight_decay: float,
    patience: int,
    grad_clip: float,
    log_prefix: str = "",
) -> Tuple[Dict[str, torch.Tensor], float, int, float]:
    model = model.to(device)
    optimizer = _build_optimizer(model, lr=lr, weight_decay=weight_decay)
    warmup_epochs = max(1, int(round(epochs * 0.05)))
    scheduler = _build_warmup_cosine_scheduler(optimizer, total_epochs=epochs, warmup_epochs=warmup_epochs)

    use_amp = amp_dtype is not None and device.type == "cuda"
    use_grad_scaler = use_amp and (amp_dtype == torch.float16)
    scaler = torch.amp.GradScaler("cuda", enabled=use_grad_scaler)

    best_val_mae = float("inf")
    best_epoch = 0
    best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
    no_improve = 0
    t0 = time.perf_counter()

    for epoch in range(1, epochs + 1):
        model.train()
        train_loss_sum = 0.0
        n_batches = 0
        batch = out = y = loss = None
        for batch in train_loader:
            optimizer.zero_grad(set_to_none=True)
            with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
                out, y = _forward_st_batch(model, batch, device)
                loss = compute_dust_dl_loss(
                    out, y, loss_name=loss_name, tweedie_p=tweedie_p, quantiles=quantiles
                )
            if not torch.isfinite(loss):
                out = y = loss = None
                continue
            if use_grad_scaler:
                scaler.scale(loss).backward()
                scaler.unscale_(optimizer)
                if grad_clip > 0:
                    torch.nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
                scaler.step(optimizer)
                scaler.update()
            else:
                loss.backward()
                if grad_clip > 0:
                    torch.nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
                optimizer.step()
            train_loss_sum += float(loss.detach().item())
            n_batches += 1

        batch = out = y = loss = None
        scheduler.step()

        val_preds, _, y_val = _predict_st_loader(
            model, val_loader, device, amp_dtype, loss_name, quantiles, return_targets=True
        )
        valid_m = np.isfinite(y_val) & np.isfinite(val_preds)
        val_mae = float(np.mean(np.abs(y_val[valid_m] - val_preds[valid_m]))) if np.any(valid_m) else float("inf")

        improved = val_mae < (best_val_mae - 1e-4)
        if improved:
            best_val_mae = val_mae
            best_epoch = epoch
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            no_improve = 0
        else:
            no_improve += 1

        if epoch == 1 or epoch % 5 == 0 or improved or epoch == epochs:
            logger.info(
                "%s Epoch %02d/%02d | loss=%.4f | val_mae=%.3f | best=%.3f (ep %d) | lr=%.2e%s",
                log_prefix, epoch, epochs, train_loss_sum / max(1, n_batches),
                val_mae, best_val_mae, best_epoch, optimizer.param_groups[0]["lr"],
                " *" if improved else "",
            )
        if no_improve >= patience:
            logger.info("%s Early stopping at epoch %d (best val_mae=%.3f @ ep %d)", log_prefix, epoch, best_val_mae, best_epoch)
            break

    elapsed = time.perf_counter() - t0
    optimizer.zero_grad(set_to_none=True)
    del optimizer, scheduler, scaler
    model.cpu()
    _release_memory(device)
    return best_state, best_val_mae, best_epoch, elapsed


def _build_st_oot_pack(
    train_df_24h: pd.DataFrame,
    test_df_24h: pd.DataFrame,
    dynamic_cols: Sequence[str],
    static_cols: Sequence[str],
    target_col: str,
    seq_len: int,
    cadence_hours: float,
    k_neighbors: int,
    max_dist_km: float,
    nbr_lag_hours: Sequence[float],
) -> Tuple[CausalTimelineIndex, SpatioTemporalGraphIndex, np.ndarray]:
    """Builds OOT timeline + spatial neighbor graph with strict zero-leakage history prefix."""
    if test_df_24h.empty:
        empty_tl = CausalTimelineIndex.build(
            test_df_24h, dynamic_cols, static_cols, target_col, seq_len=seq_len, cadence_hours=cadence_hours
        )
        empty_g = SpatioTemporalGraphIndex.build(
            test_df_24h, empty_tl, k_neighbors=k_neighbors, max_dist_km=max_dist_km, nbr_lag_hours=nbr_lag_hours
        )
        return empty_tl, empty_g, np.array([], dtype=np.int64)

    lookback_h = max(float(max(seq_len, 1)) * float(cadence_hours), max(nbr_lag_hours)) + 3.0
    test_min_ts = get_timestamp_utc_series(test_df_24h).min()
    hist_start_ts = test_min_ts - pd.Timedelta(hours=lookback_h)

    if not train_df_24h.empty:
        tr_ts = get_timestamp_utc_series(train_df_24h)
        hist_df = train_df_24h[(tr_ts >= hist_start_ts) & (tr_ts < test_min_ts)].copy()
        if target_col in hist_df.columns:
            hist_df[target_col] = np.nan
    else:
        hist_df = pd.DataFrame(columns=test_df_24h.columns)

    n_hist = len(hist_df)
    combined = pd.concat([hist_df, test_df_24h], ignore_index=True)
    tl = CausalTimelineIndex.build(
        combined, dynamic_cols=dynamic_cols, static_cols=static_cols, target_col=target_col,
        seq_len=seq_len, cadence_hours=cadence_hours,
    )
    g = SpatioTemporalGraphIndex.build(
        combined, tl, k_neighbors=k_neighbors, max_dist_km=max_dist_km, nbr_lag_hours=nbr_lag_hours,
    )
    test_orig_pos = np.arange(n_hist, n_hist + len(test_df_24h), dtype=np.int64)
    return tl, g, test_orig_pos


def _train_st_regime_cv(
    regime_name: str,
    train_df_24h: pd.DataFrame,
    test_df_24h: pd.DataFrame,
    train_target_mask: np.ndarray,
    test_target_mask: np.ndarray,
    feature_cols: List[str],
    target_col: str,
    pollutant: str,
    save_dir: Path,
    train_tl: CausalTimelineIndex,
    train_graph: SpatioTemporalGraphIndex,
    oot_pack: Tuple[CausalTimelineIndex, SpatioTemporalGraphIndex, np.ndarray],
    cv: int,
    loss_name: str,
    tweedie_p: float,
    quantiles: Sequence[float],
    size_preset: str,
    epochs: int,
    batch_size: int,
    lr: float,
    weight_decay: float,
    patience: int,
    grad_clip: float,
    dropout: float,
    step_dropout: float,
    nbr_dropout: float,
    input_noise: float,
    device: torch.device,
    amp_dtype: Optional[torch.dtype],
    num_workers: int,
    seed: int,
    resume: bool,
    gpu_resident: Optional[bool] = None,
) -> Dict[str, Any]:
    configure_torch_fast_math(device)
    save_dir.mkdir(parents=True, exist_ok=True)
    roles = split_feature_roles(feature_cols)
    tr_pos = np.flatnonzero(train_target_mask).astype(np.int64)
    te_pos = np.flatnonzero(test_target_mask).astype(np.int64)
    n_tr, n_te = len(tr_pos), len(te_pos)

    tr_regime_df = train_df_24h.iloc[tr_pos].reset_index(drop=True)
    te_regime_df = test_df_24h.iloc[te_pos].reset_index(drop=True) if n_te > 0 else pd.DataFrame()

    groups_all_tr = derive_groups(train_df_24h)
    groups_regime = groups_all_tr[tr_pos]
    splits = make_cv_splits(n_tr, groups_regime, cv=cv, seed=seed)

    oot_tl, oot_graph, oot_orig_pos_all = oot_pack
    d_model = {"compact": 64, "base": 96, "large": 128}.get(size_preset, 96)
    head_mode = "quantile" if loss_name == "pinball" else "point"
    model_kwargs = {
        "n_dyn_features": len(roles["dynamic_cols"]),
        "n_stat_features": len(roles["static_cols"]),
        "n_nbr_lags": train_graph.n_lags,
        "d_model": d_model,
        "dilations": [1, 2, 4],
        "kernel_size": 3,
        "n_heads": 4,
        "dropout": float(dropout),
        "channel_dropout": round(min(0.18, float(dropout) * 0.4), 3),
        "head_mode": head_mode,
        "quantiles": list(quantiles),
    }

    oof_preds = np.full(n_tr, np.nan, dtype=np.float32)
    oof_aux: Dict[str, np.ndarray] = {}
    oot_fold_preds: List[np.ndarray] = []
    oot_fold_aux: Dict[str, List[np.ndarray]] = {}
    fold_records: List[Dict[str, Any]] = []
    total_fit_sec = 0.0
    n_params = 0
    pin_mem = device.type == "cuda"

    for fold_idx, (f_tr_local, f_val_local) in enumerate(splits):
        ckpt_path = save_dir / f"fold_{fold_idx}.pt"
        log_prefix = f"  [st_sat_gnn|{regime_name}|F{fold_idx + 1}/{len(splits)}]"

        if resume and ckpt_path.exists():
            ckpt = None
            resumed_ok = False
            try:
                ckpt = _safe_torch_load(ckpt_path)
                if (
                    ckpt.get("arch_key") == "st_sat_gnn"
                    and ckpt.get("loss_name") == loss_name
                    and len(ckpt.get("val_preds", [])) == len(f_val_local)
                    and len(ckpt.get("oot_preds", [])) == n_te
                ):
                    oof_preds[f_val_local] = np.asarray(ckpt["val_preds"], dtype=np.float32)
                    for ak, av in ckpt.get("val_aux", {}).items():
                        arr = oof_aux.setdefault(ak, np.full(n_tr, np.nan, dtype=np.float32))
                        arr[f_val_local] = np.asarray(av, dtype=np.float32)
                    if n_te > 0:
                        oot_fold_preds.append(np.asarray(ckpt["oot_preds"], dtype=np.float32))
                        for ak, av in ckpt.get("oot_aux", {}).items():
                            oot_fold_aux.setdefault(ak, []).append(np.asarray(av, dtype=np.float32))
                    n_params = int(ckpt.get("n_params", n_params))
                    f_sec = float(ckpt.get("fit_seconds", 0.0))
                    total_fit_sec += f_sec
                    fold_records.append({
                        "arch": "st_sat_gnn",
                        "regime": regime_name,
                        "fold": fold_idx,
                        "n_params": n_params,
                        "best_epoch": int(ckpt.get("best_epoch", 0)),
                        "val_mae": float(ckpt.get("best_val_mae", float("nan"))),
                        "fit_seconds": round(f_sec, 1),
                        "resumed": True,
                    })
                    logger.info("%s ♻ Resumed from %s", log_prefix, ckpt_path.name)
                    resumed_ok = True
            except Exception as exc:
                logger.warning("%s Could not resume %s (%s); retraining.", log_prefix, ckpt_path.name, exc)
            finally:
                del ckpt
            if resumed_ok:
                continue

        set_deterministic_seed(seed + fold_idx * 101)
        tr_dyn_s = tr_stat_s = oot_dyn_s = oot_stat_s = None
        tr_gpu_store = oot_gpu_store = None
        train_ds = val_ds = oot_ds = None
        train_loader = val_loader = oot_loader = None
        model = best_state = None
        use_gpu_loader_tr = False
        try:
            tr_station_set = set(groups_regime[f_tr_local].tolist())
            scaler_fit_orig_pos = np.flatnonzero(np.isin(groups_all_tr, list(tr_station_set)))
            scaler_fit_tl_pos = train_tl.map_orig_positions_to_timeline(scaler_fit_orig_pos)

            dyn_scaler = FoldFeatureScaler.fit(train_tl.dyn_raw[scaler_fit_tl_pos], roles["dynamic_cols"])
            stat_scaler = (
                FoldFeatureScaler.fit(train_tl.stat_raw[scaler_fit_tl_pos], roles["static_cols"])
                if roles["static_cols"] else None
            )
            tr_dyn_s, tr_stat_s = build_scaled_timeline_arrays(train_tl, dyn_scaler, stat_scaler)

            tr_tl_idx = train_tl.map_orig_positions_to_timeline(tr_pos[f_tr_local])
            va_tl_idx = train_tl.map_orig_positions_to_timeline(tr_pos[f_val_local])

            est_st_bytes = GPUSpatioTemporalStore.estimate_bytes(tr_dyn_s, tr_stat_s, train_tl, train_graph)
            if gpu_resident is True:
                use_gpu_loader_tr = device.type == "cuda"
            elif gpu_resident is False:
                use_gpu_loader_tr = False
            else:
                use_gpu_loader_tr = should_use_gpu_resident(device, est_st_bytes)

            eff_bs = min(batch_size, max(8, len(tr_tl_idx)))
            if use_gpu_loader_tr:
                try:
                    tr_gpu_store = GPUSpatioTemporalStore(
                        dyn_scaled=tr_dyn_s,
                        stat_scaled=tr_stat_s,
                        timeline=train_tl,
                        graph_index=train_graph,
                        device=device,
                    )
                    train_loader = DeviceSpatioTemporalLoader(
                        store=tr_gpu_store,
                        sample_timeline_indices=tr_tl_idx,
                        batch_size=eff_bs,
                        shuffle=True,
                        step_dropout=step_dropout,
                        nbr_dropout=nbr_dropout,
                        input_noise_std=input_noise,
                        training=True,
                    )
                    val_loader = DeviceSpatioTemporalLoader(
                        store=tr_gpu_store,
                        sample_timeline_indices=va_tl_idx,
                        batch_size=max(eff_bs, 1024),
                        shuffle=False,
                        training=False,
                    )
                    tr_dyn_s = tr_stat_s = None
                    if fold_idx == 0:
                        logger.info("%s 🚀 GPU-resident ST-Graph store active (%.1f MB VRAM)", log_prefix, tr_gpu_store.nbytes() / (1024 * 1024))
                except torch.cuda.OutOfMemoryError:
                    logger.warning("%s CUDA OOM allocating GPU-resident ST-Graph store; falling back to CPU DataLoader.", log_prefix)
                    train_loader = val_loader = None
                    tr_gpu_store = None
                    use_gpu_loader_tr = False
                    _release_memory(device)
            if not use_gpu_loader_tr:
                train_ds = SpatioTemporalSatDataset(
                    dyn_scaled=tr_dyn_s, stat_scaled=tr_stat_s,
                    lookback_indices=train_tl.lookback_indices, lookback_mask=train_tl.lookback_mask,
                    targets=train_tl.targets, graph_index=train_graph,
                    sample_timeline_indices=tr_tl_idx, step_dropout=step_dropout,
                    nbr_dropout=nbr_dropout, input_noise_std=input_noise, training=True,
                )
                val_ds = SpatioTemporalSatDataset(
                    dyn_scaled=tr_dyn_s, stat_scaled=tr_stat_s,
                    lookback_indices=train_tl.lookback_indices, lookback_mask=train_tl.lookback_mask,
                    targets=train_tl.targets, graph_index=train_graph,
                    sample_timeline_indices=va_tl_idx, training=False,
                )
                train_loader = DataLoader(
                    train_ds, batch_size=eff_bs, shuffle=True, num_workers=num_workers,
                    pin_memory=pin_mem, **_resolve_dataloader_mp_kwargs(num_workers),
                )
                val_loader = DataLoader(val_ds, batch_size=max(eff_bs, 256), shuffle=False, num_workers=0, pin_memory=pin_mem)

            model = SpatioTemporalSatGNN(**model_kwargs)
            n_params = count_parameters(model)
            if fold_idx == 0:
                logger.info("%s Model built: %s params (%.2f MB fp32) | K=%d neighbors x L=%d lags",
                            log_prefix, f"{n_params:,}", n_params * 4 / (1024 * 1024),
                            train_graph.k_neighbors, train_graph.n_lags)

            best_state, best_val_mae, best_epoch, fit_sec = _train_st_single_fold(
                model=model, train_loader=train_loader, val_loader=val_loader,
                device=device, amp_dtype=amp_dtype, loss_name=loss_name,
                tweedie_p=tweedie_p, quantiles=quantiles, epochs=epochs,
                lr=lr, weight_decay=weight_decay, patience=patience,
                grad_clip=grad_clip, log_prefix=log_prefix,
            )
            _shutdown_dataloader(train_loader)
            train_loader = None
            train_ds = None

            model.load_state_dict(best_state)
            model.to(device)
            val_p, val_aux_d = _predict_st_loader(model, val_loader, device, amp_dtype, loss_name, quantiles)
            oof_preds[f_val_local] = val_p
            for ak, av in val_aux_d.items():
                arr = oof_aux.setdefault(ak, np.full(n_tr, np.nan, dtype=np.float32))
                arr[f_val_local] = av
            val_loader = None
            val_ds = None
            tr_gpu_store = None
            # Free training scaled arrays & GPU store BEFORE allocating OOT scaled arrays
            tr_dyn_s = tr_stat_s = None
            if use_gpu_loader_tr:
                _release_memory(device)

            if n_te > 0:
                oot_dyn_s, oot_stat_s = build_scaled_timeline_arrays(oot_tl, dyn_scaler, stat_scaler)
                oot_tl_idx = oot_tl.map_orig_positions_to_timeline(oot_orig_pos_all[te_pos])
                est_oot_st_b = GPUSpatioTemporalStore.estimate_bytes(oot_dyn_s, oot_stat_s, oot_tl, oot_graph)
                if use_gpu_loader_tr and should_use_gpu_resident(device, est_oot_st_b):
                    try:
                        oot_gpu_store = GPUSpatioTemporalStore(
                            dyn_scaled=oot_dyn_s,
                            stat_scaled=oot_stat_s,
                            timeline=oot_tl,
                            graph_index=oot_graph,
                            device=device,
                        )
                        oot_loader = DeviceSpatioTemporalLoader(
                            store=oot_gpu_store,
                            sample_timeline_indices=oot_tl_idx,
                            batch_size=max(eff_bs, 1024),
                            shuffle=False,
                            training=False,
                        )
                        oot_dyn_s = oot_stat_s = None
                    except torch.cuda.OutOfMemoryError:
                        logger.warning("%s CUDA OOM allocating GPU OOT ST-Graph store; falling back to CPU DataLoader.", log_prefix)
                        oot_gpu_store = None
                        oot_loader = None
                        _release_memory(device)
                if oot_loader is None:
                    oot_ds = SpatioTemporalSatDataset(
                        dyn_scaled=oot_dyn_s, stat_scaled=oot_stat_s,
                        lookback_indices=oot_tl.lookback_indices, lookback_mask=oot_tl.lookback_mask,
                        targets=oot_tl.targets, graph_index=oot_graph,
                        sample_timeline_indices=oot_tl_idx, training=False,
                    )
                    oot_loader = DataLoader(oot_ds, batch_size=max(eff_bs, 256), shuffle=False, num_workers=0, pin_memory=pin_mem)
                oot_p, oot_aux_d = _predict_st_loader(model, oot_loader, device, amp_dtype, loss_name, quantiles)
                oot_fold_preds.append(oot_p)
                for ak, av in oot_aux_d.items():
                    oot_fold_aux.setdefault(ak, []).append(av)
            else:
                oot_p, oot_aux_d = np.array([], dtype=np.float32), {}

            torch.save(
                {
                    "arch_key": "st_sat_gnn",
                    "regime": regime_name,
                    "fold": fold_idx,
                    "loss_name": loss_name,
                    "quantiles": list(quantiles),
                    "model_kwargs": model_kwargs,
                    "model_state_dict": best_state,
                    "scalers": {
                        "dyn_scaler": dyn_scaler.state_dict(),
                        "stat_scaler": stat_scaler.state_dict() if stat_scaler else None,
                    },
                    "n_params": n_params,
                    "best_val_mae": float(best_val_mae),
                    "best_epoch": int(best_epoch),
                    "fit_seconds": float(fit_sec),
                    "val_preds": val_p.tolist(),
                    "val_aux": {k: v.tolist() for k, v in val_aux_d.items()},
                    "oot_preds": oot_p.tolist(),
                    "oot_aux": {k: v.tolist() for k, v in oot_aux_d.items()},
                },
                ckpt_path,
            )
            total_fit_sec += fit_sec
            fold_records.append({
                "arch": "st_sat_gnn",
                "regime": regime_name,
                "fold": fold_idx,
                "n_params": n_params,
                "best_epoch": best_epoch,
                "val_mae": round(float(best_val_mae), 4),
                "fit_seconds": round(float(fit_sec), 1),
                "resumed": False,
            })
        finally:
            _shutdown_dataloader(train_loader)
            _shutdown_dataloader(val_loader)
            _shutdown_dataloader(oot_loader)
            if model is not None:
                model.cpu()
            del model, train_loader, val_loader, oot_loader, train_ds, val_ds, oot_ds, tr_gpu_store, oot_gpu_store, best_state
            del tr_dyn_s, tr_stat_s, oot_dyn_s, oot_stat_s
            _release_memory(device)

    oot_preds = np.mean(np.stack(oot_fold_preds, axis=0), axis=0).astype(np.float32) if oot_fold_preds else np.array([], dtype=np.float32)
    oot_aux = {k: np.mean(np.stack(vs, axis=0), axis=0).astype(np.float32) for k, vs in oot_fold_aux.items()} if oot_fold_preds else {}

    _save_prediction_parquet(save_dir / "oof_preds.parquet", tr_regime_df, target_col, oof_preds, oof_aux)
    if n_te > 0:
        _save_prediction_parquet(save_dir / "oot_preds.parquet", te_regime_df, target_col, oot_preds, oot_aux)

    del tr_regime_df, te_regime_df, oot_fold_preds, oot_fold_aux, oof_aux, oot_aux
    _release_memory(device)

    return {
        "oof_preds": oof_preds,
        "oot_preds": oot_preds,
        "n_params": n_params,
        "fit_total_seconds": round(total_fit_sec, 1),
        "fold_records": fold_records,
        "save_dir": str(save_dir),
    }


def _fmt(val: Any, digits: int = 3) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "N/A"
    return f"{float(val):.{digits}f}"


def run_st_gnn_benchmark(
    matrix_path: Path,
    pollutant: str = "pm25",
    providers: Optional[List[str]] = None,
    feature_sets: Optional[List[str]] = None,
    split_date: str = "2026-01-01",
    tz: str = "Asia/Bangkok",
    day_start_hour: int = 6,
    day_end_hour: int = 18,
    cv: int = 3,
    loss_name: str = "pinball",
    tweedie_p: float = 1.3,
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
    size_preset: str = "base",
    seq_len: int = 17,
    cadence_hours: float = 3.0,
    k_neighbors: int = 6,
    max_dist_km: float = 250.0,
    epochs: int = 45,
    batch_size: int = 512,
    lr: float = 1.0e-3,
    weight_decay: float = 2e-2,
    patience: int = 7,
    grad_clip: float = 1.0,
    dropout: float = 0.20,
    step_dropout: float = 0.10,
    nbr_dropout: float = 0.15,
    input_noise: float = 0.02,
    include_day_night: bool = False,
    skip_single_24h: bool = False,
    device: str = "auto",
    use_amp: bool = True,
    num_workers: int = 2,
    resume: bool = True,
    seed: int = 42,
    models_root: Optional[Path] = None,
    report_dir: Optional[Path] = None,
    dry_run: bool = False,
    gpu_resident: Optional[bool] = None,
) -> Dict[str, Any]:
    pol = pollutant.lower()
    pol_up = pol.upper()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"
    providers = providers or ["Air4Thai"]
    feature_sets = feature_sets or ["pure_satellite", "full"]
    for fs in feature_sets:
        if fs not in FEATURE_SET_MAP:
            raise ValueError(f"Unknown feature set '{fs}'. Valid: {sorted(FEATURE_SET_MAP)}")

    torch_device = resolve_device(device)
    amp_dtype = resolve_amp_dtype(torch_device, use_amp=use_amp)
    eff_workers = int(num_workers) if torch_device.type == "cuda" else 0

    models_out = models_root or (get_models_dir(pol) / "dl_v2" / "st_sat_gnn")
    reports_out = report_dir or (get_reports_dir(pol) / "dl_v2" / "st_sat_gnn")
    models_out.mkdir(parents=True, exist_ok=True)
    reports_out.mkdir(parents=True, exist_ok=True)

    eff_include_day_night = bool(include_day_night or skip_single_24h)
    logger.info("=" * 84)
    logger.info("🛰️ 08. SPATIO-TEMPORAL SATELLITE GNN (ST-SatGNN) BENCHMARK (%s)", pol_up)
    logger.info("  • Graph    : K=%d neighbors (<= %.0f km) x L=%d lags | ZERO neighbor target leakage",
                k_neighbors, max_dist_km, len(DEFAULT_NBR_LAG_HOURS))
    logger.info("  • Loss/Reg : loss=%s | wd=%.2e | drop=%.2f | nbr_drop=%.2f | noise=%.3f | skip_24h=%s",
                loss_name, weight_decay, dropout, nbr_dropout, input_noise, skip_single_24h)
    logger.info("=" * 84)

    needed_cols = {
        target_col, "station_code", "grid_id", "provider", "source",
        "timestamp", "timestamp_utc", "utm_x", "utm_y", "lat", "lon", "elevation_m",
    }
    for fs_name in feature_sets:
        needed_cols.update(FEATURE_SET_MAP[fs_name])
    try:
        import pyarrow.parquet as pq
        avail_cols = set(pq.ParquetFile(matrix_path).schema_arrow.names)
        read_cols = [c for c in sorted(needed_cols) if c in avail_cols]
        df = pd.read_parquet(matrix_path, columns=read_cols if read_cols else None)
    except Exception:
        df = pd.read_parquet(matrix_path)

    df = df.dropna(subset=[target_col]).copy().reset_index(drop=True)
    df = resolve_dataset_providers(df, allowed_providers=AUTHORIZED_PROVIDERS)
    if "full_ecmwf" in feature_sets:
        df = attach_ecmwf_derived_features(df)
    ts_utc = get_timestamp_utc_series(df)
    split_ts = pd.to_datetime(split_date, utc=True)
    train_all = df[ts_utc < split_ts].copy().reset_index(drop=True)
    test_all = df[ts_utc >= split_ts].copy().reset_index(drop=True)
    del df, ts_utc
    _release_memory(torch_device)

    payload: Dict[str, Any] = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "arch_key": "st_sat_gnn",
        "arch_display_name": "08. Spatio-Temporal Satellite GNN (ST-SatGNN)",
        "input_mode": "spatiotemporal_graph",
        "pollutant": pol,
        "config": {
            "matrix_path": str(matrix_path),
            "providers": providers,
            "feature_sets": feature_sets,
            "split_date": split_date,
            "cv": cv,
            "loss_name": loss_name,
            "size_preset": size_preset,
            "seq_len": seq_len,
            "cadence_hours": cadence_hours,
            "k_neighbors": k_neighbors,
            "max_dist_km": max_dist_km,
            "dropout": dropout,
            "nbr_dropout": nbr_dropout,
            "weight_decay": weight_decay,
            "input_noise": input_noise,
            "include_day_night": eff_include_day_night,
            "skip_single_24h": bool(skip_single_24h),
            "models_root": str(models_out),
            "report_dir": str(reports_out),
        },
        "comparisons": {},
    }
    comp_rows: List[Dict[str, Any]] = []
    fold_rows: List[Dict[str, Any]] = []

    for fs_name in feature_sets:
        active_cols = resolve_active_feature_columns(train_all, FEATURE_SET_MAP[fs_name])
        if not active_cols:
            continue
        if fs_name == "full_ecmwf":
            ecmwf_loaded = [c for c in (ECMWF_BONUS_FEATURE_COLUMNS + ECMWF_DERIVED_FEATURE_COLUMNS) if c in active_cols]
            if not ecmwf_loaded:
                logger.warning("⚠ [st_sat_gnn] Feature set 'full_ecmwf' found 0 ECMWF bonus columns in %s.", matrix_path)
            else:
                logger.info("  ✓ [st_sat_gnn|full_ecmwf] Unlocked %d ECMWF features: %s", len(ecmwf_loaded), ", ".join(ecmwf_loaded))
            hotspot_loaded = [c for c in HOTSPOT_FEATURE_COLUMNS if c in active_cols]
            if hotspot_loaded:
                logger.info("  ✓ [st_sat_gnn|full_ecmwf] Unlocked %d causal FIRMS hotspot features: %s", len(hotspot_loaded), ", ".join(hotspot_loaded))
        roles = split_feature_roles(active_cols)
        for prov in providers:
            tr_p = filter_provider(train_all, prov)
            te_p = filter_provider(test_all, prov)
            if len(tr_p) < 10:
                continue

            combo_key = f"{fs_name}__{prov.lower()}"
            prov_slug = prov.lower()
            tr_day_mask = assign_day_night_mask(tr_p, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour).to_numpy(dtype=bool)
            te_day_mask = (
                assign_day_night_mask(te_p, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour).to_numpy(dtype=bool)
                if not te_p.empty else np.array([], dtype=bool)
            )
            if dry_run:
                payload["comparisons"][combo_key] = {"feature_set": fs_name, "provider": prov, "status": "dry-run"}
                continue

            t_g = time.perf_counter()
            tr_tl = CausalTimelineIndex.build(
                tr_p, dynamic_cols=roles["dynamic_cols"], static_cols=roles["static_cols"],
                target_col=target_col, seq_len=seq_len, cadence_hours=cadence_hours,
            )
            tr_graph = SpatioTemporalGraphIndex.build(
                tr_p, tr_tl, k_neighbors=k_neighbors, max_dist_km=max_dist_km, nbr_lag_hours=DEFAULT_NBR_LAG_HOURS,
            )
            oot_pack = _build_st_oot_pack(
                train_df_24h=tr_p, test_df_24h=te_p,
                dynamic_cols=roles["dynamic_cols"], static_cols=roles["static_cols"],
                target_col=target_col, seq_len=seq_len, cadence_hours=cadence_hours,
                k_neighbors=k_neighbors, max_dist_km=max_dist_km, nbr_lag_hours=DEFAULT_NBR_LAG_HOURS,
            )
            logger.info(
                "  ⏱ Built ST-Graph (K=%d, <=%.0fkm) in %.2fs | Neighbor slot coverage: %.1f%%",
                k_neighbors, max_dist_km, time.perf_counter() - t_g, float(tr_graph.nbr_mask.mean() * 100.0),
            )

            y_tr_all = tr_p[target_col].to_numpy(dtype=np.float64)
            y_te_all = te_p[target_col].to_numpy(dtype=np.float64) if not te_p.empty else np.array([], dtype=np.float64)
            saved_paths: Dict[str, str] = {}
            single_summary: Dict[str, Any] = {}

            if not skip_single_24h:
                s_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_single24h_{pol}"
                res_24h = _train_st_regime_cv(
                    regime_name="single24h", train_df_24h=tr_p, test_df_24h=te_p,
                    train_target_mask=np.ones(len(tr_p), dtype=bool),
                    test_target_mask=np.ones(len(te_p), dtype=bool),
                    feature_cols=active_cols, target_col=target_col, pollutant=pol,
                    save_dir=s_dir, train_tl=tr_tl, train_graph=tr_graph, oot_pack=oot_pack,
                    cv=cv, loss_name=loss_name, tweedie_p=tweedie_p, quantiles=quantiles,
                    size_preset=size_preset, epochs=epochs, batch_size=batch_size, lr=lr,
                    weight_decay=weight_decay, patience=patience, grad_clip=grad_clip,
                    dropout=dropout, step_dropout=step_dropout, nbr_dropout=nbr_dropout,
                    input_noise=input_noise, device=torch_device, amp_dtype=amp_dtype,
                    num_workers=eff_workers, seed=seed, resume=resume, gpu_resident=gpu_resident,
                )
                saved_paths["single_24h_model_dir"] = str(s_dir)
                for fr in res_24h["fold_records"]:
                    fr.update({"feature_set": fs_name, "provider": prov})
                    fold_rows.append(fr)

                oof_all_m = compute_full_slice_metrics(y_tr_all, res_24h["oof_preds"], pollutant=pol)
                if not te_p.empty:
                    oot_all_m = compute_full_slice_metrics(y_te_all, res_24h["oot_preds"], pollutant=pol)
                    oot_day_m = compute_full_slice_metrics(y_te_all[te_day_mask], res_24h["oot_preds"][te_day_mask], pollutant=pol)
                    oot_night_m = compute_full_slice_metrics(y_te_all[~te_day_mask], res_24h["oot_preds"][~te_day_mask], pollutant=pol)
                else:
                    oot_all_m = oot_day_m = oot_night_m = compute_full_slice_metrics([], [], pollutant=pol)

                single_summary = {
                    "n_params": res_24h["n_params"],
                    "fit_total_seconds": res_24h["fit_total_seconds"],
                    "oof_all": oof_all_m,
                    "oot_all": oot_all_m,
                    "oot_day": oot_day_m,
                    "oot_night": oot_night_m,
                }
                comp_rows.append({
                    "arch": "st_sat_gnn",
                    "feature_set": fs_name,
                    "provider": prov,
                    "strategy": "Single 24h",
                    "loss": loss_name,
                    "n_params": res_24h["n_params"],
                    "oof_all_mae": oof_all_m["mae"],
                    "oof_all_r2": oof_all_m["r2"],
                    "oot_all_mae": oot_all_m["mae"],
                    "oot_all_rmse": oot_all_m["rmse"],
                    "oot_all_r2": oot_all_m["r2"],
                    "oot_all_pearson_r": oot_all_m["pearson_r"],
                    "oot_all_aqi_acc": oot_all_m["aqi_acc"],
                    "oot_all_high_risk_recall": oot_all_m["high_risk_recall"],
                    "oot_day_mae": oot_day_m["mae"],
                    "oot_night_mae": oot_night_m["mae"],
                    "fit_total_seconds": res_24h["fit_total_seconds"],
                })
                del res_24h
                _release_memory(torch_device)

            combo_entry: Dict[str, Any] = {
                "feature_set": fs_name,
                "provider": prov,
                "n_features": len(active_cols),
                "single_24h": single_summary,
                "saved_paths": saved_paths,
            }

            if eff_include_day_night and int(tr_day_mask.sum()) >= 4 and int((~tr_day_mask).sum()) >= 4:
                d_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_day_{pol}"
                n_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_night_{pol}"
                res_day = _train_st_regime_cv(
                    regime_name="day", train_df_24h=tr_p, test_df_24h=te_p,
                    train_target_mask=tr_day_mask, test_target_mask=te_day_mask,
                    feature_cols=active_cols, target_col=target_col, pollutant=pol,
                    save_dir=d_dir, train_tl=tr_tl, train_graph=tr_graph, oot_pack=oot_pack,
                    cv=cv, loss_name=loss_name, tweedie_p=tweedie_p, quantiles=quantiles,
                    size_preset=size_preset, epochs=epochs, batch_size=batch_size, lr=lr,
                    weight_decay=weight_decay, patience=patience, grad_clip=grad_clip,
                    dropout=dropout, step_dropout=step_dropout, nbr_dropout=nbr_dropout,
                    input_noise=input_noise, device=torch_device, amp_dtype=amp_dtype,
                    num_workers=eff_workers, seed=seed, resume=resume, gpu_resident=gpu_resident,
                )
                res_night = _train_st_regime_cv(
                    regime_name="night", train_df_24h=tr_p, test_df_24h=te_p,
                    train_target_mask=~tr_day_mask, test_target_mask=~te_day_mask,
                    feature_cols=active_cols, target_col=target_col, pollutant=pol,
                    save_dir=n_dir, train_tl=tr_tl, train_graph=tr_graph, oot_pack=oot_pack,
                    cv=cv, loss_name=loss_name, tweedie_p=tweedie_p, quantiles=quantiles,
                    size_preset=size_preset, epochs=epochs, batch_size=batch_size, lr=lr,
                    weight_decay=weight_decay, patience=patience, grad_clip=grad_clip,
                    dropout=dropout, step_dropout=step_dropout, nbr_dropout=nbr_dropout,
                    input_noise=input_noise, device=torch_device, amp_dtype=amp_dtype,
                    num_workers=eff_workers, seed=seed, resume=resume, gpu_resident=gpu_resident,
                )
                saved_paths["day_model_dir"] = str(d_dir)
                saved_paths["night_model_dir"] = str(n_dir)
                st_oof = np.full(len(tr_p), np.nan, dtype=np.float32)
                st_oof[tr_day_mask] = res_day["oof_preds"]
                st_oof[~tr_day_mask] = res_night["oof_preds"]
                _save_prediction_parquet(
                    models_out / f"stitched_day_night_oof_{fs_name}_{prov_slug}_{pol}.parquet",
                    tr_p, target_col, st_oof, {},
                )
                sp_oof_all = compute_full_slice_metrics(y_tr_all, st_oof, pollutant=pol)
                st_oot = None
                if not te_p.empty:
                    st_oot = np.full(len(te_p), np.nan, dtype=np.float32)
                    if np.any(te_day_mask):
                        st_oot[te_day_mask] = res_day["oot_preds"]
                    if np.any(~te_day_mask):
                        st_oot[~te_day_mask] = res_night["oot_preds"]
                    _save_prediction_parquet(
                        models_out / f"stitched_day_night_oot_{fs_name}_{prov_slug}_{pol}.parquet",
                        te_p, target_col, st_oot, {},
                    )
                    sp_oot_all = compute_full_slice_metrics(y_te_all, st_oot, pollutant=pol)
                    sp_oot_day = compute_full_slice_metrics(y_te_all[te_day_mask], res_day["oot_preds"], pollutant=pol)
                    sp_oot_night = compute_full_slice_metrics(y_te_all[~te_day_mask], res_night["oot_preds"], pollutant=pol)
                else:
                    sp_oot_all = sp_oot_day = sp_oot_night = compute_full_slice_metrics([], [], pollutant=pol)
                sp_fit = round(res_day["fit_total_seconds"] + res_night["fit_total_seconds"], 1)
                combo_entry["day_night_split"] = {
                    "n_params_per_model": res_day["n_params"],
                    "fit_total_seconds": sp_fit,
                    "oof_all": sp_oof_all,
                    "oot_all": sp_oot_all,
                    "oot_day": sp_oot_day,
                    "oot_night": sp_oot_night,
                }
                comp_rows.append({
                    "arch": "st_sat_gnn",
                    "feature_set": fs_name,
                    "provider": prov,
                    "strategy": "Day/Night Split",
                    "loss": loss_name,
                    "n_params": res_day["n_params"],
                    "oof_all_mae": sp_oof_all["mae"],
                    "oof_all_r2": sp_oof_all["r2"],
                    "oot_all_mae": sp_oot_all["mae"],
                    "oot_all_rmse": sp_oot_all["rmse"],
                    "oot_all_r2": sp_oot_all["r2"],
                    "oot_all_pearson_r": sp_oot_all["pearson_r"],
                    "oot_all_aqi_acc": sp_oot_all["aqi_acc"],
                    "oot_all_high_risk_recall": sp_oot_all["high_risk_recall"],
                    "oot_day_mae": sp_oot_day["mae"],
                    "oot_night_mae": sp_oot_night["mae"],
                    "fit_total_seconds": sp_fit,
                })
                del res_day, res_night, st_oof, st_oot

            payload["comparisons"][combo_key] = combo_entry
            del tr_tl, tr_graph, oot_pack, tr_p, te_p, y_tr_all, y_te_all, tr_day_mask, te_day_mask
            _release_memory(torch_device)

    del train_all, test_all
    _release_memory(torch_device)

    json_path = reports_out / f"dl_st_sat_gnn_{pol}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, default=str)
    comp_csv = reports_out / f"dl_st_sat_gnn_comparison_{pol}.csv"
    pd.DataFrame(comp_rows).to_csv(comp_csv, index=False)
    fold_csv = reports_out / f"dl_st_sat_gnn_folds_{pol}.csv"
    pd.DataFrame(fold_rows).to_csv(fold_csv, index=False)

    md: List[str] = [
        f"# 🛰️ 08. Spatio-Temporal Satellite GNN (ST-SatGNN) Benchmark ({pol_up})",
        "",
        f"> Generated: `{payload['generated_at']}`",
        f"> Graph: `K={k_neighbors}` nearest satellite grid nodes (`<= {max_dist_km:.0f} km`) x `L={len(DEFAULT_NBR_LAG_HOURS)}` causal lags | Loss: `{loss_name}`",
        "",
        "| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in comp_rows:
        md.append(
            f"| `{r['feature_set']}` | {r['provider']} | **{r['strategy']}** | {r['n_params']:,} | "
            f"{_fmt(r['oof_all_mae'], 3)} | {_fmt(r['oof_all_r2'], 4)} | "
            f"**{_fmt(r['oot_all_mae'], 3)}** | **{_fmt(r['oot_all_r2'], 4)}** | "
            f"{_fmt(r['oot_day_mae'], 3)} | {_fmt(r['oot_night_mae'], 3)} | "
            f"{_fmt(r['oot_all_aqi_acc'], 2)} | {_fmt(r['oot_all_high_risk_recall'], 2)} | "
            f"{_fmt(r['fit_total_seconds'], 1)} |"
        )
    md_path = reports_out / f"dl_st_sat_gnn_{pol}.md"
    md_path.write_text("\n".join(md), encoding="utf-8")

    payload["report_paths"] = {
        "md": str(md_path),
        "json": str(json_path),
        "comparison_csv": str(comp_csv),
        "folds_csv": str(fold_csv),
    }
    return payload


def run_st_gnn_cli(argv: Optional[List[str]] = None) -> Dict[str, Any]:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s - %(message)s")
    p = argparse.ArgumentParser(description="Sub-Pipeline 08: Spatio-Temporal Satellite Context GNN (ST-SatGNN)")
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
    p.add_argument("--loss", default="pinball", choices=["pinball", "tweedie", "hybrid"])
    p.add_argument("--tweedie-p", type=float, default=1.3)
    p.add_argument("--size", dest="size_preset", default="base", choices=["compact", "base", "large"])
    p.add_argument("--seq-len", type=int, default=17)
    p.add_argument("--cadence-hours", type=float, default=3.0)
    p.add_argument("--k-neighbors", type=int, default=6)
    p.add_argument("--max-dist-km", type=float, default=250.0)
    p.add_argument("--epochs", type=int, default=45)
    p.add_argument("--batch-size", type=int, default=512)
    p.add_argument("--lr", type=float, default=1.0e-3)
    p.add_argument("--weight-decay", type=float, default=2e-2)
    p.add_argument("--patience", type=int, default=7)
    p.add_argument("--grad-clip", type=float, default=1.0)
    p.add_argument("--dropout", type=float, default=0.20)
    p.add_argument("--step-dropout", type=float, default=0.10)
    p.add_argument("--nbr-dropout", type=float, default=0.15)
    p.add_argument("--input-noise", type=float, default=0.02)
    p.add_argument("--include-day-night", action="store_true", default=False)
    p.add_argument("--skip-single-24h", action="store_true", default=False)
    p.add_argument("--device", default="auto")
    p.add_argument("--no-amp", dest="use_amp", action="store_false", default=True)
    p.add_argument("--gpu-resident", dest="gpu_resident", action="store_true", default=None,
                   help="Keep ST-Graph tensors resident in GPU VRAM (default: auto when CUDA VRAM fits)")
    p.add_argument("--no-gpu-resident", dest="gpu_resident", action="store_false",
                   help="Disable GPU-resident fast loader and use CPU DataLoader")
    p.add_argument("--num-workers", type=int, default=2)
    p.add_argument("--resume", dest="resume", action="store_true", default=True)
    p.add_argument("--no-resume", dest="resume", action="store_false")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--models-root", default=None)
    p.add_argument("--report-dir", default=None)
    p.add_argument("--dry-run", action="store_true", default=False)
    args = p.parse_args(argv)

    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    ensure_directories(seed_reference_data=False)

    matrix_path = resolve_matrix_path(args.pollutant, args.matrix)
    providers = [x.strip() for x in args.providers.split(",") if x.strip()]
    feature_sets = [x.strip() for x in args.feature_sets.split(",") if x.strip()]

    return run_st_gnn_benchmark(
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
        k_neighbors=args.k_neighbors,
        max_dist_km=args.max_dist_km,
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        weight_decay=args.weight_decay,
        patience=args.patience,
        grad_clip=args.grad_clip,
        dropout=args.dropout,
        step_dropout=args.step_dropout,
        nbr_dropout=args.nbr_dropout,
        input_noise=args.input_noise,
        include_day_night=args.include_day_night,
        skip_single_24h=args.skip_single_24h,
        device=args.device,
        use_amp=args.use_amp,
        num_workers=args.num_workers,
        resume=args.resume,
        seed=args.seed,
        models_root=Path(args.models_root) if args.models_root else None,
        report_dir=Path(args.report_dir) if args.report_dir else None,
        dry_run=args.dry_run,
        gpu_resident=args.gpu_resident,
    )
