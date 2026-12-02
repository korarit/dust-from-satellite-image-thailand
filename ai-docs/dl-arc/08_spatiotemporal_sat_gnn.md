# 08. Spatio-Temporal Satellite Context GNN (`ST-SatGNN`)

> **สถานะเอกสาร**: Architecture Concept & Engineering Specification (Next-Gen v2 — Implemented in `src/models/dl/spatiotemporal_gnn.py`)  
> **เป้าหมาย**: ทลายเพดานความแม่นยำของโมเดลจุดเดียว (`Single-Station`) ด้วยการสร้าง **Spatio-Temporal k-NN Satellite Graph** บน `unified_pm25_matrix.parquet` โดยตรง เพื่อจับการเคลื่อนที่ของกลุ่มหมอกควัน (Upwind Smoke Plume Transport) และการกักฝุ่นในแอ่งภูเขาระยะ `20 – 250 km` ภายใต้กฎเหล็ก **Zero Neighbor Target Leakage** (ไม่ใช้ค่า PM2.5 ของสถานีเพื่อนบ้านแม้แต่ตัวเดียว!)  
> **งบประมาณพารามิเตอร์**: **~340k – 460k parameters** (`base` preset: `d_model=96, K=6, L=4`) (~1.5 – 1.8 MB fp32)  
> **สคริปต์รัน**: `scripts/dl/run_08_spatiotemporal_gnn.py` | **Script กลาง**: `scripts/benchmark_dl_v2.py --models 08`

---

## 1. แรงจูงใจทางฟิสิกส์ (Why Spatial Context Matters for Thailand PM2.5)

โมเดล v1 ทุกตัว (ทั้ง Core-4 ML และ DL `01–04`) มองเห็นเพียงเส้นเวลาของสถานีเดียวกับค่าเฉลี่ย `3×3` (~6 กม.) และ `rad3` (~14 กม.) ซึ่งยังไม่สามารถมองเห็นปรากฏการณ์ระดับภูมิภาคที่สำคัญในประเทศไทยได้:
1. **การพัดพากลุ่มควันข้ามจังหวัดและข้ามแดน (Mesoscale Plume Advection)**: กลุ่มควันจากจุดความร้อนทางตอนเหนือ/ตะวันตก (เช่น เชียงราย–พม่า–ลาว หรือฝั่งกัมพูชา) ใช้เวลา 6–24 ชั่วโมงในการพัดพาข้ามระยะทาง 50–250 กม. เข้าสู่แอ่งเชียงใหม่–ลำปาง และภาคกลาง
2. **ความเปรียบต่างระหว่างสันเขากับแอ่งหุบเขา ($\Delta \text{elev}$)**: สัญญาณ IR ของสถานีบนพื้นที่สูงรอบข้างเทียบกับแอ่งต่ำช่วยบ่งชี้ความหนาของชั้นอุณหภูมิผกผัน (Thermal Inversion Layer)
3. **Zero Neighbor Target Leakage (ยังคงใช้ได้กับพื้นที่ไร้สถานีและกลางทะเล)**:
   - โหนดเพื่อนบ้านส่งผ่าน **เฉพาะสัญญาณดาวเทียม IR และสภาพอากาศย้อนหลัง** ที่ `[t-24h, t-12h, t-6h, t]` พร้อมเวกเตอร์เรขาคณิตของเส้นเชื่อม — **ห้ามส่งค่า `observed_pm25` ของเพื่อนบ้านโดยเด็ดขาด**
   - เมื่อพยากรณ์บนกริดที่ไม่มีสถานีหรือกลางทะเล สามารถ query พิกัดกริดดาวเทียมรอบข้างได้ทันที และหากพิกัดใดไม่มีเพื่อนบ้าน valid เลย (`nbr_valid == 0`), **Zero-Initialized Spatial Residual Gate** จะปิดแขนง spatial ให้เป็น `0.0` อัตโนมัติ (fallback กลับไปใช้ Self-Station 48h TCN อย่างปลอดภัย)

---

## 2. โครงสร้างกราฟแบบ RAM-Safe (`SpatioTemporalGraphIndex`)

