# 🛰️ 08. Spatio-Temporal Satellite GNN (ST-SatGNN) Benchmark (PM25)

> Generated: `2026-12-16T12:43:02.710401+00:00`
> Graph: `K=6` nearest satellite grid nodes (`<= 250 km`) x `L=4` causal lags | Loss: `pinball`

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Day/Night Split** | 365,539 | 5.427 | 0.7634 | **6.165** | **0.7050** | 6.095 | 6.241 | 61.12 | 80.22 | 2260.3 |