"""
02. TabM (Parameter-Efficient BatchEnsemble MLP + Piecewise-Linear Embeddings)

Specification: ai-docs/dl-arc/02_tabm_ple_ensemble.md
Reference: Gorishniy, Kotelnikov, & Babenko (ICLR 2025) — TabM.
Parameter budget (Pure Sat, k=32): ~322k (Compact W=256) to ~564k (Standard W=384).
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from src.models.dl.common import (
    DEFAULT_QUANTILES,
    PiecewiseLinearEmbedding,
)


class BatchEnsembleLinear(nn.Module):
    """
    BatchEnsemble Linear layer operating on (B, k, d_in) -> (B, k, d_out).

    Computes for each submodel i in 1..k:
        y_i = ((x_i * r_i) @ W^T) * s_i + b_i

    Follows TabM (ICLR 2025) initialization:
      - First layer: r_i ~ N(1, 1), s_i = 1 (diversity via input scaling)
      - Deeper layers: r_i = 1, s_i = 1 (stable gradient flow)
    """

    def __init__(
        self,
        in_features: int,
        out_features: int,
        k: int = 32,
        is_first_layer: bool = False,
        init_std: float = 0.5,
    ) -> None:
        super().__init__()
        self.in_features = int(in_features)
        self.out_features = int(out_features)
        self.k = int(k)

        self.weight = nn.Parameter(torch.empty(out_features, in_features))
        nn.init.kaiming_uniform_(self.weight, a=math.sqrt(5))

        if is_first_layer:
            self.r = nn.Parameter(torch.ones(k, in_features) + torch.randn(k, in_features) * init_std)
        else:
            self.r = nn.Parameter(torch.ones(k, in_features))
        self.s = nn.Parameter(torch.ones(k, out_features))

        bound = 1.0 / math.sqrt(in_features) if in_features > 0 else 0.0
        self.bias = nn.Parameter(torch.empty(k, out_features).uniform_(-bound, bound))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, k, in_features)
        scaled_in = x * self.r.unsqueeze(0)
        projected = F.linear(scaled_in, self.weight)  # (B, k, out_features)
        return projected * self.s.unsqueeze(0) + self.bias.unsqueeze(0)


class BatchEnsembleBlock(nn.Module):
    """BatchEnsemble Linear + LayerNorm + SiLU + Dropout."""

    def __init__(
        self,
        in_features: int,
        out_features: int,
        k: int = 32,
        dropout: float = 0.15,
        is_first_layer: bool = False,
    ) -> None:
        super().__init__()
        self.linear = BatchEnsembleLinear(
            in_features,
            out_features,
            k=k,
            is_first_layer=is_first_layer,
        )
        self.norm = nn.LayerNorm(out_features)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.linear(x)
        h = F.silu(self.norm(h))
        return self.dropout(h)


class TabMDustNet(nn.Module):
    """
    TabM Tabular Deep Learning model with Piecewise-Linear Embeddings (PLE) and
    k=32 parallel BatchEnsemble submodels.

    Output shape:
      - head_mode == "point":    (B, k)      -> positive predictions per submodel
      - head_mode == "quantile": (B, k, Q)   -> non-crossing quantiles per submodel

    At training time, compute mean of k independent losses to preserve ensemble diversity.
    At inference time, mean over k gives prediction and std over k gives epistemic uncertainty.
    """

    def __init__(
        self,
        ple_bin_edges: np.ndarray | torch.Tensor,
        n_bin_features: int = 3,
        k: int = 32,
        ple_dim: int = 16,
        hidden_dims: Sequence[int] = (384, 384, 256),
        dropout: float = 0.15,
        head_mode: str = "point",
        quantiles: Sequence[float] = DEFAULT_QUANTILES,
        eps: float = 1e-4,
    ) -> None:
        super().__init__()
        self.k = int(k)
        self.n_bin_features = int(n_bin_features)
        self.head_mode = head_mode.lower()
        self.quantiles = tuple(float(q) for q in quantiles)
        self.eps = float(eps)

        self.ple = PiecewiseLinearEmbedding(ple_bin_edges, out_dim=ple_dim, flatten=True)
        in_dim = self.ple.num_features * ple_dim + self.n_bin_features

        blocks: List[nn.Module] = []
        prev_dim = in_dim
        for idx, h_dim in enumerate(hidden_dims):
            blocks.append(
                BatchEnsembleBlock(
                    in_features=prev_dim,
                    out_features=int(h_dim),
                    k=self.k,
                    dropout=dropout,
                    is_first_layer=(idx == 0),
                )
            )
            prev_dim = int(h_dim)
        self.backbone = nn.Sequential(*blocks)

        out_size = len(self.quantiles) if self.head_mode == "quantile" else 1
        self.head_weight = nn.Parameter(torch.empty(self.k, prev_dim, out_size))
        self.head_bias = nn.Parameter(torch.zeros(self.k, out_size))
        nn.init.kaiming_uniform_(self.head_weight, a=math.sqrt(5))

    def forward(
        self,
        x_cont: torch.Tensor,
        x_bin: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        # x_cont: (B, F_cont), x_bin: (B, F_bin)
        emb = self.ple(x_cont)  # (B, F_cont * ple_dim)
        if x_bin is not None and x_bin.shape[-1] > 0:
            emb = torch.cat([emb, x_bin], dim=-1)

        # Broadcast to k parallel submodels: (B, k, D0)
        h = emb.unsqueeze(1).expand(-1, self.k, -1)
        h = self.backbone(h)  # (B, k, prev_dim)

        # k independent linear heads: (B, k, out_size)
        raw = torch.einsum("bkh,kho->bko", h, self.head_weight) + self.head_bias.unsqueeze(0)
        if self.head_mode == "quantile":
            return torch.cumsum(F.softplus(raw), dim=-1) + self.eps  # (B, k, Q)
        return F.softplus(raw).squeeze(-1) + self.eps  # (B, k)

    def get_optimizer_param_groups(
        self,
        weight_decay: float = 3e-4,
    ) -> List[Dict[str, Any]]:
        """Separates weight decay off PLE embeddings, adapters (r, s), norms, and biases."""
        decay_params: List[nn.Parameter] = []
        no_decay_params: List[nn.Parameter] = []
        for name, param in self.named_parameters():
            if not param.requires_grad:
                continue
            if (
                name.startswith("ple.")
                or name.endswith(".r")
                or name.endswith(".s")
                or name.endswith(".bias")
                or "norm" in name
            ):
                no_decay_params.append(param)
            else:
                decay_params.append(param)
        return [
            {"params": decay_params, "weight_decay": weight_decay},
            {"params": no_decay_params, "weight_decay": 0.0},
        ]
