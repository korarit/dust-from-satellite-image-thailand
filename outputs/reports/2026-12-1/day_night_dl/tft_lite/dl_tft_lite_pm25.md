# 🧠 04. TFT-Lite (Static/Dynamic VSN + LSTM + IMHA) — Day / Night Benchmark (PM25)

> Generated: `2026-12-01T16:35:39.116678+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 316,562 | 6.395 | 0.6868 | **6.645** | **0.6278** | 6.584 | 6.710 | 59.00 | 69.30 | 2682.2 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 316,562 | 6.651 | 0.6769 | **6.627** | **0.6301** | 6.543 | 6.716 | 59.17 | 69.20 | 3372.8 |
| `full` | Air4Thai | **Single 24h** | 342,313 | 6.404 | 0.6753 | **6.449** | **0.6512** | 6.422 | 6.478 | 60.07 | 66.85 | 3019.1 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 342,313 | 6.662 | 0.6784 | **6.664** | **0.6268** | 6.645 | 6.686 | 58.84 | 68.19 | 3390.5 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.018 | +0.0023 | -0.041 | +0.006 | 0.250 | -0.024 | **TIE (~EQUAL)** |
| `full` | Air4Thai | +0.215 | -0.0244 | +0.223 | +0.208 | 0.045 | 0.002 | **SINGLE 24H WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tft_lite/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tft_lite/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tft_lite/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tft_lite/day_night_dl_router_tft_lite_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tft_lite/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tft_lite/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tft_lite/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tft_lite/day_night_dl_router_tft_lite_full_air4thai_pm25.json`
