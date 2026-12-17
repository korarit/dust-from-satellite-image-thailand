# Deep Learning Explainability & Attribution Report (PM25)

> Generated: `2026-12-17T14:47:45.992110+00:00`
> Evaluated runs: **18** | Skipped runs: **2**
> Methods: Pure-PyTorch Expected Gradients (GradientSHAP, K-Fold averaged) + Intrinsic `return_explain=True` + Exact K-Fold Ensemble Group/Feature PFI & Temporal/Spatial Ablation.

## 1. Executive Summary (Top Features per Model)

| Suite | Pipeline | Feature Set | Regime | Loss | Folds | OOT Subsample MAE | Top-5 GradientSHAP Features | Top-3 Group PFI (+MAE) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `tweedie` | 3 | **6.186** | `tpi_index`, `hotspot_upwind_frp_200km_48h`, `elevation_m`, `relief_m`, `blh_m` | Fire Hotspots (FIRMS) (`+1.80`), Weather: Temp & Thermal (ECMWF) (`+1.45`), Static DEM / Topography (`+1.13`) |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `tweedie` | 3 | **6.019** | `tpi_index`, `relief_m`, `elevation_m`, `hotspot_upwind_frp_200km_48h`, `aspect_sin` | Fire Hotspots (FIRMS) (`+1.65`), Weather: Temp & Thermal (ECMWF) (`+1.53`), Static DEM / Topography (`+1.20`) |
| `v1` | `tabm` | `full_ecmwf` | `day` | `tweedie` | 3 | **7.207** | `hotspot_upwind_frp_200km_48h`, `blh_m`, `humidity_mean_surround`, `elevation_m`, `dist_coast_km` | Fire Hotspots (FIRMS) (`+2.11`), Static DEM / Topography (`+1.07`), Weather: Pressure (`+1.04`) |
| `v1` | `tabm` | `full_ecmwf` | `night` | `tweedie` | 3 | **7.405** | `blh_m`, `hotspot_upwind_frp_200km_48h`, `dist_coast_km`, `elevation_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.10`), Weather: Humidity (`+1.52`), Static DEM / Topography (`+0.98`) |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `tweedie` | 3 | **6.021** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.00`), Satellite IR Bands (BT) (`+1.08`), Weather: Pressure (`+1.07`) |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `tweedie` | 3 | **6.034** | `hotspot_upwind_frp_200km_48h`, `btd_13_11`, `humidity_mean_surround`, `blh_m`, `elevation_m` | Fire Hotspots (FIRMS) (`+1.96`), Satellite IR Bands (BT) (`+1.34`), Weather: Temp & Thermal (ECMWF) (`+1.20`) |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `pinball` | 3 | **6.243** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `tpi_index`, `blh_m` | Fire Hotspots (FIRMS) (`+2.11`), Weather: Humidity (`+1.44`), Weather: Pressure (`+1.32`) |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `pinball` | 3 | **6.040** | `hotspot_upwind_frp_200km_48h`, `btd_13_11`, `humidity_mean_surround`, `btd_15_13_std_rad3`, `elevation_m` | Satellite IR Bands (BT) (`+2.32`), Fire Hotspots (FIRMS) (`+2.25`), Weather: Pressure (`+1.54`) |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `hybrid` | 3 | **5.976** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+2.06`), Weather: Pressure (`+1.05`), Weather: Humidity (`+0.95`) |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `hybrid` | 3 | **5.991** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `elevation_m` | Fire Hotspots (FIRMS) (`+2.27`), Satellite IR Bands (BT) (`+1.52`), Weather: Pressure (`+1.05`) |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `pinball` | 3 | **5.993** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+1.85`), Satellite IR Bands (BT) (`+1.44`), Weather: Pressure (`+1.03`) |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `pinball` | 3 | **6.031** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `elevation_m` | Fire Hotspots (FIRMS) (`+2.06`), Weather: Temp & Thermal (ECMWF) (`+1.20`), Satellite IR Bands (BT) (`+1.19`) |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `pinball` | 3 | **6.003** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `tpi_index`, `blh_m` | Fire Hotspots (FIRMS) (`+1.61`), Static DEM / Topography (`+1.24`), Weather: Humidity (`+1.00`) |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `pinball` | 3 | **5.959** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `tpi_index` | Fire Hotspots (FIRMS) (`+1.87`), Static DEM / Topography (`+1.43`), Satellite IR Bands (BT) (`+1.33`) |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `pinball` | 3 | **6.054** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `blh_m`, `btd_13_11`, `tpi_index` | Fire Hotspots (FIRMS) (`+1.95`), Weather: Humidity (`+1.07`), Weather: Wind (ECMWF) (`+0.93`) |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `pinball` | 3 | **6.049** | `hotspot_upwind_frp_200km_48h`, `btd_13_11`, `humidity_mean_surround`, `tpi_index`, `aspect_cos` | Fire Hotspots (FIRMS) (`+1.99`), Weather: Wind (ECMWF) (`+1.05`), Weather: Pressure (`+0.99`) |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `pinball` | 3 | **6.039** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `btd_13_11`, `blh_m`, `bt_b10` | Fire Hotspots (FIRMS) (`+1.62`), Static DEM / Topography (`+1.06`), Weather: Humidity (`+1.01`) |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `pinball` | 3 | **6.039** | `hotspot_upwind_frp_200km_48h`, `humidity_mean_surround`, `blh_m`, `btd_13_11`, `bt_b10` | Fire Hotspots (FIRMS) (`+2.25`), Weather: Humidity (`+1.38`), Weather: Pressure (`+1.20`) |

## 2. Physical Feature-Group Importance (GradientSHAP Share vs OOT Group PFI)

| Suite | Pipeline | Feature Set | Regime | Physical Group | GradientSHAP Share (%) | Group PFI Delta MAE | Rel MAE Increase (%) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Static DEM / Topography | **52.40%** | `1.126` | `18.20%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **8.49%** | `1.797` | `29.05%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.22%** | `1.447` | `23.39%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **5.98%** | `0.118` | `1.91%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Pressure | **5.38%** | `0.897` | `14.50%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Satellite BTD / Dust | **4.49%** | `0.622` | `10.05%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **4.37%** | `0.783` | `12.66%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Humidity | **4.32%** | `0.404` | `6.53%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **3.76%** | `0.456` | `7.37%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **3.51%** | `0.509` | `8.23%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **0.69%** | `0.024` | `0.39%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Temporal IR Tendency | **0.28%** | `0.002` | `0.03%` |
| `v1` | `itransformer` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.12%** | `0.001` | `0.02%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Static DEM / Topography | **53.86%** | `1.199` | `19.92%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **7.10%** | `1.650` | `27.41%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **6.53%** | `1.535` | `25.50%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Pressure | **5.52%** | `0.749` | `12.44%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **5.18%** | `0.407` | `6.76%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.69%** | `0.104` | `1.73%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Humidity | **4.34%** | `0.369` | `6.13%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **4.12%** | `0.619` | `10.28%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **3.91%** | `0.396` | `6.58%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Satellite BTD / Dust | **3.82%** | `0.315` | `5.23%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **0.53%** | `-0.022` | `-0.37%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.27%** | `0.001` | `0.02%` |
| `v1` | `itransformer` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.13%** | `-0.002` | `-0.03%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Static DEM / Topography | **24.26%** | `1.068` | `14.82%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Pressure | **13.75%** | `1.039` | `14.42%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **13.63%** | `0.179` | `2.48%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Humidity | **7.50%** | `0.860` | `11.93%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.45%** | `0.814` | `11.29%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **6.99%** | `0.553` | `7.67%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **6.46%** | `2.108` | `29.25%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **6.25%** | `0.157` | `2.18%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Satellite BTD / Dust | **5.10%** | `0.379` | `5.26%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **3.20%** | `0.511` | `7.09%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.80%** | `0.090` | `1.25%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Temporal IR Tendency | **2.43%** | `0.030` | `0.42%` |
| `v1` | `tabm` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.19%** | `-0.002` | `-0.03%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Static DEM / Topography | **24.50%** | `0.981` | `13.25%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Pressure | **14.48%** | `0.981` | `13.25%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **13.58%** | `0.470` | `6.35%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **7.25%** | `0.717` | `9.68%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Humidity | **7.10%** | `1.525` | `20.59%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **6.55%** | `0.526` | `7.10%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **6.54%** | `0.116` | `1.57%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **6.53%** | `2.095` | `28.29%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Satellite BTD / Dust | **4.71%** | `0.404` | `5.46%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **3.63%** | `0.323` | `4.36%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Temporal IR Tendency | **2.59%** | `0.106` | `1.43%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.44%** | `0.142` | `1.92%` |
| `v1` | `tabm` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.10%** | `0.032` | `0.43%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Static DEM / Topography | **21.31%** | `0.886` | `14.71%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **11.56%** | `0.637` | `10.58%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Humidity | **10.29%** | `0.928` | `15.41%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Pressure | **9.84%** | `1.067` | `17.72%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Satellite BTD / Dust | **9.19%** | `0.520` | `8.64%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **8.27%** | `1.999` | `33.20%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.67%** | `0.853` | `14.17%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **6.76%** | `1.085` | `18.02%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.68%** | `0.985` | `16.36%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.84%** | `0.606` | `10.06%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.57%** | `0.254` | `4.22%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.29%** | `-0.030` | `-0.50%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.75%** | `0.014` | `0.23%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Static DEM / Topography | **21.51%** | `0.804` | `13.32%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Pressure | **11.78%** | `1.194` | `19.79%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **11.68%** | `0.433` | `7.18%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Satellite BTD / Dust | **9.16%** | `0.583` | `9.66%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Humidity | **9.10%** | `0.708` | `11.73%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **8.11%** | `1.195` | `19.80%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **8.01%** | `1.956` | `32.42%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.64%** | `1.027` | `17.02%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **5.35%** | `1.343` | `22.26%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **5.04%** | `0.531` | `8.80%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.72%** | `0.190` | `3.15%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.98%** | `0.012` | `0.20%` |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.93%** | `0.001` | `0.02%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Static DEM / Topography | **22.89%** | `1.208` | `19.35%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **13.03%** | `0.933` | `14.95%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Humidity | **9.80%** | `1.438` | `23.03%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Satellite BTD / Dust | **9.03%** | `1.004` | `16.08%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **8.74%** | `2.114` | `33.86%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Pressure | **8.02%** | `1.322` | `21.18%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **7.63%** | `1.279` | `20.49%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.79%** | `1.095` | `17.54%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.83%** | `1.083` | `17.35%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **3.55%** | `0.775` | `12.41%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.19%** | `0.122` | `1.95%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Cloud & Quality Flags | **1.30%** | `-0.045` | `-0.72%` |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.21%** | `-0.001` | `-0.02%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Static DEM / Topography | **23.96%** | `1.296` | `21.46%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **13.17%** | `1.044` | `17.29%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Satellite BTD / Dust | **9.83%** | `1.250` | `20.70%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **9.57%** | `2.247` | `37.20%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Pressure | **9.07%** | `1.545` | `25.58%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Humidity | **8.76%** | `1.178` | `19.50%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.78%** | `2.323` | `38.46%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.71%** | `1.092` | `18.08%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **5.60%** | `1.122` | `18.58%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **3.02%** | `0.672` | `11.13%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.15%** | `0.179` | `2.96%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Cloud & Quality Flags | **1.31%** | `-0.010` | `-0.17%` |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.07%** | `0.057` | `0.94%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Static DEM / Topography | **22.98%** | `0.860` | `14.39%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **12.20%** | `0.388` | `6.49%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Humidity | **10.16%** | `0.954` | `15.96%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Satellite BTD / Dust | **9.12%** | `0.636` | `10.64%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Pressure | **8.88%** | `1.053` | `17.62%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **8.21%** | `2.060` | `34.47%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.06%** | `0.810` | `13.55%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **6.65%** | `0.600` | `10.04%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.49%** | `0.932` | `15.60%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.55%** | `0.594` | `9.94%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.45%** | `0.133` | `2.23%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.41%** | `-0.051` | `-0.85%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.82%** | `0.045` | `0.75%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Static DEM / Topography | **21.57%** | `0.875` | `14.61%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Pressure | **12.48%** | `1.055` | `17.61%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **11.28%** | `0.799` | `13.34%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Humidity | **8.96%** | `0.865` | `14.44%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Satellite BTD / Dust | **8.75%** | `0.678` | `11.32%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **8.45%** | `2.266` | `37.82%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.55%** | `1.032` | `17.23%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **5.93%** | `1.517` | `25.32%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.60%** | `1.004` | `16.76%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.62%** | `0.513` | `8.56%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.69%** | `0.161` | `2.69%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.11%** | `0.011` | `0.18%` |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | Cloud & Quality Flags | **1.01%** | `-0.023` | `-0.38%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Static DEM / Topography | **21.30%** | `0.855` | `14.27%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **11.68%** | `0.602` | `10.04%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Humidity | **10.50%** | `0.861` | `14.37%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Pressure | **9.64%** | `1.035` | `17.27%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Satellite BTD / Dust | **9.61%** | `0.625` | `10.43%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **7.93%** | `1.850` | `30.87%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.24%** | `0.815` | `13.60%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **7.11%** | `1.440` | `24.03%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.25%** | `0.953` | `15.90%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.73%** | `0.548` | `9.14%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.57%** | `0.200` | `3.34%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.37%** | `-0.068` | `-1.14%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | Cloud & Quality Flags | **1.06%** | `0.021` | `0.35%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Static DEM / Topography | **20.94%** | `0.851` | `14.11%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Pressure | **11.82%** | `1.093` | `18.12%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **11.31%** | `0.558` | `9.25%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Humidity | **9.69%** | `0.907` | `15.04%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Satellite BTD / Dust | **9.62%** | `0.800` | `13.27%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **8.14%** | `2.065` | `34.24%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.56%** | `1.201` | `19.91%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.93%** | `1.095` | `18.16%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **5.76%** | `1.192` | `19.77%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.70%** | `0.603` | `10.00%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.59%** | `0.156` | `2.59%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.00%** | `0.018` | `0.30%` |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.95%** | `-0.002` | `-0.03%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Static DEM / Topography | **26.43%** | `1.242` | `20.69%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Humidity | **10.48%** | `1.005` | `16.74%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **10.14%** | `0.461` | `7.68%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **9.54%** | `1.608` | `26.79%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Satellite BTD / Dust | **8.07%** | `0.694` | `11.56%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Pressure | **7.33%** | `0.837` | `13.94%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **7.12%** | `0.773` | `12.88%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **6.93%** | `0.580` | `9.66%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **5.79%** | `0.811` | `13.51%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.23%** | `0.576` | `9.60%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.59%** | `0.111` | `1.85%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.04%** | `-0.007` | `-0.12%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.32%** | `-0.011` | `-0.18%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Static DEM / Topography | **25.11%** | `1.433` | `24.05%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Humidity | **10.01%** | `0.973` | `16.33%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Satellite BTD / Dust | **9.22%** | `0.751` | `12.60%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Pressure | **9.10%** | `1.192` | `20.00%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **8.99%** | `1.873` | `31.43%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **8.70%** | `0.572` | `9.60%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.87%** | `0.840` | `14.10%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **6.53%** | `1.102` | `18.49%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.46%** | `1.332` | `22.35%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **4.50%** | `0.541` | `9.08%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.27%** | `0.228` | `3.83%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.92%** | `0.025` | `0.42%` |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.32%** | `-0.002` | `-0.03%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Static DEM / Topography | **20.35%** | `0.738` | `12.19%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **11.84%** | `0.729` | `12.04%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Pressure | **10.36%** | `0.863` | `14.26%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Humidity | **10.19%** | `1.068` | `17.64%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Satellite BTD / Dust | **9.16%** | `0.631` | `10.42%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **7.93%** | `0.910` | `15.03%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **7.68%** | `1.947` | `32.16%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **6.45%** | `0.858` | `14.17%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **6.15%** | `0.793` | `13.10%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **5.08%** | `0.928` | `15.33%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.60%** | `0.240` | `3.96%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.21%** | `-0.017` | `-0.28%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | Cloud & Quality Flags | **1.00%** | `0.030` | `0.50%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Static DEM / Topography | **21.36%** | `0.665` | `10.99%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **12.68%** | `0.644` | `10.65%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Pressure | **11.01%** | `0.990` | `16.37%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Satellite BTD / Dust | **10.87%** | `0.628` | `10.38%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Humidity | **9.24%** | `0.899` | `14.86%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **8.07%** | `1.992` | `32.93%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.10%** | `0.889` | `14.70%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **6.05%** | `0.838` | `13.85%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **5.47%** | `1.047` | `17.31%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **3.42%** | `0.611` | `10.10%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.44%** | `0.289` | `4.78%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Temporal IR Tendency | **1.28%** | `0.043` | `0.71%` |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | Cloud & Quality Flags | **1.02%** | `0.018` | `0.30%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Static DEM / Topography | **21.26%** | `1.061` | `17.57%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Humidity | **11.59%** | `1.011` | `16.74%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Fire Hotspots (FIRMS) | **10.24%** | `1.622` | `26.86%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Satellite IR Bands (BT) | **9.23%** | `0.721` | `11.94%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Spatial Texture (3x3/Rad3) | **9.13%** | `0.579` | `9.59%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Pressure | **8.63%** | `0.910` | `15.07%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Satellite BTD / Dust | **8.58%** | `0.698` | `11.56%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Wind (ECMWF) | **6.43%** | `0.891` | `14.75%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Temp & Thermal (ECMWF) | **5.96%** | `0.601` | `9.95%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Boundary Layer (ECMWF) | **4.88%** | `0.554` | `9.17%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Weather: Rain & Cloud (ECMWF) | **2.26%** | `0.138` | `2.29%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Temporal IR Tendency | **1.18%** | `0.036` | `0.60%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | Cloud & Quality Flags | **0.61%** | `-0.015` | `-0.25%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Static DEM / Topography | **18.90%** | `1.029` | `17.04%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Humidity | **11.03%** | `1.377` | `22.80%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Fire Hotspots (FIRMS) | **10.86%** | `2.252` | `37.29%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Pressure | **10.33%** | `1.200` | `19.87%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Spatial Texture (3x3/Rad3) | **9.27%** | `0.543` | `8.99%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Satellite BTD / Dust | **8.24%** | `0.479` | `7.93%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Temp & Thermal (ECMWF) | **7.70%** | `0.868` | `14.37%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Satellite IR Bands (BT) | **7.28%** | `1.083` | `17.93%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Wind (ECMWF) | **6.35%** | `1.061` | `17.57%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Boundary Layer (ECMWF) | **5.75%** | `0.925` | `15.32%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Weather: Rain & Cloud (ECMWF) | **2.68%** | `0.275` | `4.55%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Temporal IR Tendency | **0.96%** | `0.098` | `1.62%` |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | Cloud & Quality Flags | **0.64%** | `-0.009` | `-0.15%` |

