# การพยากรณ์ความเข้มข้นของฝุ่นละออง PM2.5 และ PM10 เชิงพื้นที่ความละเอียดสูงระดับประเทศด้วยรังสีอินฟราเรดจากดาวเทียม Himawari-9 และพลศาสตร์ความกดอากาศหลากทิศทาง
## (Multi-Resolution Himawari-9 Infrared Radiance & Directional Atmospheric Dynamics for Real-Time Surface PM2.5 & PM10 Nowcasting in Thailand)

<p align="center">
  <img src="outputs/pm25/maps/nowcast_pm25_2km.png" alt="แผนที่ผลการทำนาย PM2.5 ระดับชาติความละเอียด 2 กม." width="48%" />
  <img src="outputs/pm10/maps/nowcast_pm10_2km.png" alt="แผนที่ผลการทำนาย PM10 ระดับชาติความละเอียด 2 กม." width="48%" />
</p>
<p align="center"><em>(ซ้าย: แผนที่ Nowcast PM2.5 ความละเอียด 2 กม. | ขวา: แผนที่ Nowcast PM10 ความละเอียด 2 กม. ครอบคลุมทั่วประเทศไทย)</em></p>

<p align="center">
  <a href="https://github.com/korarit/dust-from-satellite-image-thailand/blob/main/LICENSE"><img src="https://img.shields.io/badge/สัญญาอนุญาต-MIT-blue.svg" alt="License"></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" alt="Python"></a>
  <a href="https://registry.opendata.aws/noaa-himawari/"><img src="https://img.shields.io/badge/ดาวเทียม-Himawari--9%20AHI%20(5%20Core%20Bands)-orange" alt="Himawari-9"></a>
  <a href="https://spacedata.copernicus.eu/"><img src="https://img.shields.io/badge/ภูมิประเทศ-Copernicus%20GLO--30%20(30m)-darkgreen" alt="Copernicus DEM"></a>
  <a href="#ตารางเปรียบเทียบผลการทดลองหลัก-master-benchmark-leaderboard"><img src="https://img.shields.io/badge/การทดลองเปรียบเทียบกริด-500m%20|%201km%20|%202km%20|%203km-purple" alt="Multi-Resolution"></a>
  <a href="#ความถูกต้องทางวิทยาศาสตร์และป้องกัน-data-leakage"><img src="https://img.shields.io/badge/มลพิษเป้าหมาย-PM2.5%20%26%20PM10-red" alt="Dual Pollutant"></a>
  <a href="#ความถูกต้องทางวิทยาศาสตร์และป้องกัน-data-leakage"><img src="https://img.shields.io/badge/การตรวจสอบข้อมูล-Zero%20Spatial%20Leakage%20(KD--Tree)-success" alt="Integrity"></a>
</p>

---

## บทคัดย่อเชิงวิชาการ (Abstract)

วิกฤตการณ์มลพิษทางอากาศจากฝุ่นละอองขนาดไม่เกิน 2.5 ไมครอน ($\text{PM}_{2.5}$) และฝุ่นละอองขนาดไม่เกิน 10 ไมครอน ($\text{PM}_{10}$) ในประเทศไทยและภูมิภาคเอเชียตะวันออกเฉียงใต้มีลักษณะผันผวนตามฤดูกาลและมีข้อจำกัดอย่างยิ่งจากความเบาบางของสถานีตรวจวัดภาคพื้นดิน ขณะเดียวกันแบบจำลองทำนายฝุ่นที่พึ่งพาค่าความลึกเชิงแสงของละอองลอย (AOD) ในช่วงคลื่นแสงที่ตามองเห็น (Visible Spectrum) ประสบปัญหาบอดสนิทในช่วงเวลากลางคืนและเมื่อมีเมฆหรือหมอกควันหนาทึบ

งานวิจัยนี้นำเสนอโครงร่างการพยากรณ์ค่าฝุ่นแบบปัจจุบันทันด่วน (Real-Time Nowcasting) ที่ผสานหลักการทางฟิสิกส์บรรยากาศเข้ากับปัญญาประดิษฐ์ เพื่อประเมินความเข้มข้นของทั้ง **$\text{PM}_{2.5}$** (ฝุ่นละเอียดจากการเผาไหม้และหมอกควันชีวมวล) และ **$\text{PM}_{10}$** (ฝุ่นหยาบจากการฟุ้งกระจาย หน้าดิน และแร่ธาตุ) ภาคพื้นดินอย่างต่อเนื่องตลอด 24 ชั่วโมงครอบคลุมทั่วประเทศไทย บนสถาปัตยกรรมฟีเจอร์แกนหลักที่สะอาดบริสุทธิ์ **45 ฟีเจอร์ (Clean 45 Feature Schema: 42 physical + 3 quality-mask)** โดยไม่มีการจำลองหรือ Mock ค่าใดๆ ทั้งสิ้น

> **สคีมาปัจจุบันใน `src/features/feature_matrix_builder.py`**: `SAT_BT 5 + BTD 4 + Texture 12 (3×3 + rad3-7×7) + Temporal-rate 2 + Pressure 8 + Humidity 3 + Topo 8 + Aux 3 (temporal_delta_valid, imputed_flag, cloud_occluded_flag) = 45`; Solar/Time/Coriolis เป็น **META ONLY** ไม่ป้อนเข้าโมเดล — และชุดต่อยอด **`full_ecmwf` (สูงสุด 55 ฟีเจอร์)** ปลดล็อกตัวแปรบรรยากาศ Open-Meteo ECMWF IFS (`temp_2m_c`, `dewpoint_2m_c`, `wind_speed_10m`, `wind_u10`, `wind_v10`, `precip_mm`, `cloud_cover_pct`, `blh_m`) พร้อมฟีเจอร์อนุพันธ์ (`dewpoint_depression`, `bt13_minus_t2m`)

ระบบรองรับสถาปัตยกรรมชุดฟีเจอร์ 3 รูปแบบ (**Multi-Tier Feature Suites**):
1. **Model 1: Pure Satellite Suite (`pure_satellite`, 34 ฟีเจอร์)**: สถาปัตยกรรมดาวเทียมเพียว ทำงานได้โดยไม่ต้องพึ่งพาสถานีตรวจวัดอากาศภาคพื้นดิน เหมาะสำหรับพื้นที่ห่างไกล ทะเล นอกชายฝั่ง (Offshore & Maritime) และการติดตามหมอกควันข้ามแดน
2. **Model 2: Full Multimodal Suite (`full`, 45 ฟีเจอร์)**: สถาปัตยกรรมพหุรูปแบบ ผสานคลื่นรังสีดาวเทียมเข้ากับเวกเตอร์ความต่างความกดอากาศ 4 ทิศทาง (เหนือ, ใต้, ตะวันออก, ตะวันตก) และความชื้นสัมพัทธ์ พร้อมกลไกป้องกันการรั่วไหลของข้อมูล (Zero Spatial Leakage: KD-Tree Exclusion แบบ per-resolution)
3. **Model 3: Extended ECMWF Atmospheric Suite (`full_ecmwf`, สูงสุด 55 ฟีเจอร์ — รองรับทั้ง `dl_v1` และ `dl_v2`)**: ใช้ฐานอากาศ ECMWF IFS 9 km แบบไร้ช่องโหว่แทน HII พร้อมปลดล็อกลม 10m, ฝนชะล้างฝุ่น, อุณหภูมิ/จุดน้ำค้าง, เมฆ, BLH และดัชนีอุณหภูมิผกผัน (`bt13_minus_t2m`)

งานนี้ใช้ชุด **5 แถบคลื่นอินฟราเรดแกนหลัก (Core 5 IR Bands: B07, B10, B11, B13, B15)** จากเซนเซอร์ **Advanced Himawari Imager (AHI)** บนดาวเทียมอุตุนิยมวิทยา **Himawari-9** พร้อมสถาปัตยกรรม **Station-Centric Streaming Extraction (0 MB Persistent Raw Disk Footprint)** ที่ดึงข้อมูลเฉพาะพิกัดสถานีจริงสำหรับการฝึกสอน และคำนวณพลศาสตร์การเปลี่ยนแปลงตามความถี่จริงของดาวเทียม (**Cadence Dynamics**: $\Delta_{\text{cad}} T_{b,13}$, $\Delta_{\text{cad}} BTD_{15,13}$ และอัตราการเปลี่ยนแปลงต่อชั่วโมง $\dot{T}_{b,13}, \dot{BTD}_{15,13}$) พร้อมแบบจำลองความสูงภูมิประเทศ **Copernicus DEM 30m** จาก AWS S3 Open Data แท้ 100% พร้อมระบบ Auto-Seeding ไปยัง External Storage/Google Drive (`--dir-data`)

ในการทดลองเปรียบเทียบผลกระทบของขนาดกริดเชิงพื้นที่ 4 ระดับ (**500 เมตร, 1 กิโลเมตร, 2 กิโลเมตร, และ 3 กิโลเมตร**) ระบบใช้เอนจิน **Multi-Resolution Topographic Downscaling** ปรับคำนวณสเกล TPI ($R = 3 \times \text{resolution}$), Local Relief, Fractal Roughness Scaling, และ PSF Texture Variance แยกตามความละเอียดจริงในแต่ละกริด

การฝึกสอนครอบคลุมทั้งฝั่ง **Machine Learning Ensemble** (ชุด 7–9 อัลกอริทึม + **Core-4 Trees**: XGBoost, LightGBM, Extra Trees, Random Forest รวมด้วย NNLS Stacking), ฝั่ง **Deep Learning v1 (48h Causal Sequence)** (**TFT-Lite**, **Physics-Gated Temporal IR-Net**, **iTransformer**, **TabM**), และฝั่ง **Next-Gen v2** (**Temporal IR-Net Pinball/Hybrid**, **VSN-TCN-Patch Hybrid**, **Cloud-Gated Selective-SSM/GRU + VSN**, **48h Causal Lag-Enriched GBDT**, และ **Spatio-Temporal Satellite GNN (`ST-SatGNN`)** รวมด้วย Hybrid DL + Lag-GBDT Meta-Stack) โดยประเมินผลอย่างเคร่งครัดด้วย **GroupKFold (แยกสถานีอิสระ)** ควบคู่ **Strict Out-of-Time ปี 2026 (`>= 2026-01-01`)** บนข้อมูลจริงระดับประเทศของกรมควบคุมมลพิษ Air4Thai (`n_train = 311,372`, `n_oot = 157,462`, 187 สถานี OOT) ผลล่าสุดรอบ **`2026-12-05`** แสดงให้เห็นว่า **`Hybrid DL + Lag-GBDT NNLS (pure_satellite, Day/Night Split)`** ทำสถิติ OOT MAE ต่ำสุดที่ **`6.187 µg/m³`** ($R^2 = 0.6743$, Pearson $r = 0.8252$, AQI Accuracy `61.19%`) โดยโมเดลเดี่ยวดาวเทียมล้วนดีสุดคือ **`05. VSN-TCN-Patch`** (`MAE 6.337`) และ **`08. ST-SatGNN`** (`MAE 6.355`) ขณะที่ชุด **`full`** ทำ OOT MAE **`6.340 µg/m³`** ($R^2 = 0.6801$, Pearson $r = 0.8339$, High-Risk Recall **`77.55–78.12%`**) เหนือกว่า Core-4 ML Trees (`MAE 7.618`, $R^2 = 0.5146$) ถึง **`-1.278` ถึง `-1.431 µg/m³` (~17–19%)** พร้อมผ่านการวิเคราะห์ **DL Explainability (GradientSHAP + Intrinsic VSN/Attention/FiLM + PFI/Ablation)** ครบทั้ง 54 runs ยืนยันความสอดคล้องทางฟิสิกส์บรรยากาศ 100%

---

## จุดเด่นและสมมติฐานทางวิทยาศาสตร์ (Key Scientific Contributions)

1. **การตรวจวัดฝุ่นด้วยฟิสิกส์คลื่นอินฟราเรดตลอด 24 ชั่วโมง (24/7 Day-and-Night IR Physics)**:
   ก้าวข้ามข้อจำกัดของ AOD แสงธรรมชาติ โดยใช้ความต่างอุณหภูมิความสว่าง (Brightness Temperature Difference - BTD) ระหว่าง 5 ช่องสัญญาณอินฟราเรดหลัก เพื่อตรวจจับทั้งฝุ่นหยาบ ($\text{PM}_{10}$) และฝุ่นละเอียด ($\text{PM}_{2.5}$):
   - **Split-Window BTD ($\text{BTD}_{15-13}$)**: $\text{BTD}_{15-13} = T_{b}(12.4\,\mu\text{m}) - T_{b}(10.4\,\mu\text{m})$ ตรวจจับการดูดกลืนรังสีของอนุภาคซิลิเกต ดิน ฝุ่นละอองแร่ธาตุ และละอองลอยออกจากไอน้ำ (Ackerman, 1997; Prata, 1989)
   - **WMO Dust RGB Red Index ($R_{\mathrm{dust}}$)**: สเกลค่า $\text{BTD}_{15-13}$ จาก $-4.0\,\text{K}$ ถึง $+2.0\,\text{K}$ สู่ช่วง $[0, 1]$ ตามมาตรฐาน WMO สำหรับตรวจจับมวลฝุ่นหนาแน่น (Lensky & Rosenfeld, 2008)
    - **Biomass Hotspot Contrast ($\text{BTD}_{13-07}^{\mathrm{corr}}$)**: $\text{BTD}_{13-07}^{\mathrm{corr}} = [T_b(10.4\,\mu\text{m}) - T_b(3.9\,\mu\text{m})] + 12.0\cos(SZA)\mathbb{I}_{\mathrm{day}}$ ($SZA < 85^\circ$) ตรวจจับความเปรียบต่างจุดความร้อนไฟป่าและการเผาชีวมวลตามกฎของวีน พร้อมแก้แสงอาทิตย์กลางวันแล้ว drop SZA/is_day ออกจาก training (META ONLY) (Wooster et al., 2005)
   - **Lower Water Vapor & Stability Proxy ($\text{BTD}_{13-10}$)**: $\text{BTD}_{13-10} = T_b(10.4\,\mu\text{m}) - T_b(7.3\,\mu\text{m})$ ทำหน้าที่เป็นตัวแทนความชื้นโทรโพสเฟียร์ชั้นล่างและสภาวะอุณหภูมิผกผัน (Thermal Inversion Capping) ชดเชยการขาดสถานีวัดอากาศภาคพื้นดิน (Che et al., 2019; Zhang et al., 2020)
   - **SO₂ & Secondary Aerosol Index ($\text{BTD}_{13-11}$)**: $\text{BTD}_{13-11} = T_{b}(10.4\,\mu\text{m}) - T_{b}(8.6\,\mu\text{m})$ ตรวจจับหมอกควันและสารประกอบซัลเฟต แทนที่ช่อง B14 เดิมอย่างไร้รอยต่อ (Strabala et al., 1994)
    - **Cadence Dynamics & Hourly Rates (rates-only)**: คำนวณความแปรผันของ $T_{b,13}$ และ $BTD_{15-13}$ ตามช่วงเวลา Cadence จริง ($\Delta_{\text{cad}}$) แต่ป้อนโมเดลเฉพาะอัตราต่อชั่วโมง ($\dot{T}_{b,13}, \dot{BTD}_{15,13}$ ในหน่วย $\mathrm{K}/\mathrm{hr}$ + mask `temporal_delta_valid`) เพื่อเลี่ยง collinearity
    - **Spatial Texture Matrices (12 ฟีเจอร์)**: ค่า mean/std (+min/max เฉพาะ B13) ในหน้าต่าง $3 \times 3$ (~6×6 km) และ mean/std ในหน้าต่าง rad3-$7 \times 7$ (~14×14 km) (`*_diff_*` ตัดออกเพราะ collinear) เพื่อแยกแยะม่านหมอกควันฝุ่นละอองออกจากขอบเมฆทั่วไป

