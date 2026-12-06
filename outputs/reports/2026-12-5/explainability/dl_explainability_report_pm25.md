# Deep Learning Explainability & Attribution Report (PM25)

> Generated: `2026-12-06T09:24:54.063437+00:00`
> Evaluated runs: **54** | Skipped runs: **6**
> Methods: Pure-PyTorch Expected Gradients (GradientSHAP, K-Fold averaged) + Intrinsic `return_explain=True` + Exact K-Fold Ensemble Group/Feature PFI & Temporal/Spatial Ablation.

## 1. Executive Summary (Top Features per Model)

| Suite | Pipeline | Feature Set | Regime | Loss | Folds | OOT Subsample MAE | Top-5 GradientSHAP Features | Top-3 Group PFI (+MAE) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `v1` | `itransformer` | `full` | `day` | `tweedie` | 3 | **7.113** | `elevation_m`, `dist_coast_km`, `elevation_std`, `tpi_index`, `slope_deg` | Weather: Humidity (`+3.00`), Weather: Pressure (`+1.42`), Static DEM / Topography (`+1.18`) |
| `v1` | `itransformer` | `full` | `night` | `tweedie` | 3 | **6.839** | `elevation_m`, `dist_coast_km`, `elevation_std`, `tpi_index`, `slope_deg` | Weather: Humidity (`+3.69`), Weather: Pressure (`+1.62`), Satellite IR Bands (BT) (`+1.32`) |
| `v1` | `itransformer` | `full` | `single24h` | `tweedie` | 3 | **6.776** | `elevation_m`, `dist_coast_km`, `elevation_std`, `tpi_index`, `slope_deg` | Weather: Humidity (`+3.03`), Weather: Pressure (`+1.76`), Static DEM / Topography (`+1.02`) |
| `v1` | `itransformer` | `pure_satellite` | `day` | `tweedie` | 3 | **7.067** | `dist_coast_km`, `tpi_index`, `elevation_std`, `elevation_m`, `slope_deg` | Satellite BTD / Dust (`+2.67`), Static DEM / Topography (`+2.12`), Satellite IR Bands (BT) (`+1.38`) |
| `v1` | `itransformer` | `pure_satellite` | `night` | `tweedie` | 3 | **6.972** | `dist_coast_km`, `elevation_m`, `elevation_std`, `tpi_index`, `btd_13_11` | Satellite BTD / Dust (`+2.58`), Static DEM / Topography (`+2.17`), Satellite IR Bands (BT) (`+2.04`) |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | `tweedie` | 3 | **7.337** | `dist_coast_km`, `elevation_m`, `bt_b10`, `tpi_index`, `elevation_std` | Satellite BTD / Dust (`+2.58`), Static DEM / Topography (`+2.17`), Satellite IR Bands (BT) (`+1.77`) |
| `v1` | `tabm` | `full` | `day` | `tweedie` | 3 | **7.734** | `bt_b07`, `bt_b10`, `humidity_mean_surround`, `btd_13_07`, `dist_coast_km` | Satellite IR Bands (BT) (`+3.92`), Weather: Humidity (`+2.74`), Weather: Pressure (`+1.98`) |
| `v1` | `tabm` | `full` | `night` | `tweedie` | 3 | **7.889** | `bt_b10`, `pressure_mean_surround`, `dist_coast_km`, `humidity_mean_surround`, `tpi_index` | Weather: Humidity (`+3.91`), Satellite IR Bands (BT) (`+2.32`), Weather: Pressure (`+1.63`) |
| `v1` | `tabm` | `full` | `single24h` | `tweedie` | 3 | **7.631** | `bt_b10`, `bt_b07`, `dist_coast_km`, `elevation_m`, `humidity_mean_surround` | Weather: Humidity (`+3.89`), Satellite IR Bands (BT) (`+3.36`), Weather: Pressure (`+1.63`) |
| `v1` | `tabm` | `pure_satellite` | `day` | `tweedie` | 3 | **7.626** | `bt_b10`, `dist_coast_km`, `bt_b07`, `elevation_m`, `btd_13_07` | Satellite IR Bands (BT) (`+5.91`), Satellite BTD / Dust (`+2.33`), Static DEM / Topography (`+2.11`) |
| `v1` | `tabm` | `pure_satellite` | `night` | `tweedie` | 3 | **8.032** | `bt_b10`, `bt_b07`, `elevation_m`, `btd_13_11`, `dist_coast_km` | Satellite IR Bands (BT) (`+9.36`), Satellite BTD / Dust (`+5.42`), Temporal IR Tendency (`+2.30`) |
| `v1` | `tabm` | `pure_satellite` | `single24h` | `tweedie` | 3 | **7.580** | `bt_b10`, `b15_std_3x3`, `bt_b07`, `dist_coast_km`, `b13_std_3x3` | Satellite IR Bands (BT) (`+6.01`), Satellite BTD / Dust (`+2.65`), Temporal IR Tendency (`+2.56`) |
| `v1` | `temporal_ir_net` | `full` | `day` | `tweedie` | 3 | **6.549** | `humidity_mean_surround`, `btd_13_11`, `btd_13_07`, `bt_b07`, `tpi_index` | Weather: Humidity (`+3.17`), Spatial Texture (3x3/Rad3) (`+2.41`), Weather: Pressure (`+2.05`) |
| `v1` | `temporal_ir_net` | `full` | `night` | `tweedie` | 3 | **6.580** | `humidity_mean_surround`, `btd_13_11`, `humidity_std_surround`, `dist_coast_km`, `tpi_index` | Weather: Humidity (`+3.59`), Weather: Pressure (`+2.05`), Spatial Texture (3x3/Rad3) (`+1.91`) |
| `v1` | `temporal_ir_net` | `full` | `single24h` | `tweedie` | 3 | **6.648** | `humidity_mean_surround`, `btd_13_11`, `bt_b07`, `humidity_std_surround`, `bt_b10` | Weather: Humidity (`+3.46`), Spatial Texture (3x3/Rad3) (`+2.54`), Weather: Pressure (`+1.68`) |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | `tweedie` | 3 | **6.520** | `bt_b10`, `btd_13_11`, `bt_b07`, `btd_13_07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+5.75`), Satellite BTD / Dust (`+4.57`), Satellite IR Bands (BT) (`+3.78`) |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | `tweedie` | 3 | **6.373** | `btd_13_07`, `btd_13_11`, `bt_b10`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+5.97`), Satellite IR Bands (BT) (`+5.53`), Satellite BTD / Dust (`+5.00`) |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | `tweedie` | 3 | **6.601** | `bt_b07`, `bt_b10`, `btd_13_11`, `btd_13_07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+4.92`), Satellite IR Bands (BT) (`+4.01`), Satellite BTD / Dust (`+3.39`) |
| `v1` | `tft_lite` | `full` | `day` | `pinball` | 3 | **6.398** | `humidity_mean_surround`, `btd_13_11`, `bt_b10`, `bt_b07`, `dist_coast_km` | Weather: Humidity (`+3.69`), Satellite IR Bands (BT) (`+2.81`), Spatial Texture (3x3/Rad3) (`+2.55`) |
| `v1` | `tft_lite` | `full` | `night` | `pinball` | 3 | **6.749** | `btd_13_11`, `humidity_mean_surround`, `bt_b10`, `humidity_std_surround`, `dist_coast_km` | Weather: Humidity (`+3.52`), Spatial Texture (3x3/Rad3) (`+2.68`), Weather: Pressure (`+1.95`) |
| `v1` | `tft_lite` | `full` | `single24h` | `pinball` | 3 | **6.855** | `btd_13_11`, `bt_b10`, `bt_b07`, `humidity_mean_surround`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+4.97`), Satellite IR Bands (BT) (`+4.24`), Weather: Humidity (`+3.23`) |
| `v1` | `tft_lite` | `pure_satellite` | `day` | `pinball` | 3 | **6.418** | `btd_13_07`, `btd_13_11`, `bt_b10`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+7.92`), Satellite IR Bands (BT) (`+3.84`), Satellite BTD / Dust (`+2.81`) |
| `v1` | `tft_lite` | `pure_satellite` | `night` | `pinball` | 3 | **6.284** | `btd_13_11`, `bt_b10`, `btd_13_07`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+6.41`), Satellite IR Bands (BT) (`+4.97`), Satellite BTD / Dust (`+4.63`) |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | `pinball` | 3 | **6.567** | `btd_13_07`, `btd_13_11`, `bt_b07`, `bt_b10`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+8.85`), Satellite IR Bands (BT) (`+6.96`), Satellite BTD / Dust (`+3.27`) |
| `v2` | `ir_hybrid` | `full` | `day` | `hybrid` | 3 | **6.462** | `humidity_mean_surround`, `btd_13_11`, `humidity_std_surround`, `dist_coast_km`, `tpi_index` | Weather: Humidity (`+3.27`), Weather: Pressure (`+2.03`), Spatial Texture (3x3/Rad3) (`+1.89`) |
| `v2` | `ir_hybrid` | `full` | `night` | `hybrid` | 3 | **6.454** | `humidity_mean_surround`, `btd_13_11`, `humidity_std_surround`, `bt_b10`, `bt_b07` | Weather: Humidity (`+3.39`), Spatial Texture (3x3/Rad3) (`+1.86`), Weather: Pressure (`+1.85`) |
| `v2` | `ir_hybrid` | `full` | `single24h` | `hybrid` | 3 | **6.675** | `humidity_mean_surround`, `btd_13_11`, `bt_b07`, `bt_b10`, `humidity_std_surround` | Weather: Humidity (`+3.31`), Spatial Texture (3x3/Rad3) (`+2.33`), Weather: Pressure (`+1.59`) |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | `hybrid` | 3 | **6.445** | `bt_b10`, `btd_13_11`, `bt_b07`, `btd_13_07`, `dist_coast_km` | Satellite IR Bands (BT) (`+4.71`), Satellite BTD / Dust (`+4.30`), Spatial Texture (3x3/Rad3) (`+4.13`) |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | `hybrid` | 3 | **6.419** | `btd_13_11`, `btd_13_07`, `bt_b10`, `dist_coast_km`, `bt_b07` | Spatial Texture (3x3/Rad3) (`+4.52`), Satellite IR Bands (BT) (`+4.34`), Satellite BTD / Dust (`+3.63`) |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | `hybrid` | 3 | **6.531** | `bt_b07`, `btd_13_11`, `bt_b10`, `btd_13_07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+4.32`), Satellite IR Bands (BT) (`+4.08`), Satellite BTD / Dust (`+3.29`) |
| `v2` | `ir_pinball` | `full` | `day` | `pinball` | 3 | **6.311** | `humidity_mean_surround`, `btd_13_11`, `humidity_std_surround`, `dist_coast_km`, `bt_b10` | Weather: Humidity (`+3.12`), Weather: Pressure (`+2.06`), Spatial Texture (3x3/Rad3) (`+1.80`) |
| `v2` | `ir_pinball` | `full` | `night` | `pinball` | 3 | **6.509** | `humidity_mean_surround`, `btd_13_11`, `humidity_std_surround`, `bt_b10`, `bt_b07` | Weather: Humidity (`+3.50`), Weather: Pressure (`+1.88`), Satellite IR Bands (BT) (`+1.79`) |
| `v2` | `ir_pinball` | `full` | `single24h` | `pinball` | 3 | **6.660** | `humidity_mean_surround`, `btd_13_11`, `bt_b07`, `humidity_std_surround`, `bt_b10` | Weather: Humidity (`+3.27`), Spatial Texture (3x3/Rad3) (`+2.26`), Satellite IR Bands (BT) (`+1.72`) |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | `pinball` | 3 | **6.463** | `btd_13_11`, `bt_b10`, `bt_b07`, `btd_13_07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+5.27`), Satellite BTD / Dust (`+4.49`), Satellite IR Bands (BT) (`+3.45`) |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | `pinball` | 3 | **6.320** | `btd_13_11`, `bt_b10`, `btd_13_07`, `dist_coast_km`, `bt_b07` | Satellite IR Bands (BT) (`+4.04`), Spatial Texture (3x3/Rad3) (`+3.98`), Satellite BTD / Dust (`+2.95`) |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | `pinball` | 3 | **6.554** | `bt_b10`, `btd_13_11`, `bt_b07`, `btd_13_07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+5.06`), Satellite BTD / Dust (`+3.35`), Satellite IR Bands (BT) (`+3.23`) |
| `v2` | `ssm_gru_vsn` | `full` | `day` | `pinball` | 3 | **6.353** | `humidity_mean_surround`, `btd_13_11`, `bt_b10`, `humidity_std_surround`, `dist_coast_km` | Weather: Humidity (`+3.10`), Satellite IR Bands (BT) (`+2.28`), Weather: Pressure (`+1.77`) |
| `v2` | `ssm_gru_vsn` | `full` | `night` | `pinball` | 3 | **6.645** | `humidity_mean_surround`, `btd_13_11`, `humidity_std_surround`, `bt_b10`, `bt_b07` | Weather: Humidity (`+3.45`), Spatial Texture (3x3/Rad3) (`+1.77`), Weather: Pressure (`+1.65`) |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | `pinball` | 3 | **6.769** | `humidity_mean_surround`, `btd_13_11`, `bt_b10`, `bt_b07`, `humidity_std_surround` | Weather: Humidity (`+2.65`), Spatial Texture (3x3/Rad3) (`+1.89`), Satellite IR Bands (BT) (`+1.77`) |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | `pinball` | 3 | **6.559** | `bt_b10`, `btd_13_11`, `btd_13_07`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+7.94`), Satellite IR Bands (BT) (`+3.76`), Satellite BTD / Dust (`+3.53`) |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | `pinball` | 3 | **6.482** | `bt_b10`, `btd_13_11`, `btd_13_07`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+6.47`), Satellite IR Bands (BT) (`+3.54`), Satellite BTD / Dust (`+2.90`) |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | `pinball` | 3 | **6.535** | `bt_b10`, `btd_13_11`, `btd_13_07`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+5.76`), Satellite IR Bands (BT) (`+3.56`), Satellite BTD / Dust (`+3.13`) |
| `v2` | `st_sat_gnn` | `full` | `day` | `pinball` | 3 | **6.410** | `humidity_mean_surround`, `btd_13_11`, `elevation_std`, `tpi_index`, `dist_coast_km` | Weather: Humidity (`+3.11`), Spatial Texture (3x3/Rad3) (`+2.26`), Weather: Pressure (`+1.93`) |
| `v2` | `st_sat_gnn` | `full` | `night` | `pinball` | 3 | **6.568** | `humidity_mean_surround`, `btd_13_11`, `humidity_std_surround`, `bt_b10`, `elevation_std` | Weather: Humidity (`+3.18`), Spatial Texture (3x3/Rad3) (`+1.83`), Weather: Pressure (`+1.68`) |
| `v2` | `st_sat_gnn` | `full` | `single24h` | `pinball` | 3 | **6.633** | `humidity_mean_surround`, `btd_13_11`, `bt_b10`, `humidity_std_surround`, `bt_b07` | Weather: Humidity (`+3.23`), Spatial Texture (3x3/Rad3) (`+2.43`), Weather: Pressure (`+1.47`) |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | `pinball` | 3 | **6.429** | `bt_b10`, `btd_13_11`, `bt_b07`, `elevation_std`, `btd_13_07` | Spatial Texture (3x3/Rad3) (`+4.49`), Satellite IR Bands (BT) (`+4.18`), Satellite BTD / Dust (`+3.79`) |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | `pinball` | 3 | **6.291** | `btd_13_11`, `bt_b10`, `btd_13_07`, `bt_b07`, `dist_coast_km` | Satellite IR Bands (BT) (`+4.41`), Spatial Texture (3x3/Rad3) (`+4.16`), Satellite BTD / Dust (`+3.66`) |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | `pinball` | 3 | **6.545** | `bt_b07`, `bt_b10`, `btd_13_11`, `btd_13_07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+4.89`), Satellite IR Bands (BT) (`+3.77`), Satellite BTD / Dust (`+3.50`) |
| `v2` | `vsn_tcn_patch` | `full` | `day` | `pinball` | 3 | **6.501** | `humidity_mean_surround`, `btd_13_11`, `bt_b10`, `bt_b07`, `dist_coast_km` | Weather: Humidity (`+3.41`), Spatial Texture (3x3/Rad3) (`+2.82`), Weather: Pressure (`+2.05`) |
| `v2` | `vsn_tcn_patch` | `full` | `night` | `pinball` | 3 | **6.680** | `humidity_mean_surround`, `btd_13_11`, `bt_b10`, `dist_coast_km`, `humidity_std_surround` | Weather: Humidity (`+3.24`), Spatial Texture (3x3/Rad3) (`+2.31`), Satellite IR Bands (BT) (`+2.24`) |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | `pinball` | 3 | **6.988** | `humidity_mean_surround`, `btd_13_11`, `bt_b07`, `bt_b10`, `dist_coast_km` | Weather: Humidity (`+3.05`), Spatial Texture (3x3/Rad3) (`+2.58`), Satellite IR Bands (BT) (`+2.29`) |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | `pinball` | 3 | **6.366** | `bt_b10`, `btd_13_11`, `btd_13_07`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+7.90`), Satellite IR Bands (BT) (`+5.43`), Satellite BTD / Dust (`+3.92`) |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | `pinball` | 3 | **6.286** | `bt_b10`, `btd_13_11`, `btd_13_07`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+7.12`), Satellite IR Bands (BT) (`+5.45`), Satellite BTD / Dust (`+3.04`) |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | `pinball` | 3 | **6.619** | `bt_b10`, `btd_13_11`, `btd_13_07`, `bt_b07`, `dist_coast_km` | Spatial Texture (3x3/Rad3) (`+8.86`), Satellite IR Bands (BT) (`+3.98`), Satellite BTD / Dust (`+3.25`) |

