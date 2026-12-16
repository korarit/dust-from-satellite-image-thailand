# Deep Learning Explainability & Attribution Report (PM25)

> Generated: `2026-12-16T13:29:29.259911+00:00`
> Evaluated runs: **21** | Skipped runs: **5**
> Methods: Pure-PyTorch Expected Gradients (GradientSHAP, K-Fold averaged) + Intrinsic `return_explain=True` + Exact K-Fold Ensemble Group/Feature PFI & Temporal/Spatial Ablation.

## 1. Executive Summary (Top Features per Model)

| Suite | Pipeline | Feature Set | Regime | Loss | Folds | OOT Subsample MAE | Top-5 GradientSHAP Features | Top-3 Group PFI (+MAE) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `tweedie` | 3 | **6.043** | `tpi_index`, `relief_m`, `elevation_m`, `hotspot_upwind_frp_200km_48h`, `dist_coast_km` | Fire Hotspots (FIRMS) (`+2.91`), Static DEM / Topography (`+1.27`), Weather: Temp & Thermal (ECMWF) (`+0.84`) |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `tweedie` | 3 | **6.255** | `tpi_index`, `elevation_m`, `aspect_cos`, `relief_m`, `hotspot_upwind_frp_200km_48h` | Fire Hotspots (FIRMS) (`+2.59`), Static DEM / Topography (`+1.20`), Weather: Temp & Thermal (ECMWF) (`+0.96`) |
| `v1` | `tabm` | `full_ecmwf` | `day` | `tweedie` | 3 | **7.407** | `hotspot_upwind_frp_200km_48h`, `blh_m`, `elevation_m`, `humidity_mean_surround`, `dist_coast_km` | Fire Hotspots (FIRMS) (`+3.03`), Static DEM / Topography (`+1.13`), Weather: Pressure (`+0.93`) |
| `v1` | `tabm` | `full_ecmwf` | `night` | `tweedie` | 3 | **7.479** | `hotspot_upwind_frp_200km_48h`, `blh_m`, `hotspot_count_100km_24h`, `elevation_m`, `dist_coast_km` | Fire Hotspots (FIRMS) (`+3.19`), Static DEM / Topography (`+1.15`), Weather: Humidity (`+1.06`) |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `tweedie` | 3 | **6.155** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `blh_m`, `btd_13_11`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.30`), Satellite IR Bands (BT) (`+1.37`), Weather: Temp & Thermal (ECMWF) (`+1.14`) |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `tweedie` | 3 | **6.226** | `hotspot_upwind_frp_200km_48h`, `btd_13_11`, `blh_m`, `humidity_mean_surround`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.18`), Satellite IR Bands (BT) (`+1.67`), Weather: Temp & Thermal (ECMWF) (`+1.30`) |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `tweedie` | 3 | **6.417** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+1.97`), Satellite IR Bands (BT) (`+1.24`), Weather: Temp & Thermal (ECMWF) (`+0.99`) |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `pinball` | 3 | **6.339** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `bt_b10` | Fire Hotspots (FIRMS) (`+2.18`), Satellite IR Bands (BT) (`+1.57`), Static DEM / Topography (`+1.03`) |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `pinball` | 3 | **6.468** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `relief_m` | Fire Hotspots (FIRMS) (`+2.26`), Satellite IR Bands (BT) (`+1.02`), Weather: Humidity (`+0.98`) |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `hybrid` | 3 | **6.155** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `blh_m`, `btd_13_11`, `tpi_index` | Fire Hotspots (FIRMS) (`+1.99`), Satellite IR Bands (BT) (`+1.07`), Weather: Humidity (`+0.94`) |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `hybrid` | 3 | **6.227** | `hotspot_upwind_frp_200km_48h`, `btd_13_11`, `humidity_mean_surround`, `blh_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.54`), Satellite IR Bands (BT) (`+1.55`), Weather: Pressure (`+1.11`) |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | `hybrid` | 3 | **6.387** | `hotspot_upwind_frp_200km_48h`, `blh_m`, `humidity_mean_surround`, `btd_13_11`, `tpi_index` | Fire Hotspots (FIRMS) (`+1.86`), Weather: Temp & Thermal (ECMWF) (`+0.94`), Spatial Texture (3x3/Rad3) (`+0.90`) |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `pinball` | 3 | **6.256** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.22`), Satellite IR Bands (BT) (`+1.36`), Spatial Texture (3x3/Rad3) (`+1.04`) |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `pinball` | 3 | **6.219** | `hotspot_upwind_frp_200km_48h`, `blh_m`, `btd_13_11`, `humidity_mean_surround`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.37`), Weather: Temp & Thermal (ECMWF) (`+0.99`), Weather: Wind (ECMWF) (`+0.90`) |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | `pinball` | 3 | **6.211** | `hotspot_upwind_frp_200km_48h`, `blh_m`, `humidity_mean_surround`, `btd_13_11`, `tpi_index` | Fire Hotspots (FIRMS) (`+1.75`), Satellite IR Bands (BT) (`+1.07`), Spatial Texture (3x3/Rad3) (`+0.98`) |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `pinball` | 3 | **6.239** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `blh_m`, `tpi_index`, `btd_13_11` | Fire Hotspots (FIRMS) (`+2.16`), Static DEM / Topography (`+1.21`), Weather: Temp & Thermal (ECMWF) (`+1.10`) |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `pinball` | 3 | **6.297** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `blh_m`, `tpi_index`, `btd_13_11` | Fire Hotspots (FIRMS) (`+2.36`), Static DEM / Topography (`+1.12`), Weather: Wind (ECMWF) (`+0.99`) |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `pinball` | 3 | **6.212** | `hotspot_upwind_frp_200km_48h`, `btd_13_11`, `humidity_mean_surround`, `blh_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.21`), Satellite IR Bands (BT) (`+1.39`), Spatial Texture (3x3/Rad3) (`+1.35`) |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `pinball` | 3 | **6.154** | `hotspot_upwind_frp_200km_48h`, `btd_13_11`, `humidity_mean_surround`, `tpi_index`, `elevation_m` | Fire Hotspots (FIRMS) (`+2.36`), Satellite IR Bands (BT) (`+1.58`), Weather: Pressure (`+1.23`) |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `pinball` | 3 | **6.319** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `blh_m`, `btd_13_11`, `slope_deg` | Fire Hotspots (FIRMS) (`+2.60`), Spatial Texture (3x3/Rad3) (`+1.31`), Static DEM / Topography (`+1.07`) |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `pinball` | 3 | **6.199** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `blh_m`, `btd_13_11`, `bt_b10` | Fire Hotspots (FIRMS) (`+2.75`), Weather: Pressure (`+1.39`), Static DEM / Topography (`+1.30`) |

## 2. Physical Feature-Group Importance (GradientSHAP Share vs OOT Group PFI)

| Suite | Pipeline | Feature Set | Regime | Physical Group | GradientSHAP Share (%) | Group PFI Delta MAE | Rel MAE Increase (%) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Static DEM / Topography | **56.59%** | `1.273` | `21.07%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **10.00%** | `2.906` | `48.09%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **5.37%** | `0.842` | `13.93%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **4.60%** | `0.815` | `13.49%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Pressure | **4.42%** | `0.804` | `13.30%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Humidity | **3.82%** | `0.263` | `4.35%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Satellite BTD / Dust | **3.79%** | `0.470` | `7.78%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **3.57%** | `0.248` | `4.10%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **3.41%** | `0.047` | `0.78%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **3.33%** | `0.107` | `1.77%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **0.82%** | `0.033` | `0.55%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Temporal IR Tendency | **0.17%** | `0.004` | `0.07%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.11%** | `0.002` | `0.03%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Static DEM / Topography | **56.96%** | `1.201` | `19.20%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **9.81%** | `2.587` | `41.36%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **5.43%** | `0.957` | `15.30%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Pressure | **5.00%** | `0.811` | `12.97%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **4.99%** | `0.932` | `14.90%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **3.98%** | `0.090` | `1.44%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **3.96%** | `0.268` | `4.29%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Humidity | **3.39%** | `0.249` | `3.98%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Satellite BTD / Dust | **3.19%** | `0.345` | `5.52%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **2.31%** | `0.052` | `0.83%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **0.62%** | `0.099` | `1.58%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.29%** | `0.000` | `0.00%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.07%** | `-0.010` | `-0.16%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Static DEM / Topography | **24.28%** | `1.133` | `15.30%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **13.15%** | `3.030` | `40.91%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **12.57%** | `0.191` | `2.58%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Pressure | **12.44%** | `0.932` | `12.58%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Humidity | **6.48%** | `0.368` | `4.97%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.39%** | `0.719` | `9.71%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **6.08%** | `0.406` | `5.48%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.74%** | `0.118` | `1.59%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Satellite BTD / Dust | **4.59%** | `0.104` | `1.40%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **3.95%** | `0.035` | `0.47%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **2.83%** | `0.475` | `6.41%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Temporal IR Tendency | **2.36%** | `0.010` | `0.14%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.13%** | `0.002` | `0.03%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Static DEM / Topography | **23.85%** | `1.150` | `15.38%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **14.51%** | `3.191` | `42.67%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Pressure | **13.01%** | `0.929` | `12.42%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **12.13%** | `0.255` | `3.41%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.53%** | `0.446` | `5.96%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Humidity | **6.24%** | `1.061` | `14.19%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **6.21%** | `0.005` | `0.07%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **5.67%** | `0.608` | `8.13%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Satellite BTD / Dust | **4.26%** | `0.305` | `4.08%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **3.06%** | `0.307` | `4.11%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Temporal IR Tendency | **2.30%** | `0.073` | `0.98%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.14%** | `0.172` | `2.30%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.09%** | `0.047` | `0.63%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Static DEM / Topography | **18.95%** | `0.754` | `12.25%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **13.66%** | `2.302` | `37.40%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **11.27%** | `0.936` | `15.21%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Pressure | **9.77%** | `0.858` | `13.94%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Humidity | **9.22%** | `0.818` | `13.29%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Satellite BTD / Dust | **8.45%** | `0.608` | `9.88%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.49%** | `1.137` | `18.47%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.83%** | `0.965` | `15.68%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **5.57%** | `1.370` | `22.26%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.41%** | `0.148` | `2.40%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.61%** | `0.197` | `3.20%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Temporal IR Tendency | **0.96%** | `-0.052` | `-0.84%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.82%** | `0.019` | `0.31%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Static DEM / Topography | **18.46%** | `0.786` | `12.62%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **14.42%** | `2.177` | `34.97%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Pressure | **11.85%** | `1.103` | `17.72%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **11.13%** | `0.623` | `10.01%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Satellite BTD / Dust | **8.68%** | `0.443` | `7.12%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Humidity | **8.17%** | `0.687` | `11.03%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.68%** | `1.300` | `20.88%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.65%** | `1.151` | `18.49%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.77%** | `0.042` | `0.68%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **4.75%** | `1.667` | `26.77%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.61%** | `0.213` | `3.42%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.97%** | `-0.025` | `-0.40%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.87%** | `-0.001` | `-0.02%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Static DEM / Topography | **18.21%** | `0.769` | `11.98%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Fire Hotspots (FIRMS) | **13.48%** | `1.971` | `30.71%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **10.69%** | `0.839` | `13.07%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Pressure | **10.13%** | `0.549` | `8.55%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **9.11%** | `0.516` | `8.04%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Humidity | **8.60%** | `0.713` | `11.11%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **7.54%** | `0.995` | `15.51%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **6.85%** | `1.244` | `19.39%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **5.99%** | `0.845` | `13.17%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **5.07%** | `0.160` | `2.49%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.47%** | `0.126` | `1.96%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.94%** | `0.030` | `0.47%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **0.92%** | `0.007` | `0.11%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Static DEM / Topography | **20.56%** | `1.033` | `16.30%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **13.29%** | `2.177` | `34.34%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Humidity | **10.55%** | `0.893` | `14.09%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **9.98%** | `0.840` | `13.25%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Satellite BTD / Dust | **8.69%** | `0.766` | `12.08%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Pressure | **8.48%** | `0.760` | `11.99%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **7.43%** | `1.566` | `24.70%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.22%** | `0.873` | `13.77%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.73%** | `0.827` | `13.05%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.72%** | `0.603` | `9.51%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **1.98%** | `0.197` | `3.11%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Cloud & Quality Flags | **1.33%** | `-0.042` | `-0.66%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.06%** | `0.022` | `0.35%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Static DEM / Topography | **21.35%** | `0.820` | `12.68%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **13.75%** | `2.256` | `34.88%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **9.79%** | `0.752` | `11.63%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Pressure | **9.66%** | `0.935` | `14.46%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Humidity | **9.56%** | `0.976` | `15.09%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Satellite BTD / Dust | **8.15%** | `0.901` | `13.93%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **6.69%** | `0.832` | `12.86%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.35%** | `1.016` | `15.71%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **6.09%** | `0.856` | `13.23%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.38%** | `0.135` | `2.09%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.04%** | `0.199` | `3.08%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.12%** | `0.010` | `0.15%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Cloud & Quality Flags | **1.06%** | `-0.009` | `-0.14%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Static DEM / Topography | **18.07%** | `0.705` | `11.45%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **13.26%** | `1.987` | `32.28%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **11.84%** | `0.922` | `14.98%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Pressure | **10.43%** | `0.776` | `12.61%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Humidity | **10.17%** | `0.942` | `15.30%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Satellite BTD / Dust | **8.48%** | `0.587` | `9.54%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.94%** | `0.923` | `15.00%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.68%** | `0.286` | `4.65%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.54%** | `0.871` | `14.15%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **5.07%** | `1.074` | `17.45%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.87%** | `0.150` | `2.44%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Temporal IR Tendency | **0.98%** | `-0.056` | `-0.91%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.67%** | `0.000` | `0.00%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Static DEM / Topography | **19.72%** | `0.807` | `12.96%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **14.27%** | `2.541` | `40.81%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Pressure | **11.61%** | `1.106` | `17.76%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **11.12%** | `0.781` | `12.54%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Satellite BTD / Dust | **8.25%** | `0.531` | `8.53%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Humidity | **8.24%** | `0.532` | `8.54%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.29%** | `1.086` | `17.44%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.51%** | `0.955` | `15.34%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **5.01%** | `1.549` | `24.88%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.80%** | `0.098` | `1.57%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.49%** | `0.170` | `2.73%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.95%** | `-0.027` | `-0.43%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.75%** | `-0.012` | `-0.19%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Static DEM / Topography | **18.82%** | `0.810` | `12.68%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Fire Hotspots (FIRMS) | **12.68%** | `1.859` | `29.11%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Pressure | **10.85%** | `0.741` | `11.60%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **10.74%** | `0.902` | `14.12%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Humidity | **8.38%** | `0.559` | `8.75%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **8.03%** | `0.945` | `14.80%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **7.92%** | `0.487` | `7.62%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **6.33%** | `0.869` | `13.61%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **6.11%** | `0.153` | `2.40%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **5.78%** | `0.838` | `13.12%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.44%** | `0.127` | `1.99%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.05%** | `-0.002` | `-0.03%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.88%** | `0.015` | `0.23%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Static DEM / Topography | **17.97%** | `0.736` | `11.77%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **14.46%** | `2.217` | `35.44%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **11.35%** | `1.043` | `16.67%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Pressure | **10.78%** | `0.953` | `15.23%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Humidity | **9.98%** | `0.786` | `12.56%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Satellite BTD / Dust | **8.48%** | `0.552` | `8.82%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.91%** | `0.859` | `13.73%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **5.61%** | `1.363` | `21.79%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.28%** | `0.907` | `14.50%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.07%** | `0.259` | `4.14%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.20%** | `0.194` | `3.10%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.06%** | `-0.034` | `-0.54%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.84%** | `0.012` | `0.19%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Static DEM / Topography | **19.37%** | `0.757` | `12.17%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **13.44%** | `2.366` | `38.05%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **10.79%** | `0.579` | `9.31%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Pressure | **10.78%** | `0.886` | `14.25%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Satellite BTD / Dust | **8.64%** | `0.386` | `6.21%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Humidity | **8.14%** | `0.582` | `9.36%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.62%** | `0.990` | `15.92%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.86%** | `0.902` | `14.50%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **5.78%** | `-0.002` | `-0.03%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **5.72%** | `0.793` | `12.75%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.27%** | `0.110` | `1.77%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.90%** | `-0.021` | `-0.34%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.69%** | `-0.014` | `-0.23%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Static DEM / Topography | **18.33%** | `0.844` | `13.59%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Fire Hotspots (FIRMS) | **13.10%** | `1.749` | `28.16%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Pressure | **11.20%** | `0.822` | `13.23%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Spatial Texture (3x3/Rad3) | **10.52%** | `0.981` | `15.79%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Humidity | **8.88%** | `0.671` | `10.80%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Satellite BTD / Dust | **8.69%** | `0.384` | `6.18%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Temp & Thermal (ECMWF) | **7.12%** | `0.771` | `12.41%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Wind (ECMWF) | **6.09%** | `0.743` | `11.96%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Boundary Layer (ECMWF) | **6.02%** | `0.034` | `0.55%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Satellite IR Bands (BT) | **6.00%** | `1.069` | `17.21%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Weather: Rain & Cloud (ECMWF) | **2.13%** | `0.132` | `2.12%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Temporal IR Tendency | **1.00%** | `-0.036` | `-0.58%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | Cloud & Quality Flags | **0.90%** | `0.027` | `0.43%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Static DEM / Topography | **26.22%** | `1.213` | `19.44%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **11.66%** | `2.159` | `34.60%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Humidity | **11.21%** | `0.729` | `11.69%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **9.33%** | `0.339` | `5.43%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **8.37%** | `1.098` | `17.60%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Satellite BTD / Dust | **6.76%** | `0.258` | `4.13%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **6.52%** | `0.798` | `12.79%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Pressure | **5.78%** | `0.824` | `13.21%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.76%** | `0.157` | `2.52%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **4.78%** | `0.827` | `13.26%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.50%** | `0.192` | `3.08%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Temporal IR Tendency | **0.84%** | `0.009` | `0.14%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.28%** | `-0.012` | `-0.19%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Static DEM / Topography | **25.29%** | `1.120` | `17.79%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **13.76%** | `2.356` | `37.41%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Humidity | **10.17%** | `0.850` | `13.50%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **8.36%** | `0.729` | `11.58%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **7.55%** | `0.995` | `15.80%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.38%** | `0.951` | `15.10%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Pressure | **7.10%** | `0.928` | `14.74%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Satellite BTD / Dust | **6.66%** | `0.580` | `9.21%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **5.29%** | `0.934` | `14.83%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **5.14%** | `0.533` | `8.46%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **1.97%** | `0.229` | `3.64%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.78%** | `0.013` | `0.21%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.54%** | `0.001` | `0.02%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Static DEM / Topography | **21.45%** | `0.666` | `10.72%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **12.67%** | `2.205` | `35.50%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **11.03%** | `1.354` | `21.80%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Satellite BTD / Dust | **10.11%** | `0.793` | `12.77%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Pressure | **8.83%** | `0.937` | `15.08%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Humidity | **8.68%** | `0.843` | `13.57%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **6.60%** | `1.392` | `22.41%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.46%** | `0.956` | `15.39%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.09%** | `0.379` | `6.10%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **4.99%** | `0.852` | `13.71%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.21%** | `0.226` | `3.64%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.01%** | `-0.018` | `-0.29%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.87%** | `0.001` | `0.02%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Static DEM / Topography | **19.37%** | `0.699` | `11.36%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **14.19%** | `2.364` | `38.41%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **12.00%** | `1.167` | `18.96%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Pressure | **11.15%** | `1.234` | `20.05%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Satellite BTD / Dust | **10.03%** | `0.421` | `6.84%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Humidity | **8.01%** | `0.605` | `9.83%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **6.61%** | `1.187` | `19.29%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **5.82%** | `1.578` | `25.64%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.33%** | `1.074` | `17.45%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **2.99%** | `0.433` | `7.04%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.73%** | `0.263` | `4.27%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.01%** | `-0.016` | `-0.26%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.76%** | `-0.013` | `-0.21%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Static DEM / Topography | **21.31%** | `1.066` | `16.87%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **13.21%** | `2.596` | `41.08%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Humidity | **11.28%** | `0.932` | `14.75%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **10.43%** | `1.314` | `20.79%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Satellite BTD / Dust | **7.67%** | `0.642` | `10.16%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Pressure | **7.46%** | `0.771` | `12.20%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **7.38%** | `1.041` | `16.47%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.07%** | `0.826` | `13.07%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.94%** | `0.499` | `7.90%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.56%** | `0.732` | `11.58%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.03%** | `0.206` | `3.26%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.08%** | `0.032` | `0.51%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.58%** | `-0.003` | `-0.05%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Static DEM / Topography | **20.74%** | `1.305` | `21.05%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **13.13%** | `2.751` | `44.38%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Pressure | **10.49%** | `1.388` | `22.39%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **10.23%** | `0.665` | `10.73%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Humidity | **10.22%** | `1.153` | `18.60%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Satellite BTD / Dust | **7.20%** | `0.680` | `10.97%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.95%** | `1.239` | `19.99%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **6.36%** | `0.927` | `14.95%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **6.29%** | `0.809` | `13.05%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.96%** | `0.479` | `7.73%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.15%** | `0.205` | `3.31%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.89%** | `0.046` | `0.74%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.41%** | `-0.030` | `-0.48%` |

## 3. Temporal 48h Horizon & Spatial Neighbor Ablation (Exact OOT Impact)

| Suite | Pipeline | Feature Set | Regime | Ablation | Baseline MAE | Ablated MAE | Delta MAE | Rel Increase (%) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.043 | 7.820 | **+1.777** | +29.41% |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.043 | 6.105 | **+0.062** | +1.03% |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.043 | 6.105 | **+0.062** | +1.03% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.255 | 7.968 | **+1.713** | +27.39% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.255 | 6.305 | **+0.050** | +0.80% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.255 | 6.183 | **+-0.072** | +-1.15% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.155 | 7.750 | **+1.595** | +25.91% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.155 | 6.326 | **+0.171** | +2.78% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.155 | 6.211 | **+0.056** | +0.91% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.226 | 7.991 | **+1.765** | +28.35% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.226 | 6.446 | **+0.220** | +3.53% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.226 | 6.258 | **+0.032** | +0.51% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.417 | 7.786 | **+1.369** | +21.33% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.417 | 6.712 | **+0.295** | +4.60% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.417 | 6.583 | **+0.166** | +2.59% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.339 | 7.501 | **+1.162** | +18.33% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.339 | 6.429 | **+0.090** | +1.42% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.339 | 6.402 | **+0.063** | +0.99% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.468 | 7.739 | **+1.271** | +19.65% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.468 | 6.763 | **+0.295** | +4.56% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.468 | 6.548 | **+0.080** | +1.24% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.155 | 7.155 | **+1.000** | +16.25% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.155 | 6.283 | **+0.128** | +2.08% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.155 | 6.177 | **+0.022** | +0.36% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.227 | 7.971 | **+1.744** | +28.01% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.227 | 6.298 | **+0.071** | +1.14% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.227 | 6.235 | **+0.008** | +0.13% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.387 | 7.560 | **+1.173** | +18.36% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.387 | 6.616 | **+0.229** | +3.58% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.387 | 6.507 | **+0.120** | +1.88% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.256 | 7.521 | **+1.265** | +20.22% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.256 | 6.438 | **+0.182** | +2.91% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.256 | 6.197 | **+-0.059** | +-0.94% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.219 | 8.041 | **+1.822** | +29.30% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.219 | 6.437 | **+0.218** | +3.50% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.219 | 6.314 | **+0.095** | +1.53% |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | `drop_all_history_t0_only` | 6.211 | 7.551 | **+1.340** | +21.57% |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | `drop_recent_history_3_24h` | 6.211 | 6.509 | **+0.298** | +4.80% |
| `v2` | `ir_pinball` | `full_ecmwf` | `single24h` | `drop_far_history_24_48h` | 6.211 | 6.331 | **+0.120** | +1.93% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.239 | 7.457 | **+1.218** | +19.52% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.239 | 6.495 | **+0.256** | +4.10% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.239 | 6.367 | **+0.128** | +2.05% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.297 | 8.268 | **+1.971** | +31.30% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.297 | 6.427 | **+0.130** | +2.06% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.297 | 6.401 | **+0.104** | +1.65% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.212 | 7.365 | **+1.153** | +18.56% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_spatial_neighbors` | 6.212 | 6.298 | **+0.086** | +1.38% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.212 | 6.295 | **+0.083** | +1.34% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.212 | 6.214 | **+0.002** | +0.03% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.154 | 7.187 | **+1.033** | +16.79% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_spatial_neighbors` | 6.154 | 6.479 | **+0.325** | +5.28% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.154 | 6.201 | **+0.047** | +0.76% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.154 | 6.150 | **+-0.004** | +-0.07% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.319 | 7.645 | **+1.326** | +20.98% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.319 | 6.609 | **+0.290** | +4.59% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.319 | 6.388 | **+0.069** | +1.09% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.199 | 8.630 | **+2.431** | +39.22% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.199 | 6.513 | **+0.314** | +5.07% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.199 | 6.508 | **+0.309** | +4.99% |

## 4. ST-SatGNN Component Attribution Share (Self vs Upwind Neighbors vs Edge Geometry)

| Feature Set | Regime | Self 48h IR (%) | Self Static Topo (%) | Upwind Neighbor IR (%) | Edge Geometry (%) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | `day` | **55.1%** | 15.1% | **28.2%** | 1.6% |
| `full_ecmwf` | `night` | **54.0%** | 13.0% | **31.5%** | 1.5% |

## 5. Skipped Directories

- `[v1] tabm/exp_2km_full_ecmwf_air4thai_single24h_pm25`: no fold_*.pt checkpoints found
- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_day_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_night_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] ssm_gru_vsn/exp_2km_full_ecmwf_air4thai_single24h_pm25`: no fold_*.pt checkpoints found
- `[v2] vsn_tcn_patch/exp_2km_full_ecmwf_air4thai_single24h_pm25`: no fold_*.pt checkpoints found
