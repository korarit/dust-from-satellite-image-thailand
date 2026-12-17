# Stage-2 Topography-Aware Ground-Station Residual Assimilator (PM25)

> Generated: `2026-12-16T15:50:02.761767+00:00`
> Matrix: `/content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix_enriched.parquet`
> Stage-1 Spec: `auto` (blend=`reg_mae`)

| Strategy | Feature Set | Provider | Stage-1 OOT MAE | **Stage-2 OOT MAE** | **Stage-2 OOT R²** | **Pearson r** | 80% PI Cov | CQR Cov | Pinball | Sink-Only MAE |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Day/Night (06-18 ICT) | `full_ecmwf` | Air4Thai | 5.908 | **4.345** | **0.8165** | **0.9057** | 72.4% | 85.2% | 1.4201 | 5.908 |