"""
Shared Day / Night Deep Learning Training, Checkpoint/Resume, Inference Router,
and Reporting Engine for Thailand Satellite Dust Nowcasting.

Supports all 4 architectures in src/models/dl/:
  - 01: temporal_ir_net  (48h causal sequence + static topo)
  - 02: tabm             (2D tabular BatchEnsemble + PLE)
  - 03: itransformer     (48h variate-token transformer)
  - 04: tft_lite         (48h static/dynamic VSN + LSTM + IMHA)

Zero-Leakage & Colab-First Design:
  - Identical GroupKFold (by station_code) + OOT (>= split_date) protocol as
    scripts/benchmark_day_night.py.
  - Builds 48h causal timeline on full 24h data BEFORE Day/Night target routing.
  - Fits scalers & PLE quantile bins strictly inside each training fold.
  - Crash-safe per-(regime, fold) checkpointing & automatic resume on Google Drive.
  - Saves aligned OOF & OOT prediction parquet files for downstream Core-4 + DL stacking.
"""

from __future__ import annotations

import argparse
import gc
import json
import logging
import math
import multiprocessing as mp
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.model_selection import GroupKFold, KFold
from torch.utils.data import DataLoader

from src.config.paths import (
    configure_paths,
    ensure_directories,
    get_models_dir,
    get_reports_dir,
)
from src.evaluation.metrics import compute_aqi_classification_metrics
from src.features.feature_matrix_builder import (
    ECMWF_BONUS_FEATURE_COLUMNS,
    ECMWF_DERIVED_FEATURE_COLUMNS,
    HOTSPOT_FEATURE_COLUMNS,
    FULL_ECMWF_COLUMNS,
    FULL_MULTIMODAL_COLUMNS,
    NO_WEATHER_FEATURE_COLUMNS,
    attach_ecmwf_derived_features,
    get_group_labels,
    resolve_active_feature_columns,
    resolve_dataset_providers,
)
from src.models.base_model import compute_dust_metrics
from src.models.dl import (
    ALL_DL_ARCH_REGISTRY,
    DL_ARCH_KEYS,
    DL_ARCH_REGISTRY,
    DLArchSpec,
    CloudGatedSSMGRUDustNet,
    ITransformerDustNet,
    PhysicsGatedTemporalIRNet,
    TFTLiteDustNet,
    TabMDustNet,
    VSNTCNPatchDustNet,
)
from src.models.dl.common import (
    DEFAULT_QUANTILES,
    FoldFeatureScaler,
    compute_dust_dl_loss,
    compute_ple_bin_edges,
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
    CausalSequenceDataset,
    CausalTimelineIndex,
    DeviceCausalSequenceLoader,
    DeviceTabularLoader,
    GPUTimelineStore,
    TabularDustDataset,
    build_scaled_timeline_arrays,
    get_timestamp_utc_series,
)

logger = logging.getLogger("DLDayNightTrainer")

AUTHORIZED_PROVIDERS: Tuple[str, ...] = ("Air4Thai", "AirGradient")

FEATURE_SET_MAP: Dict[str, List[str]] = {
    "pure_satellite": list(NO_WEATHER_FEATURE_COLUMNS),
    "full": list(FULL_MULTIMODAL_COLUMNS),
    "full_ecmwf": list(FULL_ECMWF_COLUMNS),
}


# ==============================================================================
# TIMEZONE, DAY/NIGHT MASK & METRIC HELPERS (PARITY WITH benchmark_day_night.py)
# ==============================================================================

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
    ts_utc = get_timestamp_utc_series(df)
    local_hours = ts_utc.dt.tz_convert(tz).dt.hour
    if day_start_hour < day_end_hour:
        return (local_hours >= day_start_hour) & (local_hours < day_end_hour)
    return (local_hours >= day_start_hour) | (local_hours < day_end_hour)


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