2. **สถาปัตยกรรมโมเดลคู่ (Dual Model Architectures)**:
    - **Model 1 (Pure Satellite Suite - 34 ฟีเจอร์)**: ตัดข้อมูลเซนเซอร์ภาคพื้นดินออกทั้งหมด พึ่งพาเฉพาะ 5 Core IR Bands, BTDs (รวม B07 แก้แสงอาทิตย์), Texture 12, Cadence rates 2, Copernicus DEM Topo 8, masks 3, Solar Geometry เป็น META ONLY เพื่อให้โมเดลสามารถพยากรณ์ครอบคลุมพื้นที่ทางทะเล นอกชายฝั่ง และประเทศเพื่อนบ้านได้ 100%
    - **Model 2 (Full Multimodal Suite - 45 ฟีเจอร์ = 42 physical + 3 masks)**: เสริมพลังด้วยข้อมูลโทรมาตรความกดอากาศ 4 ทิศทาง 8 ฟีเจอร์ ($\Delta P_{NS}, \Delta P_{EW}, \|\nabla P\|$, IDW $p=1.0$) + ความชื้น 3 ฟีเจอร์ ($\|\nabla RH\|$) จากเครือข่าย สสน. (HII) สำหรับพื้นที่ในแผ่นดินที่มีเครือข่ายสถานีตรวจวัดหนาแน่น

3. **สถาปัตยกรรม Station-Centric Streaming และการป้องกัน Data Leakage**:
   - **สกัดเฉพาะพิกัดสถานีแบบ On-the-Fly**: แทนที่จะโหลดและเก็บภาพราสเตอร์เต็มประเทศ 276,000 พิกเซล (4.37 TB) ระบบสกัดเฉพาะพิกัดสถานีจริง (~170–618 แห่ง) และลบราสเตอร์ดิบทิ้งทันที (`cleanup_raw=True`) ทำให้ลดการใช้ดิสก์เหลือ 0 MB เหมาะสมอย่างยิ่งสำหรับ Google Colab
    - **KD-Tree Radial Exclusion (per-resolution: 3.0→3, 2.0→2, 1.0→1, 0.5→0.5 km)**: ตัดสถานีภายในรัศมีกริดออกอย่างเคร่งครัด แล้วประมาณค่าความกดอากาศภายนอก 4 ทิศทาง (IDW $p=1.0$, $w = 1/\max(d, 0.1)$) พร้อมคำนวณเวกเตอร์ความชัน $\|\nabla P\|$ (hPa/100 km) เพื่อจำลองสภาพอากาศปิด ลมสงบ

4. **Copernicus DEM 30m แท้ 100% พร้อมระบบ Auto-Seeding**:
   ดึงข้อมูลความสูงภูมิประเทศจาก AWS S3 Open Data (`s3://copernicus-dem-30m/`) โดยตรง พร้อมระบบ `seed_geo_if_needed()` คัดลอก Master Grid 2.0 km (276,317 เซลล์) และกระเบื้อง DEM ไปยังโฟลเดอร์ปลายทาง (`--dir-data` บน Google Drive) อัตโนมัติ ป้องกันปัญหาไฟล์สูญหาย

5. **การทดสอบเปรียบเทียบขนาดกริด 4 ระดับด้วย Multi-Resolution Downscaling**:
   แทนที่จะคัดลอกข้อมูลเดียวกัน ระบบใช้โมเดลฟิสิกส์ปรับสเกลธรณีสัณฐานวิทยาตามขนาดกริดจริง ($3\,\text{km}$, $2\,\text{km}$, $1\,\text{km}$, $500\,\text{m}$): ปรับรัศมีวงรอบของ TPI ($R = 3 \times \text{resolution}$), คำนวณ Fractal Relief Scaling $H(L)$, Hurst Roughness Scaling $\sigma_{\text{rough}}(L)$, และ Point Spread Function (PSF) Texture Variance เพื่อค้นหา Pareto Sweet Spot ทางวิทยาศาสตร์อย่างแท้จริง

6. **สถาปัตยกรรมชุดแบบจำลอง 7 ขุนพล และโหมด Fast Direct Training**:
    ผสานจุดเด่นของอัลกอริทึมต้นไม้ เคอร์เนล และกฎที่ตีความได้:
    - **LightGBM** (800 trees, lr 0.03, Tweedie $p=1.5$ ผ่าน YAML): ประมวลผลรวดเร็วแบบ Leaf-wise เหมาะสำหรับงานสตรีมมิ่งความเร็วสูง
    - **CatBoost** (800 iters, depth 6, Tweedie $p=1.5$): โครงสร้างสมมาตร (Oblivious Trees) จัดการความสัมพันธ์ที่ไม่เป็นเชิงเส้นของความกดอากาศ 4 ทิศทางได้ดีเยี่ยม
    - **XGBoost** (800 trees, depth 6, `reg:tweedie` $p=1.5$): ควบคุมความซับซ้อนของโมเดลด้วย Regularization และรักษาความสัมพันธ์เชิงฟิสิกส์
    - **Extra Trees** (300 trees, depth 16, sqrt): สุ่ม cut-point ขั้นสุด ต้านทาน pixel/sensor noise
    - **FIGS** (max_rules 20, max_trees 5): กฎ IF-ELSE จิ๋ว โปร่งใส ขนาด <50 KB
    - **Nystroem Ridge** (RBF, 120 components, α=10.0): เส้นโค้งต่อเนื่องถ่วงดุล tree step-functions
    - **Random Forest**: สุ่มแบ่งข้อมูล (Bagging) พร้อมออปติไมซ์ `n_estimators = 300` และ `max_features = 'sqrt'` แบบขนานเต็มทุกคอร์ CPU เพื่อลด Variance
    - **NNLS Stacking Meta-Learner (7 น้ำหนัก)**: ค้นหาน้ำหนักรวมโมเดลที่เหมาะสมที่สุดโดยจำกัดค่าน้ำหนักไม่ให้ติดลบ ($w_i \ge 0$, $\sum w = 1$, SLSQP + NNLS fallback, prune $< 0.02$)
    - **Fast Direct Mode (`cv = 1`)**: รองรับชุดข้อมูลขนาดใหญ่ (> 600k แถว) แสดงเวลาและตัวชี้วัดแบบ Real-Time ทุกโมเดล (production default `cv_splits: 5` แบบ GroupKFold)

---

## สถาปัตยกรรมระบบ (System Architecture)

```mermaid
flowchart TD
    subgraph DataSources ["1. การรวบรวมข้อมูลหลากมิติ (Data Ingestion)"]
        H9["ดาวเทียม Himawari-9 AHI (AWS S3 Open Data)<br>5 แถบคลื่นแกนหลัก: B07, B10, B11, B13, B15<br>Cadence: t, t - cadence-hours (จริง 100%)"]
        HII["โทรมาตรสภาพอากาศภาคพื้นดิน สสน. (HII)<br>ความกดอากาศบรรยากาศ และ ความชื้นสัมพัทธ์"]
        DEM["แบบจำลองความสูงภูมิประเทศ Copernicus DEM 30m (AWS Open Data)<br>Auto-Seeded Master Grid (276,317 cells) & DEM Tiles"]
        GT["สถานีตรวจวัดฝุ่นภาคพื้นดิน PCD Air4Thai & OpenAQ<br>การตรวจวัดฝุ่นจริงทั้ง PM2.5 และ PM10"]
    end

    subgraph FeatureEngineering ["2. วิศวกรรมฟีเจอร์และสตรีมมิ่ง (45 Clean Features = 42 Physical + 3 Masks)"]
        SatTab["Satellite Tabularizer / Station Streaming<br>• Core 5 IR BTs (B07, B10, B11, B13, B15)<br>• BTDs: 15-13, 13-07corr(+12cosSZA), 13-10, 13-11<br>• Temporal: rates/hr only 2 feats + temporal_delta_valid mask<br>• Texture 12: 3x3 + rad3-7x7 (diff excluded)<br>• Solar/Time/Coriolis META ONLY + Zero Disk Footprint"]
        DirPress["Directional Weather Engine (11 Feats: P8 + RH3)<br>• Exclusion per-res {3:3, 2:2, 1:1, 0.5:0.5} km, IDW p=1.0<br>• ความกดอากาศ 4 ทิศทาง (N, S, E, W)<br>• เวกเตอร์ความชัน: ||∇P|| hPa/100km, ΔP_NS, ΔP_EW<br>• ความชื้นสัมพัทธ์ และ ||∇RH||"]
        GridEng["Multi-Resolution Topographic Downscaling<br>พิกัดกริด UTM Zone 47N (EPSG:32647)<br>4 ระดับความละเอียด: 500m, 1km, 2km, 3km<br>Scale-Adapted TPI (R=3xres), Relief, Roughness & PSF Texture"]
    end

    subgraph ModelingSuite ["3. สถาปัตยกรรมโมเดลคู่ & ชุด 7 ขุนพล (Dual Architectures)"]
        subgraph Architectures ["สถาปัตยกรรมทางเลือก"]
            M1["Model 1: Pure Satellite Suite (34 Feats)<br>สำหรับพื้นที่ไร้สถานี / ทางทะเล / นอกชายฝั่ง"]
            M2["Model 2: Full Multimodal Suite (45 Feats)<br>ผสานความกดอากาศ 4 ทิศทางและความชื้น"]
        end
        subgraph Septet ["The Septet Ensemble"]
            LGB["LightGBM (Leaf-wise, Tweedie p=1.5)"]
            CAT["CatBoost (Oblivious, Tweedie p=1.5)"]
            XGB["XGBoost (Depth-wise, reg:tweedie p=1.5)"]
            ET["Extra Trees (300, sqrt)"]
            FIGS["FIGS (20 rules, 5 trees)"]
            NYS["Nystroem Ridge (RBF-120)"]
            RF["Random Forest (300 Trees, sqrt features)"]
            Meta["NNLS Stacking (7 weights, sum=1, SLSQP)"]
        end
    end

    subgraph EvaluationInference ["4. การประเมินผลและการพยากรณ์ปัจจุบัน (Evaluation & Nowcasting)"]
        CV["Fast Direct Training (cv=1) หรือ 5-Fold Spatial CV"]
        Map["แผนที่ความเข้มข้น PM2.5 และ PM10 แบบกริด 2 มิติทั่วประเทศ<br>(GeoTIFF, Parquet, Interactive HTML Map)"]
    end

    H9 --> SatTab
    HII --> DirPress
    DEM --> GridEng
    SatTab & GridEng --> M1
    SatTab & DirPress & GridEng --> M2
    M1 & M2 --> Septet
    LGB & CAT & XGB & ET & FIGS & NYS & RF --> Meta
    Meta --> CV --> Map
```

---

## ข้อมูลจำเพาะของเซนเซอร์ดาวเทียม (Himawari-9 AHI IR Band Specifications)

ระบบจัดสรรแถบคลื่นอินฟราเรดออกเป็น **5 แถบคลื่นแกนหลัก (Core 5 IR Bands)** สำหรับโมเดลระดับปฏิบัติการ และตัด 5 แถบคลื่นส่วนเกินเพื่อลดขนาดข้อมูลและป้องกันปัญหา Multicollinearity:

### 1. แถบคลื่นแกนหลัก 5 แบนด์ (Core 5 IR Bands for Dust Prediction)
| แถบคลื่น (Band) | ความยาวคลื่นกลาง ($\mu\text{m}$) | ความละเอียด Nadir | วัตถุประสงค์และการตรวจวัดทางอุตุนิยมวิทยาและฝุ่นละออง |
| :---: | :---: | :---: | :--- |
| **B07** | 3.9 | 2 km | Shortwave IR: **ตรวจจับจุดความร้อน (Hotspot)** ไฟป่า และการเผาชีวมวล ($BTD_{13-07}$) |
| **B10** | 7.3 | 2 km | Lower Water Vapor: **ไอน้ำโทรโพสเฟียร์ชั้นล่าง และเสถียรภาพบรรยากาศ** ($BTD_{13-10}$) |
| **B11** | 8.6 | 2 km | $\text{SO}_2$ & Cloud Phase: **การดูดกลืนของซัลเฟตและขนาดอนุภาคละอองลอย** ($BTD_{13-11}$) |
| **B13** | 10.4 | 2 km | Clean IR Window: **อุณหภูมิพื้นผิวโลก ($T_{\text{sfc}}$)**, สถิติเนื้อภาพ $3\times 3$, และ Temporal Tendency |
| **B15** | 12.4 | 2 km | Dirty IR Window: **Split-Window Dust Index ($BTD_{15-13}$)** และ WMO Dust RGB ($R_{\text{dust}}$) |

### 2. แถบคลื่นที่ตัดออกและเหตุผลทางฟิสิกส์ (Pruned Bands Justification)
| แถบคลื่น (Band) | ความยาวคลื่น | ระดับบรรยากาศ | เหตุผลทางฟิสิกส์ในการตัดออก |
| :---: | :---: | :---: | :--- |
| **B08** | 6.2 | โทรโพสเฟียร์ชั้นบน ($300 - 400\,\text{hPa}$) | ตรวจวัดลมกรดระดับ $9 - 12\,\text{km}$ บอดสนิทต่อฝุ่น $\text{PM}_{2.5}$ ผิวดิน |
| **B09** | 6.9 | โทรโพสเฟียร์ชั้นกลาง ($400 - 600\,\text{hPa}$) | ตรวจวัดไอน้ำระดับ $5 - 8\,\text{km}$ อยู่นอกชั้นขอบเขตบรรยากาศ |
| **B12** | 9.6 | สตราโทสเฟียร์ ($15 - 30\,\text{km}$) | ตรวจวัดโอโซนชั้นบน ไม่มีความสัมพันธ์กับมลพิษฝุ่นระดับผิวดิน |
| **B14** | 11.2 | Surface Window | มีสหสัมพันธ์เชิงเส้นกับ B13 เกิน $r = 0.998$ ซ้ำซ้อนทางฟิสิกส์ 100% |
| **B16** | 13.3 | เมฆชั้นสูง ($\text{CO}_2$ Band) | บรรยากาศทึบแสงสูง รังสีผิวโลกทะลุไม่ถึงดาวเทียม |

---

## ปริมาณข้อมูลดิบและการจัดการพื้นที่จัดเก็บ (Raw Data Volume & Storage Footprint)

ข้อมูลดิบทั้งหมดในกระบวนการเตรียมชุดข้อมูลฝึกสอน (**98–99% มาจากไฟล์ราสเตอร์ดาวเทียม Himawari-8/9 AHI Level-1b**) คำนวณจากขนาดไฟล์จริงของมาตรฐาน HSD 2 km (`550 × 5,500 px × 2 bytes + header = 6,051,533 bytes` หรือ **6.05 MB/ไฟล์** หลังแตกไฟล์ `.DAT` และ **~2.5 MB/ไฟล์** แบบบีบอัด `.DAT.bz2` ที่สตรีมจาก AWS S3) โดยใช้ **5 Core IR Bands** ที่ความถี่ **Cadence 3 ชั่วโมง** (8 รอบ/วัน):

### 1. สรุปประมาณการขนาดข้อมูลดิบตามขอบเขตการฝึกสอน (Raw Volume by Scope)

