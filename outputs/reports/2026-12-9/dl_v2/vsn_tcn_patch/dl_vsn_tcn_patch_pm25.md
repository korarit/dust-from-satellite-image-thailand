# 🧠 05. VSN-TCN-Patch Hybrid (VSN + Dilated TCN + PatchAttn + IMHA) — Day / Night Benchmark (PM25)

> Generated: `2026-12-09T13:04:00.695114+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Single 24h** | 508,571 | 5.922 | 0.7105 | **5.943** | **0.6987** | 5.925 | 5.963 | 60.33 | 67.18 | 4466.3 |
| `full_ecmwf` | Air4Thai | **Day/Night (06-18 ICT)** | 508,571 | 5.985 | 0.6953 | **6.046** | **0.6983** | 5.813 | 6.296 | 60.36 | 68.61 | 6284.6 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | +0.103 | -0.0004 | -0.112 | +0.333 | 0.021 | 0.061 | **SINGLE 24H WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `full_ecmwf__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_full_ecmwf_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_full_ecmwf_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_full_ecmwf_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_v3/pm25/models/dl_v2/vsn_tcn_patch/day_night_dl_router_vsn_tcn_patch_full_ecmwf_air4thai_pm25.json`
