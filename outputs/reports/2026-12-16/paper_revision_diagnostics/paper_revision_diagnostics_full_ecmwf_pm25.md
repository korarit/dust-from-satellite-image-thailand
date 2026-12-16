# Paper Revision Diagnostics Report (Zero-Retraining Peer-Review Audit)

> Generated: `2026-12-16T13:32:03.201559+00:00`
> Feature Set: `full_ecmwf` | Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix_enriched.parquet`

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
| `v1__itransformer` | `day_night_stitched` | — | 6.1297 | **7.2217** | **0.603** | 0.7943 |
| `v1__tabm` | `day_night_stitched` | — | 7.3804 | **8.3393** | **0.5056** | 0.7399 |
| `v1__temporal_ir_net` | `day_night_stitched` | 5.6056 | 6.2072 | **7.1511** | **0.6155** | 0.7964 |
| `v1__temporal_ir_net` | `single24h` | 5.6056 | 6.3302 | **7.2678** | **0.62** | 0.7972 |
| `v1__tft_lite` | `day_night_stitched` | — | 6.3777 | **7.5162** | **0.5902** | 0.7871 |
| `v2__ir_hybrid` | `day_night_stitched` | 5.7845 | 6.2405 | **7.1371** | **0.5751** | 0.7622 |
| `v2__ir_hybrid` | `single24h` | 5.7845 | 6.2517 | **7.1611** | **0.6069** | 0.7852 |
| `v2__ir_pinball` | `day_night_stitched` | 5.6651 | 6.2498 | **7.1412** | **0.592** | 0.7765 |
| `v2__ir_pinball` | `single24h` | 5.6651 | 6.0917 | **7.1219** | **0.6075** | 0.7856 |
| `v2__ssm_gru_vsn` | `day_night_stitched` | — | 6.2342 | **7.2057** | **0.6224** | 0.8013 |
| `v2__st_sat_gnn` | `day_night_stitched` | — | 6.1655 | **7.0176** | **0.6328** | 0.8119 |
| `v2__vsn_tcn_patch` | `day_night_stitched` | — | 6.2387 | **7.3219** | **0.589** | 0.7779 |

## 3. AQI Confusion Matrix, Extreme Events, Quantile Calibration & Southern Calibration

### Model: `hybrid_dl_lag_gbdt_nnls__day_night`
| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Very Good (0-15) | 60,441 | 44,693 | 88.01 | 65.08 | 74.83 |
| Good (15-25) | 45,235 | 55,414 | 51.65 | 63.28 | 56.88 |
| Moderate (25-37.5) | 32,425 | 29,951 | 53.09 | 49.04 | 50.99 |
| Unhealthy-Sens (37.5-75) | 16,788 | 24,215 | 50.98 | 73.53 | 60.22 |
| Unhealthy (>75) | 2,573 | 3,189 | 66.51 | 82.43 | 73.62 |

**Extreme Events**:
- `ge_37.5`: {'n': 19361, 'pct_of_oot': 12.296, 'obs_mean': 57.4, 'pred_mean': 54.46, 'mae': 11.808, 'rmse': 20.19, 'mean_bias': -2.935, 'recall_pct': 81.86, 'precision_pct': 57.83, 'f1_pct': 67.78}
- `ge_75.0`: {'n': 2573, 'pct_of_oot': 1.634, 'obs_mean': 117.63, 'pred_mean': 100.65, 'mae': 27.377, 'rmse': 44.213, 'mean_bias': -16.986, 'recall_pct': 82.43, 'precision_pct': 66.51, 'f1_pct': 73.62}
- `ge_150.0`: {'n': 427, 'pct_of_oot': 0.271, 'obs_mean': 206.56, 'pred_mean': 132.66, 'mae': 73.934, 'rmse': 95.406, 'mean_bias': -73.905, 'recall_pct': 22.01, 'precision_pct': 70.15, 'f1_pct': 33.51}
- **South Post-Hoc Calibration (OOF offset=0.109)**: Before MAE=`5.7782` (R²=`-0.3912`, Bias=`4.5418`) -> After MAE=`5.6958` (R²=`-0.3617`, Bias=`4.4331`)

### Model: `st_sat_gnn__day_night`
| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Very Good (0-15) | 60,441 | 48,189 | 83.99 | 66.96 | 74.52 |
| Good (15-25) | 45,235 | 53,604 | 50.05 | 59.31 | 54.28 |
| Moderate (25-37.5) | 32,425 | 29,026 | 51.98 | 46.53 | 49.1 |
| Unhealthy-Sens (37.5-75) | 16,788 | 23,339 | 51.05 | 70.97 | 59.39 |
| Unhealthy (>75) | 2,573 | 3,304 | 64.32 | 82.59 | 72.32 |

**Extreme Events**:
- `ge_37.5`: {'n': 19361, 'pct_of_oot': 12.296, 'obs_mean': 57.4, 'pred_mean': 54.74, 'mae': 12.509, 'rmse': 20.585, 'mean_bias': -2.654, 'recall_pct': 80.01, 'precision_pct': 58.14, 'f1_pct': 67.35}
- `ge_75.0`: {'n': 2573, 'pct_of_oot': 1.634, 'obs_mean': 117.63, 'pred_mean': 103.01, 'mae': 26.978, 'rmse': 42.857, 'mean_bias': -14.622, 'recall_pct': 82.59, 'precision_pct': 64.32, 'f1_pct': 72.32}
- `ge_150.0`: {'n': 427, 'pct_of_oot': 0.271, 'obs_mean': 206.56, 'pred_mean': 140.94, 'mae': 66.177, 'rmse': 89.747, 'mean_bias': -65.624, 'recall_pct': 47.54, 'precision_pct': 67.67, 'f1_pct': 55.85}
- **Quantile Calibration (80% PI)**: Coverage=`53.03%`, Mean Width=`11.525`, Pinball=`2.1225`
- **Split-Conformal CQR (OOF q_hat=2.853)**: Coverage `53.03%` -> **`76.55%`** | Width `11.525` -> `17.231`
- **Upper-Quantile Alert Sweep (>=37.5)**: `[{'quantile': 0.5, 'high_risk_recall_pct': 80.01, 'high_risk_precision_pct': 58.14, 'high_risk_f1_pct': 67.35, 'false_alarm_rate_pct': 8.08}, {'quantile': 0.6, 'high_risk_recall_pct': 84.79, 'high_risk_precision_pct': 54.14, 'high_risk_f1_pct': 66.09, 'false_alarm_rate_pct': 10.07}, {'quantile': 0.7, 'high_risk_recall_pct': 88.53, 'high_risk_precision_pct': 50.28, 'high_risk_f1_pct': 64.13, 'false_alarm_rate_pct': 12.27}, {'quantile': 0.75, 'high_risk_recall_pct': 90.06, 'high_risk_precision_pct': 48.49, 'high_risk_f1_pct': 63.04, 'false_alarm_rate_pct': 13.41}, {'quantile': 0.8, 'high_risk_recall_pct': 91.41, 'high_risk_precision_pct': 46.8, 'high_risk_f1_pct': 61.9, 'false_alarm_rate_pct': 14.57}, {'quantile': 0.9, 'high_risk_recall_pct': 93.51, 'high_risk_precision_pct': 43.51, 'high_risk_f1_pct': 59.39, 'false_alarm_rate_pct': 17.02}]`
- **South Post-Hoc Calibration (OOF offset=-0.468)**: Before MAE=`5.4966` (R²=`-0.3585`, Bias=`4.114`) -> After MAE=`5.8427` (R²=`-0.4811`, Bias=`4.5815`)

## 4. ST-SatGNN Upwind Graph Counterfactual Ablation & Wind Alignment

### Regime: `day` (N=81,494)
| Graph Condition | MAE | ΔMAE vs True | R² | ΔR² vs True |
| :--- | :---: | :---: | :---: | :---: |
| `true_graph` | 6.095 | +0.0000 | 0.7204 | +0.0000 |
| `random_neighbors` | 7.2574 | +1.1624 | 0.5931 | -0.1273 |
| `flipped_azimuth` | 6.1524 | +0.0574 | 0.7142 | -0.0062 |
| `zero_elev_diff` | 6.0991 | +0.0041 | 0.7203 | -0.0001 |
| `no_neighbors` | 6.165 | +0.0700 | 0.709 | -0.0114 |

**Wind-Alignment Attention Weights**:
- `all_wind_ge_0.5ms`: {'n_upwind_edges': 132151, 'n_crosswind_edges': 143822, 'n_downwind_edges': 136597, 'mean_attn_upwind': 0.18804, 'mean_attn_crosswind': 0.18783, 'mean_attn_downwind': 0.18492, 'upwind_minus_downwind': 0.00311, 'upwind_over_downwind_ratio': 1.0168, 'welch_t_stat': 13.205, 'welch_p_value': 8.442e-40, 'pearson_r_cos_vs_attn': 0.0212}
- `moderate_wind_ge_2.5ms`: {'n_upwind_edges': 46596, 'n_crosswind_edges': 53685, 'n_downwind_edges': 48654, 'mean_attn_upwind': 0.18975, 'mean_attn_crosswind': 0.18981, 'mean_attn_downwind': 0.18441, 'upwind_minus_downwind': 0.00534, 'upwind_over_downwind_ratio': 1.029, 'welch_t_stat': 13.335, 'welch_p_value': 1.58e-40, 'pearson_r_cos_vs_attn': 0.0346}

### Regime: `night` (N=75,968)
| Graph Condition | MAE | ΔMAE vs True | R² | ΔR² vs True |
| :--- | :---: | :---: | :---: | :---: |
| `true_graph` | 6.2411 | +0.0000 | 0.6889 | +0.0000 |
| `random_neighbors` | 7.3325 | +1.0914 | 0.5636 | -0.1253 |
| `flipped_azimuth` | 6.2999 | +0.0588 | 0.6835 | -0.0054 |
| `zero_elev_diff` | 6.2464 | +0.0053 | 0.6871 | -0.0018 |
| `no_neighbors` | 6.5203 | +0.2792 | 0.6739 | -0.0150 |

**Wind-Alignment Attention Weights**:
- `all_wind_ge_0.5ms`: {'n_upwind_edges': 117743, 'n_crosswind_edges': 131383, 'n_downwind_edges': 124768, 'mean_attn_upwind': 0.18391, 'mean_attn_crosswind': 0.19423, 'mean_attn_downwind': 0.19063, 'upwind_minus_downwind': -0.00672, 'upwind_over_downwind_ratio': 0.9647, 'welch_t_stat': -24.732, 'welch_p_value': 7.197e-135, 'pearson_r_cos_vs_attn': -0.0415}
- `moderate_wind_ge_2.5ms`: {'n_upwind_edges': 39898, 'n_crosswind_edges': 46548, 'n_downwind_edges': 43126, 'mean_attn_upwind': 0.18089, 'mean_attn_crosswind': 0.19545, 'mean_attn_downwind': 0.19042, 'upwind_minus_downwind': -0.00953, 'upwind_over_downwind_ratio': 0.9499, 'welch_t_stat': -21.383, 'welch_p_value': 3.635e-101, 'pearson_r_cos_vs_attn': -0.06}

## 5. External Cross-Network Zero-Shot Validation (Air4Thai -> AirGradient OOT 2026)

- AirGradient OOT N=`178044`, Stations=`227`, Obs Mean=`26.679`

- `ir_pinball__single24h`: All={'n': 178044, 'mae': 12.8118, 'rmse': 23.771, 'r2': 0.567, 'pearson_r': 0.7728, 'mean_bias': -1.9453, 'aqi_acc_pct': 52.8, 'high_risk_recall_pct': 52.3, 'high_risk_precision_pct': 75.92} | Day={'n': 89066, 'mae': 13.5858, 'rmse': 26.3124, 'r2': 0.5589, 'pearson_r': 0.7877, 'mean_bias': -3.438, 'aqi_acc_pct': 52.5, 'high_risk_recall_pct': 50.51, 'high_risk_precision_pct': 76.95} | Night={'n': 88978, 'mae': 12.0371, 'rmse': 20.9201, 'r2': 0.5772, 'pearson_r': 0.7646, 'mean_bias': -0.4511, 'aqi_acc_pct': 53.1, 'high_risk_recall_pct': 54.29, 'high_risk_precision_pct': 74.88}
