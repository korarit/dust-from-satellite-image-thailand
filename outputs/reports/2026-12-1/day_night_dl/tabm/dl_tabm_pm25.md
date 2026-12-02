# 🧠 02. TabM (BatchEnsemble k=32 + PLE) — Day / Night Benchmark (PM25)

> Generated: `2026-12-01T13:56:25.494582+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `tabular` (seq_len=1, cadence=3.0h) | Loss: `tweedie` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 566,128 | 8.170 | 0.5069 | **8.140** | **0.4843** | 7.953 | 8.340 | 48.94 | 56.83 | 1008.0 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 566,128 | 8.097 | 0.5100 | **7.979** | **0.4849** | 7.747 | 8.227 | 50.46 | 56.54 | 954.9 |
| `full` | Air4Thai | **Single 24h** | 643,744 | 8.187 | 0.4927 | **7.955** | **0.4973** | 7.745 | 8.180 | 50.15 | 55.16 | 1022.7 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 643,744 | 8.186 | 0.5016 | **7.857** | **0.5009** | 7.688 | 8.037 | 50.60 | 54.68 | 1013.3 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.161 | +0.0006 | -0.206 | -0.113 | -0.030 | -0.118 | **DAY/NIGHT WINS** |
| `full` | Air4Thai | -0.098 | +0.0036 | -0.057 | -0.143 | -0.232 | -0.329 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tabm/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tabm/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tabm/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tabm/day_night_dl_router_tabm_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tabm/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tabm/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tabm/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/tabm/day_night_dl_router_tabm_full_air4thai_pm25.json`
