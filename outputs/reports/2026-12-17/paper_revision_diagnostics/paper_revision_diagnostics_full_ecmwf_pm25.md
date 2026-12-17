# Paper Revision Diagnostics Report (Zero-Retraining Peer-Review Audit)

> Generated: `2026-12-17T14:50:20.433331+00:00`
> Feature Set: `full_ecmwf` | Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix_enriched_v2.parquet`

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
| `v1__itransformer` | `day_night_stitched` | — | 6.075 | **7.1641** | **0.6102** | 0.7911 |
| `v1__tabm` | `day_night_stitched` | — | 7.2272 | **8.1639** | **0.4988** | 0.7164 |
| `v1__temporal_ir_net` | `day_night_stitched` | — | 6.0157 | **6.9265** | **0.6407** | 0.8063 |
| `v1__tft_lite` | `day_night_stitched` | — | 6.1083 | **7.1964** | **0.6101** | 0.7925 |
| `v2__ir_hybrid` | `day_night_stitched` | — | 5.9992 | **6.9531** | **0.6291** | 0.799 |
| `v2__ir_pinball` | `day_night_stitched` | — | 6.0017 | **6.9687** | **0.6373** | 0.8074 |
| `v2__ssm_gru_vsn` | `day_night_stitched` | — | 5.9883 | **7.0207** | **0.633** | 0.8009 |
| `v2__st_sat_gnn` | `day_night_stitched` | — | 6.0772 | **6.9602** | **0.6404** | 0.8103 |
| `v2__vsn_tcn_patch` | `day_night_stitched` | — | 6.0237 | **7.1089** | **0.6185** | 0.7948 |

## 3. AQI Confusion Matrix, Extreme Events, Quantile Calibration & Southern Calibration

### Model: `hybrid_dl_lag_gbdt_nnls__day_night`
| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Very Good (0-15) | 60,441 | 42,657 | 88.42 | 62.4 | 73.17 |
| Good (15-25) | 45,235 | 58,055 | 50.7 | 65.07 | 56.99 |
| Moderate (25-37.5) | 32,425 | 31,117 | 53.79 | 51.62 | 52.69 |
| Unhealthy-Sens (37.5-75) | 16,788 | 22,804 | 53.03 | 72.04 | 61.09 |
| Unhealthy (>75) | 2,573 | 2,829 | 70.41 | 77.42 | 73.75 |

**Extreme Events**:
- `ge_37.5`: {'n': 19361, 'pct_of_oot': 12.296, 'obs_mean': 57.4, 'pred_mean': 52.6, 'mae': 11.787, 'rmse': 20.529, 'mean_bias': -4.795, 'recall_pct': 79.45, 'precision_pct': 60.01, 'f1_pct': 68.37}
- `ge_75.0`: {'n': 2573, 'pct_of_oot': 1.634, 'obs_mean': 117.63, 'pred_mean': 94.69, 'mae': 29.456, 'rmse': 46.64, 'mean_bias': -22.947, 'recall_pct': 77.42, 'precision_pct': 70.41, 'f1_pct': 73.75}
- `ge_150.0`: {'n': 427, 'pct_of_oot': 0.271, 'obs_mean': 206.56, 'pred_mean': 125.09, 'mae': 81.574, 'rmse': 100.753, 'mean_bias': -81.472, 'recall_pct': 9.6, 'precision_pct': 50.62, 'f1_pct': 16.14}
- **South Post-Hoc Calibration (OOF offset=0.255)**: Before MAE=`5.7017` (R²=`-0.3761`, Bias=`4.4257`) -> After MAE=`5.5143` (R²=`-0.31`, Bias=`4.1706`)

### Model: `st_sat_gnn__day_night`
| AQI Class | Support | Predicted | Precision (%) | Recall (%) | F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Very Good (0-15) | 60,441 | 45,074 | 84.17 | 62.77 | 71.91 |
| Good (15-25) | 45,235 | 57,080 | 48.35 | 61.01 | 53.94 |
| Moderate (25-37.5) | 32,425 | 29,975 | 52.68 | 48.7 | 50.62 |
| Unhealthy-Sens (37.5-75) | 16,788 | 22,366 | 52.81 | 70.36 | 60.34 |
| Unhealthy (>75) | 2,573 | 2,967 | 67.58 | 77.92 | 72.38 |

**Extreme Events**:
- `ge_37.5`: {'n': 19361, 'pct_of_oot': 12.296, 'obs_mean': 57.4, 'pred_mean': 53.55, 'mae': 12.333, 'rmse': 20.849, 'mean_bias': -3.847, 'recall_pct': 78.54, 'precision_pct': 60.02, 'f1_pct': 68.04}
- `ge_75.0`: {'n': 2573, 'pct_of_oot': 1.634, 'obs_mean': 117.63, 'pred_mean': 99.18, 'mae': 29.107, 'rmse': 45.405, 'mean_bias': -18.457, 'recall_pct': 77.92, 'precision_pct': 67.58, 'f1_pct': 72.38}
- `ge_150.0`: {'n': 427, 'pct_of_oot': 0.271, 'obs_mean': 206.56, 'pred_mean': 133.37, 'mae': 73.888, 'rmse': 95.429, 'mean_bias': -73.196, 'recall_pct': 34.89, 'precision_pct': 58.89, 'f1_pct': 43.82}
- **Quantile Calibration (80% PI)**: Coverage=`53.41%`, Mean Width=`11.616`, Pinball=`2.0859`
- **Split-Conformal CQR (OOF q_hat=2.75)**: Coverage `53.41%` -> **`76.2%`** | Width `11.616` -> `17.117`
- **Upper-Quantile Alert Sweep (>=37.5)**: `[{'quantile': 0.5, 'high_risk_recall_pct': 78.54, 'high_risk_precision_pct': 60.02, 'high_risk_f1_pct': 68.04, 'false_alarm_rate_pct': 7.33}, {'quantile': 0.6, 'high_risk_recall_pct': 83.93, 'high_risk_precision_pct': 55.38, 'high_risk_f1_pct': 66.73, 'false_alarm_rate_pct': 9.48}, {'quantile': 0.7, 'high_risk_recall_pct': 87.89, 'high_risk_precision_pct': 50.98, 'high_risk_f1_pct': 64.53, 'false_alarm_rate_pct': 11.85}, {'quantile': 0.75, 'high_risk_recall_pct': 89.58, 'high_risk_precision_pct': 48.92, 'high_risk_f1_pct': 63.28, 'false_alarm_rate_pct': 13.11}, {'quantile': 0.8, 'high_risk_recall_pct': 91.03, 'high_risk_precision_pct': 47.07, 'high_risk_f1_pct': 62.05, 'false_alarm_rate_pct': 14.35}, {'quantile': 0.9, 'high_risk_recall_pct': 93.17, 'high_risk_precision_pct': 43.62, 'high_risk_f1_pct': 59.42, 'false_alarm_rate_pct': 16.88}]`
- **South Post-Hoc Calibration (OOF offset=-0.319)**: Before MAE=`5.4371` (R²=`-0.3594`, Bias=`4.0073`) -> After MAE=`5.6614` (R²=`-0.4395`, Bias=`4.3262`)

## 4. ST-SatGNN Upwind Graph Counterfactual Ablation & Wind Alignment

### Regime: `day` (N=81,494)
| Graph Condition | MAE | ΔMAE vs True | R² | ΔR² vs True |
| :--- | :---: | :---: | :---: | :---: |
| `true_graph` | 6.0001 | +0.0000 | 0.7183 | +0.0000 |
| `random_neighbors` | 7.4087 | +1.4086 | 0.5566 | -0.1617 |
| `flipped_azimuth` | 6.0613 | +0.0612 | 0.7133 | -0.0050 |
| `zero_elev_diff` | 5.994 | -0.0061 | 0.721 | +0.0027 |
| `no_neighbors` | 6.1067 | +0.1066 | 0.6972 | -0.0211 |

**Wind-Alignment Attention Weights**:
- `all_wind_ge_0.5ms`: {'n_upwind_edges': 132151, 'n_crosswind_edges': 143822, 'n_downwind_edges': 136597, 'mean_attn_upwind': 0.18425, 'mean_attn_crosswind': 0.188, 'mean_attn_downwind': 0.18842, 'upwind_minus_downwind': -0.00417, 'upwind_over_downwind_ratio': 0.9779, 'welch_t_stat': -17.307, 'welch_p_value': 4.514e-67, 'pearson_r_cos_vs_attn': -0.0275}
- `moderate_wind_ge_2.5ms`: {'n_upwind_edges': 46596, 'n_crosswind_edges': 53685, 'n_downwind_edges': 48654, 'mean_attn_upwind': 0.18534, 'mean_attn_crosswind': 0.18974, 'mean_attn_downwind': 0.18872, 'upwind_minus_downwind': -0.00338, 'upwind_over_downwind_ratio': 0.9821, 'welch_t_stat': -8.341, 'welch_p_value': 7.482e-17, 'pearson_r_cos_vs_attn': -0.0227}

### Regime: `night` (N=75,968)
| Graph Condition | MAE | ΔMAE vs True | R² | ΔR² vs True |
| :--- | :---: | :---: | :---: | :---: |
| `true_graph` | 6.1599 | +0.0000 | 0.7069 | +0.0000 |
| `random_neighbors` | 7.264 | +1.1041 | 0.5729 | -0.1340 |
| `flipped_azimuth` | 6.2066 | +0.0467 | 0.7029 | -0.0040 |
| `zero_elev_diff` | 6.1451 | -0.0148 | 0.7086 | +0.0017 |
| `no_neighbors` | 6.3338 | +0.1739 | 0.6881 | -0.0188 |

**Wind-Alignment Attention Weights**:
- `all_wind_ge_0.5ms`: {'n_upwind_edges': 117743, 'n_crosswind_edges': 131383, 'n_downwind_edges': 124768, 'mean_attn_upwind': 0.18476, 'mean_attn_crosswind': 0.19413, 'mean_attn_downwind': 0.18993, 'upwind_minus_downwind': -0.00517, 'upwind_over_downwind_ratio': 0.9728, 'welch_t_stat': -19.203, 'welch_p_value': 4e-82, 'pearson_r_cos_vs_attn': -0.0325}
- `moderate_wind_ge_2.5ms`: {'n_upwind_edges': 39898, 'n_crosswind_edges': 46548, 'n_downwind_edges': 43126, 'mean_attn_upwind': 0.18274, 'mean_attn_crosswind': 0.19607, 'mean_attn_downwind': 0.18804, 'upwind_minus_downwind': -0.00529, 'upwind_over_downwind_ratio': 0.9718, 'welch_t_stat': -11.825, 'welch_p_value': 3.095e-32, 'pearson_r_cos_vs_attn': -0.0327}

## 5. External Cross-Network Zero-Shot Validation (Air4Thai -> AirGradient OOT 2026)

- AirGradient OOT N=`178044`, Stations=`227`, Obs Mean=`26.679`

