# 🧩 Phase 4: Provider-Partitioned Production Training (PM25)

> Train isolated ensembles per ground-truth provider, then Combined; cross-provider generalization benchmark
*(Excluded sparse/non-representative networks: Clarity, AirNow, HabitatMap)*

## 1. Per-Provider Production Training Summary

> OOF = GroupKFold cv=3 in-period (cross-station). OOT = 2026 hold-out via test_matrices_by_res, same provider scope, never seen in fit.
> Tuned hyper-params are reused from output-dir as-is; cv change does not require retuning.

| Experiment | Resolution | Feature Set | Provider | N | **OOF MAE** | OOF R² | **OOT MAE** | OOT R² | OOT N |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **EXP-3KM-FULL-AIR4THAI** | 3km | full | Air4Thai | 311372 | **7.54** | 0.555 | **7.68** | 0.513 | 157462 |
| **EXP-3KM-FULL-AIRGRADIENT** | 3km | full | AirGradient | 278469 | **10.44** | 0.665 | **13.60** | 0.474 | 178044 |
| **EXP-3KM-FULL-COMBINED** | 3km | full | Combined (Air4Thai + AirGradient) | 589841 | **9.24** | 0.621 | **10.98** | 0.481 | 335506 |
| **EXP-3KM-PURE_SATELLITE-AIR4THAI** | 3km | pure_satellite | Air4Thai | 311372 | **7.52** | 0.557 | **7.71** | 0.507 | 157462 |
| **EXP-3KM-PURE_SATELLITE-AIRGRADIENT** | 3km | pure_satellite | AirGradient | 278469 | **10.33** | 0.669 | **13.68** | 0.470 | 178044 |
| **EXP-3KM-PURE_SATELLITE-COMBINED** | 3km | pure_satellite | Combined (Air4Thai + AirGradient) | 589841 | **9.24** | 0.623 | **11.06** | 0.479 | 335506 |
| **EXP-2KM-FULL-AIR4THAI** | 2km | full | Air4Thai | 311372 | **7.49** | 0.559 | **7.69** | 0.514 | 157462 |
| **EXP-2KM-FULL-AIRGRADIENT** | 2km | full | AirGradient | 278469 | **10.44** | 0.663 | **13.58** | 0.471 | 178044 |
| **EXP-2KM-FULL-COMBINED** | 2km | full | Combined (Air4Thai + AirGradient) | 589841 | **9.22** | 0.621 | **10.99** | 0.481 | 335506 |
| **EXP-2KM-PURE_SATELLITE-AIR4THAI** | 2km | pure_satellite | Air4Thai | 311372 | **7.51** | 0.558 | **7.73** | 0.506 | 157462 |
| **EXP-2KM-PURE_SATELLITE-AIRGRADIENT** | 2km | pure_satellite | AirGradient | 278469 | **10.36** | 0.668 | **13.64** | 0.474 | 178044 |
| **EXP-2KM-PURE_SATELLITE-COMBINED** | 2km | pure_satellite | Combined (Air4Thai + AirGradient) | 589841 | **9.20** | 0.625 | **11.07** | 0.477 | 335506 |
| **EXP-1KM-FULL-AIR4THAI** | 1km | full | Air4Thai | 311372 | **7.53** | 0.555 | **7.72** | 0.512 | 157462 |
| **EXP-1KM-FULL-AIRGRADIENT** | 1km | full | AirGradient | 278469 | **10.49** | 0.662 | **13.57** | 0.474 | 178044 |
| **EXP-1KM-FULL-COMBINED** | 1km | full | Combined (Air4Thai + AirGradient) | 589841 | **9.23** | 0.620 | **10.99** | 0.482 | 335506 |
| **EXP-1KM-PURE_SATELLITE-AIR4THAI** | 1km | pure_satellite | Air4Thai | 311372 | **7.49** | 0.560 | **7.75** | 0.505 | 157462 |
| **EXP-1KM-PURE_SATELLITE-AIRGRADIENT** | 1km | pure_satellite | AirGradient | 278469 | **10.38** | 0.668 | **13.62** | 0.476 | 178044 |
| **EXP-1KM-PURE_SATELLITE-COMBINED** | 1km | pure_satellite | Combined (Air4Thai + AirGradient) | 589841 | **9.21** | 0.624 | **11.09** | 0.479 | 335506 |
| **EXP-500M-FULL-AIR4THAI** | 500m | full | Air4Thai | 311372 | **7.53** | 0.552 | **7.71** | 0.512 | 157462 |
| **EXP-500M-FULL-AIRGRADIENT** | 500m | full | AirGradient | 278469 | **10.51** | 0.661 | **13.61** | 0.474 | 178044 |
| **EXP-500M-FULL-COMBINED** | 500m | full | Combined (Air4Thai + AirGradient) | 589841 | **9.22** | 0.621 | **10.99** | 0.482 | 335506 |
| **EXP-500M-PURE_SATELLITE-AIR4THAI** | 500m | pure_satellite | Air4Thai | 311372 | **7.50** | 0.556 | **7.73** | 0.507 | 157462 |
| **EXP-500M-PURE_SATELLITE-AIRGRADIENT** | 500m | pure_satellite | AirGradient | 278469 | **10.38** | 0.667 | **13.68** | 0.475 | 178044 |
| **EXP-500M-PURE_SATELLITE-COMBINED** | 500m | pure_satellite | Combined (Air4Thai + AirGradient) | 589841 | **9.20** | 0.625 | **11.04** | 0.482 | 335506 |

