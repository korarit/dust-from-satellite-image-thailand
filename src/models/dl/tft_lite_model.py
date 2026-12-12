"""
04. TFT-Lite (Lightweight Temporal Fusion Transformer: Static Terrain + Dynamic IR)

Specification: ai-docs/dl-arc/04_tft_lite_static_dynamic.md
Reference: Lim, Arık, Loeff, & Pfister (IJF 2021) — Temporal Fusion Transformer.
Parameter budget (Pure Sat, Compact d=64, d_vsn=32): ~412k params (~1.65 MB fp32).

Built-in 3-Level Explainability:
  1. Static & Dynamic Variable Selection Weights (w_stat, w_dyn)
  2. Interpretable Multi-Head Temporal Attention (shared W_V across heads)
  3. Non-Crossing Multi-Quantile Output [P10, P50, P90] (default) or Tweedie point mode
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


class GatedLinearUnit(nn.Module):
    """GLU(x) = sigmoid(W_g x + b_g) * (W_v x + b_v)."""

    def __init__(self, in_dim: int, out_dim: int) -> None:
        super().__init__()
        self.fc = nn.Linear(in_dim, 2 * out_dim)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        val, gate = torch.chunk(self.fc(x), 2, dim=-1)
        return val * torch.sigmoid(gate)


class GatedResidualNetwork(nn.Module):
    """
    GRN(a, c) = LayerNorm(skip(a) + GLU(Dropout(W1 * ELU(W2 a + W3 c + b2) + b1)))
    """

    def __init__(
        self,
        in_dim: int,
        hidden_dim: int,
        out_dim: Optional[int] = None,
        context_dim: Optional[int] = None,
        dropout: float = 0.15,
    ) -> None:
        super().__init__()
        out_d = int(out_dim if out_dim is not None else in_dim)
        self.skip_proj = nn.Linear(in_dim, out_d) if in_dim != out_d else nn.Identity()
        self.fc2 = nn.Linear(in_dim, hidden_dim)
        self.context_proj = (
            nn.Linear(context_dim, hidden_dim, bias=False)
            if context_dim is not None
            else None
        )
        self.fc1 = nn.Linear(hidden_dim, hidden_dim)
        self.dropout = nn.Dropout(dropout)
        self.glu = GatedLinearUnit(hidden_dim, out_d)
        self.norm = nn.LayerNorm(out_d)

    def forward(
        self,
        a: torch.Tensor,
        c: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        h = self.fc2(a)
        if self.context_proj is not None and c is not None:
            h = h + self.context_proj(c)
        h = F.elu(h)
        h = self.dropout(self.fc1(h))
        return self.norm(self.skip_proj(a) + self.glu(h))


class StaticVariableSelectionNetwork(nn.Module):
    """
    Static VSN over S terrain covariates -> (B, d_model) + weights (B, S).
    Uses individual lightweight per-variable projections + per-variable tiny GRNs.
    """

    def __init__(
        self,
        num_vars: int,
        d_vsn: int = 32,
        d_model: int = 64,
        dropout: float = 0.15,
    ) -> None:
        super().__init__()
        self.num_vars = int(num_vars)
        self.d_vsn = int(d_vsn)
        self.d_model = int(d_model)

        self.var_proj = nn.Parameter(torch.empty(num_vars, 1, d_vsn))
        self.var_bias = nn.Parameter(torch.zeros(num_vars, d_vsn))
        nn.init.kaiming_uniform_(self.var_proj, a=math.sqrt(5))

        self.var_grns = nn.ModuleList([
            GatedResidualNetwork(d_vsn, d_vsn, d_vsn, dropout=dropout)
            for _ in range(num_vars)
        ])
        self.weight_grn = GatedResidualNetwork(
            in_dim=num_vars * d_vsn,
            hidden_dim=d_model,
            out_dim=num_vars,
            dropout=dropout,
        )
        self.out_proj = nn.Linear(d_vsn, d_model)

    def forward(self, x_stat: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        # x_stat: (B, S)
        # Per-variable linear embedding: (B, S, d_vsn)
        emb = x_stat.unsqueeze(-1) * self.var_proj.squeeze(1).unsqueeze(0) + self.var_bias.unsqueeze(0)
        flat = emb.reshape(x_stat.shape[0], self.num_vars * self.d_vsn)
        weights = torch.softmax(self.weight_grn(flat), dim=-1)  # (B, S)

        transformed = torch.stack(
            [grn(emb[:, j, :]) for j, grn in enumerate(self.var_grns)],
            dim=1,
        )  # (B, S, d_vsn)
        combined = torch.einsum("bs,bsd->bd", weights, transformed)
        return self.out_proj(combined), weights


class DynamicVariableSelectionNetwork(nn.Module):
    """
    Parameter-budgeted Dynamic VSN over M dynamic satellite features conditioned on c_s.

    Uses per-feature linear projection + feature-ID embedding + shared lightweight GRN
    (per ai-docs/dl-arc/04_tft_lite_static_dynamic.md Section 5) so total TFT-Lite stays
    within ~412k params while retaining authentic per-step dynamic feature weights w_dyn(t).
    """

    def __init__(
        self,
        num_vars: int,
        d_vsn: int = 32,
        d_model: int = 64,
        context_dim: Optional[int] = None,
        dropout: float = 0.15,
    ) -> None:
        super().__init__()
        self.num_vars = int(num_vars)
        self.d_vsn = int(d_vsn)
        self.d_model = int(d_model)

        self.var_weight = nn.Parameter(torch.empty(num_vars, d_vsn))
        self.var_bias = nn.Parameter(torch.zeros(num_vars, d_vsn))
        nn.init.kaiming_uniform_(self.var_weight, a=math.sqrt(5))
        self.var_id_emb = nn.Parameter(torch.randn(1, 1, num_vars, d_vsn) * 0.02)

        self.shared_var_grn = GatedResidualNetwork(d_vsn, d_vsn, d_vsn, dropout=dropout)

        # Compact per-variable summary -> weight GRN conditioned on static context c_s
        self.flat_compress = nn.Linear(num_vars * d_vsn, d_model)
        self.weight_grn = GatedResidualNetwork(
            in_dim=d_model,
            hidden_dim=d_model,
            out_dim=num_vars,
            context_dim=context_dim,
            dropout=dropout,
        )
        self.out_proj = nn.Linear(d_vsn, d_model)

    def forward(
        self,
        x_dyn: torch.Tensor,
        c_s: Optional[torch.Tensor] = None,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        # x_dyn: (B, T, M), c_s: (B, d_model)
        bsz, seq_len, m = x_dyn.shape
        # (B, T, M, d_vsn)
        emb = (
            x_dyn.unsqueeze(-1) * self.var_weight.unsqueeze(0).unsqueeze(0)
            + self.var_bias.unsqueeze(0).unsqueeze(0)
            + self.var_id_emb
        )
        flat = emb.reshape(bsz, seq_len, m * self.d_vsn)
        c_exp = c_s.unsqueeze(1).expand(-1, seq_len, -1) if c_s is not None else None
        weights = torch.softmax(self.weight_grn(self.flat_compress(flat), c_exp), dim=-1)  # (B, T, M)

        transformed = self.shared_var_grn(emb)  # (B, T, M, d_vsn)
        combined = torch.einsum("btm,btmd->btd", weights, transformed)  # (B, T, d_vsn)
        return self.out_proj(combined), weights


class InterpretableMultiHeadAttention(nn.Module):
    """
    TFT Interpretable Multi-Head Self-Attention with SHARED Value matrix W_V.
    Uses only the current time step (t = T - 1) as Query -> O(T) complexity and
    directly interpretable horizon attention weights A_bar(t, tau).
    """

    def __init__(
        self,
        d_model: int = 64,
        n_heads: int = 4,
        dropout: float = 0.15,
    ) -> None:
        super().__init__()
        if d_model % n_heads != 0:
            raise ValueError(f"d_model ({d_model}) must be divisible by n_heads ({n_heads})")
        self.d_model = int(d_model)
        self.n_heads = int(n_heads)
        self.d_attn = d_model // n_heads

        self.q_proj = nn.Linear(d_model, d_model, bias=False)
        self.k_proj = nn.Linear(d_model, d_model, bias=False)
        # Shared value projection across all heads (core TFT interpretability design)
        self.v_proj = nn.Linear(d_model, self.d_attn, bias=False)
        self.out_proj = nn.Linear(self.d_attn, d_model)
        self.dropout = nn.Dropout(dropout)

    def forward(
        self,
        h_seq: torch.Tensor,
        obs_mask: torch.Tensor,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        # h_seq: (B, T, d_model), obs_mask: (B, T)
        bsz, seq_len, _ = h_seq.shape
        q_last = h_seq[:, -1:, :]  # (B, 1, d_model)

        q = self.q_proj(q_last).reshape(bsz, 1, self.n_heads, self.d_attn).transpose(1, 2)  # (B, H, 1, d_attn)
        k = self.k_proj(h_seq).reshape(bsz, seq_len, self.n_heads, self.d_attn).transpose(1, 2)  # (B, H, T, d_attn)
        v = self.v_proj(h_seq)  # (B, T, d_attn) shared across heads

        scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(self.d_attn)  # (B, H, 1, T)

        valid_f = (obs_mask > 0.5).to(dtype=scores.dtype)
        any_valid_f = (valid_f.sum(dim=-1, keepdim=True) > 0.5).to(dtype=scores.dtype)
        safe_valid_f = (valid_f + (1.0 - any_valid_f) * (1.0 - valid_f)).unsqueeze(1).unsqueeze(2)
        scores = scores * safe_valid_f + (-1e4) * (1.0 - safe_valid_f)

        attn_heads = torch.softmax(scores, dim=-1).squeeze(2)  # (B, H, T)
        attn_mean = attn_heads.mean(dim=1)  # (B, T) interpretable mean attention
        attn_drop = self.dropout(attn_mean)

        ctx = torch.einsum("bt,btd->bd", attn_drop, v)  # (B, d_attn)
        return self.out_proj(ctx), attn_mean


class TFTLiteDustNet(nn.Module):
    """
    Lightweight Encoder-Only Temporal Fusion Transformer for 48h Satellite IR Nowcasting.

    Defaults to Multi-Quantile Pinball head [P10, P50, P90] (non-crossing),
    and also supports point prediction head ('tweedie' / 'hybrid') via head_mode='point'.
    """

    def __init__(
        self,
        n_dyn_features: int,
        n_stat_features: int,
        d_model: int = 64,
        d_vsn: int = 32,
        n_heads: int = 4,
        dropout: float = 0.15,
        head_mode: str = "quantile",
        quantiles: Sequence[float] = DEFAULT_QUANTILES,
    ) -> None:
        super().__init__()
        self.n_dyn_features = int(n_dyn_features)
        self.n_stat_features = int(n_stat_features)
        self.d_model = int(d_model)
        self.head_mode = head_mode

        self.use_static = self.n_stat_features > 0
        if self.use_static:
            self.static_vsn = StaticVariableSelectionNetwork(
                num_vars=self.n_stat_features,
                d_vsn=d_vsn,
                d_model=d_model,
                dropout=dropout,
            )
            self.ctx_s = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
            self.ctx_h = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
            self.ctx_c = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
            self.ctx_e = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
        else:
            self.static_vsn = None
            self.ctx_s = self.ctx_h = self.ctx_c = self.ctx_e = None

        # +1 dynamic variable for obs_present_mask
        self.dynamic_vsn = DynamicVariableSelectionNetwork(
            num_vars=self.n_dyn_features + 1,
            d_vsn=d_vsn,
            d_model=d_model,
            context_dim=d_model if self.use_static else None,
            dropout=dropout,
        )

        # 1-layer Causal LSTM Encoder + Gated Skip Connection
        self.lstm = nn.LSTM(
            input_size=d_model,
            hidden_size=d_model,
            num_layers=1,
            batch_first=True,
        )
        self.lstm_glu = GatedLinearUnit(d_model, d_model)
        self.lstm_norm = nn.LayerNorm(d_model)
        self.lstm_drop = nn.Dropout(dropout)

        # Static Enrichment GRN
        self.enrichment_grn = GatedResidualNetwork(
            in_dim=d_model,
            hidden_dim=d_model,
            out_dim=d_model,
            context_dim=d_model if self.use_static else None,
            dropout=dropout,
        )

        # Interpretable Multi-Head Self-Attention (last step query)
        self.imha = InterpretableMultiHeadAttention(
            d_model=d_model,
            n_heads=n_heads,
            dropout=dropout,
        )
        self.attn_glu = GatedLinearUnit(d_model, d_model)
        self.attn_norm = nn.LayerNorm(d_model)
        self.attn_drop = nn.Dropout(dropout)

        # Position-wise Post-Attention GRN + Output Head
        self.post_grn = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
        self.final_glu = GatedLinearUnit(d_model, d_model)
        self.final_norm = nn.LayerNorm(d_model)
        self.out_head = DustOutputHead(d_model, mode=head_mode, quantiles=quantiles)

    def forward(
        self,
        x_dyn: torch.Tensor,
        x_stat: torch.Tensor,
        obs_mask: torch.Tensor,
        return_explain: bool = False,
    ) -> Union[torch.Tensor, Tuple[torch.Tensor, Dict[str, torch.Tensor]]]:
        # x_dyn: (B, T, C_dyn), x_stat: (B, C_stat), obs_mask: (B, T)
        bsz, seq_len, _ = x_dyn.shape

        c_s = c_h = c_c = c_e = None
        w_stat = None
        if self.use_static and x_stat is not None and x_stat.shape[-1] > 0:
            s_vec, w_stat = self.static_vsn(x_stat)
            c_s = self.ctx_s(s_vec)
            c_h = self.ctx_h(s_vec)
            c_c = self.ctx_c(s_vec)
            c_e = self.ctx_e(s_vec)

        x_dyn_in = torch.cat([x_dyn, obs_mask.unsqueeze(-1)], dim=-1)  # (B, T, C_dyn+1)
        dyn_emb, w_dyn = self.dynamic_vsn(x_dyn_in, c_s=c_s)  # (B, T, d_model)

        if c_h is not None and c_c is not None:
            h0 = c_h.unsqueeze(0).contiguous()
            c0 = c_c.unsqueeze(0).contiguous()
            lstm_out, _ = self.lstm(dyn_emb, (h0, c0))
        else:
            lstm_out, _ = self.lstm(dyn_emb)

        # Gated skip connection over LSTM
        temporal_feat = self.lstm_norm(dyn_emb + self.lstm_glu(self.lstm_drop(lstm_out)))

        # Static Enrichment
        c_e_exp = c_e.unsqueeze(1).expand(-1, seq_len, -1) if c_e is not None else None
        enriched = self.enrichment_grn(temporal_feat, c=c_e_exp)

        # Interpretable Multi-Head Attention (Query = last step t)
        attn_ctx, attn_weights = self.imha(enriched, obs_mask)
        enriched_last = enriched[:, -1, :]
        attn_out = self.attn_norm(enriched_last + self.attn_glu(self.attn_drop(attn_ctx)))

        # Position-wise GRN + skip from temporal_feat_last
        post = self.post_grn(attn_out)
        final_h = self.final_norm(temporal_feat[:, -1, :] + self.final_glu(post))
        pred = self.out_head(final_h)

        if return_explain:
            explain: Dict[str, torch.Tensor] = {
                "dynamic_vsn_weights": w_dyn,
                "temporal_attention": attn_weights,
            }
            if w_stat is not None:
                explain["static_vsn_weights"] = w_stat
            return pred, explain
        return pred
