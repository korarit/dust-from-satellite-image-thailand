# 04. TFT-Lite (Lightweight Temporal Fusion Transformer: Static Terrain + Dynamic IR)

> **สถานะเอกสาร**: Architecture Concept & Engineering Specification  
> **เป้าหมาย**: สถาปัตยกรรมที่แยก **Static Covariates (ภูมิประเทศ DEM 30m)** ออกจาก **Dynamic Observed Exogenous (ดาวเทียม Himawari-9 IR 24–48 ชม.)** อย่างเป็นระบบ พร้อม **Dynamic Variable Selection (VSN)** และ **ช่วงความเชื่อมั่น Quantile (P10 / P50 / P90)** โดยใช้ไฟล์ `unified_pm25_matrix.parquet` เดิม 100%  
> **งบประมาณพารามิเตอร์**: **~410k – 850k parameters** (~1.6 – 3.4 MB fp32)  
> **เวลาฝึกสอนโดยประมาณ (Colab T4 GPU)**: **~4 – 8 นาที** (Air4Thai ~311k แถว, 3-Fold GroupKFold)

---

## 1. แรงจูงใจทางวิทยาศาสตร์ (Why TFT Matches Satellite PM2.5 Structure)

ข้อมูลของโปรเจกต์นี้มีโครงสร้างทางกายภาพ 2 ระดับที่ต่างกันชัดเจน:
1. **Static Covariates ($S = 8$)**: คุณสมบัติคงที่ของพิกัด (`elevation_m`, `tpi_index`, `slope_deg`, `aspect_sin/cos`, `elevation_std`, `relief_m`, `dist_coast_km`) ซึ่งกำหนด *บริบททางธรณีสัณฐาน* (หุบเขากักฝุ่น vs ที่ราบ vs ชายฝั่งลมทะเล)
2. **Past Observed Dynamic Exogenous ($D = 26$, ย้อนหลัง 24–48 ชม.)**: รังสีอินฟราเรดดาวเทียม Himawari-9 ที่เปลี่ยนตลอดเวลา พร้อมความไม่แน่นอนจากเมฆและการเปลี่ยนผ่านกลางวัน–กลางคืน

**Temporal Fusion Transformer (TFT — Lim, Arık, Loeff, & Pfister, *International Journal of Forecasting* 2021)** เป็นสถาปัตยกรรมที่ถูกออกแบบมาเพื่อโครงสร้าง **"Static + Dynamic Exogenous"** นี้โดยตรง โดยมีกลไกเด่น 4 อย่างที่เหมาะกับโจทย์ฝุ่น PM2.5 มาก:
- **Variable Selection Network (VSN)**: คัดกรองและถ่วงน้ำหนักฟีเจอร์แบบ Dynamic *รายตัวอย่างและรายชั่วโมง* — เช่น เมื่อเกิดเมฆบัง VSN จะกดน้ำหนักช่อง `bt_b13` ลงอัตโนมัติ หรือช่วงกลางคืน VSN จะดันน้ำหนัก `btd_13_07` กับ `delta_bt13_rate_per_hour` ขึ้นเอง
- **Static Covariate Encoders (`c_s, c_h, c_c, c_e`)**: ส่งบริบทภูมิประเทศเข้าไปกำหนดทั้งการคัดเลือกฟีเจอร์, สถานะเริ่มต้นของ LSTM, และการขยายสัญญาณ (Static Enrichment)
- **Interpretable Multi-Head Self-Attention**: แชร์ Value matrix $W_V$ ข้ามทุก head ทำให้ค่าเฉลี่ยของ attention weights มีความหมายทางกายภาพโดยตรงว่าชั่วโมงย้อนหลังไหนส่งผลต่อ PM2.5 ณ เวลา $t$
- **Multi-Quantile Output (`P10, P50, P90`)**: นอกจากทายค่ากลาง (`P50`) เพื่อลด MAE ตรงๆ แล้ว ยังได้ **ช่วงความไม่แน่นอน (Prediction Interval)** สำหรับงานเตือนภัยสุขภาพ (เช่น แจ้งเตือนเมื่อ `P90 > 75 µg/m³` สีแดง)

---

## 2. สัญญาข้อมูลเข้าและกฎป้องกัน Data Leakage (Input Contract)

ใช้ไฟล์ `unified_pm25_matrix.parquet` เดิม (ตัดเฉพาะส่วน **Encoder-only Nowcasting** ของ TFT โดยไม่ต้องมี Decoder อนาคต):