| ชุดข้อมูล / สโคป | ช่วงเวลา (Cadence 3 ชม.) | จำนวนไฟล์ดาวเทียม | Raw Uncompressed (หลังแตกไฟล์) | Download Traffic (บีบอัด `.bz2` + API/CSV) |
| :--- | :---: | :---: | :---: | :---: |
| **ชุด Train หลัก (`train_segments=[4]`)** | 2024–2025 (731 วัน, 5,848 รอบ) | 29,240 ไฟล์ | **~180–185 GB** *(ดาวเทียม 177 GB)* | **~75–80 GB** |
| **ชุด Train + OOT Test ปัจจุบัน** *(Seg 4 train + Seg 3,4,5 test)* | 2024–2026 (~2.75–2.9 ปี) | ~62,000–69,300 ไฟล์ | **~380–430 GB** *(ดาวเทียม 375–420 GB)* | **~160–180 GB** |
| **ชุด 2024–2026 แบบครบทุก Segment (`[3,4,5]`)** | 2024–2026 (1,004 วัน, 8,032 รอบ) | 120,480 ไฟล์ | **~735–740 GB** *(ดาวเทียม 729 GB)* | **~305–310 GB** |
| **ชุดขยายประวัติศาสตร์ 7 ปีเต็ม** (`expand_historical_dataset.py`, Seg `[3,4,5]`) | 2020–2026 (2,557 วัน, 20,456 รอบ) | 306,840 ไฟล์ | **~1.87 TB** *(ดาวเทียม 1.86 TB)* | **~775 GB** |
| *อ้างอิง: กรณีดึงรายชั่วโมง 10 IR Bands เต็ม (Before Pruning)* | *2024–2026 (1 ชม., 24,096 รอบ, 10 bands, 3 segs)* | *722,880 ไฟล์* | ***~4.37 TB*** | ***~1.81 TB*** |

### 2. แจกแจงขนาดข้อมูลดิบตามแหล่งข้อมูล (Raw Breakdown by Data Source)

| แหล่งข้อมูล (Data Source) | สเปกและความครอบคลุม | ขนาดข้อมูลดิบ (Raw Uncompressed) | ขนาดหลังประมวลผล (Persistent Parquet) |
| :--- | :--- | :---: | :---: |
| **Himawari-8 / 9 AHI (AWS S3)** | 5 Core IR Bands (`B07, B10, B11, B13, B15`): **30.26 MB/รอบ** (Seg 4) หรือ **90.77 MB/รอบ** (Seg 3,4,5) | **177 GB – 1.86 TB** *(ตามช่วงปีและ Segment)* | **0 MB** *(ลบ `.DAT` ทิ้งทันทีผ่าน `cleanup_raw=True`)* |
| **Copernicus DEM GLO-30 (30m)** | Static โหลดครั้งเดียว ครอบคลุม **110 tiles** ($1^\circ \times 1^\circ$) ทั่วประเทศไทย (~25–45 MB/tile) | **~2.8 – 4.9 GB** | **10.0 MB** (`thailand_2km_master_grid.parquet`, 276,317 เซลล์) |
| **OpenAQ S3 + PCD Air4Thai** | 618 สถานีในไทย (AirGradient 347, Air4Thai 262 ฯลฯ) ไฟล์รายวัน `.csv.gz` | **~1 – 3 GB** (2024–2026) / **~3 – 7 GB** (7 ปี) | รวมในตาราง Unified Matrix |
| **HII / Open-Meteo ECMWF IFS** | HII 1,396 สถานี (Pressure + RH, 2024–2026) และ/หรือ ECMWF IFS 9 km (2020–2026) | **~1 – 4 GB** (HII CSV) / **~0.5 – 1.5 GB** (ECMWF JSON) | รวมในตาราง Unified Matrix |
| **รวมชุดพร้อมเทรน (Processed Matrix)** | `unified_pm25_matrix.parquet` (~925k แถว Air4Thai+AirGradient ปี 2024–2026) | — | **~100 – 250 MB** *(ลดพื้นที่จัดเก็บ > 1,000–3,000×)* |

> **หมายเหตุ**: ด้วยสถาปัตยกรรม **Station-Centric Streaming (`cleanup_raw=True`)** ระบบจะสกัดค่า Brightness Temperature และ 12 Spatial Textures ณ พิกัดสถานีแล้วลบไฟล์ `.DAT` ทิ้งทันที จึงไม่จำเป็นต้องเตรียมพื้นที่ดิสก์ระดับหลายร้อย GB–TB สำหรับการฝึกสอนจริงบน Google Colab หรือเครื่องโลคอล

---

## ตารางเปรียบเทียบผลการทดลองหลัก (Master Benchmark Leaderboard)

การประเมินผลทั้งหมดยึดโปรโตคอล **Zero-Leakage Spatio-Temporal Validation** อย่างเคร่งครัด:
- **In-Period Cross-Station CV**: `GroupKFold (cv=3)` แยกกลุ่มตาม `station_code` (สถานีใน validation ไม่เคยเห็นตอน train)
- **Strict Out-of-Time (OOT 2026)**: ข้อมูลตั้งแต่ `>= 2026-01-01` เป็นต้นไป ไม่เคยปนในชุด train หรือ scaler fit (`Air4Thai`: `n_train = 311,372`, `n_oot = 157,462`, 183 สถานี | `AirGradient`: `n_train = 278,469`, `n_oot = 178,044`)
- **Zero Target History**: โมเดล Sequence 48 ชม. (`T=17`, cadence 3 ชม.) ใช้เฉพาะประวัติสัญญาณดาวเทียม/สภาพอากาศย้อนหลัง **ไม่เคยป้อนค่า PM2.5 ย้อนหลัง**
- รายงานต้นฉบับล่าสุดรอบ **`2026-12-05`** เก็บอยู่ที่ [`outputs/reports/2026-12-5/`](outputs/reports/2026-12-5/) (รวม v2 Master Leaderboard, Regional/Station Breakdown และ DL Explainability 54 runs) และชุดอ้างอิง Phase 4 ML Multi-Resolution / Core-4 อยู่ที่ [`outputs/reports/2026-12-1/`](outputs/reports/2026-12-1/)

---

### 1. ผลการทดสอบหลัก PM2.5 — Next-Gen v2 + DL v1 + Hybrid DL/Lag-GBDT Meta-Stack (Strict OOT 2026, Air4Thai)
> อ้างอิงล่าสุด (`2026-12-05`): [`dl_v2_leaderboard_pm25.md`](outputs/reports/2026-12-5/dl_v2/dl_v2_leaderboard_pm25.md), [`regional_report_pm25.md`](outputs/reports/2026-12-5/spatial_breakdown/regional_report_pm25.md), [`dl_explainability_report_pm25.md`](outputs/reports/2026-12-5/explainability/dl_explainability_report_pm25.md) และอ้างอิง Core-4 Trees: [`day_night_benchmark_pm25.md`](outputs/reports/2026-12-1/day_night/day_night_benchmark_pm25.md)

#### 1.1 ชุดฟีเจอร์ `full` (45 ฟีเจอร์: ดาวเทียม + ภูมิประเทศ + สภาพอากาศ HII)
| อันดับ | โมเดล (Model) | โหมดอินพุต | Regime | Loss | OOF MAE | **OOT MAE** | **OOT RMSE** | **OOT $R^2$** | Pearson $r$ | OOT Day / Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT)** | Seq+GNN+Tree | **Single 24h** | `reg_mae` | 5.188 | **6.340** | 10.571 | **0.6779** | 0.8319 | 6.289 / **6.394** | **59.26** | 77.64 | 1.152 |
| **2** | **Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT)** | Seq+GNN+Tree | **Day/Night** | `nnls` | 5.290 | **6.340** | **10.534** | **0.6801** | **0.8339** | **6.207** / 6.482 | 58.81 | 77.55 | 1.050 |
| **3** | **Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT)** | Seq+GNN+Tree | **Single 24h** | `nnls` | 5.181 | **6.354** | 10.542 | **0.6796** | 0.8335 | 6.301 / 6.410 | 59.06 | **78.12** | 1.173 |
| **4** | **v2 DL-Only RegBlend (5 DL)** | Seq+GNN | Day/Night | `reg_mae` | 5.377 | **6.388** | 10.620 | **0.6749** | 0.8294 | 6.260 / 6.525 | 58.75 | 77.00 | 1.011 |
| **5** | **v1+v2 All-DL RegBlend (8 DL)** | Seq+GNN | Single 24h | `reg_mae` | 5.200 | **6.392** | 10.605 | **0.6758** | 0.8306 | 6.340 / 6.449 | 59.06 | 77.74 | 1.192 |
| **6** | **01b. Temporal IR-Net (Pinball + Reg)** *(Best Single)* | 48h Seq | Day/Night | `pinball` | 5.879 | **6.488** | 10.865 | **0.6597** | 0.8180 | 6.354 / 6.633 | 58.60 | 74.80 | 0.609 |
| **7** | **08. ST-SatGNN (Spatio-Temporal GNN)** | 48h Seq+GNN | Single 24h | `pinball` | 5.430 | **6.505** | 10.807 | **0.6633** | 0.8232 | 6.422 / 6.594 | 58.61 | 77.32 | 1.075 |
| **8** | **01. Temporal IR-Net (v1 Ref)** | 48h Seq | Single 24h | `tweedie` | 5.710 | **6.511** | 10.799 | **0.6638** | 0.8214 | 6.463 / 6.563 | 58.49 | 75.74 | 0.801 |
| **9** | **01c. Temporal IR-Net (Hybrid + Reg)** | 48h Seq | Day/Night | `hybrid` | 5.834 | **6.515** | 11.076 | **0.6464** | 0.8109 | 6.449 / 6.586 | 58.50 | 76.19 | 0.681 |
| **10** | **07. 48h Lag-Enriched GBDT (XGB+LGB)** | 48h Lag Tree | Single 24h | `tweedie+l1` | 5.981 | **6.544** | 11.160 | **0.6410** | 0.8120 | 6.501 / 6.589 | 57.96 | 74.29 | 0.563 |
| **11** | **06. Cloud-Gated Selective-SSM / GRU + VSN** | 48h Seq | Day/Night | `pinball` | 5.819 | **6.545** | 10.810 | **0.6632** | 0.8226 | 6.361 / 6.743 | 57.73 | 75.14 | 0.726 |
| **12** | **05. VSN-TCN-Patch Hybrid** | 48h Seq | Day/Night | `pinball` | 6.059 | **6.611** | 10.871 | **0.6594** | 0.8205 | 6.468 / 6.765 | 57.59 | 77.21 | 0.552 |
| **13** | **04. TFT-Lite (v1 Ref)** | 48h Seq | Day/Night | `pinball` | 6.288 | **6.626** | 10.714 | **0.6691** | 0.8277 | 6.395 / 6.873 | 57.23 | 77.45 | **0.338** |
| **14** | **03. iTransformer (v1 Ref)** | 48h Seq | Single 24h | `tweedie` | 6.110 | **6.778** | 11.418 | **0.6242** | 0.7980 | 6.734 / 6.826 | 57.83 | 73.91 | 0.668 |
| *Ref* | *Core-4 Trees (v1 ML Ref, `2026-12-1`)* | *Tabular* | *Day/Night* | *`tweedie/mse`* | *7.212* | *7.618* | *12.976* | *0.5146* | *0.7221* | *7.413 / 7.838* | *51.52* | *54.51* | *0.406* |
| **15** | **02. TabM (v1 Ref)** | Tabular | Single 24h | `tweedie` | 7.215 | **7.721** | 12.758 | **0.5308** | 0.7392 | 7.490 / 7.969 | 51.91 | 66.93 | 0.506 |
| *Gate* | *Topo-Only Sanity Gate (8 Topo Feats)* | *Tabular* | *Single 24h* | *—* | *—* | *12.374* | *—* | *0.0381* | *—* | *12.391 / 12.355* | *—* | *—* | *—* |

#### 1.2 ชุดฟีเจอร์ `pure_satellite` (34 ฟีเจอร์: ดาวเทียมล้วน + ภูมิประเทศ — รองรับพื้นที่ไร้สถานีและทะเล)
| อันดับ | โมเดล (Model) | โหมดอินพุต | Regime | Loss | OOF MAE | **OOT MAE** | **OOT RMSE** | **OOT $R^2$** | Pearson $r$ | OOT Day / Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT)** | Seq+GNN+Tree | **Day/Night** | `nnls` | 5.585 | **6.187** | **10.629** | **0.6743** | **0.8252** | **6.154 / 6.223** | **61.19** | 70.25 | 0.602 |
| **2** | **Hybrid DL + Lag-GBDT NNLS (8 DL + GBDT)** | Seq+GNN+Tree | **Single 24h** | `nnls` | 5.473 | **6.208** | 10.663 | **0.6722** | 0.8242 | 6.159 / 6.261 | 61.00 | 70.71 | 0.735 |
| **3** | **Hybrid DL + Lag-GBDT RegBlend (8 DL + GBDT)** | Seq+GNN+Tree | Day/Night | `reg_mae` | 5.607 | **6.209** | 10.693 | **0.6704** | 0.8234 | 6.177 / 6.243 | 60.97 | 69.52 | 0.602 |
| **4** | **v1+v2 All-DL RegBlend (8 DL)** | Seq+GNN | Day/Night | `reg_mae` | 5.618 | **6.228** | 10.727 | **0.6683** | 0.8214 | 6.199 / 6.258 | 61.06 | 69.69 | 0.610 |
| **5** | **v2 DL-Only RegBlend (5 DL)** | Seq+GNN | Day/Night | `reg_mae` | 5.629 | **6.230** | 10.743 | **0.6673** | 0.8203 | 6.200 / 6.262 | 61.16 | 70.10 | 0.601 |
| **6** | **05. VSN-TCN-Patch Hybrid** *(Best Single)* | 48h Seq | Day/Night | `pinball` | 6.423 | **6.337** | 10.738 | **0.6676** | 0.8199 | 6.293 / 6.384 | 60.85 | 69.63 | **-0.086** |
| **7** | **08. ST-SatGNN (Spatio-Temporal GNN)** | 48h Seq+GNN | Day/Night | `pinball` | 5.818 | **6.355** | 10.813 | **0.6630** | 0.8170 | 6.326 / 6.386 | 60.23 | 70.59 | 0.537 |
| **8** | **04. TFT-Lite (v1 Ref)** | 48h Seq | Day/Night | `pinball` | 6.470 | **6.368** | 10.897 | **0.6577** | 0.8140 | 6.325 / 6.415 | 60.31 | 66.55 | -0.102 |
| **9** | **01c. Temporal IR-Net (Hybrid + Reg)** | 48h Seq | Single 24h | `hybrid` | 6.000 | **6.400** | 11.082 | **0.6460** | 0.8056 | 6.336 / 6.468 | 60.19 | 67.51 | 0.400 |
| **10** | **01b. Temporal IR-Net (Pinball + Reg)** | 48h Seq | Day/Night | `pinball` | 6.009 | **6.404** | 10.983 | **0.6523** | 0.8099 | 6.373 / 6.437 | 60.16 | 67.76 | 0.395 |
| **11** | **06. Cloud-Gated Selective-SSM / GRU + VSN** | 48h Seq | Single 24h | `pinball` | 6.031 | **6.441** | 11.367 | **0.6275** | 0.7944 | 6.384 / 6.503 | 60.28 | **71.00** | 0.410 |
| **12** | **07. 48h Lag-Enriched GBDT (XGB+LGB)** | 48h Lag Tree | Day/Night | `tweedie+l1` | 6.493 | **6.603** | 11.170 | **0.6403** | 0.8084 | 6.530 / 6.681 | 57.51 | 63.49 | 0.110 |
| **13** | **03. iTransformer (v1 Ref)** | 48h Seq | Day/Night | `tweedie` | 7.089 | **6.984** | 11.819 | **0.5973** | 0.7785 | 6.952 / 7.017 | 56.06 | 65.57 | -0.105 |
| *Ref* | *Core-4 Trees (v1 ML Ref, `2026-12-1`)* | *Tabular* | *Day/Night* | *`tweedie/mse`* | *7.212* | *7.670* | *13.151* | *0.5015* | *0.7126* | *7.491 / 7.861* | *51.69* | *54.34* | *0.458* |
| **14** | **02. TabM (v1 Ref)** | Tabular | Single 24h | `tweedie` | 8.358 | **7.753** | 13.061 | **0.5083** | 0.7191 | 7.536 / 7.986 | 51.24 | 55.54 | -0.605 |

