# 03. iTransformer (Inverted Variate-Token Transformer for 48h Satellite IR)

> **สถานะเอกสาร**: Architecture Concept & Engineering Specification  
> **เป้าหมาย**: จับทั้ง **พลศาสตร์ตามเวลา 48 ชม.** และ **ปฏิสัมพันธ์ข้ามแถบคลื่นรังสีอินฟราเรด + ภูมิประเทศ (Cross-Band & Cross-Terrain Attention)** โดยใช้ไฟล์ `unified_pm25_matrix.parquet` เดิม 100%  
> **งบประมาณพารามิเตอร์**: **~440k – 820k parameters** (~1.8 – 3.3 MB fp32)  
> **เวลาฝึกสอนโดยประมาณ (Colab T4 GPU)**: **~2 – 4 นาที** (Air4Thai ~311k แถว, 3-Fold GroupKFold)

---

## 1. แรงจูงใจทางวิทยาศาสตร์ (Why Inverted Attention Fits Himawari-9 IR)

Transformer สำหรับอนุกรมเวลาแบบดั้งเดิมนำค่าของทุกฟีเจอร์ ณ เวลาเดียวกันมาบีบอัดเป็น **1 Temporal Token** ซึ่งมีข้อเสีย 2 จุดสำหรับข้อมูลรังสีดาวเทียม:
1. **การปะปนหน่วยและฟิสิกส์ (Mixed Physical Scales)**: การเอาอุณหภูมิผิวโลก `bt_b13` (Kelvin), ค่าความต่าง `btd_15_13`, ความแปรปรวนเนื้อภาพ `b13_std_3x3`, และความสูงภูมิประเทศ `elevation_m` มารวมใน token เดียว ทำให้ attention แยกความหมายทางฟิสิกส์ของแต่ละแบนด์ได้ยาก
2. **จุดแข็งของฝุ่นดาวเทียมคือ "ความสัมพันธ์ข้ามแบนด์"**: ฟิสิกส์การตรวจจับฝุ่นจาก Himawari-9 อาศัยความสัมพันธ์ระหว่างแบนด์เป็นหลัก (เช่น `bt_b13` vs `bt_b15` แยกซิลิเกต, `bt_b13` vs `bt_b10` แยกไอน้ำ/inversion, `bt_b13` vs `bt_b07` แยกควันไฟป่า, และความสูงหุบเขา `tpi_index` กำหนดความแรงของการกักฝุ่น)

**iTransformer (Liu et al., ICLR 2024 Spotlight)** กลับแกนของ Transformer แบบเรียบง่ายแต่ทรงพลัง:
- **1 ตัวแปรทางฟิสิกส์ = 1 Token** (บรรจุเส้นเวลาย้อนหลัง 48 ชม. เต็มๆ ของตัวแปรนั้นไว้ใน token เดียว)
- **Multi-Head Self-Attention ทำงาน "ข้ามตัวแปร"** ($34 \times 34$ attention matrix สำหรับ Pure Satellite) → เรียนรู้ Cross-Band & Cross-Terrain Coupling ได้โดยตรงและพล็อตตีความได้
- **Feed-Forward Network (FFN) ทำงานแยกทีละตัวแปร** → เรียนรู้ตัวแทนเชิงเวลาแบบไม่เป็นเชิงเส้น (nonlinear temporal pattern) ของแต่ละแบนด์อย่างสะอาด

---

## 2. สัญญาข้อมูลเข้าและกฎป้องกัน Data Leakage (Input Contract)

สร้างจาก `unified_pm25_matrix.parquet` เดิมโดยจัดกลุ่มตาม `station_code` เรียงตาม `timestamp_utc` (ไม่โหลด S3 เพิ่ม):

| ประเภท Token | คอลัมน์จาก `src/features/feature_matrix_builder.py` | จำนวน Tokens ($V$) | รูปทรงก่อน Embed |
| :--- | :--- | :---: | :---: |
| **Dynamic IR Variate Tokens** | `SAT_BT_COLUMNS` (5) + `SAT_BTD_COLUMNS` (4) + `SAT_TEXTURE_COLUMNS` (12) + `SAT_TEMPORAL_COLUMNS` (2) + `AUXILIARY_FEATURE_COLUMNS` (3) | **26 tokens** *(Full mode: +11 HII = 37)* | `(B, 26, T=17)` *(48 ชม. @ cadence 3h)* + `obs_mask (B, 17)` |
| **Static Terrain Variate Tokens** | `TOPO_SOLAR_COLUMNS` (8): `elevation_m`, `tpi_index`, `slope_deg`, `aspect_sin`, `aspect_cos`, `elevation_std`, `relief_m`, `dist_coast_km` | **8 tokens** | `(B, 8, 1)` |
| **รวมทั้งหมด** | **Pure Satellite Schema** | **$V = 34$ tokens** *(Full: 45)* | Matrix Attention ขนาดเพียง **$34 \times 34$** |

