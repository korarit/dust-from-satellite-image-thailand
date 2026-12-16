"""
Non-Destructive Dataset Patcher: Repair DEM Topography + Add Causal FIRMS Hotspot Features
onto an existing `unified_pm25_matrix*.parquet` WITHOUT re-downloading Himawari satellite files.

What this script does:
  1. DEM Topography Patch (`--master-grid`):
     Maps every row's `(lat, lon)` / `grid_id` to the repaired `thailand_2km_master_grid.parquet`
     (in UTM47N km) and updates:
       `elevation_m`, `elevation_std`, `slope_deg`, `aspect_sin`, `aspect_cos`,
       `tpi_index`, `relief_m`, `dist_coast_km`
  2. Causal Fire Plume Feature (`--firms-dir` and/or `--download-firms`):
     Loads NASA FIRMS historical/NRT hotspot detections (VIIRS SNPP/NOAA-20/NOAA-21 + MODIS)
     covering Thailand + neighboring upwind border zones (4.5°–23.0°N, 95.0°–108.0°E),
     enforces strict causality (`acq_utc <= row_timestamp_utc`), and computes a single
     physics-based Gaussian-Plume ventilation-adjusted dispersion score:
       - `hotspot_upwind_frp_200km_48h`:
           log1p(sum(FRP * cos_up^3 * w_adv(age, d/v) * w_dist(d) * w_elev(dz, BLH)) / (vent_BLH * vent_wind))
           within 200 km in trailing [t-48h, t] using ECMWF wind_u10/v10, blh_m, and DEM elevation_m.
     (Legacy `hotspot_count_100km_24h` and `hotspot_log_frp_100km_24h` columns are dropped if present.)

Usage (Colab / Local):
  # Patch both repaired DEM and local FIRMS CSV/Parquet archives onto existing matrix:
  python scripts/enrich_matrix_dem_and_hotspots.py \\
      --matrix /content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix.parquet \\
      --master-grid /content/drive/MyDrive/dust_project/data/geo/thailand_2km_master_grid.parquet \\
      --firms-dir /content/drive/MyDrive/dust_project/data/firms \\
      --out /content/drive/MyDrive/dust_project/data/features/unified_pm25_matrix_enriched.parquet

  # Download recent FIRMS NRT detections via API (requires free NASA FIRMS MAP_KEY) + patch:
  python scripts/enrich_matrix_dem_and_hotspots.py \\
      --matrix data/features/unified_pm25_matrix.parquet \\
      --firms-dir data/firms --download-firms --firms-map-key $FIRMS_MAP_KEY
"""

from __future__ import annotations

import argparse
import logging
import math
import os
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import pyproj
from scipy.spatial import cKDTree

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config.paths import DATA_DIR, FEATURES_DIR, GEO_DIR  # noqa: E402
from src.features.feature_matrix_builder import HOTSPOT_FEATURE_COLUMNS  # noqa: E402

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("EnrichMatrixDEMHotspots")

_WGS_TO_UTM47 = pyproj.Transformer.from_crs("EPSG:4326", "EPSG:32647", always_xy=True)

# Expanded bbox (+~200km buffer into Myanmar/Laos/Cambodia) for transboundary upwind smoke
FIRMS_DEFAULT_BBOX = (95.0, 4.5, 108.0, 23.0)  # west, south, east, north
FIRMS_API_BASE = "https://firms.modaps.eosdis.nasa.gov/api/area/csv"
FIRMS_DEFAULT_SOURCES = ("VIIRS_SNPP_SP", "VIIRS_SNPP_NRT", "VIIRS_NOAA20_SP", "VIIRS_NOAA20_NRT", "VIIRS_NOAA21_NRT", "MODIS_SP", "MODIS_NRT")

TOPO_PATCH_COLUMNS = (
    "elevation_m",
    "elevation_std",
    "slope_deg",
    "aspect_sin",
    "aspect_cos",
    "tpi_index",
    "relief_m",
    "dist_coast_km",
)