| บทบาทใน TFT-Lite | คอลัมน์จาก `src/features/feature_matrix_builder.py` | รูปทรง Tensor |
| :--- | :--- | :---: |
| **Static Covariates** ($X_{\text{stat}}$) | `TOPO_SOLAR_COLUMNS` (8): `elevation_m`, `tpi_index`, `slope_deg`, `aspect_sin`, `aspect_cos`, `elevation_std`, `relief_m`, `dist_coast_km` | `(B, 8)` |
| **Dynamic Exogenous Sequence** ($X_{\text{dyn}}$) | `SAT_BT_COLUMNS` (5) + `SAT_BTD_COLUMNS` (4) + `SAT_TEXTURE_COLUMNS` (12) + `SAT_TEMPORAL_COLUMNS` (2) + `AUXILIARY_FEATURE_COLUMNS` (3) = **26 ฟีเจอร์** *(+ `obs_present_mask`)* | `(B, T=13 or 17, 27)` *(36–48 ชม. @ cadence 3h)* |

### กฎเหล็ก Zero-Leakage
1. **No Target Autoregression**: ไม่ป้อน `observed_pm25` ย้อนหลังเข้า Encoder (ใช้เฉพาะ Satellite IR + Static DEM เพื่อให้ทำนายพื้นที่ไร้สถานีและกลางทะเลได้)
2. **No Known-Future Calendar Features**: ไม่ใส่ `hour/month/SZA` เข้าตัวโมเดล ตามข้อกำหนด Clean 45/34 Schema (หากต้องการแยกกลางวัน–กลางคืน ให้รันผ่าน `DayNightDustPredictor` แยก 2 โมเดลแทน)
3. **Train-Fold Only Scaling**: Fit `RobustScaler` / `StandardScaler` เฉพาะ training fold ของ `GroupKFold(n_splits=3)` ตาม `station_code`

---

## 3. แผนภาพสถาปัตยกรรม (System Architecture)

```mermaid
flowchart TD
    subgraph StaticPath ["1. Static Covariate Processing (DEM 30m)"]
        Xstat["X_stat: (B, 8) Static Terrain"]
        SVSN["Static Variable Selection Network (VSN)<br/>8 GRNs + Softmax Variable Weights w_stat -> (B, d=64)"]
        CS["c_s: Context for Dynamic VSN"]
        CHC["c_h, c_c: Initial LSTM Hidden & Cell States"]
        CE["c_e: Context for Static Enrichment"]
        Xstat --> SVSN
        SVSN --> CS
        SVSN --> CHC
        SVSN --> CE
    end

    subgraph DynamicPath ["2. Dynamic Satellite IR Sequence (36-48h Causal)"]
        Xdyn["X_dyn: (B, T=17, 27) Satellite IR + obs_mask"]
        DVSN["Dynamic Variable Selection Network (VSN)<br/>Per-Step Feature Weights w_dyn(t) conditioned on c_s -> (B, T, d=64)"]
        LSTM["1-Layer Causal LSTM Encoder<br/>Initialized with (c_h, c_c) + Gated Skip (GLU + LayerNorm)"]
        Enrich["Static Enrichment GRN<br/>Fuse LSTM output with c_e -> (B, T, d=64)"]
        Xdyn --> DVSN
        CS --> DVSN
        DVSN --> LSTM
        CHC --> LSTM
        LSTM --> Enrich
        CE --> Enrich
    end

    subgraph AttentionHead ["3. Interpretable Temporal Attention & Output Head"]
        IMHA["Interpretable Multi-Head Self-Attention (4 heads, shared W_V)<br/>Masked by obs_present_mask -> Query at last step t"]
        PostGRN["Post-Attention GLU + LayerNorm + Position-wise GRN (d=64)"]
        Out["Output Head (Softplus >= 0)<br/>Mode A: Quantiles [P10, P50, P90] (Pinball Loss)<br/>Mode B: Point Prediction (Tweedie Loss p=1.3)"]
        Enrich --> IMHA --> PostGRN --> Out
    end
```

---

## 4. สูตรคณิตศาสตร์ขององค์ประกอบหลัก (Mathematical Formulation)

### 4.1 Gated Residual Network (GRN — หน่วยสร้างหลักของ TFT)
รับอินพุตหลัก $a \in \mathbb{R}^{d}$ และบริบทเสริม $c \in \mathbb{R}^{d}$ (optional):
$$\eta_2 = \text{ELU}\!\left(W_{2} a + W_{3} c + b_2\right), \qquad \eta_1 = W_1 \eta_2 + b_1$$
$$\text{GLU}(\eta_1) = \sigma(W_4 \eta_1 + b_4) \odot (W_5 \eta_1 + b_5)$$
$$\text{GRN}(a, c) = \text{LayerNorm}\!\big(a + \text{GLU}(\text{Dropout}(\eta_1))\big)$$
*(ถ้าความสัมพันธ์ไม่จำเป็นต้องใช้ความไม่เชิงเส้น Gate $\sigma(\cdot)$ จะปิดลงใกล้ 0 แล้วปล่อย skip connection $a$ ผ่านไปตรงๆ เพื่อป้องกัน overfit)*

