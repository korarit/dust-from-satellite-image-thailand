# 🌗 Day / Night Split Benchmark Report (PM25 — Core-4)

> Generated: `2026-12-01T05:48:32.997890+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Models (4): `xgboost, lightgbm, extra_trees, random_forest`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict Out-of-Time (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Day R² | OOT Night MAE | OOT Night R² | AQI Acc (%) | High-Risk Recall (%) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 7.477 | 0.5592 | **7.717** | **0.5061** | 7.539 | 0.5302 | 7.908 | 0.4809 | 50.96 | 54.80 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 7.212 | 0.5765 | **7.670** | **0.5015** | 7.491 | 0.5305 | 7.861 | 0.4711 | 51.69 | 54.34 |
| `full` | Air4Thai | **Single 24h** | 7.498 | 0.5559 | **7.704** | **0.5133** | 7.532 | 0.5364 | 7.888 | 0.4893 | 50.24 | 54.96 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 7.212 | 0.5777 | **7.618** | **0.5146** | 7.413 | 0.5449 | 7.838 | 0.4830 | 51.52 | 54.51 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

> Negative `ΔMAE` and positive `ΔR²` mean the **Day/Night Split wins**.

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.047 | -0.0046 | -0.048 | -0.047 | 0.240 | 0.458 | **TIE (~EQUAL)** |
| `full` | Air4Thai | -0.086 | +0.0013 | -0.119 | -0.050 | 0.206 | 0.406 | **TIE (~EQUAL)** |

## 3. Satellite Skill Sanity Gate (Topo-Only 8 Features vs Pure/Full Models on OOT 2026)

| Combo | Topo-Only OOT All MAE | Topo-Only OOT All R² | Topo Day MAE | Topo Night MAE | Fit (s) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite__air4thai` | 12.374 | 0.0381 | 12.391 | 12.355 | 14.1 |
| `full__air4thai` | 12.374 | 0.0381 | 12.391 | 12.355 | 13.9 |

## 4. Per-Model OOF Metrics, NNLS Weights & Fit Times

### EXP-2KM-PURE_SATELLITE-AIR4THAI-SINGLE24H

| Model | OOF MAE | OOF RMSE | OOF R² | Pearson r | AQI Acc (%) | Weight | 100% Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 7.556 | 11.851 | 0.5423 | 0.7398 | 52.32 | 0.5320 | 0.0 |
| LightGBM | 7.637 | 11.827 | 0.5441 | 0.7386 | 51.52 | 0.3124 | 0.0 |
| ExtraTrees | 7.914 | 11.922 | 0.5368 | 0.7348 | 48.01 | 0.0936 | 0.0 |
| RandomForest | 7.814 | 11.725 | 0.5519 | 0.7445 | 48.51 | 0.0620 | 0.0 |

### EXP-2KM-PURE_SATELLITE-AIR4THAI-DAY

| Model | OOF MAE | OOF RMSE | OOF R² | Pearson r | AQI Acc (%) | Weight | 100% Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 7.189 | 11.266 | 0.5786 | 0.7640 | 54.70 | 0.4522 | 0.0 |
| LightGBM | 7.199 | 11.247 | 0.5801 | 0.7628 | 54.65 | 0.4321 | 0.0 |
| ExtraTrees | 7.569 | 11.438 | 0.5657 | 0.7535 | 50.18 | 0.1157 | 0.0 |
| RandomForest | 7.457 | 11.220 | 0.5821 | 0.7641 | 50.60 | 0.0000 | 0.0 |

### EXP-2KM-PURE_SATELLITE-AIR4THAI-NIGHT

| Model | OOF MAE | OOF RMSE | OOF R² | Pearson r | AQI Acc (%) | Weight | 100% Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 7.487 | 12.072 | 0.5347 | 0.7372 | 53.72 | 0.4614 | 0.0 |
| LightGBM | 7.489 | 11.932 | 0.5455 | 0.7412 | 53.48 | 0.4393 | 0.0 |
| ExtraTrees | 7.967 | 12.145 | 0.5291 | 0.7290 | 48.12 | 0.0000 | 0.0 |
| RandomForest | 7.822 | 11.932 | 0.5455 | 0.7397 | 48.96 | 0.0993 | 0.0 |

### EXP-2KM-FULL-AIR4THAI-SINGLE24H

| Model | OOF MAE | OOF RMSE | OOF R² | Pearson r | AQI Acc (%) | Weight | 100% Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 7.594 | 11.942 | 0.5352 | 0.7349 | 52.27 | 0.4873 | 107.3 |
| LightGBM | 7.650 | 11.920 | 0.5369 | 0.7350 | 51.69 | 0.3039 | 78.8 |
| ExtraTrees | 7.971 | 11.967 | 0.5332 | 0.7327 | 47.74 | 0.0627 | 523.8 |
| RandomForest | 7.859 | 11.786 | 0.5473 | 0.7414 | 48.55 | 0.1461 | 1871.6 |

### EXP-2KM-FULL-AIR4THAI-DAY

| Model | OOF MAE | OOF RMSE | OOF R² | Pearson r | AQI Acc (%) | Weight | 100% Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 7.140 | 11.235 | 0.5810 | 0.7668 | 54.99 | 0.5139 | 76.6 |
| LightGBM | 7.191 | 11.238 | 0.5807 | 0.7641 | 54.85 | 0.3634 | 59.9 |
| ExtraTrees | 7.617 | 11.461 | 0.5639 | 0.7524 | 49.66 | 0.0797 | 255.3 |
| RandomForest | 7.477 | 11.247 | 0.5801 | 0.7627 | 50.69 | 0.0429 | 875.2 |

### EXP-2KM-FULL-AIR4THAI-NIGHT

| Model | OOF MAE | OOF RMSE | OOF R² | Pearson r | AQI Acc (%) | Weight | 100% Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| XGBoost | 7.521 | 12.055 | 0.5361 | 0.7379 | 53.15 | 0.4226 | 72.4 |
| LightGBM | 7.487 | 11.899 | 0.5480 | 0.7434 | 53.43 | 0.5035 | 50.6 |
| ExtraTrees | 7.997 | 12.132 | 0.5301 | 0.7301 | 47.80 | 0.0739 | 194.7 |
| RandomForest | 7.912 | 11.996 | 0.5406 | 0.7366 | 48.42 | 0.0000 | 688.5 |

## 5. Saved Models & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_core4/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_core4/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_core4/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_core4/day_night_router_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_core4/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_core4/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_core4/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_core4/day_night_router_full_air4thai_pm25.json`
