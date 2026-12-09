# 🧠 01. Physics-Gated Temporal IR-Net (TCN+PLR+FiLM) — Day / Night Benchmark (PM25)

> Generated: `2026-12-09T12:58:24.718349+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Single 24h** | 317,699 | 5.456 | 0.7389 | **6.039** | **0.6904** | 6.012 | 6.068 | 60.45 | 72.96 | 3604.7 |
| `full_ecmwf` | Air4Thai | **Day/Night (06-18 ICT)** | 317,699 | 5.549 | 0.7350 | **5.951** | **0.6982** | 5.886 | 6.022 | 60.66 | 71.20 | 2815.9 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | -0.088 | +0.0078 | -0.126 | -0.046 | 0.583 | 0.402 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `full_ecmwf__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/ir_pinball/exp_2km_full_ecmwf_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/ir_pinball/exp_2km_full_ecmwf_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/ir_pinball/exp_2km_full_ecmwf_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/ir_pinball/day_night_dl_router_temporal_ir_net_full_ecmwf_air4thai_pm25.json`
