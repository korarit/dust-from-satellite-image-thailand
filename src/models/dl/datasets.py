"""
Memory-Efficient PyTorch Datasets for Tabular & 48h Causal Satellite IR Sequences.

Key Zero-Leakage & Physics Guarantees:
1. CausalTimelineIndex builds 48h lookback tables on the FULL 24h station timeline
   BEFORE filtering target sample indices into Day (06:00-17:59 ICT) vs Night (18:00-05:59 ICT).
   This preserves continuous overnight/daytime physical evolution in the 48h sequence.
2. Zero Target History: observed PM2.5/PM10 NEVER enters the lookback sequence.
3. RAM-Safe Index Lookup: stores only 2D feature arrays + int32 (N, T) lookback index table
   (~40-60 MB for 311k rows) instead of materializing a multi-GB 3D tensor in RAM.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Iterator, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import torch
from torch.utils.data import Dataset

from src.models.dl.common import FoldFeatureScaler


def _safe_from_numpy(arr: np.ndarray, dtype: Optional[torch.dtype] = None) -> torch.Tensor:
    c_arr = np.ascontiguousarray(arr)
    try:
        t = torch.from_numpy(c_arr)
        return t.to(dtype=dtype) if (dtype is not None and t.dtype != dtype) else t
    except RuntimeError:
        return torch.tensor(c_arr.tolist(), dtype=dtype) if dtype is not None else torch.tensor(c_arr.tolist())


def get_timestamp_utc_series(df: pd.DataFrame) -> pd.Series:
    """Returns UTC timezone-aware timestamp Series from 'timestamp' or 'timestamp_utc'."""
    for col in ("timestamp", "timestamp_utc"):
        if col in df.columns:
            return pd.to_datetime(df[col], utc=True, errors="coerce")
    raise KeyError("DataFrame must contain 'timestamp' or 'timestamp_utc'.")


def resolve_station_series(df: pd.DataFrame) -> pd.Series:
    """Resolves entity identifier for causal timeline grouping (station_code > grid_id)."""
    if "station_code" in df.columns and df["station_code"].notna().any():
        return df["station_code"].astype(str).fillna("UNKNOWN")
    if "grid_id" in df.columns:
        return df["grid_id"].astype(str).fillna("UNKNOWN")
    return pd.Series(["GLOBAL"] * len(df), index=df.index, dtype=str)


@dataclass
class CausalTimelineIndex:
    """
    Precomputed 2D arrays + int32 causal lookback index table for a station timeline.

    All rows are sorted by (station_id, timestamp_utc). Original row order can be
    recovered via `orig_indices`.
    """

    dyn_raw: np.ndarray            # (N, C_dyn) float32 (unscaled)
    stat_raw: np.ndarray           # (N, C_stat) float32 (unscaled)
    targets: np.ndarray            # (N,) float32 (may contain NaN for context-only rows)
    lookback_indices: np.ndarray   # (N, T) int32 (-1 where observation missing)
    lookback_mask: np.ndarray      # (N, T) float32 (1.0 present, 0.0 missing)
    orig_indices: np.ndarray       # (N,) int64 mapping back to input df positional index
    inv_order: np.ndarray          # (N,) int64 mapping input df pos -> sorted timeline pos
    dynamic_cols: List[str]
    static_cols: List[str]
    seq_len: int
    cadence_hours: float

    @classmethod
    def build(
        cls,
        df: pd.DataFrame,
        dynamic_cols: Sequence[str],
        static_cols: Sequence[str],
        target_col: Optional[str] = None,
        seq_len: int = 17,
        cadence_hours: float = 3.0,
        tolerance_hours: Optional[float] = None,
    ) -> "CausalTimelineIndex":
        """
        Builds a strictly causal lookback index table in O(N * T * log(M_station)).

        For each row at timestamp t, slot k in 0..T-1 looks for the closest
        observation at the same station at target time:
            target_t = t - (T - 1 - k) * cadence_hours
        subject to:
            obs_t <= t  (strict causality)
            |obs_t - target_t| <= tolerance_hours  (default: 0.49 * cadence_hours)
        Slot k = T - 1 always maps to the row itself (mask = 1.0).
        """
        n = len(df)
        dyn_cols = list(dynamic_cols)
        stat_cols = list(static_cols)
        if n == 0:
            return cls(
                dyn_raw=np.zeros((0, len(dyn_cols)), dtype=np.float32),
                stat_raw=np.zeros((0, len(stat_cols)), dtype=np.float32),
                targets=np.zeros((0,), dtype=np.float32),
                lookback_indices=np.zeros((0, seq_len), dtype=np.int32),
                lookback_mask=np.zeros((0, seq_len), dtype=np.float32),
                orig_indices=np.zeros((0,), dtype=np.int64),
                inv_order=np.zeros((0,), dtype=np.int64),
                dynamic_cols=dyn_cols,
                static_cols=stat_cols,
                seq_len=seq_len,
                cadence_hours=cadence_hours,
            )

        ts_utc = get_timestamp_utc_series(df)
        ts_sec = (ts_utc.astype("int64") // 1_000_000_000).to_numpy(dtype=np.int64)
        stations = resolve_station_series(df).to_numpy()

        # Lexicographic sort by (station, timestamp)
        # np.lexsort uses last key as primary
        order = np.lexsort((ts_sec, stations)).astype(np.int64)
        inv_order = np.empty(n, dtype=np.int64)
        inv_order[order] = np.arange(n, dtype=np.int64)

        sorted_stations = stations[order]
        sorted_ts = ts_sec[order]

        dyn_raw = df[dyn_cols].to_numpy(dtype=np.float32, copy=True)[order]
        stat_raw = (
            df[stat_cols].to_numpy(dtype=np.float32, copy=True)[order]
            if stat_cols
            else np.zeros((n, 0), dtype=np.float32)
        )
        if target_col and target_col in df.columns:
            targets = df[target_col].to_numpy(dtype=np.float32, copy=True)[order]
        else:
            targets = np.full(n, np.nan, dtype=np.float32)

        cadence_sec = int(round(cadence_hours * 3600.0))
        tol_sec = int(
            round((tolerance_hours if tolerance_hours is not None else 0.49 * cadence_hours) * 3600.0)
        )
        offsets_sec = (
            np.arange(seq_len - 1, -1, -1, dtype=np.int64) * cadence_sec
        )  # [48h, 45h, ..., 3h, 0h]

        lookback_indices = np.full((n, seq_len), -1, dtype=np.int32)
        lookback_mask = np.zeros((n, seq_len), dtype=np.float32)

        # Find contiguous station slice boundaries in sorted array
        if n > 1:
            change_pts = np.flatnonzero(sorted_stations[1:] != sorted_stations[:-1]) + 1
            starts = np.concatenate(([0], change_pts))
            ends = np.concatenate((change_pts, [n]))
        else:
            starts = np.array([0], dtype=np.int64)
            ends = np.array([1], dtype=np.int64)

        for s, e in zip(starts, ends):
            stn_ts = sorted_ts[s:e]
            m = e - s
            if seq_len == 1:
                lookback_indices[s:e, 0] = np.arange(s, e, dtype=np.int32)
                lookback_mask[s:e, 0] = 1.0
                continue

            # Query times for historical slots 0..T-2 (last slot T-1 is always self)
            hist_offsets = offsets_sec[:-1]  # (T-1,)
            query = stn_ts[:, None] - hist_offsets[None, :]  # (m, T-1)
            pos_right = np.searchsorted(stn_ts, query, side="left")
            pos_left = np.clip(pos_right - 1, 0, m - 1)
            pos_right_clamped = np.clip(pos_right, 0, m - 1)

            ts_left = stn_ts[pos_left]
            ts_right = stn_ts[pos_right_clamped]
            cur_ts = stn_ts[:, None]

            # Strict causality: candidate timestamp must be <= current timestamp
            # and candidate index must be <= current local index
            local_rows = np.arange(m, dtype=np.int64)[:, None]
            valid_left = (pos_left <= local_rows) & (ts_left <= cur_ts) & (np.abs(ts_left - query) <= tol_sec)
            valid_right = (pos_right_clamped <= local_rows) & (ts_right <= cur_ts) & (np.abs(ts_right - query) <= tol_sec)

            err_left = np.where(valid_left, np.abs(ts_left - query), np.iinfo(np.int64).max)
            err_right = np.where(valid_right, np.abs(ts_right - query), np.iinfo(np.int64).max)

            use_right = err_right < err_left
            chosen_local = np.where(use_right, pos_right_clamped, pos_left)
            chosen_valid = valid_left | valid_right

            global_idx = np.where(chosen_valid, chosen_local + s, -1).astype(np.int32)
            lookback_indices[s:e, :-1] = global_idx
            lookback_mask[s:e, :-1] = chosen_valid.astype(np.float32)

            # Current step (k = T - 1) always points to exact row itself
            lookback_indices[s:e, -1] = np.arange(s, e, dtype=np.int32)
            lookback_mask[s:e, -1] = 1.0

        return cls(
            dyn_raw=dyn_raw,
            stat_raw=stat_raw,
            targets=targets,
            lookback_indices=lookback_indices,
            lookback_mask=lookback_mask,
            orig_indices=order,
            inv_order=inv_order,
            dynamic_cols=dyn_cols,
            static_cols=stat_cols,
            seq_len=seq_len,
            cadence_hours=cadence_hours,
        )

    def map_orig_positions_to_timeline(self, orig_positions: np.ndarray) -> np.ndarray:
        """Maps positional indices in the original DataFrame to sorted timeline positions."""
        return self.inv_order[np.asarray(orig_positions, dtype=np.int64)]


class CausalSequenceDataset(Dataset):
    """
    RAM-safe on-the-fly causal sequence dataset using pre-scaled 2D arrays
    and an int32 (N, T) lookback table.

    Returns per item:
      x_dyn : FloatTensor (T, C_dyn)   [scaled, 0.0 where missing]
      x_stat: FloatTensor (C_stat,)    [scaled]
      mask  : FloatTensor (T,)         [1.0 where observed, 0.0 where missing/dropped]
      y     : FloatTensor ()           [target PM2.5 / PM10]
    """

    def __init__(
        self,
        dyn_scaled: np.ndarray,
        stat_scaled: np.ndarray,
        lookback_indices: np.ndarray,
        lookback_mask: np.ndarray,
        targets: np.ndarray,
        sample_timeline_indices: np.ndarray,
        step_dropout: float = 0.0,
        input_noise_std: float = 0.0,
        training: bool = False,
    ) -> None:
        self.dyn_scaled = np.ascontiguousarray(dyn_scaled, dtype=np.float32)
        self.stat_scaled = np.ascontiguousarray(stat_scaled, dtype=np.float32)
        self.lookback_indices = np.ascontiguousarray(lookback_indices, dtype=np.int32)
        self.lookback_mask = np.ascontiguousarray(lookback_mask, dtype=np.float32)
        self.targets = np.ascontiguousarray(targets, dtype=np.float32)
        self.sample_indices = np.ascontiguousarray(sample_timeline_indices, dtype=np.int64)
        self.step_dropout = float(step_dropout)
        self.input_noise_std = float(input_noise_std)
        self.training = bool(training)

    def __len__(self) -> int:
        return int(self.sample_indices.shape[0])

    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
        row = int(self.sample_indices[idx])
        seq_idx = self.lookback_indices[row]          # (T,)
        mask = self.lookback_mask[row].copy()         # (T,)
        safe_idx = np.maximum(seq_idx, 0)
        x_dyn = self.dyn_scaled[safe_idx]             # fancy indexing already returns a fresh copy (T, C_dyn)

        if self.training and self.step_dropout > 0.0 and mask.shape[0] > 1:
            # Randomly drop historical steps (never drop the current step T-1)
            drop = np.random.random(mask.shape[0] - 1) < self.step_dropout
            mask[:-1] = np.where(drop, 0.0, mask[:-1])

        if self.training and self.input_noise_std > 0.0:
            x_dyn = x_dyn + np.random.normal(
                0.0, self.input_noise_std, size=x_dyn.shape
            ).astype(np.float32)

        x_dyn *= mask[:, None]
        x_stat = self.stat_scaled[row]
        y = self.targets[row]

        return (
            torch.from_numpy(x_dyn),
            torch.from_numpy(x_stat),
            torch.from_numpy(mask),
            torch.tensor(y, dtype=torch.float32),
        )


class TabularDustDataset(Dataset):
    """
    Fast in-memory 2D tabular dataset for TabM (separating continuous vs binary flags).

    Returns per item:
      x_cont: FloatTensor (F_cont,)
      x_bin : FloatTensor (F_bin,)
      y     : FloatTensor ()
    """

    def __init__(
        self,
        X_cont: np.ndarray,
        X_bin: np.ndarray,
        y: np.ndarray,
    ) -> None:
        self.X_cont = torch.from_numpy(np.ascontiguousarray(X_cont, dtype=np.float32))
        self.X_bin = torch.from_numpy(np.ascontiguousarray(X_bin, dtype=np.float32))
        self.y = torch.from_numpy(np.ascontiguousarray(y, dtype=np.float32))

    def __len__(self) -> int:
        return int(self.y.shape[0])

    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        return self.X_cont[idx], self.X_bin[idx], self.y[idx]


def build_scaled_timeline_arrays(
    timeline: CausalTimelineIndex,
    dyn_scaler: FoldFeatureScaler,
    stat_scaler: Optional[FoldFeatureScaler],
) -> Tuple[np.ndarray, np.ndarray]:
    """Applies fitted train-fold scalers to a timeline's dynamic & static arrays."""
    dyn_scaled = dyn_scaler.transform(timeline.dyn_raw)
    if stat_scaler is not None and timeline.stat_raw.shape[1] > 0:
        stat_scaled = stat_scaler.transform(timeline.stat_raw)
    else:
        stat_scaled = np.zeros((timeline.dyn_raw.shape[0], 0), dtype=np.float32)
    return dyn_scaled, stat_scaled


