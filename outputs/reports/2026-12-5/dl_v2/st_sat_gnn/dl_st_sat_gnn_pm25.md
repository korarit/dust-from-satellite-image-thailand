# 🛰️ 08. Spatio-Temporal Satellite GNN (ST-SatGNN) Benchmark (PM25)

> Generated: `2026-12-06T04:21:56.686723+00:00`
> Graph: `K=6` nearest satellite grid nodes (`<= 250 km`) x `L=4` causal lags | Loss: `pinball`

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 354,019 | 5.769 | 0.7253 | **6.388** | **0.6568** | 6.336 | 6.444 | 60.16 | 70.74 | 6209.2 |
| `pure_satellite` | Air4Thai | **Day/Night Split** | 354,019 | 5.818 | 0.7202 | **6.355** | **0.6630** | 6.326 | 6.386 | 60.23 | 70.59 | 6360.1 |
| `full` | Air4Thai | **Single 24h** | 359,299 | 5.430 | 0.7464 | **6.505** | **0.6633** | 6.422 | 6.594 | 58.61 | 77.32 | 5348.3 |
| `full` | Air4Thai | **Day/Night Split** | 359,299 | 5.629 | 0.7351 | **6.619** | **0.6578** | 6.484 | 6.765 | 58.25 | 77.52 | 6131.3 |