แทนที่จะสร้าง 4D Tensor ขนาดหลาย GB ใน RAM, ระบบใช้ตารางดัชนี `int32` แบบเดียวกับ `CausalTimelineIndex`:
- ค้นหา $K = 6$ พิกัดรอบข้างที่ใกล้ที่สุดภายในรัศมี `max_dist_km = 250 km` (ตัดตัวเองออก) ด้วย `scipy.spatial.cKDTree` บนพิกัด `utm_x, utm_y` (fallback `lat, lon`)
- สำหรับแต่ละแถว $(i, t)$ และแต่ละเพื่อนบ้าน $k \in \{1..K\}$, ค้นหาดัชนี causal observation ที่ใกล้ที่สุด ณ 4 ช่วงเวลา $L = \{t-24\text{h}, t-12\text{h}, t-6\text{h}, t\}$ โดยบังคับเงื่อนไข $t_{\text{nbr}} \le t$ อย่างเคร่งครัด (`tolerance = 1.5h`)
- **Edge Geometry Vector** $e_{i,k} \in \mathbb{R}^6$:
  $$e_{i,k} = \left[\frac{\Delta x}{R_{\max}},\; \frac{\Delta y}{R_{\max}},\; \frac{d_{i,k}}{R_{\max}},\; \sin(\theta_{i,k}),\; \cos(\theta_{i,k}),\; \text{clip}\!\left(\frac{\text{elev}_k - \text{elev}_i}{1000}, -3, 3\right)\right]$$
- **การใช้หน่วยความจำสำหรับ 311,372 แถว**: `nbr_indices (N, 6, 4)` (`int32`, ~30 MB) + `nbr_mask (N, 6, 4)` (`float32`, ~30 MB) + `station_edge_feat` (~1.3 MB) ≈ **~61 MB รวมทั้งหมด**

---

## 3. แผนภาพสถาปัตยกรรม (System Architecture)

```mermaid
flowchart TD
    subgraph SelfBranch ["1. Self-Station 48h Causal Temporal Encoder"]
        Xdyn["Self X_dyn || obs_mask: (B, T=17, C_dyn+1)"]
        TCN["1x1 Stem + 3x Causal Dilated 1D-TCN (d=1, 2, 4)<br/>GroupNorm + SiLU + Dropout + Channel Dropout1d"]
        Pool["Concat(h_last, MaskedTemporalAttentionPool) -> self_proj -> h_self: (B, d=96)"]
        Xdyn --> TCN --> Pool
    end

    subgraph SpatialBranch ["2. Upwind Neighbor Satellite Encoder (K=6, L=4, ZERO Target PM2.5)"]
        Xnbr["Neighbor Satellite IR/Weather at (t-24h, t-12h, t-6h, t)<br/>X_nbr || nbr_mask: (B, K=6, L=4, C_dyn+1)"]
        NMLP["Shared Neighbor Temporal MLP -> h_nbr: (B, K=6, d=96)"]
        Edge["Relative Edge Geometry e_ik: (B, K=6, 6)<br/>[dx, dy, dist, sin_az, cos_az, d_elev]"]
        GAT["Edge-Conditioned Multi-Head Spatial Attention (GATv2-style, 4 heads)<br/>Query=h_self, Key/Value=[h_nbr || EdgeMLP(e_ik)] -> h_sp, sp_attn"]
        Xnbr --> NMLP --> GAT
        Edge --> GAT
        Pool --> GAT
    end

    subgraph FusionHead ["3. Zero-Init Spatial Gate + Static PLR-FiLM + Quantile Head"]
        Gate["Gated Residual: h_st = LayerNorm(h_self + tanh(W_g[h_self || h_sp]) * h_sp)"]
        Stat["Static DEM X_stat (B, 8) -> PLR(sigma=0.3) -> MLP -> Bounded FiLM (gamma, beta)"]
        FiLM["z = (1 + tanh(gamma)) * h_st + beta -> Post-MLP"]
        Head["Non-Crossing Quantile Head [P10, P50, P90]<br/>(Default: Pinball Loss | Override: Tweedie / Hybrid)"]
        Pool --> Gate
        GAT --> Gate
        Gate --> FiLM
        Stat --> FiLM
        FiLM --> Head
    end
```

---

## 4. สูตรคณิตศาสตร์ของ Edge-Conditioned Spatial Attention

