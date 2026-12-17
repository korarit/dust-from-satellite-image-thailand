# 🌲 07. 48h Causal Lag-Enriched GBDT Benchmark (PM25)

> Generated: `2026-12-17T12:05:11.977474+00:00`
> Lookback: `seq_len=17` (`3.0h` cadence, ZERO target history)

| Feature Set | Provider | Regime | Features | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Day/Night Split** | 495 | 5.448 | 0.7558 | **6.109** | **0.7062** | 6.086 | 6.133 | 60.56 | 81.12 | 2488.1 |