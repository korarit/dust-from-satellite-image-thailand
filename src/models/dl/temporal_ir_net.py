"""
01. Physics-Gated Temporal IR-Net
(Causal Dilated 1D-TCN + PLR Static Topography + Bounded Residual FiLM Fusion)

Specification: ai-docs/dl-arc/01_physics_gated_temporal_ir_net.md
Parameter budget (Pure Sat, D=96): ~290k trainable parameters (~1.16 MB fp32).
"""

from __future__ import annotations

from typing import Dict, Optional, Sequence, Tuple, Union

import torch
import torch.nn as nn
import torch.nn.functional as F

from src.models.dl.common import (
    DEFAULT_QUANTILES,
    DustOutputHead,
    PeriodicNumericalEmbedding,
)


class CausalConv1d(nn.Module):
    """1D Convolution with strict causal left-padding (output at t sees only <= t)."""

    def __init__(
        self,
        in_channels: int,
        out_channels: int,
        kernel_size: int = 3,
        dilation: int = 1,
    ) -> None:
        super().__init__()
        self.left_pad = (kernel_size - 1) * dilation
        self.conv = nn.Conv1d(
            in_channels,
            out_channels,
            kernel_size=kernel_size,
            dilation=dilation,
            padding=0,
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.left_pad > 0:
            x = F.pad(x, (self.left_pad, 0))
        return self.conv(x)


class ResidualDilatedTCNBlock(nn.Module):
    """Two-layer causal dilated 1D-TCN block with GroupNorm, SiLU, Dropout, and residual skip."""

    def __init__(
        self,
        channels: int,
        kernel_size: int = 3,
        dilation: int = 1,
        dropout: float = 0.15,
        norm_groups: int = 8,
        channel_dropout: float = 0.0,
    ) -> None:
        super().__init__()
        groups = norm_groups if channels % norm_groups == 0 else 1
        self.conv1 = CausalConv1d(channels, channels, kernel_size=kernel_size, dilation=dilation)
        self.norm1 = nn.GroupNorm(groups, channels)
        self.conv2 = CausalConv1d(channels, channels, kernel_size=kernel_size, dilation=dilation)
        self.norm2 = nn.GroupNorm(groups, channels)
        self.dropout = nn.Dropout(dropout)
        self.channel_drop = nn.Dropout1d(channel_dropout) if channel_dropout > 0.0 else nn.Identity()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.conv1(x)
        h = F.silu(self.norm1(h))
        h = self.channel_drop(self.dropout(h))
        h = self.conv2(h)
        h = F.silu(self.norm2(h))
        h = self.channel_drop(self.dropout(h))
        return x + h


class MaskedTemporalAttentionPool(nn.Module):
    """Attention-weighted temporal pooling that strictly respects obs_present_mask."""

    def __init__(self, channels: int, attn_dim: int = 64) -> None:
        super().__init__()
        self.proj = nn.Linear(channels, attn_dim)
        self.score = nn.Linear(attn_dim, 1, bias=False)

    def forward(
        self,
        h_seq: torch.Tensor,
        obs_mask: torch.Tensor,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        # h_seq: (B, D, T), obs_mask: (B, T)
        h_t = h_seq.transpose(1, 2)  # (B, T, D)
        logits = self.score(torch.tanh(self.proj(h_t))).squeeze(-1)  # (B, T)
        valid_f = (obs_mask > 0.5).to(dtype=logits.dtype)
        # Safety: if a sample somehow has all-zero mask, fall back to uniform valid weights (avoids bool Where(16) in ORT CPU)
        any_valid_f = (valid_f.sum(dim=-1, keepdim=True) > 0.5).to(dtype=logits.dtype)
        safe_valid_f = valid_f + (1.0 - any_valid_f) * (1.0 - valid_f)
        masked_logits = logits * safe_valid_f + (-1e4) * (1.0 - safe_valid_f)
        weights = torch.softmax(masked_logits, dim=-1)  # (B, T)
        pooled = torch.einsum("bt,btd->bd", weights, h_t)  # (B, D)
        return pooled, weights


class PhysicsGatedTemporalIRNet(nn.Module):
    """
    Physics-Gated Temporal IR-Net:
      - Dynamic branch: 1x1 Stem + 3 Causal Dilated TCN blocks (d=1,2,4, RF=29 > 17)
        + Concat(h_last, MaskedTemporalAttentionPool) -> (B, 2*D)
      - Static branch: PLR Embedding + Static MLP -> Residual Bounded FiLM (gamma, beta)
      - Fusion: z = (1 + tanh(gamma)) * h_dyn + beta -> Gated Residual MLP -> Head
    """

    def __init__(
        self,
        n_dyn_features: int,
        n_stat_features: int,
        d_model: int = 96,
        dilations: Sequence[int] = (1, 2, 4),
        kernel_size: int = 3,
        dropout: float = 0.15,
        channel_dropout: float = 0.0,
        plr_frequencies: int = 8,
        plr_dim: int = 12,
        plr_sigma: float = 0.5,
        static_hidden: int = 128,
        static_dropout: Optional[float] = None,
        head_mode: str = "point",
        quantiles: Sequence[float] = DEFAULT_QUANTILES,
    ) -> None:
        super().__init__()
        self.n_dyn_features = int(n_dyn_features)
        self.n_stat_features = int(n_stat_features)
        self.d_model = int(d_model)
        self.head_mode = head_mode
        eff_stat_drop = float(dropout if static_dropout is None else static_dropout)

        # +1 channel for obs_present_mask appended to dynamic sequence
        in_channels = self.n_dyn_features + 1
        norm_groups = 8 if d_model % 8 == 0 else 1
        self.stem = nn.Sequential(
            nn.Conv1d(in_channels, d_model, kernel_size=1),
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
        self.attn_pool = MaskedTemporalAttentionPool(d_model, attn_dim=64)

        dyn_out_dim = 2 * d_model

        # Static Topography Branch + Bounded FiLM Generator
        self.use_static = self.n_stat_features > 0
        if self.use_static:
            self.static_plr = PeriodicNumericalEmbedding(
                num_features=self.n_stat_features,
                n_frequencies=plr_frequencies,
                out_dim=plr_dim,
                sigma=float(plr_sigma),
                flatten=True,
            )
            plr_total = self.n_stat_features * plr_dim
            self.static_mlp = nn.Sequential(
                nn.Linear(plr_total, static_hidden),
                nn.LayerNorm(static_hidden),
                nn.SiLU(),
                nn.Dropout(eff_stat_drop),
                nn.Linear(static_hidden, static_hidden),
                nn.LayerNorm(static_hidden),
                nn.SiLU(),
            )
            self.static_out_drop = nn.Dropout(eff_stat_drop)
            self.film_gen = nn.Linear(static_hidden, 2 * dyn_out_dim)
            # Zero-init so epoch 0 starts as pure satellite (gamma=0, beta=0 -> z=h_dyn)
            nn.init.zeros_(self.film_gen.weight)
            nn.init.zeros_(self.film_gen.bias)
        else:
            self.static_plr = None
            self.static_mlp = None
            self.static_out_drop = None
            self.film_gen = None

        # Post-FiLM Gated Residual MLP
        self.post_in = nn.Linear(dyn_out_dim, 128)
        self.post_gate = nn.Linear(dyn_out_dim, 128)
        self.post_norm = nn.LayerNorm(128)
        self.post_drop = nn.Dropout(dropout)
        self.post_fc2 = nn.Sequential(
            nn.Linear(128, 64),
            nn.LayerNorm(64),
            nn.SiLU(),
            nn.Dropout(dropout * 0.5),
        )
        self.out_head = DustOutputHead(64, mode=head_mode, quantiles=quantiles)

    def forward(
        self,
        x_dyn: torch.Tensor,
        x_stat: torch.Tensor,
        obs_mask: torch.Tensor,
        return_explain: bool = False,
    ) -> Union[torch.Tensor, Tuple[torch.Tensor, Dict[str, torch.Tensor]]]:
        # x_dyn: (B, T, C_dyn), x_stat: (B, C_stat), obs_mask: (B, T)
        mask_ch = obs_mask.unsqueeze(-1)  # (B, T, 1)
        x_cat = torch.cat([x_dyn, mask_ch], dim=-1).transpose(1, 2)  # (B, C_dyn+1, T)

        h = self.stem(x_cat)
        for blk in self.tcn_blocks:
            h = blk(h)

        h_last = h[:, :, -1]  # (B, D)
        h_att, attn_weights = self.attn_pool(h, obs_mask)  # (B, D), (B, T)
        h_dyn = torch.cat([h_last, h_att], dim=-1)  # (B, 2D)

        gamma = None
        beta = None
        if self.use_static and x_stat is not None and x_stat.shape[-1] > 0:
            h_stat = self.static_out_drop(self.static_mlp(self.static_plr(x_stat)))
            film = self.film_gen(h_stat)
            gamma, beta = torch.chunk(film, 2, dim=-1)
            z = (1.0 + torch.tanh(gamma)) * h_dyn + beta
        else:
            z = h_dyn

        g = self.post_norm(F.silu(self.post_in(z)) * torch.sigmoid(self.post_gate(z)))
        g = self.post_fc2(self.post_drop(g))
        pred = self.out_head(g)

        if return_explain:
            explain = {"temporal_attention": attn_weights}
            if gamma is not None and beta is not None:
                explain["film_gamma"] = gamma
                explain["film_beta"] = beta
            return pred, explain
        return pred
