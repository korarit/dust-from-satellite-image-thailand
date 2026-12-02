"""
Deep Learning Architecture Suite for Thailand Satellite Dust Nowcasting.

Architectures (from ai-docs/dl-arc/):
  01. temporal_ir_net : Physics-Gated Temporal IR-Net (Dilated 1D-TCN + PLR + FiLM)
  02. tabm            : TabM (BatchEnsemble MLP k=32 + Piecewise-Linear Embeddings)
  03. itransformer    : iTransformer (Inverted Variate-Token Pre-LN Transformer)
  04. tft_lite        : TFT-Lite (Static/Dynamic VSN + LSTM + Interpretable MHA)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple

from src.models.dl.temporal_ir_net import PhysicsGatedTemporalIRNet
from src.models.dl.tabm_model import TabMDustNet
from src.models.dl.itransformer_model import ITransformerDustNet
from src.models.dl.tft_lite_model import TFTLiteDustNet


@dataclass(frozen=True)
class DLArchSpec:
    """Metadata & default training hyperparameters for each DL architecture."""

    key: str
    display_name: str
    input_mode: str          # "sequence" or "tabular"
    default_loss: str        # "tweedie" | "hybrid" | "pinball"
    default_lr: float
    default_weight_decay: float
    default_batch_size: int
    default_epochs: int
    default_patience: int
    default_grad_clip: float
    default_step_dropout: float
    default_seq_len: int
    default_dropout: float = 0.15
    default_input_noise: float = 0.0


DL_ARCH_REGISTRY: Dict[str, DLArchSpec] = {
    "temporal_ir_net": DLArchSpec(
        key="temporal_ir_net",
        display_name="01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM)",
        input_mode="sequence",
        default_loss="tweedie",
        default_lr=1.0e-3,
        default_weight_decay=3e-2,
        default_batch_size=512,
        default_epochs=45,
        default_patience=6,
        default_grad_clip=1.0,
        default_step_dropout=0.15,
        default_seq_len=17,
        default_dropout=0.25,
        default_input_noise=0.03,
    ),
    "tabm": DLArchSpec(
        key="tabm",
        display_name="02. TabM (BatchEnsemble k=32 + PLE)",
        input_mode="tabular",
        default_loss="tweedie",
        default_lr=2.0e-3,
        default_weight_decay=3e-4,
        default_batch_size=512,
        default_epochs=50,
        default_patience=10,
        default_grad_clip=1.0,
        default_step_dropout=0.0,
        default_seq_len=1,
        default_dropout=0.15,
        default_input_noise=0.0,
    ),
    "itransformer": DLArchSpec(
        key="itransformer",
        display_name="03. iTransformer (Inverted Variate-Token)",
        input_mode="sequence",
        default_loss="tweedie",
        default_lr=1.0e-3,
        default_weight_decay=2e-2,
        default_batch_size=512,
        default_epochs=45,
        default_patience=8,
        default_grad_clip=1.0,
        default_step_dropout=0.05,
        default_seq_len=17,
        default_dropout=0.15,
        default_input_noise=0.0,
    ),
    "tft_lite": DLArchSpec(
        key="tft_lite",
        display_name="04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA)",
        input_mode="sequence",
        default_loss="pinball",
        default_lr=1.0e-3,
        default_weight_decay=1e-2,
        default_batch_size=512,
        default_epochs=45,
        default_patience=8,
        default_grad_clip=0.5,
        default_step_dropout=0.05,
        default_seq_len=17,
        default_dropout=0.15,
        default_input_noise=0.0,
    ),
}

DL_ARCH_KEYS: Tuple[str, ...] = tuple(DL_ARCH_REGISTRY.keys())

__all__ = [
    "DLArchSpec",
    "DL_ARCH_REGISTRY",
    "DL_ARCH_KEYS",
    "PhysicsGatedTemporalIRNet",
    "TabMDustNet",
    "ITransformerDustNet",
    "TFTLiteDustNet",
]