### 4.2 Variable Selection Network (VSN)
ณ เวลา $t$ สำหรับฟีเจอร์ไดนามิก $j \in \{1, \dots, m_x\}$ ที่ผ่านตัวฉายย่อย $\xi_{t}^{(j)} \in \mathbb{R}^{d}$:
$$v_t = \text{softmax}\!\Big(\text{GRN}_{v}\big(\Xi_t, c_s\big)\Big) \in \Delta^{m_x}, \qquad \tilde{\xi}_t = \sum_{j=1}^{m_x} v_{t,j} \, \text{GRN}_j\!\left(\xi_t^{(j)}\right)$$
- เวกเตอร์ $v_t$ รวมกันได้ `1.0` ทุกชั่วโมง → เป็น **Dynamic Feature Importance** ที่อ่านได้จริงรายชั่วโมง (เช่น ชั่วโมงเมฆหนา vs ชั่วโมงฟ้าใส)

### 4.3 Interpretable Multi-Head Self-Attention (Shared Value Matrix)
ต่างจาก Multi-Head Attention ทั่วไปที่แยก $W_V^{(h)}$ ตาม head, TFT แชร์ $W_V$ เดียวกันเพื่อให้ค่าเฉลี่ย attention $\bar{A}$ ตีความได้โดยตรง:
$$\bar{A} = \frac{1}{H} \sum_{h=1}^{H} \text{softmax}\!\left(\frac{(Q W_Q^{(h)})(K W_K^{(h)})^\top}{\sqrt{d_{\text{attn}}}}\right), \qquad \tilde{H} = \bar{A} (V W_V) W_H$$
*(ใช้เฉพาะแถวสุดท้าย $t$ เป็น Query เพื่อให้ประมวลผล $O(T)$ แทน $O(T^2)$ และ mask ช่องเวลาที่ไม่มีข้อมูลด้วย $-\infty$)*

### 4.4 Loss Function: Multi-Quantile Pinball Loss หรือ Tweedie Loss
- **Mode A — Quantile Pinball Loss** สำหรับ $\mathcal{Q} = \{0.10, 0.50, 0.90\}$:
  $$\mathcal{L}_q(y, \hat{y}_q) = \max\!\big(q(y - \hat{y}_q),\; (q - 1)(y - \hat{y}_q)\big), \qquad \mathcal{L}_{\text{TFT}} = \frac{1}{|\mathcal{Q}|} \sum_{q \in \mathcal{Q}} \mathcal{L}_q(y, \hat{y}_q)$$
  *(สังเกตว่า $\mathcal{L}_{0.50}(y, \hat{y}_{0.50}) = 0.5 \cdot |y - \hat{y}_{0.50}|$ คือการ optimize **MAE โดยตรง!** ขณะที่ $\hat{y}_{0.10}, \hat{y}_{0.90}$ ให้กรอบความไม่แน่นอน 80% prediction interval)*
- **Mode B — Tweedie Loss ($p = 1.3$)**: หากต้องการเทียบตรงกับ XGBoost / LightGBM โดยเน้น point prediction เพียงอย่างเดียว

---

## 5. งบประมาณพารามิเตอร์แบบละเอียด (Parameter Budget Breakdown)

คำนวณสำหรับ **`Pure Satellite` ($S = 8$ static, $D = 27$ dynamic, $T = 17$)** โดยปรับ bottleneck ใน VSN (`d_vsn`) เพื่อคุมขนาดให้อยู่ในกรอบ `200k – 1M`:

| ชั้น (Layer / Module) | สเปก Compact (`d=64, d_vsn=32`) | สเปก Standard (`d=96, d_vsn=48`) |
| :--- | :---: | :---: |
| Static VSN (`8` per-var embeddings + Weight GRN + `8` tiny GRNs) | ~95,000 | ~195,000 |
| 4 × Static Context GRNs (`c_s, c_h, c_c, c_e`) | ~68,000 | ~150,000 |
| Dynamic VSN (`27` vars, shared lightweight GRN + Weight GRN) | ~125,000 | ~270,000 |
| 1-Layer LSTM (`d → d`) + Gated Skip GLU + LayerNorm | ~42,000 | ~94,000 |
| Static Enrichment GRN (`2d → d`) | ~26,000 | ~58,000 |
| Interpretable 4-Head Attention (shared $W_V$) + Post-Attn GRN + Head | ~56,000 | ~120,000 |
| **รวมทั้งหมด (Total)** | **~412,000 (~412k)** | **~887,000 (~887k)** |
| **ขนาดไฟล์ Checkpoint (fp32 / fp16)** | **1.65 MB / 0.82 MB** | **3.55 MB / 1.77 MB** |

