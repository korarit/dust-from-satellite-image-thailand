"""
Open-Meteo Historical Weather API Loader — Unified ECMWF IFS (9 km, 2017–Present)
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Fetches gap-free, consistent meteorological fields from Open-Meteo Archive API
using ECMWF IFS (`models=ecmwf_ifs`, 9 km resolution from 2017 onward) so that
historical training years (2020–2023) and recent/OOT years (2024–2026) share the
EXACT same physical weather distribution (zero HII <-> reanalysis domain shift).

Core Variables (feed 4-directional pressure & humidity gradients in Clean 45 schema):
  - surface_pressure (hPa)
  - relative_humidity_2m (%)

Bonus Atmospheric Variables (stored in monthly parquets for v3 experiments):
  - boundary_layer_height (m)  [optional; gracefully omitted if endpoint drops it]
  - wind_speed_10m (m/s), wind_direction_10m (deg) -> wind_u10, wind_v10 (m/s)
  - temperature_2m (degC), dew_point_2m (degC)
  - precipitation (mm), cloud_cover (%)

Features:
  - Multi-coordinate batched HTTP requests (15-25 stations/call -> ~12x fewer requests)
  - Automatic monthly Parquet partitioning under <out_dir>/<YYYY>/weather_ecmwf_<YYYY>-<MM>.parquet
  - Atomic writes (.tmp.parquet -> rename) & instant resume for completed months
  - Exponential backoff on HTTP 429 / 5xx & polite request pacing
  - Strict physical bounds QA & Zero-Mock compliance (missing values stay NaN)
"""

from __future__ import annotations

import json
import logging
import math
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)

OPEN_METEO_ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"
DEFAULT_ECMWF_MODEL = "ecmwf_ifs"

CORE_HOURLY_VARS: Tuple[str, ...] = (
    "surface_pressure",
    "relative_humidity_2m",
    "temperature_2m",
    "dew_point_2m",
    "wind_speed_10m",
    "wind_direction_10m",
    "precipitation",
    "cloud_cover",
)
OPTIONAL_HOURLY_VARS: Tuple[str, ...] = (
    "boundary_layer_height",
)

# Bonus atmospheric columns persisted in monthly Parquets alongside core pressure/humidity
BONUS_WEATHER_COLUMNS: Tuple[str, ...] = (
    "temp_2m_c",
    "dewpoint_2m_c",
    "wind_speed_10m",
    "wind_dir_10m_deg",
    "wind_u10",
    "wind_v10",
    "precip_mm",
    "cloud_cover_pct",
    "blh_m",
    "weather_source",
)

# Physical QA bounds
BOUNDS_PRESSURE_HPA = (850.0, 1050.0)
BOUNDS_HUMIDITY_PCT = (0.0, 100.0)
BOUNDS_TEMP_C = (-10.0, 55.0)
BOUNDS_WIND_MS = (0.0, 80.0)
BOUNDS_BLH_M = (0.0, 6000.0)


def atomic_write_parquet(df: pd.DataFrame, target_path: Path) -> Path:
    """Writes DataFrame to a temporary file and atomically replaces target_path."""
    target_path = Path(target_path)
    target_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = target_path.with_name(f".{target_path.name}.tmp.{os.getpid()}")
    try:
        df.to_parquet(tmp_path, compression="snappy", index=False)
        os.replace(tmp_path, target_path)
    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
    return target_path


