"""
05. VSN-TCN-Patch Hybrid
(Static/Dynamic VSN + Causal Dilated 1D-TCN + Causal Temporal Patch Transformer + IMHA)

Motivation from 2026-12-1 Benchmark Report:
  - TFT-Lite (VSN + LSTM + IMHA + Pinball) achieved best OOT MAE (6.449) and near-zero
    overfitting gap (0.045), but LSTM + per-step processing made training slowest (~50 min).
  - Temporal IR-Net (Dilated TCN) was 2.3x faster and achieved peak High-Risk Recall (69.3%).
  - iTransformer compressed time into a single linear projection per variate, losing local
    temporal dynamics and cloud-gap shift invariance.

VSN-TCN-Patch Hybrid combines the best of all three:
  1. Per-step Dynamic VSN conditioned on Static Terrain VSN (cloud/feature gating)
  2. Fast parallel Causal Dilated 1D-TCN (d=1,2,4) replacing sequential LSTM
  3. Causal Temporal Patch Self-Attention (9h patches over 48h window) for multi-scale context
  4. Shared-Value Interpretable MHA + Non-Crossing Pinball [P10, P50, P90] output head
"""

from __future__ import annotations

import math
from typing import Dict, Optional, Sequence, Tuple, Union

import torch
import torch.nn as nn
import torch.nn.functional as F

from src.models.dl.common import (
    DEFAULT_QUANTILES,
    DustOutputHead,
)
from src.models.dl.temporal_ir_net import ResidualDilatedTCNBlock
from src.models.dl.tft_lite_model import (
    DynamicVariableSelectionNetwork,
    GatedLinearUnit,
    GatedResidualNetwork,
    InterpretableMultiHeadAttention,
    StaticVariableSelectionNetwork,
)


class CausalPatchTransformerBlock(nn.Module):
    """Pre-LN Transformer block over causal temporal patches with NaN-safe masked attention."""

    def __init__(
        self,
        d_model: int,
        n_heads: int = 4,
        d_ff: int = 128,
        dropout: float = 0.15,
    ) -> None:
        super().__init__()
        if d_model % n_heads != 0:
            raise ValueError(f"d_model ({d_model}) must be divisible by n_heads ({n_heads})")
        self.d_model = int(d_model)
        self.n_heads = int(n_heads)
        self.d_head = d_model // n_heads

        self.norm1 = nn.LayerNorm(d_model)
        self.qkv = nn.Linear(d_model, 3 * d_model)
        self.out_proj = nn.Linear(d_model, d_model)
        self.attn_drop = nn.Dropout(dropout)
        self.drop1 = nn.Dropout(dropout)
        self.norm2 = nn.LayerNorm(d_model)
        self.ffn = nn.Sequential(
            nn.Linear(d_model, d_ff),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(d_ff, d_model),
            nn.Dropout(dropout),
        )

    def forward(
        self,
        x: torch.Tensor,
        allowed_mask: torch.Tensor,
    ) -> torch.Tensor:
        # x: (B, P, D), allowed_mask: (B, P, P) bool where True = allowed key (at least 1 True per row)
        bsz, n_p, _ = x.shape
        h = self.norm1(x)
        qkv = self.qkv(h).view(bsz, n_p, 3, self.n_heads, self.d_head).permute(2, 0, 3, 1, 4)
        q, k, v = qkv[0], qkv[1], qkv[2]  # (B, H, P, Dh)

        scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(self.d_head)  # (B, H, P, P)
        allowed_f = allowed_mask.to(dtype=scores.dtype)
        scores = scores * allowed_f.unsqueeze(1) + (-1e4) * (1.0 - allowed_f.unsqueeze(1))
        attn = self.attn_drop(torch.softmax(scores, dim=-1))
        ctx = torch.matmul(attn, v).transpose(1, 2).reshape(bsz, n_p, self.d_model)

        x = x + self.drop1(self.out_proj(ctx))
        x = x + self.ffn(self.norm2(x))
        return x


