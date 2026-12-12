# 🧠 02. TabM (BatchEnsemble k=32 + PLE) — Day / Night Benchmark (PM25)

> Generated: `2026-12-06T14:40:30.219320+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `tabular` (seq_len=1, cadence=3.0h) | Loss: `tweedie` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Single 24h** | 714,304 | 6.789 | 0.5966 | **7.460** | **0.5158** | 7.377 | 7.549 | 53.29 | 61.00 | 2151.9 |
| `full_ecmwf` | Air4Thai | **Day/Night (06-18 ICT)** | 714,304 | 6.596 | 0.6191 | **7.534** | **0.5267** | 7.278 | 7.810 | 52.70 | 61.53 | 2079.5 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | +0.074 | +0.0109 | -0.099 | +0.261 | 0.671 | 0.938 | **SINGLE 24H WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `full_ecmwf__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/day_night_dl/tabm/exp_2km_full_ecmwf_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/day_night_dl/tabm/exp_2km_full_ecmwf_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/day_night_dl/tabm/exp_2km_full_ecmwf_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/day_night_dl/tabm/day_night_dl_router_tabm_full_ecmwf_air4thai_pm25.json`
