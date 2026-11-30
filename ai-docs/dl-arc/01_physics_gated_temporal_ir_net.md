# 01. Physics-Gated Temporal IR-Net (Dilated 1D-TCN + PLR Static Topo + FiLM Fusion)

> **สถานะเอกสาร**: Architecture Concept & Engineering Specification  
> **เป้าหมาย**: เอาชนะหรือเสริมแกร่ง Core-4 Baseline (`Air4Thai @ 2km OOT 2026`: Pure Sat `MAE 7.73 µg/m³, R² 0.506` | Full `MAE 7.69 µg/m³, R² 0.514`) โดยใช้ **Dataset เดิม (`unified_pm25_matrix.parquet`) 100%** ไม่ต้องดาวน์โหลดภาพดาวเทียม S3 ใหม่  
> **งบประมาณพารามิเตอร์**: **~260k – 480k parameters** (~1.1 – 2.0 MB fp32)  
> **เวลาฝึกสอนโดยประมาณ (Colab T4 GPU)**: **~3 – 5 นาที** (Air4Thai ~311k แถว, 3-Fold GroupKFold)

---

## 1. แรงจูงใจทางวิทยาศาสตร์และฟิสิกส์บรรยากาศ (Scientific Motivation)

ชุดโมเดลต้นไม้ Core-4 (`XGBoost`, `LightGBM`, `ExtraTrees`, `RandomForest`) รับอินพุตแบบ **Single-Snapshot Tabular** (1 แถว = 1 เวลา $t$ + ค่าอัตราการเปลี่ยนแปลง 1 ขั้น $\dot{T}_{b,13}, \dot{BTD}_{15,13}$) ซึ่งมีข้อจำกัดทางฟิสิกส์ 3 ประการสำหรับฝุ่น PM2.5 / PM10 ในประเทศไทย:

1. **ขาดบริบทการสะสมตัวข้ามวัน (Multi-Day Haze Accumulation & Repeated Nocturnal Inversion)**:
   - วิกฤตฝุ่นในภาคเหนือและภาคกลางไม่ได้เกิดในชั่วโมงเดียว แต่เกิดจากการสะสมตัวต่อเนื่อง 24–48 ชม. เมื่อพื้นดินคายความร้อนเร็วตอนกลางคืนหลายคืนติดกันภายใต้สภาวะลมสงบ
   - การดูเส้นเวลาของ `bt_b13`, `btd_15_13`, `btd_13_10` (ความชื้นชั้นล่าง), และ `btd_13_07` (จุดความร้อนไฟป่า) ย้อนหลัง **24–48 ชั่วโมง** (`T = 9..17` รอบที่ cadence 3 ชม.) ช่วยให้โมเดลแยกแยะระหว่าง *"หมอกควันสะสมต่อเนื่อง"* กับ *"ความผันผวนของเมฆชั่วคราว"* ได้ดีกว่าการดูภาพเดียว
2. **เมฆบังบางรอบเวลา (Intermittent Cloud Occlusion)**:
   - โมเดลแถวเดียวเมื่อเจอ `cloud_occluded_flag = 1` ณ เวลา $t$ จะสูญเสียสัญญาณดาวเทียมทั้งหมดทันที
   - โมเดล Temporal Sequence พร้อม `valid_mask` สามารถดึงบริบทจากรอบ `t - 3h`, `t - 6h`, `t - 9h` ก่อนที่เมฆจะเข้ามาบังได้โดยตรง
3. **การลดการจำทำเล (Preventing Location Memorization via FiLM Conditioning)**:
   - การนำฟีเจอร์ภูมิประเทศ (`elevation_m`, `tpi_index`, `dist_coast_km`, ...) ไปต่อท้ายเป็นคอลัมน์ปกติทำให้ tree ลึกๆ จำลายนิ้วมือสถานีได้ง่าย
   - **FiLM (Feature-wise Linear Modulation)** บังคับให้ภูมิประเทศทำหน้าที่เป็นตัว **ปรับสเกลและเลื่อนระดับ ($\gamma, \beta$)** ให้กับสัญญาณดาวเทียมเท่านั้น (เช่น หุบเขา `tpi_index < 0` จะขยายน้ำหนักของอัตราการเย็นตัวตอนกลางคืนต่อการสะสมฝุ่นมากกว่าพื้นที่ชายฝั่ง)

