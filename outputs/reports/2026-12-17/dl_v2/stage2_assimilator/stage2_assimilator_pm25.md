# Stage-2 Topography-Aware Ground-Station Residual Assimilator (PM25)

> Generated: `2026-12-17T15:43:08.321752+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix_enriched_v2.parquet`
> Stage-1 Spec: `auto` (blend=`reg_mae`)

| Strategy | Feature Set | Provider | Stage-1 OOT MAE | **Stage-2 OOT MAE** | **Stage-2 OOT R²** | **Pearson r** | 80% PI Cov | CQR Cov | Pinball | Sink-Only MAE |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Day/Night (06-18 ICT) | `full_ecmwf` | Air4Thai | 5.785 | **4.238** | **0.8198** | **0.9059** | 74.3% | 86.8% | 1.3848 | 5.785 |