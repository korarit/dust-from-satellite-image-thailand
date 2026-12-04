# 🧠 02. TabM (BatchEnsemble k=32 + PLE) — Day / Night Benchmark (PM25)

> Generated: `2026-12-04T06:16:06.682641+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `tabular` (seq_len=1, cadence=3.0h) | Loss: `tweedie` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 566,128 | 8.358 | 0.4166 | **7.753** | **0.5083** | 7.536 | 7.986 | 51.24 | 55.54 | 2509.0 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 566,128 | 8.224 | 0.4374 | **7.755** | **0.5102** | 7.467 | 8.064 | 51.62 | 57.46 | 2482.3 |
| `full` | Air4Thai | **Single 24h** | 643,744 | 7.215 | 0.5513 | **7.721** | **0.5308** | 7.490 | 7.969 | 51.91 | 66.93 | 2261.2 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 643,744 | 7.007 | 0.5736 | **7.779** | **0.5347** | 7.603 | 7.968 | 51.19 | 67.32 | 2168.4 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | +0.002 | +0.0019 | -0.069 | +0.078 | -0.605 | -0.469 | **TIE (~EQUAL)** |
| `full` | Air4Thai | +0.058 | +0.0039 | +0.113 | -0.001 | 0.506 | 0.772 | **SINGLE 24H WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tabm/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tabm/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tabm/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tabm/day_night_dl_router_tabm_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tabm/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tabm/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tabm/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/day_night_dl/tabm/day_night_dl_router_tabm_full_air4thai_pm25.json`