---

## 2. สัญญาข้อมูลเข้าและกฎป้องกัน Data Leakage (Input Contract & Zero-Leakage)

ใช้ไฟล์ `unified_pm25_matrix.parquet` (หรือ `unified_pm10_matrix.parquet`) เดิมโดยจัดหน้าต่างย้อนหลัง (Causal Sliding Window) แยกตาม `station_code` เรียงตาม `timestamp_utc`:

| ขาอินพุต (Branch) | คอลัมน์จาก `src/features/feature_matrix_builder.py` | รูปทรง Tensor | หมายเหตุ |
| :--- | :--- | :---: | :--- |
| **Dynamic IR Sequence** ($X_{\text{dyn}}$) | `SAT_BT_COLUMNS` (5) + `SAT_BTD_COLUMNS` (4) + `SAT_TEXTURE_COLUMNS` (12) + `SAT_TEMPORAL_COLUMNS` (2) + `AUXILIARY_FEATURE_COLUMNS` (3) = **26 ฟีเจอร์** *(+ `obs_present_mask` 1 ช่อง = 27 ช่อง)* | `(B, C_dyn=27, T=17)` | Cadence 3 ชม. ย้อนหลัง **48 ชม.** ($t-48\text{h}, \dots, t$) เฉพาะ Pure Satellite *(หรือ +11 HII cols = 38 ช่อง สำหรับโหมด Full)* |
| **Static Terrain** ($X_{\text{stat}}$) | `TOPO_SOLAR_COLUMNS` (8): `elevation_m`, `tpi_index`, `slope_deg`, `aspect_sin`, `aspect_cos`, `elevation_std`, `relief_m`, `dist_coast_km` | `(B, 8)` | ค่าคงที่เชิงภูมิศาสตร์ต่อเซลล์ ไม่มี `lat/lon/coriolis/hour/month/SZA` |

### กฎเหล็ก Zero-Leakage (บังคับ 100%)
1. **ห้ามใส่ `observed_pm25` / `observed_pm10` ย้อนหลังเด็ดขาด**: Sequence ประกอบด้วยข้อมูลดาวเทียมล้วน เพื่อให้ทำนายในพื้นที่ไร้สถานีและกลางทะเล (Offshore) ได้จริง 100%
2. **Causal Alignment**: ทุกช่องเวลาใน window ต้องมี $\tau \le t$ เท่านั้น และช่องที่ขาดข้อมูล (gap เกิน cadence) ให้ใส่ `0.0` (หลัง z-score) คู่กับ `obs_present_mask = 0.0`
3. **Strict Split Scaling**: Fit `RobustScaler` / `StandardScaler` (เฉพาะฟีเจอร์ที่ไม่ใช่ binary mask) บน **Training Fold เท่านั้น** แล้วค่อย transform validation / OOT 2026
4. **Validation Protocol**: ใช้ `GroupKFold(n_splits=3)` ตาม `station_code` และประเมิน **Out-of-Time 2026** (แยก `All / Day / Night`) เหมือน Core-4 ทุกประการ

---

## 3. แผนภาพสถาปัตยกรรม (System Architecture)

```mermaid
flowchart TD
    subgraph DynBranch ["Dynamic Satellite IR Branch (48h Causal Window)"]
        Xdyn["X_dyn: (B, 27, T=17)<br/>5 IR BTs + 4 BTDs + 12 Texture + 2 Rates + 3 Flags + obs_mask"]
        Stem["1x1 Conv Projection + LayerNorm + SiLU<br/>27 -> D=96"]
        TCN1["Residual Dilated 1D-TCN Block 1<br/>k=3, dilation=1, causal pad, Dropout 0.15"]
        TCN2["Residual Dilated 1D-TCN Block 2<br/>k=3, dilation=2, causal pad, Dropout 0.15"]
        TCN3["Residual Dilated 1D-TCN Block 3<br/>k=3, dilation=4, causal pad, Dropout 0.15"]
        Pool["Temporal Readout<br/>Concat(Last Step h_t, Attention Pool(H)) -> (B, 192)"]
        Xdyn --> Stem --> TCN1 --> TCN2 --> TCN3 --> Pool
    end

    subgraph StatBranch ["Static Topography Branch (Copernicus DEM 30m)"]
        Xstat["X_stat: (B, 8)<br/>elevation, tpi, slope, aspect_sin/cos, std, relief, coast"]
        PLR["Periodic Numerical Embedding (PLR)<br/>8 -> 8 x 12 = 96"]
        SMLP["Static MLP (96 -> 128 -> 128) + SiLU + Dropout"]
        FilmGen["FiLM Generator<br/>Linear(128 -> 2 x 192) -> gamma, beta"]
        Xstat --> PLR --> SMLP --> FilmGen
    end

    subgraph FusionHead ["Physics-Gated FiLM Fusion & Tweedie Head"]
        FiLM["FiLM Modulation<br/>z = (1 + tanh(gamma)) * h_dyn + beta"]
        Gate["Gated Residual MLP (192 -> 128 -> 64)"]
        Out["Softplus Output Head -> y_hat >= 0<br/>Tweedie Deviance Loss (p = 1.3)"]
        Pool --> FiLM
        FilmGen --> FiLM
        FiLM --> Gate --> Out
    end
```

