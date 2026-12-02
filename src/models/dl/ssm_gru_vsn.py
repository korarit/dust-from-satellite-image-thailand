"""
06. Cloud-Gated Selective-SSM / GRU + VSN
(Static/Dynamic VSN + Pure-PyTorch Selective State-Space Blocks + Residual Causal GRU + Static FiLM)

Motivation from 2026-12-1 Benchmark Report:
  - TFT-Lite's recurrent state closed the Day/Night MAE gap to 0.056 µg/m³ (vs 0.425 for ML)
    by carrying daytime solar/IR accumulation memory across nighttime & cloud-occluded hours.
  - Pure-PyTorch Selective State-Space (Mamba-Lite/S4D) blocks explicitly couple input-dependent
    multi-scale exponential decay with `obs_mask`: when a satellite timestamp is missing or
    cloud-dropped, the latent aerosol state smoothly persists instead of resetting or injecting
    corrupted zeroed readings.
  - Zero external C++/CUDA extension dependencies: runs natively on Colab GPU & CPU.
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
from src.models.dl.temporal_ir_net import MaskedTemporalAttentionPool
from src.models.dl.tft_lite_model import (
    DynamicVariableSelectionNetwork,
    GatedLinearUnit,
    GatedResidualNetwork,
    StaticVariableSelectionNetwork,
)


class SelectiveCloudSSMBlock(nn.Module):
    """
    Pure-PyTorch Selective Diagonal State-Space (Mamba-Lite) Block with explicit
    observation/cloud-mask gating.

    For each time step t = 0..T-1 (T=17 = 48h @ 3h cadence):
      - Input-dependent step size delta_t = softplus(W_dt(u_t))
      - Multi-scale negative diagonal A = -exp(log_A) in R^(d_inner, d_state)
      - Observed step (mask=1):  s_t = exp(delta_t * A) * s_{t-1} + (delta_t * B_t) * u_t
      - Missing/masked (mask=0): s_t = exp(0.25 * A)    * s_{t-1}   (pure dust carry-over)
      - Selective gated readout: y_t = SiLU(gate_t) * (sum_n C_{t,n} s_{t,n} + D * u_t)
    """

    def __init__(
        self,
        d_model: int = 64,
        d_state: int = 16,
        expand: int = 2,
        dropout: float = 0.15,
    ) -> None:
        super().__init__()
        self.d_model = int(d_model)
        self.d_state = int(d_state)
        self.d_inner = int(d_model * expand)

        self.norm = nn.LayerNorm(d_model)
        self.in_proj = nn.Linear(d_model, 2 * self.d_inner)

        # Lightweight depthwise causal conv (k=3) before selective scan (as in Mamba)
        self.dw_conv = nn.Conv1d(
            self.d_inner,
            self.d_inner,
            kernel_size=3,
            padding=0,
            groups=self.d_inner,
        )

        # Input-dependent SSM projections: delta (d_inner), B (d_state), C (d_state)
        self.dt_proj = nn.Linear(self.d_inner, self.d_inner)
        self.b_proj = nn.Linear(self.d_inner, self.d_state, bias=False)
        self.c_proj = nn.Linear(self.d_inner, self.d_state, bias=False)

        # Multi-scale log-spaced decay initialization across d_state channels (fast 3h -> slow 48h)
        a_init = torch.linspace(0.05, 1.5, self.d_state).unsqueeze(0).repeat(self.d_inner, 1)
        self.log_A = nn.Parameter(torch.log(a_init))
        self.D = nn.Parameter(torch.ones(self.d_inner))

        self.out_proj = nn.Linear(self.d_inner, d_model)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x: torch.Tensor, obs_mask: torch.Tensor) -> torch.Tensor:
        # x: (B, T, d_model), obs_mask: (B, T)
        bsz, seq_len, _ = x.shape
        h = self.norm(x)
        u_gate = self.in_proj(h)
        u, gate = torch.chunk(u_gate, 2, dim=-1)  # (B, T, d_inner)

        # Causal depthwise conv over u
        u_t = F.pad(u.transpose(1, 2), (2, 0))
        u = F.silu(self.dw_conv(u_t).transpose(1, 2))  # (B, T, d_inner)

        # Selective parameters in float32 for numerical stability of exp(delta * A)
        dt = F.softplus(self.dt_proj(u).float()).clamp(min=1e-4, max=2.0)  # (B, T, d_inner)
        B_all = self.b_proj(u).float()  # (B, T, d_state)
        C_all = self.c_proj(u).float()  # (B, T, d_state)
        A = -torch.exp(self.log_A.float()).clamp(max=10.0)  # (d_inner, d_state)
        A_gap = torch.exp(0.25 * A).unsqueeze(0)  # (1, d_inner, d_state)
        u_f = u.float()
        m_f = (obs_mask > 0.5).float()  # (B, T)

        state = torch.zeros(bsz, self.d_inner, self.d_state, device=x.device, dtype=torch.float32)
        ys = []
        for t in range(seq_len):
            m_t = m_f[:, t].view(bsz, 1, 1)  # (B, 1, 1)
            dt_t = dt[:, t, :].unsqueeze(-1)  # (B, d_inner, 1)
            a_obs = torch.exp(dt_t * A.unsqueeze(0))  # (B, d_inner, d_state)
            a_eff = m_t * a_obs + (1.0 - m_t) * A_gap

            b_t = B_all[:, t, :].unsqueeze(1)  # (B, 1, d_state)
            u_step = u_f[:, t, :].unsqueeze(-1)  # (B, d_inner, 1)
            inj = (m_t * dt_t * u_step) * b_t  # (B, d_inner, d_state)

            state = a_eff * state + inj
            c_t = C_all[:, t, :].unsqueeze(1)  # (B, 1, d_state)
            y_t = (state * c_t).sum(dim=-1) + self.D.float() * u_f[:, t, :]  # (B, d_inner)
            ys.append(y_t)

        y_seq = torch.stack(ys, dim=1).to(dtype=gate.dtype)  # (B, T, d_inner)
        y_seq = y_seq * F.silu(gate)
        return x + self.dropout(self.out_proj(y_seq))


class CloudGatedSSMGRUDustNet(nn.Module):
    """
    06. Cloud-Gated Selective-SSM / GRU + VSN for 48h Satellite Dust Nowcasting.

    Architecture:
      1. Static Topography VSN -> context c_s, c_h (GRU init), and bounded FiLM (gamma, beta)
      2. Dynamic VSN over [x_dyn, obs_mask] conditioned on c_s
      3. Stacked Pure-PyTorch SelectiveCloudSSMBlocks (mask-aware exponential state persistence)
      4. Residual Causal GRU layer initialized from static terrain state c_h
      5. Masked Temporal Attention Pool + Bounded Static FiLM -> Non-Crossing Quantile / Point Head
    """

    def __init__(
        self,
        n_dyn_features: int,
        n_stat_features: int,
        d_model: int = 64,
        d_vsn: int = 32,
        d_state: int = 16,
        n_ssm_layers: int = 2,
        ssm_expand: int = 2,
        dropout: float = 0.15,
        plr_frequencies: int = 8,
        head_mode: str = "quantile",
        quantiles: Sequence[float] = DEFAULT_QUANTILES,
    ) -> None:
        super().__init__()
        self.n_dyn_features = int(n_dyn_features)
        self.n_stat_features = int(n_stat_features)
        self.d_model = int(d_model)
        self.head_mode = head_mode

        # 1. Static Topography VSN + PLR FiLM Conditioning
        self.use_static = self.n_stat_features > 0
        if self.use_static:
            self.static_vsn = StaticVariableSelectionNetwork(
                num_vars=self.n_stat_features,
                d_vsn=d_vsn,
                d_model=d_model,
                dropout=dropout,
            )
            self.grn_cs = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
            self.grn_ch = GatedResidualNetwork(d_model, d_model, d_model, dropout=dropout)
            self.static_plr = PeriodicNumericalEmbedding(
                num_features=self.n_stat_features,
                n_frequencies=plr_frequencies,
                out_dim=8,
                sigma=0.3,
                flatten=True,
            )
            self.film_net = nn.Sequential(
                nn.Linear(self.n_stat_features * 8 + d_model, d_model * 2),
                nn.LayerNorm(d_model * 2),
                nn.SiLU(),
                nn.Dropout(dropout),
                nn.Linear(d_model * 2, 4 * d_model),  # gamma & beta for 2*d_model readout
            )
            nn.init.zeros_(self.film_net[-1].weight)
            nn.init.zeros_(self.film_net[-1].bias)
        else:
            self.static_vsn = None
            self.grn_cs = None
            self.grn_ch = None
            self.static_plr = None
            self.film_net = None

        # 2. Dynamic VSN (+1 channel for obs_present_mask)
        self.dyn_vsn = DynamicVariableSelectionNetwork(
            num_vars=self.n_dyn_features + 1,
            d_vsn=d_vsn,
            d_model=d_model,
            context_dim=d_model if self.use_static else None,
            dropout=dropout,
        )

        # 3. Cloud-Gated Selective SSM Stack
        self.ssm_blocks = nn.ModuleList([
            SelectiveCloudSSMBlock(
                d_model=d_model,
                d_state=d_state,
                expand=ssm_expand,
                dropout=dropout,
            )
            for _ in range(n_ssm_layers)
        ])

        # 4. Residual Causal GRU initialized from Static Terrain State
        self.gru = nn.GRU(
            input_size=d_model,
            hidden_size=d_model,
            num_layers=1,
            batch_first=True,
        )
        self.gru_gate = GatedLinearUnit(d_model, d_model)
        self.gru_norm = nn.LayerNorm(d_model)

        # 5. Masked Temporal Attention Pool + Bounded FiLM + Output Head
        self.attn_pool = MaskedTemporalAttentionPool(d_model, attn_dim=max(32, d_model))
        self.readout_grn = GatedResidualNetwork(
            in_dim=2 * d_model,
            hidden_dim=d_model * 2,
            out_dim=d_model,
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
        bsz = x_dyn.shape[0]
        w_stat = None
        c_s = None
        c_h = None
        v_stat = None

        if self.use_static and x_stat is not None and x_stat.shape[-1] > 0:
            v_stat, w_stat = self.static_vsn(x_stat)
            c_s = self.grn_cs(v_stat)
            c_h = self.grn_ch(v_stat)

        x_in = torch.cat([x_dyn, obs_mask.unsqueeze(-1)], dim=-1)
        v_dyn, w_dyn = self.dyn_vsn(x_in, c_s)  # (B, T, D)

        h = v_dyn
        for ssm in self.ssm_blocks:
            h = ssm(h, obs_mask)

        if c_h is not None:
            h0 = c_h.unsqueeze(0).contiguous()
        else:
            h0 = torch.zeros(1, bsz, self.d_model, device=x_dyn.device, dtype=h.dtype)

        gru_out, _ = self.gru(h, h0)
        h_seq = self.gru_norm(h + self.gru_gate(gru_out))  # (B, T, D)

        h_last = h_seq[:, -1, :]  # (B, D)
        h_att, attn_weights = self.attn_pool(h_seq.transpose(1, 2), obs_mask)  # (B, D), (B, T)
        h_dyn = torch.cat([h_last, h_att], dim=-1)  # (B, 2D)

        gamma = beta = None
        if self.use_static and v_stat is not None and x_stat is not None and x_stat.shape[-1] > 0:
            stat_cat = torch.cat([self.static_plr(x_stat), v_stat], dim=-1)
            film = self.film_net(stat_cat)
            gamma, beta = torch.chunk(film, 2, dim=-1)
            z = (1.0 + torch.tanh(gamma)) * h_dyn + beta
        else:
            z = h_dyn

        z = self.readout_grn(z)
        pred = self.out_head(z)

        if return_explain:
            explain: Dict[str, torch.Tensor] = {
                "dynamic_vsn_weights": w_dyn,
                "temporal_attention": attn_weights,
            }
            if w_stat is not None:
                explain["static_vsn_weights"] = w_stat
            if gamma is not None and beta is not None:
                explain["film_gamma"] = gamma
                explain["film_beta"] = beta
            return pred, explain
        return pred
