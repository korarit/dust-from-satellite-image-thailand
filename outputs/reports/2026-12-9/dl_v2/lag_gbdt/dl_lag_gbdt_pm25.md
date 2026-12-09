# 🌲 07. 48h Causal Lag-Enriched GBDT Benchmark (PM25)

> Generated: `2026-12-09T13:09:48.758016+00:00`
> Lookback: `seq_len=17` (`3.0h` cadence, ZERO target history)

| Feature Set | Provider | Regime | Features | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Single 24h** | 479 | 5.665 | 0.7212 | **5.975** | **0.6714** | 5.921 | 6.032 | 61.54 | 72.47 | 1907.8 |
| `full_ecmwf` | Air4Thai | **Day/Night Split** | 479 | 5.510 | 0.7296 | **5.958** | **0.6729** | 5.857 | 6.066 | 61.64 | 72.44 | 2372.0 |