กำหนดสถานะของจุดเป้าหมาย $h_{\text{self}} \in \mathbb{R}^{B \times d}$, ตัวแทนเพื่อนบ้าน $h_{\text{nbr}, k} \in \mathbb{R}^{B \times d}$, และเวกเตอร์เรขาคณิต $e_{i,k} \in \mathbb{R}^6$:
$$u_{i,k} = \big[h_{\text{nbr}, k} \;\|\; \text{MLP}_{\text{edge}}(e_{i,k})\big] \in \mathbb{R}^{B \times 2d}$$
$$Q = W_Q h_{\text{self}}, \qquad K_k = W_K u_{i,k}, \qquad V_k = W_V u_{i,k}$$
$$\alpha_{i,k}^{(h)} = \text{softmax}_k\!\left(\frac{\langle Q^{(h)}, K_k^{(h)}\rangle}{\sqrt{d_h}} + \log v_{i,k}^{\text{safe}}\right), \qquad h_{\text{sp}} = \mathbb{I}\!\left(\sum_k v_{i,k} > 0\right) \cdot W_O \left(\bigoplus_{h=1}^H \sum_{k=1}^K \alpha_{i,k}^{(h)} V_k^{(h)}\right)$$
ผสานกลับเข้าสู่สถานะของสถานีเป้าหมายด้วย **Zero-Initialized Spatial Residual Gate** (ทำให้ Epoch 0 เริ่มจาก Self-Station TCN แล้วค่อยเปิดรับสัญญาณเพื่อนบ้านเมื่อลด Val MAE ได้จริง):
$$h_{\text{st}} = \text{LayerNorm}\!\Big(h_{\text{self}} + \tanh\!\big(W_g [h_{\text{self}} \,\|\, h_{\text{sp}}]\big) \odot h_{\text{sp}}\Big)$$

---

## 5. งบประมาณพารามิเตอร์ การจัดการ RAM และสูตรการฝึกสอน

| Preset | `d_model` | `K` neighbors | `L` lags | Params (โดยประมาณ) | ขนาด Checkpoint (fp32) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `compact` | 64 | 6 | 4 | ~190k | ~0.76 MB |
| **`base` (Default)** | **96** | **6** | **4** | **~360k – 430k** | **~1.5 – 1.7 MB** |
| `large` | 128 | 6 | 4 | ~640k | ~2.6 MB |

- **Default Regime**: `Single 24h` | **Loss**: `pinball` (`P10/P50/P90`)
- **Optimizer & Regularization**: `AdamW(lr=1e-3, weight_decay=2e-2)`, `dropout=0.20`, `channel_dropout=0.08`, `step_dropout=0.10`, **`nbr_dropout=0.15`** (สุ่มปิดเพื่อนบ้านบางจุดระหว่างเทรน เพื่อบังคับไม่ให้พึ่งพาสถานีใดสถานีหนึ่งและให้ทนทานต่อกรณีเพื่อนบ้านหาย), `input_noise=0.02`, `patience=7`
- **Colab RAM Optimization (Commit `819b196`)**: เลื่อนการสร้าง `oot_dyn_s`/`oot_ds` ไปทำหลังจบเทรนและปิด `train_loader` + ปล่อย `tr_dyn_s` แล้ว (แนะนำ `--num-workers 2`)
- **Built-in Explainability** (`return_explain=True`): `temporal_attention (B, 17)`, `spatial_attention (B, K)` (ดูได้ว่าสถานีต้นลมทิศไหนมีอิทธิพลต่อ PM2.5 ที่จุดเป้าหมายมากที่สุด), `film_gamma`, `film_beta`

---

## 6. เอกสารอ้างอิง (Verified References)
1. **GATv2**: Brody, S., Alon, U., & Yahav, E. (2022). *How Attentive are Graph Attention Networks?* ICLR 2022. arXiv:2105.14491.
2. **PM2.5-GNN (Physics-Guided Spatio-Temporal PM2.5 Graph)**: Wang, S., Li, Y., Zhang, J., Meng, Q., Meng, L., & Gao, F. (2020). *PM2.5-GNN: A Domain Knowledge Enhanced Graph Neural Network For PM2.5 Forecasting*. ACM SIGSPATIAL 2020. arXiv:2002.12898.
3. **Graph WaveNet**: Wu, Z., Pan, S., Long, G., Jiang, J., & Zhang, C. (2019). *Graph WaveNet for Deep Spatial-Temporal Graph Modeling*. IJCAI 2019. arXiv:1906.00121.