### กฎเหล็ก Zero-Leakage
1. **Zero Target History**: ห้ามมี `observed_pm25` / `observed_pm10` ย้อนหลังเป็น token เด็ดขาด เพื่อให้ทำนายพื้นที่ไร้สถานีและกลางทะเลได้
2. **Causal Lookback ($\tau \le t$)**: ช่องเวลาที่ขาดหายไปให้แทนด้วย `0.0` (หลัง z-score) พร้อมต่อท้าย `obs_mask` ขนาด $T$ เข้าไปในตัวฉายของแต่ละ dynamic token (`2T = 34` → `d_model`)
3. **Train-Fold Only Normalization**: ใช้ `StandardScaler` / `RobustScaler` ที่ fit เฉพาะ training fold ของ `GroupKFold(n_splits=3)` ตาม `station_code` (ไม่ใช้ RevIN แบบ instance-norm กับ target เพราะเราไม่ได้ทำ autoregressive forecast ของ PM2.5 แต่ทำ spatial nowcasting จาก IR!)

---

## 3. แผนภาพสถาปัตยกรรม (System Architecture)

```mermaid
flowchart TD
    subgraph Tokenization ["1. Variate-Centric Tokenization (No Time/Coord Columns)"]
        DynIn["Dynamic IR Sequences: (B, 26, T=17) + obs_mask (B, 17)<br/>Concat along time -> (B, 26, 34)"]
        DynProj["Shared Temporal Linear + Variate ID Embedding<br/>(34 -> d_model=128) => H_dyn: (B, 26, 128)"]
        StatIn["Static DEM/Coast Features: (B, 8, 1)"]
        StatProj["Per-Feature PLR/Linear + Variate ID Embedding<br/>(1 -> d_model=128) => H_stat: (B, 8, 128)"]
        CLS["Learnable [NOWCAST] Query Token: (B, 1, 128)"]
        Cat["Concat Variate Tokens -> H_0: (B, V=35, 128)"]
        DynIn --> DynProj --> Cat
        StatIn --> StatProj --> Cat
        CLS --> Cat
    end

    subgraph Encoder ["2. Inverted Transformer Encoder (L=3 Pre-LN Layers)"]
        L1["Layer 1: Pre-LN + 4-Head Cross-Variate Self-Attention (35x35)<br/>+ Pre-LN + Per-Variate FFN (128 -> 256 -> 128, GELU, Dropout 0.15)"]
        L2["Layer 2: Pre-LN + 4-Head Cross-Variate Self-Attention (35x35)<br/>+ Pre-LN + Per-Variate FFN (128 -> 256 -> 128, GELU, Dropout 0.15)"]
        L3["Layer 3: Pre-LN + 4-Head Cross-Variate Self-Attention (35x35)<br/>+ Pre-LN + Per-Variate FFN (128 -> 256 -> 128, GELU, Dropout 0.15)"]
        Cat --> L1 --> L2 --> L3
    end

    subgraph Readout ["3. Cross-Variate Readout & Tweedie Head"]
        Pool["Concat([NOWCAST] Token, Attention-Weighted Mean over 34 Variates)<br/>-> (B, 256)"]
        Head["MLP Head (256 -> 128 -> 1) + Softplus -> y_hat >= 0<br/>Tweedie Deviance Loss (p = 1.3)"]
        L3 --> Pool --> Head
    end
```

---

## 4. สูตรคณิตศาสตร์ขององค์ประกอบหลัก (Mathematical Formulation)