def resolve_matrix_path(pollutant: str, explicit_matrix: Optional[str]) -> Path:
    """Locates unified_<pollutant>_matrix.parquet."""
    import src.config.paths as _paths

    if explicit_matrix:
        p = Path(explicit_matrix)
        if not p.exists():
            raise FileNotFoundError(f"Matrix not found: {p}")
        return p
    project_root = Path(__file__).resolve().parent.parent.parent.parent
    candidates = [
        _paths.FEATURES_DIR / f"unified_{pollutant}_matrix.parquet",
        _paths.FEATURES_DIR / f"unified_{pollutant}_matrix_repaired.parquet",
        project_root / "data" / "features" / f"unified_{pollutant}_matrix.parquet",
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


def derive_groups(df: pd.DataFrame) -> np.ndarray:
    """Derives GroupKFold group labels prioritizing station_code."""
    if "station_code" in df.columns and df["station_code"].notna().any():
        return np.asarray(get_group_labels(df, group_col="station_code"))
    return np.asarray(get_group_labels(df))


def make_cv_splits(
    n_samples: int,
    groups: Optional[np.ndarray],
    cv: int,
    seed: int = 42,
) -> List[Tuple[np.ndarray, np.ndarray]]:
    """Builds GroupKFold splits by station_code with safe fallback when unique groups < cv."""
    if groups is not None and len(groups) == n_samples:
        n_unique = len(set(groups.tolist()))
        if n_unique >= 2:
            eff_cv = min(cv, n_unique)
            gkf = GroupKFold(n_splits=eff_cv)
            return list(gkf.split(np.arange(n_samples), groups=groups))
    eff_cv = min(cv, max(2, n_samples))
    kf = KFold(n_splits=eff_cv, shuffle=True, random_state=seed)
    return list(kf.split(np.arange(n_samples)))


# ==============================================================================
# MODEL FACTORY & OPTIMIZER / SCHEDULER BUILDERS
# ==============================================================================

def build_dl_model(
    arch_key: str,
    model_kwargs: Dict[str, Any],
) -> nn.Module:
    """Instantiates one of the registered v1 or v2 DL architectures from serializable kwargs."""
    key = arch_key.lower()
    if key == "temporal_ir_net":
        return PhysicsGatedTemporalIRNet(**model_kwargs)
    if key == "tabm":
        return TabMDustNet(**model_kwargs)
    if key == "itransformer":
        return ITransformerDustNet(**model_kwargs)
    if key == "tft_lite":
        return TFTLiteDustNet(**model_kwargs)
    if key == "vsn_tcn_patch":
        return VSNTCNPatchDustNet(**model_kwargs)
    if key == "ssm_gru_vsn":
        return CloudGatedSSMGRUDustNet(**model_kwargs)
    raise ValueError(f"Unknown DL architecture '{arch_key}'. Valid: {tuple(ALL_DL_ARCH_REGISTRY)}")


def get_arch_model_kwargs(
    arch_key: str,
    roles: Dict[str, List[str]],
    loss_name: str,
    seq_len: int,
    size_preset: str = "base",
    ple_bin_edges: Optional[np.ndarray] = None,
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
    dropout: Optional[float] = None,
) -> Dict[str, Any]:
    """Constructs architecture kwargs for 'compact', 'base', or 'large' preset."""
    key = arch_key.lower()
    preset = (size_preset or "base").lower()
    head_mode = "quantile" if loss_name.lower() == "pinball" else "point"
    n_dyn = len(roles["dynamic_cols"])
    n_stat = len(roles["static_cols"])
    spec_drop = ALL_DL_ARCH_REGISTRY[key].default_dropout if key in ALL_DL_ARCH_REGISTRY else 0.15
    eff_drop = float(dropout if dropout is not None else spec_drop)

    if key == "temporal_ir_net":
        d_model = {"compact": 64, "base": 96, "large": 128}.get(preset, 96)
        return {
            "n_dyn_features": n_dyn,
            "n_stat_features": n_stat,
            "d_model": d_model,
            "dilations": [1, 2, 4],
            "kernel_size": 3,
            "dropout": eff_drop,
            "channel_dropout": round(min(0.20, eff_drop * 0.4), 3),
            "plr_frequencies": 8,
            "plr_dim": 12,
            "plr_sigma": 0.3,
            "static_hidden": 128,
            "static_dropout": round(min(0.35, eff_drop + 0.05), 3),
            "head_mode": head_mode,
            "quantiles": list(quantiles),
        }

    if key == "tabm":
        if ple_bin_edges is None:
            raise ValueError("TabM requires ple_bin_edges computed from the training fold.")
        if preset == "compact":
            ple_dim, hidden_dims, k = 12, [256, 256, 256], 32
        elif preset == "large":
            ple_dim, hidden_dims, k = 16, [512, 384, 256], 32
        else:
            ple_dim, hidden_dims, k = 16, [384, 384, 256], 32
        return {
            "ple_bin_edges": np.asarray(ple_bin_edges, dtype=np.float32).tolist(),
            "n_bin_features": len(roles["binary_cols"]),
            "k": k,
            "ple_dim": ple_dim,
            "hidden_dims": hidden_dims,
            "dropout": eff_drop,
            "head_mode": head_mode,
            "quantiles": list(quantiles),
        }

    if key == "itransformer":
        if preset == "compact":
            d_model, n_layers, n_heads, d_ff = 96, 3, 4, 192
        elif preset == "large":
            d_model, n_layers, n_heads, d_ff = 160, 4, 4, 320
        else:
            d_model, n_layers, n_heads, d_ff = 128, 3, 4, 256
        return {
            "n_dyn_features": n_dyn,
            "n_stat_features": n_stat,
            "seq_len": int(seq_len),
            "d_model": d_model,
            "n_layers": n_layers,
            "n_heads": n_heads,
            "d_ff": d_ff,
            "attn_dropout": 0.10,
            "dropout": eff_drop,
            "variate_dropout": 0.05,
            "plr_frequencies": 8,
            "head_mode": head_mode,
            "quantiles": list(quantiles),
        }

    if key == "tft_lite":
        if preset == "compact":
            d_model, d_vsn, n_heads = 48, 24, 4
        elif preset == "large":
            d_model, d_vsn, n_heads = 96, 48, 4
        else:
            d_model, d_vsn, n_heads = 64, 32, 4
        return {
            "n_dyn_features": n_dyn,
            "n_stat_features": n_stat,
            "d_model": d_model,
            "d_vsn": d_vsn,
            "n_heads": n_heads,
            "dropout": eff_drop,
            "head_mode": head_mode,
            "quantiles": list(quantiles),
        }

    if key == "vsn_tcn_patch":
        if preset == "compact":
            d_model, d_vsn, n_heads, patch_layers = 48, 24, 4, 1
        elif preset == "large":
            d_model, d_vsn, n_heads, patch_layers = 96, 48, 4, 2
        else:
            d_model, d_vsn, n_heads, patch_layers = 64, 32, 4, 2
        return {
            "n_dyn_features": n_dyn,
            "n_stat_features": n_stat,
            "d_model": d_model,
            "d_vsn": d_vsn,
            "dilations": [1, 2, 4],
            "kernel_size": 3,
            "patch_len": 3,
            "patch_stride": 2,
            "patch_layers": patch_layers,
            "n_heads": n_heads,
            "dropout": eff_drop,
            "channel_dropout": round(min(0.18, eff_drop * 0.4), 3),
            "head_mode": head_mode,
            "quantiles": list(quantiles),
        }

    if key == "ssm_gru_vsn":
        if preset == "compact":
            d_model, d_vsn, d_state, n_ssm = 48, 24, 12, 1
        elif preset == "large":
            d_model, d_vsn, d_state, n_ssm = 96, 48, 24, 2
        else:
            d_model, d_vsn, d_state, n_ssm = 64, 32, 16, 2
        return {
            "n_dyn_features": n_dyn,
            "n_stat_features": n_stat,
            "d_model": d_model,
            "d_vsn": d_vsn,
            "d_state": d_state,
            "n_ssm_layers": n_ssm,
            "ssm_expand": 2,
            "dropout": eff_drop,
            "plr_frequencies": 8,
            "head_mode": head_mode,
            "quantiles": list(quantiles),
        }

    raise ValueError(f"Unknown architecture: {arch_key}")


def _build_optimizer(model: nn.Module, lr: float, weight_decay: float) -> torch.optim.Optimizer:
    if hasattr(model, "get_optimizer_param_groups"):
        param_groups = model.get_optimizer_param_groups(weight_decay=weight_decay)
    else:
        decay, no_decay = [], []
        for name, p in model.named_parameters():
            if not p.requires_grad:
                continue
            if p.ndim <= 1 or name.endswith(".bias") or "norm" in name or "emb" in name:
                no_decay.append(p)
            else:
                decay.append(p)
        param_groups = [
            {"params": decay, "weight_decay": weight_decay},
            {"params": no_decay, "weight_decay": 0.0},
        ]
    optimizer_kwargs: Dict[str, Any] = {}
    try:
        first_param = next(model.parameters(), None)
        if first_param is not None and first_param.is_cuda:
            optimizer_kwargs["fused"] = True
    except Exception:
        pass
    try:
        return torch.optim.AdamW(param_groups, lr=lr, **optimizer_kwargs)
    except (TypeError, RuntimeError):
        return torch.optim.AdamW(param_groups, lr=lr)


def _build_warmup_cosine_scheduler(
    optimizer: torch.optim.Optimizer,
    total_epochs: int,
    warmup_epochs: int = 2,
    min_lr_ratio: float = 0.01,
) -> torch.optim.lr_scheduler.LambdaLR:
    warmup = max(1, min(int(warmup_epochs), max(1, total_epochs // 4)))

    def _lr_lambda(epoch: int) -> float:
        if epoch < warmup:
            return float(epoch + 1) / float(warmup)
        progress = float(epoch - warmup) / float(max(1, total_epochs - warmup))
        cosine = 0.5 * (1.0 + math.cos(math.pi * min(progress, 1.0)))
        return min_lr_ratio + (1.0 - min_lr_ratio) * cosine

    return torch.optim.lr_scheduler.LambdaLR(optimizer, _lr_lambda)


# ==============================================================================
# SINGLE-FOLD TRAIN & PREDICT LOOP
# ==============================================================================

def _forward_batch(
    model: nn.Module,
    batch: Tuple[torch.Tensor, ...],
    input_mode: str,
    device: torch.device,
) -> Tuple[torch.Tensor, torch.Tensor]:
    if input_mode == "tabular":
        x_cont, x_bin, y = batch
        x_cont = x_cont.to(device, non_blocking=True)
        x_bin = x_bin.to(device, non_blocking=True)
        y = y.to(device, non_blocking=True)
        out = model(x_cont, x_bin)
        return out, y
    x_dyn, x_stat, mask, y = batch
    x_dyn = x_dyn.to(device, non_blocking=True)
    x_stat = x_stat.to(device, non_blocking=True)
    mask = mask.to(device, non_blocking=True)
    y = y.to(device, non_blocking=True)
    out = model(x_dyn, x_stat, mask)
    return out, y


def _safe_torch_load(path: Path) -> Dict[str, Any]:
    """Loads a checkpoint cleanly across all PyTorch 2.x versions."""
    try:
        return torch.load(path, map_location="cpu", weights_only=False)
    except TypeError:
        return torch.load(path, map_location="cpu")


def _release_memory(device: Optional[torch.device] = None) -> None:
    """Aggressively releases Python heap, CUDA allocator cache, and CUDA IPC handles."""
    gc.collect()
    use_cuda = (device is not None and device.type == "cuda") or torch.cuda.is_available()
    if use_cuda and torch.cuda.is_available():
        torch.cuda.empty_cache()
        if hasattr(torch.cuda, "ipc_collect"):
            torch.cuda.ipc_collect()


def _resolve_dataloader_mp_kwargs(num_workers: int) -> Dict[str, Any]:
    """
    Returns safe DataLoader multiprocessing kwargs for Python 3.12+/3.13+ (Colab Linux & Windows).
    Uses 'forkserver' when available to avoid multi-threaded os.fork() DeprecationWarning / deadlocks,
    and enables persistent_workers so worker processes are reused across epochs instead of respawned.
    """
    if num_workers <= 0:
        return {}
    kwargs: Dict[str, Any] = {"persistent_workers": True}
    if "forkserver" in mp.get_all_start_methods():
        kwargs["multiprocessing_context"] = "forkserver"
    return kwargs


def _shutdown_dataloader(loader: Optional[DataLoader]) -> None:
    """Deterministically shuts down persistent DataLoader worker processes to free RAM immediately."""
    if loader is None:
        return
    iterator = getattr(loader, "_iterator", None)
    if iterator is not None:
        shutdown = getattr(iterator, "_shutdown_workers", None)
        if callable(shutdown):
            try:
                shutdown()
            except Exception:
                pass
        try:
            loader._iterator = None
        except Exception:
            pass


@torch.no_grad()
def predict_dataloader(
    model: nn.Module,
    loader: DataLoader,
    input_mode: str,
    device: torch.device,
    amp_dtype: Optional[torch.dtype],
    loss_name: str,
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
    return_targets: bool = False,
) -> Tuple[Any, ...]:
    """Runs single-pass inference over a DataLoader and returns point preds + optional aux (+ targets)."""
    model.eval()
    pts: List[np.ndarray] = []
    ys: List[np.ndarray] = []
    aux_lists: Dict[str, List[np.ndarray]] = {}
    use_amp = amp_dtype is not None and device.type == "cuda"

    for batch in loader:
        with torch.amp.autocast(device_type=device.type, dtype=amp_dtype, enabled=use_amp):
            out, y_b = _forward_batch(model, batch, input_mode, device)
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
        y_arr = np.concatenate(ys, axis=0).astype(np.float32)
        return point_arr, aux_arr, y_arr
    return point_arr, aux_arr


def train_single_fold(
    model: nn.Module,
    train_loader: DataLoader,
    val_loader: DataLoader,
    input_mode: str,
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
    """
    Trains one fold with AMP, Warmup+Cosine LR, Grad Clipping, and Early Stopping on Val MAE.

    Returns: (best_state_dict_cpu, best_val_mae, best_epoch, elapsed_seconds)
    """
    model = model.to(device)
    optimizer = _build_optimizer(model, lr=lr, weight_decay=weight_decay)
    warmup_epochs = max(1, int(round(epochs * 0.05)))
    scheduler = _build_warmup_cosine_scheduler(optimizer, total_epochs=epochs, warmup_epochs=warmup_epochs)

    use_amp = amp_dtype is not None and device.type == "cuda"
    use_grad_scaler = use_amp and (amp_dtype == torch.float16)
    scaler = torch.amp.GradScaler("cuda", enabled=use_grad_scaler)

    best_val_mae = float("inf")
    best_epoch = 0
    best_state: Dict[str, torch.Tensor] = {
        k: v.detach().cpu().clone() for k, v in model.state_dict().items()
    }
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
                out, y = _forward_batch(model, batch, input_mode, device)
                loss = compute_dust_dl_loss(
                    out,
                    y,
                    loss_name=loss_name,
                    tweedie_p=tweedie_p,
                    quantiles=quantiles,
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

        # Drop last batch autograd graph & GPU tensors BEFORE validation runs
        batch = out = y = loss = None
        scheduler.step()

        # Evaluate Validation MAE in a single pass
        val_preds, _, y_val = predict_dataloader(
            model,
            val_loader,
            input_mode=input_mode,
            device=device,
            amp_dtype=amp_dtype,
            loss_name=loss_name,
            quantiles=quantiles,
            return_targets=True,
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
            avg_loss = train_loss_sum / max(1, n_batches)
            cur_lr = optimizer.param_groups[0]["lr"]
            logger.info(
                "%s Epoch %02d/%02d | loss=%.4f | val_mae=%.3f | best=%.3f (ep %d) | lr=%.2e%s",
                log_prefix,
                epoch,
                epochs,
                avg_loss,
                val_mae,
                best_val_mae,
                best_epoch,
                cur_lr,
                " *" if improved else "",
            )

        if no_improve >= patience:
            logger.info(
                "%s Early stopping at epoch %d (best val_mae=%.3f @ epoch %d)",
                log_prefix,
                epoch,
                best_val_mae,
                best_epoch,
            )
            break

    elapsed = time.perf_counter() - t0
    # Release AdamW momentum/variance states and scheduler references immediately
    optimizer.zero_grad(set_to_none=True)
    del optimizer, scheduler, scaler
    model.cpu()
    _release_memory(device)
    return best_state, best_val_mae, best_epoch, elapsed


# ==============================================================================
# REGIME TRAINER (SINGLE 24H / DAY / NIGHT) WITH PER-FOLD CHECKPOINT & RESUME
# ==============================================================================

def _build_oot_timeline_with_history(
    train_df_24h: pd.DataFrame,
    test_df_24h: pd.DataFrame,
    dynamic_cols: Sequence[str],
    static_cols: Sequence[str],
    target_col: str,
    seq_len: int,
    cadence_hours: float,
) -> Tuple[CausalTimelineIndex, np.ndarray]:
    """
    Builds a causal OOT timeline that prepends ONLY the last `lookback_hours`
    of satellite IR features from train_df_24h (targets blanked to NaN) so
    rows at 2026-01-01 00:00 have authentic 48h IR lookback with zero target leakage.

    Returns (oot_timeline, test_orig_positions_in_concat_df).
    """
    if test_df_24h.empty:
        empty_tl = CausalTimelineIndex.build(
            test_df_24h, dynamic_cols, static_cols, target_col, seq_len=seq_len, cadence_hours=cadence_hours
        )
        return empty_tl, np.array([], dtype=np.int64)

    lookback_h = float(max(seq_len, 1)) * float(cadence_hours) + 3.0
    test_min_ts = get_timestamp_utc_series(test_df_24h).min()
    hist_start_ts = test_min_ts - pd.Timedelta(hours=lookback_h)

    if not train_df_24h.empty:
        tr_ts = get_timestamp_utc_series(train_df_24h)
        hist_df = train_df_24h[(tr_ts >= hist_start_ts) & (tr_ts < test_min_ts)].copy()
        if target_col in hist_df.columns:
            hist_df[target_col] = np.nan  # Strictly context-only; never evaluated
    else:
        hist_df = pd.DataFrame(columns=test_df_24h.columns)

    n_hist = len(hist_df)
    combined = pd.concat([hist_df, test_df_24h], ignore_index=True)
    tl = CausalTimelineIndex.build(
        combined,
        dynamic_cols=dynamic_cols,
        static_cols=static_cols,
        target_col=target_col,
        seq_len=seq_len,
        cadence_hours=cadence_hours,
    )
    test_orig_pos = np.arange(n_hist, n_hist + len(test_df_24h), dtype=np.int64)
    return tl, test_orig_pos


def _train_regime_cv(
    arch_key: str,
    spec: DLArchSpec,
    regime_name: str,
    train_df_24h: pd.DataFrame,
    test_df_24h: pd.DataFrame,
    train_target_mask: np.ndarray,
    test_target_mask: np.ndarray,
    feature_cols: List[str],
    target_col: str,
    pollutant: str,
    save_dir: Path,
    cv: int,
    loss_name: str,
    tweedie_p: float,
    quantiles: Sequence[float],
    size_preset: str,
    seq_len: int,
    cadence_hours: float,
    epochs: int,
    batch_size: int,
    lr: float,
    weight_decay: float,
    patience: int,
    grad_clip: float,
    step_dropout: float,
    device: torch.device,
    amp_dtype: Optional[torch.dtype],
    num_workers: int,
    seed: int,
    resume: bool,
    dropout: Optional[float] = None,
    input_noise: float = 0.0,
    train_timeline: Optional[CausalTimelineIndex] = None,
    oot_timeline_pack: Optional[Tuple[CausalTimelineIndex, np.ndarray]] = None,
    gpu_resident: Optional[bool] = None,
) -> Dict[str, Any]:
    """
    Trains CV folds for one regime ('single24h', 'day', or 'night'), saves per-fold
    checkpoints (with instant resume), computes OOF & averaged-fold OOT predictions,
    and writes oof_preds.parquet / oot_preds.parquet / regime_summary.json.
    """
    configure_torch_fast_math(device)
    save_dir.mkdir(parents=True, exist_ok=True)
    roles = split_feature_roles(feature_cols)
    input_mode = spec.input_mode

    # Positional indices within train_df_24h and test_df_24h belonging to this regime
    tr_regime_pos = np.flatnonzero(train_target_mask).astype(np.int64)
    te_regime_pos = np.flatnonzero(test_target_mask).astype(np.int64)
    n_tr_regime = len(tr_regime_pos)
    n_te_regime = len(te_regime_pos)

    if n_tr_regime < 4:
        raise ValueError(f"[{arch_key} | {regime_name}] Too few training rows ({n_tr_regime}).")

    tr_regime_df = train_df_24h.iloc[tr_regime_pos].reset_index(drop=True)
    te_regime_df = test_df_24h.iloc[te_regime_pos].reset_index(drop=True) if n_te_regime > 0 else pd.DataFrame()

    groups_all_tr = derive_groups(train_df_24h)
    groups_regime = groups_all_tr[tr_regime_pos]
    splits = make_cv_splits(n_tr_regime, groups_regime, cv=cv, seed=seed)

    # Precompute timelines if sequence model and not passed from caller
    if input_mode == "sequence":
        if train_timeline is None:
            train_timeline = CausalTimelineIndex.build(
                train_df_24h,
                dynamic_cols=roles["dynamic_cols"],
                static_cols=roles["static_cols"],
                target_col=target_col,
                seq_len=seq_len,
                cadence_hours=cadence_hours,
            )
        if oot_timeline_pack is None:
            oot_timeline_pack = _build_oot_timeline_with_history(
                train_df_24h=train_df_24h,
                test_df_24h=test_df_24h,
                dynamic_cols=roles["dynamic_cols"],
                static_cols=roles["static_cols"],
                target_col=target_col,
                seq_len=seq_len,
                cadence_hours=cadence_hours,
            )

    oof_preds = np.full(n_tr_regime, np.nan, dtype=np.float32)
    oof_aux: Dict[str, np.ndarray] = {}
    oot_fold_preds: List[np.ndarray] = []
    oot_fold_aux: Dict[str, List[np.ndarray]] = {}
    fold_records: List[Dict[str, Any]] = []
    total_fit_sec = 0.0
    n_params = 0

    pin_mem = device.type == "cuda"
    # Tabular datasets are already in-RAM tensors: num_workers=0 avoids Colab fork CoW spikes & /dev/shm pressure.
    # Validation/OOT loaders also use 0 workers so we never keep overlapping worker pools alive simultaneously.
    train_workers = 0 if input_mode == "tabular" else int(num_workers)
    eval_workers = 0

    # Pre-extract raw tabular arrays ONCE per regime instead of copying inside every fold
    X_cont_all: Optional[np.ndarray] = None
    X_bin_all: Optional[np.ndarray] = None
    y_all_tab: Optional[np.ndarray] = None
    X_cont_te_raw: Optional[np.ndarray] = None
    X_bin_te_raw: Optional[np.ndarray] = None
    y_te_tab: Optional[np.ndarray] = None
    if input_mode == "tabular":
        cont_cols = roles["continuous_cols"]
        bin_cols = roles["binary_cols"]
        X_cont_all = tr_regime_df[cont_cols].to_numpy(dtype=np.float32)
        X_bin_all = (
            np.clip(
                np.nan_to_num(tr_regime_df[bin_cols].to_numpy(dtype=np.float32), nan=0.0),
                0.0,
                1.0,
            )
            if bin_cols
            else np.zeros((n_tr_regime, 0), dtype=np.float32)
        )
        y_all_tab = tr_regime_df[target_col].to_numpy(dtype=np.float32)
        if n_te_regime > 0:
            X_cont_te_raw = te_regime_df[cont_cols].to_numpy(dtype=np.float32)
            X_bin_te_raw = (
                np.clip(
                    np.nan_to_num(te_regime_df[bin_cols].to_numpy(dtype=np.float32), nan=0.0),
                    0.0,
                    1.0,
                )
                if bin_cols
                else np.zeros((n_te_regime, 0), dtype=np.float32)
            )
            y_te_tab = te_regime_df[target_col].to_numpy(dtype=np.float32)

    for fold_idx, (f_tr_local, f_val_local) in enumerate(splits):
        ckpt_path = save_dir / f"fold_{fold_idx}.pt"
        log_prefix = f"  [{arch_key}|{regime_name}|F{fold_idx + 1}/{len(splits)}]"

        if resume and ckpt_path.exists():
            ckpt = None
            resumed_ok = False
            try:
                ckpt = _safe_torch_load(ckpt_path)
                if (
                    ckpt.get("arch_key") == arch_key
                    and ckpt.get("loss_name") == loss_name
                    and len(ckpt.get("val_preds", [])) == len(f_val_local)
                    and len(ckpt.get("oot_preds", [])) == n_te_regime
                ):
                    val_p = np.asarray(ckpt["val_preds"], dtype=np.float32)
                    oof_preds[f_val_local] = val_p
                    for ak, av in ckpt.get("val_aux", {}).items():
                        arr = oof_aux.setdefault(ak, np.full(n_tr_regime, np.nan, dtype=np.float32))
                        arr[f_val_local] = np.asarray(av, dtype=np.float32)
                    if n_te_regime > 0:
                        oot_fold_preds.append(np.asarray(ckpt["oot_preds"], dtype=np.float32))
                        for ak, av in ckpt.get("oot_aux", {}).items():
                            oot_fold_aux.setdefault(ak, []).append(np.asarray(av, dtype=np.float32))
                    n_params = int(ckpt.get("n_params", n_params))
                    f_sec = float(ckpt.get("fit_seconds", 0.0))
                    best_ep = int(ckpt.get("best_epoch", 0))
                    best_vmae = float(ckpt.get("best_val_mae", float("nan")))
                    total_fit_sec += f_sec
                    fold_records.append({
                        "arch": arch_key,
                        "regime": regime_name,
                        "fold": fold_idx,
                        "n_params": n_params,
                        "best_epoch": best_ep,
                        "val_mae": best_vmae,
                        "fit_seconds": round(f_sec, 1),
                        "resumed": True,
                    })
                    logger.info(
                        "%s ♻ Resumed from %s (val_mae=%.3f, ep=%d)",
                        log_prefix,
                        ckpt_path.name,
                        best_vmae,
                        best_ep,
                    )
                    resumed_ok = True
            except Exception as exc:
                logger.warning("%s Could not resume %s (%s); retraining fold.", log_prefix, ckpt_path.name, exc)
            finally:
                del ckpt
            if resumed_ok:
                continue

        set_deterministic_seed(seed + fold_idx * 101)

        # Initialize fold-scoped handles so finally block can always free everything cleanly
        tr_dyn_s = tr_stat_s = oot_dyn_s = oot_stat_s = None
        X_cont_tr = X_cont_va = X_cont_te = None
        tr_gpu_store = oot_gpu_store = None
        train_ds = val_ds = oot_ds = None
        train_loader = val_loader = oot_loader = None
        model = best_state = ckpt_payload = None
        use_gpu_loader_tr = False

        try:
            if input_mode == "tabular":
                assert X_cont_all is not None and X_bin_all is not None and y_all_tab is not None
                cont_cols = roles["continuous_cols"]

                # Fit scaler + PLE bin edges STRICTLY on training fold
                cont_scaler = FoldFeatureScaler.fit(X_cont_all[f_tr_local], cont_cols)
                X_cont_tr = cont_scaler.transform(X_cont_all[f_tr_local])
                X_cont_va = cont_scaler.transform(X_cont_all[f_val_local])
                ple_edges = compute_ple_bin_edges(X_cont_tr, n_bins=24)

                model_kwargs = get_arch_model_kwargs(
                    arch_key=arch_key,
                    roles=roles,
                    loss_name=loss_name,
                    seq_len=1,
                    size_preset=size_preset,
                    ple_bin_edges=ple_edges,
                    quantiles=quantiles,
                    dropout=dropout,
                )
                scaler_state = {"cont_scaler": cont_scaler.state_dict()}

                est_tab_bytes = (
                    DeviceTabularLoader.estimate_bytes(X_cont_tr, X_bin_all[f_tr_local], y_all_tab[f_tr_local])
                    + DeviceTabularLoader.estimate_bytes(X_cont_va, X_bin_all[f_val_local], y_all_tab[f_val_local])
                )
                if gpu_resident is True:
                    use_gpu_loader_tr = device.type == "cuda"
                elif gpu_resident is False:
                    use_gpu_loader_tr = False
                else:
                    use_gpu_loader_tr = should_use_gpu_resident(device, est_tab_bytes)

                eff_bs = min(batch_size, max(8, len(f_tr_local)))
                if use_gpu_loader_tr:
                    try:
                        train_loader = DeviceTabularLoader(
                            X_cont_tr, X_bin_all[f_tr_local], y_all_tab[f_tr_local],
                            device=device, batch_size=eff_bs, shuffle=True,
                        )
                        val_loader = DeviceTabularLoader(
                            X_cont_va, X_bin_all[f_val_local], y_all_tab[f_val_local],
                            device=device, batch_size=max(eff_bs, 1024), shuffle=False,
                        )
                        X_cont_tr = X_cont_va = None
                        if fold_idx == 0:
                            logger.info("%s 🚀 GPU-resident Tabular loader active (%.1f MB VRAM)", log_prefix, est_tab_bytes / (1024 * 1024))
                    except torch.cuda.OutOfMemoryError:
                        logger.warning("%s CUDA OOM allocating GPU-resident Tabular loader; falling back to CPU DataLoader.", log_prefix)
                        train_loader = val_loader = None
                        use_gpu_loader_tr = False
                        _release_memory(device)
                if not use_gpu_loader_tr:
                    train_ds = TabularDustDataset(X_cont_tr, X_bin_all[f_tr_local], y_all_tab[f_tr_local])
                    val_ds = TabularDustDataset(X_cont_va, X_bin_all[f_val_local], y_all_tab[f_val_local])

            else:
                assert train_timeline is not None and oot_timeline_pack is not None
                oot_timeline, oot_orig_pos_all = oot_timeline_pack

                # Zero-leakage scaler fit: use ONLY training-fold stations within train_df_24h (< split_date)
                tr_station_set = set(groups_regime[f_tr_local].tolist())
                scaler_fit_orig_pos = np.flatnonzero(
                    np.isin(groups_all_tr, list(tr_station_set))
                )
                scaler_fit_tl_pos = train_timeline.map_orig_positions_to_timeline(scaler_fit_orig_pos)

                dyn_scaler = FoldFeatureScaler.fit(
                    train_timeline.dyn_raw[scaler_fit_tl_pos], roles["dynamic_cols"]
                )
                stat_scaler = (
                    FoldFeatureScaler.fit(train_timeline.stat_raw[scaler_fit_tl_pos], roles["static_cols"])
                    if roles["static_cols"]
                    else None
                )

                tr_dyn_s, tr_stat_s = build_scaled_timeline_arrays(train_timeline, dyn_scaler, stat_scaler)

                tr_tl_idx = train_timeline.map_orig_positions_to_timeline(tr_regime_pos[f_tr_local])
                va_tl_idx = train_timeline.map_orig_positions_to_timeline(tr_regime_pos[f_val_local])

                model_kwargs = get_arch_model_kwargs(
                    arch_key=arch_key,
                    roles=roles,
                    loss_name=loss_name,
                    seq_len=seq_len,
                    size_preset=size_preset,
                    quantiles=quantiles,
                    dropout=dropout,
                )
                scaler_state = {
                    "dyn_scaler": dyn_scaler.state_dict(),
                    "stat_scaler": stat_scaler.state_dict() if stat_scaler is not None else None,
                }

                est_seq_bytes = GPUTimelineStore.estimate_bytes(
                    tr_dyn_s, tr_stat_s, train_timeline.lookback_indices, train_timeline.lookback_mask, train_timeline.targets
                )
                if gpu_resident is True:
                    use_gpu_loader_tr = device.type == "cuda"
                elif gpu_resident is False:
                    use_gpu_loader_tr = False
                else:
                    use_gpu_loader_tr = should_use_gpu_resident(device, est_seq_bytes)

                eff_bs = min(batch_size, max(8, len(tr_tl_idx)))
                if use_gpu_loader_tr:
                    try:
                        tr_gpu_store = GPUTimelineStore(
                            dyn_scaled=tr_dyn_s,
                            stat_scaled=tr_stat_s,
                            lookback_indices=train_timeline.lookback_indices,
                            lookback_mask=train_timeline.lookback_mask,
                            targets=train_timeline.targets,
                            device=device,
                        )
                        train_loader = DeviceCausalSequenceLoader(
                            store=tr_gpu_store,
                            sample_timeline_indices=tr_tl_idx,
                            batch_size=eff_bs,
                            shuffle=True,
                            step_dropout=step_dropout,
                            input_noise_std=input_noise,
                            training=True,
                        )
                        val_loader = DeviceCausalSequenceLoader(
                            store=tr_gpu_store,
                            sample_timeline_indices=va_tl_idx,
                            batch_size=max(eff_bs, 1024),
                            shuffle=False,
                            step_dropout=0.0,
                            input_noise_std=0.0,
                            training=False,
                        )
                        tr_dyn_s = tr_stat_s = None  # already in VRAM; free host RAM early
                        if fold_idx == 0:
                            logger.info("%s 🚀 GPU-resident Sequence store active (%.1f MB VRAM)", log_prefix, tr_gpu_store.nbytes() / (1024 * 1024))
                    except torch.cuda.OutOfMemoryError:
                        logger.warning("%s CUDA OOM allocating GPU-resident Sequence store; falling back to CPU DataLoader.", log_prefix)
                        train_loader = val_loader = None
                        tr_gpu_store = None
                        use_gpu_loader_tr = False
                        _release_memory(device)
                if not use_gpu_loader_tr:
                    train_ds = CausalSequenceDataset(
                        dyn_scaled=tr_dyn_s,
                        stat_scaled=tr_stat_s,
                        lookback_indices=train_timeline.lookback_indices,
                        lookback_mask=train_timeline.lookback_mask,
                        targets=train_timeline.targets,
                        sample_timeline_indices=tr_tl_idx,
                        step_dropout=step_dropout,
                        input_noise_std=input_noise,
                        training=True,
                    )
                    val_ds = CausalSequenceDataset(
                        dyn_scaled=tr_dyn_s,
                        stat_scaled=tr_stat_s,
                        lookback_indices=train_timeline.lookback_indices,
                        lookback_mask=train_timeline.lookback_mask,
                        targets=train_timeline.targets,
                        sample_timeline_indices=va_tl_idx,
                        step_dropout=0.0,
                        input_noise_std=0.0,
                        training=False,
                    )

            if train_loader is None:
                eff_bs = min(batch_size, max(8, len(train_ds)))
                train_loader = DataLoader(
                    train_ds,
                    batch_size=eff_bs,
                    shuffle=True,
                    drop_last=False,
                    num_workers=train_workers,
                    pin_memory=pin_mem,
                    **_resolve_dataloader_mp_kwargs(train_workers),
                )
                val_loader = DataLoader(
                    val_ds,
                    batch_size=max(eff_bs, 256),
                    shuffle=False,
                    num_workers=eval_workers,
                    pin_memory=pin_mem,
                )

            model = build_dl_model(arch_key, model_kwargs)
            n_params = count_parameters(model)
            if fold_idx == 0:
                logger.info(
                    "%s Model built: %s params (%.2f MB fp32) | loss=%s | device=%s | amp=%s",
                    log_prefix,
                    f"{n_params:,}",
                    n_params * 4 / (1024 * 1024),
                    loss_name,
                    device,
                    str(amp_dtype) if amp_dtype is not None else "off",
                )

            best_state, best_val_mae, best_epoch, fit_sec = train_single_fold(
                model=model,
                train_loader=train_loader,
                val_loader=val_loader,
                input_mode=input_mode,
                device=device,
                amp_dtype=amp_dtype,
                loss_name=loss_name,
                tweedie_p=tweedie_p,
                quantiles=quantiles,
                epochs=epochs,
                lr=lr,
                weight_decay=weight_decay,
                patience=patience,
                grad_clip=grad_clip,
                log_prefix=log_prefix,
            )

            # Release training loader & dataset before final OOF/OOT inference
            _shutdown_dataloader(train_loader)
            train_loader = None
            train_ds = None

            # Reload best weights for OOF and OOT prediction
            model.load_state_dict(best_state)
            model.to(device)
            val_p, val_aux_d = predict_dataloader(
                model,
                val_loader,
                input_mode=input_mode,
                device=device,
                amp_dtype=amp_dtype,
                loss_name=loss_name,
                quantiles=quantiles,
            )
            oof_preds[f_val_local] = val_p
            for ak, av in val_aux_d.items():
                arr = oof_aux.setdefault(ak, np.full(n_tr_regime, np.nan, dtype=np.float32))
                arr[f_val_local] = av

            val_loader = None
            val_ds = None
            tr_gpu_store = None
            tr_dyn_s = tr_stat_s = None
            X_cont_tr = X_cont_va = None
            if use_gpu_loader_tr:
                _release_memory(device)

            # Build OOT scaled arrays & loader AFTER training arrays/VRAM store are freed
            if n_te_regime > 0:
                if input_mode == "tabular":
                    assert X_cont_te_raw is not None and X_bin_te_raw is not None and y_te_tab is not None
                    X_cont_te = cont_scaler.transform(X_cont_te_raw)
                    est_oot_tab_b = DeviceTabularLoader.estimate_bytes(X_cont_te, X_bin_te_raw, y_te_tab)
                    if use_gpu_loader_tr and should_use_gpu_resident(device, est_oot_tab_b):
                        try:
                            oot_loader = DeviceTabularLoader(
                                X_cont_te, X_bin_te_raw, y_te_tab,
                                device=device, batch_size=max(eff_bs, 1024), shuffle=False,
                            )
                            X_cont_te = None
                        except torch.cuda.OutOfMemoryError:
                            logger.warning("%s CUDA OOM allocating GPU OOT Tabular loader; falling back to CPU DataLoader.", log_prefix)
                            oot_loader = None
                            _release_memory(device)
                    if oot_loader is None:
                        oot_ds = TabularDustDataset(X_cont_te, X_bin_te_raw, y_te_tab)
                        oot_loader = DataLoader(
                            oot_ds,
                            batch_size=max(eff_bs, 256),
                            shuffle=False,
                            num_workers=eval_workers,
                            pin_memory=pin_mem,
                        )
                else:
                    oot_dyn_s, oot_stat_s = build_scaled_timeline_arrays(oot_timeline, dyn_scaler, stat_scaler)
                    oot_target_concat_pos = oot_orig_pos_all[te_regime_pos]
                    oot_tl_idx = oot_timeline.map_orig_positions_to_timeline(oot_target_concat_pos)
                    est_oot_b = GPUTimelineStore.estimate_bytes(
                        oot_dyn_s, oot_stat_s, oot_timeline.lookback_indices, oot_timeline.lookback_mask, oot_timeline.targets
                    )
                    if use_gpu_loader_tr and should_use_gpu_resident(device, est_oot_b):
                        try:
                            oot_gpu_store = GPUTimelineStore(
                                dyn_scaled=oot_dyn_s,
                                stat_scaled=oot_stat_s,
                                lookback_indices=oot_timeline.lookback_indices,
                                lookback_mask=oot_timeline.lookback_mask,
                                targets=oot_timeline.targets,
                                device=device,
                            )
                            oot_loader = DeviceCausalSequenceLoader(
                                store=oot_gpu_store,
                                sample_timeline_indices=oot_tl_idx,
                                batch_size=max(eff_bs, 1024),
                                shuffle=False,
                                training=False,
                            )
                            oot_dyn_s = oot_stat_s = None
                        except torch.cuda.OutOfMemoryError:
                            logger.warning("%s CUDA OOM allocating GPU OOT Sequence store; falling back to CPU DataLoader.", log_prefix)
                            oot_gpu_store = None
                            oot_loader = None
                            _release_memory(device)
                    if oot_loader is None:
                        oot_ds = CausalSequenceDataset(
                            dyn_scaled=oot_dyn_s,
                            stat_scaled=oot_stat_s,
                            lookback_indices=oot_timeline.lookback_indices,
                            lookback_mask=oot_timeline.lookback_mask,
                            targets=oot_timeline.targets,
                            sample_timeline_indices=oot_tl_idx,
                            step_dropout=0.0,
                            input_noise_std=0.0,
                            training=False,
                        )
                        oot_loader = DataLoader(
                            oot_ds,
                            batch_size=max(eff_bs, 256),
                            shuffle=False,
                            num_workers=eval_workers,
                            pin_memory=pin_mem,
                        )

            if oot_loader is not None:
                oot_p, oot_aux_d = predict_dataloader(
                    model,
                    oot_loader,
                    input_mode=input_mode,
                    device=device,
                    amp_dtype=amp_dtype,
                    loss_name=loss_name,
                    quantiles=quantiles,
                )
                oot_fold_preds.append(oot_p)
                for ak, av in oot_aux_d.items():
                    oot_fold_aux.setdefault(ak, []).append(av)
            else:
                oot_p = np.array([], dtype=np.float32)
                oot_aux_d = {}

            # Crash-safe fold checkpoint write
            ckpt_payload = {
                "arch_key": arch_key,
                "regime": regime_name,
                "fold": fold_idx,
                "input_mode": input_mode,
                "loss_name": loss_name,
                "tweedie_p": float(tweedie_p),
                "quantiles": list(quantiles),
                "seq_len": int(seq_len),
                "cadence_hours": float(cadence_hours),
                "feature_cols": list(feature_cols),
                "roles": roles,
                "model_kwargs": model_kwargs,
                "model_state_dict": best_state,
                "scalers": scaler_state,
                "n_params": n_params,
                "best_val_mae": float(best_val_mae),
                "best_epoch": int(best_epoch),
                "fit_seconds": float(fit_sec),
                "val_indices": f_val_local.tolist(),
                "val_preds": val_p.tolist(),
                "val_aux": {k: v.tolist() for k, v in val_aux_d.items()},
                "oot_preds": oot_p.tolist(),
                "oot_aux": {k: v.tolist() for k, v in oot_aux_d.items()},
            }
            torch.save(ckpt_payload, ckpt_path)
            total_fit_sec += fit_sec
            fold_records.append({
                "arch": arch_key,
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
            del (
                model,
                train_loader,
                val_loader,
                oot_loader,
                train_ds,
                val_ds,
                oot_ds,
                tr_gpu_store,
                oot_gpu_store,
                best_state,
                ckpt_payload,
                tr_dyn_s,
                tr_stat_s,
                oot_dyn_s,
                oot_stat_s,
                X_cont_tr,
                X_cont_va,
                X_cont_te,
            )
            _release_memory(device)

    del X_cont_all, X_bin_all, y_all_tab, X_cont_te_raw, X_bin_te_raw, y_te_tab

    # Aggregate K-fold OOT predictions (mean across CV folds)
    if oot_fold_preds:
        oot_preds = np.mean(np.stack(oot_fold_preds, axis=0), axis=0).astype(np.float32)
        oot_aux = {
            k: np.mean(np.stack(vs, axis=0), axis=0).astype(np.float32)
            for k, vs in oot_fold_aux.items()
        }
    else:
        oot_preds = np.array([], dtype=np.float32)
        oot_aux = {}

    # Save aligned OOF & OOT prediction parquet files (for hybrid stacking with Core-4!)
    _save_prediction_parquet(save_dir / "oof_preds.parquet", tr_regime_df, target_col, oof_preds, oof_aux)
    if n_te_regime > 0:
        _save_prediction_parquet(save_dir / "oot_preds.parquet", te_regime_df, target_col, oot_preds, oot_aux)

    del tr_regime_df, te_regime_df, oot_fold_preds, oot_fold_aux
    _release_memory(device)

    # Save regime manifest for DayNightDLPredictor
    regime_meta = {
        "arch_key": arch_key,
        "regime": regime_name,
        "pollutant": pollutant,
        "target_col": target_col,
        "input_mode": input_mode,
        "loss_name": loss_name,
        "quantiles": list(quantiles),
        "seq_len": int(seq_len),
        "cadence_hours": float(cadence_hours),
        "feature_cols": list(feature_cols),
        "n_folds": len(splits),
        "n_params": n_params,
        "fold_checkpoints": [str(save_dir / f"fold_{i}.pt") for i in range(len(splits))],
        "fit_total_seconds": round(total_fit_sec, 1),
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    with open(save_dir / "regime_manifest.json", "w", encoding="utf-8") as f:
        json.dump(regime_meta, f, indent=2)

    return {
        "oof_preds": oof_preds,
        "oof_aux": oof_aux,
        "oot_preds": oot_preds,
        "oot_aux": oot_aux,
        "n_params": n_params,
        "fit_total_seconds": round(total_fit_sec, 1),
        "fold_records": fold_records,
        "save_dir": str(save_dir),
    }


def _save_prediction_parquet(
    path: Path,
    meta_df: pd.DataFrame,
    target_col: str,
    preds: np.ndarray,
    aux: Dict[str, np.ndarray],
) -> None:
    out = pd.DataFrame()
    for col in ("station_code", "grid_id", "provider", "timestamp", "timestamp_utc"):
        if col in meta_df.columns:
            out[col] = meta_df[col].values
    if target_col in meta_df.columns:
        out["y_true"] = meta_df[target_col].to_numpy(dtype=np.float32)
    out["y_pred"] = np.asarray(preds, dtype=np.float32)
    for k, v in aux.items():
        out[k] = np.asarray(v, dtype=np.float32)
    out.to_parquet(path, index=False)


# ==============================================================================
# PRODUCTION INFERENCE ROUTER (Day + Night K-Fold DL Ensemble)
# ==============================================================================

class DayNightDLPredictor:
    """
    Production Day/Night DL Inference Router.
    Loads saved Day and Night K-fold PyTorch checkpoints from a router JSON manifest
    and routes daytime rows (06:00-17:59 ICT) to Day folds and nighttime rows to Night folds.
    For sequence models (01, 03, 04), automatically constructs the continuous 24h causal
    timeline before routing targets to Day vs Night models.
    """

    def __init__(
        self,
        day_manifest: Dict[str, Any],
        night_manifest: Dict[str, Any],
        tz: str = "Asia/Bangkok",
        day_start_hour: int = 6,
        day_end_hour: int = 18,
        device: str = "auto",
    ) -> None:
        self.day_manifest = day_manifest
        self.night_manifest = night_manifest
        self.tz = tz
        self.day_start_hour = int(day_start_hour)
        self.day_end_hour = int(day_end_hour)
        self.device = resolve_device(device)
        self.amp_dtype = resolve_amp_dtype(self.device, use_amp=True)

    @classmethod
    def load(cls, router_manifest_path: str | Path, device: str = "auto") -> "DayNightDLPredictor":
        p = Path(router_manifest_path)
        with open(p, "r", encoding="utf-8") as f:
            meta = json.load(f)
        day_dir = Path(meta["day_model_dir"])
        night_dir = Path(meta["night_model_dir"])
        if not day_dir.exists():
            day_dir = p.parent / day_dir.name
        if not night_dir.exists():
            night_dir = p.parent / night_dir.name
        with open(day_dir / "regime_manifest.json", "r", encoding="utf-8") as f:
            day_m = json.load(f)
        with open(night_dir / "regime_manifest.json", "r", encoding="utf-8") as f:
            night_m = json.load(f)
        # Re-resolve relative fold checkpoint paths if moved across machines/Drive
        day_m["fold_checkpoints"] = [
            str(day_dir / Path(c).name) for c in day_m["fold_checkpoints"]
        ]
        night_m["fold_checkpoints"] = [
            str(night_dir / Path(c).name) for c in night_m["fold_checkpoints"]
        ]
        return cls(
            day_manifest=day_m,
            night_manifest=night_m,
            tz=meta.get("tz", "Asia/Bangkok"),
            day_start_hour=meta.get("day_start_hour", 6),
            day_end_hour=meta.get("day_end_hour", 18),
            device=device,
        )

    def _predict_regime_subset(
        self,
        df_full_24h: pd.DataFrame,
        target_mask: np.ndarray,
        manifest: Dict[str, Any],
        batch_size: int = 512,
    ) -> np.ndarray:
        target_pos = np.flatnonzero(target_mask)
        if len(target_pos) == 0:
            return np.array([], dtype=np.float32)

        input_mode = manifest["input_mode"]
        arch_key = manifest["arch_key"]
        loss_name = manifest["loss_name"]
        quantiles = manifest.get("quantiles", DEFAULT_QUANTILES)
        feature_cols = manifest["feature_cols"]
        roles = split_feature_roles(feature_cols)

        tl: Optional[CausalTimelineIndex] = None
        if input_mode == "sequence":
            tl = CausalTimelineIndex.build(
                df_full_24h,
                dynamic_cols=roles["dynamic_cols"],
                static_cols=roles["static_cols"],
                target_col=None,
                seq_len=int(manifest["seq_len"]),
                cadence_hours=float(manifest["cadence_hours"]),
            )

        fold_preds: List[np.ndarray] = []
        try:
            for ckpt_file in manifest["fold_checkpoints"]:
                ckpt = model = ds = loader = None
                dyn_s = stat_s = X_cont = X_bin = None
                try:
                    ckpt = _safe_torch_load(Path(ckpt_file))
                    model = build_dl_model(arch_key, ckpt["model_kwargs"])
                    model.load_state_dict(ckpt["model_state_dict"])
                    model.to(self.device)

                    if input_mode == "tabular":
                        sub_df = df_full_24h.iloc[target_pos]
                        cont_scaler = FoldFeatureScaler.from_state_dict(ckpt["scalers"]["cont_scaler"])
                        X_cont = cont_scaler.transform(sub_df[roles["continuous_cols"]].to_numpy(dtype=np.float32))
                        X_bin = (
                            np.clip(
                                np.nan_to_num(sub_df[roles["binary_cols"]].to_numpy(dtype=np.float32), nan=0.0),
                                0.0,
                                1.0,
                            )
                            if roles["binary_cols"]
                            else np.zeros((len(target_pos), 0), dtype=np.float32)
                        )
                        ds = TabularDustDataset(X_cont, X_bin, np.zeros(len(target_pos), dtype=np.float32))
                    else:
                        assert tl is not None
                        dyn_scaler = FoldFeatureScaler.from_state_dict(ckpt["scalers"]["dyn_scaler"])
                        stat_sc_state = ckpt["scalers"].get("stat_scaler")
                        stat_scaler = FoldFeatureScaler.from_state_dict(stat_sc_state) if stat_sc_state else None
                        dyn_s, stat_s = build_scaled_timeline_arrays(tl, dyn_scaler, stat_scaler)
                        tl_idx = tl.map_orig_positions_to_timeline(target_pos)
                        ds = CausalSequenceDataset(
                            dyn_scaled=dyn_s,
                            stat_scaled=stat_s,
                            lookback_indices=tl.lookback_indices,
                            lookback_mask=tl.lookback_mask,
                            targets=np.zeros(len(df_full_24h), dtype=np.float32),
                            sample_timeline_indices=tl_idx,
                            step_dropout=0.0,
                            training=False,
                        )

                    loader = DataLoader(ds, batch_size=batch_size, shuffle=False, num_workers=0)
                    p_arr, _ = predict_dataloader(
                        model,
                        loader,
                        input_mode=input_mode,
                        device=self.device,
                        amp_dtype=self.amp_dtype,
                        loss_name=loss_name,
                        quantiles=quantiles,
                    )
                    fold_preds.append(p_arr)
                finally:
                    if model is not None:
                        model.cpu()
                    del model, ckpt, loader, ds, dyn_s, stat_s, X_cont, X_bin
                    _release_memory(self.device)
        finally:
            del tl
            _release_memory(self.device)

        return np.maximum(np.mean(np.stack(fold_preds, axis=0), axis=0), 0.0).astype(np.float64)

    def predict(self, df: pd.DataFrame, batch_size: int = 512) -> np.ndarray:
        """Predicts PM2.5/PM10 routing Day rows to Day model and Night rows to Night model."""
        if df.empty:
            return np.array([], dtype=np.float64)
        day_mask = assign_day_night_mask(
            df, tz=self.tz, day_start_hour=self.day_start_hour, day_end_hour=self.day_end_hour
        ).to_numpy(dtype=bool)
        preds = np.zeros(len(df), dtype=np.float64)
        if np.any(day_mask):
            preds[day_mask] = self._predict_regime_subset(df, day_mask, self.day_manifest, batch_size=batch_size)
        night_mask = ~day_mask
        if np.any(night_mask):
            preds[night_mask] = self._predict_regime_subset(df, night_mask, self.night_manifest, batch_size=batch_size)
        return np.maximum(preds, 0.0)


# ==============================================================================
# REPORT WRITERS (PER-ARCHITECTURE)
# ==============================================================================

def _fmt(val: Any, digits: int = 3) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "N/A"
    return f"{float(val):.{digits}f}"


def write_arch_reports(
    report_dir: Path,
    arch_key: str,
    pollutant: str,
    payload: Dict[str, Any],
    comparison_rows: List[Dict[str, Any]],
    fold_rows: List[Dict[str, Any]],
) -> Dict[str, Path]:
    """Writes per-architecture JSON, Markdown, and CSV benchmark reports."""
    report_dir.mkdir(parents=True, exist_ok=True)
    pol = pollutant.lower()
    pol_up = pol.upper()
    spec = ALL_DL_ARCH_REGISTRY[arch_key]

    json_path = report_dir / f"dl_{arch_key}_{pol}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, default=str)

    comp_csv = report_dir / f"dl_{arch_key}_comparison_{pol}.csv"
    pd.DataFrame(comparison_rows).to_csv(comp_csv, index=False)

    fold_csv = report_dir / f"dl_{arch_key}_folds_{pol}.csv"
    pd.DataFrame(fold_rows).to_csv(fold_csv, index=False)

    cfg = payload["config"]
    md: List[str] = [
        f"# 🧠 {spec.display_name} — Day / Night Benchmark ({pol_up})",
        "",
        f"> Generated: `{payload['generated_at']}`",
        f"> Matrix: `{cfg['matrix_path']}`",
        f"> Input Mode: `{spec.input_mode}` (seq_len={cfg['seq_len']}, cadence={cfg['cadence_hours']}h) | Loss: `{cfg['loss_name']}` | Preset: `{cfg['size_preset']}`",
        f"> Split: **Day** = `{cfg['day_start_hour']:02d}:00–{cfg['day_end_hour'] - 1:02d}:59 {cfg['tz']}` | "
        f"**Night** = `{cfg['day_end_hour']:02d}:00–{(cfg['day_start_hour'] - 1) % 24:02d}:59 {cfg['tz']}`",
        f"> Validation: GroupKFold (`cv={cfg['cv']}` by `station_code`) + Strict OOT (`>= {cfg['split_date']}`)",
        "",
        "## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)",
        "",
        "| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in comparison_rows:
        md.append(
            f"| `{r['feature_set']}` | {r['provider']} | **{r['strategy']}** | {r.get('n_params', 0):,} | "
            f"{_fmt(r['oof_all_mae'], 3)} | {_fmt(r['oof_all_r2'], 4)} | "
            f"**{_fmt(r['oot_all_mae'], 3)}** | **{_fmt(r['oot_all_r2'], 4)}** | "
            f"{_fmt(r['oot_day_mae'], 3)} | {_fmt(r['oot_night_mae'], 3)} | "
            f"{_fmt(r['oot_all_aqi_acc'], 2)} | {_fmt(r['oot_all_high_risk_recall'], 2)} | "
            f"{_fmt(r['fit_total_seconds'], 1)} |"
        )

    md += [
        "",
        "## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)",
        "",
        "| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for combo_res in payload.get("comparisons", {}).values():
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

    md += ["", "## 3. Saved Models, OOF/OOT Predictions & Router Manifests", ""]
    for combo_key, combo_res in payload.get("comparisons", {}).items():
        md.append(f"### `{combo_key}`")
        for label, pth in combo_res.get("saved_paths", {}).items():
            md.append(f"- **{label}**: `{pth}`")
        md.append("")

    md_path = report_dir / f"dl_{arch_key}_{pol}.md"
    md_path.write_text("\n".join(md), encoding="utf-8")

    return {
        "md": md_path,
        "json": json_path,
        "comparison_csv": comp_csv,
        "folds_csv": fold_csv,
    }


# ==============================================================================
# MAIN SUB-PIPELINE ENGINE (CALLED BY EACH OF THE 4 SUB-SCRIPTS & CENTRAL SCRIPT)
# ==============================================================================

def run_dl_arch_benchmark(
    arch_key: str,
    matrix_path: Path,
    pollutant: str = "pm25",
    providers: Optional[List[str]] = None,
    feature_sets: Optional[List[str]] = None,
    split_date: str = "2026-01-01",
    tz: str = "Asia/Bangkok",
    day_start_hour: int = 6,
    day_end_hour: int = 18,
    cv: int = 3,
    loss_name: Optional[str] = None,
    tweedie_p: float = 1.3,
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
    size_preset: str = "base",
    seq_len: Optional[int] = None,
    cadence_hours: float = 3.0,
    epochs: Optional[int] = None,
    batch_size: Optional[int] = None,
    lr: Optional[float] = None,
    weight_decay: Optional[float] = None,
    patience: Optional[int] = None,
    grad_clip: Optional[float] = None,
    step_dropout: Optional[float] = None,
    dropout: Optional[float] = None,
    input_noise: Optional[float] = None,
    device: str = "auto",
    use_amp: bool = True,
    num_workers: int = 2,
    skip_single_24h: bool = False,
    skip_day_night: bool = False,
    resume: bool = True,
    seed: int = 42,
    models_root: Optional[Path] = None,
    report_dir: Optional[Path] = None,
    dry_run: bool = False,
    gpu_resident: Optional[bool] = None,
) -> Dict[str, Any]:
    """Runs the complete Day/Night (+ Single 24h) benchmark for ONE DL architecture."""
    key = arch_key.lower()
    if key not in ALL_DL_ARCH_REGISTRY:
        raise ValueError(f"Unknown DL architecture '{arch_key}'. Valid: {tuple(ALL_DL_ARCH_REGISTRY)}")

    spec = ALL_DL_ARCH_REGISTRY[key]
    pol = pollutant.lower()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"
    providers = providers or ["Air4Thai"]
    feature_sets = feature_sets or ["pure_satellite", "full"]

    for fs in feature_sets:
        if fs not in FEATURE_SET_MAP:
            raise ValueError(f"Unknown feature set '{fs}'. Valid: {list(FEATURE_SET_MAP)}")

    eff_loss = (loss_name or spec.default_loss).lower()
    eff_seq_len = int(seq_len if seq_len is not None else spec.default_seq_len)
    eff_epochs = int(epochs if epochs is not None else spec.default_epochs)
    eff_bs = int(batch_size if batch_size is not None else spec.default_batch_size)
    eff_lr = float(lr if lr is not None else spec.default_lr)
    eff_wd = float(weight_decay if weight_decay is not None else spec.default_weight_decay)
    eff_patience = int(patience if patience is not None else spec.default_patience)
    eff_clip = float(grad_clip if grad_clip is not None else spec.default_grad_clip)
    eff_step_drop = float(step_dropout if step_dropout is not None else spec.default_step_dropout)
    eff_dropout = float(dropout if dropout is not None else spec.default_dropout)
    eff_input_noise = float(input_noise if input_noise is not None else spec.default_input_noise)

    torch_device = resolve_device(device)
    amp_dtype = resolve_amp_dtype(torch_device, use_amp=use_amp)
    # On CPU or tiny synthetic runs, num_workers=0 avoids multiprocessing overhead
    eff_workers = int(num_workers) if torch_device.type == "cuda" else 0

    models_out = models_root or (get_models_dir(pol) / "day_night_dl" / key)
    reports_out = report_dir or (get_reports_dir(pol) / "day_night_dl" / key)
    models_out.mkdir(parents=True, exist_ok=True)
    reports_out.mkdir(parents=True, exist_ok=True)

    logger.info("=" * 84)
    logger.info("🧠 DL DAY / NIGHT BENCHMARK — %s (%s)", spec.display_name, pol.upper())
    logger.info("  • Matrix       : %s", matrix_path)
    logger.info("  • Device / AMP : %s / %s", torch_device, str(amp_dtype) if amp_dtype else "off")
    logger.info("  • Input / Loss : %s (T=%d, %.1fh) | loss=%s (p=%.2f) | preset=%s",
                spec.input_mode, eff_seq_len, cadence_hours, eff_loss, tweedie_p, size_preset)
    logger.info(
        "  • Hyperparams  : epochs=%d, bs=%d, lr=%.2e, wd=%.2e, dropout=%.2f, step_drop=%.2f, noise=%.3f, patience=%d, clip=%.2f",
        eff_epochs, eff_bs, eff_lr, eff_wd, eff_dropout, eff_step_drop, eff_input_noise, eff_patience, eff_clip,
    )
    logger.info("  • Providers    : %s | Feature Sets: %s", providers, feature_sets)
    logger.info("  • Day Window   : %02d:00–%02d:59 %s (Night: %02d:00–%02d:59)",
                day_start_hour, day_end_hour - 1, tz, day_end_hour, (day_start_hour - 1) % 24)
    logger.info("  • CV / OOT     : GroupKFold cv=%d | OOT >= %s | Resume=%s", cv, split_date, resume)
    logger.info("  • Models Dir   : %s", models_out)
    logger.info("  • Reports Dir  : %s", reports_out)
    logger.info("=" * 84)

    # Load ONLY required columns from Parquet to reduce RAM footprint by ~30-40% on Colab
    needed_cols = {
        target_col,
        "station_code",
        "grid_id",
        "provider",
        "source",
        "timestamp",
        "timestamp_utc",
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

    if target_col not in df.columns:
        raise ValueError(f"Target column '{target_col}' not found in {matrix_path}.")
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
        "arch_key": key,
        "arch_display_name": spec.display_name,
        "input_mode": spec.input_mode,
        "pollutant": pol,
        "config": {
            "matrix_path": str(matrix_path),
            "providers": providers,
            "feature_sets": feature_sets,
            "split_date": split_date,
            "tz": tz,
            "day_start_hour": day_start_hour,
            "day_end_hour": day_end_hour,
            "cv": cv,
            "loss_name": eff_loss,
            "tweedie_p": tweedie_p,
            "quantiles": list(quantiles),
            "size_preset": size_preset,
            "seq_len": eff_seq_len,
            "cadence_hours": cadence_hours,
            "epochs": eff_epochs,
            "batch_size": eff_bs,
            "lr": eff_lr,
            "weight_decay": eff_wd,
            "patience": eff_patience,
            "grad_clip": eff_clip,
            "step_dropout": eff_step_drop,
            "dropout": eff_dropout,
            "input_noise": eff_input_noise,
            "skip_single_24h": bool(skip_single_24h),
            "skip_day_night": bool(skip_day_night),
            "device": str(torch_device),
            "amp": str(amp_dtype) if amp_dtype else "off",
            "models_root": str(models_out),
            "report_dir": str(reports_out),
        },
        "comparisons": {},
    }
    comparison_rows: List[Dict[str, Any]] = []
    all_fold_rows: List[Dict[str, Any]] = []

    for fs_name in feature_sets:
        fs_schema = FEATURE_SET_MAP[fs_name]
        active_cols = resolve_active_feature_columns(train_all, fs_schema)
        if not active_cols:
            logger.warning("Feature set '%s' has no matching columns; skipping.", fs_name)
            continue
        if fs_name == "full_ecmwf":
            ecmwf_loaded = [c for c in (ECMWF_BONUS_FEATURE_COLUMNS + ECMWF_DERIVED_FEATURE_COLUMNS) if c in active_cols]
            if not ecmwf_loaded:
                logger.warning(
                    "⚠ Feature set 'full_ecmwf' found 0 ECMWF bonus columns in %s! "
                    "Run expand_historical_dataset.py (Phase 3 + Phase 5) or pass --matrix pointing to an ECMWF-enriched matrix.",
                    matrix_path,
                )
            else:
                logger.info(
                    "  ✓ [full_ecmwf] Unlocked %d ECMWF atmospheric/derived features: %s",
                    len(ecmwf_loaded), ", ".join(ecmwf_loaded),
                )
            hotspot_loaded = [c for c in HOTSPOT_FEATURE_COLUMNS if c in active_cols]
            if hotspot_loaded:
                logger.info(
                    "  ✓ [full_ecmwf] Unlocked %d causal FIRMS hotspot features: %s",
                    len(hotspot_loaded), ", ".join(hotspot_loaded),
                )
        roles = split_feature_roles(active_cols)

        for prov in providers:
            tr_p = filter_provider(train_all, prov)
            te_p = filter_provider(test_all, prov)
            if len(tr_p) < 10:
                logger.warning("[%s | %s] Too few training rows (%d); skipping.", fs_name, prov, len(tr_p))
                continue

            tr_day_mask = assign_day_night_mask(
                tr_p, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour
            ).to_numpy(dtype=bool)
            te_day_mask = (
                assign_day_night_mask(
                    te_p, tz=tz, day_start_hour=day_start_hour, day_end_hour=day_end_hour
                ).to_numpy(dtype=bool)
                if not te_p.empty
                else np.array([], dtype=bool)
            )
            tr_all_mask = np.ones(len(tr_p), dtype=bool)
            te_all_mask = np.ones(len(te_p), dtype=bool)

            n_groups = int(len(set(derive_groups(tr_p).tolist())))
            logger.info("\n" + "-" * 80)
            logger.info(
                "▶ [%s | %s | %s] features=%d (dyn=%d, stat=%d) | stations=%d | "
                "Train(All=%d, Day=%d, Night=%d) | OOT(All=%d, Day=%d, Night=%d)",
                key, fs_name, prov, len(active_cols),
                len(roles["dynamic_cols"]), len(roles["static_cols"]), n_groups,
                len(tr_p), int(tr_day_mask.sum()), int((~tr_day_mask).sum()),
                len(te_p), int(te_day_mask.sum()), int((~te_day_mask).sum()),
            )
            logger.info("-" * 80)

            combo_key = f"{fs_name}__{prov.lower()}"
            if dry_run:
                payload["comparisons"][combo_key] = {
                    "feature_set": fs_name,
                    "provider": prov,
                    "n_features": len(active_cols),
                    "n_dynamic": len(roles["dynamic_cols"]),
                    "n_static": len(roles["static_cols"]),
                    "n_groups": n_groups,
                    "train_counts": {
                        "all": len(tr_p),
                        "day": int(tr_day_mask.sum()),
                        "night": int((~tr_day_mask).sum()),
                    },
                    "oot_counts": {
                        "all": len(te_p),
                        "day": int(te_day_mask.sum()),
                        "night": int((~te_day_mask).sum()),
                    },
                    "status": "dry-run",
                }
                continue

            # Build full 24h causal timelines ONCE per (feature_set, provider) for sequence models
            shared_train_tl: Optional[CausalTimelineIndex] = None
            shared_oot_pack: Optional[Tuple[CausalTimelineIndex, np.ndarray]] = None
            if spec.input_mode == "sequence":
                t_tl = time.perf_counter()
                shared_train_tl = CausalTimelineIndex.build(
                    tr_p,
                    dynamic_cols=roles["dynamic_cols"],
                    static_cols=roles["static_cols"],
                    target_col=target_col,
                    seq_len=eff_seq_len,
                    cadence_hours=cadence_hours,
                )
                shared_oot_pack = _build_oot_timeline_with_history(
                    train_df_24h=tr_p,
                    test_df_24h=te_p,
                    dynamic_cols=roles["dynamic_cols"],
                    static_cols=roles["static_cols"],
                    target_col=target_col,
                    seq_len=eff_seq_len,
                    cadence_hours=cadence_hours,
                )
                mean_cov = float(shared_train_tl.lookback_mask.mean() * 100.0)
                logger.info(
                    "  ⏱ Built 24h CausalTimelineIndex (T=%d, %.1fh) in %.2fs | Mean 48h slot coverage: %.1f%%",
                    eff_seq_len, cadence_hours, time.perf_counter() - t_tl, mean_cov,
                )

            prov_slug = prov.lower()
            saved_paths: Dict[str, str] = {}
            y_tr_all = tr_p[target_col].to_numpy(dtype=np.float64)
            y_te_all = te_p[target_col].to_numpy(dtype=np.float64) if not te_p.empty else np.array([], dtype=np.float64)

            common_kwargs = dict(
                arch_key=key,
                spec=spec,
                train_df_24h=tr_p,
                test_df_24h=te_p,
                feature_cols=active_cols,
                target_col=target_col,
                pollutant=pol,
                cv=cv,
                loss_name=eff_loss,
                tweedie_p=tweedie_p,
                quantiles=quantiles,
                size_preset=size_preset,
                seq_len=eff_seq_len,
                cadence_hours=cadence_hours,
                epochs=eff_epochs,
                batch_size=eff_bs,
                lr=eff_lr,
                weight_decay=eff_wd,
                patience=eff_patience,
                grad_clip=eff_clip,
                step_dropout=eff_step_drop,
                dropout=eff_dropout,
                input_noise=eff_input_noise,
                device=torch_device,
                amp_dtype=amp_dtype,
                num_workers=eff_workers,
                seed=seed,
                resume=resume,
                train_timeline=shared_train_tl,
                oot_timeline_pack=shared_oot_pack,
                gpu_resident=gpu_resident,
            )

            # ------------------------------------------------------------------
            # A. Single 24h Model (Baseline)
            # ------------------------------------------------------------------
            single_summary: Dict[str, Any] = {}
            if not skip_single_24h:
                s_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_single24h_{pol}"
                logger.info("  [1/3] Training SINGLE 24h (%s) -> %s", key, s_dir.name)
                res_24h = _train_regime_cv(
                    regime_name="single24h",
                    train_target_mask=tr_all_mask,
                    test_target_mask=te_all_mask,
                    save_dir=s_dir,
                    **common_kwargs,
                )
                for fr in res_24h["fold_records"]:
                    fr.update({"feature_set": fs_name, "provider": prov})
                    all_fold_rows.append(fr)
                saved_paths["single_24h_model_dir"] = str(s_dir)

                oof_p = res_24h["oof_preds"]
                oof_all_m = compute_full_slice_metrics(y_tr_all, oof_p, pollutant=pol)
                oof_day_m = compute_full_slice_metrics(y_tr_all[tr_day_mask], oof_p[tr_day_mask], pollutant=pol)
                oof_night_m = compute_full_slice_metrics(y_tr_all[~tr_day_mask], oof_p[~tr_day_mask], pollutant=pol)

                oot_p = None
                if not te_p.empty:
                    oot_p = res_24h["oot_preds"]
                    oot_all_m = compute_full_slice_metrics(y_te_all, oot_p, pollutant=pol)
                    oot_day_m = compute_full_slice_metrics(y_te_all[te_day_mask], oot_p[te_day_mask], pollutant=pol)
                    oot_night_m = compute_full_slice_metrics(y_te_all[~te_day_mask], oot_p[~te_day_mask], pollutant=pol)
                else:
                    oot_all_m = oot_day_m = oot_night_m = compute_full_slice_metrics([], [], pollutant=pol)

                single_summary = {
                    "n_params": res_24h["n_params"],
                    "fit_total_seconds": res_24h["fit_total_seconds"],
                    "oof_all": oof_all_m,
                    "oof_day": oof_day_m,
                    "oof_night": oof_night_m,
                    "oot_all": oot_all_m,
                    "oot_day": oot_day_m,
                    "oot_night": oot_night_m,
                }
                comparison_rows.append({
                    "arch": key,
                    "feature_set": fs_name,
                    "provider": prov,
                    "strategy": "Single 24h",
                    "loss": eff_loss,
                    "n_features": len(active_cols),
                    "n_params": res_24h["n_params"],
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
                    "fit_total_seconds": res_24h["fit_total_seconds"],
                })
                logger.info(
                    "  ✓ [Single 24h] OOF MAE=%.3f (R²=%.4f) | OOT All MAE=%.3f (R²=%.4f) | Day=%.3f | Night=%.3f",
                    oof_all_m["mae"], oof_all_m["r2"], oot_all_m["mae"], oot_all_m["r2"],
                    oot_day_m["mae"], oot_night_m["mae"],
                )
                # Free Single-24h arrays immediately before training Day & Night regimes
                del res_24h, oof_p, oot_p
                _release_memory(torch_device)

            # ------------------------------------------------------------------
            # B. Day Model (06:00-17:59 local) + Night Model (18:00-05:59 local)
            # ------------------------------------------------------------------
            if skip_day_night:
                payload["comparisons"][combo_key] = {
                    "feature_set": fs_name,
                    "provider": prov,
                    "n_features": len(active_cols),
                    "n_dynamic": len(roles["dynamic_cols"]),
                    "n_static": len(roles["static_cols"]),
                    "n_groups": n_groups,
                    "train_counts": {
                        "all": len(tr_p),
                        "day": int(tr_day_mask.sum()),
                        "night": int((~tr_day_mask).sum()),
                    },
                    "oot_counts": {
                        "all": len(te_p),
                        "day": int(te_day_mask.sum()),
                        "night": int((~te_day_mask).sum()),
                    },
                    "single_24h": single_summary,
                    "saved_paths": saved_paths,
                }
                write_arch_reports(reports_out, key, pol, payload, comparison_rows, all_fold_rows)
                del (
                    common_kwargs,
                    shared_train_tl,
                    shared_oot_pack,
                    tr_p,
                    te_p,
                    y_tr_all,
                    y_te_all,
                    tr_day_mask,
                    te_day_mask,
                )
                _release_memory(torch_device)
                continue

            if int(tr_day_mask.sum()) < 4 or int((~tr_day_mask).sum()) < 4:
                logger.warning("[%s | %s] Insufficient Day or Night rows; skipping split.", fs_name, prov)
                del common_kwargs, shared_train_tl, shared_oot_pack, tr_p, te_p, y_tr_all, y_te_all
                _release_memory(torch_device)
                continue

            d_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_day_{pol}"
            logger.info("  [2/3] Training DAY (%02d-%02d %s) -> %s", day_start_hour, day_end_hour, tz, d_dir.name)
            res_day = _train_regime_cv(
                regime_name="day",
                train_target_mask=tr_day_mask,
                test_target_mask=te_day_mask,
                save_dir=d_dir,
                **common_kwargs,
            )
            for fr in res_day["fold_records"]:
                fr.update({"feature_set": fs_name, "provider": prov})
                all_fold_rows.append(fr)
            saved_paths["day_model_dir"] = str(d_dir)

            n_dir = models_out / f"exp_2km_{fs_name}_{prov_slug}_night_{pol}"
            logger.info("  [3/3] Training NIGHT (%02d-%02d %s) -> %s", day_end_hour, day_start_hour, tz, n_dir.name)
            res_night = _train_regime_cv(
                regime_name="night",
                train_target_mask=~tr_day_mask,
                test_target_mask=~te_day_mask,
                save_dir=n_dir,
                **common_kwargs,
            )
            for fr in res_night["fold_records"]:
                fr.update({"feature_set": fs_name, "provider": prov})
                all_fold_rows.append(fr)
            saved_paths["night_model_dir"] = str(n_dir)

            # Save Day/Night DL Router Manifest
            router_path = models_out / f"day_night_dl_router_{key}_{fs_name}_{prov_slug}_{pol}.json"
            router_meta = {
                "arch_key": key,
                "arch_display_name": spec.display_name,
                "input_mode": spec.input_mode,
                "pollutant": pol,
                "target_col": target_col,
                "feature_set": fs_name,
                "provider": prov,
                "loss_name": eff_loss,
                "feature_names": list(active_cols),
                "seq_len": eff_seq_len,
                "cadence_hours": cadence_hours,
                "tz": tz,
                "day_start_hour": day_start_hour,
                "day_end_hour": day_end_hour,
                "day_model_dir": str(d_dir),
                "night_model_dir": str(n_dir),
                "n_params_per_model": res_day["n_params"],
                "generated_at": datetime.now(timezone.utc).isoformat(),
            }
            with open(router_path, "w", encoding="utf-8") as f:
                json.dump(router_meta, f, indent=2)
            saved_paths["router_manifest"] = str(router_path)

            # Stitch Day + Night OOF predictions back to full 24h order
            stitched_oof = np.full(len(tr_p), np.nan, dtype=np.float32)
            stitched_oof[tr_day_mask] = res_day["oof_preds"]
            stitched_oof[~tr_day_mask] = res_night["oof_preds"]

            sp_oof_all = compute_full_slice_metrics(y_tr_all, stitched_oof, pollutant=pol)
            sp_oof_day = compute_full_slice_metrics(y_tr_all[tr_day_mask], res_day["oof_preds"], pollutant=pol)
            sp_oof_night = compute_full_slice_metrics(y_tr_all[~tr_day_mask], res_night["oof_preds"], pollutant=pol)

            # Stitch Day + Night OOT predictions
            stitched_oot = None
            if not te_p.empty:
                stitched_oot = np.full(len(te_p), np.nan, dtype=np.float32)
                if np.any(te_day_mask):
                    stitched_oot[te_day_mask] = res_day["oot_preds"]
                if np.any(~te_day_mask):
                    stitched_oot[~te_day_mask] = res_night["oot_preds"]
                sp_oot_all = compute_full_slice_metrics(y_te_all, stitched_oot, pollutant=pol)
                sp_oot_day = compute_full_slice_metrics(y_te_all[te_day_mask], res_day["oot_preds"], pollutant=pol)
                sp_oot_night = compute_full_slice_metrics(y_te_all[~te_day_mask], res_night["oot_preds"], pollutant=pol)
                # Also save stitched 24h routed OOT predictions for easy ensemble blending
                _save_prediction_parquet(
                    models_out / f"stitched_day_night_oot_{fs_name}_{prov_slug}_{pol}.parquet",
                    te_p,
                    target_col,
                    stitched_oot,
                    {},
                )
            else:
                sp_oot_all = sp_oot_day = sp_oot_night = compute_full_slice_metrics([], [], pollutant=pol)

            _save_prediction_parquet(
                models_out / f"stitched_day_night_oof_{fs_name}_{prov_slug}_{pol}.parquet",
                tr_p,
                target_col,
                stitched_oof,
                {},
            )

            split_fit_sec = round(res_day["fit_total_seconds"] + res_night["fit_total_seconds"], 1)
            split_summary = {
                "n_params_per_model": res_day["n_params"],
                "fit_total_seconds": split_fit_sec,
                "day_fit_seconds": res_day["fit_total_seconds"],
                "night_fit_seconds": res_night["fit_total_seconds"],
                "oof_all": sp_oof_all,
                "oof_day": sp_oof_day,
                "oof_night": sp_oof_night,
                "oot_all": sp_oot_all,
                "oot_day": sp_oot_day,
                "oot_night": sp_oot_night,
            }
            comparison_rows.append({
                "arch": key,
                "feature_set": fs_name,
                "provider": prov,
                "strategy": f"Day/Night ({day_start_hour:02d}-{day_end_hour:02d} ICT)",
                "loss": eff_loss,
                "n_features": len(active_cols),
                "n_params": res_day["n_params"],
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
                "fit_total_seconds": split_fit_sec,
            })
            logger.info(
                "  ✓ [Day/Night]  OOF MAE=%.3f (R²=%.4f) | OOT All MAE=%.3f (R²=%.4f) | Day=%.3f | Night=%.3f",
                sp_oof_all["mae"], sp_oof_all["r2"], sp_oot_all["mae"], sp_oot_all["r2"],
                sp_oot_day["mae"], sp_oot_night["mae"],
            )

            # Compute Delta (Day/Night Split minus Single 24h)
            delta: Dict[str, Any] = {}
            if (
                single_summary
                and not np.isnan(sp_oot_all["mae"])
                and not np.isnan(single_summary["oot_all"]["mae"])
            ):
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
                    "  📊 [VERDICT %s|%s] ΔOOT MAE=%+.3f | ΔR²=%+.4f | ΔDay=%+.3f | ΔNight=%+.3f -> %s",
                    key, combo_key, d_mae, d_r2, d_day_mae, d_night_mae, verdict,
                )

            payload["comparisons"][combo_key] = {
                "feature_set": fs_name,
                "provider": prov,
                "n_features": len(active_cols),
                "n_dynamic": len(roles["dynamic_cols"]),
                "n_static": len(roles["static_cols"]),
                "n_groups": n_groups,
                "train_counts": {
                    "all": len(tr_p),
                    "day": int(tr_day_mask.sum()),
                    "night": int((~tr_day_mask).sum()),
                },
                "oot_counts": {
                    "all": len(te_p),
                    "day": int(te_day_mask.sum()),
                    "night": int((~te_day_mask).sum()),
                },
                "single_24h": single_summary,
                "day_night_split": split_summary,
                "delta_split_minus_single": delta,
                "saved_paths": saved_paths,
            }

            # Crash-safe incremental report write after every combo
            write_arch_reports(reports_out, key, pol, payload, comparison_rows, all_fold_rows)

            # Explicitly release ALL combo-level references (including common_kwargs!)
            del (
                common_kwargs,
                shared_train_tl,
                shared_oot_pack,
                res_day,
                res_night,
                stitched_oof,
                stitched_oot,
                tr_p,
                te_p,
                y_tr_all,
                y_te_all,
                tr_day_mask,
                te_day_mask,
            )
            _release_memory(torch_device)

    del train_all, test_all
    _release_memory(torch_device)

    written = write_arch_reports(reports_out, key, pol, payload, comparison_rows, all_fold_rows)
    logger.info("\n" + "=" * 84)
    logger.info("🎉 DL BENCHMARK COMPLETE — %s (%s)", spec.display_name, pol.upper())
    for k_rep, p_rep in written.items():
        logger.info("  • %-16s -> %s", k_rep, p_rep)
    logger.info("=" * 84)
    payload["report_paths"] = {k_rep: str(v_rep) for k_rep, v_rep in written.items()}
    return payload


# ==============================================================================
# SHARED CLI BUILDER FOR ALL 4 SUB-PIPELINES
# ==============================================================================

def intercept_early_path_args(argv: Optional[Sequence[str]] = None) -> None:
    """Intercepts --dir-data / --dir-output into env vars before src.config.paths import."""
    args_list = list(argv) if argv is not None else sys.argv[1:]
    for i, arg in enumerate(args_list):
        if arg in ("--dir-data", "--data-dir") and i + 1 < len(args_list):
            os.environ["DUST_DATA_DIR"] = str(Path(args_list[i + 1]).resolve())
        elif arg.startswith(("--dir-data=", "--data-dir=")):
            os.environ["DUST_DATA_DIR"] = str(Path(arg.split("=", 1)[1]).resolve())
        elif arg in ("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir") and i + 1 < len(args_list):
            os.environ["DUST_OUTPUTS_DIR"] = str(Path(args_list[i + 1]).resolve())
        elif arg.startswith(("--dir-output=", "--output-dir=", "--dir-outputs=", "--outputs-dir=")):
            os.environ["DUST_OUTPUTS_DIR"] = str(Path(arg.split("=", 1)[1]).resolve())


def add_common_dl_cli_args(parser: argparse.ArgumentParser, spec: Optional[DLArchSpec] = None) -> None:
    """Adds standard Colab-ready CLI arguments shared by all 4 sub-pipelines and central script."""
    parser.add_argument("--dir-data", "--data-dir", dest="dir_data", default=None,
                        help="Data directory (e.g. /content/drive/MyDrive/dust_project/data)")
    parser.add_argument("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir", dest="dir_output", default=None,
                        help="Outputs directory (e.g. /content/drive/MyDrive/dust_project/outputs)")
    parser.add_argument("--matrix", default=None,
                        help="Explicit path to unified_<pollutant>_matrix.parquet")
    parser.add_argument("--pollutant", default="pm25", choices=["pm25", "pm10"])
    parser.add_argument("--providers", default="Air4Thai",
                        help="Comma-separated providers: Air4Thai, AirGradient, Combined (default: Air4Thai)")
    parser.add_argument("--feature-sets", default="pure_satellite,full",
                        help="Comma-separated feature sets: pure_satellite, full, full_ecmwf (default: pure_satellite,full)")
    parser.add_argument("--split-date", default="2026-01-01",
                        help="Out-of-Time train/test cutoff date (default: 2026-01-01)")
    parser.add_argument("--tz", default="Asia/Bangkok",
                        help="Local timezone for Day/Night boundary (default: Asia/Bangkok)")
    parser.add_argument("--day-start-hour", type=int, default=6,
                        help="Day window start hour inclusive in local tz (default: 6 -> 06:00)")
    parser.add_argument("--day-end-hour", type=int, default=18,
                        help="Day window end hour exclusive in local tz (default: 18 -> 17:59)")
    parser.add_argument("--cv", type=int, default=3,
                        help="GroupKFold CV splits by station_code (default: 3)")

    default_loss = spec.default_loss if spec else None
    parser.add_argument("--loss", default=default_loss, choices=["tweedie", "hybrid", "pinball"],
                        help=f"Loss function override (default for this arch: {default_loss or 'per-arch default'})")
    parser.add_argument("--tweedie-p", type=float, default=1.3,
                        help="Tweedie variance power p in (1, 2) (default: 1.3)")
    parser.add_argument("--size", dest="size_preset", default="base", choices=["compact", "base", "large"],
                        help="Parameter budget preset (default: base)")
    parser.add_argument("--seq-len", type=int, default=(spec.default_seq_len if spec else None),
                        help="Causal lookback steps T (default: 17 = 48h @ 3h cadence; 1 for TabM)")
    parser.add_argument("--cadence-hours", type=float, default=3.0,
                        help="Satellite temporal cadence in hours (default: 3.0)")
    parser.add_argument("--epochs", type=int, default=(spec.default_epochs if spec else None),
                        help="Max training epochs per fold")
    parser.add_argument("--batch-size", type=int, default=(spec.default_batch_size if spec else None),
                        help="Mini-batch size")
    parser.add_argument("--lr", type=float, default=(spec.default_lr if spec else None),
                        help="Peak AdamW learning rate")
    parser.add_argument("--weight-decay", type=float, default=(spec.default_weight_decay if spec else None),
                        help="AdamW weight decay")
    parser.add_argument("--patience", type=int, default=(spec.default_patience if spec else None),
                        help="Early stopping patience on GroupKFold Val MAE")
    parser.add_argument("--grad-clip", type=float, default=(spec.default_grad_clip if spec else None),
                        help="Max gradient L2 norm clipping")
    parser.add_argument("--step-dropout", type=float, default=(spec.default_step_dropout if spec else None),
                        help="Historical time-step dropout probability during training (sequence models)")
    parser.add_argument("--dropout", type=float, default=(spec.default_dropout if spec else None),
                        help="Architecture dropout rate override (default: per-arch spec)")
    parser.add_argument("--input-noise", type=float, default=(spec.default_input_noise if spec else None),
                        help="Gaussian input noise std on scaled dynamic features during training (sequence models)")
    parser.add_argument("--device", default="auto",
                        help="PyTorch device: auto, cuda, cpu, mps (default: auto)")
    parser.add_argument("--no-amp", dest="use_amp", action="store_false", default=True,
                        help="Disable mixed precision AMP on CUDA")
    parser.add_argument("--gpu-resident", dest="gpu_resident", action="store_true", default=None,
                        help="Keep timeline/dataset tensors resident in GPU VRAM (default: auto when CUDA VRAM fits)")
    parser.add_argument("--no-gpu-resident", dest="gpu_resident", action="store_false",
                        help="Disable GPU-resident fast loader and use CPU DataLoader")
    parser.add_argument("--num-workers", type=int, default=2,
                        help="DataLoader worker processes on CUDA (default: 2; always 0 on CPU)")
    parser.add_argument("--skip-single-24h", action="store_true", default=False,
                        help="Skip Single 24h baseline and train Day + Night models only")
    parser.add_argument("--skip-day-night", action="store_true", default=False,
                        help="Skip Day + Night split models and train Single 24h only (faster on Colab)")
    parser.add_argument("--resume", dest="resume", action="store_true", default=True,
                        help="Resume completed folds from checkpoints (default: True)")
    parser.add_argument("--no-resume", dest="resume", action="store_false",
                        help="Force retraining all folds from scratch")
    parser.add_argument("--seed", type=int, default=42,
                        help="Random seed (default: 42)")
    parser.add_argument("--models-root", default=None,
                        help="Optional explicit directory for saving checkpoints/predictions (overrides default)")
    parser.add_argument("--report-dir", default=None,
                        help="Optional explicit directory for saving reports (overrides default)")
    parser.add_argument("--dry-run", action="store_true", default=False,
                        help="Inspect split counts and schema without training")


def run_subpipeline_cli(arch_key: str, argv: Optional[List[str]] = None) -> Dict[str, Any]:
    """Entrypoint helper invoked by each of the standalone v1 sub-pipeline scripts."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    )
    spec = ALL_DL_ARCH_REGISTRY[arch_key]
    parser = argparse.ArgumentParser(
        description=f"Standalone Day/Night DL Sub-Pipeline: {spec.display_name}"
    )
    add_common_dl_cli_args(parser, spec=spec)
    args = parser.parse_args(argv)

    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    ensure_directories(seed_reference_data=False)

    matrix_path = resolve_matrix_path(args.pollutant, args.matrix)
    providers = [x.strip() for x in args.providers.split(",") if x.strip()]
    feature_sets = [x.strip() for x in args.feature_sets.split(",") if x.strip()]

    return run_dl_arch_benchmark(
        arch_key=arch_key,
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
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        weight_decay=args.weight_decay,
        patience=args.patience,
        grad_clip=args.grad_clip,
        step_dropout=args.step_dropout,
        dropout=args.dropout,
        input_noise=args.input_noise,
        device=args.device,
        use_amp=args.use_amp,
        num_workers=args.num_workers,
        skip_single_24h=args.skip_single_24h,
        skip_day_night=args.skip_day_night,
        resume=args.resume,
        seed=args.seed,
        models_root=Path(args.models_root) if args.models_root else None,
        report_dir=Path(args.report_dir) if args.report_dir else None,
        dry_run=args.dry_run,
        gpu_resident=args.gpu_resident,
    )


def run_v2_subpipeline_cli(arch_key: str, argv: Optional[List[str]] = None) -> Dict[str, Any]:
    """
    Entrypoint helper for v2 standalone DL sub-pipelines (05_vsn_tcn_patch, 06_ssm_gru_vsn).
    Defaults to Single 24h (pass --include-day-night to also train Day/Night split) and writes
    cleanly under outputs/<pol>/{models,reports}/dl_v2/<arch_key>/.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    )
    spec = ALL_DL_ARCH_REGISTRY[arch_key]
    parser = argparse.ArgumentParser(
        description=f"Standalone Next-Gen v2 DL Sub-Pipeline: {spec.display_name}"
    )
    add_common_dl_cli_args(parser, spec=spec)
    parser.add_argument(
        "--include-day-night",
        action="store_true",
        default=False,
        help="Also train Day/Night split models in addition to Single 24h (v2 defaults to Single 24h only)",
    )
    args = parser.parse_args(argv)

    if args.dir_data or args.dir_output:
        configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)
    ensure_directories(seed_reference_data=False)

    pol = args.pollutant.lower()
    matrix_path = resolve_matrix_path(pol, args.matrix)
    providers = [x.strip() for x in args.providers.split(",") if x.strip()]
    feature_sets = [x.strip() for x in args.feature_sets.split(",") if x.strip()]

    models_root = Path(args.models_root) if args.models_root else (get_models_dir(pol) / "dl_v2" / arch_key)
    report_dir = Path(args.report_dir) if args.report_dir else (get_reports_dir(pol) / "dl_v2" / arch_key)
    eff_skip_day_night = (not args.include_day_night) or bool(args.skip_day_night)

    return run_dl_arch_benchmark(
        arch_key=arch_key,
        matrix_path=matrix_path,
        pollutant=pol,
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
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        weight_decay=args.weight_decay,
        patience=args.patience,
        grad_clip=args.grad_clip,
        step_dropout=args.step_dropout,
        dropout=args.dropout,
        input_noise=args.input_noise,
        device=args.device,
        use_amp=args.use_amp,
        num_workers=args.num_workers,
        skip_single_24h=args.skip_single_24h,
        skip_day_night=eff_skip_day_night,
        resume=args.resume,
        seed=args.seed,
        models_root=models_root,
        report_dir=report_dir,
        dry_run=args.dry_run,
        gpu_resident=args.gpu_resident,
    )