---

## 4. สูตรคณิตศาสตร์ขององค์ประกอบหลัก (Mathematical Formulation)

### 4.1 Causal Dilated 1D-TCN Block (Receptive Field ครอบคลุม 48 ชม.)
สำหรับลำดับ $H^{(\ell-1)} \in \mathbb{R}^{D \times T}$ ด้วย kernel size $k = 3$ และ dilation $d_\ell \in \{1, 2, 4\}$:
- Causal left-padding ขนาด $P_\ell = (k - 1) \cdot d_\ell$ ทำให้เอาต์พุต ณ เวลา $t$ เห็นเฉพาะอดีต $\le t$
- Receptive field รวม 3 blocks (ใช้ 2 conv ต่อ block):
  $$RF = 1 + 2 \cdot (k - 1) \sum_{\ell=1}^{3} d_\ell = 1 + 4 \cdot (1 + 2 + 4) = 29 \text{ steps} > 17 \text{ steps (48 ชม.)}$$
- ใช้ **Gated Activation / Residual Connection** พร้อม Weight Normalization หรือ GroupNorm/LayerNorm:
  $$H^{(\ell)} = H^{(\ell-1)} + \text{Dropout}\!\left(\text{Conv1D}_{d_\ell}\!\left(\text{SiLU}(\text{Norm}(\text{Conv1D}_{d_\ell}(H^{(\ell-1)})))\right)\right)$$

### 4.2 Temporal Attention Readout
แทนที่จะใช้เฉพาะเวลาสุดท้าย $h_T$ (ซึ่งอาจโดนเมฆบัง) ให้ผสาน $h_T$ กับ Attention-weighted average ที่คำนึงถึง `obs_present_mask` $m_\tau \in \{0, 1\}$:
$$\alpha_\tau = \frac{m_\tau \exp\!\left(v^\top \tanh(W_a h_\tau)\right)}{\sum_{j=1}^{T} m_j \exp\!\left(v^\top \tanh(W_a h_j)\right)}, \qquad h_{\text{att}} = \sum_{\tau=1}^{T} \alpha_\tau h_\tau, \qquad h_{\text{dyn}} = [h_T \,\|\, h_{\text{att}}] \in \mathbb{R}^{2D}$$

### 4.3 Periodic Numerical Embedding (PLR) สำหรับภูมิประเทศ
สำหรับฟีเจอร์ภูมิประเทศแต่ละตัว $x_j$ ($j = 1, \dots, 8$):
$$e_j(x_j) = \text{SiLU}\!\left(W_j \begin{bmatrix} \sin(2\pi c_j x_j) \\ \cos(2\pi c_j x_j) \end{bmatrix} + b_j\right) \in \mathbb{R}^{d_e}$$
โดย $c_j \in \mathbb{R}^{f}$ เป็น learnable frequency vector ที่เริ่มต้นจาก $\mathcal{N}(0, \sigma^2)$ (Gorishniy et al., NeurIPS 2022)

