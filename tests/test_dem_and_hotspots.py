"""Tests for DEM check/repair, FIRMS causal hotspot enrichment, and training schema integration."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import rasterio
from rasterio.transform import from_origin

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.enrich_matrix_dem_and_hotspots import (  # noqa: E402
    RegionalDEMRaster,
    compute_causal_hotspot_features,
    compute_clear_sky_btd_anomaly_14d,
    load_firms_hotspots,
    patch_dem_columns,
)
from scripts.repair_master_grid_dem import (  # noqa: E402
    audit_master_grid,
    extract_dem_stats_fast,
)
from src.features.feature_matrix_builder import (  # noqa: E402
    FULL_ECMWF_COLUMNS,
    HOTSPOT_FEATURE_COLUMNS,
    SAT_BTD_ANOM_COLUMNS,
    PhysicsFallbackImputer,
    resolve_active_feature_columns,
)
from src.models.dl.datasets import CausalTimelineIndex  # noqa: E402
from src.models.lag_gbdt import build_causal_lag_feature_matrix  # noqa: E402


def test_audit_and_extract_dem_from_geotiff(tmp_path):
    dem_dir = tmp_path / "dem"
    dem_dir.mkdir()
    tif_path = dem_dir / "Copernicus_DSM_COG_10_N16_00_E100_00_DEM.tif"

    # 300x300 raster covering [100.0..101.0] x [16.0..17.0] with realistic sloped elevation ~40..120m
    h, w = 300, 300
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dem_arr = 40.0 + 0.2 * xx + 0.1 * yy
    transform = from_origin(100.0, 17.0, 1.0 / w, 1.0 / h)
    with rasterio.open(
        tif_path,
        "w",
        driver="GTiff",
        height=h,
        width=w,
        count=1,
        dtype="float32",
        crs="EPSG:4326",
        transform=transform,
    ) as dst:
        dst.write(dem_arr, 1)

    grid_df = pd.DataFrame({
        "grid_id": ["G1", "G2"],
        "centroid_lat": [16.50, 16.82],
        "centroid_lon": [100.50, 100.26],
        "elevation_m": [1.0, 1.0],
        "elevation_std": [10.0, 8.0],
        "slope_deg": [1.0, 0.8],  # synthetic 0.1 * std
        "aspect_sin": [0.0, 0.0],
        "aspect_cos": [1.0, 1.0],
        "dist_coast_km": [200.0, 200.0],
    })

    before = audit_master_grid(grid_df, dem_dir)
    assert before["n_elev_eq_1"] == 2
    assert before["n_synthetic_placeholder"] == 2

    repaired, stats = extract_dem_stats_fast(grid_df, {(16, 100): tif_path})
    assert stats["cells_updated"] == 2
    assert np.all(repaired["elevation_m"].to_numpy() > 45.0)
    assert np.all(repaired["relief_m"].to_numpy() > 0.0)


def test_causal_hotspot_features_strict_causality_and_upwind(tmp_path):
    # Base station at (18.80, 99.00), t0 = 2026-03-15 12:00 UTC, wind blowing East (u10=4.0, v10=0.0)
    t0 = pd.Timestamp("2026-03-15 12:00:00", tz="UTC")
    df = pd.DataFrame({
        "grid_id": ["ST1", "ST1"],
        "station_code": ["ST1", "ST1"],
        "timestamp": [t0, t0 + pd.Timedelta(hours=3)],
        "lat": [18.80, 18.80],
        "lon": [99.00, 99.00],
        "wind_u10": [4.0, -4.0],   # t0: blowing East (upwind=West); t0+3h: blowing West (upwind=East)
        "wind_v10": [0.0, 0.0],
        "blh_m": [400.0, 400.0],
        "elevation_m": [300.0, 300.0],
        # Legacy columns must be dropped cleanly when re-enriching
        "hotspot_count_100km_24h": [99.0, 99.0],
        "hotspot_log_frp_100km_24h": [9.9, 9.9],
    })

    # Write FIRMS CSV:
    # 1) ~40km West (lon ~ 98.62) at t0 - 3h -> upwind at t0 (~40km / 14.4 km/h = 2.8h travel time!)
    # 2) ~150km West (lon ~ 97.57) at t0 - 12h -> upwind at t0 (~150km / 14.4 km/h = 10.4h travel time!)
    # 3) ~40km East (lon ~ 99.38) at t0 - 3h -> DOWNWIND at t0 (align=0), UPWIND at t0+3h
    # 4) ~4km East (lon ~ 99.04) at t0 + 1min -> strictly future for t0 (excluded at t0, upwind at t0+3h)
    firms_dir = tmp_path / "firms"
    firms_dir.mkdir()
    firms_csv = firms_dir / "viirs_test.csv"
    pd.DataFrame([
        {"latitude": 18.80, "longitude": 98.62, "acq_date": "2026-03-15", "acq_time": "0900", "frp": 50.0, "confidence": "n"},
        {"latitude": 18.80, "longitude": 97.57, "acq_date": "2026-03-15", "acq_time": "0000", "frp": 80.0, "confidence": "h"},
        {"latitude": 18.80, "longitude": 99.38, "acq_date": "2026-03-15", "acq_time": "0900", "frp": 50.0, "confidence": "n"},
        {"latitude": 18.80, "longitude": 99.04, "acq_date": "2026-03-15", "acq_time": "1201", "frp": 100.0, "confidence": "h"},
        # Low confidence noise must be dropped
        {"latitude": 18.80, "longitude": 98.95, "acq_date": "2026-03-15", "acq_time": "0800", "frp": 999.0, "confidence": "l"},
    ]).to_csv(firms_csv, index=False)

    hotspots = load_firms_hotspots(firms_dir)
    assert len(hotspots) == 4  # low-confidence dropped
    hotspots["elevation_m"] = 300.0

    out = compute_causal_hotspot_features(df, hotspots)
    assert "hotspot_count_100km_24h" not in out.columns
    assert "hotspot_log_frp_100km_24h" not in out.columns
    assert out.loc[0, "hotspot_upwind_frp_200km_48h"] > 0.0

    # Strict causality: fire 4 (12:01 UTC) MUST be excluded at t0 (12:00 UTC) and included at t0+3h
    hs_future = hotspots[hotspots["lon"].between(99.01, 99.10)].copy()
    out_fut = compute_causal_hotspot_features(df, hs_future)
    assert out_fut.loc[0, "hotspot_upwind_frp_200km_48h"] == pytest.approx(0.0, abs=1e-6)
    assert out_fut.loc[1, "hotspot_upwind_frp_200km_48h"] > 0.5

    # Compare upwind score when ONLY fire 1 (West) vs ONLY fire 3 (East) exists with Eastward wind
    hs_west = hotspots[hotspots["lon"] < 98.7].copy()
    hs_east = hotspots[(hotspots["lon"] > 99.2)].copy()
    out_w = compute_causal_hotspot_features(df.iloc[[0]], hs_west)
    out_e = compute_causal_hotspot_features(df.iloc[[0]], hs_east)
    assert out_w.loc[0, "hotspot_upwind_frp_200km_48h"] > 0.5
    assert out_e.loc[0, "hotspot_upwind_frp_200km_48h"] == pytest.approx(0.0, abs=1e-6)

    # Physics check 1a (Fix 1 - Local): For local fire (~15 km), stagnant low BLH + weak wind traps smoke > ventilated
    import pyproj
    df_stag = df.iloc[[0]].copy()
    df_stag["blh_m"] = 150.0
    df_stag["wind_u10"] = 1.5
    df_vent = df.iloc[[0]].copy()
    df_vent["blh_m"] = 1500.0
    df_vent["wind_u10"] = 5.0
    loc_ux, loc_uy = pyproj.Transformer.from_crs("EPSG:4326", "EPSG:32647", always_xy=True).transform(98.86, 18.80)
    hs_local = pd.DataFrame([{
        "lat": 18.80, "lon": 98.86, "frp": 50.0,
        "acq_ts_sec": int((t0 - pd.Timedelta(hours=2)).timestamp()),
        "ux_km": float(loc_ux / 1000.0),
        "uy_km": float(loc_uy / 1000.0),
        "elevation_m": 300.0,
    }])
    s_stag = compute_causal_hotspot_features(df_stag, hs_local).loc[0, "hotspot_upwind_frp_200km_48h"]
    s_vent = compute_causal_hotspot_features(df_vent, hs_local).loc[0, "hotspot_upwind_frp_200km_48h"]
    assert s_stag > s_vent * 2.0

    # Physics check 1b (Fix 1 - Far-field nocturnal decoupling):
    # For a distant fire (~150 km), shallow nocturnal inversion (BLH=50m) decouples aloft smoke (< daytime BLH=600m)
    hs_far = pd.DataFrame([{
        "lat": 18.80, "lon": 97.57, "frp": 100.0,
        "acq_ts_sec": int(t0.timestamp()),
        "ux_km": float(hotspots.loc[hotspots["lon"] < 98.0, "ux_km"].iloc[0]),
        "uy_km": float(hotspots.loc[hotspots["lon"] < 98.0, "uy_km"].iloc[0]),
        "elevation_m": 300.0,
    }])
    df_far_night = pd.DataFrame([{
        "timestamp": t0 + pd.Timedelta(hours=21), "lat": 18.80, "lon": 99.00,
        "wind_u10": 2.0, "wind_v10": 0.0, "blh_m": 50.0, "elevation_m": 300.0,
    }])
    df_far_day = df_far_night.copy()
    df_far_day["blh_m"] = 600.0
    s_far_night = compute_causal_hotspot_features(df_far_night, hs_far).loc[0, "hotspot_upwind_frp_200km_48h"]
    s_far_day = compute_causal_hotspot_features(df_far_day, hs_far).loc[0, "hotspot_upwind_frp_200km_48h"]
    assert s_far_day > s_far_night * 2.0

    # Physics check 2a: Vertical elevation decoupling (mountain station at 1300m above 300m valley fire)
    df_mtn = df_stag.copy()
    df_mtn["elevation_m"] = 1300.0
    s_mtn = compute_causal_hotspot_features(df_mtn, hs_local).loc[0, "hotspot_upwind_frp_200km_48h"]
    assert s_stag > s_mtn * 2.5

    # Physics check 2b (Fix 2 - DEM Mountain Ridge Barrier):
    # Flat DEM vs 1500m mountain range midway between fire (97.57E) and station (99.00E)
    flat_raster = np.full((100, 200), 300.0, dtype=np.float32)
    ridge_raster = flat_raster.copy()
    ridge_raster[:, 75:115] = 1800.0  # ridge across ~98.0..98.4E
    dem_flat = RegionalDEMRaster(flat_raster, lat_min=18.0, lat_max=19.0, lon_min=97.0, lon_max=99.5, step_deg=0.0125)
    dem_ridge = RegionalDEMRaster(ridge_raster, lat_min=18.0, lat_max=19.0, lon_min=97.0, lon_max=99.5, step_deg=0.0125)
    s_flat = compute_causal_hotspot_features(df_far_day, hs_far, regional_dem=dem_flat).loc[0, "hotspot_upwind_frp_200km_48h"]
    s_ridge = compute_causal_hotspot_features(df_far_day, hs_far, regional_dem=dem_ridge).loc[0, "hotspot_upwind_frp_200km_48h"]
    assert s_flat > s_ridge * 3.0

    # Physics check 3a: Advection travel-time matching (150km fire under 2 m/s wind takes ~21h; age=1h << age=21h)
    df_adv = pd.DataFrame({
        "timestamp": [t0 + pd.Timedelta(hours=1), t0 + pd.Timedelta(hours=21)],
        "lat": [18.80, 18.80],
        "lon": [99.00, 99.00],
        "wind_u10": [2.0, 2.0],
        "wind_v10": [0.0, 0.0],
        "blh_m": [600.0, 600.0],
        "elevation_m": [300.0, 300.0],
    })
    out_adv = compute_causal_hotspot_features(df_adv, hs_far)
    assert out_adv.loc[1, "hotspot_upwind_frp_200km_48h"] > out_adv.loc[0, "hotspot_upwind_frp_200km_48h"] * 2.0

    # Physics check 3b (Fix 3): Far small-fire filter (d>80km & FRP<5MW -> 0), 100m wind, rain washout
    hs_far_small = hs_far.copy()
    hs_far_small["frp"] = 3.5
    assert compute_causal_hotspot_features(df_far_day, hs_far_small).loc[0, "hotspot_upwind_frp_200km_48h"] == pytest.approx(0.0, abs=1e-6)

    df_100m = df_far_day.copy()
    df_100m["wind_u10"] = -2.0   # 10m valley drainage blows opposite (would zero out far fire if used!)
    df_100m["wind_u100"] = 2.0   # 100m transport wind blows from fire -> station
    df_100m["wind_v100"] = 0.0
    assert compute_causal_hotspot_features(df_100m, hs_far).loc[0, "hotspot_upwind_frp_200km_48h"] > 0.05

    df_rain = df_far_day.copy()
    df_rain["precip_mm"] = 4.0
    s_rain = compute_causal_hotspot_features(df_rain, hs_far).loc[0, "hotspot_upwind_frp_200km_48h"]
    assert s_far_day > s_rain * 2.0


def test_clear_sky_btd_anomaly_14d_strict_causality_and_day_night():
    # 10 daytime (06:00 UTC = 13:00 ICT) + 10 nighttime (18:00 UTC = 01:00 ICT) rows at 1 station
    rows = []
    base_ts = pd.Timestamp("2026-03-01 06:00:00", tz="UTC")
    for d in range(10):
        # Day: clean clear-sky baseline btd_15_13 = -1.0 for days 0..7, day 8 cloudy (excluded), day 9 haze (-4.0)
        is_cloud = (d == 8)
        b15_day = -10.0 if is_cloud else (-4.0 if d == 9 else -1.0)
        b11_day = 10.0 if is_cloud else (4.0 if d == 9 else 1.0)
        rows.append({
            "grid_id": "G1", "timestamp": base_ts + pd.Timedelta(days=d),
            "bt_b13": 210.0 if is_cloud else 295.0,
            "cloud_occluded_flag": 1.0 if is_cloud else 0.0,
            "cloud_cover_pct": 95.0 if is_cloud else 10.0,
            "btd_15_13": b15_day, "btd_13_11": b11_day,
        })
        # Night: baseline btd_15_13 = +0.5 (different diurnal level!)
        rows.append({
            "grid_id": "G1", "timestamp": base_ts + pd.Timedelta(days=d, hours=12),
            "bt_b13": 288.0, "cloud_occluded_flag": 0.0, "cloud_cover_pct": 10.0,
            "btd_15_13": 0.5, "btd_13_11": 2.0,
        })
    df = pd.DataFrame(rows)
    out = compute_clear_sky_btd_anomaly_14d(df)

    # First day & first night have NO prior clear-sky history -> strictly 0.0 (zero self-leakage!)
    assert out.loc[0, "btd_15_13_anom_14d"] == pytest.approx(0.0)
    assert out.loc[1, "btd_15_13_anom_14d"] == pytest.approx(0.0)
    # Cloudy row (day 8, idx 16) -> 0.0 and does NOT pollute day 9 baseline!
    assert out.loc[16, "btd_15_13_anom_14d"] == pytest.approx(0.0)
    # Day 9 (idx 18, haze btd_15_13=-4.0 vs clear daytime baseline -1.0) -> anomaly = -3.0!
    assert out.loc[18, "btd_15_13_anom_14d"] == pytest.approx(-3.0, abs=1e-4)
    assert out.loc[18, "btd_13_11_anom_14d"] == pytest.approx(+3.0, abs=1e-4)
    # Night 9 (idx 19, btd_15_13=+0.5 vs clear nighttime baseline +0.5) -> anomaly = 0.0 (uncontaminated by daytime!)
    assert out.loc[19, "btd_15_13_anom_14d"] == pytest.approx(0.0, abs=1e-4)


def test_patch_dem_columns_on_matrix(tmp_path):
    grid_path = tmp_path / "master.parquet"
    pd.DataFrame({
        "grid_id": ["G1"],
        "centroid_lat": [16.82],
        "centroid_lon": [100.26],
        "elevation_m": [48.5],
        "elevation_std": [4.2],
        "slope_deg": [0.9],
        "aspect_sin": [0.1],
        "aspect_cos": [0.9],
        "tpi_index": [-1.2],
        "relief_m": [12.0],
        "dist_coast_km": [340.0],
    }).to_parquet(grid_path, index=False)

    mat = pd.DataFrame({
        "grid_id": ["G1"],
        "lat": [16.82],
        "lon": [100.26],
        "elevation_m": [1.0],
        "dist_coast_km": [238.0],
    })
    patched = patch_dem_columns(mat, grid_path)
    assert patched.loc[0, "elevation_m"] == pytest.approx(48.5)
    assert patched.loc[0, "dist_coast_km"] == pytest.approx(340.0)
    assert patched.loc[0, "tpi_index"] == pytest.approx(-1.2)


def test_pipeline_schema_and_lag_gbdt_support_hotspots():
    assert HOTSPOT_FEATURE_COLUMNS == ["hotspot_upwind_frp_200km_48h"]
    assert SAT_BTD_ANOM_COLUMNS == ["btd_15_13_anom_14d", "btd_13_11_anom_14d"]
    for col in HOTSPOT_FEATURE_COLUMNS + SAT_BTD_ANOM_COLUMNS:
        assert col in FULL_ECMWF_COLUMNS

    # Legacy frame without hotspots: resolve_active_feature_columns omits them cleanly
    legacy = pd.DataFrame({"bt_b13": [290.0, 291.0], "elevation_m": [10.0, 20.0]})
    act_legacy = resolve_active_feature_columns(legacy, FULL_ECMWF_COLUMNS)
    assert all(c not in act_legacy for c in HOTSPOT_FEATURE_COLUMNS)

    # Enriched frame with single Gaussian-plume hotspot column: unlocked & imputed cleanly
    enriched = pd.DataFrame({
        "grid_id": ["G1", "G1", "G1"],
        "station_code": ["G1", "G1", "G1"],
        "timestamp": pd.date_range("2026-03-01", periods=3, freq="3h", tz="UTC"),
        "bt_b13": [290.0, 291.0, 292.0],
        "elevation_m": [10.0, 10.0, 10.0],
        "hotspot_upwind_frp_200km_48h": [2.1, np.nan, 2.4],
    })
    act_enr = resolve_active_feature_columns(enriched, FULL_ECMWF_COLUMNS)
    for col in HOTSPOT_FEATURE_COLUMNS:
        assert col in act_enr

    imp = PhysicsFallbackImputer().fit(enriched).transform(enriched)
    assert imp["hotspot_upwind_frp_200km_48h"].isna().sum() == 0

    dyn_cols = ["bt_b13"] + list(HOTSPOT_FEATURE_COLUMNS)
    tl = CausalTimelineIndex.build(enriched, dynamic_cols=dyn_cols, static_cols=["elevation_m"], seq_len=3, cadence_hours=3.0)
    X_lag, names = build_causal_lag_feature_matrix(enriched, tl, np.arange(len(enriched)), base_feature_cols=dyn_cols)
    assert X_lag.shape[0] == 3
    assert any("hotspot_upwind_frp_200km_48h" in nm for nm in names)