# ==============================================================================
# DEVICE-RESIDENT FAST LOADERS (ELIMINATES CPU DATALOADER STARVATION ON L4/A100)
# ==============================================================================

class GPUTimelineStore:
    """
    Holds pre-scaled 2D timeline arrays and causal lookback tables once on target `device`
    so train & validation loaders share zero-copy GPU gathers (~0.4-0.6 GB VRAM for 1.4M rows).
    """

    def __init__(
        self,
        dyn_scaled: np.ndarray,
        stat_scaled: np.ndarray,
        lookback_indices: np.ndarray,
        lookback_mask: np.ndarray,
        targets: np.ndarray,
        device: torch.device,
    ) -> None:
        self.device = device
        self.dyn_scaled = _safe_from_numpy(np.asarray(dyn_scaled, dtype=np.float32), torch.float32).to(device)
        self.stat_scaled = _safe_from_numpy(np.asarray(stat_scaled, dtype=np.float32), torch.float32).to(device)
        safe_idx = np.maximum(np.asarray(lookback_indices, dtype=np.int32), 0)
        self.safe_lookback_idx = _safe_from_numpy(safe_idx, torch.int32).to(device)
        self.lookback_mask = _safe_from_numpy(np.asarray(lookback_mask, dtype=np.float32), torch.float32).to(device)
        self.targets = _safe_from_numpy(np.asarray(targets, dtype=np.float32), torch.float32).to(device)

    @staticmethod
    def estimate_bytes(
        dyn_scaled: np.ndarray,
        stat_scaled: np.ndarray,
        lookback_indices: np.ndarray,
        lookback_mask: np.ndarray,
        targets: np.ndarray,
    ) -> int:
        return (
            int(dyn_scaled.nbytes)
            + int(stat_scaled.nbytes)
            + int(lookback_indices.size) * 4
            + int(lookback_mask.nbytes)
            + int(targets.nbytes)
        )

    def nbytes(self) -> int:
        return sum(
            t.numel() * t.element_size()
            for t in (self.dyn_scaled, self.stat_scaled, self.safe_lookback_idx, self.lookback_mask, self.targets)
        )