def _get_ts_utc_series(df: pd.DataFrame) -> pd.Series:
    for col in ("timestamp", "timestamp_utc"):
        if col in df.columns:
            return pd.to_datetime(df[col], utc=True, errors="coerce")
    raise KeyError("Matrix must contain 'timestamp' or 'timestamp_utc'.")


def _to_unix_seconds(ts_series: pd.Series) -> np.ndarray:
    """Converts UTC datetime Series to int64 Unix seconds safely across pandas s/ms/us/ns units."""
    epoch = pd.Timestamp("1970-01-01", tz="UTC")
    sec = (ts_series - epoch) // pd.Timedelta("1s")
    return sec.fillna(0).to_numpy(dtype=np.int64)


def patch_dem_columns(
    df: pd.DataFrame,
    master_grid_path: Path,
) -> pd.DataFrame:
    """Updates static DEM & coastal distance columns from the repaired master grid."""
    if not master_grid_path.exists():
        raise FileNotFoundError(f"Master grid not found: {master_grid_path}")

    grid_df = pd.read_parquet(master_grid_path)
    out = df.copy()

    avail_topo = [c for c in TOPO_PATCH_COLUMNS if c in grid_df.columns]
    if not avail_topo:
        raise ValueError(f"No topology columns {TOPO_PATCH_COLUMNS} found in {master_grid_path}")

    # Prefer exact grid_id match when available (2km baseline), fallback to UTM47N nearest neighbor
    matched_idx = np.full(len(out), -1, dtype=np.int64)
    if "grid_id" in out.columns and "grid_id" in grid_df.columns:
        gid_map = pd.Series(np.arange(len(grid_df), dtype=np.int64), index=grid_df["grid_id"].astype(str)).to_dict()
        mapped = out["grid_id"].astype(str).map(gid_map)
        valid_gid = mapped.notna().to_numpy()
        matched_idx[valid_gid] = mapped[valid_gid].to_numpy(dtype=np.int64)

    need_kdtree = matched_idx < 0
    if np.any(need_kdtree):
        lat_col = "lat" if "lat" in out.columns else "centroid_lat"
        lon_col = "lon" if "lon" in out.columns else "centroid_lon"
        g_ux, g_uy = _WGS_TO_UTM47.transform(
            grid_df["centroid_lon"].to_numpy(dtype=np.float64),
            grid_df["centroid_lat"].to_numpy(dtype=np.float64),
        )
        tree = cKDTree(np.column_stack([g_ux / 1000.0, g_uy / 1000.0]))
        q_ux, q_uy = _WGS_TO_UTM47.transform(
            out.loc[need_kdtree, lon_col].to_numpy(dtype=np.float64),
            out.loc[need_kdtree, lat_col].to_numpy(dtype=np.float64),
        )
        _, nn = tree.query(np.column_stack([q_ux / 1000.0, q_uy / 1000.0]))
        matched_idx[need_kdtree] = nn.astype(np.int64)

    for col in avail_topo:
        out[col] = grid_df[col].to_numpy(dtype=np.float32)[matched_idx]

    logger.info("Patched %d DEM/topo columns from %s onto %d rows.", len(avail_topo), master_grid_path.name, len(out))
    return out


