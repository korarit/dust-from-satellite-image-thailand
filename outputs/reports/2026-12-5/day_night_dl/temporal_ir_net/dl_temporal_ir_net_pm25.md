# 🧠 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) — Day / Night Benchmark (PM25)

> Generated: `2026-12-04T06:12:47.891545+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `tweedie` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 315,553 | 5.948 | 0.7052 | **6.457** | **0.6534** | 6.400 | 6.519 | 60.12 | 70.94 | 3324.5 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 315,553 | 6.110 | 0.6875 | **6.474** | **0.6483** | 6.480 | 6.469 | 59.72 | 68.39 | 3408.3 |
| `full` | Air4Thai | **Single 24h** | 316,609 | 5.710 | 0.7334 | **6.511** | **0.6638** | 6.463 | 6.563 | 58.49 | 75.74 | 2675.1 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 316,609 | 5.877 | 0.7156 | **6.630** | **0.6571** | 6.567 | 6.697 | 57.31 | 76.93 | 3068.1 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | +0.017 | -0.0051 | +0.080 | -0.050 | 0.509 | 0.364 | **TIE (~EQUAL)** |
| `full` | Air4Thai | +0.119 | -0.0067 | +0.104 | +0.134 | 0.801 | 0.753 | **SINGLE 24H WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/temporal_ir_net/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/temporal_ir_net/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/temporal_ir_net/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/temporal_ir_net/day_night_dl_router_temporal_ir_net_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/temporal_ir_net/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/temporal_ir_net/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/temporal_ir_net/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/temporal_ir_net/day_night_dl_router_temporal_ir_net_full_air4thai_pm25.json`