#### 1.3 สรุปผลการประเมินรายภูมิภาค (5 ภูมิภาคของไทย — Strict OOT 2026)
> อ้างอิง: [`outputs/reports/2026-12-5/spatial_breakdown/regional_report_pm25.md`](outputs/reports/2026-12-5/spatial_breakdown/regional_report_pm25.md)

| ภูมิภาค (Stations / N) | `08. ST-SatGNN` (`full`, Single 24h) MAE / $R^2$ / Bias | `01b. ir_pinball` (`full`, Day/Night) MAE / $R^2$ / Bias | `05. VSN-TCN-Patch` (`pure_sat`, Day/Night) MAE / $R^2$ / Bias | จุดเด่น / ข้อสังเกตเชิงพื้นที่ |
| :--- | :---: | :---: | :---: | :--- |
| **ภาคกลางและตะวันตก** (`119` / `98,442`) | `5.865` / `0.590` / `+2.80` | `5.776` / `0.600` / `+2.32` | **`5.301`** / **`0.643`** / `+1.28` | กินสัดส่วนข้อมูล `62.5%`, AQI Acc `58–62%` |
| **ภาคตะวันออก** (`18` / `13,298`) | `5.899` / `0.218` / `+1.49` | `5.863` / `0.225` / `+1.34` | **`5.702`** / **`0.226`** / `+0.14` | MAE ต่ำแต่มี spike แหล่งอุตสาหกรรมท้องถิ่น |
| **ภาคตะวันออกเฉียงเหนือ** (`20` / `18,644`) | `7.003` / **`0.660`** / `+1.64` | **`6.973`** / `0.649` / `+1.28` | `7.645` / `0.602` / `+1.93` | ความแม่นยำเสถียร Pearson $r \approx 0.78–0.82$ |
| **ภาคเหนือ** (`30` / `18,987`) | `10.114` / `0.714` / **`-0.59`** | **`9.957`** / `0.709` / `-1.73` | `10.127` / **`0.723`** / `-1.26` | Pearson $r = 0.85–0.88$, High-Risk Recall **`86–90%`** |
| **ภาคใต้** (`15` / `8,091`) | **`5.669`** (`5.12` Day) / `-0.451` / **`+4.31`** | `6.928` / `-1.071` / `+5.75` | `8.080` / `-2.221` / `+6.89` | `ST-SatGNN` กด Bias ภาคใต้ได้ดีสุด (`+3.6`–`+4.3`, AQI `60%` Day) |

---

### 2. ผลการทดสอบ ML Multi-Resolution และ Provider-Partitioned (PM2.5 — Phase 4)
> อ้างอิง: [`phase4_provider_partitioned_pm25.md`](outputs/reports/2026-12-1/phase4_provider_partitioned_pm25.md) และ [`phase4_per_model_benchmark_pm25.md`](outputs/reports/2026-12-1/phase4_per_model_benchmark_pm25.md)

#### 2.1 เปรียบเทียบข้าม 4 ระดับกริดและผู้ให้บริการข้อมูล (ML Ensemble, Strict OOT 2026)
| ความละเอียด | ชุดฟีเจอร์ | Air4Thai OOF / **OOT MAE** (OOT $R^2$) | AirGradient OOF / **OOT MAE** (OOT $R^2$) | Combined OOF / **OOT MAE** (OOT $R^2$) |
| :---: | :---: | :---: | :---: | :---: |
| **3 km** | `full` | 7.54 / **7.68** (`0.513`) | 10.44 / **13.60** (`0.474`) | 9.24 / **10.98** (`0.481`) |
| **2 km** *(Baseline)* | `full` | 7.49 / **7.69** (`0.514`) | 10.44 / **13.58** (`0.471`) | 9.22 / **10.99** (`0.481`) |
| **1 km** | `full` | 7.53 / **7.72** (`0.512`) | 10.49 / **13.57** (`0.474`) | 9.23 / **10.99** (`0.482`) |
| **500 m** | `full` | 7.53 / **7.71** (`0.512`) | 10.51 / **13.61** (`0.474`) | 9.22 / **10.99** (`0.482`) |
| **2 km** *(Pure Sat)* | `pure_satellite` | 7.51 / **7.73** (`0.506`) | 10.36 / **13.64** (`0.474`) | 9.20 / **11.07** (`0.477`) |

#### 2.2 เปรียบเทียบ 9 Base Learners ฝั่ง Tabular ML (2 km `full` — GroupKFold OOF)
| โมเดล (Base Learner) | Air4Thai OOF MAE | Air4Thai OOF $R^2$ | Air4Thai AQI Acc (%) | AirGradient OOF MAE | AirGradient OOF $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **XGBoost** | **7.581** | 0.5408 | **52.17** | **10.752** | 0.6298 |
| **LightGBM** | 7.634 | 0.5409 | 51.70 | 10.831 | 0.6321 |
| **Random Forest** | 7.859 | **0.5466** | 48.47 | 10.891 | 0.6553 |
| **Extra Trees** | 7.978 | 0.5327 | 47.66 | 10.872 | **0.6622** |
| **HistGBR** | 7.984 | 0.5216 | 48.98 | 11.425 | 0.6153 |
| **CatBoost** | 8.974 | 0.3830 | 43.28 | 13.408 | 0.4171 |
| **FIGS** | 9.678 | 0.3417 | 39.19 | 14.219 | 0.4088 |
| **EBM** | 9.722 | 0.3519 | 39.83 | 14.753 | 0.3560 |
| **Nystroem Ridge** | 9.900 | 0.3259 | 39.61 | 15.173 | 0.3177 |

> **หมายเหตุ PM10**: ไปป์ไลน์ PM10 (`--pollutant pm10`) รองรับทั้ง Phase 1–5, Core-4 Day/Night, DL v1 และ Next-Gen v2 ครบถ้วน และอยู่ในคิวรัน Strict OOT 2026 Benchmark รอบถัดไป

---

## ข้อค้นพบและการวิเคราะห์ทางวิทยาศาสตร์ (Key Findings — อัปเดต `2026-12-05`)

1. **บริบทเชิงเวลา 48 ชั่วโมง (Causal 48h Sequence) คือจุดเปลี่ยนสำคัญที่สุด (ยืนยันด้วย Ablation)**:
   - บน Tabular Snapshot (`seq_len=1`) โมเดล **Core-4 Trees** (`7.618`) และ **TabM** (`7.721`) ติดเพดานที่ ~`7.6–7.8` แต่เมื่อป้อนลำดับสัญญาณย้อนหลัง 48 ชม. (`seq_len=17`, Zero Target History) โมเดล Next-Gen v2 + Hybrid Meta-Stack กด OOT MAE ลงเหลือ **`6.187 µg/m³`** (`pure_satellite`, $R^2 = 0.6743$, AQI Acc **`61.19%`**) และ **`6.340 µg/m³`** (`full`, $R^2 = 0.6801$, High-Risk Recall **`77.55–78.12%`**) — ลด error จาก ML Trees เดิมลงถึง **-16.8% ถึง -19.3%**
   - **Temporal Horizon Ablation (`dl_explainability_report_pm25.md`)**: เมื่อตัดประวัติย้อนหลังเหลือเฉพาะ `t0` (`drop_all_history_t0_only`) ค่า OOT MAE พุ่งแย่ลงทันที **`+1.1` ถึง `+2.64 µg/m³` (`+14%` ถึง `+39.7%`)** โดยหนักสุดในช่วงกลางคืน (`ssm_gru_vsn full/night` `+2.639`, `ir_hybrid full/night` `+2.330`) และแม้แต่ช่วงประวัติไกล `-48h..-24h` ยังช่วยลด MAE ได้ `+0.2` ถึง `+0.44 µg/m³`

2. **Cross-Family Diversity — `ST-SatGNN` + `Lag-GBDT` เสริมกันอย่างมีนัยสำคัญ**:
   - **`08. ST-SatGNN`** เป็นเสาหลักของ Meta-Stack โดยได้น้ำหนักสูงสุดในทุกสูตร (**22%–46.8%**) และจาก GradientSHAP แสดงให้เห็นว่าโมเดลดึงสัญญาณจาก **Upwind Neighbor IR จริงถึง `19.9%–28.6%`** (สูงสุดใน `pure_satellite/night` ที่ `28.6%`) พร้อมแก้ Positive Bias ใน **ภาคใต้** ได้ดีที่สุดในทุกสถาปัตยกรรม (`MAE 5.12–5.67`, AQI `60%` Day)
   - **`07. 48h Lag-Enriched GBDT`** ยกระดับ Tree จาก `7.618` → **`6.544 µg/m³`** และเมื่อนำมา Blend ร่วมกับ Sequence/GNN DL (`Hybrid DL + Lag-GBDT`) ช่วยลด OOT MAE ลงอีก `~0.05–0.07 µg/m³` ในทุก regime

3. **Explainability 54 Runs ยืนยันความสอดคล้องทางฟิสิกส์บรรยากาศ (GradientSHAP + Intrinsic + PFI)**:
   - **โหมด `full`**: อันดับ 1 คือ **`humidity_mean_surround`** (Group PFI สูงสุดทุกโมเดล **`+3.0` ถึง `+3.7 µg/m³`**, `value_shap_corr ≈ -0.36 ถึง -0.42` → อากาศแห้งฝุ่นพุ่ง) ตามด้วย **`btd_13_11`**, **Spatial Texture (`3×3/Rad3`)**, และ **Pressure**
   - **โหมด `pure_satellite`**: เสาหลักคือ **Spatial Texture (`3×3/Rad3`)** (Group PFI สูงถึง **`+4.0` ถึง `+8.86 µg/m³`**), **`bt_b10`** (`corr = +0.51 ถึง +0.65` ทำหน้าที่เป็น proxy ไอน้ำแทนสถานีพื้นดินได้เอง), **`bt_b07` / `btd_13_07`** (Hotspot), และ **`btd_13_11`**
   - **วันฝุ่นวิกฤต (`high_risk`) & ภาคเหนือ (`region:north`)**: **`btd_13_11`** พุ่งขึ้นอันดับ 1 แทบทุกโมเดล (**11.5%–18.9%** ของ SHAP) ร่วมกับ **`btd_13_07`** (จุดความร้อนไฟป่า) และ **`p_north`**
   - **ตรวจพบสาเหตุที่ `iTransformer` แพ้โมเดล Sequence อื่น**: `iTransformer` เทสัดส่วน GradientSHAP ไปที่ **`Static DEM / Topography` สูงถึง `55%–61%`** (เทียบกับ ~`18–25%` ใน TCN/VSN/GNN) ทำให้จำตำแหน่งสถานีมากเกินไป

4. **ความคุ้มค่าของ `pure_satellite` vs `full` และแนวทางดัน MAE สู่ `3–5 µg/m³` (`full_ecmwf`)**:
   - `pure_satellite` ทำ OOT MAE ต่ำกว่า `full` (`6.187` vs `6.340`) และมี OOT−OOF Gap แคบกว่า (`0.60` vs `1.05–1.15`) แต่ `full` จับวันฝุ่นวิกฤตได้ดีกว่าชัดเจน (High-Risk Recall **`77.6%`** vs `70.3%`)
   - จากการแตก Error รายภาคพบ Positive Bias ในภาคกลาง (`+2.3–2.8`) และภาคใต้ (`+4.3–6.9`) รวมถึง Underprediction ในหุบเขาภาคเหนือ → จึงปลดล็อกฟีเจอร์ชุดใหม่ **`full_ecmwf`** (`wind_u10/v10`, `precip_mm`, `temp_2m_c`, `dewpoint_2m_c`, `cloud_cover_pct`, `blh_m`, `dewpoint_depression`, `bt13_minus_t2m`) เข้าสู่ทั้ง `dl_v1` และ `dl_v2` ควบคู่แผนขยายข้อมูลปี `2020–2025` เพื่อกด MAE ลงสู่ช่วง `3–5 µg/m³` ในรอบถัดไป

---

## ภาพผลลัพธ์และแผนภูมิการประเมิน (Evaluation Artifacts)

ระบบสร้างแผนภูมิการประเมินผลเชิงลึกโดยอัตโนมัติแยกตามชนิดสารมลพิษใน `outputs/<pollutant>/evaluation/` (ไฟล์จริงมี suffix ตาม pollutant เช่น `parity_scatter_plot_pm25.png` ผ่าน `plotter.py`):

| รายการประเมิน | ตัวอย่างไฟล์ภาพ PM2.5 | ตัวอย่างไฟล์ภาพ PM10 | สาระสำคัญในการวินิจฉัย |
| :--- | :---: | :---: | :--- |
| **เปรียบเทียบ 4 ระดับกริด** | [`outputs/pm25/evaluation/multi_resolution_benchmark_pm25.png`](outputs/pm25/evaluation/multi_resolution_benchmark_pm25.png) | [`outputs/pm10/evaluation/multi_resolution_benchmark_pm10.png`](outputs/pm10/evaluation/multi_resolution_benchmark_pm10.png) | เปรียบเทียบความคลาดเคลื่อน MAE, RMSE, $R^2$ ข้ามกริด 500m, 1km, 2km, 3km |
| **การกระจาย Parity Scatter** | [`outputs/pm25/evaluation/parity_scatter_plot_pm25.png`](outputs/pm25/evaluation/parity_scatter_plot_pm25.png) | [`outputs/pm10/evaluation/parity_scatter_plot_pm10.png`](outputs/pm10/evaluation/parity_scatter_plot_pm10.png) | กราฟกระจายตัวระหว่างค่าจริงจากสถานีและค่าทำนายเทียบเส้นอุดมคติ $1:1$ |
| **การวิเคราะห์ค่าส่วนเหลือ** | [`outputs/pm25/evaluation/residual_analysis_pm25.png`](outputs/pm25/evaluation/residual_analysis_pm25.png) | [`outputs/pm10/evaluation/residual_analysis_pm10.png`](outputs/pm10/evaluation/residual_analysis_pm10.png) | ตรวจสอบความเป็นปกติ (Normal Distribution) และความเสถียรของ Error Residuals |
| **เมทริกซ์ความสับสนระดับ AQI** | [`outputs/pm25/evaluation/aqi_confusion_matrix_pm25.png`](outputs/pm25/evaluation/aqi_confusion_matrix_pm25.png) | [`outputs/pm10/evaluation/aqi_confusion_matrix_pm10.png`](outputs/pm10/evaluation/aqi_confusion_matrix_pm10.png) | ความแม่นยำในการจำแนกระดับสีคุณภาพอากาศตามเกณฑ์มาตรฐานประเทศไทย (PM2.5: 0/15/25/37.5/75; PM10: 0/50/80/120/180) |
| **ฉันทามติความสำคัญของฟีเจอร์** | [`outputs/pm25/evaluation/feature_importance_consensus_pm25.png`](outputs/pm25/evaluation/feature_importance_consensus_pm25.png) | [`outputs/pm10/evaluation/feature_importance_consensus_pm10.png`](outputs/pm10/evaluation/feature_importance_consensus_pm10.png) | ค่าความสำคัญของฟีเจอร์ (Feature Importance Consensus) จากทั้ง 7 อัลกอริทึม Septet |
| **สัดส่วนน้ำหนักโมเดลรวม** | [`outputs/pm25/evaluation/ensemble_weights_pie_pm25.png`](outputs/pm25/evaluation/ensemble_weights_pie_pm25.png) | [`outputs/pm10/evaluation/ensemble_weights_pie_pm10.png`](outputs/pm10/evaluation/ensemble_weights_pie_pm10.png) | สัดส่วนการถ่วงน้ำหนัก 7 โมเดลในการทำ Stacking Ensemble ด้วยวิธี NNLS (SLSQP, $\sum w = 1$) |
| **ความคลาดเคลื่อนรายภูมิภาค** | [`outputs/pm25/evaluation/regional_generalization_bar_pm25.png`](outputs/pm25/evaluation/regional_generalization_bar_pm25.png) | [`outputs/pm10/evaluation/regional_generalization_bar_pm10.png`](outputs/pm10/evaluation/regional_generalization_bar_pm10.png) | การทดสอบความแม่นยำแยกตามพื้นที่ ภาคเหนือ, ภาคกลาง, ภาคอีสาน, ภาคตะวันออก และภาคใต้ (5 โซนใน `spatial_cv.py`) |
| **เปรียบเทียบผู้ให้บริการข้อมูล** | `provider_comparison_pm25.png` / `provider_parity_scatter_pm25.png` / `cross_provider_matrix_*_pm25.png` | `provider_comparison_pm10.png` / … | เปรียบเทียบ Air4Thai vs เครือข่ายเซ็นเซอร์ + เมทริกซ์ข้ามผู้ให้บริการ |

