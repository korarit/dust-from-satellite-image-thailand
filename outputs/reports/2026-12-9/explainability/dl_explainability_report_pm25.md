# Deep Learning Explainability & Attribution Report (PM25)

> Generated: `2026-12-09T16:19:20.982175+00:00`
> Evaluated runs: **27** | Skipped runs: **3**
> Methods: Pure-PyTorch Expected Gradients (GradientSHAP, K-Fold averaged) + Intrinsic `return_explain=True` + Exact K-Fold Ensemble Group/Feature PFI & Temporal/Spatial Ablation.

## 1. Executive Summary (Top Features per Model)

| Suite | Pipeline | Feature Set | Regime | Loss | Folds | OOT Subsample MAE | Top-5 GradientSHAP Features | Top-3 Group PFI (+MAE) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `tweedie` | 3 | **6.159** | `elevation_m`, `dist_coast_km`, `slope_deg`, `tpi_index`, `elevation_std` | Weather: Temp & Thermal (ECMWF) (`+1.76`), Static DEM / Topography (`+1.12`), Weather: Pressure (`+1.01`) |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `tweedie` | 3 | **6.299** | `dist_coast_km`, `elevation_m`, `tpi_index`, `elevation_std`, `slope_deg` | Weather: Temp & Thermal (ECMWF) (`+2.22`), Weather: Wind (ECMWF) (`+1.13`), Static DEM / Topography (`+1.12`) |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | `tweedie` | 3 | **6.718** | `elevation_m`, `dist_coast_km`, `slope_deg`, `tpi_index`, `blh_m` | Weather: Temp & Thermal (ECMWF) (`+1.31`), Static DEM / Topography (`+1.19`), Weather: Wind (ECMWF) (`+1.11`) |
| `v1` | `tabm` | `full_ecmwf` | `day` | `tweedie` | 3 | **7.432** | `dist_coast_km`, `humidity_mean_surround`, `blh_m`, `elevation_m`, `bt_b10` | Weather: Humidity (`+1.91`), Weather: Pressure (`+1.28`), Satellite IR Bands (BT) (`+1.22`) |
| `v1` | `tabm` | `full_ecmwf` | `night` | `tweedie` | 3 | **7.705** | `blh_m`, `humidity_mean_surround`, `dist_coast_km`, `bt_b10`, `elevation_m` | Weather: Humidity (`+3.09`), Weather: Pressure (`+1.42`), Satellite IR Bands (BT) (`+1.38`) |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | `tweedie` | 3 | **7.386** | `blh_m`, `dist_coast_km`, `humidity_mean_surround`, `elevation_m`, `b15_std_3x3` | Weather: Humidity (`+2.62`), Satellite IR Bands (BT) (`+1.64`), Weather: Temp & Thermal (ECMWF) (`+1.34`) |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `tweedie` | 3 | **5.982** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `elevation_std`, `dist_coast_km` | Weather: Humidity (`+2.08`), Weather: Pressure (`+1.59`), Weather: Temp & Thermal (ECMWF) (`+1.26`) |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `tweedie` | 3 | **6.008** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `elevation_std`, `pressure_mean_surround` | Weather: Humidity (`+2.07`), Weather: Temp & Thermal (ECMWF) (`+1.65`), Weather: Pressure (`+1.57`) |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `tweedie` | 3 | **6.205** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `bt_b07`, `dist_coast_km` | Weather: Humidity (`+2.11`), Weather: Pressure (`+1.36`), Weather: Temp & Thermal (ECMWF) (`+1.32`) |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `pinball` | 3 | **6.212** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `bt_b07`, `bt_b10` | Weather: Humidity (`+2.45`), Satellite BTD / Dust (`+1.41`), Spatial Texture (3x3/Rad3) (`+1.22`) |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `pinball` | 3 | **5.961** | `humidity_mean_surround`, `btd_13_11`, `bt_b10`, `blh_m`, `dist_coast_km` | Weather: Humidity (`+2.25`), Weather: Pressure (`+1.59`), Satellite BTD / Dust (`+1.35`) |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | `pinball` | 3 | **6.130** | `humidity_mean_surround`, `btd_13_11`, `bt_b10`, `blh_m`, `dist_coast_km` | Weather: Humidity (`+2.30`), Satellite BTD / Dust (`+1.56`), Weather: Pressure (`+1.14`) |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `hybrid` | 3 | **5.875** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `elevation_std`, `tpi_index` | Weather: Humidity (`+2.10`), Weather: Pressure (`+1.67`), Weather: Temp & Thermal (ECMWF) (`+1.17`) |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `hybrid` | 3 | **6.059** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `elevation_std`, `dist_coast_km` | Weather: Humidity (`+1.93`), Weather: Temp & Thermal (ECMWF) (`+1.68`), Weather: Pressure (`+1.39`) |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | `hybrid` | 3 | **6.094** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `dist_coast_km`, `elevation_std` | Weather: Humidity (`+1.89`), Weather: Temp & Thermal (ECMWF) (`+1.34`), Weather: Pressure (`+1.26`) |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `pinball` | 3 | **5.912** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `elevation_std`, `slope_deg` | Weather: Humidity (`+2.15`), Weather: Pressure (`+1.52`), Weather: Temp & Thermal (ECMWF) (`+1.30`) |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `pinball` | 3 | **5.946** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `elevation_std`, `humidity_std_surround` | Weather: Humidity (`+1.94`), Weather: Temp & Thermal (ECMWF) (`+1.65`), Weather: Pressure (`+1.48`) |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | `pinball` | 3 | **6.107** | `humidity_mean_surround`, `btd_13_11`, `bt_b07`, `blh_m`, `dist_coast_km` | Weather: Humidity (`+1.96`), Weather: Pressure (`+1.31`), Weather: Temp & Thermal (ECMWF) (`+1.11`) |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `pinball` | 3 | **5.923** | `humidity_mean_surround`, `btd_13_11`, `dist_coast_km`, `blh_m`, `bt_b10` | Weather: Humidity (`+2.11`), Weather: Temp & Thermal (ECMWF) (`+1.65`), Static DEM / Topography (`+1.27`) |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `pinball` | 3 | **5.910** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `dist_coast_km`, `humidity_std_surround` | Weather: Humidity (`+2.07`), Weather: Temp & Thermal (ECMWF) (`+1.71`), Static DEM / Topography (`+1.19`) |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | `pinball` | 3 | **6.270** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `dist_coast_km`, `bt_b10` | Weather: Humidity (`+2.25`), Weather: Temp & Thermal (ECMWF) (`+1.38`), Static DEM / Topography (`+0.97`) |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `pinball` | 3 | **5.921** | `humidity_mean_surround`, `btd_13_11`, `dist_coast_km`, `blh_m`, `tpi_index` | Weather: Humidity (`+2.11`), Weather: Pressure (`+1.37`), Weather: Temp & Thermal (ECMWF) (`+1.35`) |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `pinball` | 3 | **5.960** | `btd_13_11`, `humidity_mean_surround`, `dist_coast_km`, `elevation_std`, `blh_m` | Weather: Humidity (`+2.24`), Weather: Temp & Thermal (ECMWF) (`+1.45`), Weather: Pressure (`+1.40`) |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | `pinball` | 3 | **6.039** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `dist_coast_km`, `tpi_index` | Weather: Humidity (`+2.06`), Weather: Wind (ECMWF) (`+1.25`), Weather: Temp & Thermal (ECMWF) (`+1.17`) |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `pinball` | 3 | **5.856** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `bt_b10`, `dist_coast_km` | Weather: Humidity (`+2.36`), Weather: Pressure (`+1.13`), Static DEM / Topography (`+1.10`) |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `pinball` | 3 | **6.193** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `dist_coast_km`, `bt_b10` | Weather: Humidity (`+2.74`), Weather: Temp & Thermal (ECMWF) (`+1.63`), Weather: Pressure (`+1.58`) |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | `pinball` | 3 | **5.981** | `humidity_mean_surround`, `btd_13_11`, `blh_m`, `dist_coast_km`, `bt_b10` | Weather: Humidity (`+2.96`), Satellite IR Bands (BT) (`+1.28`), Static DEM / Topography (`+1.20`) |