### 4.1 Variate Token Embedding (Inverted Embedding)
สำหรับตัวแปรไดนามิก $v \in \{1, \dots, V_{\text{dyn}}\}$ ที่มีเส้นเวลาย้อนหลัง $x_v \in \mathbb{R}^{T}$ และ mask การมีอยู่ของข้อมูล $m \in \{0, 1\}^{T}$:
$$h_v^{(0)} = W_{\text{temp}} [x_v \,\|\, m] + b_{\text{temp}} + e^{\text{id}}_v \in \mathbb{R}^{d}$$
สำหรับตัวแปรภูมิประเทศคงที่ $u \in \{1, \dots, V_{\text{stat}}\}$ ใช้ Periodic Embedding (PLR) เพื่อให้ตัวเลขเดี่ยวๆ ฉายขึ้นสู่ $\mathbb{R}^{d}$ ได้อย่างสมบูรณ์:
$$h_u^{(0)} = \text{PLR}_u(x_u) + e^{\text{id}}_u \in \mathbb{R}^{d}$$
*(เพิ่ม learnable `[NOWCAST]` query token $h_{\text{cls}}^{(0)} \in \mathbb{R}^d$ เพื่อดึงสรุปจากทุกตัวแปร)*

### 4.2 Inverted Multi-Head Self-Attention (Cross-Band Interaction)
ให้ $H^{(\ell)} \in \mathbb{R}^{(V+1) \times d}$ ใช้โครงสร้าง **Pre-LN Transformer** เพื่อความเสถียรในการเทรนโดยไม่ต้องพึ่ง warmup ยาว:
$$\tilde{H}^{(\ell)} = H^{(\ell)} + \text{Dropout}\!\Big(\text{MHA}\big(\text{LN}(H^{(\ell)})\big)\Big)$$
$$H^{(\ell+1)} = \tilde{H}^{(\ell)} + \text{Dropout}\!\Big(\text{FFN}\big(\text{LN}(\tilde{H}^{(\ell)})\big)\Big)$$
โดยแต่ละ attention head $h \in \{1, \dots, H\}$ คำนวณคะแนนปฏิสัมพันธ์ระหว่างตัวแปร $i$ กับตัวแปร $j$:
$$A^{(h)}_{i,j} = \text{softmax}_j\!\left(\frac{(Q_i^{(h)})^\top K_j^{(h)}}{\sqrt{d_k}}\right) \in \mathbb{R}^{(V+1) \times (V+1)}$$
- หาก `btd_15_13` และ `bt_b13` มีสัญญาณหมอกควันร่วมกัน $A_{i,j}$ จะสูงขึ้นอัตโนมัติ
- หาก `cloud_occluded_flag` เป็น 1 ในช่วงเวลาล่าสุด ทุก token จะเห็น token ของ `cloud_occluded_flag` ผ่าน attention และปรับการพึ่งพาตัวแปรอื่นได้ทันที

### 4.3 Readout & Loss
$$\hat{y} = \text{Softplus}\!\left(W_2 \, \text{GELU}\big(W_1 [h_{\text{cls}}^{(L)} \,\|\, \text{AttnPool}(H_{1:V}^{(L)})] + b_1\big) + b_2\right) + \epsilon$$
ใช้ **Tweedie Deviance Loss ($p = 1.3$)** หรือ **Hybrid `0.7·Tweedie + 0.3·SmoothL1`**

---

## 5. งบประมาณพารามิเตอร์แบบละเอียด (Parameter Budget Breakdown)

คำนวณสำหรับ **`Pure Satellite` ($V = 34$ variates + 1 `[NOWCAST]` token = 35 tokens, $T = 17$)**:

| ชั้น (Layer / Module) | สเปก Base (`L=3, d=128, ff=256`) | สเปก Medium (`L=4, d=160, ff=320`) |
| :--- | :---: | :---: |
| Dynamic Temporal Tokenizer (`2T=34 → d`) + Variate IDs (`35 × d`) | $4,480 + 4,480 = 8,960$ | $5,600 + 5,600 = 11,200$ |
| Static PLR Tokenizer (`8 vars, f=8 → d`) | $8 \times (8 + 16 \cdot 128 + 128) = 17,472$ | $8 \times (8 + 16 \cdot 160 + 160) = 21,824$ |
| `L` × Pre-LN Encoder Layers (`4d² + 2d·ff + 4d` ต่อชั้น) | $3 \times 131,584 = 394,752$ | $4 \times 205,440 = 821,760$ |
| Attention Pool + Output MLP Head (`2d → d → 1`) | $2d \cdot d + d + 2d + 2 \approx 33,281$ | $2d \cdot d + d + 2d + 2 \approx 51,681$ |
| **รวมทั้งหมด (Total)** | **~454,465 (~454k)** | **~906,465 (~906k)** |
| **ขนาดไฟล์ Checkpoint (fp32 / fp16)** | **1.82 MB / 0.91 MB** | **3.63 MB / 1.81 MB** |

