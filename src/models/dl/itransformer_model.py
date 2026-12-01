"""
03. iTransformer (Inverted Variate-Token Transformer for 48h Satellite IR)

Specification: ai-docs/dl-arc/03_itransformer_variate_ir.md
Reference: Liu et al. (ICLR 2024 Spotlight) — iTransformer.
Parameter budget (Pure Sat, Base L=3, d=128, ff=256): ~454k params (~1.82 MB fp32).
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
    PeriodicNumericalEmbedding,
)


class PreLNVariateEncoderLayer(nn.Module):
    """
    Pre-LN Multi-Head Cross-Variate Self-Attention + Per-Variate FFN.
    Uses PyTorch SDPA for fast T4/L4 training, and can emit exact (B, H, V, V)
    attention heatmaps when return_attn=True.
    """

    def __init__(
        self,
        d_model: int = 128,
        n_heads: int = 4,
        d_ff: int = 256,
        attn_dropout: float = 0.10,
        dropout: float = 0.15,
    ) -> None:
        super().__init__()
        if d_model % n_heads != 0:
            raise ValueError(f"d_model ({d_model}) must be divisible by n_heads ({n_heads})")
        self.d_model = int(d_model)
        self.n_heads = int(n_heads)
        self.head_dim = d_model // n_heads
        self.attn_dropout = float(attn_dropout)

        self.norm1 = nn.LayerNorm(d_model)
        self.qkv = nn.Linear(d_model, 3 * d_model)
        self.out_proj = nn.Linear(d_model, d_model)
        self.resid_drop = nn.Dropout(dropout)

        self.norm2 = nn.LayerNorm(d_model)
        self.ffn = nn.Sequential(
            nn.Linear(d_model, d_ff),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(d_ff, d_model),
            nn.Dropout(dropout),
        )

    def forward(
        self,
        x: torch.Tensor,
        return_attn: bool = False,
    ) -> Tuple[torch.Tensor, Optional[torch.Tensor]]:
        # x: (B, V, d_model)
        bsz, n_tok, _ = x.shape
        h = self.norm1(x)
        qkv = self.qkv(h).reshape(bsz, n_tok, 3, self.n_heads, self.head_dim)
        q, k, v = qkv.unbind(dim=2)  # each (B, V, H, head_dim)
        q = q.transpose(1, 2)  # (B, H, V, head_dim)
        k = k.transpose(1, 2)
        v = v.transpose(1, 2)

        attn_weights: Optional[torch.Tensor] = None
        if return_attn:
            scale = 1.0 / math.sqrt(self.head_dim)
            scores = torch.matmul(q, k.transpose(-2, -1)) * scale
            attn_weights = torch.softmax(scores, dim=-1)
            attn_drop = F.dropout(attn_weights, p=self.attn_dropout, training=self.training)
            ctx = torch.matmul(attn_drop, v)
        else:
            ctx = F.scaled_dot_product_attention(
                q,
                k,
                v,
                dropout_p=self.attn_dropout if self.training else 0.0,
            )

        ctx = ctx.transpose(1, 2).reshape(bsz, n_tok, self.d_model)
        x = x + self.resid_drop(self.out_proj(ctx))
        x = x + self.ffn(self.norm2(x))
        return x, attn_weights


class ITransformerDustNet(nn.Module):
    """
    Inverted Variate-Token Transformer for 48h Satellite IR + Static DEM Nowcasting.

    - Dynamic IR Variates: each variable's 48h series + obs_mask -> 1 Token (B, V_dyn, d_model)
    - Static DEM Variates: each static variable via PLR -> 1 Token (B, V_stat, d_model)
    - Learnable [NOWCAST] Query Token: (B, 1, d_model)
    - Cross-Variate Pre-LN Transformer Encoder (35x35 attention for Pure Sat)
    - Readout: Concat([NOWCAST], AttentionPool(variates)) -> MLP -> DustOutputHead
    """

    def __init__(
        self,
        n_dyn_features: int,
        n_stat_features: int,
        seq_len: int = 17,
        d_model: int = 128,
        n_layers: int = 3,
        n_heads: int = 4,
        d_ff: int = 256,
        attn_dropout: float = 0.10,
        dropout: float = 0.15,
        variate_dropout: float = 0.05,
        plr_frequencies: int = 8,
        head_mode: str = "point",
        quantiles: Sequence[float] = DEFAULT_QUANTILES,
    ) -> None:
        super().__init__()
        self.n_dyn_features = int(n_dyn_features)
        self.n_stat_features = int(n_stat_features)
        self.seq_len = int(seq_len)
        self.d_model = int(d_model)
        self.variate_dropout = float(variate_dropout)
        self.head_mode = head_mode

        # Shared Temporal Projection for dynamic variates: [x_v || obs_mask] (2*T -> d_model)
        self.dyn_proj = nn.Linear(2 * self.seq_len, d_model)
        self.dyn_id_emb = nn.Parameter(torch.randn(1, self.n_dyn_features, d_model) * 0.02)

        # Static PLR Tokenizer (1 token per static terrain feature)
        self.use_static = self.n_stat_features > 0
        if self.use_static:
            self.stat_plr = PeriodicNumericalEmbedding(
                num_features=self.n_stat_features,
                n_frequencies=plr_frequencies,
                out_dim=d_model,
                sigma=0.5,
                flatten=False,
            )
            self.stat_id_emb = nn.Parameter(torch.randn(1, self.n_stat_features, d_model) * 0.02)
        else:
            self.stat_plr = None
            self.stat_id_emb = None

        # Learnable [NOWCAST] summary token
        self.cls_token = nn.Parameter(torch.randn(1, 1, d_model) * 0.02)

        self.layers = nn.ModuleList([
            PreLNVariateEncoderLayer(
                d_model=d_model,
                n_heads=n_heads,
                d_ff=d_ff,
                attn_dropout=attn_dropout,
                dropout=dropout,
            )
            for _ in range(n_layers)
        ])
        self.final_norm = nn.LayerNorm(d_model)

        # Attention pooling over the V variate tokens
        self.pool_score = nn.Sequential(
            nn.Linear(d_model, d_model // 2),
            nn.Tanh(),
            nn.Linear(d_model // 2, 1, bias=False),
        )
        self.head_mlp = nn.Sequential(
            nn.Linear(2 * d_model, d_model),
            nn.LayerNorm(d_model),
            nn.GELU(),
            nn.Dropout(dropout),
        )
        self.out_head = DustOutputHead(d_model, mode=head_mode, quantiles=quantiles)

    def forward(
        self,
        x_dyn: torch.Tensor,
        x_stat: torch.Tensor,
        obs_mask: torch.Tensor,
        return_explain: bool = False,
    ) -> Union[torch.Tensor, Tuple[torch.Tensor, Dict[str, torch.Tensor]]]:
        # x_dyn: (B, T, V_dyn), x_stat: (B, V_stat), obs_mask: (B, T)
        bsz = x_dyn.shape[0]
        dyn_t = x_dyn.transpose(1, 2)  # (B, V_dyn, T)
        mask_exp = obs_mask.unsqueeze(1).expand(-1, self.n_dyn_features, -1)  # (B, V_dyn, T)
        dyn_in = torch.cat([dyn_t, mask_exp], dim=-1)  # (B, V_dyn, 2T)
        h_dyn = self.dyn_proj(dyn_in) + self.dyn_id_emb  # (B, V_dyn, d)

        tokens = [self.cls_token.expand(bsz, -1, -1), h_dyn]
        if self.use_static and x_stat is not None and x_stat.shape[-1] > 0:
            h_stat = self.stat_plr(x_stat) + self.stat_id_emb  # (B, V_stat, d)
            tokens.append(h_stat)

        h = torch.cat(tokens, dim=1)  # (B, 1 + V_dyn + V_stat, d)

        # Variate Dropout during training (never drop [NOWCAST] token 0)
        if self.training and self.variate_dropout > 0.0 and h.shape[1] > 2:
            keep_prob = 1.0 - self.variate_dropout
            v_mask = (torch.rand(bsz, h.shape[1] - 1, 1, device=h.device) < keep_prob).to(h.dtype)
            # Rescale kept variate tokens
            v_mask = v_mask / max(keep_prob, 1e-3)
            cls_part = h[:, :1, :]
            var_part = h[:, 1:, :] * v_mask
            h = torch.cat([cls_part, var_part], dim=1)

        last_attn: Optional[torch.Tensor] = None
        for idx, layer in enumerate(self.layers):
            want_attn = return_explain and (idx == len(self.layers) - 1)
            h, attn_w = layer(h, return_attn=want_attn)
            if want_attn:
                last_attn = attn_w

        h = self.final_norm(h)
        h_cls = h[:, 0, :]  # (B, d)
        h_vars = h[:, 1:, :]  # (B, V, d)

        var_logits = self.pool_score(h_vars).squeeze(-1)  # (B, V)
        var_weights = torch.softmax(var_logits, dim=-1)  # (B, V)
        h_pool = torch.einsum("bv,bvd->bd", var_weights, h_vars)  # (B, d)

        z = self.head_mlp(torch.cat([h_cls, h_pool], dim=-1))
        pred = self.out_head(z)

        if return_explain:
            explain: Dict[str, torch.Tensor] = {"variate_readout_weights": var_weights}
            if last_attn is not None:
                explain["cross_variate_attention"] = last_attn
            return pred, explain
        return pred
