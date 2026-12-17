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
  - Crash-safe intra-year batch checkpointing (.partial.parquet + sidecar JSON every N batches
    AND immediately on error/Ctrl+C) for instant station-level resume without re-fetching
  - Smart HTTP 429 rate-limit handling (Minutely ~65s reset wait, Hourly clock/rolling wait,
    Daily fail-fast after flushing checkpoints) + adaptive pacing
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
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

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
    "wind_speed_100m",
    "wind_direction_100m",
)

# Bonus atmospheric columns persisted in monthly Parquets alongside core pressure/humidity
BONUS_WEATHER_COLUMNS: Tuple[str, ...] = (
    "temp_2m_c",
    "dewpoint_2m_c",
    "wind_speed_10m",
    "wind_dir_10m_deg",
    "wind_u10",
    "wind_v10",
    "wind_speed_100m",
    "wind_dir_100m_deg",
    "wind_u100",
    "wind_v100",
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


def atomic_write_json(payload: Dict[str, Any], target_path: Path) -> Path:
    """Atomically writes a JSON dictionary to target_path."""
    target_path = Path(target_path)
    target_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = target_path.with_name(f".{target_path.name}.tmp.{os.getpid()}")
    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, sort_keys=True)
        os.replace(tmp_path, target_path)
    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
    return target_path


class OpenMeteoRateLimitError(RuntimeError):
    """Raised when Open-Meteo rate limit cannot be cleared (e.g., daily quota or exhausted hourly waits)."""

    def __init__(self, message: str, limit_type: str = "unknown", reason: str = "") -> None:
        super().__init__(message)
        self.limit_type = limit_type
        self.reason = reason


