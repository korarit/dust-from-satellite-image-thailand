# 07. 48h Causal Lag-Enriched GBDT & Hybrid DL + GBDT Meta-Stack

> **สถานะเอกสาร**: Architecture Concept & Engineering Specification (Next-Gen v2 — Implemented in `src/models/lag_gbdt.py`)  
> **เป้าหมาย**: อัปเกรดฝั่ง **Gradient Boosted Decision Trees (`XGBoost` + `LightGBM`)** ให้มองเห็นประวัติสัญญาณดาวเทียมและสภาพอากาศย้อนหลัง 48 ชั่วโมงแบบ **Zero Target Leakage** (ตัด RF/ET ที่ช้าออก) เพื่อเทียบอย่างยุติธรรมกับ Sequence DL และเป็นแกน Tree-Family สำหรับ **Hybrid DL + Lag-GBDT Meta-Stacking**  
> **จำนวนฟีเจอร์**: `pure_satellite` ~195 ฟีเจอร์ (จากฐาน 34) | `full` ~295 ฟีเจอร์ (จากฐาน 45)  
> **สคริปต์รัน**: `scripts/dl/run_07_lag_gbdt.py` | **Script กลาง**: `scripts/benchmark_dl_v2.py --models 07`

---

## 1. แรงจูงใจจากผล Benchmark รอบ 2026-12-01

1. **Tree เก่งกว่า DL เมื่อเทียบกันบน Snapshot เวลาเดียว (`seq_len = 1`)**:
   - บนข้อมูล Tabular แถวเดียว, `Core-4 Trees` (`7.618` MAE) ชนะ `TabM` (`7.857` MAE) ชัดเจน เพราะต้นไม้ตัดสินใจแบ่งขอบเขตแบบคมชัด (sharp threshold splits) เช่น การแยกขอบเมฆ vs หมอกควัน และขอบเขตภูมิประเทศได้ดีเยี่ยม
   - ที่ Core-4 แพ้ `TFT-Lite` (`6.449`) กว่า `1.17 µg/m³` เกิดจากการที่ Core-4 **ไม่มีบริบทประวัติย้อนหลัง 48 ชั่วโมง**
2. **กำจัดคอขวดเวลาเทรนของ Core-4**:
   - ใน Core-4 เดิม, `XGBoost + LightGBM` ครองน้ำหนัก NNLS รวม **79%–93%** แต่ `RandomForest + ExtraTrees` กินเวลาเทรนเกิน **80%** (~2,400 วินาทีต่อรอบ)
   - ใน Pipeline `07` เราจึงใช้ **4 GBDT Base Learners ที่เร็วและหลากหลายด้าน Loss Function** (`XGBoost Tweedie`, `XGBoost L1`, `LightGBM Tweedie`, `LightGBM L1`) เพื่อได้ทั้งความแม่น MAE (`L1`) และความไวต่อฝุ่นสูง (`Tweedie p=1.3`)
3. **ความหลากหลายข้ามตระกูล (Cross-Family Meta-Stacking)**:
   - การนำ `07_lag_gbdt` (Tree-Family) มา Stack ร่วมกับ Sequence DL (`TFT-Lite`, `VSN-TCN-Patch`, `SSM-GRU-VSN`) และ `ST-SatGNN` ช่วยลด correlated error ได้ดีกว่าการ blend โมเดล DL ล้วน

---

## 2. การสกัดฟีเจอร์เชิงเวลาย้อนหลัง 48 ชั่วโมง (Zero-Leakage Causal Feature Engineering)

ใช้ `CausalTimelineIndex` เดียวกับโมเดล DL (`T = 17` slots @ cadence 3 ชม., `obs_t <= t`) โดยสำหรับ OOT 2026 จะดึงเฉพาะประวัติสัญญาณดาวเทียม 48 ชม. ปลายปี 2025 มาต่อหัว (และ blank ค่า `observed_pm25` เป็น `NaN` ทั้งหมด — **Zero Target History**):

### ช่องสัญญาณฟิสิกส์หลักที่นำมาสร้าง Lag (`PRIORITY_LAG_CHANNELS`)
- **Satellite IR & BTDs (13 ช่อง)**: `bt_b13`, `bt_b15`, `btd_15_13`, `btd_13_07`, `btd_13_10`, `btd_13_11`, `b13_mean_3x3`, `b13_std_3x3`, `btd_15_13_mean_3x3`, `btd_15_13_std_3x3`, `btd_15_13_mean_rad3`, `delta_bt13_rate_per_hour`, `delta_btd15_13_rate_per_hour`
- **Weather / Synoptic (เพิ่มในโหมด `full` 6 ช่อง)**: `pressure_mean_surround`, `pressure_grad_mag`, `delta_p_ns`, `delta_p_ew`, `humidity_mean_surround`, `humidity_grad_mag`

