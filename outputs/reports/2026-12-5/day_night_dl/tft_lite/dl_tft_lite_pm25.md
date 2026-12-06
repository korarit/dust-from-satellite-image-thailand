# 🧠 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) — Day / Night Benchmark (PM25)

> Generated: `2026-12-04T06:22:43.422678+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 316,562 | 6.405 | 0.6738 | **6.394** | **0.6624** | 6.321 | 6.471 | 60.47 | 70.72 | 7067.2 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 316,562 | 6.470 | 0.6540 | **6.368** | **0.6577** | 6.325 | 6.415 | 60.31 | 66.55 | 6445.7 |
| `full` | Air4Thai | **Single 24h** | 342,313 | 6.010 | 0.7086 | **6.690** | **0.6699** | 6.646 | 6.736 | 57.07 | 79.82 | 5538.4 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 342,313 | 6.288 | 0.6881 | **6.626** | **0.6691** | 6.395 | 6.873 | 57.23 | 77.45 | 6096.5 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.026 | -0.0047 | +0.004 | -0.056 | -0.011 | -0.102 | **DAY/NIGHT WINS** |
| `full` | Air4Thai | -0.064 | -0.0008 | -0.251 | +0.137 | 0.680 | 0.338 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tft_lite/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tft_lite/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tft_lite/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tft_lite/day_night_dl_router_tft_lite_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tft_lite/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tft_lite/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tft_lite/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tft_lite/day_night_dl_router_tft_lite_full_air4thai_pm25.json`
