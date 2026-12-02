# 05. VSN-TCN-Patch Hybrid (Static/Dynamic VSN + Causal Dilated TCN + Causal Temporal Patch Attention + IMHA)

> **สถานะเอกสาร**: Architecture Concept & Engineering Specification (Next-Gen v2 — Implemented in `src/models/dl/vsn_tcn_patch.py`)  
> **เป้าหมาย**: ผสานจุดแข็งของ **TFT-Lite** (Variable Selection Network + Pinball Generalization, gap `0.045`), **Temporal IR-Net** (ความเร็ว + Multi-Scale Causal Dilated 1D-TCN), และ **PatchTST** (Causal Temporal Patch Self-Attention ระดับ 9 ชั่วโมง) โดยใช้ไฟล์ `unified_pm25_matrix.parquet` เดิม 100%  
> **งบประมาณพารามิเตอร์**: **~340k – 430k parameters** (`base` preset: `d_model=64, d_vsn=32`) (~1.4 – 1.7 MB fp32)  
> **สคริปต์รัน**: `scripts/dl/run_05_vsn_tcn_patch.py` | **Script กลาง**: `scripts/benchmark_dl_v2.py --models 05`

---

## 1. แรงจูงใจจากผล Benchmark รอบ 2026-12-01

ผลการทดสอบ v1 บน Strict OOT 2026 (`Air4Thai`, `n_oot = 157,462`) ชี้ให้เห็น trade-off ที่ชัดเจนระหว่าง 3 สถาปัตยกรรม Sequence:
1. **TFT-Lite (แชมป์ OOT MAE `6.449`, $R^2 = 0.6512$, gap `0.045`)**: เหนือกว่าทุกตัวด้าน generalization เพราะมี **Dynamic VSN** กรองฟีเจอร์รายชั่วโมงและใช้ **Non-Crossing Pinball Loss** แต่เทรนช้าที่สุด (~50 นาที) เนื่องจากคอขวดของ LSTM ที่รันทีละ step
2. **Temporal IR-Net (อันดับ 2 OOT MAE `6.633`, High-Risk Recall `68.93–69.30%`)**: เทรนเร็วกว่า TFT-Lite เกิน **2.3 เท่า** เพราะ Dilated 1D-TCN คำนวณแบบขนานบน GPU ได้เต็มที่ แต่มี overfitting gap สูง (`0.615–0.875`)
3. **iTransformer (OOT MAE `7.018`)**: แพ้ทั้งสองตัวบน เพราะบีบแกนเวลา 48 ชม. ทั้งเส้นเป็น linear projection เดียวต่อตัวแปร ทำให้สูญเสีย shift-invariance และรับมือช่วงเมฆบัง (`obs_mask = 0`) ได้ไม่ดี

**VSN-TCN-Patch Hybrid** จึงออกแบบมาเพื่อรวมข้อดีทั้งหมดเข้าด้วยกัน:
- คง **Static & Dynamic VSN** และ **Shared-Value IMHA + Non-Crossing Pinball** ของ TFT-Lite ไว้ครบถ้วน
- แทนที่ LSTM แบบ sequential ด้วย **Parallel Causal Dilated 1D-TCN (`d = 1, 2, 4`) + Channel Dropout** เพื่อลดเวลาฝึกสอนและจับพลวัตท้องถิ่นหลายสเกล
- เสริมแขนง **Causal Temporal Patch Self-Attention (PatchTST-style)** แบ่งหน้าต่าง 48 ชม. เป็น patch สั้นๆ ขนาด 3 steps (9 ชม., stride 2) พร้อม NaN-safe causal mask เพื่อจับวัฏจักรกลางวัน–กลางคืนและแนวโน้มระดับครึ่งวัน

---

## 2. สัญญาข้อมูลเข้าและกฎป้องกัน Data Leakage (Input Contract)

