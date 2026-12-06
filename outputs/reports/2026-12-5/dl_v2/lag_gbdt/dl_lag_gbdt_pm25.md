# 🌲 07. 48h Causal Lag-Enriched GBDT Benchmark (PM25)

> Generated: `2026-12-06T03:33:43.565977+00:00`
> Lookback: `seq_len=17` (`3.0h` cadence, ZERO target history)

| Feature Set | Provider | Regime | Features | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pure_satellite` | Air4Thai | **Single 24h** | 233 | 6.633 | 0.6346 | **6.627** | **0.6409** | 6.591 | 6.665 | 57.20 | 62.84 | 2890.1 |
| `pure_satellite` | Air4Thai | **Day/Night Split** | 233 | 6.493 | 0.6377 | **6.603** | **0.6403** | 6.530 | 6.681 | 57.51 | 63.49 | 1141.5 |
| `full` | Air4Thai | **Single 24h** | 334 | 5.981 | 0.6918 | **6.544** | **0.6410** | 6.501 | 6.589 | 57.96 | 74.29 | 1236.0 |
| `full` | Air4Thai | **Day/Night Split** | 334 | 5.807 | 0.7025 | **6.575** | **0.6403** | 6.463 | 6.696 | 57.64 | 75.31 | 1563.9 |