## 3. Temporal 48h Horizon & Spatial Neighbor Ablation (Exact OOT Impact)

| Suite | Pipeline | Feature Set | Regime | Ablation | Baseline MAE | Ablated MAE | Delta MAE | Rel Increase (%) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.186 | 8.798 | **+2.612** | +42.22% |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.186 | 6.493 | **+0.307** | +4.96% |
| `v1` | `itransformer` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.186 | 6.360 | **+0.174** | +2.81% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.019 | 8.181 | **+2.162** | +35.92% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.019 | 6.272 | **+0.253** | +4.20% |
| `v1` | `itransformer` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.019 | 5.990 | **+-0.029** | +-0.48% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.021 | 8.063 | **+2.042** | +33.91% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.021 | 6.350 | **+0.329** | +5.46% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.021 | 6.237 | **+0.216** | +3.59% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.034 | 8.385 | **+2.351** | +38.96% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.034 | 6.300 | **+0.266** | +4.41% |
| `v1` | `temporal_ir_net` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.034 | 6.136 | **+0.102** | +1.69% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.243 | 7.177 | **+0.934** | +14.96% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.243 | 6.305 | **+0.062** | +0.99% |
| `v1` | `tft_lite` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.243 | 6.233 | **+-0.010** | +-0.16% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.040 | 7.770 | **+1.730** | +28.64% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.040 | 6.368 | **+0.328** | +5.43% |
| `v1` | `tft_lite` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.040 | 6.267 | **+0.227** | +3.76% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 5.976 | 7.594 | **+1.618** | +27.07% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 5.976 | 6.205 | **+0.229** | +3.83% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 5.976 | 6.156 | **+0.180** | +3.01% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 5.991 | 8.033 | **+2.042** | +34.08% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 5.991 | 6.162 | **+0.171** | +2.85% |
| `v2` | `ir_hybrid` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 5.991 | 6.075 | **+0.084** | +1.40% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 5.993 | 7.622 | **+1.629** | +27.18% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 5.993 | 6.235 | **+0.242** | +4.04% |
| `v2` | `ir_pinball` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 5.993 | 6.138 | **+0.145** | +2.42% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.031 | 7.736 | **+1.705** | +28.27% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.031 | 6.284 | **+0.253** | +4.20% |
| `v2` | `ir_pinball` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.031 | 6.098 | **+0.067** | +1.11% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.003 | 7.310 | **+1.307** | +21.77% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.003 | 6.287 | **+0.284** | +4.73% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.003 | 6.109 | **+0.106** | +1.77% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 5.959 | 7.741 | **+1.782** | +29.90% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 5.959 | 6.245 | **+0.286** | +4.80% |
| `v2` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 5.959 | 6.178 | **+0.219** | +3.67% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.054 | 7.138 | **+1.084** | +17.91% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_spatial_neighbors` | 6.054 | 6.221 | **+0.167** | +2.76% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.054 | 6.187 | **+0.133** | +2.20% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.054 | 6.066 | **+0.012** | +0.20% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.049 | 7.104 | **+1.055** | +17.44% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_spatial_neighbors` | 6.049 | 6.244 | **+0.195** | +3.22% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.049 | 6.174 | **+0.125** | +2.07% |
| `v2` | `st_sat_gnn` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.049 | 6.133 | **+0.084** | +1.39% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_all_history_t0_only` | 6.039 | 7.291 | **+1.252** | +20.73% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_recent_history_3_24h` | 6.039 | 6.272 | **+0.233** | +3.86% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `drop_far_history_24_48h` | 6.039 | 6.110 | **+0.071** | +1.18% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_all_history_t0_only` | 6.039 | 8.036 | **+1.997** | +33.07% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_recent_history_3_24h` | 6.039 | 6.294 | **+0.255** | +4.22% |
| `v2` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `drop_far_history_24_48h` | 6.039 | 6.158 | **+0.119** | +1.97% |

## 4. ST-SatGNN Component Attribution Share (Self vs Upwind Neighbors vs Edge Geometry)

| Feature Set | Regime | Self 48h IR (%) | Self Static Topo (%) | Upwind Neighbor IR (%) | Edge Geometry (%) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | `day` | **56.2%** | 14.4% | **27.7%** | 1.7% |
| `full_ecmwf` | `night` | **52.9%** | 14.4% | **31.0%** | 1.8% |

## 5. Skipped Directories

- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_day_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_night_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