## 2. Physical Feature-Group Importance (GradientSHAP Share vs OOT Group PFI)

| Suite | Pipeline | Feature Set | Regime | Physical Group | GradientSHAP Share (%) | Group PFI Delta MAE | Rel MAE Increase (%) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Static DEM / Topography | **57.36%** | `1.124` | `18.25%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.65%** | `1.764` | `28.64%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Pressure | **6.03%** | `1.012` | `16.43%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Humidity | **5.51%** | `0.898` | `14.58%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.24%** | `0.788` | `12.79%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Satellite BTD / Dust | **4.61%** | `0.865` | `14.04%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **4.40%** | `0.451` | `7.32%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **3.88%** | `0.360` | `5.84%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **3.68%** | `0.054` | `0.88%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **1.26%** | `0.018` | `0.29%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Temporal IR Tendency | **0.23%** | `-0.012` | `-0.20%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.16%** | `-0.003` | `-0.05%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Static DEM / Topography | **55.70%** | `1.121` | `17.80%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **8.53%** | `2.218` | `35.21%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Pressure | **6.69%** | `0.852` | `13.53%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **6.21%** | `1.132` | `17.97%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Satellite BTD / Dust | **5.45%** | `0.729` | `11.57%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Humidity | **5.42%** | `0.734` | `11.65%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **4.57%** | `0.359` | `5.70%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **3.92%** | `0.235` | `3.73%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **2.50%** | `0.067` | `1.06%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **0.61%** | `0.037` | `0.59%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.24%** | `0.011` | `0.17%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.17%** | `0.000` | `0.00%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Static DEM / Topography | **52.40%** | `1.191` | `17.73%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **7.41%** | `1.309` | `19.48%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **6.99%** | `1.106` | `16.46%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Weather: Pressure | **6.65%** | `0.954` | `14.20%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Weather: Humidity | **5.97%** | `1.040` | `15.48%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **5.41%** | `0.065` | `0.97%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **5.32%** | `0.388` | `5.78%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **5.04%** | `0.287` | `4.27%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **3.50%** | `0.239` | `3.56%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **0.91%** | `-0.100` | `-1.49%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **0.25%** | `0.004` | `0.06%` |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.15%** | `-0.005` | `-0.07%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Static DEM / Topography | **25.58%** | `1.094` | `14.72%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Pressure | **14.77%** | `1.283` | `17.26%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **14.64%** | `0.277` | `3.73%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **10.08%** | `1.219` | `16.40%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Humidity | **8.72%** | `1.913` | `25.74%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.86%** | `0.942` | `12.68%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Satellite BTD / Dust | **6.10%** | `0.486` | `6.54%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.37%** | `0.355` | `4.78%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **3.02%** | `0.569` | `7.66%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Temporal IR Tendency | **2.66%** | `0.090` | `1.21%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.09%** | `0.142` | `1.91%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.12%** | `0.008` | `0.11%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Static DEM / Topography | **23.34%** | `0.721` | `9.36%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Pressure | **16.26%** | `1.418` | `18.40%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **14.88%** | `0.386` | `5.01%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Humidity | **8.76%** | `3.089` | `40.09%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **8.44%** | `1.383` | `17.95%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **6.83%** | `1.169` | `15.17%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **6.36%** | `0.118` | `1.53%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Satellite BTD / Dust | **5.71%** | `0.306` | `3.97%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **3.26%** | `0.303` | `3.93%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **3.09%** | `0.306` | `3.97%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Temporal IR Tendency | **2.97%** | `0.304` | `3.94%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.09%** | `0.030` | `0.39%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Static DEM / Topography | **22.74%** | `0.926` | `12.54%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **18.94%** | `0.320` | `4.33%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Weather: Pressure | **13.61%** | `1.317` | `17.83%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **8.33%** | `1.639` | `22.19%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Weather: Humidity | **7.55%** | `2.622` | `35.50%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **7.13%** | `1.337` | `18.10%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **6.62%** | `0.148` | `2.00%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **6.33%** | `0.576` | `7.80%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **2.97%** | `0.367` | `4.97%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.94%** | `0.199` | `2.69%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **2.75%** | `0.249` | `3.37%` |
| `v1` | `tabm` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.09%** | `0.022` | `0.30%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Static DEM / Topography | **22.53%** | `0.825` | `13.79%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Humidity | **12.59%** | `2.080` | `34.77%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **12.53%** | `0.618` | `10.33%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Satellite BTD / Dust | **11.48%** | `1.074` | `17.95%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Pressure | **10.46%** | `1.589` | `26.56%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.58%** | `1.258` | `21.03%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **6.57%** | `0.317` | `5.30%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **6.07%** | `1.063` | `17.77%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.56%** | `0.204` | `3.41%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.25%** | `0.275` | `4.60%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.33%** | `-0.016` | `-0.27%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Cloud & Quality Flags | **1.04%** | `0.040` | `0.67%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Static DEM / Topography | **18.82%** | `0.819` | `13.63%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Pressure | **13.33%** | `1.567` | `26.08%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Satellite BTD / Dust | **13.15%** | `0.712` | `11.85%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **12.98%** | `0.891` | `14.83%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Humidity | **11.84%** | `2.068` | `34.42%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.94%** | `1.653` | `27.51%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.43%** | `0.614` | `10.22%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **6.36%** | `1.218` | `20.27%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.50%** | `0.277` | `4.61%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.42%** | `0.322` | `5.36%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.27%** | `0.060` | `1.00%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.96%** | `-0.003` | `-0.05%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Static DEM / Topography | **17.19%** | `0.886` | `14.28%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **12.86%** | `0.954` | `15.38%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **12.78%** | `1.166` | `18.79%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Pressure | **12.11%** | `1.358` | `21.89%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Humidity | **11.39%** | `2.114` | `34.07%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **9.90%** | `0.221` | `3.56%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **8.07%** | `1.320` | `21.27%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **6.40%** | `1.201` | `19.36%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **4.94%** | `0.262` | `4.22%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.22%** | `0.202` | `3.25%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.21%** | `0.059` | `0.95%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.93%** | `0.035` | `0.56%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Static DEM / Topography | **18.35%** | `1.165` | `18.75%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **13.98%** | `1.224` | `19.70%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Satellite BTD / Dust | **12.90%** | `1.410` | `22.70%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Humidity | **12.62%** | `2.446` | `39.38%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **11.07%** | `0.823` | `13.25%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Pressure | **8.67%** | `1.190` | `19.16%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.90%** | `1.127` | `18.14%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **6.08%** | `1.118` | `18.00%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.78%** | `0.612` | `9.85%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **1.70%** | `0.281` | `4.52%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Cloud & Quality Flags | **1.69%** | `-0.071` | `-1.14%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.27%** | `0.033` | `0.53%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Static DEM / Topography | **18.20%** | `1.022` | `17.14%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **14.09%** | `0.752` | `12.62%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Humidity | **13.12%** | `2.251` | `37.76%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Satellite BTD / Dust | **12.79%** | `1.353` | `22.70%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Pressure | **10.36%** | `1.590` | `26.67%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **8.99%** | `0.852` | `14.29%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **7.38%** | `1.060` | `17.78%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **6.48%** | `1.145` | `19.21%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.62%** | `0.459` | `7.70%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **1.81%** | `0.193` | `3.24%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.51%** | `0.053` | `0.89%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.64%** | `-0.029` | `-0.49%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Static DEM / Topography | **19.02%** | `1.057` | `17.24%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **14.46%** | `1.557` | `25.40%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **13.99%** | `0.852` | `13.90%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Weather: Humidity | **11.98%** | `2.301` | `37.54%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **10.44%** | `0.697` | `11.37%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Weather: Pressure | **8.14%** | `1.138` | `18.56%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **6.87%** | `0.894` | `14.58%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **6.77%** | `0.980` | `15.99%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **4.44%** | `0.756` | `12.33%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **1.79%** | `0.128` | `2.09%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.27%** | `0.032` | `0.52%` |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.81%** | `0.012` | `0.20%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Static DEM / Topography | **21.92%** | `0.910` | `15.49%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **12.45%** | `0.710` | `12.09%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Humidity | **12.37%** | `2.098` | `35.71%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Pressure | **11.17%** | `1.666` | `28.36%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Satellite BTD / Dust | **11.14%** | `0.967` | `16.46%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.77%** | `1.173` | `19.97%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **7.46%** | `0.259` | `4.41%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **6.24%** | `1.110` | `18.89%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.88%** | `0.302` | `5.14%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.01%** | `0.252` | `4.29%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.44%** | `0.040` | `0.68%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Cloud & Quality Flags | **1.15%** | `0.027` | `0.46%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Static DEM / Topography | **19.55%** | `0.806` | `13.30%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Pressure | **13.55%** | `1.389` | `22.93%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **12.97%** | `0.733` | `12.10%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Humidity | **12.43%** | `1.931` | `31.87%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Satellite BTD / Dust | **11.88%** | `0.637` | `10.51%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **8.43%** | `1.676` | `27.66%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **6.42%** | `1.107` | `18.27%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.02%** | `0.340` | `5.61%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.11%** | `0.083` | `1.37%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.16%** | `0.332` | `5.48%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.38%** | `0.009` | `0.15%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Cloud & Quality Flags | **1.10%** | `0.018` | `0.30%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Static DEM / Topography | **18.24%** | `0.903` | `14.82%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **12.61%** | `0.792` | `13.00%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **12.04%** | `0.844` | `13.85%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Humidity | **11.91%** | `1.887` | `30.96%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Pressure | **11.80%** | `1.265` | `20.76%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **9.03%** | `0.535` | `8.78%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **8.28%** | `1.336` | `21.92%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **6.64%** | `1.141` | `18.72%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **5.00%** | `0.153` | `2.51%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.12%** | `0.189` | `3.10%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.39%** | `0.116` | `1.90%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.93%** | `0.041` | `0.67%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Static DEM / Topography | **21.67%** | `0.846` | `14.31%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Humidity | **12.64%** | `2.149` | `36.35%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **12.12%** | `0.815` | `13.79%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Pressure | **11.74%** | `1.523` | `25.76%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Satellite BTD / Dust | **11.67%** | `1.213` | `20.52%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.40%** | `1.304` | `22.06%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **6.37%** | `0.211` | `3.57%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **6.28%** | `1.142` | `19.32%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.23%** | `0.245` | `4.14%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.27%** | `0.222` | `3.75%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.66%** | `0.030` | `0.51%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.95%** | `0.030` | `0.51%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Static DEM / Topography | **19.14%** | `0.842` | `14.16%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Pressure | **13.91%** | `1.480` | `24.89%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **13.33%** | `0.733` | `12.33%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Humidity | **12.12%** | `1.939` | `32.61%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Satellite BTD / Dust | **12.00%** | `0.795` | `13.37%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **8.20%** | `1.654` | `27.82%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **6.40%** | `1.153` | `19.39%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **5.86%** | `0.328` | `5.52%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.46%** | `0.218` | `3.67%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.30%** | `0.274` | `4.61%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.35%** | `0.092` | `1.55%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.94%** | `0.020` | `0.34%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Static DEM / Topography | **19.18%** | `0.952` | `15.59%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Pressure | **13.21%** | `1.311` | `21.47%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **12.67%** | `0.964` | `15.79%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Humidity | **11.13%** | `1.963` | `32.14%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **11.07%** | `0.909` | `14.88%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **10.11%** | `0.722` | `11.82%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **7.72%** | `1.109` | `18.16%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **6.68%** | `1.097` | `17.96%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **3.68%** | `0.255` | `4.18%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.13%** | `0.149` | `2.44%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.40%** | `0.055` | `0.90%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **1.02%** | `0.064` | `1.05%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Static DEM / Topography | **23.96%** | `1.275` | `21.53%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Humidity | **14.84%** | `2.113` | `35.67%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Satellite BTD / Dust | **12.41%** | `1.162` | `19.62%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **8.59%** | `0.437` | `7.38%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **8.18%** | `1.646` | `27.79%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **8.14%** | `1.010` | `17.05%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **8.01%** | `0.688` | `11.62%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Pressure | **6.97%** | `1.173` | `19.80%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.56%** | `0.405` | `6.84%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.49%** | `0.108` | `1.82%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.23%** | `-0.022` | `-0.37%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.62%** | `-0.005` | `-0.08%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Static DEM / Topography | **21.65%** | `1.190` | `20.14%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Humidity | **13.73%** | `2.071` | `35.04%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Satellite BTD / Dust | **11.18%** | `0.925` | `15.65%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **10.00%** | `0.393` | `6.65%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **9.51%** | `1.712` | `28.97%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Pressure | **8.86%** | `1.146` | `19.39%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **8.46%** | `1.049` | `17.75%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **7.78%** | `0.476` | `8.05%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.76%** | `0.298` | `5.04%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.41%** | `0.252` | `4.26%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.03%** | `0.009` | `0.15%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.61%** | `0.000` | `0.00%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Static DEM / Topography | **22.11%** | `0.969` | `15.46%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Weather: Humidity | **14.72%** | `2.255` | `35.97%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **11.03%** | `0.913` | `14.56%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **9.18%** | `0.359` | `5.73%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **8.59%** | `0.877` | `13.99%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Weather: Pressure | **8.45%** | `0.944` | `15.06%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **7.96%** | `0.446` | `7.11%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **7.96%** | `1.382` | `22.04%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **5.55%** | `0.128` | `2.04%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.33%** | `0.040` | `0.64%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.07%** | `0.028` | `0.45%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **1.04%** | `0.007` | `0.11%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Static DEM / Topography | **23.23%** | `0.700` | `11.82%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Satellite BTD / Dust | **12.51%** | `0.988` | `16.69%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **12.24%** | `0.816` | `13.78%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Humidity | **12.03%** | `2.112` | `35.67%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Pressure | **10.02%** | `1.373` | `23.19%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **7.43%** | `0.467` | `7.89%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.01%** | `1.346` | `22.73%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.58%** | `1.026` | `17.33%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.88%** | `0.456` | `7.70%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.26%** | `0.284` | `4.80%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.59%** | `-0.003` | `-0.05%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Cloud & Quality Flags | **1.23%** | `-0.005` | `-0.08%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Static DEM / Topography | **21.07%** | `0.726` | `12.18%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Satellite BTD / Dust | **13.96%** | `0.814` | `13.66%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **13.03%** | `0.742` | `12.45%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Pressure | **11.95%** | `1.401` | `23.51%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Humidity | **10.64%** | `2.237` | `37.53%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.82%** | `1.452` | `24.36%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.57%** | `0.555` | `9.31%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.81%** | `1.121` | `18.81%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **3.94%** | `0.230` | `3.86%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.68%** | `0.316` | `5.30%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.53%** | `0.094` | `1.58%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.99%** | `0.011` | `0.18%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Static DEM / Topography | **19.34%** | `0.768` | `12.72%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **13.23%** | `0.881` | `14.59%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **12.89%** | `0.819` | `13.56%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Weather: Humidity | **12.10%** | `2.060` | `34.11%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Weather: Pressure | **10.55%** | `1.139` | `18.86%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **7.86%** | `1.166` | `19.31%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **7.15%** | `0.589` | `9.75%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **6.35%** | `1.255` | `20.78%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **5.13%** | `0.284` | `4.70%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.69%** | `0.216` | `3.58%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.59%** | `0.002` | `0.03%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **1.13%** | `0.025` | `0.41%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Static DEM / Topography | **19.04%** | `1.105` | `18.87%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Humidity | **14.02%** | `2.362` | `40.34%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Satellite BTD / Dust | **12.20%** | `0.932` | `15.91%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **12.13%** | `0.549` | `9.38%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Pressure | **10.73%** | `1.126` | `19.23%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **9.44%** | `0.906` | `15.47%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.95%** | `1.014` | `17.32%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **6.27%** | `0.813` | `13.88%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.22%** | `0.406` | `6.93%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.10%** | `0.088` | `1.50%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.46%** | `0.045` | `0.77%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.46%** | `-0.033` | `-0.56%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Static DEM / Topography | **18.79%** | `1.262` | `20.38%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Humidity | **12.98%** | `2.740` | `44.24%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Pressure | **12.55%** | `1.581` | `25.53%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **12.02%** | `0.440` | `7.11%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Satellite BTD / Dust | **11.38%** | `1.323` | `21.36%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **9.17%** | `0.984` | `15.89%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.55%** | `1.627` | `26.27%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **7.40%** | `1.245` | `20.10%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.48%** | `0.417` | `6.73%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **1.77%** | `0.305` | `4.92%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.26%** | `0.061` | `0.98%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.66%** | `-0.009` | `-0.14%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Static DEM / Topography | **20.95%** | `1.204` | `20.13%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Weather: Humidity | **13.32%** | `2.958` | `49.46%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **11.71%** | `0.995` | `16.64%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **11.48%** | `1.284` | `21.47%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **10.86%** | `0.777` | `12.99%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Weather: Pressure | **8.53%** | `1.080` | `18.06%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **7.30%** | `1.031` | `17.24%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **7.08%** | `1.034` | `17.29%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **5.16%** | `0.780` | `13.04%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **1.87%** | `0.164` | `2.74%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.35%** | `0.110` | `1.84%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.40%** | `0.000` | `0.00%` |