---

## โครงสร้างโปรเจกต์ (Project Structure)

```text
dust-prediction-satelite/
├── configs/
│   ├── data_config.yaml            # การตั้งค่าแหล่งข้อมูล S3, API และแถบคลื่นดาวเทียม
│   ├── grid_config.yaml            # การกำหนดขอบเขตพิกัดประเทศไทย UTM 47N และขนาดกริด
│   └── model_config.yaml           # ไฮเปอร์พารามิเตอร์ของ LightGBM, CatBoost, XGBoost, และ RF
├── data/
│   ├── features/                   # เมทริกซ์ฟีเจอร์รวมสำหรับการเทรนและทดสอบ (Parquet)
│   ├── geo/                        # มาสเตอร์กริดเชิงพื้นที่ของประเทศไทย (EPSG:32647)
│   ├── hii/                        # ข้อมูลโทรมาตรความกดอากาศและความชื้นจาก สสน.
│   ├── metadata/                   # พิกัดและรายละเอียดของสถานีตรวจวัดทั้งหมด
│   └── target/                     # ข้อมูลฝุ่น PM2.5 / PM10 ภาคพื้นดิน (OpenAQ / Air4Thai)
├── outputs/
│   ├── pm25/                       # ผลลัพธ์ของโมเดลและการประเมิน PM2.5
│   │   ├── evaluation/             # แผนภูมิประเมินผล กราฟ Parity และ Confusion Matrix
│   │   ├── maps/                   # แผนที่ Nowcast (GeoTIFF, Parquet, Interactive HTML, PNG)
│   │   ├── models/                 # ไฟล์โมเดลที่เทรนเสร็จแล้วและ OOF Predictions
│   │   └── reports/                # รายงานผล Benchmark (Markdown, JSON, CSV)
│   └── pm10/                       # ผลลัพธ์ของโมเดลและการประเมิน PM10
│       ├── evaluation/             # แผนภูมิประเมินผลและเมทริกซ์ของ PM10
│       ├── maps/                   # แผนที่ Nowcast PM10 ทั้ง 4 ระดับความละเอียด
│       ├── models/                 # ไฟล์โมเดล PM10 ทั้ง 7 ขุนพล (Septet) และ Stacking Ensemble (NNLS 7 น้ำหนัก)
│       └── reports/                # รายงาน Benchmark ของ PM10
├── scripts/
│   ├── benchmark_day_night.py               # สคริปต์เทียบ Day/Night Split สำหรับ Core-4 Trees (v1 ML)
│   ├── benchmark_dl_day_night.py            # สคริปต์กลาง Orchestrator + Leaderboard Aggregator ของ DL v1 (01–04, รองรับ pure_satellite/full/full_ecmwf)
│   ├── benchmark_dl_v2.py                   # สคริปต์กลาง Next-Gen v2 (ครบ 5 แนวทาง + Hybrid DL & Lag-GBDT Meta-Stack, รองรับ full_ecmwf)
│   ├── expand_historical_dataset.py         # ไปป์ไลน์ 5 เฟสแบบหยุด-ทำต่อได้ ขยายข้อมูลรายเดือน 2020–2023 + ECMWF IFS 2020–2026
│   ├── generate_regional_station_reports.py # สร้างรายงานประเมินผลรายภูมิภาค (5 ภาค) และรายสถานี อัตโนมัติทั้ง v1 และ v2
│   ├── generate_dl_explainability_reports.py # สคริปต์ Explainability แยก (GradientSHAP + Intrinsic VSN/Attention/FiLM + PFI/Ablation) ทั้ง v1 & v2
│   └── dl/                                  # 8 Sub-Pipelines แยกอิสระสำหรับรันบน Colab GPU
│       ├── run_01_temporal_ir_net.py   # v1-01: Physics-Gated Temporal IR-Net (TCN+PLR+FiLM)
│       ├── run_02_tabm.py              # v1-02: TabM (BatchEnsemble k=32 + PLE)
│       ├── run_03_itransformer.py      # v1-03: iTransformer (Inverted Variate-Token)
│       ├── run_04_tft_lite.py          # v1-04: TFT-Lite (VSN + LSTM + IMHA + Pinball)
│       ├── run_05_vsn_tcn_patch.py     # v2-05: VSN-TCN-Patch Hybrid (VSN + Dilated TCN + PatchAttn + IMHA)
│       ├── run_06_ssm_gru_vsn.py       # v2-06: Cloud-Gated Selective-SSM / GRU + VSN
│       ├── run_07_lag_gbdt.py          # v2-07: 48h Causal Lag-Enriched GBDT (XGB+LGB Tweedie/L1)
│       └── run_08_spatiotemporal_gnn.py # v2-08: Spatio-Temporal Satellite Context GNN (ST-SatGNN)
├── src/
│   ├── config/                     # การจัดการ Path และตัวโหลดคอนฟิก
│   ├── data/                       # ไปป์ไลน์ดาวน์โหลดและตรวจเช็คข้อมูล (Himawari-8/9 + 12 Textures, Open-Meteo ECMWF IFS, HII, OpenAQ)
│   ├── evaluation/                 # ระบบคำนวณเมทริกซ์ Spatial-Temporal CV และพล็อตเตอร์
│   ├── features/                   # เอนจินสร้างกริด, Satellite Tabularizer, Directional Weather Engine
│   └── models/                     # โมเดล Tree/Stacking Ensemble, lag_gbdt.py และ dl/ (สถาปัตยกรรม PyTorch v1 + v2)
├── tests/                          # ชุดการทดสอบ Unit & Integration Tests (Phase 1-5, PM10, Day/Night, DL v1 & v2)
├── requirements.txt                # รายการไลบรารีภาษา Python ที่จำเป็น
├── run_pipeline.py                 # สคริปต์รันไปป์ไลน์ครบวงจร Phase 1-5 (CLI Master Runner)
└── README.md                       # เอกสารงานวิจัยและคู่มือการใช้งานระบบ
```

---

## คู่มือการติดตั้งและวิธีใช้งาน (Installation & Pipeline Execution Guide)

### 1. ความต้องการของระบบ (System Requirements)
- **Python**: เวอร์ชัน 3.10 ขึ้นไป (แนะนำ Python 3.10 หรือ 3.11)
- **ระบบปฏิบัติการ**: รองรับทั้ง Windows (PowerShell / CMD), Linux (Ubuntu/Debian), และ macOS
- **หน่วยความจำ (RAM)**: แนะนำ 8GB ขึ้นไปสำหรับการเทรนและสร้างแผนที่ระดับความละเอียดสูง

---

### 2. การติดตั้งสภาพแวดล้อมและแพ็กเกจ (Installation & Setup)

#### ขั้นตอนที่ 2.1: เตรียมโฟลเดอร์โปรเจกต์
เปิด Terminal / PowerShell แล้วเข้าไปยังโฟลเดอร์โปรเจกต์:
```bash
cd dust-prediction-satelite
```

#### ขั้นตอนที่ 2.2: สร้างและเปิดใช้งาน Virtual Environment
แนะนำให้สร้าง Virtual Environment เพื่อแยก Dependencies:

- **บน Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  ```
- **บน Windows (Command Prompt - CMD):**
  ```cmd
  python -m venv .venv
  .venv\Scripts\activate.bat
  ```
- **บน Linux / macOS:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

#### ขั้นตอนที่ 2.3: อัปเกรด pip และติดตั้ง Libraries จาก `requirements.txt`
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> **แพ็กเกจหลักที่ติดตั้งใน `requirements.txt`:**
> - **Core & Data Processing**: `numpy`, `pandas`, `pyarrow`, `scipy`, `xarray`, `pydantic`, `pyyaml`
> - **Satellite & Weather Ingestion**: `boto3`, `satpy`, `requests`, `urllib3`
> - **Machine Learning Septet & Ensemble**: `scikit-learn`, `lightgbm`, `xgboost`, `catboost`, `imodels` (FIGS)
> - **Development & Quality Audit**: `tqdm`, `pytest`

---

### 3. คำสั่งสำหรับรันระบบและขั้นตอนของไปป์ไลน์ (Pipeline Execution by Phase)

ระบบแบ่งการทำงานออกเป็นเฟสที่เชื่อมโยงกันอย่างเป็นระบบและสั่งการผ่าน `run_pipeline.py` ได้อย่างยืดหยุ่น โดยสามารถเลือกรันทีละเฟสเพื่อตรวจสอบความถูกต้อง หรือรันต่อเนื่องทุกเฟสแบบครบวงจร:

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Phase 1   │ ──> │   Phase 1b   │ ──> │   Phase 2    │ ──> │   Phase 3    │ ──> │   Phase 4    │ ──> │   Phase 5    │
│  Data Ingest│     │  Audit Gate  │     │ Feature Eng. │     │ Unified Mat. │     │ Model Train  │     │ Nowcast Map  │
└─────────────┘     └──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
```

---

#### 3.1 การรัน Phase 1: การดาวน์โหลดและจัดเตรียมข้อมูลจริง (Data Acquisition & Ingestion)
ดึงข้อมูลสังเกตการณ์ทางกายภาพจริงจากแหล่งข้อมูลภายนอก (NOAA AWS S3, สถาบันสารสนเทศทรัพยากรน้ำ HII, กรมควบคุมมลพิษ PCD Air4Thai, และ OpenAQ):
```bash
# รัน Ingestion สำหรับ PM2.5 (ค่าเริ่มต้น)
python run_pipeline.py --phase 1 --pollutant pm25

# รัน Ingestion สำหรับ PM10
python run_pipeline.py --phase 1 --pollutant pm10

# รัน Ingestion ทั้ง PM2.5 และ PM10
python run_pipeline.py --phase 1 --pollutant all

# ระบุวันที่สังเกตการณ์ที่ต้องการดึง
python run_pipeline.py --phase 1 --start-date "2023-01-01 00:00:00" --pollutant pm25
```
**การทำงานใน Phase 1:**
1. ดาวน์โหลดภาพดาวเทียม Himawari-9 **5 แถบคลื่นแกนหลัก (B07, B10, B11, B13, B15)** จาก AWS S3 Open Data โดยใช้สถาปัตยกรรม **Station-Centric Streaming Extraction** สกัดเฉพาะพิกัดสถานีตรวจวัดคุณภาพอากาศจริง และลบราสเตอร์ดิบทิ้งทันที (`cleanup_raw=True`) หมดปัญหาดิสก์เต็ม (0 MB Persistent Raw Disk)
2. ดึงข้อมูลโทรมาตรความกดอากาศบรรยากาศและความชื้นจากสถานีตรวจวัด HII
3. ดึงข้อมูลตรวจวัดฝุ่นจริงภาคพื้นดินจาก PCD Air4Thai (Live API) และ OpenAQ Historical Archive
4. ทำการบันทึกลงในไดเรกทอรี `data/` และทดสอบผ่านเกต Phase 1b

---

#### 3.2 การรัน Phase 1b: เกตตรวจสอบความถูกต้องของข้อมูล (Zero-Mock Verification Gate)
ตรวจสอบความโปร่งใสของข้อมูล รหัสโค้ด และการพิสูจน์แหล่งที่มา (Provenance Audit) เพื่อการันตีว่าระบบไม่มี Mock Data หรือ Synthetic Data ปะปน:
```bash
# รันตรวจสอบผ่านแฟล็ก --phase 1b
python run_pipeline.py --phase 1b

# หรือรันผ่านคำสั่งย่อ --audit
python run_pipeline.py --audit
```
**การทำงานใน Phase 1b:**
1. รัน **AST Code Scanner** ตรวจจับคำสั่งต้องห้าม (เช่น `np.random`, `synthetic`, `mock`) ทั่วทั้งโปรเจกต์
2. ตรวจสอบ Checksum และ Provenance Metadata ของดาวเทียม Himawari, ข้อมูล HII, และเป้าหมายฝุ่น
3. สรุปผลการประเมินลงใน `reports/provenance_audit_report.json` โดยผลรวมต้องเป็น `PASS` 100%

---

#### 3.3 การรัน Phase 2: การสร้างกริดเชิงพื้นที่และการสกัดฟีเจอร์ (Spatial Grid & Feature Engineering)
ประมวลผลกริดเชิงพื้นที่ 4 ระดับความละเอียด และสกัดฟีเจอร์ทางอุตุนิยมวิทยา ธรณีสัณฐานวิทยา และดาวเทียม:
```bash
# รันการสร้างฟีเจอร์เชิงพื้นที่และอุตุนิยมวิทยา
python run_pipeline.py --phase 2

# ระบุช่วงวันเวลาของภาพถ่ายดาวเทียม
python run_pipeline.py --phase 2 --start-date "2023-01-01 00:00:00"
```
**การทำงานใน Phase 2:**
1. สร้างและโหลดกริดพิกัด UTM Zone 47N (EPSG:32647) ครอบคลุมประเทศไทย พร้อมดึง **Copernicus DEM 30m** จาก AWS S3 Open Data และระบบ Auto-Seeding ไฟล์ Master Grid (276,317 เซลล์) ไปยังโฟลเดอร์ `--dir-data`
2. สกัดฟีเจอร์ความกดอากาศ 4 ทิศทาง (IDW Quadrants, $p=1.0$) และความชื้นสัมพัทธ์ พร้อมบังคับ **Proximity Exclusion แบบ per-resolution ({3.0: 3, 2.0: 2, 1.0: 1, 0.5: 0.5} km)** เพื่อป้องกัน Data Leakage
3. คำนวณผลต่างอุณหภูมิความสว่างหน้าต่างคู่ ($BTD_{15-13}$), จุดความร้อน ($BTD_{13-07}$), เสถียรภาพบรรยากาศและความชื้นชั้นล่าง ($BTD_{13-10}$), ขนาดอนุภาคและซัลเฟต ($BTD_{13-11}$), ดัชนีฝุ่นสีแดง WMO ($R_{\mathrm{dust}}$), สถิติเนื้อภาพ $3\times 3$
4. คำนวณพลศาสตร์ความถี่จริงของดาวเทียม (**Cadence Dynamics**): ความแปรผันของ $T_{b,13}$ และ $BTD_{15-13}$ ตามช่วงเวลาจริง ($\Delta_{\text{cad}}$) และอัตราการเปลี่ยนแปลงต่อชั่วโมง ($\dot{T}_{b,13}, \dot{BTD}_{15,13}$ ในหน่วย $\mathrm{K}/\mathrm{hr}$)
5. ผสานดัชนีแอ่งกระทะกักฝุ่น (TPI), ความลาดชัน (Slope), ทิศทางลาดชัน (Aspect), มุมดวงอาทิตย์ (NOAA SZA), และค่าโคริออลิส
6. บันทึกตัวอย่างฟีเจอร์ลง `reports/phase2_feature_sample.parquet`

---

