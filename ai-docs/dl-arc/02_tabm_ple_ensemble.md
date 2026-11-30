# 02. TabM (Parameter-Efficient BatchEnsemble MLP + Piecewise-Linear Embeddings)

> **สถานะเอกสาร**: Architecture Concept & Engineering Specification  
> **เป้าหมาย**: โมเดล Tabular Deep Learning ระดับ SOTA ที่ **Drop-in แทนหรือเสริม Core-4 ได้ทันทีบนตารางเดิม (Single-Row 34 / 45 ฟีเจอร์)** ไม่ต้องจัด Sequence Window และเป็นตัวแทน Neural Network ที่ให้ Smooth Non-Tree Diversity สูงสุดในการทำ Stacking Ensemble  
> **งบประมาณพารามิเตอร์**: **~300k – 580k parameters** (~1.2 – 2.3 MB fp32)  
> **เวลาฝึกสอนโดยประมาณ (Colab T4 GPU)**: **~1 – 2.5 นาที** (Air4Thai ~311k แถว, 3-Fold GroupKFold)

---

## 1. แรงจูงใจทางวิทยาศาสตร์ (Why TabM Beats Classical Tabular MLPs)

จากงานวิจัยของ Grinsztajn et al. (NeurIPS 2022) พบว่า Neural Network แบบดั้งเดิม (Vanilla MLP / ResNet) มักแพ้ GBDT (`XGBoost`, `LightGBM`) บนข้อมูลตารางขนาดกลาง–ใหญ่ด้วย 3 สาเหตุหลัก:
1. **Rotation Invariance & Over-Smoothness**: MLP ธรรมดาสร้างฟังก์ชันเรียบเกินไป จับจุดตัดฉับพลันทางฟิสิกส์ (เช่น ขอบเมฆ `BT13 < 220 K`, การแยกชายฝั่ง `dist_coast_km < 15 km`) ได้ไม่คมเท่าการแบ่งแกน (axis-aligned splits) ของ Tree
2. **High Variance จากเซนเซอร์ภาคพื้นดิน**: ข้อมูล PM2.5 จากสถานีมี noise และ outlier สูง โมเดล NN เดี่ยวๆ มี variance สูงเมื่อเจอสถานีใหม่ใน GroupKFold (นี่คือเหตุผลที่ `NystroemRidge` และ `EBM` ได้น้ำหนัก `0.0000` ในรอบ 2026-10-24)
3. **ต้นทุนของ Deep Ensemble**: การเทรน MLP อิสระ 16–32 ตัวเพื่อลด variance กินเวลาและหน่วยความจำมากเกินไป

**TabM (Gorishniy, Kotelnikov, & Babenko — ICLR 2025)** แก้ทั้ง 3 ปัญหาพร้อมกัน:
- ใช้ **Piecewise-Linear Embeddings (PLE)** หรือ **Periodic Embeddings (PLR)** เปลี่ยนตัวเลขต่อเนื่องให้จับ threshold แหลมๆ ได้เทียบเท่า Decision Tree
- ใช้ **BatchEnsemble ($k = 16\text{–}32$ submodels)** แชร์ weight เมทริกซ์หลักร่วมกัน แต่มี rank-1 scaling vectors แยกเฉพาะของแต่ละ submodel → ได้ประสิทธิภาพเทียบเท่า **Deep Ensemble 32 โมเดลใน 1 Backbone เบาๆ** และรันทำนายพร้อมกันทุก submodel ใน 1 forward pass บน GPU

---

## 2. สัญญาข้อมูลเข้าและกฎป้องกัน Data Leakage (Input Contract)

**จุดเด่นที่สุดของ TabM คือใช้ตาราง 2D เดิมเป๊ะ 100% — ไม่ต้องสร้าง Window หรือโหลดข้อมูลเพิ่ม**:

| โหมด | คอลัมน์จาก `src/features/feature_matrix_builder.py` | รูปทรง Tensor |
| :--- | :--- | :---: |
| **Pure Satellite** | `NO_WEATHER_FEATURE_COLUMNS` (34 ฟีเจอร์ = 5 BT + 4 BTD + 12 Texture + 2 Rates + 8 Topo + 3 Flags) | `(B, 34)` |
| **Full Multimodal** | `FULL_MULTIMODAL_COLUMNS` (45 ฟีเจอร์ = Pure Satellite + 8 Pressure + 3 Humidity) | `(B, 45)` |