| บทบาทในโมเดล | คอลัมน์จาก `unified_pm25_matrix.parquet` | รูปทรง Tensor |
| :--- | :--- | :---: |
| **Static Covariates** ($X_{\text{stat}}$) | 8 ฟีเจอร์ภูมิประเทศ Copernicus DEM (`elevation_m`, `tpi_index`, `slope_deg`, `aspect_sin/cos`, `elevation_std`, `relief_m`, `dist_coast_km`) | `(B, 8)` |
| **Dynamic Causal Sequence** ($X_{\text{dyn}}$) | `pure_satellite`: 26 ไดนามิก + `obs_mask` = 27 ช่อง \| `full`: 37 ไดนามิก + `obs_mask` = 38 ช่อง | `(B, T=17, C_dyn+1)` |
| **Observation Mask** (`obs_mask`) | `1.0` เมื่อมีค่าสังเกตจริง, `0.0` เมื่อขาดหายหรือถูกสุ่มปิดด้วย `step_dropout` | `(B, T=17)` |

### กฎเหล็ก Zero-Leakage
1. **Zero Target History**: ค่า `observed_pm25` / `observed_pm10` ไม่เคยเข้าสู่ลำดับย้อนหลัง 48 ชม.
2. **Strict Causality**: ทั้ง `CausalConv1d` (left-padding เท่านั้น) และ `CausalTemporalPatchEncoder` (left-pad ให้ patch สุดท้ายจบที่ $t = T - 1$ + lower-triangular causal mask) มองเห็นเฉพาะข้อมูล $\tau \le t$
3. **Train-Fold Only Scaling**: Fit `FoldFeatureScaler` เฉพาะสถานีใน training fold ของ `GroupKFold(cv=3)`

---

## 3. แผนภาพสถาปัตยกรรม (System Architecture)

```mermaid
flowchart TD
    subgraph StaticBranch ["1. Static Terrain Context (DEM 30m)"]
        Xstat["X_stat: (B, 8)"]
        SVSN["Static VSN -> v_stat: (B, d=64) + w_stat"]
        CS["GRN_cs -> c_s (VSN Context)"]
        CE["GRN_ce -> c_e (Static Enrichment)"]
        Xstat --> SVSN
        SVSN --> CS
        SVSN --> CE
    end

    subgraph TemporalBackbone ["2. Dynamic VSN + Parallel Causal Dilated TCN"]
        Xdyn["X_dyn || obs_mask: (B, T=17, C_dyn+1)"]
        DVSN["Dynamic VSN conditioned on c_s -> v_dyn: (B, T, 64) + w_dyn(t)"]
        TCN["3x Residual Causal Dilated 1D-TCN Blocks (d=1, 2, 4)<br/>GroupNorm + SiLU + Dropout + Channel Dropout1d"]
        GateTCN["Gated Skip: LayerNorm(v_dyn + GLU(h_tcn)) -> h_local"]
        Enrich["Static Enrichment GRN(h_local, c_e) -> h_enriched: (B, T, 64)"]
        Xdyn --> DVSN
        CS --> DVSN
        DVSN --> TCN --> GateTCN --> Enrich
        CE --> Enrich
    end

    subgraph DualReadout ["3. Dual Multi-Scale Readout & Non-Crossing Quantile Head"]
        IMHA["Interpretable 4-Head Attention (Shared W_V)<br/>Query = t=T-1, Masked by obs_mask -> h_imha"]
        PatchEnc["Causal Temporal Patch Encoder (patch=3, stride=2 -> P=8 patches)<br/>2x Pre-LN NaN-Safe Causal Transformer Blocks -> h_patch_last"]
        Fuse["Concat(h_last, h_imha, h_patch) -> Fusion GRN(3d -> d, c_e)"]
        Head["Non-Crossing Quantile Head [P10, P50, P90]<br/>(Default: Pinball Loss | Override: Tweedie / Hybrid)"]
        Enrich --> IMHA --> Fuse
        Enrich --> PatchEnc --> Fuse
        GateTCN --> Fuse
        CE --> Fuse
        Fuse --> Head
    end
```

---

## 4. สูตรคณิตศาสตร์ขององค์ประกอบหลัก (Mathematical Formulation)

