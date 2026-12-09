# 🧠 06. Cloud-Gated Selective-SSM / GRU + VSN — Day / Night Benchmark (PM25)

> Generated: `2026-12-09T13:06:50.428014+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Single 24h** | 468,763 | 5.639 | 0.7258 | **6.146** | **0.6747** | 6.121 | 6.171 | 60.07 | 70.13 | 8133.7 |
| `full_ecmwf` | Air4Thai | **Day/Night (06-18 ICT)** | 468,763 | 5.689 | 0.7272 | **5.957** | **0.6938** | 5.981 | 5.931 | 61.52 | 70.93 | 9331.3 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | -0.189 | +0.0191 | -0.140 | -0.240 | 0.507 | 0.268 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `full_ecmwf__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_full_ecmwf_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_full_ecmwf_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/ssm_gru_vsn/exp_2km_full_ecmwf_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/ssm_gru_vsn/day_night_dl_router_ssm_gru_vsn_full_ecmwf_air4thai_pm25.json`
