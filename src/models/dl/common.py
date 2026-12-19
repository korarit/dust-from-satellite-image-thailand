"""
Shared Deep Learning Core Utilities for Thailand Dust Nowcasting
(Losses, Numerical Embeddings, Train-Fold Scaler, AMP & Seeding Helpers).

Pure PyTorch implementation — zero extra external DL dependencies required on Colab.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

BINARY_FLAG_COLUMNS: Tuple[str, ...] = (
    "temporal_delta_valid",
    "imputed_flag",
    "cloud_occluded_flag",
)

STATIC_TOPO_COLUMNS: Tuple[str, ...] = (
    "elevation_m",
    "tpi_index",
    "slope_deg",
    "aspect_sin",
    "aspect_cos",
    "elevation_std",
    "relief_m",
    "dist_coast_km",
)

DEFAULT_QUANTILES: Tuple[float, ...] = (0.10, 0.50, 0.90)


# ==============================================================================
# SEEDING, DEVICE & AMP UTILITIES
# ==============================================================================

def set_deterministic_seed(seed: int = 42) -> None:
    """Sets deterministic random seeds across Python, NumPy, and PyTorch."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)


def resolve_device(device: str = "auto") -> torch.device:
    """Resolves torch.device ('auto' prefers CUDA, then MPS, then CPU)."""
    req = (device or "auto").strip().lower()
    if req == "auto":
        if torch.cuda.is_available():
            return torch.device("cuda")
        if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            return torch.device("mps")
        return torch.device("cpu")
    return torch.device(req)


def resolve_amp_dtype(device: torch.device, use_amp: bool = True) -> Optional[torch.dtype]:
    """Selects optimal AMP dtype (bf16 on Ampere+/L4/A100, fp16 on T4, None on CPU)."""
    if not use_amp or device.type != "cuda":
        return None
    if hasattr(torch.cuda, "is_bf16_supported") and torch.cuda.is_bf16_supported():
        return torch.bfloat16
    return torch.float16


def configure_torch_fast_math(device: torch.device) -> None:
    """Enables TF32 and cuDNN autotuner on CUDA (significant speedup on L4 / Ampere+ Ada GPUs)."""
    if device.type != "cuda":
        return
    try:
        torch.backends.cuda.matmul.allow_tf32 = True
        torch.backends.cudnn.allow_tf32 = True
        torch.backends.cudnn.benchmark = True
        if hasattr(torch, "set_float32_matmul_precision"):
            torch.set_float32_matmul_precision("high")
    except Exception:
        pass


def should_use_gpu_resident(
    device: torch.device,
    estimated_bytes: int,
    safety_ratio: float = 0.55,
) -> bool:
    """
    Returns True when `device` is CUDA and `estimated_bytes` fits comfortably inside
    `free_vram * safety_ratio` (safe for Colab T4/L4/A100 including parallel jobs).
    """
    if device.type != "cuda" or not torch.cuda.is_available():
        return False
    try:
        dev_idx = device.index if device.index is not None else torch.cuda.current_device()
        free_bytes, _total_bytes = torch.cuda.mem_get_info(dev_idx)
        return int(estimated_bytes) <= int(float(free_bytes) * float(safety_ratio))
    except Exception:
        return False


def count_parameters(model: nn.Module) -> int:
    """Counts trainable parameters in a PyTorch module."""
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


# ==============================================================================
# FEATURE ROLE SPLITTING & TRAIN-FOLD-ONLY SCALING
# ==============================================================================

def split_feature_roles(feature_cols: Sequence[str]) -> Dict[str, List[str]]:
    """Splits an ordered feature list into static/dynamic and continuous/binary groups."""
    static_set = set(STATIC_TOPO_COLUMNS)
    binary_set = set(BINARY_FLAG_COLUMNS)
    static_cols = [c for c in feature_cols if c in static_set]
    dynamic_cols = [c for c in feature_cols if c not in static_set]
    binary_cols = [c for c in feature_cols if c in binary_set]
    continuous_cols = [c for c in feature_cols if c not in binary_set]
    dyn_binary_cols = [c for c in dynamic_cols if c in binary_set]
    dyn_continuous_cols = [c for c in dynamic_cols if c not in binary_set]
    return {
        "all_cols": list(feature_cols),
        "static_cols": static_cols,
        "dynamic_cols": dynamic_cols,
        "binary_cols": binary_cols,
        "continuous_cols": continuous_cols,
        "dyn_binary_cols": dyn_binary_cols,
        "dyn_continuous_cols": dyn_continuous_cols,
    }


