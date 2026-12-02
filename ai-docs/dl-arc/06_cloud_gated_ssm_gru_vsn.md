# 06. Cloud-Gated Selective-SSM / GRU + VSN (Pure-PyTorch Mamba-Lite + Residual Causal GRU)

> **สถานะเอกสาร**: Architecture Concept & Engineering Specification (Next-Gen v2 — Implemented in `src/models/dl/ssm_gru_vsn.py`)  
> **เป้าหมาย**: สถาปัตยกรรม **State-Space Sequence Model (Selective SSM / Mamba-Lite)** แบบ **Pure-PyTorch 100%** (ไม่ต้องคอมไพล์ CUDA extension ภายนอก) ที่ผูกอัตราการสลายตัวของสถานะฝุ่นเข้ากับ `obs_mask` โดยตรง เมื่อดาวเทียมถูกเมฆบังหรือขาดหาย สถานะฝุ่นจะค่อยๆ สลายตัวและส่งต่อข้ามช่วงเมฆแทนที่จะรีเซ็ตหรือรับค่าศูนย์ที่บิดเบือน  
> **งบประมาณพารามิเตอร์**: **~330k – 420k parameters** (`base` preset: `d_model=64, d_state=16, n_ssm_layers=2`) (~1.4 – 1.7 MB fp32)  
> **สคริปต์รัน**: `scripts/dl/run_06_ssm_gru_vsn.py` | **Script กลาง**: `scripts/benchmark_dl_v2.py --models 06`

---

## 1. แรงจูงใจทางฟิสิกส์และผลจากรอบ 2026-12-01

1. **ความจำต่อเนื่องข้ามกลางคืนและเมฆบัง**: ในรอบ v1 โมเดลที่มี recurrent memory (`TFT-Lite`) สามารถลดช่องว่างความคลาดเคลื่อนระหว่างกลางวันและกลางคืนเหลือเพียง **`0.056 µg/m³`** (เทียบกับ `0.425 µg/m³` ใน ML Trees) เพราะสถานะซ่อน (latent state) สามารถจำมวลฝุ่นที่สะสมตัวตั้งแต่กลางวันข้ามไปถึงกลางคืนได้
2. **ข้อจำกัดของ 1D-Conv และ LSTM ทั่วไปเมื่อเจอเมฆบัง (`obs_mask = 0`)**:
   - เมื่อจุดเวลา $\tau$ ถูกเมฆบัง ค่าฟีเจอร์จะถูก mask เป็นศูนย์ โมเดล Conv/LSTM ทั่วไปต้องเรียนรู้เองว่า "เลข 0 นี้คือเมฆบัง ไม่ใช่ฝุ่นหาย"
   - **Selective Diagonal State-Space Model (Gu & Dao — Mamba, 2023; S4D, 2022)** อนุญาตให้เราออกแบบสมการสถานะเชิงฟิสิกส์โดยตรง: เมื่อ `obs_mask == 1` ให้อัปเดตสถานะตามสัญญาณ IR จริง แต่เมื่อ `obs_mask == 0` ให้ **คงสภาพ/สลายตัวเบาๆ (`exp(0.25 * A)`) โดยไม่ฉีดสัญญาณศูนย์เข้าสู่สถานะ**
3. **Zero Build Friction บน Google Colab**: ด้วยความยาวลำดับ `T = 17` (48 ชม. @ 3 ชม.) การเขียน Selective Scan ด้วย Pure-PyTorch ใน `float32` ทำงานรวดเร็วและใช้ VRAM เพียง **~1.2–1.6 GB** ที่ `batch_size = 512` โดยไม่ต้องติดตั้ง `mamba-ssm` / `causal-conv1d` ที่มักพังเมื่อ Python/CUDA บน Colab อัปเดต

---

## 2. แผนภาพสถาปัตยกรรม (System Architecture)

```mermaid
flowchart TD
    subgraph StaticBranch ["1. Static Topography VSN + PLR FiLM"]
        Xstat["X_stat: (B, 8) Static DEM"]
        SVSN["Static VSN -> v_stat: (B, 64)"]
        CS["GRN_cs -> c_s (Dynamic VSN Context)"]
        CH["GRN_ch -> c_h (Initial GRU Hidden State)"]
        PLR["PLR(X_stat, sigma=0.3) || v_stat -> Zero-Init FiLM (gamma, beta)"]
        Xstat --> SVSN
        SVSN --> CS
        SVSN --> CH
        Xstat --> PLR
        SVSN --> PLR
    end

    subgraph SequenceBranch ["2. Dynamic VSN + Cloud-Gated Selective SSM + Residual GRU"]
        Xdyn["X_dyn || obs_mask: (B, T=17, C_dyn+1)"]
        DVSN["Dynamic VSN(c_s) -> v_dyn: (B, T, 64)"]
        SSM1["SelectiveCloudSSMBlock #1 (d_inner=128, d_state=16)<br/>Causal DW-Conv(k=3) + Mask-Gated Discretized Scan"]
        SSM2["SelectiveCloudSSMBlock #2 (d_inner=128, d_state=16)<br/>Carry-over State across Cloud/Missing Gaps"]
        GRU["1-Layer Causal GRU initialized with c_h<br/>+ Gated Residual: LayerNorm(h + GLU(gru_out))"]
        Xdyn --> DVSN --> SSM1 --> SSM2 --> GRU
        CS --> DVSN
        CH --> GRU
    end

    subgraph Readout ["3. Masked Temporal Pooling + Bounded FiLM + Output Head"]
        Pool["Concat(h_last, MaskedTemporalAttentionPool(h_seq, obs_mask)) -> (B, 128)"]
        FiLM["z = (1 + tanh(gamma)) * h_dyn + beta"]
        GRN["Readout GRN (128 -> 64)"]
        Head["Non-Crossing Quantile Head [P10, P50, P90]<br/>(Default: Pinball Loss | Override: Tweedie / Hybrid)"]
        GRU --> Pool --> FiLM --> GRN --> Head
        PLR --> FiLM
    end
```