### ฟีเจอร์ที่คำนวณต่อช่องสัญญาณ (Vectorized `float32`, Masked NaN-Safe)
| กลุ่มฟีเจอร์ | รายละเอียดสูตร | จำนวนต่อช่อง |
| :--- | :--- | :---: |
| **Point Lags** | ค่าจริงย้อนหลัง `-3h`, `-6h`, `-12h`, `-24h`, `-48h` (`NaN` เมื่อ slot ขาดหาย) | 5 |
| **12h Rolling Stats** | Masked `mean_12h`, `std_12h` (ช่วง 0h ถึง -12h) | 2 |
| **48h Rolling Stats + Anomaly** | Masked `mean_48h`, `std_48h`, `min_48h`, `max_48h`, และ `anom_48h = x(0h) - mean_48h` | 5 |
| **Multi-Horizon Deltas** | `delta_6h = x(0h) - x(-6h)`, `delta_24h = x(0h) - x(-24h)`, `delta_48h = x(0h) - x(-48h)` | 3 |
| **Global Temporal Quality** | `lag_obs_cov_12h`, `lag_obs_cov_48h`, `lag_cloud_frac_12h`, `lag_cloud_frac_48h` | 4 (รวม) |

---

## 3. แผนภาพไปป์ไลน์และ Hybrid Meta-Stacking

```mermaid
flowchart TD
    subgraph CausalFE ["1. Zero-Leakage 48h Causal Feature Builder"]
        Mat["unified_pm25_matrix.parquet (Base 34 / 45 Feats)"]
        TL["CausalTimelineIndex (T=17, 3h cadence, ZERO target history)"]
        FE["Vectorized Lags (-3h..-48h) + 12h/48h Rolling + Deltas + Cloud Frac<br/>-> X_lag (float32, ~195 / ~295 cols)"]
        Mat --> TL --> FE
    end

    subgraph GBDTQuartet ["2. Loss-Diverse GBDT Quartet (GroupKFold cv=3 by station_code)"]
        XT["XGBoost (reg:tweedie, p=1.3)<br/>Strong High-Risk Tail"]
        XL["XGBoost (reg:absoluteerror)<br/>Direct MAE Optimization"]
        LT["LightGBM (tweedie, p=1.3)<br/>Fast Leaf-wise Tail"]
        LL["LightGBM (regression_l1)<br/>Direct MAE Optimization"]
        Simp["OOF Regularized MAE Simplex Blend (reg=0.05)<br/>-> oof_preds.parquet & oot_preds.parquet"]
        FE --> XT --> Simp
        FE --> XL --> Simp
        FE --> LT --> Simp
        FE --> LL --> Simp
    end

    subgraph HybridStack ["3. Cross-Family Hybrid Meta-Stack (scripts/benchmark_dl_v2.py)"]
        DL["Sequence & ST-GNN DL OOF/OOT Predictions<br/>(TFT-Lite, IR-Net, VSN-TCN-Patch, SSM-GRU, ST-SatGNN)"]
        Meta["Hybrid DL + Lag-GBDT Meta-Stack<br/>(Regularized MAE Simplex & NNLS fit strictly on OOF)"]
        Simp --> Meta
        DL --> Meta
    end
```

---

## 4. ไฮเปอร์พารามิเตอร์และการจัดการหน่วยความจำ (Colab RAM-Safe)

- **XGBoost (`hist`)**: `n_estimators=1200`, `lr=0.03`, `max_depth=7`, `min_child_weight=20`, `subsample=0.8`, `colsample_bytree=0.7`, `reg_alpha=1.0`, `reg_lambda=5.0`, `early_stopping_rounds=60` (รองรับ `--use-gpu` บน CUDA)
- **LightGBM**: `n_estimators=1200`, `lr=0.03`, `num_leaves=63`, `min_child_samples=40`, `subsample=0.8`, `colsample_bytree=0.7`, `reg_alpha=1.0`, `reg_lambda=5.0`, `early_stopping(60)`
- **Colab RAM Optimization (Commit `819b196`)**:
  - ตรวจสอบ `joblib` checkpoint resume ของทั้ง 4 learners **ก่อน**สร้างเมทริกซ์ `X_tr`/`X_te` (ประหยัด ~560 MB เมื่อรันซ้ำแบบ resume)
  - ปล่อย `X_tr`, `X_te`, `train_tl`, `oot_pack`, และ estimator ของแต่ละ fold ทันทีพร้อม `gc.collect()` (และ `torch.cuda.empty_cache()` เมื่อใช้ GPU)

---

## 5. เอกสารอ้างอิง (Verified References)
1. **XGBoost**: Chen, T., & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System*. KDD 2016. arXiv:1603.02754.
2. **LightGBM**: Ke, G., et al. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS 2017.
3. **Tabular + Deep Ensembling**: McElfresh, D., et al. (2023). *When Do Neural Nets Outperform Boosted Trees on Tabular Data?* NeurIPS 2023 Datasets & Benchmarks. arXiv:2305.02997.
