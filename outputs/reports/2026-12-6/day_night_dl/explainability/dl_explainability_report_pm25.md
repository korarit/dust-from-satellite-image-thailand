# Deep Learning Explainability & Attribution Report (PM25)

> Generated: `2026-12-06T20:50:36.065586+00:00`
> Evaluated runs: **12** | Skipped runs: **0**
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