---

## 3. สูตรคณิตศาสตร์ของ Cloud-Gated Selective SSM (Mathematical Formulation)

### 3.1 การสกัดพารามิเตอร์แบบขึ้นกับอินพุต (Input-Selective Discretization)
ในแต่ละ `SelectiveCloudSSMBlock` แปลง $x \in \mathbb{R}^{B \times T \times d}$ เป็น $(u, g) = W_{\text{in}}\,\text{LN}(x) \in \mathbb{R}^{B \times T \times 2 d_{\text{in}}}$ ($d_{\text{in}} = 2d$) แล้วผ่าน Causal Depthwise Conv1d ($k=3$):
$$\Delta_t = \text{clip}\!\big(\text{softplus}(W_\Delta u_t),\; 10^{-4},\; 2.0\big) \in \mathbb{R}^{d_{\text{in}}}, \qquad B_t = W_B u_t \in \mathbb{R}^{d_s}, \qquad C_t = W_C u_t \in \mathbb{R}^{d_s}$$
กำหนดเมทริกซ์สลายตัวแนวทแยงหลายสเกล $A = -\exp(\log A) \in \mathbb{R}^{d_{\text{in}} \times d_s}$ (initialize log-spaced ตั้งแต่ fast 3h decay ถึง slow 48h persistence)

### 3.2 สมการการอัปเดตสถานะแบบ Mask-Gated (Cloud-Gap Carry-Over)
สำหรับแต่ละก้าวเวลา $t \in \{0, \dots, T-1\}$ โดย $m_t = \mathbb{I}(\text{obs\_mask}_t > 0.5) \in \{0, 1\}$ (คำนวณใน `float32` เพื่อเสถียรภาพภายใต้ AMP):
$$\bar{A}_t^{\text{obs}} = \exp(\Delta_t \odot A), \qquad \bar{A}^{\text{gap}} = \exp(0.25 \, A)$$
$$\bar{A}_t^{\text{eff}} = m_t \,\bar{A}_t^{\text{obs}} + (1 - m_t)\,\bar{A}^{\text{gap}}$$
$$s_t = \bar{A}_t^{\text{eff}} \odot s_{t-1} + \big(m_t \, \Delta_t \odot u_t\big) \otimes B_t \in \mathbb{R}^{B \times d_{\text{in}} \times d_s}$$
$$y_t = \text{SiLU}(g_t) \odot \left(\sum_{n=1}^{d_s} C_{t,n}\, s_{t,:,n} + D \odot u_t\right)$$
- **ความหมายเชิงฟิสิกส์**: เมื่อ $m_t = 0$ (เมฆบัง/ขาดช่วง) พจน์ฉีดอินพุตเป็นศูนย์สนิท และสถานะฝุ่น $s_{t-1}$ ถูกส่งต่อข้ามช่วงเมฆด้วยอัตราการเจือจางตามธรรมชาติ $\bar{A}^{\text{gap}} \in (0, 1)$

### 3.3 Residual Causal GRU & Bounded Static FiLM
หลังจาก 2 ชั้น SSM, ลำดับ $h_{\text{ssm}}$ ผ่าน 1-Layer `GRU` ที่เริ่มต้นจาก $h_0 = c_h$ (บริบทภูมิประเทศ) เพื่อจับปฏิกิริยาไม่เป็นเชิงเส้น (เช่น การสะสมตัวข้ามวันในหุบเขา) แล้วผสานกับ **Bounded Static FiLM** ($z = (1 + \tanh(\gamma)) \odot h_{\text{dyn}} + \beta$, zero-init) ก่อนส่งออกเป็น Non-Crossing Quantiles `[P10, P50, P90]`

---

## 4. งบประมาณพารามิเตอร์และสูตรการฝึกสอน

| Preset | `d_model` | `d_vsn` | `d_state` | `n_ssm_layers` | Params (โดยประมาณ) | VRAM (`bs=512`, AMP) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `compact` | 48 | 24 | 12 | 1 | ~195k | ~0.8 GB |
| **`base` (Default)** | **64** | **32** | **16** | **2** | **~340k – 410k** | **~1.2 – 1.6 GB** |
| `large` | 96 | 48 | 24 | 2 | ~780k | ~2.5 – 3.0 GB |

- **Default Regime**: `Single 24h` | **Loss**: `pinball` (`P10/P50/P90`)
- **Optimizer & Reg**: `AdamW(lr=1e-3, weight_decay=2e-2)`, Warmup + Cosine LR, `grad_clip=0.5`, `dropout=0.18`, `step_dropout=0.10`, `input_noise=0.02`, `patience=8`

---

## 5. เอกสารอ้างอิง (Verified References)
1. **Mamba (Selective SSM)**: Gu, A., & Dao, T. (2023). *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*. arXiv:2312.00752.
2. **S4D (Diagonal State Spaces)**: Gu, A., Gupta, A., Goel, K., & Ré, C. (2022). *On the Parameterization and Initialization of Diagonal State Space Models*. NeurIPS 2022. arXiv:2206.11893.
3. **FiLM Conditioning**: Perez, E., Strub, F., de Vries, H., Dumoulin, V., & Courville, A. (2018). *FiLM: Visual Reasoning with a General Conditioning Layer*. AAAI 2018. arXiv:1709.07871.
