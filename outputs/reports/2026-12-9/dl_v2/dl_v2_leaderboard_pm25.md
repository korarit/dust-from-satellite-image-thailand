# 🚀 Next-Gen v2 Master Leaderboard (PM25) — All 5 Directions + Hybrid DL/GBDT Stacks

> Generated: `2026-12-09T15:57:05.277527+00:00`
> Sources aggregated (10): `v1_temporal_ir_net, v1_tabm, v1_itransformer, v1_tft_lite, ir_pinball, ir_hybrid, vsn_tcn_patch, ssm_gru_vsn, lag_gbdt, st_sat_gnn`

## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)

| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT) | **Day/Night Split** | `nnls` | 5.091 | **5.733** | **0.7141** | 5.672 | 5.799 | 62.59 | 73.70 | 0.642 | 0.0 |
| `full_ecmwf` | Air4Thai | Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT) | **Day/Night Split** | `reg_mae` | 5.112 | **5.756** | **0.7134** | 5.681 | 5.835 | 62.29 | 73.70 | 0.644 | 0.0 |
| `full_ecmwf` | Air4Thai | Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT) | **Single 24h** | `nnls` | 5.092 | **5.787** | **0.7083** | 5.749 | 5.828 | 62.22 | 73.64 | 0.695 | 0.0 |
| `full_ecmwf` | Air4Thai | v1+v2 All-DL RegBlend (8 DL) | **Day/Night Split** | `reg_mae` | 5.157 | **5.818** | **0.7131** | 5.749 | 5.893 | 61.76 | 73.20 | 0.661 | 0.0 |
| `full_ecmwf` | Air4Thai | v2 DL-Only RegBlend (5 DL) | **Day/Night Split** | `reg_mae` | 5.197 | **5.821** | **0.7123** | 5.735 | 5.912 | 61.86 | 72.20 | 0.624 | 0.0 |
| `full_ecmwf` | Air4Thai | Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT) | **Single 24h** | `reg_mae` | 5.092 | **5.827** | **0.7049** | 5.791 | 5.866 | 61.84 | 74.15 | 0.735 | 0.0 |
| `full_ecmwf` | Air4Thai | v2 DL-Only RegBlend (5 DL) | **Single 24h** | `reg_mae` | 5.135 | **5.866** | **0.7048** | 5.832 | 5.903 | 61.52 | 72.56 | 0.731 | 0.0 |
| `full_ecmwf` | Air4Thai | v1+v2 All-DL RegBlend (8 DL) | **Single 24h** | `reg_mae` | 5.111 | **5.881** | **0.7036** | 5.846 | 5.918 | 61.37 | 74.19 | 0.770 | 0.0 |
| `full_ecmwf` | Air4Thai | 08. Spatio-Temporal Satellite GNN (ST-SatGNN) | **Single 24h** | `pinball` | 5.453 | **5.918** | **0.7070** | 5.862 | 5.979 | 61.71 | 73.94 | 0.465 | 4707.7 |
| `full_ecmwf` | Air4Thai | 05. VSN-TCN-Patch Hybrid (VSN + TCN + PatchAttn + IMHA) | **Single 24h** | `pinball` | 5.922 | **5.943** | **0.6987** | 5.925 | 5.963 | 60.33 | 67.18 | 0.021 | 4466.3 |
| `full_ecmwf` | Air4Thai | 01b. Temporal IR-Net (Pinball P10/P50/P90 + Reg) | **Day/Night Split** | `pinball` | 5.549 | **5.951** | **0.6982** | 5.886 | 6.022 | 60.66 | 71.20 | 0.402 | 2815.9 |
| `full_ecmwf` | Air4Thai | 08. Spatio-Temporal Satellite GNN (ST-SatGNN) | **Day/Night Split** | `pinball` | 5.415 | **5.953** | **0.7067** | 5.891 | 6.018 | 60.99 | 72.29 | 0.538 | 7279.4 |
| `full_ecmwf` | Air4Thai | 06. Cloud-Gated Selective-SSM / GRU + VSN | **Day/Night Split** | `pinball` | 5.689 | **5.957** | **0.6938** | 5.981 | 5.931 | 61.52 | 70.93 | 0.268 | 9331.3 |
| `full_ecmwf` | Air4Thai | 07. 48h Lag-Enriched GBDT (XGB+LGB Tweedie/L1) | **Day/Night Split** | `tweedie+l1` | 5.510 | **5.958** | **0.6729** | 5.857 | 6.066 | 61.64 | 72.44 | 0.448 | 2372.0 |
| `full_ecmwf` | Air4Thai | 07. 48h Lag-Enriched GBDT (XGB+LGB Tweedie/L1) | **Single 24h** | `tweedie+l1` | 5.665 | **5.975** | **0.6714** | 5.921 | 6.032 | 61.54 | 72.47 | 0.310 | 1907.8 |
| `full_ecmwf` | Air4Thai | 01c. Temporal IR-Net (Hybrid Huber+Tweedie + Reg) | **Day/Night Split** | `hybrid` | 5.597 | **5.994** | **0.6968** | 5.874 | 6.123 | 60.61 | 73.49 | 0.397 | 3315.1 |
| `full_ecmwf` | Air4Thai | 01c. Temporal IR-Net (Hybrid Huber+Tweedie + Reg) | **Single 24h** | `hybrid` | 5.509 | **6.024** | **0.6908** | 5.990 | 6.060 | 60.15 | 72.93 | 0.515 | 2538.6 |
| `full_ecmwf` | Air4Thai | 01b. Temporal IR-Net (Pinball P10/P50/P90 + Reg) | **Single 24h** | `pinball` | 5.456 | **6.039** | **0.6904** | 6.012 | 6.068 | 60.45 | 72.96 | 0.583 | 3604.7 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 5.657 | **6.042** | **0.7021** | 5.975 | 6.113 | 60.09 | 74.61 | 0.385 | 3243.7 |
| `full_ecmwf` | Air4Thai | 05. VSN-TCN-Patch Hybrid (VSN + TCN + PatchAttn + IMHA) | **Day/Night Split** | `pinball` | 5.985 | **6.046** | **0.6983** | 5.813 | 6.296 | 60.36 | 68.61 | 0.061 | 6284.6 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Single 24h** | `pinball` | 5.980 | **6.072** | **0.6955** | 6.040 | 6.106 | 59.70 | 69.09 | 0.092 | 4813.1 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 6.013 | **6.093** | **0.7017** | 6.159 | 6.022 | 59.33 | 70.06 | 0.080 | 5901.5 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Single 24h** | `tweedie` | 5.601 | **6.098** | **0.6963** | 6.062 | 6.137 | 59.83 | 74.46 | 0.497 | 3040.6 |
| `full_ecmwf` | Air4Thai | 06. Cloud-Gated Selective-SSM / GRU + VSN | **Single 24h** | `pinball` | 5.639 | **6.146** | **0.6747** | 6.121 | 6.171 | 60.07 | 70.13 | 0.507 | 8133.7 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 6.137 | **6.236** | **0.6658** | 6.149 | 6.330 | 59.60 | 73.66 | 0.099 | 3278.4 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 03. iTransformer (Inverted Variate-Token) | **Single 24h** | `tweedie` | 6.089 | **6.652** | **0.6199** | 6.590 | 6.719 | 57.74 | 75.69 | 0.563 | 2835.4 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 02. TabM (BatchEnsemble k=32 + PLE) | **Single 24h** | `tweedie` | 6.789 | **7.460** | **0.5158** | 7.377 | 7.549 | 53.29 | 61.00 | 0.671 | 2151.9 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 6.596 | **7.534** | **0.5267** | 7.278 | 7.810 | 52.70 | 61.53 | 0.938 | 2079.5 |