### 4.4 Residual FiLM Gating (Bounded Modulation)
เพื่อความเสถียรของ gradient และป้องกันไม่ให้ภูมิประเทศกลบสัญญาณดาวเทียม ใช้ **Residual Bounded FiLM**:
$$[\gamma, \beta] = W_{\text{film}} \, h_{\text{stat}} + b_{\text{film}}, \qquad z = \big(1 + \tanh(\gamma)\big) \odot h_{\text{dyn}} + \beta$$
- เริ่มต้น $\gamma \approx 0, \beta \approx 0 \implies z \approx h_{\text{dyn}}$ (โมเดลต้องเรียนรู้จากดาวเทียมก่อน แล้วค่อยให้ภูมิประเทศช่วยปรับสเกล)

### 4.5 Tweedie Deviance Loss (ตรงกับ XGBoost / LightGBM)
สำหรับค่าฝุ่น $y \ge 0$ ที่มีการแจกแจงเบ้ขวา (right-skewed) และคาดการณ์ $\hat{y} = \text{Softplus}(u) + \epsilon > 0$ ด้วย variance power $p \in (1, 2)$ (แนะนำ $p = 1.30$ ตามผลจูน Optuna ของโปรเจกต์):
$$\mathcal{L}_{\text{Tweedie}}(y, \hat{y}; p) = -\frac{y \, \hat{y}^{1-p}}{1-p} + \frac{\hat{y}^{2-p}}{2-p}$$
*(ทางเลือกเสริม: ผสม `0.7 * Tweedie(p=1.3) + 0.3 * SmoothL1(beta=2.0)` เพื่อกด MAE ตรงๆ พร้อมคุมหางฝุ่นสูง)*

---

## 5. งบประมาณพารามิเตอร์แบบละเอียด (Parameter Budget Breakdown)

คำนวณสำหรับสเปกมาตรฐาน **`Pure Satellite` ($C_{\text{dyn}} = 27, T = 17, D = 96$)** และสเปกขยาย **`D = 128`**:

| ชั้น (Layer / Module) | สูตรคำนวณพารามิเตอร์ ($D = 96$) | จำนวน Params ($D=96$) | จำนวน Params ($D=128$) |
| :--- | :--- | :---: | :---: |
| Input 1×1 Conv Stem (`27 → D`) + Norm | $27 \cdot D + 3D$ | 2,880 | 3,840 |
| 3 × Dilated TCN Blocks (2 convs, $k=3$ ต่อ block) | $3 \times 2 \times (3 D^2 + 3D)$ | 167,616 | 297,216 |
| Temporal Attention Pooling (`D → 64 → 1`) | $D \cdot 64 + 64 + 64$ | 6,272 | 8,320 |
| Static PLR Embedding (`8 vars, f=8 → d_e=12`) | $8 \times (8 + 16 \cdot 12 + 12)$ | 1,696 | 1,696 |
| Static MLP (`96 → 128 → 128`) | $96 \cdot 128 + 128^2 + 512$ | 29,184 | 29,184 |
| FiLM Generator (`128 → 4D`) | $128 \cdot (4D) + 4D$ | 49,536 | 66,048 |
| Post-FiLM Gated MLP (`2D → 128 → 64 → 1`) | $2D \cdot 128 + 128 \cdot 64 + 64 + 257$ | 33,089 | 41,281 |
| **รวมทั้งหมด (Total)** | | **~290,273 (~290k)** | **~447,585 (~448k)** |
| **ขนาดไฟล์ Checkpoint (fp32 / fp16)** | | **1.16 MB / 0.58 MB** | **1.79 MB / 0.90 MB** |

*(อยู่ในช่วงเป้าหมาย `200k – 1M` พอดีทั้ง 2 ขนาด และสามารถเปลี่ยน TCN เป็น 2-layer BiGRU hidden=96 ได้ที่งบ ~240k–380k params)*

---

## 6. สูตรการฝึกสอนบน Google Colab T4 (Training & Evaluation Recipe)

