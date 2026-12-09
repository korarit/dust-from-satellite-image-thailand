# 🛰️ 08. Spatio-Temporal Satellite GNN (ST-SatGNN) Benchmark (PM25)

> Generated: `2026-12-09T13:52:28.044743+00:00`
> Graph: `K=6` nearest satellite grid nodes (`<= 250 km`) x `L=4` causal lags | Loss: `pinball`

| Feature Set | Provider | Regime | Params | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Single 24h** | 364,099 | 5.453 | 0.7464 | **5.918** | **0.7070** | 5.862 | 5.979 | 61.71 | 73.94 | 4707.7 |
| `full_ecmwf` | Air4Thai | **Day/Night Split** | 364,099 | 5.415 | 0.7554 | **5.953** | **0.7067** | 5.891 | 6.018 | 60.99 | 72.29 | 7279.4 |