def parse_openmeteo_batch_response(
    payload: Any,
    batch_stations: pd.DataFrame,
    cadence_hours: int = 3,
    model_name: str = DEFAULT_ECMWF_MODEL,
) -> pd.DataFrame:
    """
    Parses Open-Meteo Archive JSON response (single dict or list of dicts for multi-coord)
    into a clean, UTC-aligned, QA-bounded station weather DataFrame.
    """
    items = payload if isinstance(payload, list) else [payload]
    if len(items) != len(batch_stations):
        logger.warning(
            "Open-Meteo response count (%d) != requested stations (%d); aligning min length.",
            len(items), len(batch_stations),
        )

    frames: List[pd.DataFrame] = []
    n_iter = min(len(items), len(batch_stations))
    for i in range(n_iter):
        obj = items[i]
        if not isinstance(obj, dict):
            continue
        hourly = obj.get("hourly")
        if not isinstance(hourly, dict) or not hourly.get("time"):
            continue

        stn = batch_stations.iloc[i]
        ts = pd.to_datetime(hourly["time"], utc=True, errors="coerce")
        df_s = pd.DataFrame({"timestamp_utc": ts})
        df_s = df_s.dropna(subset=["timestamp_utc"])
        if df_s.empty:
            continue

        def _get_arr(key: str) -> np.ndarray:
            raw = hourly.get(key)
            if raw is None or len(raw) != len(hourly["time"]):
                return np.full(len(df_s), np.nan, dtype=np.float32)
            return pd.to_numeric(pd.Series(raw), errors="coerce").to_numpy(dtype=np.float32)[: len(df_s)]

        pressure = _get_arr("surface_pressure")
        pressure = np.where(
            (pressure >= BOUNDS_PRESSURE_HPA[0]) & (pressure <= BOUNDS_PRESSURE_HPA[1]),
            pressure,
            np.nan,
        ).astype(np.float32)

        humidity = _get_arr("relative_humidity_2m")
        humidity = np.where(
            (humidity >= BOUNDS_HUMIDITY_PCT[0]) & (humidity <= BOUNDS_HUMIDITY_PCT[1]),
            humidity,
            np.nan,
        ).astype(np.float32)

        temp_c = _get_arr("temperature_2m")
        temp_c = np.where(
            (temp_c >= BOUNDS_TEMP_C[0]) & (temp_c <= BOUNDS_TEMP_C[1]),
            temp_c,
            np.nan,
        ).astype(np.float32)

        dew_c = _get_arr("dew_point_2m")
        dew_c = np.where(
            (dew_c >= BOUNDS_TEMP_C[0]) & (dew_c <= BOUNDS_TEMP_C[1]),
            dew_c,
            np.nan,
        ).astype(np.float32)

        wspd = _get_arr("wind_speed_10m")
        wspd = np.where(
            (wspd >= BOUNDS_WIND_MS[0]) & (wspd <= BOUNDS_WIND_MS[1]),
            wspd,
            np.nan,
        ).astype(np.float32)

        wdir = _get_arr("wind_direction_10m")
        wdir_rad = np.radians(wdir)
        # Meteorological convention: direction wind blows FROM -> vector components (u=East, v=North)
        wind_u10 = (-wspd * np.sin(wdir_rad)).astype(np.float32)
        wind_v10 = (-wspd * np.cos(wdir_rad)).astype(np.float32)

        precip = np.maximum(_get_arr("precipitation"), 0.0).astype(np.float32)
        cloud_pct = np.clip(_get_arr("cloud_cover"), 0.0, 100.0).astype(np.float32)

        blh = _get_arr("boundary_layer_height")
        blh = np.where(
            (blh >= BOUNDS_BLH_M[0]) & (blh <= BOUNDS_BLH_M[1]),
            blh,
            np.nan,
        ).astype(np.float32)

        df_s["station_code"] = str(stn["station_code"])
        df_s["latitude"] = np.float32(stn["latitude"])
        df_s["longitude"] = np.float32(stn["longitude"])
        df_s["surface_pressure"] = pressure
        df_s["relative_humidity_2m"] = humidity
        df_s["temp_2m_c"] = temp_c
        df_s["dewpoint_2m_c"] = dew_c
        df_s["wind_speed_10m"] = wspd
        df_s["wind_dir_10m_deg"] = wdir.astype(np.float32)
        df_s["wind_u10"] = wind_u10
        df_s["wind_v10"] = wind_v10
        df_s["precip_mm"] = precip
        df_s["cloud_cover_pct"] = cloud_pct
        df_s["blh_m"] = blh
        df_s["weather_source"] = f"openmeteo_{model_name}"

        if cadence_hours > 1:
            df_s = df_s[df_s["timestamp_utc"].dt.hour % int(cadence_hours) == 0]
        if not df_s.empty:
            frames.append(df_s)

    if not frames:
        return pd.DataFrame()
    out = pd.concat(frames, ignore_index=True)
    return out.drop_duplicates(subset=["station_code", "timestamp_utc"]).sort_values(
        ["timestamp_utc", "station_code"]
    ).reset_index(drop=True)