class CausalTemporalPatchEncoder(nn.Module):
    """
    Splits a (B, T, D) sequence into causal overlapping patches of length `patch_len`
    and stride `patch_stride` ending strictly at step T-1, then encodes cross-patch
    relationships with Pre-LN Causal Self-Attention.
    """

    def __init__(
        self,
        d_model: int = 64,
        patch_len: int = 3,
        patch_stride: int = 2,
        n_layers: int = 2,
        n_heads: int = 4,
        dropout: float = 0.15,
        max_patches: int = 32,
    ) -> None:
        super().__init__()
        self.d_model = int(d_model)
        self.patch_len = max(1, int(patch_len))
        self.patch_stride = max(1, int(patch_stride))

        self.patch_proj = nn.Sequential(
            nn.Linear(self.patch_len * d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Dropout(dropout),
        )
        self.pos_emb = nn.Parameter(torch.randn(1, max_patches, d_model) * 0.02)
        self.blocks = nn.ModuleList([
            CausalPatchTransformerBlock(
                d_model=d_model,
                n_heads=n_heads,
                d_ff=d_model * 2,
                dropout=dropout,
            )
            for _ in range(n_layers)
        ])
        self.final_norm = nn.LayerNorm(d_model)

    def forward(self, h_seq: torch.Tensor, obs_mask: torch.Tensor) -> torch.Tensor:
        # h_seq: (B, T, D), obs_mask: (B, T)
        bsz, seq_len, d_model = h_seq.shape
        p_len = self.patch_len
        stride = self.patch_stride

        # Left-pad so that the last patch ends cleanly on t = T - 1
        if seq_len < p_len:
            pad_left = p_len - seq_len
        else:
            rem = (seq_len - p_len) % stride
            pad_left = (stride - rem) % stride

        if pad_left > 0:
            h_pad = F.pad(h_seq, (0, 0, pad_left, 0))
            m_pad = F.pad(obs_mask, (pad_left, 0), value=0.0)
        else:
            h_pad = h_seq
            m_pad = obs_mask

        # Extract overlapping causal patches without torch.unfold (ONNX opset-safe)
        t_pad = int(h_pad.shape[1])
        starts = list(range(0, t_pad - p_len + 1, stride))
        patches = torch.stack([h_pad[:, i : i + p_len, :] for i in starts], dim=1)  # (B, P, p_len, D)
        n_patches = len(starts)
        patches_flat = patches.reshape(bsz, n_patches, p_len * d_model)
        tokens = self.patch_proj(patches_flat)

        if n_patches <= self.pos_emb.shape[1]:
            tokens = tokens + self.pos_emb[:, :n_patches, :]
        else:
            pos = F.interpolate(
                self.pos_emb.transpose(1, 2),
                size=n_patches,
                mode="linear",
                align_corners=False,
            ).transpose(1, 2)
            tokens = tokens + pos

        # Build NaN-safe causal + valid-patch attention mask: (B, P, P), 1.0 = allowed key
        mask_patches = torch.stack([m_pad[:, i : i + p_len] for i in starts], dim=1)  # (B, P, p_len)
        patch_valid_f = (mask_patches.max(dim=-1).values > 0.5).to(dtype=h_seq.dtype)  # (B, P)
        # Always keep the final patch (contains t = T - 1) valid without in-place mutation
        ones_last = torch.ones((bsz, 1), device=h_seq.device, dtype=h_seq.dtype)
        if n_patches > 1:
            patch_valid_f = torch.cat([patch_valid_f[:, :-1], ones_last], dim=1)
        else:
            patch_valid_f = ones_last

        causal_allowed_f = torch.tril(
            torch.ones(n_patches, n_patches, device=h_seq.device, dtype=h_seq.dtype)
        )  # (P, P), j <= i
        allowed_f = causal_allowed_f.unsqueeze(0) * patch_valid_f.unsqueeze(1)  # (B, P, P)
        # Guarantee every query row has at least 1 allowed key (fallback to self-diagonal)
        eye_f = torch.eye(n_patches, device=h_seq.device, dtype=h_seq.dtype).unsqueeze(0)
        any_key_f = (allowed_f.sum(dim=-1, keepdim=True) > 0.5).to(dtype=h_seq.dtype)
        allowed_f = allowed_f * any_key_f + eye_f * (1.0 - any_key_f)

        for blk in self.blocks:
            tokens = blk(tokens, allowed_mask=allowed_f)
        tokens = self.final_norm(tokens)
        return tokens[:, -1, :]  # (B, D)


class VSNTCNPatchDustNet(nn.Module):
    """
    05. VSN-TCN-Patch Hybrid for 48h Causal Satellite Dust Nowcasting.

    Combines:
      - Static & Dynamic Variable Selection Networks (TFT-style feature gating)
      - Parallel Causal Dilated 1D-TCN backbone (d=1, 2, 4) with channel dropout
      - Causal Temporal Patch Transformer (9h patches over 48h history)
      - Static-enriched Interpretable Multi-Head Attention (shared W_V)
      - Non-Crossing Multi-Quantile [P10, P50, P90] (default) or Point output head
    """

    def __init__(
        self,
        n_dyn_features: int,
        n_stat_features: int,
        d_model: int = 64,
        d_vsn: int = 32,
        dilations: Sequence[int] = (1, 2, 4),
        kernel_size: int = 3,
        patch_len: int = 3,
        patch_stride: int = 2,
        patch_layers: int = 2,
        n_heads: int = 4,
        dropout: float = 0.15,
        channel_dropout: float = 0.08,
        head_mode: str = "quantile",
        quantiles: Sequence[float] = DEFAULT_QUANTILES,
    ) -> None:
        super().__init__()
        self.n_dyn_features = int(n_dyn_features)
        self.n_stat_features = int(n_stat_features)
        self.d_model = int(d_model)
        self.head_mode = head_mode

        # 1. Static Topography VSN + Context Generators
        self.use_static = self.n_stat_features > 0
        if self.use_static:
            self.static_vsn = StaticVariableSelectionNetwork(
                num_vars=self.n_stat_features,
                d_vsn=d_vsn,
                d_model=d_model,
                dropout=dropout,
            )
            self.grn_cs = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
            self.grn_ce = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
        else:
            self.static_vsn = None
            self.grn_cs = None
            self.grn_ce = None

        # 2. Dynamic VSN (+1 channel for obs_present_mask)
        self.dyn_vsn = DynamicVariableSelectionNetwork(
            num_vars=self.n_dyn_features + 1,
            d_vsn=d_vsn,
            d_model=d_model,
            context_dim=d_model if self.use_static else None,
            dropout=dropout,
        )

        # 3. Fast Parallel Causal Dilated 1D-TCN Backbone (replaces sequential LSTM)
        norm_groups = 8 if d_model % 8 == 0 else 1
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
        self.tcn_gate = GatedLinearUnit(d_model, d_model)
        self.tcn_norm = nn.LayerNorm(d_model)

        # 4. Static Enrichment GRN
        self.static_enrichment = GatedResidualNetwork(
            in_dim=d_model,
            hidden_dim=d_model,
            out_dim=d_model,
            context_dim=d_model if self.use_static else None,
            dropout=dropout,
        )

        # 5. Dual Readout: Causal Temporal Patch Transformer + Shared-Value IMHA
        self.patch_encoder = CausalTemporalPatchEncoder(
            d_model=d_model,
            patch_len=patch_len,
            patch_stride=patch_stride,
            n_layers=patch_layers,
            n_heads=n_heads,
            dropout=dropout,
        )
        self.imha = InterpretableMultiHeadAttention(
            d_model=d_model,
            n_heads=n_heads,
            dropout=dropout,
        )
        self.imha_gate = GatedLinearUnit(d_model, d_model)
        self.imha_norm = nn.LayerNorm(d_model)

        # 6. Multi-Scale Fusion GRN -> Non-Crossing Quantile / Point Head
        self.fusion_grn = GatedResidualNetwork(
            in_dim=3 * d_model,
            hidden_dim=d_model * 2,
            out_dim=d_model,
            context_dim=d_model if self.use_static else None,
            dropout=dropout,
        )
        self.out_head = DustOutputHead(d_model, mode=head_mode, quantiles=quantiles)

    def forward(
        self,
        x_dyn: torch.Tensor,
        x_stat: torch.Tensor,
        obs_mask: torch.Tensor,
        return_explain: bool = False,
    ) -> Union[torch.Tensor, Tuple[torch.Tensor, Dict[str, torch.Tensor]]]:
        bsz, seq_len, _ = x_dyn.shape

        w_stat = None
        c_s = None
        c_e = None
        if self.use_static and x_stat is not None and x_stat.shape[-1] > 0:
            v_stat, w_stat = self.static_vsn(x_stat)
            c_s = self.grn_cs(v_stat)
            c_e = self.grn_ce(v_stat)

        # Dynamic VSN
        x_in = torch.cat([x_dyn, obs_mask.unsqueeze(-1)], dim=-1)  # (B, T, C_dyn + 1)
        v_dyn, w_dyn = self.dyn_vsn(x_in, c_s)  # (B, T, D)

        # Causal Dilated TCN
        h_tcn = v_dyn.transpose(1, 2)  # (B, D, T)
        for blk in self.tcn_blocks:
            h_tcn = blk(h_tcn)
        h_tcn = h_tcn.transpose(1, 2)  # (B, T, D)
        h_local = self.tcn_norm(v_dyn + self.tcn_gate(h_tcn))  # (B, T, D)

        # Static Enrichment
        c_e_seq = c_e.unsqueeze(1).expand(-1, seq_len, -1) if c_e is not None else None
        h_enriched = self.static_enrichment(h_local, c_e_seq)  # (B, T, D)

        # Dual Temporal Readout: IMHA + Causal Patch Transformer
        ctx_imha, attn_weights = self.imha(h_enriched, obs_mask)  # (B, D), (B, T)
        h_imha = self.imha_norm(h_enriched[:, -1, :] + self.imha_gate(ctx_imha))
        h_patch = self.patch_encoder(h_enriched, obs_mask)  # (B, D)
        h_last = h_local[:, -1, :]  # (B, D)

        fused = torch.cat([h_last, h_imha, h_patch], dim=-1)  # (B, 3D)
        z = self.fusion_grn(fused, c_e)  # (B, D)
        pred = self.out_head(z)

        if return_explain:
            explain: Dict[str, torch.Tensor] = {
                "dynamic_vsn_weights": w_dyn,
                "temporal_attention": attn_weights,
            }
            if w_stat is not None:
                explain["static_vsn_weights"] = w_stat
            return pred, explain
        return pred
