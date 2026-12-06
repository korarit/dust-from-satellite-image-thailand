# 🧠 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) — Day / Night Benchmark (PM25)

> Generated: `2026-12-05T16:41:29.825734+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `hybrid` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 315,553 | 6.000 | 0.7002 | **6.400** | **0.6460** | 6.336 | 6.468 | 60.19 | 67.51 | 2561.2 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 315,553 | 6.044 | 0.6922 | **6.434** | **0.6421** | 6.364 | 6.509 | 60.20 | 68.71 | 3110.5 |
| `full` | Air4Thai | **Single 24h** | 316,609 | 5.689 | 0.7277 | **6.531** | **0.6585** | 6.468 | 6.597 | 58.38 | 75.95 | 2923.1 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 316,609 | 5.834 | 0.7069 | **6.515** | **0.6464** | 6.449 | 6.586 | 58.50 | 76.19 | 2564.3 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | +0.034 | -0.0039 | +0.028 | +0.041 | 0.400 | 0.390 | **SINGLE 24H WINS** |
| `full` | Air4Thai | -0.016 | -0.0121 | -0.019 | -0.011 | 0.842 | 0.681 | **TIE (~EQUAL)** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_hybrid/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_hybrid/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_hybrid/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_hybrid/day_night_dl_router_temporal_ir_net_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_hybrid/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_hybrid/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_hybrid/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_hybrid/day_night_dl_router_temporal_ir_net_full_air4thai_pm25.json`