class OpenMeteoECMWFLoader:
    """
    Rate-limit-safe, multi-coordinate batched loader for Open-Meteo Historical Archive
    using ECMWF IFS (`models=ecmwf_ifs`, 9 km resolution from 2017 to present).
    """

    def __init__(
        self,
        model: str = DEFAULT_ECMWF_MODEL,
        base_url: str = OPEN_METEO_ARCHIVE_URL,
        batch_size: int = 15,
        request_delay_sec: float = 1.2,
        timeout: int = 60,
        max_retries: int = 5,
        api_key: Optional[str] = None,
    ) -> None:
        self.model = str(model)
        self.base_url = str(base_url)
        self.batch_size = max(1, int(batch_size))
        self.request_delay_sec = max(0.0, float(request_delay_sec))
        self.timeout = int(timeout)
        self.max_retries = int(max_retries)
        self.api_key = api_key or os.getenv("OPEN_METEO_API_KEY") or ""
        self._include_optional_vars = True

    def _request_json(self, url: str) -> Tuple[Optional[Any], Optional[int], str]:
        """Executes HTTP GET with exponential backoff on 429 / 5xx / transient timeouts."""
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "ThailandDustNowcast/2.0 (Academic Research)"},
        )
        last_err = ""
        for attempt in range(self.max_retries + 1):
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    raw = resp.read().decode("utf-8")
                    return json.loads(raw), int(resp.status), ""
            except urllib.error.HTTPError as exc:
                body = ""
                try:
                    body = exc.read().decode("utf-8", errors="ignore")[:300]
                except Exception:
                    pass
                last_err = f"HTTP {exc.code}: {body}"
                if exc.code == 400:
                    return None, 400, last_err
                if exc.code == 429 or exc.code >= 500:
                    wait_s = min(60.0, (2.0 ** attempt) * 3.0)
                    logger.warning(
                        "Open-Meteo %s (attempt %d/%d) — backing off %.1fs",
                        last_err, attempt + 1, self.max_retries + 1, wait_s,
                    )
                    time.sleep(wait_s)
                    continue
                return None, int(exc.code), last_err
            except Exception as exc:
                last_err = str(exc)
                wait_s = min(30.0, (2.0 ** attempt) * 2.0)
                logger.warning(
                    "Open-Meteo request error (%s) (attempt %d/%d) — retrying in %.1fs",
                    last_err, attempt + 1, self.max_retries + 1, wait_s,
                )
                time.sleep(wait_s)
        return None, None, last_err

    def fetch_batch(
        self,
        batch_stations: pd.DataFrame,
        start_date: str,
        end_date: str,
        cadence_hours: int = 3,
    ) -> pd.DataFrame:
        """
        Fetches ECMWF IFS hourly weather for a batch of stations over [start_date, end_date].
        Automatically falls back to CORE_HOURLY_VARS if an optional variable causes HTTP 400.
        """
        if batch_stations.empty:
            return pd.DataFrame()

        lats = ",".join(f"{float(v):.4f}" for v in batch_stations["latitude"].to_numpy())
        lons = ",".join(f"{float(v):.4f}" for v in batch_stations["longitude"].to_numpy())

        hourly_vars = list(CORE_HOURLY_VARS) + (
            list(OPTIONAL_HOURLY_VARS) if self._include_optional_vars else []
        )

        def _build_url(vars_list: Sequence[str]) -> str:
            params: Dict[str, str] = {
                "latitude": lats,
                "longitude": lons,
                "start_date": str(start_date),
                "end_date": str(end_date),
                "hourly": ",".join(vars_list),
                "models": self.model,
                "wind_speed_unit": "ms",
                "timezone": "UTC",
            }
            if self.api_key:
                params["apikey"] = self.api_key
            return f"{self.base_url}?{urllib.parse.urlencode(params)}"

        payload, status, err_msg = self._request_json(_build_url(hourly_vars))

        # Graceful fallback if an optional variable (e.g. boundary_layer_height) is rejected by model
        if payload is None and status == 400 and self._include_optional_vars:
            logger.warning(
                "Open-Meteo rejected optional variable with %s -> retrying with core ECMWF IFS variables.",
                err_msg,
            )
            self._include_optional_vars = False
            payload, status, err_msg = self._request_json(_build_url(CORE_HOURLY_VARS))

        if payload is None:
            raise RuntimeError(
                f"Open-Meteo ECMWF IFS fetch failed for {start_date}..{end_date} "
                f"({len(batch_stations)} stations): {err_msg}"
            )

        return parse_openmeteo_batch_response(
            payload=payload,
            batch_stations=batch_stations,
            cadence_hours=cadence_hours,
            model_name=self.model,
        )

    def fetch_year_to_monthly_parquets(
        self,
        year: int,
        months: Sequence[int],
        stations_df: pd.DataFrame,
        out_root: Path,
        cadence_hours: int = 3,
        max_date: Optional[pd.Timestamp] = None,
        resume: bool = True,
    ) -> Dict[int, Path]:
        """
        Fetches ECMWF IFS weather for the pending months of `year` across all unique
        station coordinates, writes atomic monthly Parquets under:
            <out_root>/<year>/weather_ecmwf_<year>-<mm>.parquet
        and returns {month: path}.

        Fetches contiguous pending date ranges per station batch (minimizing HTTP calls),
        then partitions cleanly into atomic monthly files.
        """
        out_root = Path(out_root)
        year_dir = out_root / str(year)
        year_dir.mkdir(parents=True, exist_ok=True)

        req_months = sorted({int(m) for m in months if 1 <= int(m) <= 12})
        completed: Dict[int, Path] = {}
        pending_months: List[int] = []

        for m in req_months:
            p_m = year_dir / f"weather_ecmwf_{year}-{m:02d}.parquet"
            if resume and p_m.exists() and p_m.stat().st_size > 0:
                completed[m] = p_m
            else:
                pending_months.append(m)

        if not pending_months:
            logger.info("  ♻ [ECMWF %d] All %d requested months already cached.", year, len(req_months))
            return completed

        # Deduplicate station coordinates
        stn_clean = (
            stations_df[["station_code", "latitude", "longitude"]]
            .dropna(subset=["station_code", "latitude", "longitude"])
            .drop_duplicates(subset=["station_code"])
            .reset_index(drop=True)
        )
        if stn_clean.empty:
            raise ValueError("No valid station coordinates provided for Open-Meteo ECMWF IFS loader.")

        # Clamp end date to yesterday UTC (archive API lags real-time by ~2-5 days)
        today_utc = pd.Timestamp.now(tz="UTC").normalize() - pd.Timedelta(days=2)
        if max_date is not None:
            max_ts = pd.to_datetime(max_date, utc=True)
            cap_dt = min(today_utc, max_ts)
        else:
            cap_dt = today_utc

        # Fetch per contiguous month block (or individual month if sparse) to minimize requests
        m_start = min(pending_months)
        m_end = max(pending_months)
        start_ts = pd.Timestamp(year=year, month=m_start, day=1, tz="UTC")
        end_ts_raw = (pd.Timestamp(year=year, month=m_end, day=1, tz="UTC") + pd.offsets.MonthEnd(1))
        end_ts = min(end_ts_raw, cap_dt)
        if start_ts > end_ts:
            logger.warning("  [ECMWF %d] Requested window %s..%s is in the future; skipping.", year, start_ts.date(), end_ts.date())
            return completed

        start_str = start_ts.strftime("%Y-%m-%d")
        end_str = end_ts.strftime("%Y-%m-%d")
        n_batches = math.ceil(len(stn_clean) / self.batch_size)
        logger.info(
            "  🌦 [ECMWF IFS %d] Fetching %s .. %s for %d stations in %d batches (batch_size=%d)...",
            year, start_str, end_str, len(stn_clean), n_batches, self.batch_size,
        )

        # Accumulate per month so we keep memory bounded and write atomically
        month_chunks: Dict[int, List[pd.DataFrame]] = {m: [] for m in pending_months}
        for b_idx in range(n_batches):
            s_i = b_idx * self.batch_size
            e_i = min(len(stn_clean), s_i + self.batch_size)
            batch_stns = stn_clean.iloc[s_i:e_i].reset_index(drop=True)

            df_b = self.fetch_batch(
                batch_stations=batch_stns,
                start_date=start_str,
                end_date=end_str,
                cadence_hours=cadence_hours,
            )
            if not df_b.empty:
                b_months = df_b["timestamp_utc"].dt.month
                for m in pending_months:
                    sub = df_b[b_months == m]
                    if not sub.empty:
                        month_chunks[m].append(sub)

            if (b_idx + 1) % 5 == 0 or (b_idx + 1) == n_batches:
                logger.info("    [ECMWF IFS %d] Batch %d/%d done", year, b_idx + 1, n_batches)
            if b_idx + 1 < n_batches and self.request_delay_sec > 0:
                time.sleep(self.request_delay_sec)

        for m in pending_months:
            parts = month_chunks[m]
            if not parts:
                logger.warning("  [ECMWF IFS %d-%02d] No records returned.", year, m)
                continue
            df_m = pd.concat(parts, ignore_index=True).drop_duplicates(
                subset=["station_code", "timestamp_utc"]
            ).sort_values(["timestamp_utc", "station_code"]).reset_index(drop=True)
            p_m = year_dir / f"weather_ecmwf_{year}-{m:02d}.parquet"
            atomic_write_parquet(df_m, p_m)
            completed[m] = p_m
            logger.info(
                "  ✓ Saved %s (%d rows, %d stations, %.2f MB)",
                p_m.name, len(df_m), df_m["station_code"].nunique(), p_m.stat().st_size / (1024 * 1024),
            )

        return completed
