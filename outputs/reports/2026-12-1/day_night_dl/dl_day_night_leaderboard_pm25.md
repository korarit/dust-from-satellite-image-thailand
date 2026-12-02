# 🏆 Deep Learning Day / Night Leaderboard (PM25)

> Generated: `2026-12-01T20:07:24.167151+00:00`
> Sources aggregated (5): `core4_reference, temporal_ir_net, tabm, itransformer, tft_lite`

## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)

| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Single 24h** | `pinball` | 6.404 | **6.449** | **0.6512** | 6.422 | 6.478 | 60.07 | 66.85 | 0.045 | 3019.1 |
| `full` | Air4Thai | DL-NNLS Blend (4 archs) | **Day/Night Split** | `nnls` | 5.848 | **6.498** | **0.6337** | 6.466 | 6.533 | 59.28 | 68.37 | 0.650 | 0.0 |
| `full` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Single 24h** | `tweedie` | 5.897 | **6.633** | **0.6351** | 6.601 | 6.667 | 58.86 | 68.93 | 0.736 | 1330.8 |
| `full` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 6.662 | **6.664** | **0.6268** | 6.645 | 6.686 | 58.84 | 68.19 | 0.002 | 3390.5 |
| `full` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 6.071 | **6.686** | **0.6169** | 6.655 | 6.719 | 58.45 | 68.41 | 0.615 | 1440.1 |
| `full` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 7.083 | **7.018** | **0.5738** | 6.956 | 7.085 | 56.17 | 62.32 | -0.065 | 1396.3 |
| `full` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Single 24h** | `tweedie` | 7.254 | **7.161** | **0.5757** | 7.132 | 7.191 | 54.61 | 64.03 | -0.093 | 1115.4 |
| `full` | Air4Thai | Core-4 Trees (Ref) | **Day/Night Split** | `tweedie/mse` | 7.212 | **7.618** | **0.5146** | 7.413 | 7.838 | 51.52 | 54.51 | 0.406 | 7473.9 |
| `full` | Air4Thai | Core-4 Trees (Ref) | **Single 24h** | `tweedie/mse` | 7.498 | **7.704** | **0.5133** | 7.532 | 7.888 | 50.24 | 54.96 | 0.206 | 7723.5 |
| `full` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 8.186 | **7.857** | **0.5009** | 7.688 | 8.037 | 50.60 | 54.68 | -0.329 | 1013.3 |
| `full` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Single 24h** | `tweedie` | 8.187 | **7.955** | **0.4973** | 7.745 | 8.180 | 50.15 | 55.16 | -0.232 | 1022.7 |
| `pure_satellite` | Air4Thai | DL-NNLS Blend (4 archs) | **Day/Night Split** | `nnls` | 5.809 | **6.491** | **0.6324** | 6.432 | 6.554 | 59.31 | 68.58 | 0.682 | 0.0 |
| `pure_satellite` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 6.651 | **6.627** | **0.6301** | 6.543 | 6.716 | 59.17 | 69.20 | -0.024 | 3372.8 |
| `pure_satellite` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Single 24h** | `pinball` | 6.395 | **6.645** | **0.6278** | 6.584 | 6.710 | 59.00 | 69.30 | 0.250 | 2682.2 |
| `pure_satellite` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 6.005 | **6.655** | **0.6160** | 6.616 | 6.696 | 58.24 | 67.53 | 0.650 | 1292.4 |
| `pure_satellite` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Single 24h** | `tweedie` | 5.875 | **6.750** | **0.6203** | 6.725 | 6.776 | 58.05 | 69.30 | 0.875 | 1181.4 |
| `pure_satellite` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 7.164 | **7.132** | **0.5682** | 7.042 | 7.228 | 55.99 | 65.89 | -0.032 | 1432.3 |
| `pure_satellite` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Single 24h** | `tweedie` | 7.166 | **7.326** | **0.5662** | 7.294 | 7.360 | 54.56 | 62.46 | 0.160 | 1212.0 |
| `pure_satellite` | Air4Thai | Core-4 Trees (Ref) | **Day/Night Split** | `tweedie/mse` | 7.212 | **7.670** | **0.5015** | 7.491 | 7.861 | 51.69 | 54.34 | 0.458 | 122.3 |
| `pure_satellite` | Air4Thai | Core-4 Trees (Ref) | **Single 24h** | `tweedie/mse` | 7.477 | **7.717** | **0.5061** | 7.539 | 7.908 | 50.96 | 54.80 | 0.240 | 89.8 |
| `pure_satellite` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 8.097 | **7.979** | **0.4849** | 7.747 | 8.227 | 50.46 | 56.54 | -0.118 | 954.9 |
| `pure_satellite` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Single 24h** | `tweedie` | 8.170 | **8.140** | **0.4843** | 7.953 | 8.340 | 48.94 | 56.83 | -0.030 | 1008.0 |

## 2. Multi-Architecture DL NNLS Stacking Weights (Fit Strictly on OOF)

- **`full` | `Air4Thai`**: OOF MAE `5.848` → **OOT MAE `6.498`** (R² `0.6337`) | Weights: `itransformer`: **0.1298**, `tabm`: **0.0586**, `temporal_ir_net`: **0.5152**, `tft_lite`: **0.2964**
- **`pure_satellite` | `Air4Thai`**: OOF MAE `5.809` → **OOT MAE `6.491`** (R² `0.6324`) | Weights: `itransformer`: **0.0897**, `tabm`: **0.0626**, `temporal_ir_net`: **0.5718**, `tft_lite`: **0.2759**