@dataclass
class FoldFeatureScaler:
    """
    Zero-leakage feature scaler fitted strictly on a training fold.

    - Continuous features: Robust scaling (median / IQR with std fallback) + clip [-10, 10]
    - Binary flag features: untouched (NaN -> 0.0, clipped to [0, 1])
    - Fully serializable via plain dict (no sklearn pickle dependency).
    """

    columns: List[str]
    binary_mask: List[bool]
    center: np.ndarray = field(default_factory=lambda: np.array([], dtype=np.float32))
    scale: np.ndarray = field(default_factory=lambda: np.array([], dtype=np.float32))
    clip_value: float = 10.0

    @classmethod
    def fit(
        cls,
        X: np.ndarray,
        columns: Sequence[str],
        clip_value: float = 10.0,
    ) -> "FoldFeatureScaler":
        arr = np.asarray(X, dtype=np.float64)
        if arr.ndim != 2:
            raise ValueError(f"Expected 2D array for scaler fit, got shape {arr.shape}")
        binary_set = set(BINARY_FLAG_COLUMNS)
        binary_mask = [c in binary_set for c in columns]

        n_cols = arr.shape[1]
        center = np.zeros(n_cols, dtype=np.float32)
        scale = np.ones(n_cols, dtype=np.float32)

        for j in range(n_cols):
            if binary_mask[j]:
                center[j] = 0.0
                scale[j] = 1.0
                continue
            col = arr[:, j]
            finite = col[np.isfinite(col)]
            if finite.size == 0:
                center[j] = 0.0
                scale[j] = 1.0
                continue
            med = float(np.median(finite))
            q25, q75 = np.percentile(finite, [25.0, 75.0])
            iqr = float(q75 - q25)
            std = float(np.std(finite))
            # For zero-inflated / sparse continuous features (e.g. hotspot FRP, precip)
            # where IQR collapses below 0.25 * std, fall back to std so moderate signals
            # are not inflated to +7 sigma and burning-season peaks are not clipped flat.
            if iqr > 1e-6 and (std <= 1e-6 or iqr >= 0.25 * std):
                s = iqr
            elif std > 1e-6:
                s = max(iqr, std)
            else:
                s = 1.0
            center[j] = np.float32(med)
            scale[j] = np.float32(s)

        return cls(
            columns=list(columns),
            binary_mask=binary_mask,
            center=center,
            scale=scale,
            clip_value=float(clip_value),
        )

    def transform(self, X: np.ndarray) -> np.ndarray:
        arr = np.asarray(X, dtype=np.float32).copy()
        if arr.ndim != 2 or arr.shape[1] != len(self.columns):
            raise ValueError(
                f"Expected shape (N, {len(self.columns)}), got {arr.shape}"
            )
        for j, is_bin in enumerate(self.binary_mask):
            col = arr[:, j]
            bad = ~np.isfinite(col)
            if is_bin:
                if np.any(bad):
                    col[bad] = 0.0
                arr[:, j] = np.clip(col, 0.0, 1.0)
            else:
                if np.any(bad):
                    col[bad] = self.center[j]
                normed = (col - self.center[j]) / self.scale[j]
                arr[:, j] = np.clip(normed, -self.clip_value, self.clip_value)
        return arr

    def state_dict(self) -> Dict[str, Any]:
        return {
            "columns": list(self.columns),
            "binary_mask": list(self.binary_mask),
            "center": self.center.tolist(),
            "scale": self.scale.tolist(),
            "clip_value": float(self.clip_value),
        }

    @classmethod
    def from_state_dict(cls, state: Dict[str, Any]) -> "FoldFeatureScaler":
        return cls(
            columns=list(state["columns"]),
            binary_mask=list(state["binary_mask"]),
            center=np.asarray(state["center"], dtype=np.float32),
            scale=np.asarray(state["scale"], dtype=np.float32),
            clip_value=float(state.get("clip_value", 10.0)),
        )


