# 🧠 05. VSN-TCN-Patch Hybrid (VSN + Dilated TCN + PatchAttn + IMHA) — Day / Night Benchmark (PM25)

> Generated: `2026-12-05T18:20:49.998645+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet`
> Input Mode: `sequence` (seq_len=17, cadence=3.0h) | Loss: `pinball` | Preset: `base`
> Split: **Day** = `06:00–17:59 Asia/Bangkok` | **Night** = `18:00–05:59 Asia/Bangkok`
> Validation: GroupKFold (`cv=3` by `station_code`) + Strict OOT (`>= 2026-01-01`)

## 1. Head-to-Head Comparison: Single 24h vs Day/Night Split (OOT 2026)

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 459,410 | 6.216 | 0.6773 | **6.489** | **0.6481** | 6.436 | 6.545 | 60.09 | 68.67 | 8273.9 |
| `pure_satellite` | Air4Thai | **Day/Night (06-18 ICT)** | 459,410 | 6.423 | 0.6627 | **6.337** | **0.6676** | 6.293 | 6.384 | 60.85 | 69.63 | 7435.7 |
| `full` | Air4Thai | **Single 24h** | 485,161 | 6.110 | 0.7036 | **6.826** | **0.6490** | 6.787 | 6.869 | 57.04 | 79.58 | 6096.0 |
| `full` | Air4Thai | **Day/Night (06-18 ICT)** | 485,161 | 6.059 | 0.7022 | **6.611** | **0.6594** | 6.468 | 6.765 | 57.59 | 77.21 | 6487.1 |

## 2. Delta Summary (Day/Night Split minus Single 24h on OOT 2026)

| Feature Set | Provider | Δ OOT All MAE | Δ OOT All R² | Δ Day MAE | Δ Night MAE | Single Gap (OOT−OOF) | Split Gap (OOT−OOF) | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | -0.152 | +0.0195 | -0.143 | -0.161 | 0.273 | -0.086 | **DAY/NIGHT WINS** |
| `full` | Air4Thai | -0.215 | +0.0104 | -0.319 | -0.104 | 0.716 | 0.552 | **DAY/NIGHT WINS** |

## 3. Saved Models, OOF/OOT Predictions & Router Manifests

### `pure_satellite__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_pure_satellite_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_pure_satellite_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_pure_satellite_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/vsn_tcn_patch/day_night_dl_router_vsn_tcn_patch_pure_satellite_air4thai_pm25.json`

### `full__air4thai`
- **single_24h_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_full_air4thai_single24h_pm25`
- **day_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_full_air4thai_day_pm25`
- **night_model_dir**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/vsn_tcn_patch/exp_2km_full_air4thai_night_pm25`
- **router_manifest**: `/content/drive/MyDrive/dust_project/outputs_data_v2/pm25/models/dl_v2/vsn_tcn_patch/day_night_dl_router_vsn_tcn_patch_full_air4thai_pm25.json`