*(ทั้ง 2 สเปกอยู่ในกรอบ `200k – 1M` เป๊ะ; แนะนำเริ่มที่ **Base ~454k** ก่อนเพราะบน 311k rows โอกาส overfit ต่ำกว่าและเทรนไวกว่า 2 เท่า)*

---

## 6. สูตรการฝึกสอนบน Google Colab T4 (Training Recipe)

- **ความเร็ว Attention**: Matrix แค่ `35 × 35` เล็กจิ๋วมาก ใช้ FlashAttention / PyTorch `F.scaled_dot_product_attention` (SDPA) รันบน T4 FP16 ได้เร็วกว่า LSTM หลายเท่า
- **Optimizer**: `AdamW(lr=1e-3, weight_decay=2e-2)` + Warmup 3 epochs + `CosineAnnealingLR`
- **Batch Size**: `512` (ใช้ VRAM ~2–3 GB บน T4)
- **Regularization**:
  - Attention Dropout `0.10`, Residual/FFN Dropout `0.15`
  - **Variate Dropout (5%)**: สุ่ม mask token ของฟีเจอร์รองบางตัวตอนเทรน เพื่อบังคับให้โมเดลไม่เกาะแค่ `elevation_m` หรือ `bt_b10` ตัวเดียว
- **Early Stopping**: `patience=8` บน GroupKFold Validation MAE

---

## 7. ความสามารถในการตีความและการผสานเข้า Ensemble

1. **Cross-Band Physical Attention Heatmap (`34 × 34`)**:
   - พล็อตค่าเฉลี่ยของ $A^{(h)}$ แยกตามสถานการณ์: (ก) **วันฝุ่นวิกฤต (PM2.5 > 75 µg/m³)** vs (ข) **วันฟ้าใส (< 15 µg/m³)** และ (ค) **กลางวัน vs กลางคืน**
   - เป็นรูปภาพทางวิทยาศาสตร์ที่ตีพิมพ์ใน Paper ได้สวยมากเพราะแสดงให้เห็นว่าโมเดลจับความสัมพันธ์ฟิสิกส์ของ `btd_15_13`, `btd_13_07`, `btd_13_10` และ `tpi_index` ต่างกันอย่างไรในแต่ละ regime
2. **`[NOWCAST]` Attention Weights**: แสดงค่าความสำคัญของทุกฟีเจอร์ทั้ง 34 ตัวโดยตรง (คล้าย SHAP แต่ได้จาก forward pass ทันที)

---

## 8. ความเสี่ยงและรายการทดสอบ Ablation ที่ควรทำ

| ความเสี่ยง | แนวทางตรวจสอบ / Ablation |
| :--- | :--- |
| Variate tokenization แบบ Linear เดี่ยวอาจพลาด local spike ใน 48 ชม. | ลองใช้ 1D-Conv เล็กๆ (`k=3`) ก่อน Linear ใน tokenizer (Hybrid Conv-iTransformer) |
| Static topo 8 ตัวอาจแย่ง attention มากเกินไป | เทียบใส่ Static เป็น 8 tokens vs ยุบเป็น 1 Static Context Token (รวมเป็น `27` tokens) |
| ความยาว Lookback Window | เทียบ `T = 5 (12h)`, `T = 9 (24h)`, `T = 17 (48h)` บน OOT 2026 |

---

## 9. เอกสารอ้างอิง (Verified References)

1. **iTransformer (Main Paper)**: Liu, Y., Hu, T., Zhang, H., Wu, H., Wang, S., Ma, L., & Long, M. (2024). *iTransformer: Inverted Transformers Are Effective for Time Series Forecasting*. ICLR 2024 (Spotlight). arXiv:2310.06625.  
   - Paper: https://arxiv.org/abs/2310.06625  
   - Official Code: https://github.com/thuml/iTransformer
2. **Transformer Backbone**: Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention Is All You Need*. NeurIPS 2017. arXiv:1706.03762.  
   - Paper: https://arxiv.org/abs/1706.03762
3. **Periodic Numerical Embeddings (PLR — สำหรับ Static Topo Tokens)**: Gorishniy, Y., Rubachev, I., & Babenko, A. (2022). *On Embeddings for Numerical Features in Tabular Deep Learning*. NeurIPS 2022. arXiv:2203.05556.  
   - Paper: https://arxiv.org/abs/2203.05556