### กฎเหล็ก Zero-Leakage & Preprocessing
1. **Quantile Binning สำหรับ PLE ต้อง Fit เฉพาะ Training Fold**: คำนวณ bin edges (เช่น 24–32 quantile bins ต่อฟีเจอร์) บน `X_train` ของแต่ละ fold ใน `GroupKFold(n_splits=3)` เท่านั้น (ห้ามใช้สถิติจาก validation หรือ OOT 2026)
2. **Binary Quality Flags**: คอลัมน์ 0/1 (`temporal_delta_valid`, `imputed_flag`, `cloud_occluded_flag`) ส่งตรงเข้า input vector โดยไม่ต้องผ่าน quantile binning
3. **เข้ากันได้ 100% กับ `DayNightDustPredictor`**: สามารถเทรนแยก Day (`06:00–17:59 ICT`) / Night (`18:00–05:59 ICT`) และรันผ่าน `scripts/benchmark_day_night.py` ได้ทันทีโดยเพิ่ม `tabm` เป็น `BaseDustModel`

---

## 3. แผนภาพสถาปัตยกรรม (System Architecture)

```mermaid
flowchart TD
    X["Input Tabular Features: (B, F=34 or 45)<br/>Clean Physical Schema (Zero Time/Coord Leak)"]
    Split{"Split Continuous vs Binary"}
    Cont["Continuous Features (31 or 42 cols)"]
    Bin["Binary Flags (3 cols)"]
    PLE["Piecewise-Linear Encoding (PLE) + Linear<br/>31 -> 31 x 16 = 496 dims"]
    Cat["Concatenate -> x_emb: (B, 499)"]
    Expand["Broadcast to k=32 Parallel Submodels<br/>Tensor shape: (B, k=32, 499)"]

    subgraph BatchEnsembleBackbone ["TabM Parameter-Efficient Backbone (Shared W + Rank-1 Adapters)"]
        BE1["BatchEnsemble Block 1<br/>Linear(499 -> 384) * R1_k * S1_k + LayerNorm + ReLU/SiLU + Dropout"]
        BE2["BatchEnsemble Block 2<br/>Linear(384 -> 384) * R2_k * S2_k + LayerNorm + ReLU/SiLU + Dropout"]
        BE3["BatchEnsemble Block 3<br/>Linear(384 -> 256) * R3_k * S3_k + LayerNorm + ReLU/SiLU + Dropout"]
        BE1 --> BE2 --> BE3
    end

    Heads["k=32 Independent Linear Heads<br/>(B, 32, 256) -> (B, 32, 1) + Softplus"]
    Loss["Training: Mean of k Individual Tweedie Losses<br/>(1/k) * sum_i L_Tweedie(y, y_hat_i)"]
    Infer["Inference: Ensemble Mean Prediction<br/>y_hat = (1/k) * sum_i y_hat_i  (+ std_i = Epistemic Uncertainty!)"]

    X --> Split
    Split --> Cont --> PLE --> Cat
    Split --> Bin --> Cat
    Cat --> Expand --> BE1
    BE3 --> Heads
    Heads --> Loss
    Heads --> Infer
```

---

## 4. สูตรคณิตศาสตร์ขององค์ประกอบหลัก (Mathematical Formulation)

### 4.1 Piecewise-Linear Encoding (PLE — Gorishniy et al., NeurIPS 2022)
สำหรับฟีเจอร์ตัวเลขต่อเนื่อง $x$ ที่แบ่งช่วง quantile bins เป็น $b_0 < b_1 < \dots < b_T$ (เช่น $T = 24$ bins) ค่าการเข้ารหัสในช่องที่ $t \in \{1, \dots, T\}$ คือ:
$$\text{PLE}_t(x) = \begin{cases} 0 & \text{if } x < b_{t-1} \\ 1 & \text{if } x \ge b_t \\ \dfrac{x - b_{t-1}}{b_t - b_{t-1}} & \text{if } b_{t-1} \le x < b_t \end{cases}$$
จากนั้นฉายด้วย Linear layer เฉพาะแต่ละฟีเจอร์ $e_j = \text{SiLU}(W_j \, \text{PLE}(x_j) + \beta_j) \in \mathbb{R}^{d_e}$ ซึ่งสร้างฟังก์ชันต่อเนื่องแบบชิ้นส่วนที่จับรอยหักของฟิสิกส์ฝุ่นได้คมมาก

