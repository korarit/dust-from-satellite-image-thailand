# 🚀 Next-Gen v2 Master Leaderboard (PM25) — All 5 Directions + Hybrid DL/GBDT Stacks

> Generated: `2026-12-16T13:12:14.106339+00:00`
> Sources aggregated (10): `v1_temporal_ir_net, v1_tabm, v1_itransformer, v1_tft_lite, ir_pinball, ir_hybrid, vsn_tcn_patch, ssm_gru_vsn, lag_gbdt, st_sat_gnn`

## 1. Head-to-Head Leaderboard (Sorted by OOT All MAE)

| Feature Set | Provider | Model | Regime | Loss | OOF MAE | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) | Fit (s) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT) | **Day/Night Split** | `nnls` | 5.076 | **5.903** | **0.7295** | 5.827 | 5.986 | 62.15 | 82.69 | 0.827 | 0.0 |
| `full_ecmwf` | Air4Thai | Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT) | **Day/Night Split** | `reg_mae` | 5.090 | **5.907** | **0.7231** | 5.830 | 5.990 | 62.16 | 81.30 | 0.817 | 0.0 |
| `full_ecmwf` | Air4Thai | v1+v2 All-DL RegBlend (8 DL) | **Day/Night Split** | `reg_mae` | 5.129 | **5.999** | **0.7131** | 5.915 | 6.090 | 61.70 | 80.34 | 0.870 | 0.0 |
| `full_ecmwf` | Air4Thai | v2 DL-Only RegBlend (5 DL) | **Day/Night Split** | `reg_mae` | 5.167 | **6.041** | **0.7045** | 5.985 | 6.102 | 61.60 | 79.81 | 0.874 | 0.0 |
| `full_ecmwf` | Air4Thai | v2 DL-Only RegBlend (2 DL) | **Single 24h** | `reg_mae` | 5.575 | **6.121** | **0.6935** | 6.114 | 6.128 | 60.96 | 76.90 | 0.546 | 0.0 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 03. iTransformer (Inverted Variate-Token) | **Day/Night Split** | `tweedie` | 6.107 | **6.130** | **0.7005** | 5.968 | 6.304 | 61.10 | 79.77 | 0.023 | 3376.1 |
| `full_ecmwf` | Air4Thai | v1+v2 All-DL RegBlend (3 DL) | **Single 24h** | `reg_mae` | 5.476 | **6.157** | **0.6981** | 6.145 | 6.170 | 60.55 | 76.75 | 0.681 | 0.0 |
| `full_ecmwf` | Air4Thai | 08. Spatio-Temporal Satellite GNN (ST-SatGNN) | **Day/Night Split** | `pinball` | 5.427 | **6.165** | **0.7050** | 6.095 | 6.241 | 61.12 | 80.22 | 0.738 | 2260.3 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) | **Day/Night Split** | `tweedie` | 5.613 | **6.207** | **0.6966** | 6.092 | 6.331 | 60.30 | 78.56 | 0.594 | 3188.6 |
| `full_ecmwf` | Air4Thai | 06. Cloud-Gated Selective-SSM / GRU + VSN | **Day/Night Split** | `pinball` | 5.547 | **6.234** | **0.6948** | 6.155 | 6.319 | 60.02 | 78.55 | 0.687 | 9766.0 |
| `full_ecmwf` | Air4Thai | 05. VSN-TCN-Patch Hybrid (VSN + TCN + PatchAttn + IMHA) | **Day/Night Split** | `pinball` | 5.861 | **6.239** | **0.6841** | 6.197 | 6.283 | 60.04 | 76.86 | 0.378 | 5943.6 |
| `full_ecmwf` | Air4Thai | 01c. Temporal IR-Net (Hybrid Huber+Tweedie + Reg) | **Day/Night Split** | `hybrid` | 5.684 | **6.240** | **0.6456** | 6.142 | 6.346 | 60.70 | 77.84 | 0.556 | 773.0 |
| `full_ecmwf` | Air4Thai | 01b. Temporal IR-Net (Pinball P10/P50/P90 + Reg) | **Day/Night Split** | `pinball` | 5.725 | **6.250** | **0.6693** | 6.213 | 6.289 | 60.25 | 79.25 | 0.525 | 785.7 |
| `full_ecmwf` | Air4Thai | 07. 48h Lag-Enriched GBDT (XGB+LGB Tweedie/L1) | **Day/Night Split** | `tweedie+l1` | 5.406 | **6.330** | **0.7093** | 6.269 | 6.396 | 59.68 | 83.28 | 0.924 | 2596.2 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) | **Day/Night Split** | `pinball` | 5.940 | **6.378** | **0.6907** | 6.212 | 6.555 | 58.54 | 78.42 | 0.438 | 4490.6 |
| `full_ecmwf` | Air4Thai | [v1 Ref] 02. TabM (BatchEnsemble k=32 + PLE) | **Day/Night Split** | `tweedie` | 6.285 | **7.380** | **0.5995** | 7.227 | 7.545 | 53.95 | 73.56 | 1.095 | 1805.4 |