#### 3.4 การรัน Phase 3: การประกอบเมทริกซ์ฟีเจอร์รวมและการปรับสเกลหลากความละเอียด (Unified Feature Pipeline & Multi-Res Scaling)
ผสานข้อมูลฟีเจอร์ทั้งหมดเข้ากับค่าตรวจวัดจริงภาคพื้นดิน พร้อมการป้องกัน Data Leakage อย่างเข้มงวด:
```bash
# รวมเมทริกซ์ฟีเจอร์สำหรับ PM2.5
python run_pipeline.py --phase 3 --pollutant pm25

# รวมเมทริกซ์ฟีเจอร์สำหรับ PM10
python run_pipeline.py --phase 3 --pollutant pm10

# รวมเมทริกซ์ฟีเจอร์สำหรับทั้งคู่
python run_pipeline.py --phase 3 --pollutant all
```
**การทำงานใน Phase 3:**
1. จับคู่พิกัดสถานีตรวจวัดภาคพื้นดินเข้ากับกริดเซลล์ด้วยโครงสร้าง cKDTree
2. บังคับใช้ **Strict Temporal Anti-Leakage (Zero Look-Ahead Bias)** โดยใช้เฉพาะข้อมูลก่อนหน้าเวลาสังเกตการณ์
3. จัดการค่าสูญหายด้วย **Physics Fallback Imputer** (barometric $P_{\mathrm{ref}}$, climatology RH 70%, CLOUD_BT_FILL 210 K + flags) รับประกันชุด **45 ฟีเจอร์แกนหลักที่สะอาดบริสุทธิ์ (Clean 45: 42 physical + 3 masks)** ปราศจาก mock/zero fields
4. รันเอนจิน **Multi-Resolution Topographic Downscaling** สร้างเมทริกซ์ฟีเจอร์ที่ปรับสเกลตามขนาดกริดจริง (3.0 km, 2.0 km, 1.0 km, 0.5 km) ผ่านแบบจำลอง Fractal Relief $H(L)$, Hurst Roughness $\sigma_{\text{rough}}(L)$, และ Point Spread Function (PSF) Texture Factor
5. เซฟข้อมูลในฟอร์แมต Apache Parquet (บีบอัด Snappy) พร้อมแบ่งชุดข้อมูล Train/Test

---

#### 3.5 การรัน Phase 4: การเทรนโมเดล 7 ขุนพลและสถาปัตยกรรมโมเดลคู่ (Model Training & Dual Architectures)
ฝึกสอนโมเดล Machine Learning Septet ร่วมกับข้อจำกัดฟิสิกส์ทางเดียว (2 ข้อที่เปิดจริง) และหาค่าน้ำหนักรวม 7 ตัวด้วย Non-Negative Least Squares (SLSQP + fallback):
```bash
# เทรนโมเดลสำหรับ PM2.5 (ค่าเริ่มต้น)
python run_pipeline.py --phase 4 --pollutant pm25

# เทรนโมเดลสำหรับ PM10
python run_pipeline.py --phase 4 --pollutant pm10

# เทรนทั้ง PM2.5 และ PM10 แยกโฟลเดอร์อัตโนมัติ
python run_pipeline.py --phase 4 --pollutant all
```
**การทำงานใน Phase 4:**
1. รองรับสถาปัตยกรรมทางเลือก: **Model 1: Pure Satellite Suite (34 ฟีเจอร์)** สำหรับพื้นที่นอกชายฝั่ง/ทางทะเล/ไร้สถานี และ **Model 2: Full Multimodal Suite (45 ฟีเจอร์)** ผสานความกดอากาศและความชื้น
2. ฝึกสอนโมเดล 7 อัลกอริทึม (Septet): LightGBM, CatBoost, XGBoost, Extra Trees, FIGS, Nystroem Ridge และ Random Forest (300 ต้น, `max_features='sqrt'` ขนานเต็มคอร์)
3. กำหนด **Monotonic Constraints ที่เปิดจริง 2 ข้อ** (`pressure_grad_mag: -1`, `btd_15_13: +1` ใน `model_config.yaml`; มีผลเฉพาะ LGBM/CatBoost/XGBoost) บังคับทิศทางตามกฎฟิสิกส์บรรยากาศ (ห้ามทำนายสวนทางกับความเป็นจริง)
4. โหมด **Fast Direct Training Mode (`cv = 1`)** ออกแบบสำหรับชุดข้อมูลขนาดใหญ่ระดับประเทศ (> 610,000 ตัวอย่าง) แสดงผลการฝึกสอนและตัวชี้วัดความแม่นยำแบบ Real-Time ทีละโมเดล (default production `cv_splits: 5` แบบ GroupKFold)
5. รวมโมเดลด้วย **Non-Negative Stacking Meta-Learner (NNLS, 7 น้ำหนัก, SLSQP + fallback, $\sum w = 1$, prune $< 0.02$)** ป้องกันค่าน้ำหนักติดลบ
6. ส่งออกโมเดลและ Metadata ของแต่ละระดับความละเอียด (3km, 2km, 1km, 500m) สู่โฟลเดอร์ `models/`

---

#### 3.6 การรัน Phase 5: การประเมินผลและการสร้างแผนที่ Nowcast (Evaluation & Nowcast Maps)
ทดสอบวัดผลประสิทธิภาพ และสร้างแผนที่ความเข้มข้นของฝุ่นระดับความละเอียดสูงทั่วประเทศไทย:
```bash
# ประเมินและสร้างแผนที่ Nowcast สำหรับ PM2.5
python run_pipeline.py --phase 5 --pollutant pm25

# ประเมินและสร้างแผนที่ Nowcast สำหรับ PM10
python run_pipeline.py --phase 5 --pollutant pm10

# ประเมินและสร้างแผนที่สำหรับทั้งคู่
python run_pipeline.py --phase 5 --pollutant all
```
**การทำงานใน Phase 5:**
1. ประเมินผล 5-Fold Spatial CV คำนวณเมทริกซ์ $R^2$, MAE, RMSE, Mean Bias, และ Pearson $r$
2. สร้างรายงาน Model Comparison Leaderboard ในโฟลเดอร์ `reports/`
3. พยากรณ์ค่าความเข้มข้นแบบครอบคลุมทั้งประเทศ (Nowcast) และส่งออกแผนที่ Parquet ครบทั้ง 4 ระดับกริด (3km, 2km, 1km, 500m)

---

#### 3.7 การรันครบวงจร End-to-End ทุกเฟส (Phase 1 ถึง Phase 5)
รันรวดเดียวตั้งแต่ต้นจนจบ (Ingestion -> Audit -> Features -> Matrix -> Train -> Map):
```bash
# รันครบวงจรสำหรับ PM2.5
python run_pipeline.py --phase all --pollutant pm25

# รันครบวงจรสำหรับทั้ง PM2.5 และ PM10
python run_pipeline.py --phase all --pollutant all
```

---

#### 3.8 การรันข้อมูลย้อนหลังหลายปีระดับ Production (Full Production Mode: 2024–2026)
สำหรับการดึงข้อมูลขนาดใหญ่หลายปี โดยระบบจะแบ่งชุดข้อมูล Train (ปี 2024–2025: `2024-01-01` ถึง `2025-12-31`) และ Out-of-Time Test (ปี 2026: `2026-01-01` ถึง `2026-09-30`) โดยอัตโนมัติตามข้อมูลจริงที่เผยแพร่ล่าสุดบนคลังข้อมูลเปิด:
```bash
# รัน Full Mode พื้นฐาน (Train: 2024–2025, Test: 01–09/2026 ดาวน์โหลดดาวเทียม Himawari ทุกๆ 3 ชั่วโมง)
python run_pipeline.py --full --pollutant pm25

# ดึงสถานีตรวจวัดคุณภาพอากาศทุกสถานีทั่วประเทศไทย (--region all ครอบคลุม 262+ สถานีของ กรมควบคุมมลพิษ / Air4Thai)
python run_pipeline.py --full --region all --pollutant pm25

# ดึงทุกภูมิภาคทั่วไทยแต่จำกัดสถานีสำหรับการทดสอบแบบรวดเร็ว (เช่น 25 สถานี)
python run_pipeline.py --full --region all --max-stations 25 --pollutant pm25

# กรองดึงเฉพาะสถานีภาคเหนือ (เชียงใหม่, เชียงราย, แม่ฮ่องสอน, ลำปาง ฯลฯ)
python run_pipeline.py --full --region north --pollutant pm25

# กรองดึงเฉพาะสถานีภาคกลาง / กรุงเทพฯ และปริมณฑล
python run_pipeline.py --full --region central --pollutant pm25

# ระบุรหัส Location ID ของ OpenAQ ที่ต้องการเจาะจงเอง (เช่น กรมประชาสัมพันธ์, บางพลัด, รพ.สวนดอก)
python run_pipeline.py --full --location-ids 225642,368399,6266258 --pollutant pm25

# ระบุช่วงวันเวลาและ Satellite Cadence ที่ต้องการเจาะจงเอง
python run_pipeline.py --start-date 2024-01-01 --end-date 2026-09-30 --cadence-hours 3 --pollutant pm25
```

> [!NOTE]
> - **OpenAQ Multi-Page Pagination**: ระบบรองรับการดึงข้อมูลย้อนหลังแบบ Pagination อัตโนมัติ (ข้ามขีดจำกัดเดิม 1,000 แถวต่อสถานี) ทำให้ดึงข้อมูลย้อนหลัง 2024–2026 ได้ครบทุกชั่วโมง (~20,000+ บันทึกต่อสถานี)
> - **Cadence Hours**: สำหรับการรัน 3 ปีย้อนหลังบน Google Colab แนะนำให้ใช้ `--cadence-hours 3` หรือ `6` เพื่อประหยัดพื้นที่ดิสก์และความเร็วในการดาวน์โหลดดาวเทียม Himawari-9

---

#### 3.9 การรันบน Google Colab หรือเซิร์ฟเวอร์ภายนอก (Google Colab & External Storage)
หากต้องการรันบน Google Colab และเซฟข้อมูลหรือผลลัพธ์โมเดลลง Google Drive เพื่อป้องกันข้อมูลหายเมื่อ Session ตัดการเชื่อมต่อ สามารถระบุพาธผ่าน `--dir-data` และ `--dir-output`:

```bash
# ตัวอย่างคำสั่งรัน Phase 1 Full Mode บันทึกลง Google Drive โดยตรง
!python run_pipeline.py --phase 1 --full --pollutant pm25 \
    --region all --max-stations 30 --cadence-hours 3 \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs

# เทรนโมเดล (Phase 4) บน Google Colab และเซฟน้ำหนักโมเดลลง Google Drive
!python run_pipeline.py --phase 4 --pollutant pm25 \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs

# ประเมินผลและสร้างแผนที่ Nowcast (Phase 5) ลง Google Drive
!python run_pipeline.py --phase 5 --pollutant pm25 \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs
```

> [!TIP]
> **Automatic Metadata Seeding**: เมื่อระบุ `--dir-data` ชี้ไปยังไดเรกทอรีใหม่บน Google Drive ระบบจะทำการคัดลอกไฟล์ Metadata ต้นแบบ (`hii_stations_master_metadata.csv`, `openaq_thailand_stations.parquet`) เข้าสู่ Google Drive โดยอัตโนมัติ เพื่อให้กระบวนการ Ingestion ดำเนินการได้อย่างราบรื่น 100% ปราศจากข้อผิดพลาด `FileNotFoundError`

> [!IMPORTANT]
> **การจัดการพื้นที่ดิสก์และไฟล์ดาวเทียมดิบเดิมบน Google Colab (Disk Cleanup)**:
> - **ควรลบไฟล์ภาพดาวเทียมดิบเดิมหรือไม่?**: หากเคยรันดาวน์โหลดไฟล์ HSD Binary (`.DAT`) ในโฟลเดอร์ `data/satellite/raw/` ไว้ก่อนหน้านี้ **สามารถลบทิ้งได้ทันที** (`rm -rf data/satellite/raw/*` หรือ `!rm -rf /content/drive/MyDrive/dust_project/data/satellite/raw/*`) เพราะสถาปัตยกรรมใหม่ได้สกัดฟีเจอร์ลงตาราง Parquet เรียบร้อยแล้ว
> - **Zero-Disk Streaming Footprint**: ในการรัน Ingestion รอบใหม่ ระบบใช้สถาปัตยกรรมสตรีมมิ่งที่ดาวน์โหลดเฉพาะ 5 Core Bands สกัดค่าพิกัดสถานีลงตาราง และลบไฟล์ราสเตอร์ดิบทิ้งให้อัตโนมัติ (`cleanup_raw=True`) ทำให้ไม่เปลืองพื้นที่ Google Drive / Local Disk แม้แต่เมกะไบต์เดียว!

---

#### 3.10 ชุดทดลอง Day / Night Split — Core-4 Trees และ Deep Learning Suite (4+1 Sub-Pipelines สำหรับ Colab GPU)
เพื่อรองรับพลวัตบรรยากาศกลางวัน (`06:00–17:59 ICT`) และกลางคืน (`18:00–05:59 ICT`) ระบบมีชุด Benchmark แยกโมเดล **Single 24h vs Day / Night Split** บน GroupKFold (by `station_code`) + Out-of-Time 2026 (`>= 2026-01-01`) โดยมีทั้งฝั่ง **Core-4 Trees** (`scripts/benchmark_day_night.py`) และฝั่ง **Deep Learning 4 สถาปัตยกรรม (Pure PyTorch)** ที่แยกเป็น **4 Sub-Pipelines อิสระ + 1 Script กลาง**:

| Pipeline ย่อย | สถาปัตยกรรม (สเปกใน `ai-docs/dl-arc/`) | อินพุต | Params (Pure Sat) | Loss ค่าเริ่มต้น (เปลี่ยนผ่าน `--loss` ได้) |
| :--- | :--- | :---: | :---: | :---: |
| `scripts/dl/run_01_temporal_ir_net.py` | **01. Physics-Gated Temporal IR-Net** (Dilated 1D-TCN + PLR Static Topo + Residual FiLM) | 48h Seq (`T=17`) + 8 Topo | ~316k | `tweedie` (`p=1.3`) |
| `scripts/dl/run_02_tabm.py` | **02. TabM** (BatchEnsemble `k=32` + Piecewise-Linear Embeddings) | 2D Single-Row (`34`/`45` cols) | ~566k | `tweedie` (`p=1.3`) |
| `scripts/dl/run_03_itransformer.py` | **03. iTransformer** (Inverted Variate-Token Pre-LN Transformer) | 48h Variate Tokens (`35` tokens) | ~466k | `tweedie` (`p=1.3`) |
| `scripts/dl/run_04_tft_lite.py` | **04. TFT-Lite** (Static/Dynamic VSN + LSTM + Shared-Value IMHA) | 48h Seq (`T=17`) + 8 Static | ~316k | `pinball` (Non-Crossing `P10/P50/P90`) |

> [!NOTE]
> **Causal 48h Timeline & Colab Crash-Safety**:
> - สำหรับโมเดล Sequence (`01`, `03`, `04`) ระบบจะสร้าง `CausalTimelineIndex` บนข้อมูล 24 ชม. ต่อเนื่อง **ก่อน** แยก target เป็นกลางวัน/กลางคืน เพื่อให้แถวช่วงเช้ายังคงมองเห็นสัญญาณการเย็นตัวและ inversion ย้อนหลัง 48 ชม. จากคืนก่อนหน้าได้ครบถ้วนโดยไม่มี Data Leakage
> - ทุก Sub-Pipeline รองรับ Mixed Precision AMP (`fp16` บน T4 / `bf16` บน L4/A100) และบันทึก Checkpoint ราย Fold ลง Google Drive อัตโนมัติ (หาก Colab หลุด รันคำสั่งเดิมซ้ำจะ **Resume ต่อจาก Fold ที่เหลือทันที**)