## 3. Temporal 48h Horizon & Spatial Neighbor Ablation (Exact OOT Impact)

| Suite | Pipeline | Feature Set | Regime | Ablation | Baseline MAE | Ablated MAE | Delta MAE | Rel Increase (%) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.159 | 8.211 | **+2.052** | +33.32% |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.159 | 6.415 | **+0.256** | +4.16% |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.159 | 6.303 | **+0.144** | +2.34% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.299 | 8.092 | **+1.793** | +28.46% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.299 | 6.315 | **+0.016** | +0.25% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.299 | 6.258 | **+-0.041** | +-0.65% |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.718 | 8.605 | **+1.887** | +28.09% |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.718 | 6.708 | **+-0.010** | +-0.15% |
| `v1` | `itransformer` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.718 | 6.533 | **+-0.185** | +-2.75% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 5.982 | 7.495 | **+1.513** | +25.29% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 5.982 | 6.240 | **+0.258** | +4.31% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 5.982 | 6.237 | **+0.255** | +4.26% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.008 | 8.175 | **+2.167** | +36.07% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.008 | 6.253 | **+0.245** | +4.08% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.008 | 6.092 | **+0.084** | +1.40% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.205 | 8.118 | **+1.913** | +30.83% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.205 | 6.608 | **+0.403** | +6.50% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.205 | 6.371 | **+0.166** | +2.67% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.212 | 7.444 | **+1.232** | +19.83% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.212 | 6.502 | **+0.290** | +4.67% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.212 | 6.386 | **+0.174** | +2.80% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 5.961 | 7.682 | **+1.721** | +28.87% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 5.961 | 6.169 | **+0.208** | +3.49% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 5.961 | 6.139 | **+0.178** | +2.99% |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.130 | 7.278 | **+1.148** | +18.73% |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.130 | 6.306 | **+0.176** | +2.87% |
| `v1` | `tft_lite` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.130 | 6.124 | **+-0.006** | +-0.10% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 5.875 | 7.281 | **+1.406** | +23.93% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 5.875 | 6.150 | **+0.275** | +4.68% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 5.875 | 6.098 | **+0.223** | +3.80% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.059 | 7.954 | **+1.895** | +31.28% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.059 | 6.221 | **+0.162** | +2.67% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.059 | 6.116 | **+0.057** | +0.94% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.094 | 7.698 | **+1.604** | +26.32% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.094 | 6.490 | **+0.396** | +6.50% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.094 | 6.353 | **+0.259** | +4.25% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 5.912 | 7.365 | **+1.453** | +24.58% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 5.912 | 6.175 | **+0.263** | +4.45% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 5.912 | 6.130 | **+0.218** | +3.69% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 5.946 | 7.789 | **+1.843** | +31.00% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 5.946 | 6.205 | **+0.259** | +4.36% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 5.946 | 6.063 | **+0.117** | +1.97% |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.107 | 7.541 | **+1.434** | +23.48% |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.107 | 6.441 | **+0.334** | +5.47% |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.107 | 6.245 | **+0.138** | +2.26% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 5.923 | 7.533 | **+1.610** | +27.18% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 5.923 | 6.262 | **+0.339** | +5.72% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 5.923 | 6.182 | **+0.259** | +4.37% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 5.910 | 7.901 | **+1.991** | +33.69% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 5.910 | 6.154 | **+0.244** | +4.13% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 5.910 | 6.063 | **+0.153** | +2.59% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.270 | 7.751 | **+1.481** | +23.62% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.270 | 6.454 | **+0.184** | +2.94% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.270 | 6.350 | **+0.080** | +1.28% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 5.921 | 6.982 | **+1.061** | +17.92% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_spatial_neighbors` | 5.921 | 6.089 | **+0.168** | +2.84% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 5.921 | 5.923 | **+0.002** | +0.03% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 5.921 | 5.844 | **+-0.077** | +-1.30% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 5.960 | 6.822 | **+0.862** | +14.46% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_spatial_neighbors` | 5.960 | 6.131 | **+0.171** | +2.87% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 5.960 | 6.085 | **+0.125** | +2.10% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 5.960 | 6.073 | **+0.113** | +1.90% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.039 | 6.590 | **+0.551** | +9.12% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | `drop_spatial_neighbors` | 6.039 | 6.275 | **+0.236** | +3.91% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.039 | 6.129 | **+0.090** | +1.49% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.039 | 6.097 | **+0.058** | +0.96% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 5.856 | 7.137 | **+1.281** | +21.88% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 5.856 | 5.986 | **+0.130** | +2.22% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 5.856 | 5.930 | **+0.074** | +1.26% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.193 | 8.087 | **+1.894** | +30.58% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.193 | 6.268 | **+0.075** | +1.21% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.193 | 6.227 | **+0.034** | +0.55% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 5.981 | 7.590 | **+1.609** | +26.90% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 5.981 | 6.254 | **+0.273** | +4.56% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 5.981 | 6.190 | **+0.209** | +3.49% |

## 4. ST-SatGNN Component Attribution Share (Self vs Upwind Neighbors vs Edge Geometry)

| Feature Set | Regime | Self 48h IR (%) | Self Static Topo (%) | Upwind Neighbor IR (%) | Edge Geometry (%) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | `day` | **53.9%** | 16.3% | **27.9%** | 1.8% |
| `full_ecmwf` | `night` | **52.6%** | 14.0% | **31.7%** | 1.7% |
| `full_ecmwf` | `single24h` | **61.2%** | 14.7% | **22.7%** | 1.4% |

## 5. Skipped Directories

- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_day_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_night_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_single24h_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