## 2. Cross-Family Meta-Stack Weights (Fit Strictly on OOF)

- **`full_ecmwf` | `Air4Thai` | Day/Night Split | v2 DL-Only RegBlend (5 DL) (`reg_mae`)**: OOF MAE `5.167` → **OOT MAE `6.041`** (R² `0.7045`, High-Risk Recall `79.81%`) | Weights: `ir_hybrid`: **0.1460**, `ir_pinball`: **0.1298**, `ssm_gru_vsn`: **0.2552**, `st_sat_gnn`: **0.2744**, `vsn_tcn_patch`: **0.1946**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | v1+v2 All-DL RegBlend (8 DL) (`reg_mae`)**: OOF MAE `5.129` → **OOT MAE `5.999`** (R² `0.7131`, High-Risk Recall `80.34%`) | Weights: `ir_hybrid`: **0.0769**, `ir_pinball`: **0.0552**, `ssm_gru_vsn`: **0.1844**, `st_sat_gnn`: **0.2093**, `v1_itransformer`: **0.1159**, `v1_temporal_ir_net`: **0.1167**, `v1_tft_lite`: **0.1154**, `vsn_tcn_patch`: **0.1261**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT) (`reg_mae`)**: OOF MAE `5.090` → **OOT MAE `5.907`** (R² `0.7231`, High-Risk Recall `81.30%`) | Weights: `ir_hybrid`: **0.0597**, `ir_pinball`: **0.0371**, `ssm_gru_vsn`: **0.1622**, `st_sat_gnn`: **0.1919**, `v1_itransformer`: **0.0862**, `v1_temporal_ir_net`: **0.1028**, `v1_tft_lite`: **0.0870**, `vsn_tcn_patch`: **0.0950**, `lag_gbdt`: **0.1781**
- **`full_ecmwf` | `Air4Thai` | Day/Night Split | Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT) (`nnls`)**: OOF MAE `5.076` → **OOT MAE `5.903`** (R² `0.7295`, High-Risk Recall `82.69%`) | Weights: `ir_hybrid`: **0.0000**, `ir_pinball`: **0.0000**, `ssm_gru_vsn`: **0.1519**, `st_sat_gnn`: **0.3425**, `v1_itransformer`: **0.0119**, `v1_temporal_ir_net`: **0.0471**, `v1_tft_lite`: **0.0533**, `vsn_tcn_patch`: **0.0000**, `lag_gbdt`: **0.3933**
- **`full_ecmwf` | `Air4Thai` | Single 24h | v2 DL-Only RegBlend (2 DL) (`reg_mae`)**: OOF MAE `5.575` → **OOT MAE `6.121`** (R² `0.6935`, High-Risk Recall `76.90%`) | Weights: `ir_hybrid`: **0.4725**, `ir_pinball`: **0.5275**
- **`full_ecmwf` | `Air4Thai` | Single 24h | v1+v2 All-DL RegBlend (3 DL) (`reg_mae`)**: OOF MAE `5.476` → **OOT MAE `6.157`** (R² `0.6981`, High-Risk Recall `76.75%`) | Weights: `ir_hybrid`: **0.2862**, `ir_pinball`: **0.3434**, `v1_temporal_ir_net`: **0.3704**