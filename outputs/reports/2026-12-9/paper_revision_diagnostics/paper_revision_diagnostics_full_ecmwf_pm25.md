# Paper Revision Diagnostics Report (Zero-Retraining Peer-Review Audit)

> Generated: `2026-12-09T17:51:35.658007+00:00`
> Feature Set: `full_ecmwf` | Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`

## 1. Complete Dataset Audit (Table 1/2 Replacement)

| Partition | Stations | N | Day / Night | Date Range (UTC) | PM2.5 Mean ± SD | Median (IQR) | P95 | >=37.5 (%) | >75 (%) | >150 (%) | Cloud (%) | Imputed (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Train | 236 | 767,581 | 410,327 / 357,254 | `2021-04-29 18:00:00+00:00` .. `2025-12-31 18:00:00+00:00` | 24.887 ± 17.35 | 20.8 (18.6) | 54.6 | 17.072 | 1.417 | 0.14 | 4.532 | 0.0 |
| OOT 2026 | 202 | 157,462 | 81,494 / 75,968 | `2026-01-01 00:00:00+00:00` .. `2026-09-30 12:00:00+00:00` | 22.855 ± 18.625 | 18.3 (17.0) | 50.9 | 12.296 | 1.63 | 0.27 | 4.466 | 0.0 |

- **Station Overlap**: `{'train_unique_stations': 236, 'oot_unique_stations': 202, 'shared_stations': 182, 'brand_new_oot_only_stations': 20, 'brand_new_oot_only_rows': 4636, 'train_only_retired_stations': 54}`
- **weather_source Breakdown (Air4Thai)**: `{'openmeteo_ecmwf_ifs': 925043}`

### Per-Year Breakdown (Air4Thai)
| Year | Stations | N | PM2.5 Mean | Median | P95 | >=37.5 (%) | Cloud (%) | Imputed (%) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 2021 | 152 | 119,775 | 19.625 | 17.0 | 42.0 | 7.671 | 5.952 | 0.0 |
| 2022 | 188 | 153,413 | 27.066 | 25.0 | 50.0 | 19.406 | 3.998 | 0.0 |
| 2023 | 200 | 183,021 | 25.263 | 19.0 | 59.0 | 17.717 | 4.611 | 0.0 |
| 2024 | 172 | 161,561 | 26.053 | 21.8 | 57.8 | 19.285 | 3.823 | 0.0 |
| 2025 | 179 | 149,811 | 25.147 | 20.4 | 58.2 | 19.021 | 4.613 | 0.0 |
| 2026 | 202 | 157,462 | 22.855 | 18.3 | 50.9 | 12.296 | 4.466 | 0.0 |

## 2. Strict Spatio-Temporal Generalization (Unseen Station × Unseen Year 2026)

| Pipeline | Regime | Spatial OOF MAE (Unseen Stn) | Temporal OOT MAE (2026 Ens) | **Strict Spatio-Temporal MAE** | **Strict ST R²** | **Strict ST r** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `v1__itransformer` | `day_night_stitched` | 6.0891 | 6.2364 | **7.3032** | **0.5652** | 0.7537 |
| `v1__itransformer` | `single24h` | 6.0891 | 6.6521 | **7.8615** | **0.494** | 0.7138 |
| `v1__tabm` | `day_night_stitched` | 6.7889 | 7.5343 | **8.5857** | **0.4188** | 0.6542 |
| `v1__tabm` | `single24h` | 6.7889 | 7.46 | **8.5198** | **0.4135** | 0.6492 |
| `v1__temporal_ir_net` | `day_night_stitched` | 5.6013 | 6.0417 | **6.9901** | **0.6075** | 0.7819 |
| `v1__temporal_ir_net` | `single24h` | 5.6013 | 6.0981 | **7.0074** | **0.6177** | 0.7884 |
| `v1__tft_lite` | `day_night_stitched` | 5.9799 | 6.0927 | **7.1109** | **0.6152** | 0.7864 |
| `v1__tft_lite` | `single24h` | 5.9799 | 6.0718 | **7.2342** | **0.6071** | 0.7803 |
| `v2__ir_hybrid` | `day_night_stitched` | 5.509 | 5.9942 | **6.9581** | **0.6123** | 0.7842 |
| `v2__ir_hybrid` | `single24h` | 5.509 | 6.0238 | **6.9899** | **0.6073** | 0.7807 |
| `v2__ir_pinball` | `day_night_stitched` | 5.4563 | 5.9512 | **6.8418** | **0.6129** | 0.7842 |
| `v2__ir_pinball` | `single24h` | 5.4563 | 6.039 | **6.9584** | **0.6225** | 0.7902 |
| `v2__ssm_gru_vsn` | `day_night_stitched` | 5.6385 | 5.9568 | **6.9605** | **0.6136** | 0.7841 |
| `v2__ssm_gru_vsn` | `single24h` | 5.6385 | 6.1455 | **7.2199** | **0.5802** | 0.7625 |
| `v2__st_sat_gnn` | `day_night_stitched` | 5.453 | 5.9526 | **6.8686** | **0.6295** | 0.7952 |
| `v2__st_sat_gnn` | `single24h` | 5.453 | 5.9183 | **6.7926** | **0.6349** | 0.7988 |
| `v2__vsn_tcn_patch` | `day_night_stitched` | 5.9215 | 6.046 | **7.1143** | **0.6067** | 0.7804 |
| `v2__vsn_tcn_patch` | `single24h` | 5.9215 | 5.9434 | **6.9021** | **0.6168** | 0.7862 |

## 3. AQI Confusion Matrix, Extreme Events, Quantile Calibration & Southern Calibration

### Model: `hybrid_dl_lag_gbdt_nnls__day_night`
| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Very Good (0-15) | 60,441 | 43,800 | 87.32 | 63.28 | 73.38 |
| Good (15-25) | 45,235 | 59,265 | 50.39 | 66.02 | 57.16 |
| Moderate (25-37.5) | 32,425 | 32,339 | 54.49 | 54.34 | 54.41 |
| Unhealthy-Sens (37.5-75) | 16,788 | 19,926 | 56.78 | 67.39 | 61.63 |
| Unhealthy (>75) | 2,573 | 2,132 | 79.22 | 65.64 | 71.8 |

**Extreme Events**:
- `ge_37.5`: {'n': 19361, 'pct_of_oot': 12.296, 'obs_mean': 57.4, 'pred_mean': 48.67, 'mae': 12.797, 'rmse': 22.695, 'mean_bias': -8.726, 'recall_pct': 73.47, 'precision_pct': 64.49, 'f1_pct': 68.69}
- `ge_75.0`: {'n': 2573, 'pct_of_oot': 1.634, 'obs_mean': 117.63, 'pred_mean': 84.31, 'mae': 36.368, 'rmse': 54.132, 'mean_bias': -33.326, 'recall_pct': 65.64, 'precision_pct': 79.22, 'f1_pct': 71.8}
- `ge_150.0`: {'n': 427, 'pct_of_oot': 0.271, 'obs_mean': 206.56, 'pred_mean': 107.94, 'mae': 98.694, 'rmse': 115.235, 'mean_bias': -98.626, 'recall_pct': 6.32, 'precision_pct': 71.05, 'f1_pct': 11.61}
- **South Post-Hoc Calibration (OOF offset=0.106)**: Before MAE=`6.247` (R²=`-0.6064`, Bias=`5.1275`) -> After MAE=`6.1635` (R²=`-0.574`, Bias=`5.0216`)

### Model: `st_sat_gnn__single24h`
| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Very Good (0-15) | 60,441 | 48,984 | 83.5 | 67.68 | 74.76 |
| Good (15-25) | 45,235 | 53,594 | 50.45 | 59.78 | 54.72 |
| Moderate (25-37.5) | 32,425 | 31,317 | 52.53 | 50.74 | 51.62 |
| Unhealthy-Sens (37.5-75) | 16,788 | 21,034 | 52.76 | 66.11 | 58.69 |
| Unhealthy (>75) | 2,573 | 2,533 | 71.54 | 70.42 | 70.98 |

**Extreme Events**:
- `ge_37.5`: {'n': 19361, 'pct_of_oot': 12.296, 'obs_mean': 57.4, 'pred_mean': 50.01, 'mae': 13.087, 'rmse': 22.381, 'mean_bias': -7.391, 'recall_pct': 73.75, 'precision_pct': 60.59, 'f1_pct': 66.53}
- `ge_75.0`: {'n': 2573, 'pct_of_oot': 1.634, 'obs_mean': 117.63, 'pred_mean': 89.67, 'mae': 33.562, 'rmse': 51.32, 'mean_bias': -27.963, 'recall_pct': 70.42, 'precision_pct': 71.54, 'f1_pct': 70.98}
- `ge_150.0`: {'n': 427, 'pct_of_oot': 0.271, 'obs_mean': 206.56, 'pred_mean': 115.5, 'mae': 91.398, 'rmse': 109.721, 'mean_bias': -91.059, 'recall_pct': 8.2, 'precision_pct': 50.0, 'f1_pct': 14.08}
- **Quantile Calibration (80% PI)**: Coverage=`54.8%`, Mean Width=`11.316`, Pinball=`2.0349`
- **Upper-Quantile Alert Sweep (>=37.5)**: `[{'quantile': 0.5, 'high_risk_recall_pct': 73.75, 'high_risk_precision_pct': 60.59, 'high_risk_f1_pct': 66.53, 'false_alarm_rate_pct': 6.73}, {'quantile': 0.6, 'high_risk_recall_pct': 80.22, 'high_risk_precision_pct': 55.96, 'high_risk_f1_pct': 65.93, 'false_alarm_rate_pct': 8.85}, {'quantile': 0.7, 'high_risk_recall_pct': 85.35, 'high_risk_precision_pct': 51.72, 'high_risk_f1_pct': 64.41, 'false_alarm_rate_pct': 11.17}, {'quantile': 0.75, 'high_risk_recall_pct': 87.24, 'high_risk_precision_pct': 49.69, 'high_risk_f1_pct': 63.32, 'false_alarm_rate_pct': 12.38}, {'quantile': 0.8, 'high_risk_recall_pct': 89.13, 'high_risk_precision_pct': 47.95, 'high_risk_f1_pct': 62.35, 'false_alarm_rate_pct': 13.56}, {'quantile': 0.9, 'high_risk_recall_pct': 91.9, 'high_risk_precision_pct': 44.59, 'high_risk_f1_pct': 60.05, 'false_alarm_rate_pct': 16.01}]`

### Model: `st_sat_gnn__day_night`
| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Very Good (0-15) | 60,441 | 45,819 | 84.11 | 63.76 | 72.54 |
| Good (15-25) | 45,235 | 57,593 | 48.89 | 62.25 | 54.77 |
| Moderate (25-37.5) | 32,425 | 31,789 | 52.95 | 51.91 | 52.42 |
| Unhealthy-Sens (37.5-75) | 16,788 | 19,708 | 54.91 | 64.46 | 59.3 |
| Unhealthy (>75) | 2,573 | 2,553 | 72.62 | 72.06 | 72.34 |

**Extreme Events**:
- `ge_37.5`: {'n': 19361, 'pct_of_oot': 12.296, 'obs_mean': 57.4, 'pred_mean': 50.1, 'mae': 13.088, 'rmse': 22.328, 'mean_bias': -7.294, 'recall_pct': 72.07, 'precision_pct': 62.68, 'f1_pct': 67.05}
- `ge_75.0`: {'n': 2573, 'pct_of_oot': 1.634, 'obs_mean': 117.63, 'pred_mean': 91.01, 'mae': 33.347, 'rmse': 51.075, 'mean_bias': -26.625, 'recall_pct': 72.06, 'precision_pct': 72.62, 'f1_pct': 72.34}
- `ge_150.0`: {'n': 427, 'pct_of_oot': 0.271, 'obs_mean': 206.56, 'pred_mean': 118.34, 'mae': 88.751, 'rmse': 108.088, 'mean_bias': -88.226, 'recall_pct': 16.86, 'precision_pct': 60.0, 'f1_pct': 26.33}
- **Quantile Calibration (80% PI)**: Coverage=`52.47%`, Mean Width=`10.854`, Pinball=`2.0675`
- **Upper-Quantile Alert Sweep (>=37.5)**: `[{'quantile': 0.5, 'high_risk_recall_pct': 72.07, 'high_risk_precision_pct': 62.68, 'high_risk_f1_pct': 67.05, 'false_alarm_rate_pct': 6.02}, {'quantile': 0.6, 'high_risk_recall_pct': 78.53, 'high_risk_precision_pct': 58.31, 'high_risk_f1_pct': 66.93, 'false_alarm_rate_pct': 7.87}, {'quantile': 0.7, 'high_risk_recall_pct': 83.79, 'high_risk_precision_pct': 54.0, 'high_risk_f1_pct': 65.68, 'false_alarm_rate_pct': 10.0}, {'quantile': 0.75, 'high_risk_recall_pct': 85.83, 'high_risk_precision_pct': 51.89, 'high_risk_f1_pct': 64.68, 'false_alarm_rate_pct': 11.16}, {'quantile': 0.8, 'high_risk_recall_pct': 87.76, 'high_risk_precision_pct': 49.86, 'high_risk_f1_pct': 63.59, 'false_alarm_rate_pct': 12.38}, {'quantile': 0.9, 'high_risk_recall_pct': 90.85, 'high_risk_precision_pct': 46.15, 'high_risk_f1_pct': 61.21, 'false_alarm_rate_pct': 14.86}]`
- **South Post-Hoc Calibration (OOF offset=-0.514)**: Before MAE=`5.3786` (R²=`-0.3291`, Bias=`3.9439`) -> After MAE=`5.7516` (R²=`-0.4594`, Bias=`4.4583`)

### Model: `vsn_tcn_patch__single24h`
| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Very Good (0-15) | 60,441 | 42,882 | 84.97 | 60.29 | 70.53 |
| Good (15-25) | 45,235 | 61,523 | 47.93 | 65.19 | 55.25 |
| Moderate (25-37.5) | 32,425 | 33,395 | 52.63 | 54.2 | 53.4 |
| Unhealthy-Sens (37.5-75) | 16,788 | 17,447 | 57.04 | 59.27 | 58.13 |
| Unhealthy (>75) | 2,573 | 2,215 | 76.21 | 65.6 | 70.51 |

**Extreme Events**:
- `ge_37.5`: {'n': 19361, 'pct_of_oot': 12.296, 'obs_mean': 57.4, 'pred_mean': 47.6, 'mae': 13.689, 'rmse': 23.55, 'mean_bias': -9.803, 'recall_pct': 66.96, 'precision_pct': 65.94, 'f1_pct': 66.45}
- `ge_75.0`: {'n': 2573, 'pct_of_oot': 1.634, 'obs_mean': 117.63, 'pred_mean': 83.98, 'mae': 36.533, 'rmse': 55.392, 'mean_bias': -33.653, 'recall_pct': 65.6, 'precision_pct': 76.21, 'f1_pct': 70.51}
- `ge_150.0`: {'n': 427, 'pct_of_oot': 0.271, 'obs_mean': 206.56, 'pred_mean': 104.18, 'mae': 102.382, 'rmse': 119.384, 'mean_bias': -102.382, 'recall_pct': 0.47, 'precision_pct': 100.0, 'f1_pct': 0.93}
- **Quantile Calibration (80% PI)**: Coverage=`59.91%`, Mean Width=`12.665`, Pinball=`1.9941`
- **Upper-Quantile Alert Sweep (>=37.5)**: `[{'quantile': 0.5, 'high_risk_recall_pct': 66.96, 'high_risk_precision_pct': 65.94, 'high_risk_f1_pct': 66.45, 'false_alarm_rate_pct': 4.85}, {'quantile': 0.6, 'high_risk_recall_pct': 75.01, 'high_risk_precision_pct': 60.1, 'high_risk_f1_pct': 66.73, 'false_alarm_rate_pct': 6.98}, {'quantile': 0.7, 'high_risk_recall_pct': 81.72, 'high_risk_precision_pct': 54.56, 'high_risk_f1_pct': 65.43, 'false_alarm_rate_pct': 9.54}, {'quantile': 0.75, 'high_risk_recall_pct': 84.62, 'high_risk_precision_pct': 52.09, 'high_risk_f1_pct': 64.48, 'false_alarm_rate_pct': 10.91}, {'quantile': 0.8, 'high_risk_recall_pct': 87.16, 'high_risk_precision_pct': 49.58, 'high_risk_f1_pct': 63.21, 'false_alarm_rate_pct': 12.42}, {'quantile': 0.9, 'high_risk_recall_pct': 91.22, 'high_risk_precision_pct': 45.11, 'high_risk_f1_pct': 60.37, 'false_alarm_rate_pct': 15.56}]`

## 4. ST-SatGNN Upwind Graph Counterfactual Ablation & Wind Alignment

### Regime: `single24h` (N=157,462)
| Graph Condition | MAE | ΔMAE vs True | R² | ΔR² vs True |
| :--- | :---: | :---: | :---: | :---: |
| `true_graph` | 5.9183 | +0.0000 | 0.707 | +0.0000 |
| `random_neighbors` | 6.6394 | +0.7211 | 0.6397 | -0.0673 |
| `flipped_azimuth` | 5.9513 | +0.0330 | 0.7027 | -0.0043 |
| `zero_elev_diff` | 5.9155 | -0.0028 | 0.7071 | +0.0001 |
| `no_neighbors` | 6.1555 | +0.2372 | 0.6961 | -0.0109 |

**Wind-Alignment Attention Weights**:
- `all_wind_ge_0.5ms`: {'n_upwind_edges': 249894, 'n_crosswind_edges': 275205, 'n_downwind_edges': 261365, 'mean_attn_upwind': 0.18511, 'mean_attn_crosswind': 0.18872, 'mean_attn_downwind': 0.19088, 'upwind_minus_downwind': -0.00577, 'upwind_over_downwind_ratio': 0.9698, 'welch_t_stat': -34.051, 'welch_p_value': 7.623e-254, 'pearson_r_cos_vs_attn': -0.0395}
- `moderate_wind_ge_2.5ms`: {'n_upwind_edges': 86494, 'n_crosswind_edges': 100233, 'n_downwind_edges': 91780, 'mean_attn_upwind': 0.18501, 'mean_attn_crosswind': 0.18948, 'mean_attn_downwind': 0.19108, 'upwind_minus_downwind': -0.00607, 'upwind_over_downwind_ratio': 0.9682, 'welch_t_stat': -21.256, 'welch_p_value': 3.857e-100, 'pearson_r_cos_vs_attn': -0.0421}

### Regime: `day` (N=81,494)
| Graph Condition | MAE | ΔMAE vs True | R² | ΔR² vs True |
| :--- | :---: | :---: | :---: | :---: |
| `true_graph` | 5.8914 | +0.0000 | 0.7249 | +0.0000 |
| `random_neighbors` | 7.8058 | +1.9144 | 0.5467 | -0.1782 |
| `flipped_azimuth` | 5.9244 | +0.0330 | 0.7224 | -0.0025 |
| `zero_elev_diff` | 5.8862 | -0.0052 | 0.7265 | +0.0016 |
| `no_neighbors` | 6.0766 | +0.1852 | 0.7143 | -0.0106 |

**Wind-Alignment Attention Weights**:
- `all_wind_ge_0.5ms`: {'n_upwind_edges': 132151, 'n_crosswind_edges': 143822, 'n_downwind_edges': 136597, 'mean_attn_upwind': 0.18339, 'mean_attn_crosswind': 0.18757, 'mean_attn_downwind': 0.1897, 'upwind_minus_downwind': -0.0063, 'upwind_over_downwind_ratio': 0.9668, 'welch_t_stat': -27.186, 'welch_p_value': 1.574e-162, 'pearson_r_cos_vs_attn': -0.0438}
- `moderate_wind_ge_2.5ms`: {'n_upwind_edges': 46596, 'n_crosswind_edges': 53685, 'n_downwind_edges': 48654, 'mean_attn_upwind': 0.18223, 'mean_attn_crosswind': 0.18984, 'mean_attn_downwind': 0.19158, 'upwind_minus_downwind': -0.00935, 'upwind_over_downwind_ratio': 0.9512, 'welch_t_stat': -23.617, 'welch_p_value': 5.816e-123, 'pearson_r_cos_vs_attn': -0.0644}

### Regime: `night` (N=75,968)
| Graph Condition | MAE | ΔMAE vs True | R² | ΔR² vs True |
| :--- | :---: | :---: | :---: | :---: |
| `true_graph` | 6.0183 | +0.0000 | 0.6877 | +0.0000 |
| `random_neighbors` | 7.6357 | +1.6174 | 0.5187 | -0.1690 |
| `flipped_azimuth` | 6.0443 | +0.0260 | 0.6839 | -0.0038 |
| `zero_elev_diff` | 6.0142 | -0.0041 | 0.6889 | +0.0012 |
| `no_neighbors` | 6.1841 | +0.1658 | 0.6751 | -0.0126 |

**Wind-Alignment Attention Weights**:
- `all_wind_ge_0.5ms`: {'n_upwind_edges': 117743, 'n_crosswind_edges': 131383, 'n_downwind_edges': 124768, 'mean_attn_upwind': 0.18253, 'mean_attn_crosswind': 0.19122, 'mean_attn_downwind': 0.1951, 'upwind_minus_downwind': -0.01257, 'upwind_over_downwind_ratio': 0.9356, 'welch_t_stat': -46.569, 'welch_p_value': 0.0, 'pearson_r_cos_vs_attn': -0.0791}
- `moderate_wind_ge_2.5ms`: {'n_upwind_edges': 39898, 'n_crosswind_edges': 46548, 'n_downwind_edges': 43126, 'mean_attn_upwind': 0.1798, 'mean_attn_crosswind': 0.19104, 'mean_attn_downwind': 0.1962, 'upwind_minus_downwind': -0.0164, 'upwind_over_downwind_ratio': 0.9164, 'welch_t_stat': -37.254, 'welch_p_value': 2.901e-301, 'pearson_r_cos_vs_attn': -0.1079}

## 5. External Cross-Network Zero-Shot Validation (Air4Thai -> AirGradient OOT 2026)

- AirGradient OOT N=`178044`, Stations=`227`, Obs Mean=`26.679`

- `st_sat_gnn__single24h`: All={'n': 178044, 'mae': 12.9049, 'rmse': 24.2858, 'r2': 0.548, 'pearson_r': 0.772, 'mean_bias': -2.184, 'aqi_acc_pct': 52.96, 'high_risk_recall_pct': 50.34, 'high_risk_precision_pct': 75.05} | Day={'n': 89066, 'mae': 13.6875, 'rmse': 26.8792, 'r2': 0.5397, 'pearson_r': 0.7886, 'mean_bias': -3.7065, 'aqi_acc_pct': 52.9, 'high_risk_recall_pct': 48.4, 'high_risk_precision_pct': 76.39} | Night={'n': 88978, 'mae': 12.1215, 'rmse': 21.3771, 'r2': 0.5586, 'pearson_r': 0.7601, 'mean_bias': -0.66, 'aqi_acc_pct': 53.02, 'high_risk_recall_pct': 52.49, 'high_risk_precision_pct': 73.73}
- `vsn_tcn_patch__single24h`: All={'n': 178044, 'mae': 13.2769, 'rmse': 25.5156, 'r2': 0.5011, 'pearson_r': 0.7563, 'mean_bias': -3.0913, 'aqi_acc_pct': 50.69, 'high_risk_recall_pct': 44.01, 'high_risk_precision_pct': 78.7} | Day={'n': 89066, 'mae': 14.1803, 'rmse': 28.3838, 'r2': 0.4867, 'pearson_r': 0.7723, 'mean_bias': -4.6008, 'aqi_acc_pct': 50.3, 'high_risk_recall_pct': 41.97, 'high_risk_precision_pct': 79.58} | Night={'n': 88978, 'mae': 12.3725, 'rmse': 22.2778, 'r2': 0.5206, 'pearson_r': 0.746, 'mean_bias': -1.5804, 'aqi_acc_pct': 51.08, 'high_risk_recall_pct': 46.28, 'high_risk_precision_pct': 77.82}
- `ir_pinball__single24h`: All={'n': 178044, 'mae': 13.1196, 'rmse': 24.9911, 'r2': 0.5214, 'pearson_r': 0.7518, 'mean_bias': -2.578, 'aqi_acc_pct': 51.89, 'high_risk_recall_pct': 50.03, 'high_risk_precision_pct': 75.31} | Day={'n': 89066, 'mae': 13.9215, 'rmse': 27.6516, 'r2': 0.5129, 'pearson_r': 0.7673, 'mean_bias': -4.053, 'aqi_acc_pct': 51.94, 'high_risk_recall_pct': 48.39, 'high_risk_precision_pct': 76.44} | Night={'n': 88978, 'mae': 12.3169, 'rmse': 22.0082, 'r2': 0.5321, 'pearson_r': 0.7408, 'mean_bias': -1.1016, 'aqi_acc_pct': 51.83, 'high_risk_recall_pct': 51.86, 'high_risk_precision_pct': 74.16}