## 2. Cross-Family Meta-Stack Weights (Fit Strictly on OOF)

- **`full_ecmwf` | `Air4Thai` | Day/Night Split | v2 DL-Only RegBlend (5 DL) (`reg_mae`)**: OOF MAE `5.197` → **OOT MAE `5.821`** (R² `0.7123`, High-Risk Recall `72.20%`) | Weights: `ir_hybrid`: **0.1685**, `ir_pinball`: **0.1872**, `ssm_gru_vsn`: **0.2145**, `st_sat_gnn`: **0.2799**, `vsn_tcn_patch`: **0.1499**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | v1+v2 All-DL RegBlend (8 DL) (`reg_mae`)**: OOF MAE `5.157` → **OOT MAE `5.818`** (R² `0.7131`, High-Risk Recall `73.20%`) | Weights: `ir_hybrid`: **0.0990**, `ir_pinball`: **0.1209**, `ssm_gru_vsn`: **0.1573**, `st_sat_gnn`: **0.2219**, `v1_itransformer`: **0.1451**, `v1_temporal_ir_net`: **0.0870**, `v1_tft_lite`: **0.0844**, `vsn_tcn_patch`: **0.0844**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT) (`reg_mae`)**: OOF MAE `5.112` → **OOT MAE `5.756`** (R² `0.7134`, High-Risk Recall `73.70%`) | Weights: `ir_hybrid`: **0.0826**, `ir_pinball`: **0.1021**, `ssm_gru_vsn`: **0.1371**, `st_sat_gnn`: **0.2025**, `v1_itransformer`: **0.1103**, `v1_temporal_ir_net`: **0.0700**, `v1_tft_lite`: **0.0541**, `vsn_tcn_patch`: **0.0612**, `lag_gbdt`: **0.1802**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT) (`nnls`)**: OOF MAE `5.091` → **OOT MAE `5.733`** (R² `0.7141`, High-Risk Recall `73.70%`) | Weights: `ir_hybrid`: **0.0000**, `ir_pinball`: **0.0915**, `ssm_gru_vsn`: **0.1589**, `st_sat_gnn`: **0.3831**, `v1_itransformer`: **0.0878**, `v1_temporal_ir_net`: **0.0000**, `v1_tft_lite`: **0.0429**, `vsn_tcn_patch`: **0.0000**, `lag_gbdt`: **0.2357**
- **`full_ecmwf` | `Air4Thai` | Single 24h | v2 DL-Only RegBlend (5 DL) (`reg_mae`)**: OOF MAE `5.135` → **OOT MAE `5.866`** (R² `0.7048`, High-Risk Recall `72.56%`) | Weights: `ir_hybrid`: **0.1787**, `ir_pinball`: **0.2023**, `ssm_gru_vsn`: **0.2066**, `st_sat_gnn`: **0.2395**, `vsn_tcn_patch`: **0.1729**
- **`full_ecmwf` | `Air4Thai` | Single 24h | v1+v2 All-DL RegBlend (8 DL) (`reg_mae`)**: OOF MAE `5.111` → **OOT MAE `5.881`** (R² `0.7036`, High-Risk Recall `74.19%`) | Weights: `ir_hybrid`: **0.1130**, `ir_pinball`: **0.1372**, `ssm_gru_vsn`: **0.1531**, `st_sat_gnn`: **0.1844**, `v1_itransformer`: **0.1314**, `v1_temporal_ir_net`: **0.0906**, `v1_tft_lite`: **0.0738**, `vsn_tcn_patch`: **0.1165**
- **`full_ecmwf` | `Air4Thai` | Single 24h | Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT) (`reg_mae`)**: OOF MAE `5.092` → **OOT MAE `5.827`** (R² `0.7049`, High-Risk Recall `74.15%`) | Weights: `ir_hybrid`: **0.0998**, `ir_pinball`: **0.1248**, `ssm_gru_vsn`: **0.1365**, `st_sat_gnn`: **0.1725**, `v1_itransformer`: **0.1102**, `v1_temporal_ir_net`: **0.0813**, `v1_tft_lite`: **0.0517**, `vsn_tcn_patch`: **0.0944**, `lag_gbdt`: **0.1286**
- **`full_ecmwf` | `Air4Thai` | Single 24h | Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT) (`nnls`)**: OOF MAE `5.092` → **OOT MAE `5.787`** (R² `0.7083`, High-Risk Recall `73.64%`) | Weights: `ir_hybrid`: **0.0621**, `ir_pinball`: **0.0924**, `ssm_gru_vsn`: **0.1357**, `st_sat_gnn`: **0.2844**, `v1_itransformer`: **0.0610**, `v1_temporal_ir_net`: **0.0388**, `v1_tft_lite`: **0.0386**, `vsn_tcn_patch`: **0.1303**, `lag_gbdt`: **0.1567**