# 🏆 Deep Learning Day / Night Leaderboard (PM25)

> Generated: `2026-12-04T12:10:56.454135+00:00`
> Sources aggregated (4): `temporal_ir_net, tabm, itransformer, tft_lite`

## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)

| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full` | Air4Thai | DL-NNLS Blend (4 archs) | **Single 24h** | `nnls` | 5.360 | **6.382** | **0.6806** | 6.326 | 6.443 | 58.66 | 77.85 | 1.022 | 0.0 |
| `full` | Air4Thai | DL-Seq RegBlend (3 seq archs) | **Single 24h** | `reg_mae` | 5.376 | **6.415** | **0.6772** | 6.376 | 6.458 | 58.73 | 77.79 | 1.039 | 0.0 |
| `full` | Air4Thai | DL-NNLS Blend (4 archs) | **Day/Night Split** | `nnls` | 5.536 | **6.492** | **0.6729** | 6.393 | 6.599 | 57.47 | 76.85 | 0.956 | 0.0 |
| `full` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Single 24h** | `tweedie` | 5.710 | **6.511** | **0.6638** | 6.463 | 6.563 | 58.49 | 75.74 | 0.801 | 2675.1 |
| `full` | Air4Thai | DL-Seq RegBlend (3 seq archs) | **Day/Night Split** | `reg_mae` | 5.564 | **6.545** | **0.6683** | 6.474 | 6.621 | 57.54 | 76.76 | 0.981 | 0.0 |
| `full` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 6.288 | **6.626** | **0.6691** | 6.395 | 6.873 | 57.23 | 77.45 | 0.338 | 6096.5 |
| `full` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 5.877 | **6.630** | **0.6571** | 6.567 | 6.697 | 57.31 | 76.93 | 0.753 | 3068.1 |
| `full` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Single 24h** | `pinball` | 6.010 | **6.690** | **0.6699** | 6.646 | 6.736 | 57.07 | 79.82 | 0.680 | 5538.4 |
| `full` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Single 24h** | `tweedie` | 6.110 | **6.778** | **0.6242** | 6.734 | 6.826 | 57.83 | 73.91 | 0.668 | 2428.9 |
| `full` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 6.266 | **7.015** | **0.6184** | 7.083 | 6.943 | 55.48 | 73.37 | 0.749 | 3147.3 |
| `full` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Single 24h** | `tweedie` | 7.215 | **7.721** | **0.5308** | 7.490 | 7.969 | 51.91 | 66.93 | 0.506 | 2261.2 |
| `full` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 7.007 | **7.779** | **0.5347** | 7.603 | 7.968 | 51.19 | 67.32 | 0.772 | 2168.4 |
| `pure_satellite` | Air4Thai | DL-NNLS Blend (4 archs) | **Day/Night Split** | `nnls` | 5.867 | **6.308** | **0.6630** | 6.280 | 6.339 | 60.37 | 68.05 | 0.441 | 0.0 |
| `pure_satellite` | Air4Thai | DL-NNLS Blend (4 archs) | **Single 24h** | `nnls` | 5.721 | **6.336** | **0.6654** | 6.276 | 6.399 | 60.42 | 71.24 | 0.615 | 0.0 |
| `pure_satellite` | Air4Thai | DL-Seq RegBlend (3 seq archs) | **Day/Night Split** | `reg_mae` | 5.892 | **6.338** | **0.6607** | 6.313 | 6.366 | 60.14 | 68.07 | 0.446 | 0.0 |
| `pure_satellite` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 6.470 | **6.368** | **0.6577** | 6.325 | 6.415 | 60.31 | 66.55 | -0.102 | 6445.7 |
| `pure_satellite` | Air4Thai | DL-Seq RegBlend (3 seq archs) | **Single 24h** | `reg_mae` | 5.743 | **6.378** | **0.6621** | 6.321 | 6.438 | 60.22 | 71.33 | 0.635 | 0.0 |
| `pure_satellite` | Air4Thai | 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Single 24h** | `pinball` | 6.405 | **6.394** | **0.6624** | 6.321 | 6.471 | 60.47 | 70.72 | -0.011 | 7067.2 |
| `pure_satellite` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Single 24h** | `tweedie` | 5.948 | **6.457** | **0.6534** | 6.400 | 6.519 | 60.12 | 70.94 | 0.509 | 3324.5 |
| `pure_satellite` | Air4Thai | 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 6.110 | **6.474** | **0.6483** | 6.480 | 6.469 | 59.72 | 68.39 | 0.364 | 3408.3 |
| `pure_satellite` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 7.089 | **6.984** | **0.5973** | 6.952 | 7.017 | 56.06 | 65.57 | -0.105 | 3193.5 |
| `pure_satellite` | Air4Thai | 03. iTransformer (Inverted Variate-Token) | **Single 24h** | `tweedie` | 7.087 | **7.301** | **0.5733** | 7.264 | 7.339 | 54.67 | 67.75 | 0.214 | 3235.4 |
| `pure_satellite` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Single 24h** | `tweedie` | 8.358 | **7.753** | **0.5083** | 7.536 | 7.986 | 51.24 | 55.54 | -0.605 | 2509.0 |
| `pure_satellite` | Air4Thai | 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 8.224 | **7.755** | **0.5102** | 7.467 | 8.064 | 51.62 | 57.46 | -0.469 | 2482.3 |

## 2. Multi-Architecture DL Stacking Weights (Fit Strictly on OOF — Single 24h & Day/Night)

- **`full` | `Air4Thai` | Day/Night Split | DL-NNLS Blend (4 archs) (`nnls`)**: OOF MAE `5.536` → **OOT MAE `6.492`** (R² `0.6729`, High-Risk Recall `76.85%`) | Weights: `itransformer`: **0.2155**, `tabm`: **0.0976**, `temporal_ir_net`: **0.3930**, `tft_lite`: **0.2939**
- **`full` | `Air4Thai` | Day/Night Split | DL-Seq RegBlend (3 seq archs) (`reg_mae`)**: OOF MAE `5.564` → **OOT MAE `6.545`** (R² `0.6683`, High-Risk Recall `76.76%`) | Weights: `itransformer`: **0.3210**, `temporal_ir_net`: **0.3775**, `tft_lite`: **0.3016**
- **`pure_satellite` | `Air4Thai` | Day/Night Split | DL-NNLS Blend (4 archs) (`nnls`)**: OOF MAE `5.867` → **OOT MAE `6.308`** (R² `0.6630`, High-Risk Recall `68.05%`) | Weights: `itransformer`: **0.1148**, `tabm`: **0.0455**, `temporal_ir_net`: **0.5030**, `tft_lite`: **0.3368**
- **`pure_satellite` | `Air4Thai` | Day/Night Split | DL-Seq RegBlend (3 seq archs) (`reg_mae`)**: OOF MAE `5.892` → **OOT MAE `6.338`** (R² `0.6607`, High-Risk Recall `68.07%`) | Weights: `itransformer`: **0.2230**, `temporal_ir_net`: **0.4362**, `tft_lite`: **0.3408**
- **`full` | `Air4Thai` | Single 24h | DL-NNLS Blend (4 archs) (`nnls`)**: OOF MAE `5.360` → **OOT MAE `6.382`** (R² `0.6806`, High-Risk Recall `77.85%`) | Weights: `itransformer`: **0.2065**, `tabm`: **0.0712**, `temporal_ir_net`: **0.4196**, `tft_lite`: **0.3026**
- **`full` | `Air4Thai` | Single 24h | DL-Seq RegBlend (3 seq archs) (`reg_mae`)**: OOF MAE `5.376` → **OOT MAE `6.415`** (R² `0.6772`, High-Risk Recall `77.79%`) | Weights: `itransformer`: **0.3099**, `temporal_ir_net`: **0.3763**, `tft_lite`: **0.3138**
- **`pure_satellite` | `Air4Thai` | Single 24h | DL-NNLS Blend (4 archs) (`nnls`)**: OOF MAE `5.721` → **OOT MAE `6.336`** (R² `0.6654`, High-Risk Recall `71.24%`) | Weights: `itransformer`: **0.1507**, `tabm`: **0.0333**, `temporal_ir_net`: **0.4902**, `tft_lite`: **0.3258**
- **`pure_satellite` | `Air4Thai` | Single 24h | DL-Seq RegBlend (3 seq archs) (`reg_mae`)**: OOF MAE `5.743` → **OOT MAE `6.378`** (R² `0.6621`, High-Risk Recall `71.33%`) | Weights: `itransformer`: **0.2239**, `temporal_ir_net`: **0.4523**, `tft_lite`: **0.3238**