def download_firms_country_archives(
    firms_dir: Path,
    years: Sequence[int],
    countries: Sequence[str] = ("Thailand", "Myanmar", "Cambodia", "Laos", "Lao_PDR"),
    sensors: Sequence[str] = ("viirs-snpp", "modis"),
) -> List[Path]:
    """
    Downloads NASA FIRMS completed-year country CSV archives WITHOUT requiring a MAP_KEY:
      https://firms.modaps.eosdis.nasa.gov/data/country/<sensor>/<year>/<sensor>_<year>_<country>.csv
    """
    firms_dir.mkdir(parents=True, exist_ok=True)
    saved: List[Path] = []
    for yr in sorted(set(int(y) for y in years)):
        for sens in sensors:
            for cty in countries:
                out_file = firms_dir / f"{sens}_{yr}_{cty}.csv"
                if out_file.exists() and out_file.stat().st_size > 100:
                    saved.append(out_file)
                    continue
                url = f"https://firms.modaps.eosdis.nasa.gov/data/country/{sens}/{yr}/{sens}_{yr}_{cty}.csv"
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "ThailandDustPrediction/2.0"})
                    with urllib.request.urlopen(req, timeout=60) as resp:
                        raw = resp.read()
                    if len(raw) > 100 and b"latitude" in raw[:300].lower():
                        out_file.write_bytes(raw)
                        saved.append(out_file)
                        logger.info("Downloaded %s (%.2f MB)", out_file.name, len(raw) / 1e6)
                    time.sleep(0.2)
                except Exception:
                    # Expected 404 for current incomplete year (e.g. 2026) or unsupported country alias
                    continue
    return saved