class DeviceCausalSequenceLoader:
    """
    Drop-in GPU-resident batch generator matching `DataLoader(CausalSequenceDataset)` exact outputs.
    Eliminates per-sample Python `__getitem__`, worker IPC, and H2D PCIe copies per epoch.
    """

    def __init__(
        self,
        store: GPUTimelineStore,
        sample_timeline_indices: np.ndarray,
        batch_size: int = 512,
        shuffle: bool = False,
        step_dropout: float = 0.0,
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
        self.input_noise_std = float(input_noise_std)
        self.training = bool(training)

    def __len__(self) -> int:
        n = int(self.sample_indices.shape[0])
        return max(1, math.ceil(n / self.batch_size)) if n > 0 else 0

    def __iter__(self) -> Iterator[Tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]]:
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
        do_drop = self.training and self.step_dropout > 0.0 and st.lookback_mask.shape[1] > 1
        do_noise = self.training and self.input_noise_std > 0.0

        for start in range(0, n, bs):
            b_rows = idx_all[start : start + bs]
            x_dyn = st.dyn_scaled[st.safe_lookback_idx[b_rows].long()]  # (B, T, C_dyn) fresh tensor
            mask = st.lookback_mask[b_rows]
            if do_drop:
                mask = mask.clone()
                keep = torch.rand((mask.shape[0], mask.shape[1] - 1), device=self.device) >= self.step_dropout
                mask[:, :-1] = mask[:, :-1] * keep.to(mask.dtype)
            if do_noise:
                x_dyn = x_dyn + torch.randn_like(x_dyn) * self.input_noise_std
            x_dyn = x_dyn * mask.unsqueeze(-1)
            x_stat = st.stat_scaled[b_rows]
            y = st.targets[b_rows]
            yield x_dyn, x_stat, mask, y


