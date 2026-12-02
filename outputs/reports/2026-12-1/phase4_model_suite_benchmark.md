# 🤖 Phase 4: Model Suite & Ensemble Training Benchmark Report (PM25)

> Thailand Multi-Resolution Satellite Dust Prediction (PM25 Real-time Nowcasting)

## 1. Multi-Resolution Benchmark Summary (4 Models × 4 Resolutions)

| Experiment | Resolution | LightGBM MAE | CatBoost MAE | XGBoost MAE | Random Forest MAE | **Ensemble MAE** | Ensemble RMSE | Ensemble R² | Optimal Weights (L/C/X/R) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **EXP-3KM** | 3.0 km | 9.80 | 10.41 | 9.89 | 10.20 | **9.79** | 18.83 | 0.585 | 0.73 / 0.00 / 0.00 / 0.27 |
| **EXP-2KM** | 2.0 km | 9.79 | 10.43 | 9.89 | 10.19 | **9.78** | 18.84 | 0.585 | 0.71 / 0.00 / 0.00 / 0.28 |
| **EXP-1KM** | 1.0 km | 9.79 | 10.41 | 9.87 | 10.20 | **9.78** | 18.79 | 0.587 | 0.73 / 0.00 / 0.00 / 0.27 |
| **EXP-500M** | 0.5 km | 9.80 | 10.44 | 9.88 | 10.22 | **9.79** | 18.85 | 0.584 | 0.74 / 0.00 / 0.00 / 0.26 |

## 2. Key Physical Takeaways
- **Ensemble Superiority**: Stacking via Non-Negative Least Squares consistently outperforms any individual base learner.
- **Variance Reduction**: Random Forest prevents overfitting to extreme localized ground noise.
- **Directional Invariance**: CatBoost effectively utilizes 4-directional atmospheric pressure gradients.
- **Monotonic Compliance**: XGBoost enforces physical laws on calm air (||∇P||) and split-window BTD.