def download_firms_range(
    firms_dir: Path,
    map_key: str,
    start_date: str,
    end_date: str,
    sources: Sequence[str] = ("VIIRS_NOAA20_SP", "VIIRS_SNPP_SP", "VIIRS_NOAA21_NRT", "VIIRS_NOAA20_NRT", "VIIRS_SNPP_NRT"),
    bbox: Tuple[float, float, float, float] = FIRMS_DEFAULT_BBOX,
) -> List[Path]:
    """
    Downloads NASA FIRMS Area CSVs in 5-day chunks (API DAY_RANGE limit 1..5) into `firms_dir`.
    Requires a free NASA FIRMS MAP_KEY (https://firms.modaps.eosdis.nasa.gov/api/area/).
    """
    firms_dir.mkdir(parents=True, exist_ok=True)
    bbox_str = f"{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}"
    dt0 = datetime.strptime(start_date[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
    dt1 = datetime.strptime(end_date[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)

    saved: List[Path] = []
    for src in sources:
        cur = dt0
        while cur <= dt1:
            span = min(5, (dt1 - cur).days + 1)
            d_str = cur.strftime("%Y-%m-%d")
            out_file = firms_dir / f"firms_{src}_{d_str}_{span}d.csv"
            if out_file.exists() and out_file.stat().st_size > 100:
                saved.append(out_file)
                cur += timedelta(days=span)
                continue
            url = f"{FIRMS_API_BASE}/{map_key}/{src}/{bbox_str}/{span}/{d_str}"
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "ThailandDustPrediction/2.0"})
                with urllib.request.urlopen(req, timeout=45) as resp:
                    text = resp.read().decode("utf-8", errors="replace")
                if "Invalid MAP_KEY" in text or "Exceeded" in text:
                    raise RuntimeError(f"FIRMS API error for {src} {d_str}: {text[:200]}")
                lines = [ln for ln in text.splitlines() if ln.strip()]
                if len(lines) > 1:
                    out_file.write_text(text, encoding="utf-8")
                    saved.append(out_file)
                time.sleep(0.35)
            except Exception as exc:
                logger.warning("FIRMS download skipped %s %s (+%dd): %s", src, d_str, span, exc)
            cur += timedelta(days=span)
    return saved


def load_firms_hotspots(
    firms_dir: Path,
    bbox: Tuple[float, float, float, float] = FIRMS_DEFAULT_BBOX,
    drop_low_confidence: bool = True,
) -> pd.DataFrame:
    """
    Loads all FIRMS CSV / CSV.GZ / Parquet files from `firms_dir`, parses UTC acquisition
    timestamps (`acq_date` + `acq_time` HHMM), filters low-confidence & out-of-bbox points,
    and deduplicates `(lat, lon, acq_ts_sec)`.
    """
    if not firms_dir.exists():
        raise FileNotFoundError(f"FIRMS directory not found: {firms_dir}")

    files = sorted(
        list(firms_dir.glob("*.csv"))
        + list(firms_dir.glob("*.csv.gz"))
        + list(firms_dir.glob("*.parquet"))
    )
    if not files:
        raise FileNotFoundError(
            f"No FIRMS .csv / .csv.gz / .parquet files found in {firms_dir}. "
            "Download archive CSVs from https://firms.modaps.eosdis.nasa.gov/download/ or pass --download-firms."
        )

    parts: List[pd.DataFrame] = []
    west, south, east, north = bbox
    for fp in files:
        try:
            if fp.suffix == ".parquet":
                raw = pd.read_parquet(fp)
            else:
                raw = pd.read_csv(fp, low_memory=False)
        except Exception as exc:
            logger.warning("Failed reading %s: %s", fp.name, exc)
            continue
        if raw.empty:
            continue

        cols = {c.lower(): c for c in raw.columns}
        lat_c = cols.get("latitude") or cols.get("lat")
        lon_c = cols.get("longitude") or cols.get("lon")
        frp_c = cols.get("frp")
        date_c = cols.get("acq_date")
        time_c = cols.get("acq_time")
        ts_c = cols.get("acq_ts_utc") or cols.get("timestamp")
        if not lat_c or not lon_c:
            continue

        sub = pd.DataFrame({
            "lat": pd.to_numeric(raw[lat_c], errors="coerce"),
            "lon": pd.to_numeric(raw[lon_c], errors="coerce"),
            "frp": pd.to_numeric(raw[frp_c], errors="coerce").fillna(1.0) if frp_c else 1.0,
        })
        sub = sub[(sub["lat"] >= south) & (sub["lat"] <= north) & (sub["lon"] >= west) & (sub["lon"] <= east)]
        if sub.empty:
            continue

        if drop_low_confidence and "confidence" in cols:
            conf = raw.loc[sub.index, cols["confidence"]].astype(str).str.strip().str.lower()
            # VIIRS uses 'l'/'n'/'h'; MODIS uses 0..100
            num_conf = pd.to_numeric(conf, errors="coerce")
            keep = np.where(
                num_conf.notna(),
                num_conf >= 30.0,
                ~conf.isin(["l", "low"]),
            )
            sub = sub[keep]
            if sub.empty:
                continue

        if ts_c:
            ts_utc = pd.to_datetime(raw.loc[sub.index, ts_c], utc=True, errors="coerce")
        elif date_c and time_c:
            t_str = (
                pd.to_numeric(raw.loc[sub.index, time_c], errors="coerce")
                .fillna(0)
                .astype(int)
                .astype(str)
                .str.zfill(4)
            )
            dt_str = raw.loc[sub.index, date_c].astype(str).str.strip() + " " + t_str.str[:2] + ":" + t_str.str[2:4] + ":00"
            ts_utc = pd.to_datetime(dt_str, format="%Y-%m-%d %H:%M:%S", utc=True, errors="coerce")
        elif date_c:
            ts_utc = pd.to_datetime(raw.loc[sub.index, date_c], utc=True, errors="coerce")
        else:
            continue

        sub["acq_ts_sec"] = _to_unix_seconds(ts_utc)
        sub = sub[ts_utc.notna() & np.isfinite(sub["lat"]) & np.isfinite(sub["lon"])]
        sub["frp"] = np.maximum(sub["frp"].to_numpy(dtype=np.float32), 0.0)
        parts.append(sub)

    if not parts:
        return pd.DataFrame(columns=["lat", "lon", "frp", "acq_ts_sec", "ux_km", "uy_km"])

    all_df = pd.concat(parts, ignore_index=True)
    # Deduplicate overlapping NRT/SP granules by rounded location + minute
    all_df["_lat_r"] = np.round(all_df["lat"], 3)
    all_df["_lon_r"] = np.round(all_df["lon"], 3)
    all_df = (
        all_df.sort_values("frp", ascending=False)
        .drop_duplicates(subset=["_lat_r", "_lon_r", "acq_ts_sec"])
        .drop(columns=["_lat_r", "_lon_r"])
        .sort_values("acq_ts_sec")
        .reset_index(drop=True)
    )
    ux, uy = _WGS_TO_UTM47.transform(all_df["lon"].to_numpy(dtype=np.float64), all_df["lat"].to_numpy(dtype=np.float64))
    all_df["ux_km"] = (ux / 1000.0).astype(np.float32)
    all_df["uy_km"] = (uy / 1000.0).astype(np.float32)
    logger.info("Loaded %d unique FIRMS hotspots from %d files.", len(all_df), len(files))
    return all_df


LEGACY_DROPPED_HOTSPOT_COLUMNS = (
    "hotspot_count_100km_24h",
    "hotspot_log_frp_100km_24h",
)


def compute_causal_hotspot_features(
    df: pd.DataFrame,
    hotspots_df: pd.DataFrame,
    radius_upwind_km: float = 200.0,
    window_upwind_hours: float = 48.0,
    time_decay_hours: float = 24.0,
    master_grid_df: Optional[pd.DataFrame] = None,
) -> pd.DataFrame:
    """
    Computes strictly causal (`acq_ts <= row_ts`) Gaussian-Plume ventilation-adjusted
    upwind fire score for every row in `df`:
      - `hotspot_upwind_frp_200km_48h`

    Physics terms:
      1. Narrow upwind cone: `max(0, cos_up)^3` (when wind >= 0.3 m/s; calm isotropic <= 30 km)
      2. Advection travel-time matching: Gaussian arrival kernel around `t_travel = d / max(3.6*spd, 2.0)`
         times lifetime decay `exp(-age_h / time_decay_hours)`
      3. Distance attenuation: `10 / (d + 10)`
      4. Vertical plume decoupling: `exp(-max(0, elev_station - elev_fire) / max(blh, 250))`
      5. Box-model ventilation dilution: `1 / (max(blh / 500, 0.25) * (max(spd, 0.5) + 1.0))`

    Vectorized per unique coordinate via spatial `cKDTree` + temporal `np.searchsorted`.
    Drops legacy `hotspot_count_100km_24h` and `hotspot_log_frp_100km_24h` if present.
    """
    n = len(df)
    upwind_arr = np.zeros(n, dtype=np.float32)

    out = df.drop(columns=[c for c in LEGACY_DROPPED_HOTSPOT_COLUMNS if c in df.columns]).copy()
    if n == 0 or hotspots_df.empty:
        out["hotspot_upwind_frp_200km_48h"] = upwind_arr
        return out

    ts_utc = _get_ts_utc_series(df)
    row_ts_sec = _to_unix_seconds(ts_utc)

    lat_col = "lat" if "lat" in df.columns else "centroid_lat"
    lon_col = "lon" if "lon" in df.columns else "centroid_lon"
    row_lats = pd.to_numeric(df[lat_col], errors="coerce").to_numpy(dtype=np.float64)
    row_lons = pd.to_numeric(df[lon_col], errors="coerce").to_numpy(dtype=np.float64)
    row_ux, row_uy = _WGS_TO_UTM47.transform(row_lons, row_lats)
    row_x_km = (row_ux / 1000.0).astype(np.float64)
    row_y_km = (row_uy / 1000.0).astype(np.float64)

    if "wind_u10" in df.columns and "wind_v10" in df.columns:
        u10 = pd.to_numeric(df["wind_u10"], errors="coerce").to_numpy(dtype=np.float64)
        v10 = pd.to_numeric(df["wind_v10"], errors="coerce").to_numpy(dtype=np.float64)
    else:
        u10 = np.full(n, np.nan, dtype=np.float64)
        v10 = np.full(n, np.nan, dtype=np.float64)

    if "blh_m" in df.columns:
        blh_arr = pd.to_numeric(df["blh_m"], errors="coerce").to_numpy(dtype=np.float64)
    else:
        blh_arr = np.full(n, np.nan, dtype=np.float64)

    if "elevation_m" in df.columns:
        st_elev_arr = pd.to_numeric(df["elevation_m"], errors="coerce").to_numpy(dtype=np.float64)
    else:
        st_elev_arr = np.full(n, np.nan, dtype=np.float64)

    fire_xy = np.column_stack([
        hotspots_df["ux_km"].to_numpy(dtype=np.float64),
        hotspots_df["uy_km"].to_numpy(dtype=np.float64),
    ])
    fire_ts = hotspots_df["acq_ts_sec"].to_numpy(dtype=np.int64)
    fire_frp = hotspots_df["frp"].to_numpy(dtype=np.float64)

    # Resolve fire elevation (m MSL): prefer explicit column, else nearest master_grid cell, else 0.0
    if "elevation_m" in hotspots_df.columns:
        fire_elev = pd.to_numeric(hotspots_df["elevation_m"], errors="coerce").fillna(0.0).to_numpy(dtype=np.float64)
    elif master_grid_df is not None and "elevation_m" in master_grid_df.columns and len(master_grid_df) > 0:
        if "utm_x" in master_grid_df.columns and "utm_y" in master_grid_df.columns:
            g_x_km = master_grid_df["utm_x"].to_numpy(dtype=np.float64) / 1000.0
            g_y_km = master_grid_df["utm_y"].to_numpy(dtype=np.float64) / 1000.0
        else:
            g_ux, g_uy = _WGS_TO_UTM47.transform(
                master_grid_df["centroid_lon"].to_numpy(dtype=np.float64),
                master_grid_df["centroid_lat"].to_numpy(dtype=np.float64),
            )
            g_x_km = g_ux / 1000.0
            g_y_km = g_uy / 1000.0
        grid_tree = cKDTree(np.column_stack([g_x_km, g_y_km]))
        _, f_nn = grid_tree.query(fire_xy, k=1)
        g_elev = pd.to_numeric(master_grid_df["elevation_m"], errors="coerce").fillna(0.0).to_numpy(dtype=np.float64)
        fire_elev = g_elev[f_nn]
    else:
        fire_elev = np.zeros(len(hotspots_df), dtype=np.float64)

    fire_tree = cKDTree(fire_xy)

    # Group rows by rounded unique (x_km, y_km) to query spatial ball ONCE per station/cell
    coord_keys = np.round(np.column_stack([row_x_km, row_y_km]), 3)
    uniq_coords, inv_idx = np.unique(coord_keys, axis=0, return_inverse=True)
    logger.info("Computing causal Gaussian-plume FIRMS score for %d rows across %d unique locations...", n, len(uniq_coords))

    w48_sec = int(round(window_upwind_hours * 3600.0))
    decay_h = float(time_decay_hours)
    nbr_lists = fire_tree.query_ball_point(uniq_coords, r=float(radius_upwind_km))

    for uid, fire_idxs in enumerate(nbr_lists):
        if not fire_idxs:
            continue
        # Ensure sorted by acq_ts_sec for searchsorted
        f_idx = np.asarray(fire_idxs, dtype=np.int64)
        f_ts_u = fire_ts[f_idx]
        order_f = np.argsort(f_ts_u, kind="mergesort")
        f_idx = f_idx[order_f]
        f_ts_u = f_ts_u[order_f]
        f_frp_u = np.maximum(fire_frp[f_idx], 1.0)
        f_elev_u = fire_elev[f_idx]
        f_dx = fire_xy[f_idx, 0] - uniq_coords[uid, 0]
        f_dy = fire_xy[f_idx, 1] - uniq_coords[uid, 1]
        f_d = np.sqrt(np.maximum(f_dx * f_dx + f_dy * f_dy, 1e-6))
        f_wdist = 10.0 / (f_d + 10.0)

        r_indices = np.flatnonzero(inv_idx == uid)
        r_ts = row_ts_sec[r_indices]
        r_u = u10[r_indices]
        r_v = v10[r_indices]
        r_blh = blh_arr[r_indices]
        r_elev = st_elev_arr[r_indices]

        lo48 = np.searchsorted(f_ts_u, r_ts - w48_sec, side="left")
        hi = np.searchsorted(f_ts_u, r_ts, side="right")  # strictly causal: acq_ts <= row_ts

        for j in range(len(r_indices)):
            a = int(lo48[j])
            b = int(hi[j])
            if b <= a:
                continue
            out_i = int(r_indices[j])
            t_cur = r_ts[j]

            sl_frp = f_frp_u[a:b]
            sl_dx = f_dx[a:b]
            sl_dy = f_dy[a:b]
            sl_d = f_d[a:b]
            sl_wdist = f_wdist[a:b]
            age_h = (t_cur - f_ts_u[a:b]).astype(np.float64) / 3600.0

            uu = r_u[j]
            vv = r_v[j]
            spd = math.hypot(uu, vv) if (np.isfinite(uu) and np.isfinite(vv)) else 0.0
            blh_raw = r_blh[j]
            blh_eff = float(blh_raw) if (np.isfinite(blh_raw) and blh_raw > 0.0) else 500.0

            if spd >= 0.3:
                # 1) Narrow upwind plume cone: cos^3
                cos_up = np.maximum(0.0, (-uu * sl_dx - vv * sl_dy) / (spd * sl_d))
                align = cos_up * cos_up * cos_up
                # 2) Advection travel-time matching + atmospheric lifetime decay
                v_kmh = max(spd * 3.6, 2.0)
                t_trav = sl_d / v_kmh
                sigma_t = np.maximum(4.0, 0.4 * t_trav)
                w_adv = np.exp(-0.5 * ((age_h - t_trav) / sigma_t) ** 2) * np.exp(-age_h / decay_h)
            else:
                # Calm air fallback: tight local trapping
                align = np.where(sl_d <= 30.0, 0.5, 0.05)
                w_adv = np.exp(-age_h / 12.0)

            # 3) Vertical plume decoupling (stations sitting above valley BLH)
            st_e = r_elev[j]
            if np.isfinite(st_e):
                dz = np.maximum(0.0, st_e - f_elev_u[a:b])
                w_elev = np.exp(-dz / max(blh_eff, 250.0))
            else:
                w_elev = 1.0

            # 4) Box-model ventilation dilution: 1 / (BLH * wind_speed)
            vent = max(blh_eff / 500.0, 0.25) * (max(spd, 0.5) + 1.0)
            score = float(np.sum(sl_frp * align * w_adv * sl_wdist * w_elev)) / vent
            upwind_arr[out_i] = np.float32(np.log1p(score))

    out["hotspot_upwind_frp_200km_48h"] = upwind_arr
    return out


def main() -> None:
    p = argparse.ArgumentParser(description="Patch DEM & causal FIRMS hotspot features onto existing training matrix.")
    p.add_argument("--matrix", type=Path, required=True, help="Existing unified_pm25_matrix*.parquet")
    p.add_argument("--out", type=Path, default=None, help="Output parquet path (default: <stem>_enriched.parquet)")
    p.add_argument("--master-grid", type=Path, default=GEO_DIR / "thailand_2km_master_grid.parquet")
    p.add_argument("--skip-dem", action="store_true", help="Skip DEM column patching.")
    p.add_argument("--firms-dir", type=Path, default=DATA_DIR / "firms", help="Directory containing FIRMS CSV/Parquet files.")
    p.add_argument("--download-firms-country", action="store_true", help="Download completed-year FIRMS country CSVs (Thailand/Myanmar/Cambodia, zero MAP_KEY needed).")
    p.add_argument("--download-firms", action="store_true", help="Fetch FIRMS Area CSVs (uses --firms-map-key for full range including 2026; falls back to country CSVs if key empty).")
    p.add_argument("--firms-map-key", type=str, default=os.environ.get("FIRMS_MAP_KEY", ""), help="NASA FIRMS MAP_KEY.")
    p.add_argument("--skip-hotspots", action="store_true", help="Only patch DEM, skip hotspot columns.")
    args = p.parse_args()

    if not args.matrix.exists():
        raise FileNotFoundError(f"Input matrix not found: {args.matrix}")

    logger.info("Loading matrix %s ...", args.matrix)
    df = pd.read_parquet(args.matrix)
    logger.info("Loaded %d rows x %d cols", len(df), len(df.columns))

    if not args.skip_dem:
        df = patch_dem_columns(df, args.master_grid)

    if not args.skip_hotspots:
        ts_utc = _get_ts_utc_series(df)
        years_needed = sorted(set(ts_utc.dt.year.dropna().astype(int).tolist()))
        if args.download_firms_country or (args.download_firms and not args.firms_map_key):
            download_firms_country_archives(args.firms_dir, years_needed)
        if args.download_firms and args.firms_map_key:
            # Download country archives for past completed years first (fast, 1 file/year), then API for remaining/current year
            cur_year = datetime.now(timezone.utc).year
            past_years = [y for y in years_needed if y < cur_year]
            if past_years:
                download_firms_country_archives(args.firms_dir, past_years)
                s_dt = f"{cur_year}-01-01"
                e_dt = ts_utc.max().strftime("%Y-%m-%d")
                if ts_utc.max() >= pd.Timestamp(s_dt, tz="UTC"):
                    download_firms_range(args.firms_dir, args.firms_map_key, s_dt, e_dt)
            else:
                s_dt = (ts_utc.min() - pd.Timedelta(hours=48)).strftime("%Y-%m-%d")
                e_dt = ts_utc.max().strftime("%Y-%m-%d")
                download_firms_range(args.firms_dir, args.firms_map_key, s_dt, e_dt)
        elif args.download_firms and not args.firms_map_key:
            cur_year = datetime.now(timezone.utc).year
            if cur_year in years_needed:
                logger.warning(
                    "FIRMS yearly country CSVs do not include incomplete year %d. "
                    "Pass --firms-map-key <KEY> (free at firms.modaps.eosdis.nasa.gov/api/area/) "
                    "or place %d FIRMS archive CSVs in %s.",
                    cur_year, cur_year, args.firms_dir,
                )

        hotspots = load_firms_hotspots(args.firms_dir)
        master_grid_df = pd.read_parquet(args.master_grid) if args.master_grid.exists() else None
        df = compute_causal_hotspot_features(df, hotspots, master_grid_df=master_grid_df)

        for col in HOTSPOT_FEATURE_COLUMNS:
            s = df[col]
            pct_nz = float((s > 0).mean() * 100.0)
            corr = (
                float(df[[col, "observed_pm25"]].dropna().corr().iloc[0, 1])
                if "observed_pm25" in df.columns and s.std() > 1e-6
                else float("nan")
            )
            logger.info("  %s: mean=%.3f, p95=%.3f, max=%.3f, >0=%.1f%%, corr(PM2.5)=%+.3f", col, s.mean(), s.quantile(0.95), s.max(), pct_nz, corr)

    out_path = args.out or args.matrix.with_name(f"{args.matrix.stem}_enriched{args.matrix.suffix}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(f".{out_path.name}.tmp.{os.getpid()}")
    df.to_parquet(tmp, compression="snappy", index=False)
    os.replace(tmp, out_path)
    logger.info("Wrote enriched matrix -> %s (%d rows x %d cols)", out_path, len(df), len(df.columns))


if __name__ == "__main__":
    main()