def compute_ple_bin_edges(
    X_cont_train: np.ndarray,
    n_bins: int = 24,
) -> np.ndarray:
    """
    Computes per-feature quantile bin edges strictly on the training fold for PLE.

    Returns float32 array of shape (F_cont, n_bins + 1) with strictly non-decreasing
    edges (guaranteed non-zero width on degenerate/constant features).
    """
    arr = np.asarray(X_cont_train, dtype=np.float64)
    if arr.ndim != 2:
        raise ValueError(f"Expected 2D array for PLE bin edges, got {arr.shape}")
    n_features = arr.shape[1]
    quantiles = np.linspace(0.0, 1.0, n_bins + 1)
    edges = np.zeros((n_features, n_bins + 1), dtype=np.float32)

    for j in range(n_features):
        col = arr[:, j]
        finite = col[np.isfinite(col)]
        if finite.size < 2:
            edges[j] = np.linspace(-1.0, 1.0, n_bins + 1, dtype=np.float32)
            continue
        q = np.quantile(finite, quantiles)
        # Ensure strictly increasing edges to prevent divide-by-zero in PLE
        lo, hi = float(q[0]), float(q[-1])
        if hi - lo < 1e-6:
            q = np.linspace(lo - 0.5, hi + 0.5, n_bins + 1)
        else:
            # Break flat quantile plateaus smoothly with tiny monotone epsilon
            eps = max((hi - lo) * 1e-5, 1e-5)
            for k in range(1, len(q)):
                if q[k] <= q[k - 1]:
                    q[k] = q[k - 1] + eps
        edges[j] = q.astype(np.float32)
    return edges


# ==============================================================================
# NUMERICAL EMBEDDINGS (PLR & PLE — Gorishniy et al., NeurIPS 2022)
# ==============================================================================

class PeriodicNumericalEmbedding(nn.Module):
    """
    Periodic Numerical Embedding (PLR) for continuous scalar features.

    For each feature x_j:
        e_j(x_j) = SiLU(W_j [sin(2*pi*c_j*x_j), cos(2*pi*c_j*x_j)] + b_j)
    """

    def __init__(
        self,
        num_features: int,
        n_frequencies: int = 8,
        out_dim: int = 12,
        sigma: float = 0.5,
        flatten: bool = True,
    ) -> None:
        super().__init__()
        self.num_features = int(num_features)
        self.n_frequencies = int(n_frequencies)
        self.out_dim = int(out_dim)
        self.flatten = bool(flatten)

        self.frequencies = nn.Parameter(
            torch.randn(self.num_features, self.n_frequencies) * float(sigma)
        )
        in_trig = 2 * self.n_frequencies
        self.weight = nn.Parameter(
            torch.empty(self.num_features, in_trig, self.out_dim)
        )
        self.bias = nn.Parameter(torch.zeros(self.num_features, self.out_dim))
        nn.init.kaiming_uniform_(self.weight, a=math.sqrt(5))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (..., F)
        angles = 2.0 * math.pi * x.unsqueeze(-1) * self.frequencies  # (..., F, f)
        trig = torch.cat([torch.sin(angles), torch.cos(angles)], dim=-1)  # (..., F, 2f)
        out = torch.einsum("...fi,fid->...fd", trig, self.weight) + self.bias
        out = F.silu(out)
        if self.flatten:
            return out.reshape(*x.shape[:-1], self.num_features * self.out_dim)
        return out


class PiecewiseLinearEmbedding(nn.Module):
    """
    Piecewise-Linear Encoding (PLE) + per-feature Linear projection + SiLU.

    bin_edges: (F_cont, n_bins + 1) computed strictly on training fold.
    """

    def __init__(
        self,
        bin_edges: torch.Tensor | np.ndarray,
        out_dim: int = 16,
        flatten: bool = True,
    ) -> None:
        super().__init__()
        edges_t = torch.as_tensor(bin_edges, dtype=torch.float32)
        if edges_t.ndim != 2 or edges_t.shape[1] < 2:
            raise ValueError(f"bin_edges must be (F, n_bins+1), got {tuple(edges_t.shape)}")
        self.num_features = int(edges_t.shape[0])
        self.n_bins = int(edges_t.shape[1] - 1)
        self.out_dim = int(out_dim)
        self.flatten = bool(flatten)

        self.register_buffer("left_edges", edges_t[:, :-1].contiguous())
        widths = torch.clamp(edges_t[:, 1:] - edges_t[:, :-1], min=1e-6)
        self.register_buffer("inv_widths", (1.0 / widths).contiguous())

        self.weight = nn.Parameter(
            torch.empty(self.num_features, self.n_bins, self.out_dim)
        )
        self.bias = nn.Parameter(torch.zeros(self.num_features, self.out_dim))
        nn.init.kaiming_uniform_(self.weight, a=math.sqrt(5))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, F) -> ple: (B, F, n_bins) in [0, 1]
        ple = torch.clamp(
            (x.unsqueeze(-1) - self.left_edges) * self.inv_widths,
            min=0.0,
            max=1.0,
        )
        out = torch.einsum("bfn,fnd->bfd", ple, self.weight) + self.bias
        out = F.silu(out)
        if self.flatten:
            return out.reshape(x.shape[0], self.num_features * self.out_dim)
        return out


