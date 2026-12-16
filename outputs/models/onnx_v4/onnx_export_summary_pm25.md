# DL v1 & v2 ONNX Export Summary (PM25)

- **ONNX Root**: `/content/drive/MyDrive/dust_project/outputs_v4/pm25/models/onnx`
- **Exported Runs**: 21

| Suite | Pipeline | Arch | Feature Set | Regime | Mode | Folds | Params | PT (MB) | ONNX (MB) | Max Diff |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `v1` | `itransformer` | `itransformer` | `full_ecmwf` | `day` | `sequence` | 3 | 468,801 | 12.87 | 5.46 | `2.29e-05` |
| `v1` | `itransformer` | `itransformer` | `full_ecmwf` | `night` | `sequence` | 3 | 468,801 | 12.02 | 5.46 | `3.81e-05` |
| `v1` | `tabm` | `tabm` | `full_ecmwf` | `day` | `tabular` | 3 | 735,472 | 21.59 | 8.47 | `4.58e-05` |
| `v1` | `tabm` | `tabm` | `full_ecmwf` | `night` | `tabular` | 3 | 735,472 | 20.14 | 8.47 | `7.63e-05` |
| `v1` | `temporal_ir_net` | `temporal_ir_net` | `full_ecmwf` | `day` | `sequence` | 3 | 317,857 | 11.14 | 3.75 | `1.14e-05` |
| `v1` | `temporal_ir_net` | `temporal_ir_net` | `full_ecmwf` | `night` | `sequence` | 3 | 317,857 | 10.29 | 3.75 | `1.53e-05` |
| `v1` | `temporal_ir_net` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `sequence` | 3 | 317,857 | 17.87 | 3.75 | `1.53e-05` |
| `v1` | `tft_lite` | `tft_lite` | `full_ecmwf` | `day` | `sequence` | 3 | 372,746 | 28.73 | 4.54 | `1.53e-05` |
| `v1` | `tft_lite` | `tft_lite` | `full_ecmwf` | `night` | `sequence` | 3 | 372,746 | 26.09 | 4.54 | `4.58e-05` |
| `v2` | `ir_hybrid` | `temporal_ir_net` | `full_ecmwf` | `day` | `sequence` | 3 | 317,857 | 11.14 | 3.75 | `1.53e-05` |
| `v2` | `ir_hybrid` | `temporal_ir_net` | `full_ecmwf` | `night` | `sequence` | 3 | 317,857 | 10.29 | 3.75 | `1.53e-05` |
| `v2` | `ir_hybrid` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `sequence` | 3 | 317,857 | 17.87 | 3.75 | `3.05e-05` |
| `v2` | `ir_pinball` | `temporal_ir_net` | `full_ecmwf` | `day` | `sequence` | 3 | 317,987 | 28.01 | 3.75 | `1.14e-05` |
| `v2` | `ir_pinball` | `temporal_ir_net` | `full_ecmwf` | `night` | `sequence` | 3 | 317,987 | 25.36 | 3.75 | `1.14e-05` |
| `v2` | `ir_pinball` | `temporal_ir_net` | `full_ecmwf` | `single24h` | `sequence` | 3 | 317,987 | 49.81 | 3.75 | `1.53e-05` |
| `v2` | `ssm_gru_vsn` | `ssm_gru_vsn` | `full_ecmwf` | `day` | `sequence` | 3 | 475,786 | 29.91 | 6.20 | `3.05e-05` |
| `v2` | `ssm_gru_vsn` | `ssm_gru_vsn` | `full_ecmwf` | `night` | `sequence` | 3 | 475,786 | 27.27 | 6.20 | `2.29e-05` |
| `v2` | `st_sat_gnn` | `st_sat_gnn` | `full_ecmwf` | `day` | `spatiotemporal_graph` | 3 | 365,539 | 26.74 | 4.35 | `1.14e-05` |
| `v2` | `st_sat_gnn` | `st_sat_gnn` | `full_ecmwf` | `night` | `spatiotemporal_graph` | 3 | 365,539 | 24.34 | 4.35 | `2.29e-05` |
| `v2` | `vsn_tcn_patch` | `vsn_tcn_patch` | `full_ecmwf` | `day` | `sequence` | 3 | 515,594 | 30.40 | 6.33 | `1.14e-05` |
| `v2` | `vsn_tcn_patch` | `vsn_tcn_patch` | `full_ecmwf` | `night` | `sequence` | 3 | 515,594 | 27.75 | 6.33 | `4.58e-05` |

## Skipped Directories

- `[v1] tabm/exp_2km_full_ecmwf_air4thai_single24h_pm25`: no fold_*.pt checkpoints found
- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_day_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] lag_gbdt/exp_2km_full_ecmwf_air4thai_night_pm25`: lag_gbdt checkpoints (*_cv.joblib) store OOF/OOT predictions only, not fitted tree estimators
- `[v2] ssm_gru_vsn/exp_2km_full_ecmwf_air4thai_single24h_pm25`: no fold_*.pt checkpoints found
- `[v2] vsn_tcn_patch/exp_2km_full_ecmwf_air4thai_single24h_pm25`: no fold_*.pt checkpoints found
