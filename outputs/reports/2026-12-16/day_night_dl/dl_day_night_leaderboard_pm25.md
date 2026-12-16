# 🏆 Deep Learning Day / Night Leaderboard (PM25)

> Generated: `2026-12-16T08:31:31.384959+00:00`
> Sources aggregated (4): `temporal_ir_net, tabm, itransformer, tft_lite`

## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)

| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | DL-Seq RegBlend (3 seq archs) | **Day/Night Split** | `reg_mae` | 5.321 | **6.029** | **0.7137** | 5.888 | 6.180 | 61.28 | 80.20 | 0.708 | 0.0 |
| `full_ecmwf` | Air4Thai | DL-NNLS Blend (4 archs) | **Day/Night Split** | `nnls` | 5.268 | **6.059** | **0.7138** | 5.902 | 6.229 | 60.74 | 80.34 | 0.791 | 0.0 |
| `full_ecmwf` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 6.107 | **6.130** | **0.7005** | 5.968 | 6.304 | 61.10 | 79.77 | 0.023 | 3376.1 |
| `full_ecmwf` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 5.613 | **6.207** | **0.6966** | 6.092 | 6.331 | 60.30 | 78.56 | 0.594 | 3188.6 |
| `full_ecmwf` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 5.940 | **6.378** | **0.6907** | 6.212 | 6.555 | 58.54 | 78.42 | 0.438 | 4490.6 |
| `full_ecmwf` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 6.285 | **7.380** | **0.5995** | 7.227 | 7.545 | 53.95 | 73.56 | 1.095 | 1805.4 |

## 2. Multi-Architecture DL Stacking Weights (Fit Strictly on OOF — Single 24h & Day/Night)

- **`full_ecmwf` | `Air4Thai` | Day/Night Split | DL-NNLS Blend (4 archs) (`nnls`)**: OOF MAE `5.268` → **OOT MAE `6.059`** (R² `0.7138`, High-Risk Recall `80.34%`) | Weights: `itransformer`: **0.1672**, `tabm`: **0.1958**, `temporal_ir_net`: **0.3849**, `tft_lite`: **0.2521**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | DL-Seq RegBlend (3 seq archs) (`reg_mae`)**: OOF MAE `5.321` → **OOT MAE `6.029`** (R² `0.7137`, High-Risk Recall `80.20%`) | Weights: `itransformer`: **0.2873**, `temporal_ir_net`: **0.3951**, `tft_lite`: **0.3177**