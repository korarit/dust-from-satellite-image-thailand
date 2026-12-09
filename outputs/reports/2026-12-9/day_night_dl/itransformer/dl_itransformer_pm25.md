# 🧠 03. iTransformer (Inverted Variate-Token) — Day / Night Benchmark (PM25)

> Generated: `2026-12-06T15:54:23.816814+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `tweedie` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Single 24h** | 468,417 | 6.089 | 0.6773 | **6.652** | **0.6199** | 6.590 | 6.719 | 57.74 | 75.69 | 2835.4 |
| `full_ecmwf` | Air4Thai | **Day/Night (06-18 ICT)** | 468,417 | 6.137 | 0.6850 | **6.236** | **0.6658** | 6.149 | 6.330 | 59.60 | 73.66 | 3278.4 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | -0.416 | +0.0459 | -0.441 | -0.389 | 0.563 | 0.099 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `full_ecmwf__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/day_night_dl/itransformer/exp_2km_full_ecmwf_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/day_night_dl/itransformer/exp_2km_full_ecmwf_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/day_night_dl/itransformer/exp_2km_full_ecmwf_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/day_night_dl/itransformer/day_night_dl_router_itransformer_full_ecmwf_air4thai_pm25.json`