```bash
# 1) ตรวจสอบจำนวนแถว Day/Night และ Schema ก่อนเริ่มเทรน (Dry-Run)
!python scripts/dl/run_02_tabm.py \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs \
    --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --dry-run

# 2) รันแยกทีละ Pipeline ย่อย (เปิดแยก Colab Tab หรือรันทีละโมเดล)
!python scripts/dl/run_01_temporal_ir_net.py --dir-data /content/drive/MyDrive/dust_project/data --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3
!python scripts/dl/run_02_tabm.py            --dir-data /content/drive/MyDrive/dust_project/data --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3
!python scripts/dl/run_03_itransformer.py    --dir-data /content/drive/MyDrive/dust_project/data --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3
!python scripts/dl/run_04_tft_lite.py        --dir-data /content/drive/MyDrive/dust_project/data --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3

# 3) หรือรันผ่าน Script กลาง (เลือกบางตัว เช่น --models 01,02 หรือ --models all พร้อม --subprocess คืน VRAM ทุกโมเดล)
!python scripts/benchmark_dl_day_night.py \
    --models all --subprocess \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs \
    --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3

# 4) รวมผลจากทุก Sub-Pipeline + เทียบกับผล Core-4 Day/Night + คำนวณทั้ง Single 24h & Day/Night DL Blend (NNLS + RegBlend)
!python scripts/benchmark_dl_day_night.py \
    --aggregate-only \
    --dir-output /content/drive/MyDrive/dust_project/outputs \
    --pollutant pm25 --blend-reg 0.15
```

**สรุปผล Benchmark จริงรอบ `2026-12-01` (Strict Out-of-Time 2026, Air4Thai PM2.5 — `n_train = 311,372`, `n_oot = 157,462`, 183 สถานี):**
> รายงานฉบับเต็ม: [`outputs/reports/2026-12-1/day_night/day_night_benchmark_pm25.md`](outputs/reports/2026-12-1/day_night/day_night_benchmark_pm25.md) และ [`outputs/reports/2026-12-1/day_night_dl/dl_day_night_leaderboard_pm25.md`](outputs/reports/2026-12-1/day_night_dl/dl_day_night_leaderboard_pm25.md)

| โมเดล (ตัวดีสุดของแต่ละสถาปัตยกรรม) | โหมดอินพุต | ชุดฟีเจอร์ | Regime ที่ดีสุด | **OOT All MAE** | **OOT R²** | Day / Night MAE | AQI Acc (%) | High-Risk Recall (%) | Gap (OOT−OOF) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **04. TFT-Lite** (`pinball`) | 48h Seq | `full` | **Single 24h** | **6.449** | **0.6512** | 6.422 / 6.478 | **60.07** | 66.85 | **0.045** |
| **DL-NNLS Blend (4 archs)** | Seq+Tab | `pure_satellite` | Day/Night | **6.491** | **0.6324** | 6.432 / 6.554 | 59.31 | 68.58 | 0.682 |
| **01. Temporal IR-Net** (`tweedie`) | 48h Seq | `full` | **Single 24h** | **6.633** | **0.6351** | 6.601 / 6.667 | 58.86 | **68.93** | 0.736 |
| **03. iTransformer** (`tweedie`) | 48h Seq | `full` | Day/Night | **7.018** | **0.5738** | 6.956 / 7.085 | 56.17 | 62.32 | -0.065 |
| *Core-4 Trees (ML Ref)* | *Tabular* | *`full`* | *Day/Night* | *7.618* | *0.5146* | *7.413 / 7.838* | *51.52* | *54.51* | *0.406* |
| **02. TabM** (`tweedie`) | Tabular | `full` | Day/Night | **7.857** | **0.5009** | 7.688 / 8.037 | 50.60 | 54.68 | -0.329 |

- **ข้อค้นพบสำคัญจากรอบ v1**:
  1. **บริบทเวลา 48 ชั่วโมง (Causal Sequence)** คือตัวแปรชี้ขาด — ลด OOT MAE จาก ML Trees ลงได้ถึง **`-1.169 µg/m³` (~15.3%)**, เพิ่ม $R^2$ ขึ้น `+0.1366`, และปิดช่องว่างความคลาดเคลื่อนกลางวัน–กลางคืนเหลือเพียง `0.056 µg/m³`
  2. **Single 24h ชนะ Day/Night Split** บนโมเดล Sequence ตัวท็อป (`TFT-Lite`, `Temporal IR-Net`) เพราะโมเดลเห็นวัฏจักรกลางวัน–กลางคืนครบ 48 ชม. โดยไม่ต้องแบ่งครึ่งข้อมูลเทรน
  3. **โหมดดาวเทียมล้วน (`pure_satellite`) ของ DL** (`6.491` Blend / `6.627` TFT-Lite) ยังคงชนะ ML `full` (`7.618`) ไปกว่า `1.0 µg/m³`
  4. เวอร์ชันปรับปรุงรองรับ `--dropout`, `--input-noise`, `--skip-day-night` และ `DL-Seq RegBlend` (Regularized OOF MAE Simplex) สำหรับทั้ง Single 24h และ Day/Night

---

#### 3.11 ชุดทดลอง Next-Gen v2 — 5 แนวทางต่อยอด (4 Sub-Pipelines ใหม่ `05–08` + Hybrid DL & Lag-GBDT Meta-Stack)
แยกสคริปต์กลางใหม่ (`scripts/benchmark_dl_v2.py`) และโฟลเดอร์เอาต์พุตใหม่ (`outputs/<pol>/{models,reports}/dl_v2/`) เพื่อไม่กระทบผลทดสอบ v1 เดิม โดยรวบรวมครบทั้ง **5 แนวทางต่อยอด** จากบทเรียนของรอบ v1 (ค่าเริ่มต้นรัน **Single 24h** และแยก isolated subprocess ทุก pipeline เพื่อคืน RAM/VRAM 100%):

| แนวทาง / Key | สคริปต์ Sub-Pipeline | สถาปัตยกรรม / แนวคิดหลัก | Loss ค่าเริ่มต้น | จุดเด่นเฉพาะทาง |
| :--- | :--- | :--- | :---: | :--- |
| **Dir 1 (`ir_pinball`, `ir_hybrid`)** | `scripts/dl/run_01_temporal_ir_net.py` | **01b/01c. Temporal IR-Net + Strong Reg** (`wd=3e-2`, `drop=0.25`, `channel_drop`, `input_noise=0.03`) | `pinball` / `hybrid` | ทดสอบลด OOT−OOF gap ของ IR-Net ด้วย Pinball & Hybrid Huber+Tweedie |
| **Dir 2 (`05` / `vsn_tcn_patch`)** | `scripts/dl/run_05_vsn_tcn_patch.py` | **[05. VSN-TCN-Patch Hybrid](ai-docs/dl-arc/05_vsn_tcn_patch_hybrid.md)** (Static/Dynamic VSN + Causal Dilated TCN + Causal PatchAttn 9h + IMHA) | `pinball` | รวม VSN+Pinball ของ TFT-Lite เข้ากับความเร็วของ TCN และ PatchTST |
| **Dir 3 (`06` / `ssm_gru_vsn`)** | `scripts/dl/run_06_ssm_gru_vsn.py` | **[06. Cloud-Gated Selective-SSM / GRU + VSN](ai-docs/dl-arc/06_cloud_gated_ssm_gru_vsn.md)** (Pure-PyTorch Mamba-Lite + Residual GRU + Static FiLM) | `pinball` | กักเก็บสถานะฝุ่นข้ามช่วงเมฆบัง (`obs_mask=0`) โดยไม่ต้องคอมไพล์ CUDA ext |
| **Dir 4 (`07` / `lag_gbdt`)** | `scripts/dl/run_07_lag_gbdt.py` | **[07. 48h Causal Lag-Enriched GBDT](ai-docs/dl-arc/07_causal_lag_gbdt_hybrid.md)** (`XGBoost` + `LightGBM` ทั้ง Tweedie & L1 บนฟีเจอร์ lag/rolling 48h) | `tweedie+l1` | ยกระดับ Tree ให้เห็นประวัติ 48 ชม. เพื่อทำ **Hybrid DL + GBDT Meta-Stack** |
| **Dir 5 (`08` / `st_sat_gnn`)** | `scripts/dl/run_08_spatiotemporal_gnn.py` | **[08. Spatio-Temporal Satellite GNN (`ST-SatGNN`)](ai-docs/dl-arc/08_spatiotemporal_sat_gnn.md)** (48h Self-TCN + Edge-Conditioned Spatial GATv2 `K=6` จุดรอบข้าง) | `pinball` | จับการพัดพากลุ่มควันข้ามพื้นที่ (`<=250 km`) แบบ **Zero Neighbor Target Leakage** |

```bash
# 1) รันครบทั้ง 5 แนวทางรวดเดียว (Single 24h) + สร้าง v2 Master Leaderboard & Hybrid DL+GBDT Meta-Stack
!python scripts/benchmark_dl_v2.py \
    --models all \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs \
    --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3

# 2) รันเฉพาะ 4 Pipeline ใหม่จริง (05, 06, 07, 08)
!python scripts/benchmark_dl_v2.py \
    --models new4 \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs \
    --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3

# 3) หรือรันแยกทีละ Pipeline (เช่น แยกแท็บ Colab GPU)
!python scripts/dl/run_05_vsn_tcn_patch.py     --dir-data /content/drive/MyDrive/dust_project/data --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3
!python scripts/dl/run_06_ssm_gru_vsn.py       --dir-data /content/drive/MyDrive/dust_project/data --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3
!python scripts/dl/run_07_lag_gbdt.py          --dir-data /content/drive/MyDrive/dust_project/data --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3
!python scripts/dl/run_08_spatiotemporal_gnn.py --dir-data /content/drive/MyDrive/dust_project/data --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --feature-sets pure_satellite,full --cv 3

# 4) รวมผล v2 + อ้างอิง v1/Core-4 + สร้าง Hybrid DL + Lag-GBDT Meta-Stack (RegBlend & NNLS)
!python scripts/benchmark_dl_v2.py \
    --aggregate-only \
    --dir-output /content/drive/MyDrive/dust_project/outputs \
    --pollutant pm25 --blend-reg 0.15

# 5) เทรนชุดฟีเจอร์ใหม่ full_ecmwf (ECMWF Wind + Rain + Temp/Dewpoint + Cloud + BLH + Derived Physics) ได้ทั้ง dl_v1 และ dl_v2:
!python scripts/benchmark_dl_day_night.py \
    --models all --subprocess --feature-sets full_ecmwf \
    --matrix /content/drive/MyDrive/dust_project/data/expansion/05_assembled/unified_pm25_matrix_2020_2026.parquet \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --cv 3

!python scripts/benchmark_dl_v2.py \
    --models all --feature-sets full_ecmwf \
    --matrix /content/drive/MyDrive/dust_project/data/expansion/05_assembled/unified_pm25_matrix_2020_2026.parquet \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs --pollutant pm25 --providers Air4Thai --cv 3
```

---

#### 3.12 ขยายข้อมูลย้อนหลัง 2020–2023 แบบแบ่งเฟสและรายเดือน (`scripts/expand_historical_dataset.py`)
ออกแบบมาเพื่อให้ครอบคลุมวัฏจักร ENSO เต็มรอบ (**La Niña 2020–2022 → El Niño 2023–2024 → 2025–2026**) ด้วยข้อมูลรายเดือนแยกโฟลเดอร์ตามปี (`01_ground_truth/`, `02_satellite_ir/`, `03_weather_ecmwf/`, `04_monthly_features/`, `05_assembled/`) พร้อมเขียนไฟล์แบบ Atomic + Manifest (`manifest_pm25.json`) สามารถหยุดและรันต่อได้ทุกเมื่อ:

- **สภาพอากาศ (W3 — Unified Open-Meteo ECMWF IFS 9 km)**: ใช้ `src/data/openmeteo_ecmwf_loader.py` (`models=ecmwf_ifs`, ย้อนหลังครบตั้งแต่ปี 2017) ครอบคลุม **ทุกปี 2020–2026** เพื่อให้ข้อมูลอดีตและ `2024–2026` ใช้โมเดลอุตุฯ มาตรฐานเดียวกัน (แก้ปัญหา HII ไม่มีข้อมูล 2020–2023 และตัด Domain Shift) พร้อมเก็บตัวแปรเสริม (`blh_m`, `wind_u10`, `wind_v10`, `temp_2m_c`, `precip_mm`, `cloud_cover_pct`)
- **ดาวเทียม Himawari-8/9 ครบทั้งประเทศ**: โหลด Segments `[3, 4, 5]` ครบ 5 แบนด์หลัก + สกัด **12 Spatial Textures (`3×3` และ `rad3 7×7`)** จาก Satpy Scene โดยตรงก่อนลบ `.DAT` ทันที และสลับ `H08` (`< 2022-12-13 05:00 UTC`) → `H09` อัตโนมัติ (Cadence คงที่ `3h`)
- **Ground Truth ทุก Provider**: โหลดครบทุกสถานีในไทยที่มีบน OpenAQ (`--provider all`) โดยคงคอลัมน์ `provider` ไว้สำหรับแยกเทรน `Air4Thai` / `AirGradient`
- **Auto-Check & Skip ของที่ขาดจริง (`unavailable_pm25.json` / `unavailable_report_pm25.md`)**: แยกชัดเจนระหว่างของที่ **ไม่มีจริงบนต้นทาง** (เช่น JMA outage / เดือนที่ไม่มีบน OpenAQ → บันทึกเข้า Registry และข้ามอัตโนมัติไม่โหลดซ้ำ ยกเว้นสั่ง `--retry-unavailable`) กับ **Error ชั่วคราว** (เน็ตหลุด/timeout → เก็บเป็น partial เพื่อ auto-retry รอบถัดไป)
- **Auto-Backup ตัวเก่า + Promote / Rollback พร้อมใช้กับ Pipeline Train เดิมทันที**: Phase 5 จะทำ SHA-256 Backup ให้ `features/unified_pm25_matrix.parquet` เดิมไว้ใน `features/backups/` อัตโนมัติ และหากใส่ `--promote` จะสลับ `unified_pm25_matrix_2020_2026.parquet` เข้าแทนที่แบบ Atomic ทำให้ทุกสคริปต์เทรนเดิม (`run_pipeline.py`, `benchmark_day_night.py`, `benchmark_dl_day_night.py`, `benchmark_dl_v2.py`) ใช้งานต่อได้ทันทีโดยไม่ต้องแก้โค้ด (และย้อนกลับได้ตลอดด้วย `--phase rollback`)

```bash
# ⭐ วิธีแนะนำ (คำสั่งเดียวจบ): Auto-check สถานะ -> ดาวน์โหลดต่อจากจุดเดิม -> ข้ามของที่ขาดจริง -> Backup ตัวเก่า -> สลับใช้งานทันที
!python scripts/expand_historical_dataset.py --phase auto --promote --s3-only \
    --dir-data /content/drive/MyDrive/dust_project/data

# 0) ตรวจสถานะความคืบหน้าทุกเฟส + รายการที่ขาดจริง + สถานะ Backup (ออฟไลน์ ไม่ต่อเน็ต)
!python scripts/expand_historical_dataset.py --phase status \
    --dir-data /content/drive/MyDrive/dust_project/data

# หรือเลือกรันแยกทีละเฟสก็ได้ (หยุดกลางคันแล้วรันซ้ำหรือสลับไปใช้ --phase auto ได้เลย):
# 1) Phase 1: ดาวน์โหลด Ground Truth รายเดือน (2020-2023, ครบทุก provider)
!python scripts/expand_historical_dataset.py --phase 1 \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --years 2020,2021,2022,2023 --provider all --s3-only

# 2) Phase 2: สกัด Himawari-8/9 IR + 12 Textures (แนะนำรันทีละปี หยุดแล้วรันต่อได้กลางเดือน)
!python scripts/expand_historical_dataset.py --phase 2 \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --years 2020 --segments 3,4,5 --cadence-hours 3 --checkpoint-interval 20

# 3) Phase 3: ดาวน์โหลดอากาศ Open-Meteo ECMWF IFS ครบทุกปี 2020-2026 (รวมปี 2024-2026 เพื่อให้ distribution เดียวกัน)
!python scripts/expand_historical_dataset.py --phase 3 \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --weather-years 2020,2021,2022,2023,2024,2025,2026 --cadence-hours 3

# 4) Phase 4: ประกอบฟีเจอร์รายเดือน 2020-2023 (ยังไม่ impute, ต่อเนื่องข้ามรอยต่อเดือน)
!python scripts/expand_historical_dataset.py --phase 4 \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --years 2020,2021,2022,2023

# 5) Phase 5: Auto-Backup ตัวเก่า -> รวมไฟล์ 2020-2026 (Impute เฉพาะ < 2026-01-01) -> --promote สลับเข้า active matrix
!python scripts/expand_historical_dataset.py --phase 5 --promote \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --years 2020,2021,2022,2023 --split-date 2026-01-01

# 6) หากต้องการย้อนกลับไปใช้ไฟล์ 2024-2026 เดิมจาก Backup:
!python scripts/expand_historical_dataset.py --phase rollback \
    --dir-data /content/drive/MyDrive/dust_project/data
```

