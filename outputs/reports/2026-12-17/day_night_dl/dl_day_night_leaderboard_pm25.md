# 🏆 Deep Learning Day / Night Leaderboard (PM25)

> Generated: `2026-12-16T20:04:23.351692+00:00`
> Sources aggregated (4): `temporal_ir_net, tabm, itransformer, tft_lite`

## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)

| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | DL-Seq RegBlend (3 seq archs) | **Day/Night Split** | `reg_mae` | 5.370 | **5.882** | **0.7242** | 5.875 | 5.888 | 61.62 | 77.70 | 0.512 | 0.0 |
| `full_ecmwf` | Air4Thai | DL-NNLS Blend (4 archs) | **Day/Night Split** | `nnls` | 5.326 | **5.898** | **0.7231** | 5.862 | 5.938 | 61.21 | 77.34 | 0.572 | 0.0 |
| `full_ecmwf` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 5.689 | **6.016** | **0.7120** | 5.944 | 6.093 | 60.99 | 77.05 | 0.327 | 1596.2 |
| `full_ecmwf` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 6.235 | **6.075** | **0.7043** | 6.121 | 6.026 | 60.95 | 77.45 | -0.160 | 2038.5 |
| `full_ecmwf` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 5.863 | **6.108** | **0.7094** | 6.108 | 6.109 | 59.75 | 76.18 | 0.245 | 4660.6 |
| `full_ecmwf` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 6.456 | **7.227** | **0.5918** | 7.044 | 7.424 | 53.96 | 66.98 | 0.771 | 1478.8 |

## 2. Multi-Architecture DL Stacking Weights (Fit Strictly on OOF — Single 24h & Day/Night)

- **`full_ecmwf` | `Air4Thai` | Day/Night Split | DL-NNLS Blend (4 archs) (`nnls`)**: OOF MAE `5.326` → **OOT MAE `5.898`** (R² `0.7231`, High-Risk Recall `77.34%`) | Weights: `itransformer`: **0.1449**, `tabm`: **0.1531**, `temporal_ir_net`: **0.4124**, `tft_lite`: **0.2897**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | DL-Seq RegBlend (3 seq archs) (`reg_mae`)**: OOF MAE `5.370` → **OOT MAE `5.882`** (R² `0.7242`, High-Risk Recall `77.70%`) | Weights: `itransformer`: **0.2623**, `temporal_ir_net`: **0.3869**, `tft_lite`: **0.3508**