### 4.2 TabM BatchEnsemble Layer (`TabM-mini` / `TabM`, ICLR 2025)
ในชั้นที่ $\ell$ ที่มี weight แชร์ $W^{(\ell)} \in \mathbb{R}^{d_{\text{out}} \times d_{\text{in}}}$ และเมมเบอร์ $i \in \{1, \dots, k\}$:
$$h_i^{(\ell)} = \phi\!\Big(\text{Norm}\!\big(\big((h_i^{(\ell-1)} \odot r_i^{(\ell)}) \, (W^{(\ell)})^\top\big) \odot s_i^{(\ell)} + b_i^{(\ell)}\big)\Big)$$
- $r_i^{(\ell)} \in \mathbb{R}^{d_{\text{in}}}$ และ $s_i^{(\ell)} \in \mathbb{R}^{d_{\text{out}}}$ เป็น **rank-1 adapter vectors** เฉพาะของ submodel ที่ $i$
- **ข้อค้นพบสำคัญจาก Paper TabM (ICLR 2025)**:
  - **Initialization (`tabm_init`)**: ตั้งค่า $r_i^{(1)} \sim \mathcal{N}(1, 1)$ ในชั้นแรก แต่ตั้ง $r_i^{(\ell)} = \mathbf{1}, s_i^{(\ell)} = \mathbf{1}$ ในชั้นลึก ($\ell \ge 2$) ช่วยให้เทรนเสถียรกว่า Random Sign (`±1`) แบบ BatchEnsemble ดั้งเดิมมาก
  - **`TabM-mini` Variant**: ใช้ adapter เฉพาะ input vector $r_i^{(1)}$ ที่ชั้นแรก + independent bias + independent output heads ก็เพียงพอและลดพารามิเตอร์ลงอีก!

### 4.3 Independent Submodel Loss (หัวใจที่ทำให้ Ensemble หลากหลาย)
**ห้าม**คำนวณ loss จากค่าเฉลี่ย $\bar{\hat{y}}$ (เพราะจะเกิด gradient co-adaptation ทำให้ submodel เหมือนกันหมด) ให้คำนวณ **ค่าเฉลี่ยของ loss ราย submodel**:
$$\mathcal{L}_{\text{TabM}} = \frac{1}{k} \sum_{i=1}^{k} \mathcal{L}_{\text{Tweedie}}\!\left(y, \hat{y}_i; p=1.3\right)$$
ตอน Inference:
$$\hat{y}_{\text{pred}} = \frac{1}{k} \sum_{i=1}^{k} \hat{y}_i, \qquad \sigma_{\text{epistemic}} = \sqrt{\frac{1}{k} \sum_{i=1}^{k} (\hat{y}_i - \hat{y}_{\text{pred}})^2}$$
*(ได้ค่าความไม่แน่นอน $\sigma_{\text{epistemic}}$ ของการทำนายทุกพิกเซลทั่วประเทศเป็นของแถมฟรี!)*

---

## 5. งบประมาณพารามิเตอร์แบบละเอียด (Parameter Budget Breakdown)

คำนวณสำหรับ **`Pure Satellite` ($F = 34$: 31 continuous + 3 flags, $k = 32$ submodels)**:

| ชั้น (Layer / Module) | สเปก Compact (`W=256`, `d_e=12`) | สเปก Standard (`W=384`, `d_e=16`) |
| :--- | :---: | :---: |
| PLE Linear Projection (`31 vars, 24 bins → d_e`) | $31 \times (24 \cdot 12 + 12) = 9,300$ | $31 \times (24 \cdot 16 + 16) = 12,400$ |
| Input dim ($D_0 = 31 \cdot d_e + 3$) | `375` | `499` |
| Block 1 (`D0 → W`) + Shared $W$ + Adapters $k=32$ | $96,000 + 28,384 = 124,384$ | $191,616 + 40,576 = 232,192$ |
| Block 2 (`W → W`) + Shared $W$ + Adapters $k=32$ | $65,536 + 24,576 = 90,112$ | $147,456 + 36,864 = 184,320$ |
| Block 3 (`W → 256`) + Shared $W$ + Adapters $k=32$ | $65,536 + 24,576 = 90,112$ | $98,304 + 28,672 = 126,976$ |
| `k = 32` Independent Heads (`256 → 1`) | $32 \times 257 = 8,224$ | $32 \times 257 = 8,224$ |
| **รวมทั้งหมด (Total)** | **~322,132 (~322k)** | **~564,112 (~564k)** |
| **ขนาดไฟล์ Checkpoint (fp32 / fp16)** | **1.29 MB / 0.64 MB** | **2.26 MB / 1.13 MB** |

