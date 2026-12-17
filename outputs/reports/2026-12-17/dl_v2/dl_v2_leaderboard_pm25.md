# 🚀 Next-Gen v2 Master Leaderboard (PM25) — All 5 Directions + Hybrid DL/GBDT Stacks

> Generated: `2026-12-17T13:33:02.321207+00:00`
> Sources aggregated (10): `v1_temporal_ir_net, v1_tabm, v1_itransformer, v1_tft_lite, ir_pinball, ir_hybrid, vsn_tcn_patch, ssm_gru_vsn, lag_gbdt, st_sat_gnn`

## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)

| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT) | **Day/Night Split** | `reg_mae` | 5.113 | **5.790** | **0.7308** | 5.743 | 5.840 | 62.14 | 79.00 | 0.677 | 0.0 |
| `full_ecmwf` | Air4Thai | Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT) | **Day/Night Split** | `nnls` | 5.091 | **5.792** | **0.7314** | 5.739 | 5.849 | 62.05 | 79.77 | 0.701 | 0.0 |
| `full_ecmwf` | Air4Thai | v1+v2 All-DL RegBlend (8 DL) | **Day/Night Split** | `reg_mae` | 5.156 | **5.843** | **0.7272** | 5.796 | 5.893 | 61.83 | 77.67 | 0.687 | 0.0 |
| `full_ecmwf` | Air4Thai | v2 DL-Only RegBlend (5 DL) | **Day/Night Split** | `reg_mae` | 5.186 | **5.862** | **0.7250** | 5.791 | 5.939 | 61.80 | 77.30 | 0.676 | 0.0 |
| `full_ecmwf` | Air4Thai | 06. Cloud-Gated Selective-SSM / GRU + VSN | **Day/Night Split** | `pinball` | 5.581 | **5.988** | **0.7139** | 5.942 | 6.038 | 61.07 | 75.38 | 0.407 | 10319.3 |
| `full_ecmwf` | Air4Thai | 01c. Temporal IR-Net (Hybrid Huber+Tweedie + Reg) | **Day/Night Split** | `hybrid` | 5.647 | **5.999** | **0.7084** | 5.917 | 6.088 | 60.97 | 75.96 | 0.352 | 1680.8 |
| `full_ecmwf` | Air4Thai | 01b. Temporal IR-Net (Pinball P10/P50/P90 + Reg) | **Day/Night Split** | `pinball` | 5.650 | **6.002** | **0.7140** | 5.902 | 6.109 | 60.92 | 76.96 | 0.352 | 1691.1 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 5.689 | **6.016** | **0.7120** | 5.944 | 6.093 | 60.99 | 77.05 | 0.327 | 1596.2 |
| `full_ecmwf` | Air4Thai | 05. VSN-TCN-Patch Hybrid (VSN + TCN + PatchAttn + IMHA) | **Day/Night Split** | `pinball` | 5.932 | **6.024** | **0.7070** | 5.928 | 6.126 | 60.76 | 74.47 | 0.092 | 4317.9 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 6.235 | **6.075** | **0.7043** | 6.121 | 6.026 | 60.95 | 77.45 | -0.160 | 2038.5 |
| `full_ecmwf` | Air4Thai | 08. Spatio-Temporal Satellite GNN (ST-SatGNN) | **Day/Night Split** | `pinball` | 5.444 | **6.077** | **0.7127** | 6.000 | 6.160 | 60.28 | 78.73 | 0.633 | 2522.7 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 5.863 | **6.108** | **0.7094** | 6.108 | 6.109 | 59.75 | 76.18 | 0.245 | 4660.6 |
| `full_ecmwf` | Air4Thai | 07. 48h Lag-Enriched GBDT (XGB+LGB Tweedie/L1) | **Day/Night Split** | `tweedie+l1` | 5.448 | **6.109** | **0.7062** | 6.086 | 6.133 | 60.56 | 81.12 | 0.661 | 2488.1 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 6.456 | **7.227** | **0.5918** | 7.044 | 7.424 | 53.96 | 66.98 | 0.771 | 1478.8 |

## 2. Cross-Family Meta-Stack Weights (Fit Strictly on OOF)

- **`full_ecmwf` | `Air4Thai` | Day/Night Split | v2 DL-Only RegBlend (5 DL) (`reg_mae`)**: OOF MAE `5.186` → **OOT MAE `5.862`** (R² `0.7250`, High-Risk Recall `77.30%`) | Weights: `ir_hybrid`: **0.1573**, `ir_pinball`: **0.1641**, `ssm_gru_vsn`: **0.2399**, `st_sat_gnn`: **0.2674**, `vsn_tcn_patch`: **0.1713**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | v1+v2 All-DL RegBlend (8 DL) (`reg_mae`)**: OOF MAE `5.156` → **OOT MAE `5.843`** (R² `0.7272`, High-Risk Recall `77.67%`) | Weights: `ir_hybrid`: **0.0914**, `ir_pinball`: **0.1019**, `ssm_gru_vsn`: **0.1808**, `st_sat_gnn`: **0.2115**, `v1_itransformer`: **0.0989**, `v1_temporal_ir_net`: **0.0789**, `v1_tft_lite`: **0.1380**, `vsn_tcn_patch`: **0.0986**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT) (`reg_mae`)**: OOF MAE `5.113` → **OOT MAE `5.790`** (R² `0.7308`, High-Risk Recall `79.00%`) | Weights: `ir_hybrid`: **0.0741**, `ir_pinball`: **0.0869**, `ssm_gru_vsn`: **0.1583**, `st_sat_gnn`: **0.1938**, `v1_itransformer`: **0.0658**, `v1_temporal_ir_net`: **0.0645**, `v1_tft_lite`: **0.1086**, `vsn_tcn_patch`: **0.0666**, `lag_gbdt`: **0.1815**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT) (`nnls`)**: OOF MAE `5.091` → **OOT MAE `5.792`** (R² `0.7314`, High-Risk Recall `79.77%`) | Weights: `ir_hybrid`: **0.0000**, `ir_pinball`: **0.0749**, `ssm_gru_vsn`: **0.2406**, `st_sat_gnn`: **0.2736**, `v1_itransformer`: **0.0002**, `v1_temporal_ir_net`: **0.0055**, `v1_tft_lite`: **0.0755**, `vsn_tcn_patch`: **0.0000**, `lag_gbdt`: **0.3297**