# ==============================================================================
# OUTPUT HEADS & LOSS FUNCTIONS (Tweedie p=1.3, Hybrid, Non-Crossing Pinball)
# ==============================================================================

class NonCrossingQuantileHead(nn.Module):
    """
    Guarantees monotonic non-crossing quantiles: 0 < P10 <= P50 <= P90.

    y_q0 = softplus(u0) + eps
    y_qk = y_{q,k-1} + softplus(uk)
    """

    def __init__(self, in_dim: int, n_quantiles: int = 3, eps: float = 1e-4) -> None:
        super().__init__()
        self.n_quantiles = int(n_quantiles)
        self.eps = float(eps)
        self.proj = nn.Linear(in_dim, self.n_quantiles)

    def forward(self, h: torch.Tensor) -> torch.Tensor:
        raw = self.proj(h)  # (..., Q)
        pos = F.softplus(raw)
        # Cumulative sum guarantees monotonic non-crossing quantiles >= eps
        return torch.cumsum(pos, dim=-1) + self.eps


class DustOutputHead(nn.Module):
    """Unified positive point or non-crossing multi-quantile output head."""

    def __init__(
        self,
        in_dim: int,
        mode: str = "point",
        quantiles: Sequence[float] = DEFAULT_QUANTILES,
        eps: float = 1e-4,
    ) -> None:
        super().__init__()
        self.mode = mode.lower()
        self.quantiles = tuple(float(q) for q in quantiles)
        self.eps = float(eps)
        if self.mode == "quantile":
            self.head = NonCrossingQuantileHead(in_dim, len(self.quantiles), eps=eps)
        else:
            self.head = nn.Linear(in_dim, 1)

    def forward(self, h: torch.Tensor) -> torch.Tensor:
        if self.mode == "quantile":
            return self.head(h)  # (..., Q)
        return F.softplus(self.head(h)).squeeze(-1) + self.eps  # (...,)


def tweedie_deviance_loss(
    y_pred: torch.Tensor,
    y_true: torch.Tensor,
    p: float = 1.3,
    eps: float = 1e-4,
) -> torch.Tensor:
    """
    Tweedie deviance loss for right-skewed non-negative PM2.5/PM10 targets.
    Computed in float32 for numerical stability under AMP.
    """
    yp = torch.clamp(y_pred.float(), min=eps)
    yt = torch.clamp(y_true.float(), min=0.0)
    term1 = -yt * torch.pow(yp, 1.0 - p) / (1.0 - p)
    term2 = torch.pow(yp, 2.0 - p) / (2.0 - p)
    return torch.mean(term1 + term2)


def hybrid_tweedie_smooth_l1_loss(
    y_pred: torch.Tensor,
    y_true: torch.Tensor,
    p: float = 1.3,
    tweedie_weight: float = 0.7,
    beta: float = 2.0,
) -> torch.Tensor:
    """Combines Tweedie deviance (right tail) with SmoothL1 (direct MAE pressure)."""
    yp = y_pred.float()
    yt = y_true.float()
    tw = tweedie_deviance_loss(yp, yt, p=p)
    sl1 = F.smooth_l1_loss(yp, yt, beta=beta)
    return tweedie_weight * tw + (1.0 - tweedie_weight) * sl1


def compute_all_season_tail_weights(
    y_true: torch.Tensor,
    threshold: float = 37.5,
    scale: float = 50.0,
    max_extra: float = 2.5,
    strength: float = 1.0,
) -> torch.Tensor:
    """
    All-season gentle tail weights for PM2.5 / PM10 targets.
    - Clean / monsoon / southern observations (y <= threshold) stay strictly at weight 1.0.
    - Smoothly ramps above Thailand Orange AQI threshold (37.5 ug/m3) up to
      `1.0 + strength * max_extra` (default max 3.5x at y >= 162.5 ug/m3).
    """
    yt = y_true.float()
    if float(strength) <= 0.0:
        return torch.ones_like(yt)
    excess = torch.clamp(
        (yt - float(threshold)) / max(float(scale), 1e-3),
        min=0.0,
        max=float(max_extra),
    )
    return 1.0 + float(strength) * excess