*(หมายเหตุ: ถ้าใช้ GRN แยกอิสระ 27 ตัวขนาดเต็ม `d=64` ใน Dynamic VSN จะกิน ~500k เฉพาะชั้นเดียว ดังนั้นใน TFT-Lite เราใช้ **Shared Parameterized Feature GRN + per-feature embedding** หรือ `d_vsn = 32` เพื่อคุมงบทั้งหมดที่ **~412k params** โดยไม่เสีย Dynamic VSN weights!)*

---

## 6. สูตรการฝึกสอนบน Google Colab T4 (Training Recipe)

- **Optimizer**: `AdamW(lr=1e-3, weight_decay=1e-2)` + `CosineAnnealingLR` (warmup 3 epochs)
- **Gradient Clipping**: **สำคัญมากสำหรับ LSTM + GLU** — ใช้ `clip_grad_norm_(params, max_norm=0.5)`
- **Batch Size**: `256` หรือ `512` (กิน VRAM ~2.5–4 GB บน T4)
- **Dropout**: `0.15` ภายในทุก GRN และหลัง Attention
- **Early Stopping**: `patience=8` บน GroupKFold Validation MAE (ใช้ `P50` ใน Mode A)

---

## 7. ความสามารถในการตีความและการผสานเข้า Ensemble

จุดขายระดับ Paper ของ TFT-Lite ที่เหนือกว่าอีก 3 สถาปัตยกรรมคือ **Built-in 3-Level Explainability**:
1. **Global & Dynamic Variable Selection Weights ($v_t$)**: รายงานอันดับฟีเจอร์ได้ทั้งภาพรวมและแยกตามเหตุการณ์ (เช่น วันเผาชีวมวลภาคเหนือ vs วันฝนตกภาคใต้ vs กลางวัน vs กลางคืน)
2. **Temporal Horizon Attention ($\bar{A}_{t, \tau}$)**: แสดงกราฟว่าฝุ่น PM2.5 ชั่วโมงนี้ขึ้นกับภาพดาวเทียมย้อนหลัง 0h, 3h, 6h, 12h, 24h, 48h มากน้อยแค่ไหน
3. **Uncertainty-Aware AQI Warning (`P10, P50, P90`)**: ใช้ `P50` ร่วม stack ใน `DustStackingEnsemble` และใช้ความกว้าง `P90 - P10` เป็นตัวชี้วัดความมั่นใจบนแผนที่ Nowcast (`nowcast_pm25_2km.html`)

---

## 8. ความเสี่ยงและรายการทดสอบ Ablation ที่ควรทำ

| ความเสี่ยง | แนวทางตรวจสอบ / Ablation |
| :--- | :--- |
| Quantile Crossing (`P10 > P50` หรือ `P50 > P90`) | ใช้ non-crossing parameterization: $\hat{y}_{0.10} = \text{SP}(u_0),\; \hat{y}_{0.50} = \hat{y}_{0.10} + \text{SP}(u_1),\; \hat{y}_{0.90} = \hat{y}_{0.50} + \text{SP}(u_2)$ |
| โครงสร้าง GRN หลายชั้นอาจ overfit บนสถานีเดิม | คุม `d = 64` ก่อน และตรวจ `(OOT - OOF)` gap บน GroupKFold อย่างเข้มงวด |
| Pinball Loss vs Tweedie Loss | เทียบ `Pinball (P10/P50/P90)` กับ `Tweedie (p=1.3)` บน OOT MAE, RMSE และ High-Risk Recall (> 37.5 / 75 µg/m³) |

---

## 9. เอกสารอ้างอิง (Verified References)

1. **Temporal Fusion Transformer (Main Paper)**: Lim, B., Arık, S. Ö., Loeff, N., & Pfister, T. (2021). *Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting*. International Journal of Forecasting, 37(4), 1748–1764.  
   - Journal DOI: https://doi.org/10.1016/j.ijforecast.2021.03.012  
   - Preprint (arXiv:1912.09363): https://arxiv.org/abs/1912.09363
2. **Gated Linear Units (GLU — ใช้ภายใน GRN)**: Dauphin, Y. N., Fan, A., Auli, M., & Grangier, D. (2017). *Language Modeling with Gated Convolutional Networks*. ICML 2017. arXiv:1612.08083.  
   - Paper: https://arxiv.org/abs/1612.08083
3. **Transformer Multi-Head Attention**: Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention Is All You Need*. NeurIPS 2017. arXiv:1706.03762.  
   - Paper: https://arxiv.org/abs/1706.03762
4. **Multi-Horizon Quantile Forecasting (Pinball Loss)**: Wen, R., Torkkola, K., Narayanaswamy, B., & Madeka, D. (2017). *A Multi-Horizon Quantile Recurrent Forecaster*. NeurIPS Time Series Workshop 2017. arXiv:1711.11053.  
   - Paper: https://arxiv.org/abs/1711.11053
