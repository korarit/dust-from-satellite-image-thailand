# 🧠 03. iTransformer (Inverted Variate-Token) — Day / Night Benchmark (PM25)

> Generated: `2026-12-04T06:19:26.510562+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `tweedie` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 465,729 | 7.087 | 0.5975 | **7.301** | **0.5733** | 7.264 | 7.339 | 54.67 | 67.75 | 3235.4 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 465,729 | 7.089 | 0.5886 | **6.984** | **0.5973** | 6.952 | 7.017 | 56.06 | 65.57 | 3193.5 |
| `full` | Air4Thai | **Single 24h** | 467,137 | 6.110 | 0.6805 | **6.778** | **0.6242** | 6.734 | 6.826 | 57.83 | 73.91 | 2428.9 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 467,137 | 6.266 | 0.6678 | **7.015** | **0.6184** | 7.083 | 6.943 | 55.48 | 73.37 | 3147.3 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.317 | +0.0240 | -0.312 | -0.322 | 0.214 | -0.105 | **DAY/NIGHT WINS** |
| `full` | Air4Thai | +0.237 | -0.0058 | +0.349 | +0.117 | 0.668 | 0.749 | **SINGLE 24H WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/itransformer/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/itransformer/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/itransformer/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/itransformer/day_night_dl_router_itransformer_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/itransformer/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/itransformer/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/itransformer/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/itransformer/day_night_dl_router_itransformer_full_air4thai_pm25.json`