- **Hardware**: Google Colab T4 GPU (16 GB VRAM), เปิด PyTorch AMP (`torch.cuda.amp.autocast(dtype=torch.float16)`)
- **Optimizer**: `AdamW(lr=1.5e-3, weight_decay=1e-2)` + `CosineAnnealingLR` (warmup 5% ของ epochs)
- **Batch Size**: `512` หรือ `1024` (311k rows = ~300–600 steps/epoch → ~3–4 วินาที/epoch)
- **Epochs**: `35–50 epochs` พร้อม Early Stopping (`patience=8` บน GroupKFold validation MAE)
- **Regularization**: Dropout `0.15`, Gradient Clipping `max_norm=1.0`, Time-step Feature Dropout (สุ่ม mask ช่องเวลาในอดีต 10% เพื่อจำลองเมฆบังและกัน overfit)
- **RAM Footprint ของ Window Dataset**: ไม่ต้อง materialize Tensor 3D ล่วงหน้าทั้งก้อน ใช้ **Index-Lookup PyTorch Dataset** เก็บ array 2D เรียงตาม `(station_code, timestamp)` ขนาดแค่ ~40 MB แล้ว slice `[idx-16 : idx+1]` แบบ on-the-fly ใน `__getitem__`!

---

## 7. ความสามารถในการตีความและการผสานเข้า Ensemble

1. **Temporal Attention Profile ($\alpha_\tau$)**: แสดงให้เห็นว่า ณ ชั่วโมงวิกฤตฝุ่น โมเดลให้ความสำคัญกับภาพดาวเทียมย้อนหลังกี่ชั่วโมง (เช่น ตี 1–4 ให้น้ำหนักกับช่วงเย็นก่อนหน้ามากที่สุด)
2. **FiLM Gamma/Beta Analysis**: วิเคราะห์ว่าภูมิประเทศภาคเหนือ (`elevation_m` สูง, `tpi_index < 0`) ปรับ $\gamma$ ต่างจากภาคใต้ติดทะเลอย่างไร
3. **Ensemble Integration**: สามารถ wrap เป็นคลาส `BaseDustModel` (เช่น `TemporalIRNetDustModel`) เพื่อรันควบคู่และ stack ด้วย NNLS ร่วมกับ Core-4 ได้ทันที

---

## 8. ความเสี่ยงและรายการทดสอบ Ablation ที่ควรทำ

| ความเสี่ยง | แนวทางตรวจสอบ / Ablation |
| :--- | :--- |
| Window 48 ชม. อาจยาวไปหรือมีช่องว่างเยอะในบางสถานี | เทียบ `T = 1 (0h)` vs `T = 5 (12h)` vs `T = 9 (24h)` vs `T = 17 (48h)` บน OOT 2026 |
| สถานีที่เพิ่งเปิดใหม่ช่วงต้นปี 2026 มีประวัติ < 48 ชม. | ตรวจผลด้วย `obs_present_mask` (left-pad ด้วย mask=0) เพื่อยืนยันว่าไม่พังใน cold-start |
| FiLM vs Simple Concatenation | เทียบ `FiLM Fusion` กับ `Concat([h_dyn, h_stat])` บน unseen stations (GroupKFold) |

---

## 9. เอกสารอ้างอิง (Verified References)

1. **Temporal Convolutional Network (TCN)**: Bai, S., Kolter, J. Z., & Koltun, V. (2018). *An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling*. arXiv:1803.01271.  
   - Paper: https://arxiv.org/abs/1803.01271
2. **Feature-wise Linear Modulation (FiLM)**: Perez, E., Strub, F., de Vries, H., Dumoulin, V., & Courville, A. (2018). *FiLM: Visual Reasoning with a General Conditioning Layer*. AAAI 2018. arXiv:1709.07871.  
   - Paper: https://arxiv.org/abs/1709.07871
3. **Periodic / Piecewise-Linear Numerical Embeddings (PLR / PLE)**: Gorishniy, Y., Rubachev, I., & Babenko, A. (2022). *On Embeddings for Numerical Features in Tabular Deep Learning*. NeurIPS 2022. arXiv:2203.05556.  
   - Paper: https://arxiv.org/abs/2203.05556
4. **Gated Recurrent Unit (GRU — ทางเลือกแทน TCN)**: Cho, K., van Merriënboer, B., Gulcehre, C., Bahdanau, D., Bougares, F., Schwenk, H., & Bengio, Y. (2014). *Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation*. EMNLP 2014. arXiv:1406.1078.  
   - Paper: https://arxiv.org/abs/1406.1078
5. **Gated Linear Units (GLU)**: Dauphin, Y. N., Fan, A., Auli, M., & Grangier, D. (2017). *Language Modeling with Gated Convolutional Networks*. ICML 2017. arXiv:1612.08083.  
   - Paper: https://arxiv.org/abs/1612.08083
