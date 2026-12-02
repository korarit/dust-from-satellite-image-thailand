# 🧠 03. iTransformer (Inverted Variate-Token) — Day / Night Benchmark (PM25)

> Generated: `2026-12-01T15:05:43.619789+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `tweedie` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 465,729 | 7.166 | 0.6149 | **7.326** | **0.5662** | 7.294 | 7.360 | 54.56 | 62.46 | 1212.0 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 465,729 | 7.164 | 0.6234 | **7.132** | **0.5682** | 7.042 | 7.228 | 55.99 | 65.89 | 1432.3 |
| `full` | Air4Thai | **Single 24h** | 467,137 | 7.254 | 0.6092 | **7.161** | **0.5757** | 7.132 | 7.191 | 54.61 | 64.03 | 1115.4 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 467,137 | 7.083 | 0.6330 | **7.018** | **0.5738** | 6.956 | 7.085 | 56.17 | 62.32 | 1396.3 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.194 | +0.0020 | -0.252 | -0.132 | 0.160 | -0.032 | **DAY/NIGHT WINS** |
| `full` | Air4Thai | -0.143 | -0.0019 | -0.176 | -0.106 | -0.093 | -0.065 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/itransformer/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/itransformer/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/itransformer/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/itransformer/day_night_dl_router_itransformer_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/itransformer/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/itransformer/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/itransformer/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs/pm25/models/day_night_dl/itransformer/day_night_dl_router_itransformer_full_air4thai_pm25.json`