def quantile_pinball_loss(
    y_pred_quantiles: torch.Tensor,
    y_true: torch.Tensor,
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
    sample_weight: Optional[torch.Tensor] = None,
) -> torch.Tensor:
    """
    Multi-quantile pinball loss over shape (..., Q) vs y_true (...,).
    Notice q=0.50 optimizes MAE directly while q=0.10 and q=0.90 bound 80% PI.
    """
    yp = y_pred_quantiles.float()
    yt = y_true.float().unsqueeze(-1)
    q = torch.tensor(quantiles, dtype=torch.float32, device=yp.device)
    diff = yt - yp
    loss = torch.maximum(q * diff, (q - 1.0) * diff)
    if sample_weight is not None:
        w = sample_weight.float().unsqueeze(-1)
        denom = torch.clamp(torch.sum(w) * float(loss.shape[-1]), min=1e-6)
        return torch.sum(loss * w) / denom
    return torch.mean(loss)


def compute_dust_dl_loss(
    output: torch.Tensor,
    y_true: torch.Tensor,
    loss_name: str = "tweedie",
    tweedie_p: float = 1.3,
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
) -> torch.Tensor:
    """
    Unified loss dispatcher supporting:
      - Standard models: output (B,) or (B, Q)
      - TabM BatchEnsemble: output (B, k) or (B, k, Q) -> mean of independent submodel losses
    """
    ln = loss_name.lower()
    if ln == "pinball":
        # output is (B, Q) or (B, k, Q)
        if output.ndim == 3:
            # Independent submodel pinball loss averaged over k
            y_exp = y_true.unsqueeze(1).expand(-1, output.shape[1])
            return quantile_pinball_loss(output, y_exp, quantiles=quantiles)
        return quantile_pinball_loss(output, y_true, quantiles=quantiles)

    # Point losses ('tweedie' or 'hybrid')
    if output.ndim == 2:
        # TabM BatchEnsemble: (B, k) -> independent submodel loss averaged over k
        y_exp = y_true.unsqueeze(1).expand_as(output)
        if ln == "hybrid":
            return hybrid_tweedie_smooth_l1_loss(output, y_exp, p=tweedie_p)
        return tweedie_deviance_loss(output, y_exp, p=tweedie_p)

    if ln == "hybrid":
        return hybrid_tweedie_smooth_l1_loss(output, y_true, p=tweedie_p)
    return tweedie_deviance_loss(output, y_true, p=tweedie_p)


def extract_point_and_aux_predictions(
    output: torch.Tensor,
    loss_name: str = "tweedie",
    quantiles: Sequence[float] = DEFAULT_QUANTILES,
) -> Tuple[torch.Tensor, Dict[str, torch.Tensor]]:
    """
    Converts raw model output into:
      - point_pred: (B,) non-negative point prediction
      - aux: optional dict (e.g. 'pred_p10', 'pred_p50', 'pred_p90', 'pred_std_epistemic')
    """
    ln = loss_name.lower()
    aux: Dict[str, torch.Tensor] = {}

    if ln == "pinball":
        # output: (B, Q) or (B, k, Q)
        if output.ndim == 3:
            q_mean = output.mean(dim=1)  # (B, Q)
            mid_idx = _median_quantile_index(quantiles)
            aux["pred_std_epistemic"] = output[:, :, mid_idx].std(dim=1, unbiased=False)
        else:
            q_mean = output
        mid_idx = _median_quantile_index(quantiles)
        for qi, qval in enumerate(quantiles):
            aux[f"pred_p{int(round(qval * 100)):02d}"] = q_mean[:, qi]
        point = torch.clamp(q_mean[:, mid_idx], min=0.0)
        return point, aux

    # Point mode: (B,) or (B, k)
    if output.ndim == 2:
        point = torch.clamp(output.mean(dim=1), min=0.0)
        aux["pred_std_epistemic"] = output.std(dim=1, unbiased=False)
        return point, aux

    return torch.clamp(output, min=0.0), aux


def _median_quantile_index(quantiles: Sequence[float]) -> int:
    best_i = 0
    best_dist = abs(float(quantiles[0]) - 0.5)
    for i, q in enumerate(quantiles):
        d = abs(float(q) - 0.5)
        if d < best_dist:
            best_dist = d
            best_i = i
    return best_i