## 2. Cross-Provider Generalization (train → predict swap)

| Resolution | Feature Set | Trained On | Predicted On | Split | N | MAE | RMSE | R² | Pearson r | AQI Acc (%) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 3km | full | Air4Thai | Air4Thai | test | 157462 | 7.68 | 12.99 | 0.513 | 0.7241 | 50.39 |
| 3km | full | Air4Thai | AirGradient | test | 178044 | 14.94 | 28.56 | 0.375 | 0.6768 | 42.17 |
| 3km | full | AirGradient | Air4Thai | test | 157462 | 9.71 | 15.79 | 0.281 | 0.5925 | 45.97 |
| 3km | full | AirGradient | AirGradient | test | 178044 | 13.60 | 26.21 | 0.474 | 0.7093 | 52.32 |
| 3km | full | Combined (Air4Thai + AirGradient) | Air4Thai | test | 157462 | 7.96 | 13.23 | 0.496 | 0.7160 | 48.80 |
| 3km | full | Combined (Air4Thai + AirGradient) | AirGradient | test | 178044 | 13.66 | 26.19 | 0.474 | 0.7220 | 49.83 |
| 3km | pure_satellite | Air4Thai | Air4Thai | test | 157462 | 7.71 | 13.08 | 0.507 | 0.7192 | 50.93 |
| 3km | pure_satellite | Air4Thai | AirGradient | test | 178044 | 15.04 | 28.91 | 0.359 | 0.6648 | 41.78 |
| 3km | pure_satellite | AirGradient | Air4Thai | test | 157462 | 9.83 | 15.77 | 0.283 | 0.6009 | 45.66 |
| 3km | pure_satellite | AirGradient | AirGradient | test | 178044 | 13.68 | 26.30 | 0.470 | 0.7062 | 52.07 |
| 3km | pure_satellite | Combined (Air4Thai + AirGradient) | Air4Thai | test | 157462 | 8.04 | 13.32 | 0.488 | 0.7118 | 48.58 |
| 3km | pure_satellite | Combined (Air4Thai + AirGradient) | AirGradient | test | 178044 | 13.73 | 26.21 | 0.474 | 0.7218 | 49.66 |
| 2km | full | Air4Thai | Air4Thai | test | 157462 | 7.69 | 12.99 | 0.514 | 0.7239 | 50.53 |
| 2km | full | Air4Thai | AirGradient | test | 178044 | 14.91 | 28.64 | 0.371 | 0.6724 | 42.46 |
| 2km | full | AirGradient | Air4Thai | test | 157462 | 9.65 | 15.78 | 0.282 | 0.5897 | 46.29 |
| 2km | full | AirGradient | AirGradient | test | 178044 | 13.58 | 26.28 | 0.471 | 0.7071 | 52.48 |
| 2km | full | Combined (Air4Thai + AirGradient) | Air4Thai | test | 157462 | 7.99 | 13.23 | 0.496 | 0.7166 | 48.71 |
| 2km | full | Combined (Air4Thai + AirGradient) | AirGradient | test | 178044 | 13.65 | 26.16 | 0.475 | 0.7224 | 49.86 |
| 2km | pure_satellite | Air4Thai | Air4Thai | test | 157462 | 7.73 | 13.09 | 0.506 | 0.7187 | 50.68 |
| 2km | pure_satellite | Air4Thai | AirGradient | test | 178044 | 14.99 | 29.02 | 0.355 | 0.6615 | 42.70 |
| 2km | pure_satellite | AirGradient | Air4Thai | test | 157462 | 9.85 | 15.85 | 0.276 | 0.5981 | 45.82 |
| 2km | pure_satellite | AirGradient | AirGradient | test | 178044 | 13.64 | 26.19 | 0.474 | 0.7091 | 52.29 |
| 2km | pure_satellite | Combined (Air4Thai + AirGradient) | Air4Thai | test | 157462 | 8.06 | 13.33 | 0.488 | 0.7113 | 48.63 |
| 2km | pure_satellite | Combined (Air4Thai + AirGradient) | AirGradient | test | 178044 | 13.73 | 26.24 | 0.472 | 0.7204 | 49.57 |
| 1km | full | Air4Thai | Air4Thai | test | 157462 | 7.72 | 13.01 | 0.512 | 0.7232 | 50.22 |
| 1km | full | Air4Thai | AirGradient | test | 178044 | 14.97 | 28.61 | 0.373 | 0.6735 | 41.56 |
| 1km | full | AirGradient | Air4Thai | test | 157462 | 9.67 | 15.77 | 0.283 | 0.5918 | 46.04 |
| 1km | full | AirGradient | AirGradient | test | 178044 | 13.57 | 26.21 | 0.474 | 0.7094 | 52.31 |
| 1km | full | Combined (Air4Thai + AirGradient) | Air4Thai | test | 157462 | 7.96 | 13.20 | 0.497 | 0.7175 | 48.81 |
| 1km | full | Combined (Air4Thai + AirGradient) | AirGradient | test | 178044 | 13.66 | 26.15 | 0.476 | 0.7230 | 49.60 |
| 1km | pure_satellite | Air4Thai | Air4Thai | test | 157462 | 7.75 | 13.11 | 0.505 | 0.7175 | 50.66 |
| 1km | pure_satellite | Air4Thai | AirGradient | test | 178044 | 15.01 | 28.86 | 0.362 | 0.6656 | 41.88 |
| 1km | pure_satellite | AirGradient | Air4Thai | test | 157462 | 9.83 | 15.80 | 0.280 | 0.6018 | 45.96 |
| 1km | pure_satellite | AirGradient | AirGradient | test | 178044 | 13.62 | 26.15 | 0.476 | 0.7099 | 52.22 |
| 1km | pure_satellite | Combined (Air4Thai + AirGradient) | Air4Thai | test | 157462 | 8.08 | 13.35 | 0.487 | 0.7108 | 48.33 |
| 1km | pure_satellite | Combined (Air4Thai + AirGradient) | AirGradient | test | 178044 | 13.75 | 26.18 | 0.475 | 0.7220 | 49.27 |
| 500m | full | Air4Thai | Air4Thai | test | 157462 | 7.71 | 13.01 | 0.512 | 0.7233 | 50.36 |
| 500m | full | Air4Thai | AirGradient | test | 178044 | 14.96 | 28.65 | 0.371 | 0.6714 | 41.77 |
| 500m | full | AirGradient | Air4Thai | test | 157462 | 9.71 | 15.80 | 0.281 | 0.5897 | 45.94 |
| 500m | full | AirGradient | AirGradient | test | 178044 | 13.61 | 26.20 | 0.474 | 0.7094 | 52.22 |
| 500m | full | Combined (Air4Thai + AirGradient) | Air4Thai | test | 157462 | 7.97 | 13.21 | 0.497 | 0.7172 | 48.74 |
| 500m | full | Combined (Air4Thai + AirGradient) | AirGradient | test | 178044 | 13.66 | 26.14 | 0.476 | 0.7229 | 49.70 |
| 500m | pure_satellite | Air4Thai | Air4Thai | test | 157462 | 7.73 | 13.08 | 0.507 | 0.7189 | 50.84 |
| 500m | pure_satellite | Air4Thai | AirGradient | test | 178044 | 14.94 | 28.70 | 0.369 | 0.6726 | 42.59 |
| 500m | pure_satellite | AirGradient | Air4Thai | test | 157462 | 9.85 | 15.78 | 0.282 | 0.6017 | 45.82 |
| 500m | pure_satellite | AirGradient | AirGradient | test | 178044 | 13.68 | 26.18 | 0.475 | 0.7092 | 52.17 |
| 500m | pure_satellite | Combined (Air4Thai + AirGradient) | Air4Thai | test | 157462 | 8.05 | 13.31 | 0.490 | 0.7129 | 48.68 |
| 500m | pure_satellite | Combined (Air4Thai + AirGradient) | AirGradient | test | 178044 | 13.68 | 26.10 | 0.478 | 0.7247 | 49.75 |

## 3. Persisted Checkpoints
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_3km_full_air4thai_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_3km_full_airgradient_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_3km_full_combined_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_3km_pure_satellite_air4thai_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_3km_pure_satellite_airgradient_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_3km_pure_satellite_combined_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_2km_full_air4thai_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_2km_full_airgradient_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_2km_full_combined_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_2km_pure_satellite_air4thai_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_2km_pure_satellite_airgradient_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_2km_pure_satellite_combined_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_1km_full_air4thai_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_1km_full_airgradient_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_1km_full_combined_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_1km_pure_satellite_air4thai_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_1km_pure_satellite_airgradient_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_1km_pure_satellite_combined_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_500m_full_air4thai_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_500m_full_airgradient_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_500m_full_combined_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_500m_pure_satellite_air4thai_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_500m_pure_satellite_airgradient_pm25`
- `/content/drive/MyDrive/dust_project/outputs/pm25/models/exp_500m_pure_satellite_combined_pm25`