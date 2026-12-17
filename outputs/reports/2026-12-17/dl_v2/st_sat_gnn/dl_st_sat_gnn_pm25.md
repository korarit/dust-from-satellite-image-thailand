# 🛰️ 08. Spatio-Temporal Satellite GNN (ST-SatGNN) Benchmark (PM25)

> Generated: `2026-12-17T12:49:35.926511+00:00`
> Graph: `K=6` nearest satellite grid nodes (`<= 250 km`) x `L=4` causal lags | Loss: `pinball`

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Day/Night Split** | 364,579 | 5.444 | 0.7566 | **6.077** | **0.7127** | 6.000 | 6.160 | 60.28 | 78.73 | 2522.7 |