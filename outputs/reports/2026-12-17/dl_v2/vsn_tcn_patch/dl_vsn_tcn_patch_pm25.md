# 🧠 05. VSN-TCN-Patch Hybrid (VSN + Dilated TCN + PatchAttn + IMHA) — Day / Night Benchmark (PM25)

> Generated: `2026-12-17T08:40:33.487666+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix_enriched_v2.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Day/Night (06-18 ICT)** | 510,912 | 5.932 | 0.7140 | **6.024** | **0.7070** | 5.928 | 6.126 | 60.76 | 74.47 | 4317.9 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `full_ecmwf__air4thai`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v5/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_full_ecmwf_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v5/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_full_ecmwf_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_v5/pm25/models/dl_v2/vsn_tcn_patch/day_night_dl_router_vsn_tcn_patch_full_ecmwf_air4thai_pm25.json`
