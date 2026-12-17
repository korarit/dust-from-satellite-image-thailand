# DL v1 & v2 ONNX Export Summary (PM25)

- **ONNX Root**: `/content/drive/MyDrive/dust_project/outputs_v5/pm25/models/onnx`
- **Exported Runs**: 18

| Suite | Pipeline | Arch | Feature Set | Regime | Mode | Folds | Params | PT (MB) | ONNX (MB) | Max Diff |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `v1` | `itransformer` | `itransformer` | `full_ecmwf` | `day` | `sequence` | 3 | 468,545 | 12.87 | 5.46 | `2.29e-05` |
| `v1` | `itransformer` | `itransformer` | `full_ecmwf` | `night` | `sequence` | 3 | 468,545 | 12.01 | 5.46 | `3.05e-05` |
| `v1` | `tabm` | `tabm` | `full_ecmwf` | `day` | `tabular` | 3 | 721,360 | 21.42 | 8.31 | `4.20e-05` |
| `v1` | `tabm` | `tabm` | `full_ecmwf` | `night` | `tabular` | 3 | 721,360 | 19.98 | 8.31 | `4.58e-05` |
| `v1` | `temporal_ir_net` | `temporal_ir_net` | `full_ecmwf` | `day` | `sequence` | 3 | 317,665 | 11.14 | 3.75 | `1.53e-05` |
| `v1` | `temporal_ir_net` | `temporal_ir_net` | `full_ecmwf` | `night` | `sequence` | 3 | 317,665 | 10.29 | 3.75 | `1.91e-05` |
| `v1` | `tft_lite` | `tft_lite` | `full_ecmwf` | `day` | `sequence` | 3 | 368,064 | 28.68 | 4.49 | `1.14e-05` |
| `v1` | `tft_lite` | `tft_lite` | `full_ecmwf` | `night` | `sequence` | 3 | 368,064 | 26.03 | 4.49 | `2.29e-05` |
| `v2` | `ir_hybrid` | `temporal_ir_net` | `full_ecmwf` | `day` | `sequence` | 3 | 317,665 | 11.14 | 3.75 | `1.14e-05` |
| `v2` | `ir_hybrid` | `temporal_ir_net` | `full_ecmwf` | `night` | `sequence` | 3 | 317,665 | 10.29 | 3.75 | `1.14e-05` |
| `v2` | `ir_pinball` | `temporal_ir_net` | `full_ecmwf` | `day` | `sequence` | 3 | 317,795 | 28.01 | 3.75 | `1.14e-05` |
| `v2` | `ir_pinball` | `temporal_ir_net` | `full_ecmwf` | `night` | `sequence` | 3 | 317,795 | 25.36 | 3.75 | `1.53e-05` |
| `v2` | `ssm_gru_vsn` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `sequence` | 3 | 471,104 | 29.86 | 6.15 | `1.14e-05` |
| `v2` | `ssm_gru_vsn` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `sequence` | 3 | 471,104 | 27.21 | 6.15 | `2.29e-05` |
| `v2` | `st_sat_gnn` | `st_sat_gnn` | `full_ecmwf` | `day` | `spatiotemporal_graph` | 3 | 364,579 | 26.73 | 4.33 | `1.14e-05` |
| `v2` | `st_sat_gnn` | `st_sat_gnn` | `full_ecmwf` | `night` | `spatiotemporal_graph` | 3 | 364,579 | 24.33 | 4.33 | `1.53e-05` |
| `v2` | `vsn_tcn_patch` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `sequence` | 3 | 510,912 | 30.34 | 6.28 | `1.34e-05` |
| `v2` | `vsn_tcn_patch` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `sequence` | 3 | 510,912 | 27.70 | 6.28 | `4.58e-05` |

## Skipped Directories

- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_day_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_night_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
