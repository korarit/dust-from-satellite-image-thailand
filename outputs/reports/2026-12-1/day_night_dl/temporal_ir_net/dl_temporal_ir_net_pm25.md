# 🧠 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) — Day / Night Benchmark (PM25)

> Generated: `2026-12-01T12:24:51.526269+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `tweedie` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 315,553 | 5.875 | 0.7306 | **6.750** | **0.6203** | 6.725 | 6.776 | 58.05 | 69.30 | 1181.4 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 315,553 | 6.005 | 0.7212 | **6.655** | **0.6160** | 6.616 | 6.696 | 58.24 | 67.53 | 1292.4 |
| `full` | Air4Thai | **Single 24h** | 316,609 | 5.897 | 0.7183 | **6.633** | **0.6351** | 6.601 | 6.667 | 58.86 | 68.93 | 1330.8 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 316,609 | 6.071 | 0.7133 | **6.686** | **0.6169** | 6.655 | 6.719 | 58.45 | 68.41 | 1440.1 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.095 | -0.0043 | -0.109 | -0.080 | 0.875 | 0.650 | **DAY/NIGHT WINS** |
| `full` | Air4Thai | +0.053 | -0.0182 | +0.054 | +0.052 | 0.736 | 0.615 | **SINGLE 24H WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/temporal_ir_net/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/temporal_ir_net/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/temporal_ir_net/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/temporal_ir_net/day_night_dl_router_temporal_ir_net_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/temporal_ir_net/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/temporal_ir_net/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/temporal_ir_net/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/temporal_ir_net/day_night_dl_router_temporal_ir_net_full_air4thai_pm25.json`
