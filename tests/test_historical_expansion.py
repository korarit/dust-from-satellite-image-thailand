"""
Unit & Integration Tests for 5-Phase Historical Dataset Expansion Pipeline
Covers:
  1. Himawari 2D spatial texture extraction (12 features: 3x3 + rad3 7x7 + OOB NaN).
  2. Open-Meteo ECMWF IFS loader (JSON parsing, QA bounds, wind U/V physics, HTTP 400
     optional-variable fallback, atomic monthly Parquet writes & instant resume).
  3. 4-directional ECMWF weather gradient engine (N/S/E/W quadrants + local fallback).
  4. Cross-month temporal continuity (delta_bt13_rate_per_hour across month boundary).
  5. End-to-end Phase 4 + Phase 5 assembly (non-destructive merge with 2024-2026 matrix,
     ECMWF weather unification, train-only PhysicsFallbackImputer fit, solar B07 single
     correction, per-year exports, and H08-vs-H09 audit report).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data.himawari_ir_loader import extract_station_textures_from_2d  # noqa: E402
from src.data.openmeteo_ecmwf_loader import (  # noqa: E402
    BONUS_WEATHER_COLUMNS,
    CORE_HOURLY_VARS,
    OpenMeteoECMWFLoader,
    OpenMeteoRateLimitError,
    atomic_write_parquet,
    classify_openmeteo_429,
    parse_openmeteo_batch_response,
)
from src.features.feature_matrix_builder import (  # noqa: E402
    FULL_MULTIMODAL_COLUMNS,
    SAT_TEXTURE_COLUMNS,
    WEATHER_FEATURE_COLUMNS,
)
from src.features.satellite_tabularizer import B07_SOLAR_CORRECTION_SCALE_K  # noqa: E402

import scripts.expand_historical_dataset as exp  # noqa: E402


# ==============================================================================
# 1. HIMAWARI 12-TEXTURE EXTRACTION TESTS
# ==============================================================================

def test_extract_station_textures_exact_values_and_oob():
    """Verifies exact 3x3 & 7x7 stats, physical QA filtering, and OOB NaN preservation."""
    h, w = 11, 11
    b13 = np.full((h, w), 290.0, dtype=np.float32)
    b15 = np.full((h, w), 288.0, dtype=np.float32)

    # Create a known 3x3 pattern centered at (5, 5)
    b13[4:7, 4:7] = np.array([
        [285.0, 286.0, 287.0],
        [288.0, 290.0, 292.0],
        [293.0, 294.0, 295.0],
    ], dtype=np.float32)
    # Inject one physically invalid pixel outside 3x3 but inside 7x7 -> must be ignored
    b13[2, 2] = 99.0

    rows = np.array([5, 0, 5], dtype=np.int64)
    cols = np.array([5, 0, 5], dtype=np.int64)
    valid_mask = np.array([True, True, False], dtype=bool)

    tex = extract_station_textures_from_2d(b13, b15, rows, cols, valid_mask)
    assert set(SAT_TEXTURE_COLUMNS).issubset(tex.keys())

    # Station 0 at (5, 5): exact 3x3 stats
    w3 = b13[4:7, 4:7]
    assert np.isclose(tex["b13_mean_3x3"][0], float(w3.mean()), atol=1e-4)
    assert np.isclose(tex["b13_std_3x3"][0], float(w3.std()), atol=1e-4)
    assert np.isclose(tex["b13_min_3x3"][0], 285.0, atol=1e-4)
    assert np.isclose(tex["b13_max_3x3"][0], 295.0, atol=1e-4)
    assert np.isclose(tex["b15_mean_3x3"][0], 288.0, atol=1e-4)
    assert np.isclose(tex["b15_std_3x3"][0], 0.0, atol=1e-4)
    # Invalid pixel 99.0K at (2, 2) must NOT corrupt rad3 mean (should remain ~290K)
    assert 288.0 <= float(tex["b13_mean_rad3"][0]) <= 292.0

    # Station 1 at corner (0, 0): valid edge clipping
    assert np.isclose(tex["b13_mean_3x3"][1], 290.0, atol=1e-4)

    # Station 2: valid_mask=False -> strictly NaN (Zero-Mock)
    for col in SAT_TEXTURE_COLUMNS:
        assert np.isnan(tex[col][2]), f"{col} should be NaN for invalid station"


# ==============================================================================
# 2. OPEN-METEO ECMWF IFS LOADER TESTS
# ==============================================================================

def _make_mock_openmeteo_item(times: List[str], pressure: List[float], rh: List[float],
                              wspd: List[float], wdir: List[float],
                              blh: List[float] | None = None) -> Dict[str, Any]:
    hourly: Dict[str, Any] = {
        "time": times,
        "surface_pressure": pressure,
        "relative_humidity_2m": rh,
        "temperature_2m": [30.0] * len(times),
        "dew_point_2m": [22.0] * len(times),
        "wind_speed_10m": wspd,
        "wind_direction_10m": wdir,
        "precipitation": [0.0] * len(times),
        "cloud_cover": [25.0] * len(times),
    }
    if blh is not None:
        hourly["boundary_layer_height"] = blh
    return {"hourly": hourly}


def test_parse_openmeteo_batch_response_physics_and_qa():
    """Checks 3h cadence filter, physical QA bounds, and meteorological wind U/V signs."""
    times = ["2021-01-01T00:00", "2021-01-01T01:00", "2021-01-01T03:00", "2021-01-01T06:00"]
    stns = pd.DataFrame([
        {"station_code": "S1", "latitude": 13.75, "longitude": 100.50},
        {"station_code": "S2", "latitude": 18.79, "longitude": 98.98},
    ])
    payload = [
        # S1: 00:00 North wind (0 deg -> u=0, v=-10), 03:00 East wind (90 deg -> u=-10, v=0), 06:00 invalid pressure/RH
        _make_mock_openmeteo_item(
            times,
            pressure=[1012.0, 1011.0, 1010.0, 700.0],
            rh=[65.0, 66.0, 70.0, 125.0],
            wspd=[10.0, 5.0, 10.0, -3.0],
            wdir=[0.0, 45.0, 90.0, 180.0],
            blh=[850.0, 900.0, 1200.0, 9000.0],
        ),
        _make_mock_openmeteo_item(
            times,
            pressure=[980.0, 980.0, 981.0, 982.0],
            rh=[55.0, 56.0, 58.0, 60.0],
            wspd=[4.0, 4.0, 4.0, 4.0],
            wdir=[180.0, 180.0, 180.0, 180.0],
            blh=[600.0, 650.0, 700.0, 750.0],
        ),
    ]

    df = parse_openmeteo_batch_response(payload, stns, cadence_hours=3, model_name="ecmwf_ifs")
    # 01:00 filtered out -> 3 timestamps x 2 stations = 6 rows
    assert len(df) == 6
    assert set(df["timestamp_utc"].dt.hour.unique()) == {0, 3, 6}
    assert (df["weather_source"] == "openmeteo_ecmwf_ifs").all()
    assert set(BONUS_WEATHER_COLUMNS).issubset(df.columns)

    s1_00 = df[(df["station_code"] == "S1") & (df["timestamp_utc"].dt.hour == 0)].iloc[0]
    assert np.isclose(s1_00["wind_u10"], 0.0, atol=1e-4)
    assert np.isclose(s1_00["wind_v10"], -10.0, atol=1e-4)

    s1_03 = df[(df["station_code"] == "S1") & (df["timestamp_utc"].dt.hour == 3)].iloc[0]
    assert np.isclose(s1_03["wind_u10"], -10.0, atol=1e-4)
    assert np.isclose(s1_03["wind_v10"], 0.0, atol=1e-4)

    # Out-of-bounds values at 06:00 become NaN
    s1_06 = df[(df["station_code"] == "S1") & (df["timestamp_utc"].dt.hour == 6)].iloc[0]
    assert np.isnan(s1_06["surface_pressure"])
    assert np.isnan(s1_06["relative_humidity_2m"])
    assert np.isnan(s1_06["wind_speed_10m"])
    assert np.isnan(s1_06["blh_m"])


def test_openmeteo_loader_http400_fallback_and_resume(tmp_path: Path):
    """Verifies HTTP 400 fallback drops optional var and resume skips cached months."""
    stns = pd.DataFrame([{"station_code": "S1", "latitude": 13.75, "longitude": 100.50}])
    loader = OpenMeteoECMWFLoader(batch_size=5, request_delay_sec=0.0)
    calls: List[str] = []

    def fake_request(url: str) -> Tuple[Any, int | None, str]:
        calls.append(url)
        if "boundary_layer_height" in url:
            return None, 400, "HTTP 400: invalid variable boundary_layer_height"
        return _make_mock_openmeteo_item(
            ["2021-01-01T00:00", "2021-01-01T03:00"],
            pressure=[1012.0, 1011.0],
            rh=[65.0, 68.0],
            wspd=[3.0, 4.0],
            wdir=[90.0, 90.0],
            blh=None,
        ), 200, ""

    loader._request_json = fake_request  # type: ignore[method-assign]

    saved = loader.fetch_year_to_monthly_parquets(
        year=2021, months=[1], stations_df=stns, out_root=tmp_path, cadence_hours=3, resume=True
    )
    assert 1 in saved and saved[1].exists()
    assert len(calls) == 2  # 1st failed 400 with optional var, 2nd succeeded with CORE_HOURLY_VARS
    assert loader._include_optional_vars is False
    for core_v in CORE_HOURLY_VARS:
        assert core_v in calls[1]

    # Second call with resume=True must make ZERO network requests
    calls.clear()
    saved2 = loader.fetch_year_to_monthly_parquets(
        year=2021, months=[1], stations_df=stns, out_root=tmp_path, cadence_hours=3, resume=True
    )
    assert 1 in saved2
    assert len(calls) == 0


def test_openmeteo_batch_checkpoint_emergency_flush_and_resume(tmp_path: Path):
    """
    Verifies intra-year batch checkpointing:
      - Periodic checkpoint every N batches + emergency flush on mid-year failure
      - Resuming skips all already-saved stations (even if batch_size changes!)
      - Finalizing writes monthly Parquets and cleans up .partial.parquet & sidecar JSON
    """
    stns = pd.DataFrame([
        {"station_code": f"S{i:02d}", "latitude": 13.5 + i * 0.05, "longitude": 100.2 + i * 0.05}
        for i in range(1, 8)  # 7 stations
    ])
    times = ["2020-01-01T00:00", "2020-02-01T03:00"]

    fetched_batches_run1: List[List[str]] = []

    loader1 = OpenMeteoECMWFLoader(
        batch_size=2, request_delay_sec=0.0, checkpoint_every_batches=2
    )
    loader1._include_optional_vars = False

    def fake_fetch_run1(batch_stations: pd.DataFrame, start_date: str, end_date: str, cadence_hours: int = 3):
        codes = batch_stations["station_code"].tolist()
        # Simulate failing on the 4th batch (S07) after 3 batches (S01..S06) succeeded:
        # Batch 1-2 were saved by periodic checkpoint (cp_interval=2); Batch 3 (S05,S06) is
        # saved by emergency flush before the daily rate limit error propagates!
        if len(fetched_batches_run1) == 3:
            raise OpenMeteoRateLimitError("Daily API request limit exceeded", limit_type="daily")
        fetched_batches_run1.append(codes)
        payload = [
            _make_mock_openmeteo_item(times, [1012.0, 1011.0], [60.0, 62.0], [3.0, 4.0], [90.0, 180.0])
            for _ in codes
        ]
        return parse_openmeteo_batch_response(payload, batch_stations, cadence_hours=cadence_hours)

    loader1.fetch_batch = fake_fetch_run1  # type: ignore[method-assign]

    with pytest.raises(OpenMeteoRateLimitError) as exc_info:
        loader1.fetch_year_to_monthly_parquets(
            year=2020, months=[1, 2], stations_df=stns, out_root=tmp_path, cadence_hours=3, resume=True
        )
    assert exc_info.value.limit_type == "daily"
    assert fetched_batches_run1 == [["S01", "S02"], ["S03", "S04"], ["S05", "S06"]]

    # Verify partial files + checkpoint metadata exist on disk with all 6 completed stations
    year_dir = tmp_path / "2020"
    assert (year_dir / "weather_ecmwf_2020-01.partial.parquet").exists()
    assert (year_dir / "weather_ecmwf_2020-02.partial.parquet").exists()
    assert not (year_dir / "weather_ecmwf_2020-01.parquet").exists()
    cp_json = year_dir / ".weather_ecmwf_2020_checkpoint.json"
    assert cp_json.exists()
    cp_meta = json.loads(cp_json.read_text(encoding="utf-8"))
    assert cp_meta["completed_stations"] == ["S01", "S02", "S03", "S04", "S05", "S06"]

    # Run 2 with a DIFFERENT batch_size (3 instead of 2) -> must fetch ONLY ["S07"]!
    fetched_batches_run2: List[List[str]] = []
    loader2 = OpenMeteoECMWFLoader(batch_size=3, request_delay_sec=0.0, checkpoint_every_batches=2)
    loader2._include_optional_vars = False

    def fake_fetch_run2(batch_stations: pd.DataFrame, start_date: str, end_date: str, cadence_hours: int = 3):
        codes = batch_stations["station_code"].tolist()
        fetched_batches_run2.append(codes)
        payload = [
            _make_mock_openmeteo_item(times, [1012.0, 1011.0], [60.0, 62.0], [3.0, 4.0], [90.0, 180.0])
            for _ in codes
        ]
        return parse_openmeteo_batch_response(payload, batch_stations, cadence_hours=cadence_hours)

    loader2.fetch_batch = fake_fetch_run2  # type: ignore[method-assign]

    saved = loader2.fetch_year_to_monthly_parquets(
        year=2020, months=[1, 2], stations_df=stns, out_root=tmp_path, cadence_hours=3, resume=True
    )
    assert fetched_batches_run2 == [["S07"]]
    assert set(saved.keys()) == {1, 2}
    for m in (1, 2):
        df_m = pd.read_parquet(saved[m])
        assert set(df_m["station_code"].unique()) == {f"S{i:02d}" for i in range(1, 8)}
        assert not (year_dir / f"weather_ecmwf_2020-{m:02d}.partial.parquet").exists()
    assert not cp_json.exists()


def test_openmeteo_smart_429_minutely_hourly_daily(monkeypatch: pytest.MonkeyPatch):
    """Verifies HTTP 429 classification and wait durations for minutely, hourly, daily, and Retry-After."""
    import io
    import urllib.error
    import urllib.request

    assert classify_openmeteo_429('{"reason":"Minutely API request limit exceeded. Please try again in one minute."}') == "minutely"
    assert classify_openmeteo_429('{"reason":"Hourly API request limit exceeded. Please try again in the next hour."}') == "hourly"
    assert classify_openmeteo_429('{"reason":"Daily API request limit exceeded. Please try again tomorrow."}') == "daily"

    loader = OpenMeteoECMWFLoader(
        request_delay_sec=0.0,
        max_retries=3,
        minutely_wait_sec=65.0,
        hourly_wait_sec=600.0,
        max_hourly_retries=2,
    )

    # Pure wait computation checks
    assert loader._compute_429_wait_sec("minutely", 0) == 65.0
    assert loader._compute_429_wait_sec("minutely", 1) == 75.0
    assert loader._compute_429_wait_sec("minutely", 0, retry_after_header="40") == 42.0
    # Hourly near top-of-hour (:56 -> 240s left -> 240 + 15 = 255s < 600s)
    assert loader._compute_429_wait_sec("hourly", 0, now_epoch=3360.0) == 255.0
    # Hourly far from top-of-hour (:10 -> 3000s left -> capped at 600s)
    assert loader._compute_429_wait_sec("hourly", 0, now_epoch=600.0) == 600.0

    # End-to-end _request_json with mocked urlopen + sleep
    sleeps: List[float] = []
    monkeypatch.setattr("src.data.openmeteo_ecmwf_loader.time.sleep", lambda s: sleeps.append(float(s)))

    class FakeResp:
        status = 200
        def read(self):
            return b'{"hourly":{"time":["2020-01-01T00:00"]}}'
        def __enter__(self):
            return self
        def __exit__(self, *a):
            return False

    def _make_429(reason: str, headers: Dict[str, str] | None = None):
        body = json.dumps({"error": True, "reason": reason}).encode("utf-8")
        return urllib.error.HTTPError(
            url="https://example.test", code=429, msg="Too Many Requests",
            hdrs=headers or {}, fp=io.BytesIO(body),
        )

    # 1. Minutely 429 -> waits 65s, then succeeds
    seq1 = iter([
        _make_429("Minutely API request limit exceeded. Please try again in one minute."),
        FakeResp(),
    ])
    def fake_urlopen1(req, timeout=60):
        item = next(seq1)
        if isinstance(item, Exception):
            raise item
        return item
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen1)
    payload, status, _ = loader._request_json("https://example.test")
    assert status == 200 and isinstance(payload, dict)
    assert sleeps == [65.0]

    # 2. Hourly 429 -> waits hourly window, then succeeds
    sleeps.clear()
    monkeypatch.setattr("src.data.openmeteo_ecmwf_loader.time.time", lambda: 600.0)
    seq2 = iter([
        _make_429("Hourly API request limit exceeded. Please try again in the next hour."),
        FakeResp(),
    ])
    def fake_urlopen2(req, timeout=60):
        item = next(seq2)
        if isinstance(item, Exception):
            raise item
        return item
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen2)
    payload, status, _ = loader._request_json("https://example.test")
    assert status == 200 and isinstance(payload, dict)
    assert sleeps == [600.0]

    # 3. Daily 429 -> fails fast with ZERO sleeps
    sleeps.clear()
    def fake_urlopen3(req, timeout=60):
        raise _make_429("Daily API request limit exceeded. Please try again tomorrow.")
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen3)
    payload, status, err = loader._request_json("https://example.test")
    assert payload is None and status == 429 and "Daily" in err
    assert sleeps == []


# ==============================================================================
# 3. DIRECTIONAL WEATHER, TEMPORAL CONTINUITY & MANIFEST TESTS
# ==============================================================================

def test_parse_int_list_and_manifest_atomic(tmp_path: Path):
    assert exp.parse_int_list("2020,2021-2023") == [2020, 2021, 2022, 2023]
    assert exp.parse_int_list("1-3,11-12,2") == [1, 2, 3, 11, 12]

    m_path = tmp_path / "manifest_pm25.json"
    mf = exp.ExpansionManifest(m_path, pollutant="pm25")
    mf.record("phase1_gt", "2020-01", "completed", rows=1234, stations=42)

    mf2 = exp.ExpansionManifest(m_path, pollutant="pm25")
    assert mf2.data["phases"]["phase1_gt"]["2020-01"]["rows"] == 1234
    assert mf2.data["phases"]["phase1_gt"]["2020-01"]["stations"] == 42


def test_directional_weather_quadrants_and_isolated_fallback():
    """Verifies N/S/E/W pressure gradient physics + local fallback for isolated station."""
    ts = pd.Timestamp("2021-01-15 00:00:00")
    # 5-station cross around Bangkok (~0.25 deg ~ 27 km) + 1 isolated station in Phuket
    weather_df = pd.DataFrame([
        {"station_code": "C", "timestamp_utc": ts, "latitude": 13.75, "longitude": 100.50, "surface_pressure": 1012.0, "relative_humidity_2m": 60.0, "blh_m": 800.0, "weather_source": "openmeteo_ecmwf_ifs"},
        {"station_code": "N", "timestamp_utc": ts, "latitude": 14.00, "longitude": 100.50, "surface_pressure": 1015.0, "relative_humidity_2m": 55.0, "blh_m": 750.0, "weather_source": "openmeteo_ecmwf_ifs"},
        {"station_code": "S", "timestamp_utc": ts, "latitude": 13.50, "longitude": 100.50, "surface_pressure": 1009.0, "relative_humidity_2m": 75.0, "blh_m": 900.0, "weather_source": "openmeteo_ecmwf_ifs"},
        {"station_code": "E", "timestamp_utc": ts, "latitude": 13.75, "longitude": 100.75, "surface_pressure": 1013.0, "relative_humidity_2m": 62.0, "blh_m": 820.0, "weather_source": "openmeteo_ecmwf_ifs"},
        {"station_code": "W", "timestamp_utc": ts, "latitude": 13.75, "longitude": 100.25, "surface_pressure": 1011.0, "relative_humidity_2m": 58.0, "blh_m": 780.0, "weather_source": "openmeteo_ecmwf_ifs"},
        {"station_code": "ISO", "timestamp_utc": ts, "latitude": 7.88, "longitude": 98.39, "surface_pressure": 1008.5, "relative_humidity_2m": 82.0, "blh_m": 1100.0, "weather_source": "openmeteo_ecmwf_ifs"},
    ])
    target_df = weather_df[["station_code", "timestamp_utc", "latitude", "longitude"]].copy()
    target_df["elevation_m"] = 10.0

    out = exp.compute_directional_weather_features(
        target_df, weather_df, exclusion_radius_km=2.0, max_search_radius_km=150.0
    )
    row_c = out[out["station_code"] == "C"].iloc[0]
    assert np.isclose(row_c["p_north"], 1015.0, atol=1e-2)
    assert np.isclose(row_c["p_south"], 1009.0, atol=1e-2)
    assert np.isclose(row_c["p_east"], 1013.0, atol=1e-2)
    assert np.isclose(row_c["p_west"], 1011.0, atol=1e-2)
    assert row_c["delta_p_ns"] > 5.0
    assert row_c["delta_p_ew"] > 1.0
    assert row_c["pressure_grad_mag"] > 0.0
    assert np.isclose(row_c["blh_m"], 800.0, atol=1e-2)

    # Isolated station falls back cleanly to its own authentic ECMWF pressure & humidity
    row_iso = out[out["station_code"] == "ISO"].iloc[0]
    assert np.isclose(row_iso["pressure_mean_surround"], 1008.5, atol=1e-2)
    assert np.isclose(row_iso["humidity_mean_surround"], 82.0, atol=1e-2)
    assert np.isclose(row_iso["delta_p_ns"], 0.0, atol=1e-4)


def test_cross_month_temporal_rates_continuity():
    """Verifies Jan 31 21:00 -> Feb 01 00:00 carries continuous temporal tendency."""
    prev_tail = pd.DataFrame([{
        "station_code": "S1",
        "timestamp_utc": pd.Timestamp("2020-01-31 21:00:00"),
        "bt_b13": 290.0,
        "btd_15_13": -2.0,
    }])
    feb_df = pd.DataFrame([
        {"station_code": "S1", "timestamp_utc": pd.Timestamp("2020-02-01 00:00:00"), "bt_b13": 293.0, "btd_15_13": -1.4},
        {"station_code": "S1", "timestamp_utc": pd.Timestamp("2020-02-01 03:00:00"), "bt_b13": 299.0, "btd_15_13": -0.8},
    ])

    out = exp.compute_cross_month_temporal_rates(feb_df, prev_tail_df=prev_tail, max_dt_hours=24.0)
    assert len(out) == 2
    assert out.loc[0, "temporal_delta_valid"] == 1.0
    assert np.isclose(out.loc[0, "delta_bt13_rate_per_hour"], 1.0, atol=1e-4)  # (293 - 290) / 3h
    assert np.isclose(out.loc[0, "delta_btd15_13_rate_per_hour"], 0.2, atol=1e-4)
    assert np.isclose(out.loc[1, "delta_bt13_rate_per_hour"], 2.0, atol=1e-4)  # (299 - 293) / 3h


# ==============================================================================
# 4. END-TO-END PHASE 4 + PHASE 5 NON-DESTRUCTIVE ASSEMBLY TEST
# ==============================================================================

def test_phase4_and_phase5_end_to_end_non_destructive(tmp_path: Path):
    """
    Runs Phase 4 on synthetic 2020-12 & 2021-01 monthly files, then runs Phase 5
    merging with a synthetic existing 2024-2026 matrix. Verifies:
      - Original existing matrix on disk is untouched
      - 2024-2026 weather is unified to ECMWF IFS
      - PhysicsFallbackImputer fits ONLY on < 2026-01-01 (no OOT leakage)
      - 0 NaNs remain across FULL_MULTIMODAL_COLUMNS
      - btd_13_07 solar correction is applied ONCE (never double-applied)
      - Per-year files + unified 2020-2026 matrix + audit JSON/MD all exist
    """
    pol = "pm25"
    exp_dir = tmp_path / "historical_expansion"
    paths = exp.get_phase_paths(exp_dir, pol)
    manifest = exp.ExpansionManifest(paths["manifest"], pollutant=pol)

    # Synthetic 2km master grid covering 2 stations
    grid_path = tmp_path / "thailand_2km_master_grid.parquet"
    grid_rows = []
    for i, lat in enumerate(np.linspace(13.65, 13.85, 5)):
        for j, lon in enumerate(np.linspace(100.40, 100.60, 5)):
            grid_rows.append({
                "centroid_lat": float(lat),
                "centroid_lon": float(lon),
                "elevation_m": float(10.0 + i * 5.0 + j * 2.0),
                "elevation_std": 2.0,
                "slope_deg": 0.5,
                "aspect_sin": 0.1,
                "aspect_cos": 0.9,
                "dist_coast_km": 25.0,
            })
    atomic_write_parquet(pd.DataFrame(grid_rows), grid_path)

    stations = [
        ("OPENAQ_1", "Air4Thai", 13.75, 100.50),
        ("OPENAQ_2", "AirGradient", 13.80, 100.55),
    ]

    def _write_month_inputs(y: int, m: int, timestamps: List[pd.Timestamp], pm_base: float, bt13_base: float):
        gt_rows, sat_rows, w_rows = [], [], []
        for t_i, ts in enumerate(timestamps):
            for s_code, prov, lat, lon in stations:
                gt_rows.append({
                    "station_code": s_code,
                    "provider": prov,
                    "timestamp_utc": ts,
                    "observed_pm25": pm_base + t_i * 2.0,
                    "latitude": lat,
                    "longitude": lon,
                })
                bt13 = bt13_base + t_i * 1.5
                bt15 = bt13 - 1.5
                bt07 = bt13 + 3.0
                sat_row: Dict[str, Any] = {
                    "station_code": s_code,
                    "timestamp_utc": ts,
                    "bt_b07": bt07,
                    "bt_b10": bt13 - 20.0,
                    "bt_b11": bt13 - 2.0,
                    "bt_b13": bt13,
                    "bt_b15": bt15,
                    "cloud_occluded_flag": 0,
                    "satellite_source": "H08",
                }
                for tc in SAT_TEXTURE_COLUMNS:
                    sat_row[tc] = 290.0 if "mean" in tc or "min" in tc or "max" in tc else 1.0
                sat_rows.append(sat_row)
                w_rows.append({
                    "station_code": s_code,
                    "timestamp_utc": ts,
                    "latitude": lat,
                    "longitude": lon,
                    "surface_pressure": 1012.0 + (0.5 if s_code == "OPENAQ_1" else -0.5),
                    "relative_humidity_2m": 62.0,
                    "temp_2m_c": 29.0,
                    "dewpoint_2m_c": 21.0,
                    "wind_speed_10m": 3.5,
                    "wind_dir_10m_deg": 90.0,
                    "wind_u10": -3.5,
                    "wind_v10": 0.0,
                    "precip_mm": 0.0,
                    "cloud_cover_pct": 15.0,
                    "blh_m": 850.0,
                    "weather_source": "openmeteo_ecmwf_ifs",
                })
        atomic_write_parquet(pd.DataFrame(gt_rows), exp.gt_month_path(paths, pol, y, m))
        atomic_write_parquet(pd.DataFrame(sat_rows), exp.sat_month_path(paths, y, m))
        atomic_write_parquet(pd.DataFrame(w_rows), exp.weather_month_path(paths, y, m))

    _write_month_inputs(2020, 12, [pd.Timestamp("2020-12-31 18:00:00"), pd.Timestamp("2020-12-31 21:00:00")], 35.0, 290.0)
    _write_month_inputs(2021, 1, [pd.Timestamp("2021-01-01 00:00:00"), pd.Timestamp("2021-01-01 03:00:00")], 42.0, 293.0)

    # Also write Phase 3 ECMWF weather for 2026-01 (OOT) to verify existing-matrix weather refresh
    oot_ts = pd.Timestamp("2026-01-15 06:00:00")  # daytime Thailand (13:00 local)
    w_2026 = pd.DataFrame([
        {
            "station_code": s_code, "timestamp_utc": oot_ts, "latitude": lat, "longitude": lon,
            "surface_pressure": 1014.5, "relative_humidity_2m": 52.0, "temp_2m_c": 31.0,
            "dewpoint_2m_c": 20.0, "wind_speed_10m": 2.0, "wind_dir_10m_deg": 180.0,
            "wind_u10": 0.0, "wind_v10": 2.0, "precip_mm": 0.0, "cloud_cover_pct": 10.0,
            "blh_m": 1200.0, "weather_source": "openmeteo_ecmwf_ifs",
        }
        for s_code, _, lat, lon in stations
    ])
    atomic_write_parquet(w_2026, exp.weather_month_path(paths, 2026, 1))

    # Synthetic existing 2024-2026 matrix (with stale HII pressure 999.0 and one NaN bt_b10 in OOT)
    existing_path = tmp_path / "unified_pm25_matrix.parquet"
    existing_rows = []
    for s_code, prov, lat, lon in stations:
        row: Dict[str, Any] = {
            "grid_id": s_code,
            "station_code": s_code,
            "provider": prov,
            "timestamp": oot_ts,
            "timestamp_utc": oot_ts,
            "latitude": lat,
            "longitude": lon,
            "lat": lat,
            "lon": lon,
            "observed_pm25": 58.0,
            "bt_b07": 298.0,
            "bt_b10": np.nan,  # must be imputed using <2026 train median!
            "bt_b11": 291.0,
            "bt_b13": 294.0,
            "bt_b15": 292.5,
            "btd_15_13": -1.5,
            "btd_13_07": -4.0,
            "btd_13_10": 20.0,
            "btd_13_11": 3.0,
            "delta_bt13_rate_per_hour": 0.5,
            "delta_btd15_13_rate_per_hour": 0.1,
            "temporal_delta_valid": 1.0,
            "cloud_occluded_flag": 0,
            "imputed_flag": 0,
            "solar_zenith_angle": 35.0,
            "is_daytime": 1.0,
            "elevation_m": 15.0,
            "elevation_std": 2.0,
            "slope_deg": 0.5,
            "aspect_sin": 0.1,
            "aspect_cos": 0.9,
            "dist_coast_km": 25.0,
            "tpi_index": 0.0,
            "relief_m": 0.0,
        }
        for tc in SAT_TEXTURE_COLUMNS:
            row[tc] = 290.0 if "mean" in tc or "min" in tc or "max" in tc else 1.0
        for wc in WEATHER_FEATURE_COLUMNS:
            row[wc] = 999.0  # stale legacy value that must be replaced by ECMWF IFS
        existing_rows.append(row)
    atomic_write_parquet(pd.DataFrame(existing_rows), existing_path)
    orig_bytes = existing_path.read_bytes()

    # Run Phase 4 across 2020-12 and 2021-01
    exp.run_phase4_features(
        paths=paths, manifest=manifest, years=[2020, 2021], months=[12, 1],
        pollutant=pol, master_grid_path=grid_path, resume=False,
    )
    f_2021_01 = pd.read_parquet(exp.features_month_path(paths, pol, 2021, 1))
    # Cross-year continuity from 2020-12-31 21:00 -> 2021-01-01 00:00
    jan1_00 = f_2021_01[f_2021_01["timestamp_utc"] == pd.Timestamp("2021-01-01 00:00:00")]
    assert (jan1_00["temporal_delta_valid"] == 1.0).all()

    # Run Phase 5 assembly
    out_unified = exp.run_phase5_assemble(
        paths=paths, manifest=manifest, years=[2020, 2021], months=[12, 1],
        pollutant=pol, split_date="2026-01-01",
        existing_matrix_path=existing_path, merge_existing=True,
        refresh_existing_weather=True, master_grid_path=grid_path,
    )
    assert out_unified is not None and out_unified.exists()
    # Non-destructive check: original existing matrix untouched byte-for-byte
    assert existing_path.read_bytes() == orig_bytes

    # Check per-year exports and audit files
    assert (paths["assembled"] / "matrix_pm25_2020.parquet").exists()
    assert (paths["assembled"] / "matrix_pm25_2021.parquet").exists()
    audit_json = paths["assembled"] / "expansion_audit_report_pm25.json"
    audit_md = paths["assembled"] / "expansion_audit_report_pm25.md"
    assert audit_json.exists() and audit_md.exists()

    merged = pd.read_parquet(out_unified)
    # 4 (2020-12) + 4 (2021-01) + 2 (2026-01) = 10 rows
    assert len(merged) == 10
    # Zero NaNs across every single FULL_MULTIMODAL_COLUMNS column
    for col in FULL_MULTIMODAL_COLUMNS:
        assert col in merged.columns, f"Missing column {col}"
        assert merged[col].isna().sum() == 0, f"Column {col} has NaNs after Phase 5"

    # Existing 2026 OOT rows got unified ECMWF IFS pressure (~1014.5, NOT stale 999.0)
    oot_rows = merged[merged["timestamp_utc"] == oot_ts]
    assert (oot_rows["weather_source"] == "openmeteo_ecmwf_ifs").all()
    assert np.allclose(oot_rows["pressure_mean_surround"].to_numpy(), 1014.5, atol=1e-2)

    # Verify daytime B07 solar correction applied ONCE (not double-applied):
    # raw = bt_b13 (294) - bt_b07 (298) = -4.0; expected = -4.0 + 12.0 * cos(35 deg)
    expected_btd13_07 = -4.0 + B07_SOLAR_CORRECTION_SCALE_K * np.cos(np.radians(35.0))
    assert np.allclose(oot_rows["btd_13_07"].to_numpy(), expected_btd13_07, atol=1e-2)

    # Audit report anti-leakage check: imputer fit strictly on the 8 rows < 2026-01-01
    audit = json.loads(audit_json.read_text(encoding="utf-8"))
    assert audit["anti_leakage"]["imputer_fit_rows"] == 8
    assert audit["anti_leakage"]["oot_test_rows"] == 2
    assert audit["weather_unification"]["months_refreshed_with_ecmwf"] == 1


# ==============================================================================
# 5. UNAVAILABLE REGISTRY, VERIFIED BACKUP, PROMOTE & ROLLBACK TESTS
# ==============================================================================

def test_unavailable_registry_skip_vs_transient_retry(tmp_path: Path):
    """Verifies confirmed-missing items persist & auto-skip while transient errors stay retryable."""
    reg_json = tmp_path / "unavailable_pm25.json"
    reg_md = tmp_path / "unavailable_report_pm25.md"
    reg = exp.UnavailableRegistry(reg_json, reg_md, pollutant="pm25")

    reg.mark_month_unavailable("phase1_gt", "2020-01", reason="no_openaq_records")
    ts_miss = pd.Timestamp("2020-03-14 03:00:00")
    ts_err = pd.Timestamp("2020-03-14 06:00:00")
    reg.mark_sat_timestamp_missing("2020-03", ts_miss, sat_code="H08", reason="no_s3_scene_files")
    reg.record_sat_transient_error("2020-03", ts_err, error="ReadTimeout")

    # Reload from disk
    reg2 = exp.UnavailableRegistry(reg_json, reg_md, pollutant="pm25")
    assert reg2.is_month_unavailable("phase1_gt", "2020-01") is True
    assert reg2.is_month_unavailable("phase1_gt", "2020-02") is False

    missing_set = reg2.get_sat_missing_timestamps("2020-03")
    assert ts_miss in missing_set
    assert ts_err not in missing_set  # transient errors must NOT be auto-skipped

    counts = reg2.summary_counts()
    assert counts["phase1_gt_empty_months"] == 1
    assert counts["phase2_sat_missing_timestamps"] == 1
    assert counts["phase2_sat_transient_errors_pending_retry"] == 1
    assert reg_md.exists() and "2020-03-14T03:00:00" in reg_md.read_text(encoding="utf-8")

    # Recovery clears both buckets
    reg2.clear_sat_timestamp("2020-03", ts_err)
    assert reg2.summary_counts()["phase2_sat_transient_errors_pending_retry"] == 0


def test_backup_promote_and_rollback_verified(tmp_path: Path):
    """Verifies SHA-256 backup deduplication, safe promote, and exact byte-for-byte rollback."""
    active_path = tmp_path / "features" / "unified_pm25_matrix.parquet"
    assembled_path = tmp_path / "assembled" / "unified_pm25_matrix_2020_2026.parquet"
    backup_dir = tmp_path / "features" / "backups"

    orig_df = pd.DataFrame({"station_code": ["S1"], "observed_pm25": [25.0]})
    new_df = pd.DataFrame({"station_code": ["S1", "S2"], "observed_pm25": [25.0, 40.0]})
    atomic_write_parquet(orig_df, active_path)
    atomic_write_parquet(new_df, assembled_path)
    orig_bytes = active_path.read_bytes()
    new_bytes = assembled_path.read_bytes()

    # Deduplicated backup check
    b1 = exp.backup_existing_matrix(active_path, backup_dir=backup_dir, pollutant="pm25")
    b2 = exp.backup_existing_matrix(active_path, backup_dir=backup_dir, pollutant="pm25")
    assert b1 is not None and b1 == b2
    assert b1.read_bytes() == orig_bytes

    # Promote swaps active matrix to new 2020-2026 bytes
    info = exp.promote_unified_matrix(assembled_path, active_path, backup_dir=backup_dir, pollutant="pm25")
    assert info["promoted"] is True
    assert active_path.read_bytes() == new_bytes

    # Rollback restores exact original 2024-2026 bytes
    restored = exp.rollback_active_matrix(active_path, backup_dir=backup_dir, pollutant="pm25")
    assert restored == b1
    assert active_path.read_bytes() == orig_bytes


def test_async_prefetch_preserves_order_isolates_errors_and_cleans_up(tmp_path: Path):
    """Verifies iter_prefetched_snapshots yields exact order, isolates errors, and cleans up on early exit."""
    from contextlib import closing

    class FakeIRLoader:
        def __init__(self, fail_hour: int = -1):
            self.fail_hour = fail_hour
            self.created: List[Path] = []

        def fetch_snapshot_files(self, dt: pd.Timestamp, bands: List[str], segments: List[int]):
            if dt.hour == self.fail_hour:
                raise TimeoutError(f"Simulated timeout at {dt}")
            p = tmp_path / f"fake_{dt.strftime('%Y%m%d_%H%M')}.DAT"
            p.write_bytes(b"ok")
            self.created.append(p)
            return {"B13": [p]}

    ts_list = [
        pd.Timestamp("2021-05-01 00:00:00"),
        pd.Timestamp("2021-05-01 03:00:00"),
        pd.Timestamp("2021-05-01 06:00:00"),
        pd.Timestamp("2021-05-01 09:00:00"),
    ]
    loader = FakeIRLoader(fail_hour=3)
    yielded = []
    with closing(exp.iter_prefetched_snapshots(loader, ts_list, ["B13"], [3, 4, 5], prefetch_depth=2)) as it:
        for ts, ts_utc, sat_code, files, err in it:
            yielded.append((ts, sat_code, files, err))
            exp._cleanup_snapshot_files(files)

    assert [y[0] for y in yielded] == ts_list
    assert all(y[1] == "H08" for y in yielded)
    assert yielded[0][3] is None and "B13" in yielded[0][2]
    assert isinstance(yielded[1][3], TimeoutError) and yielded[1][2] is None
    assert yielded[2][3] is None and yielded[3][3] is None
    assert all(not p.exists() for p in loader.created)

    # Early break must clean up unused prefetched files
    loader2 = FakeIRLoader()
    with closing(exp.iter_prefetched_snapshots(loader2, ts_list, ["B13"], [3, 4, 5], prefetch_depth=2)) as it:
        for ts, _, _, files, _ in it:
            exp._cleanup_snapshot_files(files)
            break
    # Wait briefly for any in-flight callback to finish cleanup
    import time as _time
    _time.sleep(0.05)
    assert all(not p.exists() for p in loader2.created)


def test_single_pass_thailand_crop_bit_identical_and_no_double_compute(tmp_path: Path):
    """Verifies sample_at_coordinates_with_textures slices fixed Thailand bbox once per band and matches full grid."""
    from src.data.himawari_ir_loader import (
        HimawariIRLoader,
        THAILAND_LAT_MAX,
        THAILAND_LAT_MIN,
        THAILAND_LON_MAX,
        THAILAND_LON_MIN,
    )

    # Full-disk-like synthetic grid spanning well beyond Thailand on all 4 sides
    h, w = 160, 160
    lats_1d = np.linspace(0.0, 30.0, h)
    lons_1d = np.linspace(85.0, 120.0, w)
    lons_2d, lats_2d = np.meshgrid(lons_1d, lats_1d)

    rng = np.random.default_rng(42)
    b13_full = (288.0 + rng.normal(0.0, 2.5, size=(h, w))).astype(np.float32)
    b15_full = (b13_full - 1.5 + rng.normal(0.0, 0.5, size=(h, w))).astype(np.float32)

    class SpyArea:
        def get_lonlats(self):
            return lons_2d, lats_2d

    class SpyLazyDataArray:
        def __init__(self, arr: np.ndarray, area: Any):
            self._arr = arr
            self.attrs = {"area": area}
            self.slice_calls: List[Tuple[slice, slice]] = []
            self.full_values_calls = 0

        @property
        def values(self):
            self.full_values_calls += 1
            return self._arr

        def __getitem__(self, key):
            self.slice_calls.append(key)
            return self._arr[key]

    area = SpyArea()
    da13 = SpyLazyDataArray(b13_full, area)
    da15 = SpyLazyDataArray(b15_full, area)
    scene = {"B13": da13, "B15": da15}

    # Even with only a single Bangkok station, crop must still cover the full fixed Thailand bbox
    bkk_r = int(np.argmin(np.abs(lats_1d - 13.75)))
    bkk_c = int(np.argmin(np.abs(lons_1d - 100.50)))
    stns = pd.DataFrame([
        {"station_code": "BKK", "latitude": float(lats_1d[bkk_r]), "longitude": float(lons_1d[bkk_c])},
    ])

    loader = HimawariIRLoader(cache_dir=tmp_path)
    out = loader.sample_at_coordinates_with_textures(
        scene=scene,
        coords_df=stns,
        bands=["B13", "B15"],
        lat_col="latitude",
        lon_col="longitude",
        segments=[3, 4, 5],
        max_dist_deg=0.3,
    )

    # Must NEVER materialize full disk .values, and must slice each band strictly ONCE
    assert da13.full_values_calls == 0
    assert da15.full_values_calls == 0
    assert len(da13.slice_calls) == 1
    assert len(da15.slice_calls) == 1

    # Verify crop covers the entire fixed Thailand 4-corner bounding box
    r_slice, c_slice = da13.slice_calls[0]
    cropped_lats = lats_2d[r_slice, c_slice]
    cropped_lons = lons_2d[r_slice, c_slice]
    assert float(cropped_lats.min()) <= THAILAND_LAT_MIN
    assert float(cropped_lats.max()) >= THAILAND_LAT_MAX
    assert float(cropped_lons.min()) <= THAILAND_LON_MIN
    assert float(cropped_lons.max()) >= THAILAND_LON_MAX

    # Verify bit-identical match with full-grid texture extraction
    ref_tex = extract_station_textures_from_2d(
        b13_full, b15_full,
        rows=np.array([bkk_r]),
        cols=np.array([bkk_c]),
        valid_mask=np.array([True]),
    )
    assert np.isclose(out.loc[0, "bt_b13"], float(b13_full[bkk_r, bkk_c]), atol=1e-4)
    for col in SAT_TEXTURE_COLUMNS:
        assert np.allclose(out[col].to_numpy(dtype=np.float32), ref_tex[col], atol=1e-4)