class DeviceTabularLoader:
    """Drop-in GPU-resident batch generator matching `DataLoader(TabularDustDataset)`."""

    def __init__(
        self,
        X_cont: np.ndarray,
        X_bin: np.ndarray,
        y: np.ndarray,
        device: torch.device,
        batch_size: int = 512,
        shuffle: bool = False,
    ) -> None:
        self.device = device
        self.X_cont = _safe_from_numpy(np.asarray(X_cont, dtype=np.float32), torch.float32).to(device)
        self.X_bin = _safe_from_numpy(np.asarray(X_bin, dtype=np.float32), torch.float32).to(device)
        self.y = _safe_from_numpy(np.asarray(y, dtype=np.float32), torch.float32).to(device)
        self.batch_size = max(1, int(batch_size))
        self.shuffle = bool(shuffle)

    @staticmethod
    def estimate_bytes(X_cont: np.ndarray, X_bin: np.ndarray, y: np.ndarray) -> int:
        return int(X_cont.nbytes) + int(X_bin.nbytes) + int(y.nbytes)

    def __len__(self) -> int:
        n = int(self.y.shape[0])
        return max(1, math.ceil(n / self.batch_size)) if n > 0 else 0

    def __iter__(self) -> Iterator[Tuple[torch.Tensor, torch.Tensor, torch.Tensor]]:
        n = int(self.y.shape[0])
        if n == 0:
            return
        if self.shuffle:
            perm = torch.randperm(n, device=self.device)
            for start in range(0, n, self.batch_size):
                b = perm[start : start + self.batch_size]
                yield self.X_cont[b], self.X_bin[b], self.y[b]
        else:
            for start in range(0, n, self.batch_size):
                yield self.X_cont[start : start + self.batch_size], self.X_bin[start : start + self.batch_size], self.y[start : start + self.batch_size]
