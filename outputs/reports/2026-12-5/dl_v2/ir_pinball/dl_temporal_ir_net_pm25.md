# 🧠 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) — Day / Night Benchmark (PM25)

> Generated: `2026-12-05T15:03:26.697706+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 315,683 | 5.991 | 0.7035 | **6.422** | **0.6490** | 6.358 | 6.490 | 60.27 | 68.08 | 2433.8 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 315,683 | 6.009 | 0.6968 | **6.404** | **0.6523** | 6.373 | 6.437 | 60.16 | 67.76 | 3254.9 |
| `full` | Air4Thai | **Single 24h** | 316,739 | 5.662 | 0.7298 | **6.512** | **0.6542** | 6.459 | 6.570 | 58.60 | 74.74 | 2859.3 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 316,739 | 5.879 | 0.7096 | **6.488** | **0.6597** | 6.354 | 6.633 | 58.60 | 74.80 | 2340.0 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.018 | +0.0033 | +0.015 | -0.053 | 0.431 | 0.395 | **TIE (~EQUAL)** |
| `full` | Air4Thai | -0.024 | +0.0055 | -0.105 | +0.063 | 0.850 | 0.609 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_pinball/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_pinball/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_pinball/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_pinball/day_night_dl_router_temporal_ir_net_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_pinball/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_pinball/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_pinball/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/ir_pinball/day_night_dl_router_temporal_ir_net_full_air4thai_pm25.json`
