# 🏆 Deep Learning Day / Night Leaderboard (PM25)

> Generated: `2026-12-06T20:42:50.761284+00:00`
> Sources aggregated (4): `temporal_ir_net, tabm, itransformer, tft_lite`

## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)

| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | DL-Seq RegBlend (3 seq archs) | **Day/Night Split** | `reg_mae` | 5.386 | **5.917** | **0.7089** | 5.877 | 5.960 | 60.87 | 74.58 | 0.531 | 0.0 |
| `full_ecmwf` | Air4Thai | DL-NNLS Blend (4 archs) | **Day/Night Split** | `nnls` | 5.334 | **5.953** | **0.7037** | 5.889 | 6.021 | 60.44 | 74.04 | 0.619 | 0.0 |
| `full_ecmwf` | Air4Thai | DL-NNLS Blend (4 archs) | **Single 24h** | `nnls` | 5.301 | **5.976** | **0.6970** | 5.939 | 6.017 | 60.46 | 74.77 | 0.675 | 0.0 |
| `full_ecmwf` | Air4Thai | DL-Seq RegBlend (3 seq archs) | **Single 24h** | `reg_mae` | 5.334 | **6.001** | **0.6969** | 5.965 | 6.038 | 60.42 | 75.27 | 0.667 | 0.0 |
| `full_ecmwf` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 5.657 | **6.042** | **0.7021** | 5.975 | 6.113 | 60.09 | 74.61 | 0.385 | 3243.7 |
| `full_ecmwf` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Single 24h** | `pinball` | 5.980 | **6.072** | **0.6955** | 6.040 | 6.106 | 59.70 | 69.09 | 0.092 | 4813.1 |
| `full_ecmwf` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 6.013 | **6.093** | **0.7017** | 6.159 | 6.022 | 59.33 | 70.06 | 0.080 | 5901.5 |
| `full_ecmwf` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Single 24h** | `tweedie` | 5.601 | **6.098** | **0.6963** | 6.062 | 6.137 | 59.83 | 74.46 | 0.497 | 3040.6 |
| `full_ecmwf` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 6.137 | **6.236** | **0.6658** | 6.149 | 6.330 | 59.60 | 73.66 | 0.099 | 3278.4 |
| `full_ecmwf` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Single 24h** | `tweedie` | 6.089 | **6.652** | **0.6199** | 6.590 | 6.719 | 57.74 | 75.69 | 0.563 | 2835.4 |
| `full_ecmwf` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Single 24h** | `tweedie` | 6.789 | **7.460** | **0.5158** | 7.377 | 7.549 | 53.29 | 61.00 | 0.671 | 2151.9 |
| `full_ecmwf` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 6.596 | **7.534** | **0.5267** | 7.278 | 7.810 | 52.70 | 61.53 | 0.938 | 2079.5 |

## 2. Multi-Architecture DL Stacking Weights (Fit Strictly on OOF — Single 24h & Day/Night)

- **`full_ecmwf` | `Air4Thai` | Day/Night Split | DL-NNLS Blend (4 archs) (`nnls`)**: OOF MAE `5.334` → **OOT MAE `5.953`** (R² `0.7037`, High-Risk Recall `74.04%`) | Weights: `itransformer`: **0.2355**, `tabm`: **0.1479**, `temporal_ir_net`: **0.3500**, `tft_lite`: **0.2667**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | DL-Seq RegBlend (3 seq archs) (`reg_mae`)**: OOF MAE `5.386` → **OOT MAE `5.917`** (R² `0.7089`, High-Risk Recall `74.58%`) | Weights: `itransformer`: **0.3032**, `temporal_ir_net`: **0.3962**, `tft_lite`: **0.3006**
- **`full_ecmwf` | `Air4Thai` | Single 24h | DL-NNLS Blend (4 archs) (`nnls`)**: OOF MAE `5.301` → **OOT MAE `5.976`** (R² `0.6970`, High-Risk Recall `74.77%`) | Weights: `itransformer`: **0.1935**, `tabm`: **0.1091**, `temporal_ir_net`: **0.4383**, `tft_lite`: **0.2590**
- **`full_ecmwf` | `Air4Thai` | Single 24h | DL-Seq RegBlend (3 seq archs) (`reg_mae`)**: OOF MAE `5.334` → **OOT MAE `6.001`** (R² `0.6969`, High-Risk Recall `75.27%`) | Weights: `itransformer`: **0.3009**, `temporal_ir_net`: **0.3963**, `tft_lite`: **0.3028**