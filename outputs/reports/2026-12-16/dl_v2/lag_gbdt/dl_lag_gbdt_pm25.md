# 🌲 07. 48h Causal Lag-Enriched GBDT Benchmark (PM25)

> Generated: `2026-12-16T12:40:26.030380+00:00`
> Lookback: `seq_len=17` (`3.0h` cadence, ZERO target history)

| Feature Set | Provider | Regime | Features | OOF MAE | OOF R² | **OOT All MAE** | **OOT All R²** | OOT Day MAE | OOT Night MAE | AQI Acc (%) | High-Risk Recall (%) | Fit (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `full_ecmwf` | Air4Thai | **Day/Night Split** | 527 | 5.406 | 0.7648 | **6.330** | **0.7093** | 6.269 | 6.396 | 59.68 | 83.28 | 2596.2 |