def classify_openmeteo_429(reason_text: str) -> str:
    """Classifies Open-Meteo HTTP 429 body into 'daily', 'hourly', 'minutely', or 'unknown'."""
    low = (reason_text or "").lower()
    if "daily" in low or "tomorrow" in low or "per day" in low:
        return "daily"
    if "hourly" in low or "next hour" in low or "per hour" in low:
        return "hourly"
    if "minutely" in low or "one minute" in low or "per minute" in low:
        return "minutely"
    return "unknown"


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

        wspd100 = _get_arr("wind_speed_100m")
        wspd100 = np.where(
            (wspd100 >= BOUNDS_WIND_MS[0]) & (wspd100 <= BOUNDS_WIND_MS[1]),
            wspd100,
            np.nan,
        ).astype(np.float32)
        wdir100 = _get_arr("wind_direction_100m")
        wdir100_rad = np.radians(wdir100)
        wind_u100 = (-wspd100 * np.sin(wdir100_rad)).astype(np.float32)
        wind_v100 = (-wspd100 * np.cos(wdir100_rad)).astype(np.float32)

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
        df_s["wind_speed_100m"] = wspd100
        df_s["wind_dir_100m_deg"] = wdir100.astype(np.float32)
        df_s["wind_u100"] = wind_u100
        df_s["wind_v100"] = wind_v100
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
        checkpoint_every_batches: int = 5,
        minutely_wait_sec: float = 65.0,
        hourly_wait_sec: float = 600.0,
        max_hourly_retries: int = 6,
    ) -> None:
        self.model = str(model)
        self.base_url = str(base_url)
        self.batch_size = max(1, int(batch_size))
        self.request_delay_sec = max(0.0, float(request_delay_sec))
        self._effective_delay_sec = self.request_delay_sec
        self._clean_streak = 0
        self.timeout = int(timeout)
        self.max_retries = max(0, int(max_retries))
        self.api_key = api_key or os.getenv("OPEN_METEO_API_KEY") or ""
        self.checkpoint_every_batches = max(1, int(checkpoint_every_batches))
        self.minutely_wait_sec = max(0.0, float(minutely_wait_sec))
        self.hourly_wait_sec = max(0.0, float(hourly_wait_sec))
        self.max_hourly_retries = max(0, int(max_hourly_retries))
        self._include_optional_vars = True

    def _on_rate_limit_hit(self, limit_type: str) -> None:
        """Gently adapts polite inter-batch delay after a 429 hit (no-op when delay=0)."""
        self._clean_streak = 0
        if self.request_delay_sec > 0.0:
            self._effective_delay_sec = min(
                15.0,
                max(self._effective_delay_sec * 1.5, self.request_delay_sec + 2.0),
            )

    def _on_request_success(self) -> None:
        """Gradually relaxes adaptive delay back toward request_delay_sec after clean calls."""
        if self.request_delay_sec <= 0.0:
            return
        self._clean_streak += 1
        if self._clean_streak >= 5 and self._effective_delay_sec > self.request_delay_sec:
            self._effective_delay_sec = max(
                self.request_delay_sec,
                self._effective_delay_sec * 0.85,
            )
            self._clean_streak = 0

    def _compute_429_wait_sec(
        self,
        limit_type: str,
        attempt: int,
        retry_after_header: Optional[str] = None,
        now_epoch: Optional[float] = None,
    ) -> float:
        """
        Computes an appropriate wait duration for Open-Meteo HTTP 429 limits:
          - Respects numeric Retry-After header (+2s buffer) when present.
          - Minutely limit: waits >= minutely_wait_sec (default 65s) so the next attempt
            lands cleanly in a fresh minute window instead of burning retries every few seconds.
          - Hourly limit: waits up to hourly_wait_sec (default 600s = 10 min) or until the
            next UTC top-of-hour (+15s buffer) when closer, catching both clock-hour and
            rolling-hour quota resets.
        """
        if retry_after_header:
            try:
                ra = float(str(retry_after_header).strip())
                if ra > 0.0:
                    return ra + 2.0
            except ValueError:
                pass

        if limit_type == "hourly":
            if self.hourly_wait_sec <= 0.0:
                return 0.0
            now_s = time.time() if now_epoch is None else float(now_epoch)
            secs_to_next_hour = 3600.0 - (now_s % 3600.0)
            floor_s = min(self.hourly_wait_sec, max(65.0, self.minutely_wait_sec))
            target_s = max(floor_s, secs_to_next_hour + 15.0)
            return min(self.hourly_wait_sec, target_s)

        if limit_type == "minutely":
            base = self.minutely_wait_sec
            return min(120.0, base + attempt * 10.0) if base > 0.0 else 0.0

        # Unknown 429: treat conservatively as at least a minutely window reset
        base = self.minutely_wait_sec
        return min(120.0, max(base, (2.0 ** attempt) * 15.0)) if base > 0.0 else 0.0

    def _request_json(self, url: str) -> Tuple[Optional[Any], Optional[int], str]:
        """Executes HTTP GET with smart HTTP 429 (minutely/hourly/daily) and 5xx backoff."""
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "ThailandDustNowcast/2.0 (Academic Research)"},
        )
        last_err = ""
        transient_attempt = 0
        minutely_attempt = 0
        hourly_attempt = 0

        while True:
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    raw = resp.read().decode("utf-8")
                    self._on_request_success()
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
                if exc.code == 429:
                    limit_type = classify_openmeteo_429(body)
                    retry_after = exc.headers.get("Retry-After") if exc.headers else None
                    self._on_rate_limit_hit(limit_type)

                    if limit_type == "daily":
                        logger.error(
                            "Open-Meteo DAILY rate limit reached (%s) — stopping immediately; "
                            "completed batches are safely checkpointed on disk.",
                            last_err,
                        )
                        return None, 429, last_err

                    if limit_type == "hourly":
                        if hourly_attempt >= self.max_hourly_retries:
                            logger.error(
                                "Open-Meteo HOURLY rate limit persisted after %d waits (%s) — stopping; "
                                "completed batches are safely checkpointed on disk.",
                                hourly_attempt, last_err,
                            )
                            return None, 429, last_err
                        wait_s = self._compute_429_wait_sec(limit_type, hourly_attempt, retry_after)
                        hourly_attempt += 1
                        logger.warning(
                            "Open-Meteo HOURLY 429 (%s) (hourly wait %d/%d) — waiting %.0fs (~%.1f min)...",
                            body or "rate limited", hourly_attempt, self.max_hourly_retries, wait_s, wait_s / 60.0,
                        )
                        if wait_s > 0.0:
                            time.sleep(wait_s)
                        continue

                    if minutely_attempt >= self.max_retries:
                        return None, 429, last_err
                    wait_s = self._compute_429_wait_sec(limit_type, minutely_attempt, retry_after)
                    minutely_attempt += 1
                    logger.warning(
                        "Open-Meteo %s 429 (%s) (attempt %d/%d) — waiting %.1fs for window reset...",
                        limit_type.upper(), body or "rate limited", minutely_attempt, self.max_retries, wait_s,
                    )
                    if wait_s > 0.0:
                        time.sleep(wait_s)
                    continue

                if exc.code >= 500:
                    if transient_attempt >= self.max_retries:
                        return None, int(exc.code), last_err
                    wait_s = min(60.0, (2.0 ** transient_attempt) * 3.0)
                    transient_attempt += 1
                    logger.warning(
                        "Open-Meteo %s (attempt %d/%d) — backing off %.1fs",
                        last_err, transient_attempt, self.max_retries, wait_s,
                    )
                    time.sleep(wait_s)
                    continue
                return None, int(exc.code), last_err
            except Exception as exc:
                last_err = str(exc)
                if transient_attempt >= self.max_retries:
                    return None, None, last_err
                wait_s = min(30.0, (2.0 ** transient_attempt) * 2.0)
                transient_attempt += 1
                logger.warning(
                    "Open-Meteo request error (%s) (attempt %d/%d) — retrying in %.1fs",
                    last_err, transient_attempt, self.max_retries, wait_s,
                )
                time.sleep(wait_s)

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
            if status == 429:
                limit_type = classify_openmeteo_429(err_msg)
                raise OpenMeteoRateLimitError(
                    f"Open-Meteo ECMWF IFS rate limit ({limit_type}) for {start_date}..{end_date} "
                    f"({len(batch_stations)} stations): {err_msg}",
                    limit_type=limit_type,
                    reason=err_msg,
                )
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

    @staticmethod
    def _partial_month_path(year_dir: Path, year: int, month: int) -> Path:
        return year_dir / f"weather_ecmwf_{year}-{month:02d}.partial.parquet"

    @staticmethod
    def _checkpoint_meta_path(year_dir: Path, year: int) -> Path:
        return year_dir / f".weather_ecmwf_{year}_checkpoint.json"

    def fetch_year_to_monthly_parquets(
        self,
        year: int,
        months: Sequence[int],
        stations_df: pd.DataFrame,
        out_root: Path,
        cadence_hours: int = 3,
        max_date: Optional[pd.Timestamp] = None,
        resume: bool = True,
        checkpoint_every_batches: Optional[int] = None,
    ) -> Dict[int, Path]:
        """
        Fetches ECMWF IFS weather for the pending months of `year` across all unique
        station coordinates, writes atomic monthly Parquets under:
            <out_root>/<year>/weather_ecmwf_<year>-<mm>.parquet
        and returns {month: path}.

        Crash-safe intra-year checkpointing:
          - Every `checkpoint_every_batches` (default 5; set 1 for per-batch) AND immediately
            before propagating any error / Ctrl+C, flushes completed batches atomically to
            per-month `.partial.parquet` files + `.weather_ecmwf_<year>_checkpoint.json`.
          - On resume, reloads saved partial chunks and skips already-completed `station_code`s
            (independent of `batch_size`), continuing immediately from the next station batch.
        """
        out_root = Path(out_root)
        year_dir = out_root / str(year)
        year_dir.mkdir(parents=True, exist_ok=True)
        cp_interval = max(
            1,
            int(checkpoint_every_batches if checkpoint_every_batches is not None else self.checkpoint_every_batches),
        )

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
            .copy()
        )
        stn_clean["station_code"] = stn_clean["station_code"].astype(str)
        stn_clean = stn_clean.drop_duplicates(subset=["station_code"]).reset_index(drop=True)
        if stn_clean.empty:
            raise ValueError("No valid station coordinates provided for Open-Meteo ECMWF IFS loader.")

        # Clamp end date to archive lag window (archive API lags real-time by ~2-5 days)
        today_utc = pd.Timestamp.now(tz="UTC").normalize() - pd.Timedelta(days=2)
        if max_date is not None:
            max_ts = pd.to_datetime(max_date, utc=True)
            cap_dt = min(today_utc, max_ts)
        else:
            cap_dt = today_utc

        # Determine fetchable months within cap_dt
        m_start = min(pending_months)
        m_end = max(pending_months)
        start_ts = pd.Timestamp(year=year, month=m_start, day=1, tz="UTC")
        end_ts_raw = (pd.Timestamp(year=year, month=m_end, day=1, tz="UTC") + pd.offsets.MonthEnd(1))
        end_ts = min(end_ts_raw, cap_dt)
        if start_ts > end_ts:
            logger.warning("  [ECMWF %d] Requested window %s..%s is in the future; skipping.", year, start_ts.date(), end_ts.date())
            return completed

        fetchable_months = [
            m for m in pending_months
            if pd.Timestamp(year=year, month=m, day=1, tz="UTC") <= end_ts
        ]
        if not fetchable_months:
            return completed

        start_str = start_ts.strftime("%Y-%m-%d")
        end_str = end_ts.strftime("%Y-%m-%d")

        # Load intra-year partial checkpoint if resuming
        month_chunks: Dict[int, List[pd.DataFrame]] = {m: [] for m in fetchable_months}
        partial_stns_by_month: Dict[int, Set[str]] = {}
        completed_stations: Set[str] = set()
        cp_meta_path = self._checkpoint_meta_path(year_dir, year)
        cp_meta_loaded: Optional[Dict[str, Any]] = None

        if resume:
            for m in fetchable_months:
                p_part = self._partial_month_path(year_dir, year, m)
                if p_part.exists() and p_part.stat().st_size > 0:
                    try:
                        df_p = pd.read_parquet(p_part)
                        if not df_p.empty and {"station_code", "timestamp_utc"}.issubset(df_p.columns):
                            df_p["station_code"] = df_p["station_code"].astype(str)
                            df_p["timestamp_utc"] = pd.to_datetime(df_p["timestamp_utc"], utc=True, errors="coerce")
                            df_p = df_p.dropna(subset=["timestamp_utc"])
                            if not df_p.empty:
                                month_chunks[m].append(df_p)
                                partial_stns_by_month[m] = set(df_p["station_code"].unique())
                    except Exception as exc:
                        logger.warning(
                            "  [ECMWF IFS %d-%02d] Corrupt partial checkpoint (%s); will rebuild.",
                            year, m, exc,
                        )

            if cp_meta_path.exists() and cp_meta_path.stat().st_size > 0:
                try:
                    raw_meta = json.loads(cp_meta_path.read_text(encoding="utf-8"))
                    if (
                        isinstance(raw_meta, dict)
                        and int(raw_meta.get("cadence_hours", -1)) == int(cadence_hours)
                        and str(raw_meta.get("model", self.model)) == self.model
                        and str(raw_meta.get("start_date", "9999-99-99")) <= start_str
                        and str(raw_meta.get("end_date", "0000-00-00")) >= end_str
                        and set(fetchable_months).issubset({int(x) for x in raw_meta.get("months", [])})
                    ):
                        cp_meta_loaded = raw_meta
                        cand_stns = {str(s) for s in raw_meta.get("completed_stations", [])}
                        data_months = [
                            int(m) for m in raw_meta.get("months_with_data", [])
                            if int(m) in fetchable_months
                        ]
                        if data_months:
                            for m in data_months:
                                cand_stns &= partial_stns_by_month.get(m, set())
                        completed_stations = cand_stns
                except Exception as exc:
                    logger.warning("  [ECMWF IFS %d] Unreadable checkpoint metadata (%s); falling back to partial files.", year, exc)

            if not completed_stations and partial_stns_by_month and len(partial_stns_by_month) == len(fetchable_months):
                completed_stations = set.intersection(*(partial_stns_by_month[m] for m in fetchable_months))

        all_station_codes = set(stn_clean["station_code"].tolist())
        completed_stations &= all_station_codes
        remaining_stns = stn_clean[~stn_clean["station_code"].isin(completed_stations)].reset_index(drop=True)

        def _flush_checkpoint(tag: str) -> None:
            months_with_data: List[int] = []
            for m in fetchable_months:
                parts = month_chunks[m]
                if not parts:
                    continue
                df_cp = pd.concat(parts, ignore_index=True).drop_duplicates(
                    subset=["station_code", "timestamp_utc"]
                ).sort_values(["timestamp_utc", "station_code"]).reset_index(drop=True)
                atomic_write_parquet(df_cp, self._partial_month_path(year_dir, year, m))
                month_chunks[m] = [df_cp]
                months_with_data.append(m)

            meta_start = start_str
            meta_end = end_str
            meta_months = sorted(set(fetchable_months))
            if cp_meta_loaded is not None:
                meta_start = min(str(cp_meta_loaded.get("start_date", start_str)), start_str)
                meta_end = max(str(cp_meta_loaded.get("end_date", end_str)), end_str)
                meta_months = sorted(set(meta_months) | {int(x) for x in cp_meta_loaded.get("months", [])})

            atomic_write_json(
                {
                    "year": int(year),
                    "model": self.model,
                    "cadence_hours": int(cadence_hours),
                    "start_date": meta_start,
                    "end_date": meta_end,
                    "months": meta_months,
                    "months_with_data": months_with_data,
                    "completed_stations": sorted(completed_stations),
                    "total_stations": int(len(stn_clean)),
                    "checkpoint_tag": tag,
                },
                cp_meta_path,
            )

        if completed_stations:
            logger.info(
                "  ♻ [ECMWF IFS %d] Resuming checkpoint: %d/%d stations already saved on disk; %d remaining.",
                year, len(completed_stations), len(stn_clean), len(remaining_stns),
            )

        n_batches = math.ceil(len(remaining_stns) / self.batch_size) if not remaining_stns.empty else 0
        if n_batches > 0:
            logger.info(
                "  🌦 [ECMWF IFS %d] Fetching %s .. %s for %d remaining stations in %d batches "
                "(batch_size=%d, checkpoint_every=%d)...",
                year, start_str, end_str, len(remaining_stns), n_batches, self.batch_size, cp_interval,
            )

        unflushed_batches = 0
        try:
            for b_idx in range(n_batches):
                s_i = b_idx * self.batch_size
                e_i = min(len(remaining_stns), s_i + self.batch_size)
                batch_stns = remaining_stns.iloc[s_i:e_i].reset_index(drop=True)

                df_b = self.fetch_batch(
                    batch_stations=batch_stns,
                    start_date=start_str,
                    end_date=end_str,
                    cadence_hours=cadence_hours,
                )
                if not df_b.empty:
                    b_months = df_b["timestamp_utc"].dt.month
                    for m in fetchable_months:
                        sub = df_b[b_months == m]
                        if not sub.empty:
                            month_chunks[m].append(sub)

                completed_stations.update(batch_stns["station_code"].tolist())
                unflushed_batches += 1

                is_last_batch = (b_idx + 1) == n_batches
                if unflushed_batches >= cp_interval and not is_last_batch:
                    _flush_checkpoint(tag=f"batch_{b_idx + 1}_of_{n_batches}")
                    unflushed_batches = 0
                    logger.info(
                        "    💾 [ECMWF IFS %d] Batch %d/%d done (%d/%d stations) — checkpoint saved",
                        year, b_idx + 1, n_batches, len(completed_stations), len(stn_clean),
                    )
                elif (b_idx + 1) % 5 == 0 or is_last_batch:
                    logger.info(
                        "    [ECMWF IFS %d] Batch %d/%d done (%d/%d stations)",
                        year, b_idx + 1, n_batches, len(completed_stations), len(stn_clean),
                    )

                if not is_last_batch and self._effective_delay_sec > 0.0:
                    time.sleep(self._effective_delay_sec)
        except BaseException:
            if unflushed_batches > 0:
                try:
                    _flush_checkpoint(tag="emergency_flush")
                    logger.warning(
                        "  💾 [ECMWF IFS %d] Saved %d unsaved batch(es) to checkpoint before exit (%d/%d stations preserved).",
                        year, unflushed_batches, len(completed_stations), len(stn_clean),
                    )
                except Exception as cp_exc:
                    logger.error("  [ECMWF IFS %d] Failed emergency checkpoint flush: %s", year, cp_exc)
            raise

        # Finalize all monthly parquets atomically and clean up partial checkpoints
        for m in fetchable_months:
            parts = month_chunks[m]
            p_part = self._partial_month_path(year_dir, year, m)
            if not parts:
                logger.warning("  [ECMWF IFS %d-%02d] No records returned.", year, m)
                continue
            df_m = pd.concat(parts, ignore_index=True).drop_duplicates(
                subset=["station_code", "timestamp_utc"]
            ).sort_values(["timestamp_utc", "station_code"]).reset_index(drop=True)
            p_m = year_dir / f"weather_ecmwf_{year}-{m:02d}.parquet"
            atomic_write_parquet(df_m, p_m)
            completed[m] = p_m
            if p_part.exists():
                try:
                    p_part.unlink()
                except OSError:
                    pass
            logger.info(
                "  ✓ Saved %s (%d rows, %d stations, %.2f MB)",
                p_m.name, len(df_m), df_m["station_code"].nunique(), p_m.stat().st_size / (1024 * 1024),
            )

        if cp_meta_path.exists():
            try:
                cp_meta_path.unlink()
            except OSError:
                pass

        return completed
