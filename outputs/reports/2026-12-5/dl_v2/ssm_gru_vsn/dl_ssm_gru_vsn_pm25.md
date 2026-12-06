# 🧠 06. Cloud-Gated Selective-SSM / GRU + VSN — Day / Night Benchmark (PM25)

> Generated: `2026-12-05T22:18:33.607365+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 419,602 | 6.031 | 0.6871 | **6.441** | **0.6275** | 6.384 | 6.503 | 60.28 | 71.00 | 10740.7 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 419,602 | 6.238 | 0.6773 | **6.539** | **0.6250** | 6.551 | 6.526 | 59.91 | 69.21 | 9013.6 |
| `full` | Air4Thai | **Single 24h** | 445,353 | 5.829 | 0.7161 | **6.643** | **0.6508** | 6.578 | 6.713 | 58.19 | 75.44 | 6269.9 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 445,353 | 5.819 | 0.7215 | **6.545** | **0.6632** | 6.361 | 6.743 | 57.73 | 75.14 | 9515.9 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | +0.098 | -0.0025 | +0.167 | +0.023 | 0.410 | 0.301 | **SINGLE 24H WINS** |
| `full` | Air4Thai | -0.098 | +0.0124 | -0.217 | +0.030 | 0.814 | 0.726 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ssm_gru_vsn/day_night_dl_router_ssm_gru_vsn_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ssm_gru_vsn/day_night_dl_router_ssm_gru_vsn_full_air4thai_pm25.json`