---

#### 3.13 การสร้างรายงานรายภูมิภาค/รายสถานี และ DL Explainability (Post-Hoc Analysis)
สคริปต์วิเคราะห์เชิงลึกแบบ Read-Only จาก Checkpoint และ Prediction Parquets ที่บันทึกไว้แล้ว (รองรับอัตโนมัติทั้ง v1 `day_night_dl/` และ v2 `dl_v2/` รวมถึงชุดฟีเจอร์ `pure_satellite`, `full`, `full_ecmwf`):

```bash
# 1) รายงานความแม่นยำแยก 5 ภูมิภาคของไทย + รายสถานี (CSV + Markdown) ทั้ง v1 และ v2
!python scripts/generate_regional_station_reports.py \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs \
    --suite auto --pollutant pm25 --split oot

# 2) รายงาน DL Explainability ครบชุด (Pure-PyTorch GradientSHAP + VSN/Attention/FiLM/Spatial + Exact K-Fold Group/Feature PFI + 48h Ablation + กราฟ PNG)
!python scripts/generate_dl_explainability_reports.py \
    --dir-data /content/drive/MyDrive/dust_project/data \
    --dir-output /content/drive/MyDrive/dust_project/outputs \
    --suite auto --pollutant pm25
```

---

### 4. คำสั่งการตรวจสอบและทดสอบระบบ (Auditing & Testing)

#### 4.1 ตรวจสอบความถูกต้องของข้อมูล (Zero-Mock Verification Gate)
ตรวจสอบว่าไม่มีข้อมูลจำลอง (Mock/Synthetic data) ปะปน และข้อมูลทั้งหมดเป็นของจริง 100%:
```bash
python run_pipeline.py --audit
```

#### 4.2 รันชุดทดสอบอัตโนมัติ (Automated Tests)
รัน Unit Tests และ Integration Tests ทั้งหมดด้วย pytest:
```bash
# รันการทดสอบทั้งหมด
pytest -v tests/

# รันเฉพาะการทดสอบ Phase 4 (การฝึกสอนโมเดล)
pytest -v tests/test_phase4.py

# รันเฉพาะการทดสอบ Phase 5 (การประเมินผลและสร้างแผนที่)
pytest -v tests/test_phase5.py

# รันเฉพาะการทดสอบโมเดล PM10
pytest -v tests/test_pm10.py

# รันเฉพาะการทดสอบ Day/Night Core-4, Deep Learning Suite (v1 + Next-Gen v2) และไปป์ไลน์ขยายข้อมูล 2020-2026
pytest -v tests/test_day_night_benchmark.py tests/test_dl_day_night_pipeline.py tests/test_dl_v2_pipeline.py tests/test_historical_expansion.py
```

---

### 5. ตารางสรุปพารามิเตอร์ CLI ทั้งหมด (`run_pipeline.py`)

| พารามิเตอร์ (Flag) | ตัวเลือก / รูปแบบ | ค่าเริ่มต้น | รายละเอียด |
| :--- | :--- | :---: | :--- |
| `--phase` | `1`, `1b`, `2`, `3`, `4`, `5`, `all` | `1` | เลือกเฟสของไปป์ไลน์ที่ต้องการรัน (`4`: เทรนโมเดล, `5`: ประเมินผล/ทำแผนที่, `all`: ครบวงจร) |
| `--pollutant` | `pm25`, `pm10`, `all` | `pm25` | มลพิษเป้าหมายที่ต้องการเทรนและประเมิน |
| `--resolution` | `3.0`, `2.0`, `1.0`, `0.5` | `2.0` | ขนาดกริดเชิงพื้นที่ที่ต้องการเจาะจงวิเคราะห์ (กิโลเมตร) |
| `--model` | `ensemble`, `lightgbm`, `catboost`, `xgboost`, `random_forest` | `ensemble` | สถาปัตยกรรมโมเดลที่ต้องการใช้ (CLI เปิด 5 ตัวเลือก; `extra_trees`/`figs`/`nystroem` รันผ่าน `ensemble` Septet เท่านั้น) |
| `--smoke-test` | *flag (ไม่ต้องใส่ค่า)* | - | รันแบบรวดเร็วบนเครื่อง Dev ด้วยข้อมูลตัวอย่างของจริง |
| `--full` | *flag (ไม่ต้องใส่ค่า)* | - | รันโหมด Full Multi-Year (2024–2026: Train 2024-2025 / Test 2026) |
| `--start-date` | `YYYY-MM-DD` หรือ `YYYY-MM-DD HH:MM:SS` | `None` | วันที่เริ่มต้นดึงข้อมูล |
| `--end-date` | `YYYY-MM-DD` หรือ `YYYY-MM-DD HH:MM:SS` | `None` | วันที่สิ้นสุดดึงข้อมูล |
| `--split-date` | `YYYY-MM-DD` | `2026-01-01` | วันที่ใช้ตัดแบ่ง Train และ Test set |
| `--cadence-hours` | ตัวเลขจำนวนเต็ม เช่น `1`, `3`, `6` | `3` | ความถี่ในการดาวน์โหลดภาพดาวเทียม (ชั่วโมง) |
| `--train-segments` | ตัวเลขคั่นด้วยจุลภาค เช่น `4` | `4` | เซกเมนต์ดาวเทียมสำหรับชุดเทรน (เริ่มต้น: `4` ครอบคลุม 574 สถานี 92.9% ของประเทศ สปีดขึ้น 3 เท่า) |
| `--test-segments` | ตัวเลขคั่นด้วยจุลภาค เช่น `3,4,5` | `3,4,5` | เซกเมนต์ดาวเทียมสำหรับชุดทดสอบและเตือนภัย (เริ่มต้น: `3,4,5` ครอบคลุม 100% ทั่วไทยรวมภาคใต้) |
| `--satellite-segments` | ตัวเลขคั่นด้วยจุลภาค เช่น `4` หรือ `3,4,5` | `None` | บังคับใช้เซกเมนต์ดาวเทียมชุดเดียวกันทั้ง Train และ Test ทั่วไป |
| `--region` | `all`, `north`, `northeast`, `central`, `east`, `south`, `bangkok` | `None` | กรองสถานีตรวจวัดตามภูมิภาคของไทย |
| `--provider` | `all`, `air4thai` | `all` | กรองแหล่งข้อมูลสถานีภาคพื้นดิน: `all` (ทุกสถานีทั่วไทย 618+ แห่ง ทั้ง Air4Thai และเซ็นเซอร์เครือข่าย) หรือ `air4thai` (เฉพาะสถานีมาตรฐาน คพ. 262 แห่ง) |
| `--max-stations` | ตัวเลขจำนวนเต็ม เช่น `10`, `20`, `50` | `None` | กำหนดจำนวนสถานี OpenAQ สูงสุดที่ต้องการดึง |
| `--location-ids` | รหัสคั่นด้วยจุลภาค เช่น `225642,368399` | `None` | กำหนดรหัส Location ID ของ OpenAQ ที่ต้องการเจาะจง |
| `--audit` | *flag (ไม่ต้องใส่ค่า)* | - | ตรวจสอบ Data Provenance และ Code Integrity Gate (Phase 1B) |
| `--dir-data` | Path โฟลเดอร์ เช่น `/content/data` | `data/` | กำหนดโฟลเดอร์เก็บข้อมูลดิบ, แคชดาวเทียม และฟีเจอร์ (รองรับ Google Drive / Colab) |
| `--dir-output` | Path โฟลเดอร์ เช่น `/content/outputs` | `outputs/` | กำหนดโฟลเดอร์บันทึกผลลัพธ์โมเดล, แผนที่ Nowcast และรายงานผลประเมิน |

---

### 6. ผลลัพธ์ที่ได้หลังจากการเทรน (Output Artifacts)

เมื่อรันไปป์ไลน์สำเร็จ ไฟล์ผลลัพธ์จะถูกจัดเก็บแยกตามชนิดสารมลพิษใน `outputs/<pollutant>/`:

- **โมเดลที่ฝึกสอนแล้ว (`outputs/<pollutant>/models/`)**:
  - `ensemble_<pollutant>_2km.joblib`: ไฟล์ Stacking Ensemble พร้อมน้ำหนัก NNLS
  - `oof_predictions_<pollutant>_2km.parquet`: ผลการทำนาย Out-Of-Fold สำหรับตรวจสอบ
  - `model_metadata.json`: ข้อมูลบันทึกประวัติการเทรนและไฮเปอร์พารามิเตอร์
  - `day_night_core4/`: โมเดล Core-4 แยก Single 24h / Day / Night พร้อม Router Manifest
  - `day_night_dl/<arch>/`: ไฟล์ PyTorch Checkpoints ราย Fold (`fold_*.pt`), `oof_preds.parquet`, `oot_preds.parquet`, `stitched_day_night_*.parquet`, และ `day_night_dl_router_*.json` สำหรับ `DayNightDLPredictor`
- **แผนที่ผลการพยากรณ์ (`outputs/<pollutant>/maps/`)**:
  - `nowcast_<pollutant>_500m.tif`, `nowcast_<pollutant>_1km.tif`, `2km.tif`, `3km.tif`: ไฟล์ราสเตอร์ GeoTIFF พิกัด UTM 47N
  - `nowcast_<pollutant>_<res>.parquet`: พิกัดกริดพร้อมค่าทำนายละเอียด
  - `nowcast_<pollutant>_<res>.html`: แผนที่แบบ Interactive ส่องดูระดับค่าฝุ่นผ่านเบราว์เซอร์
  - `nowcast_<pollutant>_<res>.png`: แผนที่ภาพนิ่งระดับประเทศ
- **รายงานและแผนภูมิประเมินผล (`outputs/<pollutant>/evaluation/` และ `reports/`)**:
  - กราฟ Parity Scatter Plot, Residual Analysis, AQI Confusion Matrix, Feature Importance Consensus
  - `multi_resolution_benchmark_<pollutant>.csv`: สรุปตัวชี้วัด $R^2$, MAE, RMSE, Latency เปรียบเทียบครบ 4 ขนาดกริด
  - `reports/day_night_dl/`: รายงานแยกรายสถาปัตยกรรม (`<arch>/dl_<arch>_<pollutant>.{md,json,csv}`) และตาราง Leaderboard รวม (`dl_day_night_leaderboard_<pollutant>.{md,csv,json}`) พร้อมน้ำหนัก NNLS Blend

---

## การอ้างอิงทางวิชาการ (Citation)

หากนำโครงร่างงานวิจัย, โค้ดต้นฉบับ หรือผลการทดลองนี้ไปใช้ในการศึกษาค้นคว้า โปรดอ้างอิง:

```bibtex
@article{dust_satellite_thailand2026,
  title   = {Multi-Resolution Himawari-9 Infrared Radiance and Directional Atmospheric Dynamics for Real-Time Surface PM2.5 and PM10 Nowcasting in Thailand},
  author  = {Korarit and Collaborators},
  journal = {GitHub Scientific Repository},
  year    = {2026},
  url     = {https://github.com/korarit/dust-from-satellite-image-thailand}
}
```

### เอกสารอ้างอิงทางวิชาการหลัก (Key Scientific References)
1. **Ackerman, S. A.** (1997). "Remote sensing aerosols using satellite infrared observations". *J. Geophys. Res. Atmos.*, 102(D14), 17069–17079. [DOI: 10.1029/96JD03066](https://doi.org/10.1029/96JD03066)
2. **Prata, A. J.** (1989). "Observations of volcanic ash clouds in the 10–12 $\mu\text{m}$ window using AVHRR/2 data". *Int. J. Remote Sens.*, 10(4–5), 751–761. [DOI: 10.1080/01431168908903916](https://doi.org/10.1080/01431168908903916)
3. **Bessho, K. et al.** (2016). "An Introduction to Himawari-8/9—Japan's New-Generation Geostationary Meteorological Satellites". *J. Meteorol. Soc. Jpn.*, 94(2), 151–183. [DOI: 10.2151/jmsj.2016-009](https://doi.org/10.2151/jmsj.2016-009)
4. **Lensky, I. M., & Rosenfeld, D.** (2008). "Clouds-Aerosols-Precipitation Satellite Analysis Tool (CAPSAT)". *Atmos. Chem. Phys.*, 8(22), 6739–6753. [DOI: 10.5194/acp-8-6739-2008](https://doi.org/10.5194/acp-8-6739-2008)
5. **Wooster, M. J. et al.** (2005). "Retrieval of biomass combustion rates and fuel mass consumption estimates from thermal infrared satellite imagery". *Remote Sens. Environ.*, 95(4), 432–443. [DOI: 10.1016/j.rse.2005.01.008](https://doi.org/10.1016/j.rse.2005.01.008)
6. **Che, H. et al.** (2019). "Estimation of surface PM2.5 concentrations using Himawari-8 aerosol optical depth and infrared brightness temperature differences over East China". *Atmos. Environ.*, 215, 116864. [DOI: 10.1016/j.atmosenv.2019.116864](https://doi.org/10.1016/j.atmosenv.2019.116864)
7. **Zhang, H. et al.** (2020). "Estimating hourly ground-level PM2.5 concentrations using Himawari-8 AHI data over China". *Remote Sens.*, 12(11), 1770. [DOI: 10.3390/rs12111770](https://doi.org/10.3390/rs12111770)
8. **Schmit, T. L. et al.** (2017). "A closer look at the ABI on the GOES-R series". *Bull. Am. Meteorol. Soc.*, 98(4), 681–698. [DOI: 10.1175/BAMS-D-15-00229.1](https://doi.org/10.1175/BAMS-D-15-00229.1)
9. **Horton, D. E. et al.** (2014). "Occurrence and persistence of future atmospheric stagnation events". *Nat. Clim. Chang.*, 4, 698–703. [DOI: 10.1038/nclimate2272](https://doi.org/10.1038/nclimate2272)

---

## สัญญาอนุญาตและกิตติกรรมประกาศ (License & Acknowledgements)

- **สัญญาอนุญาต (License)**: เผยแพร่ภายใต้สัญญาอนุญาต [MIT License](LICENSE)
- **ข้อมูลภาพถ่ายดาวเทียม**: ขอขอบคุณสำนักงานอุตุนิยมวิทยาแห่งประเทศญี่ปุ่น (JMA) ผ่านโครงการ NOAA / AWS Open Data Program
- **ข้อมูลภูมิประเทศ**: ข้อมูล Copernicus DEM GLO-30 จากองค์การอวกาศยุโรป (ESA)
- **ข้อมูลโทรมาตรและคุณภาพอากาศภาคพื้นดิน**: สถาบันสารสนเทศทรัพยากรน้ำ (องค์การมหาชน) (สสน. - HII) และแพลตฟอร์ม OpenAQ Data (ซึ่งเป็นศูนย์รวมข้อมูลสถานีตรวจวัดคุณภาพอากาศมาตรฐานของไทย ทั้ง Air4Thai ของกรมควบคุมมลพิษ และเครือข่าย DustBoy)