### 4.1 Causal Temporal Patching & NaN-Safe Masked Attention
จากลำดับ $H \in \mathbb{R}^{B \times T \times d}$ (`T = 17` ที่ cadence 3 ชม. = 48 ชม.) ทำ left-pad เพื่อให้ patch สุดท้ายสิ้นสุดที่ $t = T - 1$ พอดี แล้วสกัด $P = \lfloor(T + p_{\text{pad}} - L_p)/S_p\rfloor + 1$ patches (`L_p = 3` = 9 ชม., `S_p = 2` = 6 ชม. → $P = 8$ patches):
$$Z_p = \text{MLP}_{\text{patch}}\!\Big(\text{Flatten}(H_{p})\Big) + E_{\text{pos}}[p] \in \mathbb{R}^{B \times d}$$
สร้าง causal-valid mask $M_{b,i,j} = \mathbb{I}(j \le i) \wedge \mathbb{I}(\max_{\tau \in \text{patch } j} m_{b,\tau} > 0.5)$ พร้อม fallback บนแนวทแยง $M_{b,i,i} = 1$ หากทุก patch ก่อนหน้าเป็น missing เพื่อรับประกันว่า $\text{softmax}$ ไม่มีทางเกิด `NaN` แม้ 16 ชั่วโมงแรกจะถูกเมฆบังทั้งหมด:
$$\text{Attn}(Q, K, V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_h}} + \log M\right) V$$

### 4.2 Dual Multi-Scale Fusion & Non-Crossing Quantiles
รวมตัวแทน 3 ระดับเวลา: สถานะปัจจุบัน $h_{\text{last}}$, ความสนใจระดับรายชั่วโมง $h_{\text{imha}}$, และความสนใจระดับกลุ่ม 9 ชั่วโมง $h_{\text{patch}}$:
$$z = \text{GRN}_{\text{fuse}}\!\Big([h_{\text{last}} \,\|\, h_{\text{imha}} \,\|\, h_{\text{patch}}],\; c_e\Big) \in \mathbb{R}^{B \times d}$$
$$\hat{y}_{0.10} = \text{Softplus}(u_0), \quad \hat{y}_{0.50} = \hat{y}_{0.10} + \text{Softplus}(u_1), \quad \hat{y}_{0.90} = \hat{y}_{0.50} + \text{Softplus}(u_2)$$

---

## 5. งบประมาณพารามิเตอร์และค่าเริ่มต้นการฝึกสอน

| Preset | `d_model` | `d_vsn` | `patch_layers` | Params (โดยประมาณ) | ขนาด Checkpoint (fp32) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `compact` | 48 | 24 | 1 | ~210k | ~0.85 MB |
| **`base` (Default)** | **64** | **32** | **2** | **~370k – 420k** | **~1.5 – 1.7 MB** |
| `large` | 96 | 48 | 2 | ~790k | ~3.2 MB |

- **Default Regime**: `Single 24h` (ข้าม Day/Night โดยอัตโนมัติเพื่อประหยัดเวลา GPU ~55%; เพิ่ม `--include-day-night` ได้)
- **Optimizer & Reg**: `AdamW(lr=1e-3, weight_decay=2e-2)`, Warmup + Cosine LR, `grad_clip=0.5`, `dropout=0.18`, `channel_dropout=0.072`, `step_dropout=0.10`, `input_noise=0.02`, `patience=8`
- **Built-in Explainability** (`return_explain=True`): `static_vsn_weights`, `dynamic_vsn_weights`, `temporal_attention`

---

## 6. เอกสารอ้างอิง (Verified References)
1. **TFT**: Lim, B., et al. (2021). *Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting*. IJF, 37(4), 1748–1764. arXiv:1912.09363.
2. **PatchTST**: Nie, Y., Nguyen, N. H., Sinthong, P., & Kalagnanam, J. (2023). *A Time Series is Worth 64 Words: Long-term Forecasting with Transformers*. ICLR 2023. arXiv:2211.14730.
3. **TCN**: Bai, S., Kolter, J. Z., & Koltun, V. (2018). *An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling*. arXiv:1803.01271.