## 2. Physical Feature-Group Importance (GradientSHAP Share vs OOT Group PFI)

| Suite | Pipeline | Feature Set | Regime | Physical Group | GradientSHAP Share (%) | Group PFI Delta MAE | Rel MAE Increase (%) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: |
| `v1` | `itransformer` | `full` | `day` | Static DEM / Topography | **59.85%** | `1.175` | `16.52%` |
| `v1` | `itransformer` | `full` | `day` | Weather: Humidity | **12.28%** | `2.998` | `42.15%` |
| `v1` | `itransformer` | `full` | `day` | Weather: Pressure | **9.19%** | `1.423` | `20.01%` |
| `v1` | `itransformer` | `full` | `day` | Satellite BTD / Dust | **7.23%** | `1.141` | `16.04%` |
| `v1` | `itransformer` | `full` | `day` | Spatial Texture (3x3/Rad3) | **5.79%** | `0.950` | `13.36%` |
| `v1` | `itransformer` | `full` | `day` | Satellite IR Bands (BT) | **5.10%** | `1.115` | `15.68%` |
| `v1` | `itransformer` | `full` | `day` | Temporal IR Tendency | **0.40%** | `-0.017` | `-0.24%` |
| `v1` | `itransformer` | `full` | `day` | Cloud & Quality Flags | **0.15%** | `-0.007` | `-0.10%` |
| `v1` | `itransformer` | `full` | `night` | Static DEM / Topography | **58.90%** | `1.111` | `16.25%` |
| `v1` | `itransformer` | `full` | `night` | Weather: Pressure | **10.77%** | `1.625` | `23.76%` |
| `v1` | `itransformer` | `full` | `night` | Weather: Humidity | **10.66%** | `3.686` | `53.90%` |
| `v1` | `itransformer` | `full` | `night` | Satellite BTD / Dust | **6.77%** | `1.171` | `17.12%` |
| `v1` | `itransformer` | `full` | `night` | Satellite IR Bands (BT) | **6.45%** | `1.322` | `19.33%` |
| `v1` | `itransformer` | `full` | `night` | Spatial Texture (3x3/Rad3) | **6.03%** | `0.861` | `12.59%` |
| `v1` | `itransformer` | `full` | `night` | Temporal IR Tendency | **0.29%** | `-0.012` | `-0.17%` |
| `v1` | `itransformer` | `full` | `night` | Cloud & Quality Flags | **0.13%** | `-0.001` | `-0.01%` |
| `v1` | `itransformer` | `full` | `single24h` | Static DEM / Topography | **54.63%** | `1.018` | `15.02%` |
| `v1` | `itransformer` | `full` | `single24h` | Weather: Pressure | **10.40%** | `1.763` | `26.02%` |
| `v1` | `itransformer` | `full` | `single24h` | Weather: Humidity | **10.32%** | `3.032` | `44.75%` |
| `v1` | `itransformer` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **8.50%** | `0.586` | `8.65%` |
| `v1` | `itransformer` | `full` | `single24h` | Satellite BTD / Dust | **8.16%** | `0.803` | `11.85%` |
| `v1` | `itransformer` | `full` | `single24h` | Satellite IR Bands (BT) | **7.35%** | `0.666` | `9.83%` |
| `v1` | `itransformer` | `full` | `single24h` | Temporal IR Tendency | **0.38%** | `-0.009` | `-0.13%` |
| `v1` | `itransformer` | `full` | `single24h` | Cloud & Quality Flags | **0.27%** | `0.002` | `0.03%` |
| `v1` | `itransformer` | `pure_satellite` | `day` | Static DEM / Topography | **61.12%** | `2.116` | `29.94%` |
| `v1` | `itransformer` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **16.31%** | `1.379` | `19.51%` |
| `v1` | `itransformer` | `pure_satellite` | `day` | Satellite BTD / Dust | **11.15%** | `2.675` | `37.85%` |
| `v1` | `itransformer` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **10.37%** | `1.200` | `16.98%` |
| `v1` | `itransformer` | `pure_satellite` | `day` | Temporal IR Tendency | **0.82%** | `-0.041` | `-0.58%` |
| `v1` | `itransformer` | `pure_satellite` | `day` | Cloud & Quality Flags | **0.23%** | `-0.002` | `-0.03%` |
| `v1` | `itransformer` | `pure_satellite` | `night` | Static DEM / Topography | **58.76%** | `2.166` | `31.07%` |
| `v1` | `itransformer` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **14.26%** | `2.044` | `29.32%` |
| `v1` | `itransformer` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **13.99%** | `1.398` | `20.05%` |
| `v1` | `itransformer` | `pure_satellite` | `night` | Satellite BTD / Dust | **11.72%** | `2.580` | `37.01%` |
| `v1` | `itransformer` | `pure_satellite` | `night` | Temporal IR Tendency | **1.05%** | `-0.020` | `-0.29%` |
| `v1` | `itransformer` | `pure_satellite` | `night` | Cloud & Quality Flags | **0.22%** | `-0.003` | `-0.04%` |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | Static DEM / Topography | **56.96%** | `2.170` | `29.58%` |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **18.95%** | `1.774` | `24.18%` |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **12.37%** | `1.259` | `17.16%` |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **10.79%** | `2.581` | `35.18%` |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | Temporal IR Tendency | **0.70%** | `-0.077` | `-1.05%` |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **0.22%** | `-0.015` | `-0.20%` |
| `v1` | `tabm` | `full` | `day` | Static DEM / Topography | **21.54%** | `1.028` | `13.29%` |
| `v1` | `tabm` | `full` | `day` | Satellite IR Bands (BT) | **19.86%** | `3.919` | `50.67%` |
| `v1` | `tabm` | `full` | `day` | Weather: Pressure | **18.38%** | `1.984` | `25.65%` |
| `v1` | `tabm` | `full` | `day` | Spatial Texture (3x3/Rad3) | **17.32%** | `0.498` | `6.44%` |
| `v1` | `tabm` | `full` | `day` | Satellite BTD / Dust | **11.10%** | `1.100` | `14.22%` |
| `v1` | `tabm` | `full` | `day` | Weather: Humidity | **8.52%** | `2.740` | `35.43%` |
| `v1` | `tabm` | `full` | `day` | Temporal IR Tendency | **3.16%** | `0.145` | `1.88%` |
| `v1` | `tabm` | `full` | `day` | Cloud & Quality Flags | **0.12%** | `0.057` | `0.74%` |
| `v1` | `tabm` | `full` | `night` | Static DEM / Topography | **23.32%** | `0.791` | `10.03%` |
| `v1` | `tabm` | `full` | `night` | Weather: Pressure | **23.21%** | `1.628` | `20.64%` |
| `v1` | `tabm` | `full` | `night` | Spatial Texture (3x3/Rad3) | **19.43%** | `0.588` | `7.45%` |
| `v1` | `tabm` | `full` | `night` | Satellite IR Bands (BT) | **13.02%** | `2.320` | `29.41%` |
| `v1` | `tabm` | `full` | `night` | Satellite BTD / Dust | **8.72%** | `0.816` | `10.34%` |
| `v1` | `tabm` | `full` | `night` | Weather: Humidity | **8.36%** | `3.907` | `49.52%` |
| `v1` | `tabm` | `full` | `night` | Temporal IR Tendency | **3.82%** | `0.546` | `6.92%` |
| `v1` | `tabm` | `full` | `night` | Cloud & Quality Flags | **0.11%** | `0.043` | `0.55%` |
| `v1` | `tabm` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **23.04%** | `0.617` | `8.09%` |
| `v1` | `tabm` | `full` | `single24h` | Static DEM / Topography | **22.56%** | `1.036` | `13.58%` |
| `v1` | `tabm` | `full` | `single24h` | Weather: Pressure | **17.45%** | `1.627` | `21.32%` |
| `v1` | `tabm` | `full` | `single24h` | Satellite IR Bands (BT) | **15.96%** | `3.359` | `44.02%` |
| `v1` | `tabm` | `full` | `single24h` | Satellite BTD / Dust | **9.64%** | `1.237` | `16.21%` |
| `v1` | `tabm` | `full` | `single24h` | Weather: Humidity | **7.59%** | `3.893` | `51.02%` |
| `v1` | `tabm` | `full` | `single24h` | Temporal IR Tendency | **3.62%** | `0.495` | `6.49%` |
| `v1` | `tabm` | `full` | `single24h` | Cloud & Quality Flags | **0.13%** | `0.029` | `0.38%` |
| `v1` | `tabm` | `pure_satellite` | `day` | Static DEM / Topography | **30.15%** | `2.106` | `27.62%` |
| `v1` | `tabm` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **27.25%** | `1.039` | `13.62%` |
| `v1` | `tabm` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **21.78%** | `5.912` | `77.52%` |
| `v1` | `tabm` | `pure_satellite` | `day` | Satellite BTD / Dust | **14.59%** | `2.333` | `30.59%` |
| `v1` | `tabm` | `pure_satellite` | `day` | Temporal IR Tendency | **6.06%** | `0.924` | `12.12%` |
| `v1` | `tabm` | `pure_satellite` | `day` | Cloud & Quality Flags | **0.17%** | `0.037` | `0.48%` |
| `v1` | `tabm` | `pure_satellite` | `night` | Static DEM / Topography | **29.56%** | `2.163` | `26.93%` |
| `v1` | `tabm` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **28.34%** | `1.463` | `18.21%` |
| `v1` | `tabm` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **19.80%** | `9.364` | `116.58%` |
| `v1` | `tabm` | `pure_satellite` | `night` | Satellite BTD / Dust | **15.58%** | `5.416` | `67.43%` |
| `v1` | `tabm` | `pure_satellite` | `night` | Temporal IR Tendency | **6.58%** | `2.300` | `28.64%` |
| `v1` | `tabm` | `pure_satellite` | `night` | Cloud & Quality Flags | **0.14%** | `0.121` | `1.51%` |
| `v1` | `tabm` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **32.88%** | `1.342` | `17.70%` |
| `v1` | `tabm` | `pure_satellite` | `single24h` | Static DEM / Topography | **26.52%** | `2.139` | `28.22%` |
| `v1` | `tabm` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **19.84%** | `6.009` | `79.27%` |
| `v1` | `tabm` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **14.08%** | `2.651` | `34.97%` |
| `v1` | `tabm` | `pure_satellite` | `single24h` | Temporal IR Tendency | **6.45%** | `2.562` | `33.80%` |
| `v1` | `tabm` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **0.24%** | `0.077` | `1.02%` |
| `v1` | `temporal_ir_net` | `full` | `day` | Static DEM / Topography | **20.66%** | `0.783` | `11.96%` |
| `v1` | `temporal_ir_net` | `full` | `day` | Spatial Texture (3x3/Rad3) | **17.05%** | `2.407` | `36.75%` |
| `v1` | `temporal_ir_net` | `full` | `day` | Satellite BTD / Dust | **16.46%** | `1.052` | `16.06%` |
| `v1` | `temporal_ir_net` | `full` | `day` | Weather: Humidity | **15.80%** | `3.166` | `48.34%` |
| `v1` | `temporal_ir_net` | `full` | `day` | Weather: Pressure | **13.13%** | `2.053` | `31.35%` |
| `v1` | `temporal_ir_net` | `full` | `day` | Satellite IR Bands (BT) | **12.60%** | `0.820` | `12.52%` |
| `v1` | `temporal_ir_net` | `full` | `day` | Cloud & Quality Flags | **2.52%** | `0.162` | `2.47%` |
| `v1` | `temporal_ir_net` | `full` | `day` | Temporal IR Tendency | **1.77%** | `0.024` | `0.37%` |
| `v1` | `temporal_ir_net` | `full` | `night` | Static DEM / Topography | **20.07%** | `0.765` | `11.63%` |
| `v1` | `temporal_ir_net` | `full` | `night` | Spatial Texture (3x3/Rad3) | **18.53%** | `1.911` | `29.04%` |
| `v1` | `temporal_ir_net` | `full` | `night` | Satellite BTD / Dust | **15.72%** | `1.190` | `18.09%` |
| `v1` | `temporal_ir_net` | `full` | `night` | Weather: Pressure | **15.43%** | `2.048` | `31.12%` |
| `v1` | `temporal_ir_net` | `full` | `night` | Weather: Humidity | **14.83%** | `3.590` | `54.56%` |
| `v1` | `temporal_ir_net` | `full` | `night` | Satellite IR Bands (BT) | **11.27%** | `1.592` | `24.20%` |
| `v1` | `temporal_ir_net` | `full` | `night` | Cloud & Quality Flags | **2.20%** | `0.062` | `0.94%` |
| `v1` | `temporal_ir_net` | `full` | `night` | Temporal IR Tendency | **1.95%** | `0.108` | `1.64%` |
| `v1` | `temporal_ir_net` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **18.67%** | `2.536` | `38.15%` |
| `v1` | `temporal_ir_net` | `full` | `single24h` | Static DEM / Topography | **17.71%** | `0.745` | `11.21%` |
| `v1` | `temporal_ir_net` | `full` | `single24h` | Satellite IR Bands (BT) | **15.68%** | `1.414` | `21.27%` |
| `v1` | `temporal_ir_net` | `full` | `single24h` | Weather: Humidity | **15.00%** | `3.458` | `52.02%` |
| `v1` | `temporal_ir_net` | `full` | `single24h` | Satellite BTD / Dust | **14.80%** | `0.931` | `14.00%` |
| `v1` | `temporal_ir_net` | `full` | `single24h` | Weather: Pressure | **14.70%** | `1.678` | `25.24%` |
| `v1` | `temporal_ir_net` | `full` | `single24h` | Cloud & Quality Flags | **1.79%** | `0.122` | `1.83%` |
| `v1` | `temporal_ir_net` | `full` | `single24h` | Temporal IR Tendency | **1.64%** | `0.126` | `1.90%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | Static DEM / Topography | **25.73%** | `2.611` | `40.05%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **24.63%** | `5.749` | `88.17%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **24.47%** | `3.781` | `57.99%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | Satellite BTD / Dust | **20.61%** | `4.567` | `70.05%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | Temporal IR Tendency | **3.31%** | `0.953` | `14.62%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | Cloud & Quality Flags | **1.25%** | `0.012` | `0.18%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **26.79%** | `5.972` | `93.71%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | Satellite BTD / Dust | **24.66%** | `4.995` | `78.38%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | Static DEM / Topography | **22.17%** | `2.460` | `38.60%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **21.48%** | `5.533` | `86.82%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | Temporal IR Tendency | **3.52%** | `1.110` | `17.42%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | Cloud & Quality Flags | **1.38%** | `0.040` | `0.63%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **26.64%** | `4.012` | `60.78%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **23.76%** | `4.923` | `74.58%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **22.71%** | `3.391` | `51.37%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | Static DEM / Topography | **22.22%** | `2.383` | `36.10%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | Temporal IR Tendency | **3.32%** | `1.253` | `18.98%` |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **1.35%** | `0.050` | `0.76%` |
| `v1` | `tft_lite` | `full` | `day` | Spatial Texture (3x3/Rad3) | **20.72%** | `2.548` | `39.83%` |
| `v1` | `tft_lite` | `full` | `day` | Static DEM / Topography | **19.54%** | `1.454` | `22.73%` |
| `v1` | `tft_lite` | `full` | `day` | Satellite IR Bands (BT) | **16.61%** | `2.814` | `43.98%` |
| `v1` | `tft_lite` | `full` | `day` | Satellite BTD / Dust | **15.39%** | `1.711` | `26.74%` |
| `v1` | `tft_lite` | `full` | `day` | Weather: Humidity | **13.83%** | `3.690` | `57.67%` |
| `v1` | `tft_lite` | `full` | `day` | Weather: Pressure | **11.06%** | `2.128` | `33.26%` |
| `v1` | `tft_lite` | `full` | `day` | Temporal IR Tendency | **1.73%** | `0.346` | `5.41%` |
| `v1` | `tft_lite` | `full` | `day` | Cloud & Quality Flags | **1.12%** | `0.001` | `0.02%` |
| `v1` | `tft_lite` | `full` | `night` | Spatial Texture (3x3/Rad3) | **22.65%** | `2.678` | `39.68%` |
| `v1` | `tft_lite` | `full` | `night` | Static DEM / Topography | **19.11%** | `1.164` | `17.25%` |
| `v1` | `tft_lite` | `full` | `night` | Satellite BTD / Dust | **15.09%** | `1.703` | `25.23%` |
| `v1` | `tft_lite` | `full` | `night` | Satellite IR Bands (BT) | **13.66%** | `1.423` | `21.09%` |
| `v1` | `tft_lite` | `full` | `night` | Weather: Pressure | **13.49%** | `1.947` | `28.85%` |
| `v1` | `tft_lite` | `full` | `night` | Weather: Humidity | **13.18%** | `3.525` | `52.23%` |
| `v1` | `tft_lite` | `full` | `night` | Temporal IR Tendency | **1.60%** | `0.180` | `2.67%` |
| `v1` | `tft_lite` | `full` | `night` | Cloud & Quality Flags | **1.22%** | `-0.002` | `-0.03%` |
| `v1` | `tft_lite` | `full` | `single24h` | Static DEM / Topography | **20.92%** | `0.923` | `13.46%` |
| `v1` | `tft_lite` | `full` | `single24h` | Satellite IR Bands (BT) | **18.66%** | `4.238` | `61.82%` |
| `v1` | `tft_lite` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **18.42%** | `4.968` | `72.47%` |
| `v1` | `tft_lite` | `full` | `single24h` | Satellite BTD / Dust | **16.19%** | `1.370` | `19.98%` |
| `v1` | `tft_lite` | `full` | `single24h` | Weather: Humidity | **12.32%** | `3.232` | `47.15%` |
| `v1` | `tft_lite` | `full` | `single24h` | Weather: Pressure | **11.14%** | `1.442` | `21.04%` |
| `v1` | `tft_lite` | `full` | `single24h` | Temporal IR Tendency | **1.63%** | `0.116` | `1.69%` |
| `v1` | `tft_lite` | `full` | `single24h` | Cloud & Quality Flags | **0.72%** | `-0.002` | `-0.03%` |
| `v1` | `tft_lite` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **27.88%** | `7.922` | `123.43%` |
| `v1` | `tft_lite` | `pure_satellite` | `day` | Satellite BTD / Dust | **23.86%** | `2.806` | `43.72%` |
| `v1` | `tft_lite` | `pure_satellite` | `day` | Static DEM / Topography | **22.17%** | `2.554` | `39.79%` |
| `v1` | `tft_lite` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **21.95%** | `3.836` | `59.77%` |
| `v1` | `tft_lite` | `pure_satellite` | `day` | Temporal IR Tendency | **2.13%** | `0.892` | `13.90%` |
| `v1` | `tft_lite` | `pure_satellite` | `day` | Cloud & Quality Flags | **2.02%** | `-0.037` | `-0.58%` |
| `v1` | `tft_lite` | `pure_satellite` | `night` | Satellite BTD / Dust | **27.11%** | `4.626` | `73.62%` |
| `v1` | `tft_lite` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **24.91%** | `6.413` | `102.05%` |
| `v1` | `tft_lite` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **22.25%** | `4.972` | `79.12%` |
| `v1` | `tft_lite` | `pure_satellite` | `night` | Static DEM / Topography | **21.39%** | `2.340` | `37.24%` |
| `v1` | `tft_lite` | `pure_satellite` | `night` | Temporal IR Tendency | **2.17%** | `0.559` | `8.90%` |
| `v1` | `tft_lite` | `pure_satellite` | `night` | Cloud & Quality Flags | **2.17%** | `-0.029` | `-0.46%` |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **25.61%** | `3.272` | `49.83%` |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **25.19%** | `8.850` | `134.76%` |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **23.33%** | `6.955` | `105.91%` |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | Static DEM / Topography | **21.71%** | `2.781` | `42.35%` |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | Temporal IR Tendency | **2.29%** | `1.436` | `21.87%` |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **1.88%** | `0.038` | `0.58%` |
| `v2` | `ir_hybrid` | `full` | `day` | Static DEM / Topography | **22.37%** | `0.684` | `10.59%` |
| `v2` | `ir_hybrid` | `full` | `day` | Spatial Texture (3x3/Rad3) | **17.43%** | `1.890` | `29.25%` |
| `v2` | `ir_hybrid` | `full` | `day` | Weather: Humidity | **16.39%** | `3.273` | `50.65%` |
| `v2` | `ir_hybrid` | `full` | `day` | Satellite BTD / Dust | **15.87%** | `1.097` | `16.98%` |
| `v2` | `ir_hybrid` | `full` | `day` | Weather: Pressure | **12.85%** | `2.029` | `31.40%` |
| `v2` | `ir_hybrid` | `full` | `day` | Satellite IR Bands (BT) | **10.82%** | `0.786` | `12.16%` |
| `v2` | `ir_hybrid` | `full` | `day` | Cloud & Quality Flags | **2.48%** | `0.120` | `1.86%` |
| `v2` | `ir_hybrid` | `full` | `day` | Temporal IR Tendency | **1.80%** | `0.067` | `1.04%` |
| `v2` | `ir_hybrid` | `full` | `night` | Static DEM / Topography | **19.78%** | `0.755` | `11.70%` |
| `v2` | `ir_hybrid` | `full` | `night` | Spatial Texture (3x3/Rad3) | **18.59%** | `1.865` | `28.90%` |
| `v2` | `ir_hybrid` | `full` | `night` | Weather: Humidity | **16.48%** | `3.386` | `52.46%` |
| `v2` | `ir_hybrid` | `full` | `night` | Satellite BTD / Dust | **15.38%** | `1.238` | `19.18%` |
| `v2` | `ir_hybrid` | `full` | `night` | Weather: Pressure | **13.70%** | `1.850` | `28.66%` |
| `v2` | `ir_hybrid` | `full` | `night` | Satellite IR Bands (BT) | **12.09%** | `1.313` | `20.34%` |
| `v2` | `ir_hybrid` | `full` | `night` | Cloud & Quality Flags | **2.10%** | `0.073` | `1.13%` |
| `v2` | `ir_hybrid` | `full` | `night` | Temporal IR Tendency | **1.88%** | `0.194` | `3.01%` |
| `v2` | `ir_hybrid` | `full` | `single24h` | Static DEM / Topography | **19.44%** | `0.786` | `11.78%` |
| `v2` | `ir_hybrid` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **17.78%** | `2.327` | `34.86%` |
| `v2` | `ir_hybrid` | `full` | `single24h` | Satellite IR Bands (BT) | **15.59%** | `1.495` | `22.40%` |
| `v2` | `ir_hybrid` | `full` | `single24h` | Weather: Humidity | **15.05%** | `3.306` | `49.53%` |
| `v2` | `ir_hybrid` | `full` | `single24h` | Satellite BTD / Dust | **14.69%** | `0.866` | `12.97%` |
| `v2` | `ir_hybrid` | `full` | `single24h` | Weather: Pressure | **13.75%** | `1.592` | `23.85%` |
| `v2` | `ir_hybrid` | `full` | `single24h` | Temporal IR Tendency | **1.85%** | `0.028` | `0.42%` |
| `v2` | `ir_hybrid` | `full` | `single24h` | Cloud & Quality Flags | **1.85%** | `0.094` | `1.41%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | Static DEM / Topography | **26.27%** | `2.419` | `37.53%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **24.29%** | `4.127` | `64.03%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **23.62%** | `4.705` | `73.00%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | Satellite BTD / Dust | **21.07%** | `4.297` | `66.67%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | Temporal IR Tendency | **3.46%** | `0.519` | `8.05%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | Cloud & Quality Flags | **1.29%** | `0.034` | `0.53%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **26.83%** | `4.519` | `70.40%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | Satellite BTD / Dust | **23.95%** | `3.635` | `56.63%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | Static DEM / Topography | **23.89%** | `2.475` | `38.56%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **20.67%** | `4.341` | `67.63%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | Temporal IR Tendency | **3.20%** | `0.751` | `11.70%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | Cloud & Quality Flags | **1.47%** | `0.024` | `0.37%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **25.85%** | `4.323` | `66.19%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **24.08%** | `4.075` | `62.40%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | Static DEM / Topography | **23.47%** | `2.242` | `34.33%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **22.14%** | `3.289` | `50.36%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | Temporal IR Tendency | **2.98%** | `0.852` | `13.04%` |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **1.47%** | `0.053` | `0.81%` |
| `v2` | `ir_pinball` | `full` | `day` | Static DEM / Topography | **20.39%** | `0.811` | `12.85%` |
| `v2` | `ir_pinball` | `full` | `day` | Spatial Texture (3x3/Rad3) | **17.89%** | `1.798` | `28.49%` |
| `v2` | `ir_pinball` | `full` | `day` | Weather: Humidity | **17.29%** | `3.122` | `49.47%` |
| `v2` | `ir_pinball` | `full` | `day` | Satellite BTD / Dust | **15.90%** | `1.131` | `17.92%` |
| `v2` | `ir_pinball` | `full` | `day` | Weather: Pressure | **12.75%** | `2.058` | `32.61%` |
| `v2` | `ir_pinball` | `full` | `day` | Satellite IR Bands (BT) | **11.83%** | `0.967` | `15.32%` |
| `v2` | `ir_pinball` | `full` | `day` | Cloud & Quality Flags | **2.09%** | `0.093` | `1.47%` |
| `v2` | `ir_pinball` | `full` | `day` | Temporal IR Tendency | **1.85%** | `0.068` | `1.08%` |
| `v2` | `ir_pinball` | `full` | `night` | Static DEM / Topography | **19.44%** | `0.739` | `11.35%` |
| `v2` | `ir_pinball` | `full` | `night` | Spatial Texture (3x3/Rad3) | **18.14%** | `1.486` | `22.83%` |
| `v2` | `ir_pinball` | `full` | `night` | Weather: Humidity | **16.71%** | `3.501` | `53.79%` |
| `v2` | `ir_pinball` | `full` | `night` | Satellite BTD / Dust | **15.12%** | `1.053` | `16.18%` |
| `v2` | `ir_pinball` | `full` | `night` | Weather: Pressure | **14.90%** | `1.882` | `28.91%` |
| `v2` | `ir_pinball` | `full` | `night` | Satellite IR Bands (BT) | **11.87%** | `1.791` | `27.52%` |
| `v2` | `ir_pinball` | `full` | `night` | Cloud & Quality Flags | **1.97%** | `0.071` | `1.09%` |
| `v2` | `ir_pinball` | `full` | `night` | Temporal IR Tendency | **1.84%** | `0.100` | `1.54%` |
| `v2` | `ir_pinball` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **18.56%** | `2.263` | `33.98%` |
| `v2` | `ir_pinball` | `full` | `single24h` | Static DEM / Topography | **17.51%** | `0.797` | `11.97%` |
| `v2` | `ir_pinball` | `full` | `single24h` | Satellite BTD / Dust | **15.99%** | `0.906` | `13.60%` |
| `v2` | `ir_pinball` | `full` | `single24h` | Satellite IR Bands (BT) | **15.83%** | `1.715` | `25.75%` |
| `v2` | `ir_pinball` | `full` | `single24h` | Weather: Humidity | **14.42%** | `3.270` | `49.10%` |
| `v2` | `ir_pinball` | `full` | `single24h` | Weather: Pressure | **14.16%** | `1.637` | `24.58%` |
| `v2` | `ir_pinball` | `full` | `single24h` | Cloud & Quality Flags | **1.82%** | `0.124` | `1.86%` |
| `v2` | `ir_pinball` | `full` | `single24h` | Temporal IR Tendency | **1.72%** | `0.105` | `1.58%` |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | Static DEM / Topography | **25.92%** | `2.546` | `39.39%` |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **24.84%** | `5.270` | `81.54%` |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **23.17%** | `3.449` | `53.37%` |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | Satellite BTD / Dust | **21.84%** | `4.486` | `69.41%` |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | Temporal IR Tendency | **2.99%** | `0.689` | `10.66%` |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | Cloud & Quality Flags | **1.23%** | `-0.008` | `-0.12%` |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **26.37%** | `3.976` | `62.91%` |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | Static DEM / Topography | **24.28%** | `2.445` | `38.69%` |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | Satellite BTD / Dust | **24.10%** | `2.948` | `46.65%` |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **20.52%** | `4.041` | `63.94%` |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | Temporal IR Tendency | **3.36%** | `1.057` | `16.73%` |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | Cloud & Quality Flags | **1.37%** | `-0.006` | `-0.10%` |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **25.90%** | `5.056` | `77.14%` |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **24.41%** | `3.235` | `49.36%` |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | Static DEM / Topography | **23.33%** | `2.242` | `34.21%` |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **21.97%** | `3.345` | `51.04%` |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | Temporal IR Tendency | **3.00%** | `0.615` | `9.38%` |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **1.39%** | `0.026` | `0.40%` |
| `v2` | `ssm_gru_vsn` | `full` | `day` | Static DEM / Topography | **25.59%** | `1.262` | `19.86%` |
| `v2` | `ssm_gru_vsn` | `full` | `day` | Weather: Humidity | **18.15%** | `3.100` | `48.80%` |
| `v2` | `ssm_gru_vsn` | `full` | `day` | Satellite IR Bands (BT) | **15.87%** | `2.281` | `35.90%` |
| `v2` | `ssm_gru_vsn` | `full` | `day` | Spatial Texture (3x3/Rad3) | **14.64%** | `1.558` | `24.52%` |
| `v2` | `ssm_gru_vsn` | `full` | `day` | Satellite BTD / Dust | **12.38%** | `1.121` | `17.64%` |
| `v2` | `ssm_gru_vsn` | `full` | `day` | Weather: Pressure | **11.21%** | `1.767` | `27.81%` |
| `v2` | `ssm_gru_vsn` | `full` | `day` | Temporal IR Tendency | **1.43%** | `-0.006` | `-0.09%` |
| `v2` | `ssm_gru_vsn` | `full` | `day` | Cloud & Quality Flags | **0.73%** | `0.016` | `0.25%` |
| `v2` | `ssm_gru_vsn` | `full` | `night` | Static DEM / Topography | **23.90%** | `1.250` | `18.81%` |
| `v2` | `ssm_gru_vsn` | `full` | `night` | Weather: Humidity | **16.97%** | `3.453` | `51.96%` |
| `v2` | `ssm_gru_vsn` | `full` | `night` | Spatial Texture (3x3/Rad3) | **16.25%** | `1.770` | `26.64%` |
| `v2` | `ssm_gru_vsn` | `full` | `night` | Satellite BTD / Dust | **14.57%** | `1.123` | `16.90%` |
| `v2` | `ssm_gru_vsn` | `full` | `night` | Satellite IR Bands (BT) | **14.56%** | `1.511` | `22.74%` |
| `v2` | `ssm_gru_vsn` | `full` | `night` | Weather: Pressure | **11.43%** | `1.653` | `24.88%` |
| `v2` | `ssm_gru_vsn` | `full` | `night` | Cloud & Quality Flags | **1.16%** | `-0.005` | `-0.07%` |
| `v2` | `ssm_gru_vsn` | `full` | `night` | Temporal IR Tendency | **1.15%** | `-0.011` | `-0.17%` |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | Static DEM / Topography | **23.14%** | `1.091` | `16.12%` |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **17.79%** | `1.894` | `27.98%` |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | Weather: Humidity | **16.98%** | `2.646` | `39.09%` |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | Satellite IR Bands (BT) | **14.05%** | `1.769` | `26.13%` |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | Satellite BTD / Dust | **12.85%** | `0.759` | `11.21%` |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | Weather: Pressure | **11.59%** | `1.150` | `16.99%` |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | Cloud & Quality Flags | **2.23%** | `0.004` | `0.06%` |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | Temporal IR Tendency | **1.37%** | `-0.037` | `-0.55%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | Satellite BTD / Dust | **24.45%** | `3.527` | `53.77%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **23.99%** | `7.936` | `120.99%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | Static DEM / Topography | **23.64%** | `2.555` | `38.95%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **23.61%** | `3.764` | `57.39%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | Cloud & Quality Flags | **2.36%** | `0.051` | `0.78%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | Temporal IR Tendency | **1.95%** | `0.079` | `1.20%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **27.66%** | `6.474` | `99.88%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | Satellite BTD / Dust | **24.72%** | `2.902` | `44.77%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **23.48%** | `3.538` | `54.58%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | Static DEM / Topography | **21.98%** | `2.398` | `36.99%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | Temporal IR Tendency | **1.77%** | `0.217` | `3.35%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | Cloud & Quality Flags | **0.40%** | `0.008` | `0.12%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **25.61%** | `5.764` | `88.20%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **24.11%** | `3.127` | `47.85%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **24.07%** | `3.559` | `54.46%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | Static DEM / Topography | **23.17%** | `2.494` | `38.16%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | Temporal IR Tendency | **2.01%** | `0.184` | `2.82%` |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **1.04%** | `0.011` | `0.17%` |
| `v2` | `st_sat_gnn` | `full` | `day` | Static DEM / Topography | **22.31%** | `0.642` | `10.02%` |
| `v2` | `st_sat_gnn` | `full` | `day` | Weather: Humidity | **16.86%** | `3.109` | `48.50%` |
| `v2` | `st_sat_gnn` | `full` | `day` | Spatial Texture (3x3/Rad3) | **16.78%** | `2.263` | `35.30%` |
| `v2` | `st_sat_gnn` | `full` | `day` | Satellite BTD / Dust | **15.19%** | `1.239` | `19.33%` |
| `v2` | `st_sat_gnn` | `full` | `day` | Weather: Pressure | **12.83%** | `1.928` | `30.08%` |
| `v2` | `st_sat_gnn` | `full` | `day` | Satellite IR Bands (BT) | **10.96%** | `1.212` | `18.91%` |
| `v2` | `st_sat_gnn` | `full` | `day` | Cloud & Quality Flags | **2.98%** | `0.189` | `2.95%` |
| `v2` | `st_sat_gnn` | `full` | `day` | Temporal IR Tendency | **2.09%** | `0.065` | `1.01%` |
| `v2` | `st_sat_gnn` | `full` | `night` | Static DEM / Topography | **20.07%** | `0.691` | `10.52%` |
| `v2` | `st_sat_gnn` | `full` | `night` | Spatial Texture (3x3/Rad3) | **18.25%** | `1.827` | `27.82%` |
| `v2` | `st_sat_gnn` | `full` | `night` | Satellite BTD / Dust | **16.44%** | `1.387` | `21.12%` |
| `v2` | `st_sat_gnn` | `full` | `night` | Weather: Humidity | **15.74%** | `3.183` | `48.46%` |
| `v2` | `st_sat_gnn` | `full` | `night` | Weather: Pressure | **14.00%** | `1.681` | `25.59%` |
| `v2` | `st_sat_gnn` | `full` | `night` | Satellite IR Bands (BT) | **10.93%** | `1.373` | `20.90%` |
| `v2` | `st_sat_gnn` | `full` | `night` | Cloud & Quality Flags | **2.56%** | `0.119` | `1.81%` |
| `v2` | `st_sat_gnn` | `full` | `night` | Temporal IR Tendency | **2.02%** | `0.166` | `2.53%` |
| `v2` | `st_sat_gnn` | `full` | `single24h` | Static DEM / Topography | **19.17%** | `0.654` | `9.86%` |
| `v2` | `st_sat_gnn` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **18.13%** | `2.431` | `36.65%` |
| `v2` | `st_sat_gnn` | `full` | `single24h` | Weather: Humidity | **15.70%** | `3.235` | `48.77%` |
| `v2` | `st_sat_gnn` | `full` | `single24h` | Satellite BTD / Dust | **15.02%** | `1.115` | `16.81%` |
| `v2` | `st_sat_gnn` | `full` | `single24h` | Weather: Pressure | **14.71%** | `1.473` | `22.21%` |
| `v2` | `st_sat_gnn` | `full` | `single24h` | Satellite IR Bands (BT) | **12.72%** | `1.368` | `20.62%` |
| `v2` | `st_sat_gnn` | `full` | `single24h` | Cloud & Quality Flags | **2.56%** | `0.145` | `2.19%` |
| `v2` | `st_sat_gnn` | `full` | `single24h` | Temporal IR Tendency | **1.98%** | `0.166` | `2.50%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | Static DEM / Topography | **28.15%** | `1.673` | `26.02%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **23.82%** | `4.185` | `65.10%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **22.44%** | `4.492` | `69.87%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | Satellite BTD / Dust | **20.90%** | `3.786` | `58.89%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | Temporal IR Tendency | **3.33%** | `0.805` | `12.52%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | Cloud & Quality Flags | **1.35%** | `0.063` | `0.98%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **25.89%** | `4.157` | `66.08%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | Static DEM / Topography | **25.50%** | `1.652` | `26.26%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | Satellite BTD / Dust | **22.32%** | `3.658` | `58.15%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **21.34%** | `4.407` | `70.05%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | Temporal IR Tendency | **3.37%** | `0.736` | `11.70%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | Cloud & Quality Flags | **1.59%** | `0.046` | `0.73%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **27.66%** | `3.771` | `57.62%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **25.24%** | `4.886` | `74.65%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | Static DEM / Topography | **21.84%** | `1.447` | `22.11%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **20.43%** | `3.495` | `53.40%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | Temporal IR Tendency | **3.30%** | `0.767` | `11.72%` |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **1.52%** | `0.087` | `1.33%` |
| `v2` | `vsn_tcn_patch` | `full` | `day` | Static DEM / Topography | **20.84%** | `1.229` | `18.91%` |
| `v2` | `vsn_tcn_patch` | `full` | `day` | Spatial Texture (3x3/Rad3) | **18.53%** | `2.823` | `43.42%` |
| `v2` | `vsn_tcn_patch` | `full` | `day` | Satellite IR Bands (BT) | **17.94%** | `1.870` | `28.77%` |
| `v2` | `vsn_tcn_patch` | `full` | `day` | Satellite BTD / Dust | **15.34%** | `1.811` | `27.86%` |
| `v2` | `vsn_tcn_patch` | `full` | `day` | Weather: Humidity | **14.44%** | `3.408` | `52.42%` |
| `v2` | `vsn_tcn_patch` | `full` | `day` | Weather: Pressure | **10.86%** | `2.047` | `31.49%` |
| `v2` | `vsn_tcn_patch` | `full` | `day` | Temporal IR Tendency | **1.59%** | `0.138` | `2.12%` |
| `v2` | `vsn_tcn_patch` | `full` | `day` | Cloud & Quality Flags | **0.47%** | `-0.005` | `-0.08%` |
| `v2` | `vsn_tcn_patch` | `full` | `night` | Static DEM / Topography | **21.59%** | `0.963` | `14.42%` |
| `v2` | `vsn_tcn_patch` | `full` | `night` | Spatial Texture (3x3/Rad3) | **18.61%** | `2.314` | `34.64%` |
| `v2` | `vsn_tcn_patch` | `full` | `night` | Satellite BTD / Dust | **15.08%** | `1.518` | `22.73%` |
| `v2` | `vsn_tcn_patch` | `full` | `night` | Weather: Humidity | **14.76%** | `3.241` | `48.52%` |
| `v2` | `vsn_tcn_patch` | `full` | `night` | Weather: Pressure | **14.34%** | `1.708` | `25.57%` |
| `v2` | `vsn_tcn_patch` | `full` | `night` | Satellite IR Bands (BT) | **13.16%** | `2.236` | `33.47%` |
| `v2` | `vsn_tcn_patch` | `full` | `night` | Temporal IR Tendency | **1.83%** | `0.128` | `1.92%` |
| `v2` | `vsn_tcn_patch` | `full` | `night` | Cloud & Quality Flags | **0.63%** | `-0.015` | `-0.23%` |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | Static DEM / Topography | **22.14%** | `1.245` | `17.82%` |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | Satellite IR Bands (BT) | **19.06%** | `2.285` | `32.70%` |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | Spatial Texture (3x3/Rad3) | **15.96%** | `2.575` | `36.85%` |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | Satellite BTD / Dust | **15.39%** | `1.059` | `15.15%` |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | Weather: Humidity | **12.96%** | `3.051` | `43.66%` |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | Weather: Pressure | **11.98%** | `1.549` | `22.17%` |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | Temporal IR Tendency | **1.91%** | `0.197` | `2.82%` |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | Cloud & Quality Flags | **0.59%** | `-0.005` | `-0.07%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | Spatial Texture (3x3/Rad3) | **26.66%** | `7.900` | `124.10%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | Satellite IR Bands (BT) | **23.64%** | `5.430` | `85.30%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | Satellite BTD / Dust | **23.13%** | `3.918` | `61.55%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | Static DEM / Topography | **23.00%** | `2.586` | `40.62%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | Temporal IR Tendency | **2.46%** | `1.158` | `18.19%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | Cloud & Quality Flags | **1.13%** | `-0.031` | `-0.49%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | Satellite BTD / Dust | **27.59%** | `3.040` | `48.36%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | Spatial Texture (3x3/Rad3) | **24.68%** | `7.124` | `113.33%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | Static DEM / Topography | **22.90%** | `2.480` | `39.45%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | Satellite IR Bands (BT) | **21.54%** | `5.454` | `86.76%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | Temporal IR Tendency | **1.66%** | `0.626` | `9.96%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | Cloud & Quality Flags | **1.62%** | `-0.028` | `-0.45%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | Spatial Texture (3x3/Rad3) | **26.28%** | `8.862` | `133.89%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | Satellite BTD / Dust | **24.92%** | `3.245` | `49.03%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | Static DEM / Topography | **22.81%** | `2.417` | `36.52%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | Satellite IR Bands (BT) | **22.18%** | `3.985` | `60.20%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | Temporal IR Tendency | **2.57%** | `1.159` | `17.51%` |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | Cloud & Quality Flags | **1.23%** | `-0.014` | `-0.21%` |

## 3. Temporal 48h Horizon & Spatial Neighbor Ablation (Exact OOT Impact)

| Suite | Pipeline | Feature Set | Regime | Ablation | Baseline MAE | Ablated MAE | Delta MAE | Rel Increase (%) |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| `v1` | `itransformer` | `full` | `day` | `drop_all_history_t0_only` | 7.113 | 8.541 | **+1.428** | +20.08% |
| `v1` | `itransformer` | `full` | `day` | `drop_recent_history_3_24h` | 7.113 | 7.401 | **+0.288** | +4.05% |
| `v1` | `itransformer` | `full` | `day` | `drop_far_history_24_48h` | 7.113 | 7.210 | **+0.097** | +1.36% |
| `v1` | `itransformer` | `full` | `night` | `drop_all_history_t0_only` | 6.839 | 9.145 | **+2.306** | +33.72% |
| `v1` | `itransformer` | `full` | `night` | `drop_far_history_24_48h` | 6.839 | 7.272 | **+0.433** | +6.33% |
| `v1` | `itransformer` | `full` | `night` | `drop_recent_history_3_24h` | 6.839 | 6.980 | **+0.141** | +2.06% |
| `v1` | `itransformer` | `full` | `single24h` | `drop_all_history_t0_only` | 6.776 | 8.671 | **+1.895** | +27.97% |
| `v1` | `itransformer` | `full` | `single24h` | `drop_far_history_24_48h` | 6.776 | 7.166 | **+0.390** | +5.76% |
| `v1` | `itransformer` | `full` | `single24h` | `drop_recent_history_3_24h` | 6.776 | 7.153 | **+0.377** | +5.56% |
| `v1` | `itransformer` | `pure_satellite` | `day` | `drop_all_history_t0_only` | 7.067 | 8.560 | **+1.493** | +21.13% |
| `v1` | `itransformer` | `pure_satellite` | `day` | `drop_far_history_24_48h` | 7.067 | 7.501 | **+0.434** | +6.14% |
| `v1` | `itransformer` | `pure_satellite` | `day` | `drop_recent_history_3_24h` | 7.067 | 7.252 | **+0.185** | +2.62% |
| `v1` | `itransformer` | `pure_satellite` | `night` | `drop_all_history_t0_only` | 6.972 | 8.383 | **+1.411** | +20.24% |
| `v1` | `itransformer` | `pure_satellite` | `night` | `drop_recent_history_3_24h` | 6.972 | 7.130 | **+0.158** | +2.27% |
| `v1` | `itransformer` | `pure_satellite` | `night` | `drop_far_history_24_48h` | 6.972 | 6.968 | **+-0.004** | +-0.06% |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | `drop_all_history_t0_only` | 7.337 | 8.540 | **+1.203** | +16.40% |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | `drop_far_history_24_48h` | 7.337 | 7.741 | **+0.404** | +5.51% |
| `v1` | `itransformer` | `pure_satellite` | `single24h` | `drop_recent_history_3_24h` | 7.337 | 7.458 | **+0.121** | +1.65% |
| `v1` | `temporal_ir_net` | `full` | `day` | `drop_all_history_t0_only` | 6.549 | 8.556 | **+2.007** | +30.65% |
| `v1` | `temporal_ir_net` | `full` | `day` | `drop_far_history_24_48h` | 6.549 | 6.896 | **+0.347** | +5.30% |
| `v1` | `temporal_ir_net` | `full` | `day` | `drop_recent_history_3_24h` | 6.549 | 6.873 | **+0.324** | +4.95% |
| `v1` | `temporal_ir_net` | `full` | `night` | `drop_all_history_t0_only` | 6.580 | 8.764 | **+2.184** | +33.19% |
| `v1` | `temporal_ir_net` | `full` | `night` | `drop_far_history_24_48h` | 6.580 | 6.861 | **+0.281** | +4.27% |
| `v1` | `temporal_ir_net` | `full` | `night` | `drop_recent_history_3_24h` | 6.580 | 6.800 | **+0.220** | +3.34% |
| `v1` | `temporal_ir_net` | `full` | `single24h` | `drop_all_history_t0_only` | 6.648 | 8.375 | **+1.727** | +25.98% |
| `v1` | `temporal_ir_net` | `full` | `single24h` | `drop_recent_history_3_24h` | 6.648 | 7.113 | **+0.465** | +7.00% |
| `v1` | `temporal_ir_net` | `full` | `single24h` | `drop_far_history_24_48h` | 6.648 | 7.000 | **+0.352** | +5.29% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | `drop_all_history_t0_only` | 6.520 | 8.048 | **+1.528** | +23.44% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | `drop_far_history_24_48h` | 6.520 | 6.821 | **+0.301** | +4.62% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `day` | `drop_recent_history_3_24h` | 6.520 | 6.703 | **+0.183** | +2.81% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | `drop_all_history_t0_only` | 6.373 | 8.601 | **+2.228** | +34.96% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | `drop_far_history_24_48h` | 6.373 | 6.731 | **+0.358** | +5.62% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `night` | `drop_recent_history_3_24h` | 6.373 | 6.623 | **+0.250** | +3.92% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | `drop_all_history_t0_only` | 6.601 | 7.723 | **+1.122** | +17.00% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | `drop_far_history_24_48h` | 6.601 | 6.868 | **+0.267** | +4.04% |
| `v1` | `temporal_ir_net` | `pure_satellite` | `single24h` | `drop_recent_history_3_24h` | 6.601 | 6.676 | **+0.075** | +1.14% |
| `v1` | `tft_lite` | `full` | `day` | `drop_all_history_t0_only` | 6.398 | 8.042 | **+1.644** | +25.70% |
| `v1` | `tft_lite` | `full` | `day` | `drop_far_history_24_48h` | 6.398 | 6.798 | **+0.400** | +6.25% |
| `v1` | `tft_lite` | `full` | `day` | `drop_recent_history_3_24h` | 6.398 | 6.593 | **+0.195** | +3.05% |
| `v1` | `tft_lite` | `full` | `night` | `drop_all_history_t0_only` | 6.749 | 8.135 | **+1.386** | +20.54% |
| `v1` | `tft_lite` | `full` | `night` | `drop_far_history_24_48h` | 6.749 | 6.990 | **+0.241** | +3.57% |
| `v1` | `tft_lite` | `full` | `night` | `drop_recent_history_3_24h` | 6.749 | 6.919 | **+0.170** | +2.52% |
| `v1` | `tft_lite` | `full` | `single24h` | `drop_all_history_t0_only` | 6.855 | 7.947 | **+1.092** | +15.93% |
| `v1` | `tft_lite` | `full` | `single24h` | `drop_far_history_24_48h` | 6.855 | 7.275 | **+0.420** | +6.13% |
| `v1` | `tft_lite` | `full` | `single24h` | `drop_recent_history_3_24h` | 6.855 | 6.935 | **+0.080** | +1.17% |
| `v1` | `tft_lite` | `pure_satellite` | `day` | `drop_all_history_t0_only` | 6.418 | 7.840 | **+1.422** | +22.16% |
| `v1` | `tft_lite` | `pure_satellite` | `day` | `drop_far_history_24_48h` | 6.418 | 6.735 | **+0.317** | +4.94% |
| `v1` | `tft_lite` | `pure_satellite` | `day` | `drop_recent_history_3_24h` | 6.418 | 6.637 | **+0.219** | +3.41% |
| `v1` | `tft_lite` | `pure_satellite` | `night` | `drop_all_history_t0_only` | 6.284 | 7.725 | **+1.441** | +22.93% |
| `v1` | `tft_lite` | `pure_satellite` | `night` | `drop_far_history_24_48h` | 6.284 | 6.726 | **+0.442** | +7.03% |
| `v1` | `tft_lite` | `pure_satellite` | `night` | `drop_recent_history_3_24h` | 6.284 | 6.371 | **+0.087** | +1.38% |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | `drop_all_history_t0_only` | 6.567 | 7.387 | **+0.820** | +12.49% |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | `drop_far_history_24_48h` | 6.567 | 6.732 | **+0.165** | +2.51% |
| `v1` | `tft_lite` | `pure_satellite` | `single24h` | `drop_recent_history_3_24h` | 6.567 | 6.553 | **+-0.014** | +-0.21% |
| `v2` | `ir_hybrid` | `full` | `day` | `drop_all_history_t0_only` | 6.462 | 8.212 | **+1.750** | +27.08% |
| `v2` | `ir_hybrid` | `full` | `day` | `drop_recent_history_3_24h` | 6.462 | 6.700 | **+0.238** | +3.68% |
| `v2` | `ir_hybrid` | `full` | `day` | `drop_far_history_24_48h` | 6.462 | 6.688 | **+0.226** | +3.50% |
| `v2` | `ir_hybrid` | `full` | `night` | `drop_all_history_t0_only` | 6.454 | 8.784 | **+2.330** | +36.10% |
| `v2` | `ir_hybrid` | `full` | `night` | `drop_recent_history_3_24h` | 6.454 | 6.792 | **+0.338** | +5.24% |
| `v2` | `ir_hybrid` | `full` | `night` | `drop_far_history_24_48h` | 6.454 | 6.786 | **+0.332** | +5.14% |
| `v2` | `ir_hybrid` | `full` | `single24h` | `drop_all_history_t0_only` | 6.675 | 8.159 | **+1.484** | +22.23% |
| `v2` | `ir_hybrid` | `full` | `single24h` | `drop_recent_history_3_24h` | 6.675 | 7.079 | **+0.404** | +6.05% |
| `v2` | `ir_hybrid` | `full` | `single24h` | `drop_far_history_24_48h` | 6.675 | 6.924 | **+0.249** | +3.73% |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | `drop_all_history_t0_only` | 6.445 | 7.818 | **+1.373** | +21.30% |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | `drop_far_history_24_48h` | 6.445 | 6.680 | **+0.235** | +3.65% |
| `v2` | `ir_hybrid` | `pure_satellite` | `day` | `drop_recent_history_3_24h` | 6.445 | 6.559 | **+0.114** | +1.77% |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | `drop_all_history_t0_only` | 6.419 | 8.204 | **+1.785** | +27.81% |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | `drop_far_history_24_48h` | 6.419 | 6.645 | **+0.226** | +3.52% |
| `v2` | `ir_hybrid` | `pure_satellite` | `night` | `drop_recent_history_3_24h` | 6.419 | 6.490 | **+0.071** | +1.11% |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | `drop_all_history_t0_only` | 6.531 | 7.467 | **+0.936** | +14.33% |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | `drop_far_history_24_48h` | 6.531 | 6.768 | **+0.237** | +3.63% |
| `v2` | `ir_hybrid` | `pure_satellite` | `single24h` | `drop_recent_history_3_24h` | 6.531 | 6.563 | **+0.032** | +0.49% |
| `v2` | `ir_pinball` | `full` | `day` | `drop_all_history_t0_only` | 6.311 | 8.326 | **+2.015** | +31.93% |
| `v2` | `ir_pinball` | `full` | `day` | `drop_far_history_24_48h` | 6.311 | 6.635 | **+0.324** | +5.13% |
| `v2` | `ir_pinball` | `full` | `day` | `drop_recent_history_3_24h` | 6.311 | 6.615 | **+0.304** | +4.82% |
| `v2` | `ir_pinball` | `full` | `night` | `drop_all_history_t0_only` | 6.509 | 8.292 | **+1.783** | +27.39% |
| `v2` | `ir_pinball` | `full` | `night` | `drop_far_history_24_48h` | 6.509 | 6.761 | **+0.252** | +3.87% |
| `v2` | `ir_pinball` | `full` | `night` | `drop_recent_history_3_24h` | 6.509 | 6.734 | **+0.225** | +3.46% |
| `v2` | `ir_pinball` | `full` | `single24h` | `drop_all_history_t0_only` | 6.660 | 8.128 | **+1.468** | +22.04% |
| `v2` | `ir_pinball` | `full` | `single24h` | `drop_recent_history_3_24h` | 6.660 | 7.027 | **+0.367** | +5.51% |
| `v2` | `ir_pinball` | `full` | `single24h` | `drop_far_history_24_48h` | 6.660 | 6.873 | **+0.213** | +3.20% |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | `drop_all_history_t0_only` | 6.463 | 7.591 | **+1.128** | +17.45% |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | `drop_far_history_24_48h` | 6.463 | 6.655 | **+0.192** | +2.97% |
| `v2` | `ir_pinball` | `pure_satellite` | `day` | `drop_recent_history_3_24h` | 6.463 | 6.530 | **+0.067** | +1.04% |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | `drop_all_history_t0_only` | 6.320 | 7.908 | **+1.588** | +25.13% |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | `drop_far_history_24_48h` | 6.320 | 6.573 | **+0.253** | +4.00% |
| `v2` | `ir_pinball` | `pure_satellite` | `night` | `drop_recent_history_3_24h` | 6.320 | 6.396 | **+0.076** | +1.20% |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | `drop_all_history_t0_only` | 6.554 | 7.459 | **+0.905** | +13.81% |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | `drop_far_history_24_48h` | 6.554 | 6.829 | **+0.275** | +4.20% |
| `v2` | `ir_pinball` | `pure_satellite` | `single24h` | `drop_recent_history_3_24h` | 6.554 | 6.486 | **+-0.068** | +-1.04% |
| `v2` | `ssm_gru_vsn` | `full` | `day` | `drop_all_history_t0_only` | 6.353 | 8.541 | **+2.188** | +34.44% |
| `v2` | `ssm_gru_vsn` | `full` | `day` | `drop_recent_history_3_24h` | 6.353 | 6.678 | **+0.325** | +5.12% |
| `v2` | `ssm_gru_vsn` | `full` | `day` | `drop_far_history_24_48h` | 6.353 | 6.600 | **+0.247** | +3.89% |
| `v2` | `ssm_gru_vsn` | `full` | `night` | `drop_all_history_t0_only` | 6.645 | 9.284 | **+2.639** | +39.71% |
| `v2` | `ssm_gru_vsn` | `full` | `night` | `drop_far_history_24_48h` | 6.645 | 6.960 | **+0.315** | +4.74% |
| `v2` | `ssm_gru_vsn` | `full` | `night` | `drop_recent_history_3_24h` | 6.645 | 6.719 | **+0.074** | +1.11% |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | `drop_all_history_t0_only` | 6.769 | 8.195 | **+1.426** | +21.07% |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | `drop_recent_history_3_24h` | 6.769 | 7.044 | **+0.275** | +4.06% |
| `v2` | `ssm_gru_vsn` | `full` | `single24h` | `drop_far_history_24_48h` | 6.769 | 7.003 | **+0.234** | +3.46% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | `drop_all_history_t0_only` | 6.559 | 7.723 | **+1.164** | +17.75% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | `drop_far_history_24_48h` | 6.559 | 6.828 | **+0.269** | +4.10% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `day` | `drop_recent_history_3_24h` | 6.559 | 6.670 | **+0.111** | +1.69% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | `drop_all_history_t0_only` | 6.482 | 8.089 | **+1.607** | +24.79% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | `drop_far_history_24_48h` | 6.482 | 6.612 | **+0.130** | +2.01% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `night` | `drop_recent_history_3_24h` | 6.482 | 6.504 | **+0.022** | +0.34% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | `drop_all_history_t0_only` | 6.535 | 7.610 | **+1.075** | +16.45% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | `drop_far_history_24_48h` | 6.535 | 6.807 | **+0.272** | +4.16% |
| `v2` | `ssm_gru_vsn` | `pure_satellite` | `single24h` | `drop_recent_history_3_24h` | 6.535 | 6.604 | **+0.069** | +1.06% |
| `v2` | `st_sat_gnn` | `full` | `day` | `drop_all_history_t0_only` | 6.410 | 7.638 | **+1.228** | +19.16% |
| `v2` | `st_sat_gnn` | `full` | `day` | `drop_far_history_24_48h` | 6.410 | 6.791 | **+0.381** | +5.94% |
| `v2` | `st_sat_gnn` | `full` | `day` | `drop_recent_history_3_24h` | 6.410 | 6.669 | **+0.259** | +4.04% |
| `v2` | `st_sat_gnn` | `full` | `day` | `drop_spatial_neighbors` | 6.410 | 6.395 | **+-0.015** | +-0.23% |
| `v2` | `st_sat_gnn` | `full` | `night` | `drop_all_history_t0_only` | 6.568 | 8.216 | **+1.648** | +25.09% |
| `v2` | `st_sat_gnn` | `full` | `night` | `drop_recent_history_3_24h` | 6.568 | 6.837 | **+0.269** | +4.10% |
| `v2` | `st_sat_gnn` | `full` | `night` | `drop_far_history_24_48h` | 6.568 | 6.745 | **+0.177** | +2.69% |
| `v2` | `st_sat_gnn` | `full` | `night` | `drop_spatial_neighbors` | 6.568 | 6.728 | **+0.160** | +2.44% |
| `v2` | `st_sat_gnn` | `full` | `single24h` | `drop_all_history_t0_only` | 6.633 | 7.648 | **+1.015** | +15.30% |
| `v2` | `st_sat_gnn` | `full` | `single24h` | `drop_recent_history_3_24h` | 6.633 | 6.969 | **+0.336** | +5.07% |
| `v2` | `st_sat_gnn` | `full` | `single24h` | `drop_far_history_24_48h` | 6.633 | 6.883 | **+0.250** | +3.77% |
| `v2` | `st_sat_gnn` | `full` | `single24h` | `drop_spatial_neighbors` | 6.633 | 6.678 | **+0.045** | +0.68% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | `drop_all_history_t0_only` | 6.429 | 7.128 | **+0.699** | +10.87% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | `drop_far_history_24_48h` | 6.429 | 6.747 | **+0.318** | +4.95% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | `drop_spatial_neighbors` | 6.429 | 6.490 | **+0.061** | +0.95% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `day` | `drop_recent_history_3_24h` | 6.429 | 6.483 | **+0.054** | +0.84% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | `drop_all_history_t0_only` | 6.291 | 7.107 | **+0.816** | +12.97% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | `drop_far_history_24_48h` | 6.291 | 6.503 | **+0.212** | +3.37% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | `drop_spatial_neighbors` | 6.291 | 6.502 | **+0.211** | +3.35% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `night` | `drop_recent_history_3_24h` | 6.291 | 6.421 | **+0.130** | +2.07% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | `drop_all_history_t0_only` | 6.545 | 7.047 | **+0.502** | +7.67% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | `drop_far_history_24_48h` | 6.545 | 6.756 | **+0.211** | +3.22% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | `drop_spatial_neighbors` | 6.545 | 6.734 | **+0.189** | +2.89% |
| `v2` | `st_sat_gnn` | `pure_satellite` | `single24h` | `drop_recent_history_3_24h` | 6.545 | 6.475 | **+-0.070** | +-1.07% |
| `v2` | `vsn_tcn_patch` | `full` | `day` | `drop_all_history_t0_only` | 6.501 | 8.402 | **+1.901** | +29.24% |
| `v2` | `vsn_tcn_patch` | `full` | `day` | `drop_far_history_24_48h` | 6.501 | 6.789 | **+0.288** | +4.43% |
| `v2` | `vsn_tcn_patch` | `full` | `day` | `drop_recent_history_3_24h` | 6.501 | 6.743 | **+0.242** | +3.72% |
| `v2` | `vsn_tcn_patch` | `full` | `night` | `drop_all_history_t0_only` | 6.680 | 8.818 | **+2.138** | +32.01% |
| `v2` | `vsn_tcn_patch` | `full` | `night` | `drop_recent_history_3_24h` | 6.680 | 6.912 | **+0.232** | +3.47% |
| `v2` | `vsn_tcn_patch` | `full` | `night` | `drop_far_history_24_48h` | 6.680 | 6.832 | **+0.152** | +2.27% |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | `drop_all_history_t0_only` | 6.988 | 8.538 | **+1.550** | +22.18% |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | `drop_recent_history_3_24h` | 6.988 | 7.266 | **+0.278** | +3.98% |
| `v2` | `vsn_tcn_patch` | `full` | `single24h` | `drop_far_history_24_48h` | 6.988 | 7.202 | **+0.214** | +3.06% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | `drop_all_history_t0_only` | 6.366 | 7.789 | **+1.423** | +22.35% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | `drop_far_history_24_48h` | 6.366 | 6.655 | **+0.289** | +4.54% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `day` | `drop_recent_history_3_24h` | 6.366 | 6.430 | **+0.064** | +1.00% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | `drop_all_history_t0_only` | 6.286 | 7.856 | **+1.570** | +24.98% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | `drop_far_history_24_48h` | 6.286 | 6.533 | **+0.247** | +3.93% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `night` | `drop_recent_history_3_24h` | 6.286 | 6.349 | **+0.063** | +1.00% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | `drop_all_history_t0_only` | 6.619 | 7.532 | **+0.913** | +13.79% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | `drop_far_history_24_48h` | 6.619 | 6.777 | **+0.158** | +2.39% |
| `v2` | `vsn_tcn_patch` | `pure_satellite` | `single24h` | `drop_recent_history_3_24h` | 6.619 | 6.690 | **+0.071** | +1.07% |

## 4. ST-SatGNN Component Attribution Share (Self vs Upwind Neighbors vs Edge Geometry)

| Feature Set | Regime | Self 48h IR (%) | Self Static Topo (%) | Upwind Neighbor IR (%) | Edge Geometry (%) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `full` | `day` | **54.2%** | 15.6% | **28.1%** | 2.1% |
| `full` | `night` | **57.1%** | 14.3% | **26.2%** | 2.3% |
| `full` | `single24h` | **61.2%** | 14.5% | **22.5%** | 1.8% |
| `pure_satellite` | `day` | **52.0%** | 20.4% | **25.3%** | 2.4% |
| `pure_satellite` | `night` | **51.4%** | 17.6% | **28.6%** | 2.4% |
| `pure_satellite` | `single24h` | **60.7%** | 17.0% | **19.9%** | 2.4% |

## 5. Skipped Directories

- `[v2] lag_gbdt/exp_2km_full_air4thai_day_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_full_air4thai_night_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_full_air4thai_single24h_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_pure_satellite_air4thai_day_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_pure_satellite_air4thai_night_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_pure_satellite_air4thai_single24h_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