*(ทั้ง 2 สเปกอยู่ในช่วง `200k – 1M` เป๊ะ และสามารถติดตั้งผ่าน official package `pip install tabm` หรือเขียน PyTorch เองเพียง ~120 บรรทัดโดยไม่เพิ่ม dependency ภายนอก)*

---

## 6. สูตรการฝึกสอนบน Google Colab T4 (Training Recipe)

- **Optimizer**: `AdamW(lr=2e-3, weight_decay=3e-4)` (ไม่ต้อง decay ตัว PLE/PLR embedding และ adapter vectors)
- **Batch Size**: `512` (คำนวณจริงเป็น `(512, 32, W)` → กิน VRAM แค่ ~1.5 GB บน T4!)
- **Scheduler**: `CosineAnnealingLR` / `ReduceLROnPlateau` + Early Stopping (`patience=10` บน GroupKFold Val MAE)
- **Dropout**: `0.10 – 0.20` (TabM ต้องการ dropout น้อยกว่า MLP เดี่ยวเพราะ ensemble มี regularization ในตัว)
- **Feature Scaling**: Quantile PLE ไม่ไวต่อ outlier โดยธรรมชาติ (แต่สำหรับ PLR ควรใช้ `QuantileTransformer` หรือ `RobustScaler` fit เฉพาะ train fold)

---

## 7. ความสามารถในการตีความและการผสานเข้า Ensemble

1. **Drop-in Member ของ `DustStackingEnsemble`**: เป็นโมเดลตัวที่ 5 (`MODEL_KEYS` + `"tabm"`) แทนที่ `nystroem` / `ebm` / `figs` เพื่อสร้าง **5-Model Hybrid Ensemble (4 Trees + 1 Smooth Deep Ensemble)**
2. **Epistemic Uncertainty Map**: ค่า $\sigma_{\text{epistemic}}$ ระหว่าง 32 submodels บอกได้ว่าพิกเซลไหน (เช่น พื้นที่เมฆหนา หรือทะเลไกลฝั่ง) ที่โมเดลไม่มั่นใจ
3. **SHAP Support**: ใช้ `shap.GradientExplainer` หรือ `PermutationImportance` บนชุด validation subsample เพื่อเปรียบเทียบ feature attribution กับ 4 Tree models

---

## 8. ความเสี่ยงและรายการทดสอบ Ablation ที่ควรทำ

| ความเสี่ยง | แนวทางตรวจสอบ / Ablation |
| :--- | :--- |
| PLE quantile bins อาจ overfit ข้ามปี 2026 ถ้า bins เยอะเกินไป | เทียบ `n_bins = 16, 24, 32` และเทียบ `PLE` vs `PLR (Periodic)` |
| ค่า $k$ submodels มากเกินไปอาจช้าบน CPU inference | เทียบ $k = 16$ vs $k = 32$ (เช็ก throughput cells/sec สำหรับ 276k grid ทั่วไทย) |
| เดี่ยวๆ อาจไม่ชนะ XGBoost แต่ช่วย Ensemble หรือไม่ | วัดทั้ง Standalone OOT MAE และ NNLS Weight เมื่อ stack รวมกับ Core-4 |

---

## 9. เอกสารอ้างอิง (Verified References)

1. **TabM (Main Paper)**: Gorishniy, Y., Kotelnikov, A., & Babenko, A. (2025). *TabM: Advancing Tabular Deep Learning with Parameter-Efficient Ensembling*. ICLR 2025. arXiv:2410.24210.  
   - Paper: https://arxiv.org/abs/2410.24210  
   - Official Code: https://github.com/yandex-research/tabm
2. **Numerical Embeddings (PLE / PLR)**: Gorishniy, Y., Rubachev, I., & Babenko, A. (2022). *On Embeddings for Numerical Features in Tabular Deep Learning*. NeurIPS 2022. arXiv:2203.05556.  
   - Paper: https://arxiv.org/abs/2203.05556
3. **BatchEnsemble**: Wen, Y., Tran, D., & Ba, J. (2020). *BatchEnsemble: an Alternative Approach to Efficient Ensemble and Lifelong Learning*. ICLR 2020. arXiv:2002.06715.  
   - Paper: https://arxiv.org/abs/2002.06715
4. **Trees vs Deep Learning Benchmark**: Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). *Why do tree-based models still outperform deep learning on typical tabular data?* NeurIPS 2022. arXiv:2207.08815.  
   - Paper: https://arxiv.org/abs/2207.08815
