"""
Check & Repair Thailand 2 km Master Grid Topography (Copernicus GLO-30 DEM + Coastline Distance).

Background:
  Audit of `data/geo/thailand_2km_master_grid.parquet` revealed two structural defects:
  1. ~98.9% of cells (273,389 / 276,317) carried synthetic/placeholder DEM values where
     `slope_deg ≈ 0.1 * elevation_std` and ~23.7% of cells were floored at `elevation_m == 1.0`
     (including inland provinces like Phitsanulok, Sukhothai, Saraburi, and Betong).
  2. `dist_coast_km` was stale (~143 km for Bangkok instead of ~27 km from Gulf of Thailand).

What this script does:
  - `--check-only`: Audits the master grid and reports tile coverage, `elevation_m == 1.0`
    counts, synthetic DEM signature counts, landmark sanity checks, and missing 1°x1° tiles.
  - Default (repair mode):
      1. Optionally downloads missing 1°x1° Copernicus GLO-30 DEM GeoTIFFs from AWS Open Data
         (`s3://copernicus-dem-30m/`, anonymous HTTPS, zero credentials required).
      2. Extracts fast vectorized 30m zonal statistics (`elevation_m`, `elevation_std`,
         `relief_m`, `slope_deg`, `aspect_sin`, `aspect_cos`) per tile, clipping windows cleanly
         at tile borders so edge cells are never dropped.
      3. Recomputes vectorized `tpi_index` (r=6 km) and `dist_coast_km` (`compute_dist_coast_only`).
      4. Drops legacy `coriolis_param` (A2 compliance) and saves atomically.

Usage:
  # 1. Audit only (no downloads, no writes):
  python scripts/repair_master_grid_dem.py --check-only

  # 2. Download missing Copernicus 30m DEM tiles & repair master grid:
  python scripts/repair_master_grid_dem.py --download-missing --workers 8

  # 3. Also sync repaired grid to inference repo (optional):
  python scripts/repair_master_grid_dem.py --download-missing \\
      --sync-out ../dust-predtion-inference/assets/thailand_2km_master_grid.parquet
"""

from __future__ import annotations

import argparse
import json
import logging
import math
import os
import shutil
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import numpy as np
import pandas as pd
import pyproj
from scipy.spatial import cKDTree

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config.paths import GEO_DIR  # noqa: E402
from src.features.grid_engine import compute_dist_coast_only  # noqa: E402

try:
    import rasterio
    HAS_RASTERIO = True
except ImportError:
    HAS_RASTERIO = False

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("RepairMasterGridDEM")

COPERNICUS_BASE_URL = "https://copernicus-dem-30m.s3.amazonaws.com"

LANDMARKS: Tuple[Tuple[str, float, float], ...] = (
    ("Bangkok (bkp100t)", 13.7852, 100.6692),
    ("Phitsanulok (86t)", 16.8208, 100.2647),
    ("Sukhothai (96t)", 17.0061, 99.8260),
    ("Saraburi Na Phralan (24t)", 14.6960, 100.8780),
    ("Chiang Mai City (35t)", 18.8407, 98.9690),
    ("Pai Airport (o64)", 19.3696, 98.4366),
    ("Betong (78t)", 5.7639, 101.0720),
)


def tile_name_for(lat_floor: int, lon_floor: int) -> str:
    ns = "N" if lat_floor >= 0 else "S"
    ew = "E" if lon_floor >= 0 else "W"
    return f"Copernicus_DSM_COG_10_{ns}{abs(lat_floor):02d}_00_{ew}{abs(lon_floor):03d}_00_DEM"


def required_tiles_from_grid(df: pd.DataFrame) -> List[Tuple[int, int]]:
    lat_f = np.floor(df["centroid_lat"].to_numpy(dtype=np.float64)).astype(int)
    lon_f = np.floor(df["centroid_lon"].to_numpy(dtype=np.float64)).astype(int)
    pairs = sorted(set(zip(lat_f.tolist(), lon_f.tolist())))
    return pairs


def discover_dem_tiles(dem_dir: Path) -> Dict[Tuple[int, int], Path]:
    """Scans `dem_dir` for valid GeoTIFF DEM tiles keyed by `(lat_floor, lon_floor)`."""
    found: Dict[Tuple[int, int], Path] = {}
    if not dem_dir.exists():
        return found
    for p in sorted(list(dem_dir.glob("*.tif")) + list(dem_dir.glob("*.tiff"))):
        if p.stat().st_size < 100_000:
            continue
        name = p.stem
        # Fast parse standard Copernicus name, fallback to rasterio bounds
        try:
            parts = name.split("_")
            lat_tok = next((t for t in parts if (t.startswith("N") or t.startswith("S")) and len(t) == 3), None)
            lon_tok = next((t for t in parts if (t.startswith("E") or t.startswith("W")) and len(t) == 4), None)
            if lat_tok and lon_tok:
                lt = int(lat_tok[1:]) * (1 if lat_tok[0] == "N" else -1)
                ln = int(lon_tok[1:]) * (1 if lon_tok[0] == "E" else -1)
                found[(lt, ln)] = p
                continue
        except Exception:
            pass
        if HAS_RASTERIO:
            try:
                with rasterio.open(p) as src:
                    b = src.bounds
                    lt = int(math.floor((b.bottom + b.top) * 0.5))
                    ln = int(math.floor((b.left + b.right) * 0.5))
                    found[(lt, ln)] = p
            except Exception:
                continue
    return found


def download_single_dem_tile(
    lat_floor: int,
    lon_floor: int,
    dem_dir: Path,
    timeout_sec: int = 60,
) -> Tuple[Tuple[int, int], str, Optional[Path]]:
    """Downloads one 1°x1° Copernicus GLO-30 COG tile if missing. Returns (key, status, path)."""
    tname = tile_name_for(lat_floor, lon_floor)
    dest = dem_dir / f"{tname}.tif"
    if dest.exists() and dest.stat().st_size > 1_000_000:
        return (lat_floor, lon_floor), "cached", dest

    url = f"{COPERNICUS_BASE_URL}/{tname}/{tname}.tif"
    tmp = dest.with_suffix(".tif.part")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ThailandDustPrediction/2.0"})
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp, open(tmp, "wb") as fout:
            shutil.copyfileobj(resp, fout)
        if tmp.stat().st_size < 100_000:
            tmp.unlink(missing_ok=True)
            return (lat_floor, lon_floor), "too_small", None
        os.replace(tmp, dest)
        return (lat_floor, lon_floor), "downloaded", dest
    except urllib.error.HTTPError as exc:
        tmp.unlink(missing_ok=True)
        if exc.code in (403, 404):
            return (lat_floor, lon_floor), "not_found_ocean", None
        return (lat_floor, lon_floor), f"http_{exc.code}", None
    except Exception as exc:
        tmp.unlink(missing_ok=True)
        return (lat_floor, lon_floor), f"error:{exc}", None


def compute_tpi_and_relief_utm(
    lats: np.ndarray,
    lons: np.ndarray,
    elevs: np.ndarray,
    tpi_radius_km: float = 6.0,
    relief_radius_km: float = 2.0,
) -> Tuple[np.ndarray, np.ndarray]:
    """Vectorized TPI (r=6 km) and local relief (r=2 km) in EPSG:32647 km."""
    n = len(elevs)
    to_utm = pyproj.Transformer.from_crs("EPSG:4326", "EPSG:32647", always_xy=True)
    xm, ym = to_utm.transform(np.asarray(lons, dtype=np.float64), np.asarray(lats, dtype=np.float64))
    coords_km = np.column_stack([xm / 1000.0, ym / 1000.0])
    tree = cKDTree(coords_km)
    elev_f = np.asarray(elevs, dtype=np.float64)

    # TPI = elev - mean(elev within 6 km)
    idx_lists = tree.query_ball_point(coords_km, r=tpi_radius_km)
    counts = np.array([len(v) for v in idx_lists], dtype=np.int64)
    tpi = np.zeros(n, dtype=np.float32)
    if counts.sum() > 0:
        flat = np.concatenate([np.asarray(v, dtype=np.int64) for v in idx_lists if len(v) > 0])
        cell_ids = np.repeat(np.arange(n, dtype=np.int64), counts)
        flat_vals = elev_f[flat]
        valid = np.isfinite(flat_vals)
        sums = np.bincount(cell_ids, weights=np.where(valid, flat_vals, 0.0), minlength=n)
        v_cnt = np.bincount(cell_ids, weights=valid.astype(np.float64), minlength=n)
        mean_surr = np.where(v_cnt > 0, sums / np.maximum(v_cnt, 1.0), elev_f)
        mean_surr = np.where(counts > 1, mean_surr, elev_f)
        tpi = (elev_f - mean_surr).astype(np.float32)

    # 2km neighbor relief fallback
    rel_lists = tree.query_ball_point(coords_km, r=relief_radius_km)
    rel_counts = np.array([len(v) for v in rel_lists], dtype=np.int64)
    relief = np.zeros(n, dtype=np.float32)
    if rel_counts.sum() > 0:
        flat_r = np.concatenate([np.asarray(v, dtype=np.int64) for v in rel_lists if len(v) > 0])
        cell_ids_r = np.repeat(np.arange(n, dtype=np.int64), rel_counts)
        flat_vals_r = elev_f[flat_r]
        valid_r = np.isfinite(flat_vals_r)
        fmax = np.full(n, -np.inf)
        fmin = np.full(n, np.inf)
        np.maximum.at(fmax, cell_ids_r[valid_r], flat_vals_r[valid_r])
        np.minimum.at(fmin, cell_ids_r[valid_r], flat_vals_r[valid_r])
        relief = np.where(rel_counts > 1, (fmax - fmin).astype(np.float32), np.float32(0.0)).astype(np.float32)
        relief[~np.isfinite(relief)] = np.float32(0.0)
    return tpi, relief


def audit_master_grid(df: pd.DataFrame, dem_dir: Path) -> Dict[str, Any]:
    """Computes diagnostic metrics for master grid DEM & coastline quality."""
    n = len(df)
    elev = df["elevation_m"].to_numpy(dtype=np.float64)
    std = df["elevation_std"].to_numpy(dtype=np.float64)
    slp = df["slope_deg"].to_numpy(dtype=np.float64)

    synthetic_mask = np.abs(slp - 0.1 * std) < 0.05
    eq1_mask = elev == 1.0
    le1_mask = elev <= 1.0

    req_tiles = required_tiles_from_grid(df)
    found_tiles = discover_dem_tiles(dem_dir)
    missing_tiles = [t for t in req_tiles if t not in found_tiles]

    coords = np.column_stack([df["centroid_lat"].to_numpy(dtype=float), df["centroid_lon"].to_numpy(dtype=float)])
    tree = cKDTree(coords)
    landmarks_out: List[Dict[str, Any]] = []
    for name, lat, lon in LANDMARKS:
        _, idx = tree.query([lat, lon])
        row = df.iloc[int(idx)]
        landmarks_out.append({
            "name": name,
            "grid_id": str(row.get("grid_id", "")),
            "elevation_m": round(float(row["elevation_m"]), 2),
            "elevation_std": round(float(row["elevation_std"]), 2),
            "slope_deg": round(float(row["slope_deg"]), 2),
            "dist_coast_km": round(float(row["dist_coast_km"]), 2),
            "is_synthetic": bool(abs(float(row["slope_deg"]) - 0.1 * float(row["elevation_std"])) < 0.05),
        })

    by_lat_band: Dict[int, Dict[str, Any]] = {}
    lat_f = np.floor(df["centroid_lat"].to_numpy(dtype=float)).astype(int)
    for lb in sorted(np.unique(lat_f).tolist()):
        m = lat_f == lb
        by_lat_band[int(lb)] = {
            "n_cells": int(m.sum()),
            "pct_eq1": round(float(eq1_mask[m].mean() * 100.0), 1),
            "pct_synthetic": round(float(synthetic_mask[m].mean() * 100.0), 1),
            "elev_median": round(float(np.nanmedian(elev[m])), 1),
            "elev_max": round(float(np.nanmax(elev[m])), 1),
        }

    return {
        "n_cells": int(n),
        "n_elev_eq_1": int(eq1_mask.sum()),
        "pct_elev_eq_1": round(float(eq1_mask.mean() * 100.0), 2),
        "n_elev_le_1": int(le1_mask.sum()),
        "n_synthetic_placeholder": int(synthetic_mask.sum()),
        "pct_synthetic_placeholder": round(float(synthetic_mask.mean() * 100.0), 2),
        "n_nan_elev": int(np.isnan(elev).sum()),
        "elev_min": round(float(np.nanmin(elev)), 2),
        "elev_median": round(float(np.nanmedian(elev)), 2),
        "elev_max": round(float(np.nanmax(elev)), 2),
        "n_required_tiles": len(req_tiles),
        "n_cached_tiles": len(req_tiles) - len(missing_tiles),
        "n_missing_tiles": len(missing_tiles),
        "missing_tiles": [tile_name_for(lt, ln) for lt, ln in missing_tiles[:20]],
        "landmarks": landmarks_out,
        "by_lat_band": by_lat_band,
    }


def extract_dem_stats_fast(
    df: pd.DataFrame,
    tile_map: Dict[Tuple[int, int], Path],
    cell_size_m: float = 2000.0,
) -> Tuple[pd.DataFrame, Dict[str, int]]:
    """
    Fast vectorized extraction of 30m Copernicus DEM statistics per 1°x1° tile.
    Loads each tile array once into RAM (~50 MB) and computes slope/aspect via NumPy.
    """
    if not HAS_RASTERIO:
        raise RuntimeError("rasterio is required to extract DEM GeoTIFF statistics (`pip install rasterio`).")

    out = df.copy()
    n = len(out)
    lats = out["centroid_lat"].to_numpy(dtype=np.float64)
    lons = out["centroid_lon"].to_numpy(dtype=np.float64)
    lat_f = np.floor(lats).astype(int)
    lon_f = np.floor(lons).astype(int)

    elev_mean = out["elevation_m"].to_numpy(dtype=np.float32).copy()
    elev_std = out["elevation_std"].to_numpy(dtype=np.float32).copy()
    relief_arr = (
        out["relief_m"].to_numpy(dtype=np.float32).copy()
        if "relief_m" in out.columns
        else np.zeros(n, dtype=np.float32)
    )
    slope_arr = out["slope_deg"].to_numpy(dtype=np.float32).copy()
    asp_sin_arr = out["aspect_sin"].to_numpy(dtype=np.float32).copy()
    asp_cos_arr = out["aspect_cos"].to_numpy(dtype=np.float32).copy()

    half_px = max(1, int(round((cell_size_m * 0.5) / 30.0)))
    stats = {"tiles_processed": 0, "cells_updated": 0, "cells_no_tile": 0, "cells_invalid_dem": 0}

    # Group cell indices by (lat_floor, lon_floor)
    tile_cells: Dict[Tuple[int, int], List[int]] = {}
    for i, (lt, ln) in enumerate(zip(lat_f.tolist(), lon_f.tolist())):
        tile_cells.setdefault((lt, ln), []).append(i)

    for key, idx_list in sorted(tile_cells.items()):
        tpath = tile_map.get(key)
        if tpath is None or not tpath.exists():
            stats["cells_no_tile"] += len(idx_list)
            continue

        with rasterio.open(tpath) as src:
            dem = src.read(1).astype(np.float32)
            h, w = dem.shape
            nodata = src.nodata
            invalid = (~np.isfinite(dem)) | (dem <= -9000.0)
            if nodata is not None and np.isfinite(nodata):
                invalid |= dem == np.float32(nodata)
            dem_clean = np.where(invalid, np.nan, dem)

            # Vectorized 30m gradient for entire 1°x1° tile
            mid_lat = key[0] + 0.5
            dy_m = np.float32(30.87)
            dx_m = np.float32(30.87 * max(math.cos(math.radians(mid_lat)), 0.2))
            dz_dx = np.full_like(dem_clean, np.nan)
            dz_dy = np.full_like(dem_clean, np.nan)
            dz_dx[:, 1:-1] = (dem_clean[:, 2:] - dem_clean[:, :-2]) / (2.0 * dx_m)
            dz_dy[1:-1, :] = (dem_clean[:-2, :] - dem_clean[2:, :]) / (2.0 * dy_m)
            slp_grid = np.degrees(np.arctan(np.hypot(dz_dx, dz_dy))).astype(np.float32)
            asp_rad = np.arctan2(dz_dy, -dz_dx).astype(np.float32)
            sin_grid = np.sin(asp_rad).astype(np.float32)
            cos_grid = np.cos(asp_rad).astype(np.float32)

            rows, cols = rasterio.transform.rowcol(src.transform, lons[idx_list], lats[idx_list])
            for local_i, cell_idx in enumerate(idx_list):
                r = int(rows[local_i])
                c = int(cols[local_i])
                r0 = max(0, r - half_px)
                r1 = min(h, r + half_px + 1)
                c0 = max(0, c - half_px)
                c1 = min(w, c + half_px + 1)
                if r1 <= r0 or c1 <= c0:
                    stats["cells_invalid_dem"] += 1
                    continue

                win = dem_clean[r0:r1, c0:c1]
                valid = win[np.isfinite(win)]
                if len(valid) < 4:
                    stats["cells_invalid_dem"] += 1
                    continue

                elev_mean[cell_idx] = np.float32(np.mean(valid))
                elev_std[cell_idx] = np.float32(np.std(valid))
                relief_arr[cell_idx] = np.float32(np.max(valid) - np.min(valid))

                slp_win = slp_grid[r0:r1, c0:c1]
                sin_win = sin_grid[r0:r1, c0:c1]
                cos_win = cos_grid[r0:r1, c0:c1]
                if np.isfinite(slp_win).any():
                    slope_arr[cell_idx] = np.float32(np.nanmean(slp_win))
                    asp_sin_arr[cell_idx] = np.float32(np.nanmean(sin_win))
                    asp_cos_arr[cell_idx] = np.float32(np.nanmean(cos_win))
                stats["cells_updated"] += 1
        stats["tiles_processed"] += 1

    out["elevation_m"] = elev_mean
    out["elevation_std"] = elev_std
    out["relief_m"] = relief_arr
    out["slope_deg"] = slope_arr
    out["aspect_sin"] = asp_sin_arr
    out["aspect_cos"] = asp_cos_arr
    return out, stats


def print_audit_summary(title: str, audit: Dict[str, Any]) -> None:
    print(f"\n=== {title} ===")
    print(
        f"Cells: {audit['n_cells']:,} | elev==1.0: {audit['n_elev_eq_1']:,} ({audit['pct_elev_eq_1']:.2f}%) | "
        f"synthetic(slp≈0.1*std): {audit['n_synthetic_placeholder']:,} ({audit['pct_synthetic_placeholder']:.2f}%)"
    )
    print(
        f"Elevation (m): min={audit['elev_min']:.1f}, median={audit['elev_median']:.1f}, max={audit['elev_max']:.1f} | "
        f"DEM tiles cached: {audit['n_cached_tiles']}/{audit['n_required_tiles']} (missing={audit['n_missing_tiles']})"
    )
    if audit["missing_tiles"]:
        print("  Sample missing tiles:", ", ".join(audit["missing_tiles"][:8]))
    print("  Landmarks:")
    for lm in audit["landmarks"]:
        tag = " [SYNTHETIC]" if lm["is_synthetic"] else ""
        print(
            f"    {lm['name']:28s} | elev={lm['elevation_m']:7.1f}m std={lm['elevation_std']:5.1f} "
            f"slp={lm['slope_deg']:5.2f}° coast={lm['dist_coast_km']:6.1f}km{tag}"
        )


def main() -> None:
    p = argparse.ArgumentParser(description="Check & repair Thailand 2km Master Grid DEM and coastline distances.")
    p.add_argument("--master-grid", type=Path, default=GEO_DIR / "thailand_2km_master_grid.parquet")
    p.add_argument("--dem-dir", type=Path, default=GEO_DIR / "dem")
    p.add_argument("--out", type=Path, default=None, help="Output parquet path (default: overwrite --master-grid atomically)")
    p.add_argument("--sync-out", type=Path, default=None, help="Optional secondary parquet copy (e.g. inference assets)")
    p.add_argument("--check-only", action="store_true", help="Audit master grid without downloading or writing.")
    p.add_argument("--download-missing", action="store_true", help="Download missing Copernicus 30m DEM tiles from AWS S3.")
    p.add_argument("--workers", type=int, default=8, help="Concurrent tile downloads.")
    p.add_argument("--report-out", type=Path, default=None, help="Optional JSON audit report path.")
    args = p.parse_args()

    if not args.master_grid.exists():
        raise FileNotFoundError(f"Master grid not found: {args.master_grid}")

    df = pd.read_parquet(args.master_grid)
    before = audit_master_grid(df, args.dem_dir)
    print_audit_summary("BEFORE AUDIT", before)

    if args.check_only:
        if args.report_out:
            args.report_out.parent.mkdir(parents=True, exist_ok=True)
            args.report_out.write_text(json.dumps({"before": before}, indent=2), encoding="utf-8")
        return

    req_tiles = required_tiles_from_grid(df)
    tile_map = discover_dem_tiles(args.dem_dir)
    missing = [t for t in req_tiles if t not in tile_map]

    if missing and args.download_missing:
        args.dem_dir.mkdir(parents=True, exist_ok=True)
        logger.info("Downloading %d missing Copernicus GLO-30 DEM tiles to %s (workers=%d)...", len(missing), args.dem_dir, args.workers)
        status_counts: Dict[str, int] = {}
        with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
            futs = [pool.submit(download_single_dem_tile, lt, ln, args.dem_dir) for lt, ln in missing]
            for fut in as_completed(futs):
                key, st, path = fut.result()
                status_counts[st] = status_counts.get(st, 0) + 1
                if path is not None:
                    tile_map[key] = path
        logger.info("DEM tile download summary: %s", status_counts)
    elif missing:
        logger.warning("%d DEM tiles missing locally; pass --download-missing to fetch from AWS S3.", len(missing))

    repaired, extract_stats = extract_dem_stats_fast(df, tile_map)
    logger.info("DEM extraction stats: %s", extract_stats)

    # Recompute TPI (6km) and fallback relief (2km) where needed
    logger.info("Recomputing vectorized TPI (r=6 km)...")
    tpi, relief_2km = compute_tpi_and_relief_utm(
        repaired["centroid_lat"].to_numpy(dtype=np.float64),
        repaired["centroid_lon"].to_numpy(dtype=np.float64),
        repaired["elevation_m"].to_numpy(dtype=np.float64),
    )
    repaired["tpi_index"] = tpi
    if "relief_m" not in repaired.columns:
        repaired["relief_m"] = relief_2km

    logger.info("Recomputing coastal distance (`dist_coast_km`)...")
    repaired["dist_coast_km"] = compute_dist_coast_only(
        repaired["centroid_lat"].to_numpy(dtype=np.float64),
        repaired["centroid_lon"].to_numpy(dtype=np.float64),
    )
    if "coriolis_param" in repaired.columns:
        repaired = repaired.drop(columns=["coriolis_param"])

    after = audit_master_grid(repaired, args.dem_dir)
    print_audit_summary("AFTER REPAIR AUDIT", after)

    out_path = args.out or args.master_grid
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(f".{out_path.name}.tmp.{os.getpid()}")
    repaired.to_parquet(tmp, compression="snappy", index=False)
    os.replace(tmp, out_path)
    logger.info("Saved repaired master grid -> %s (%d rows)", out_path, len(repaired))

    if args.sync_out:
        args.sync_out.parent.mkdir(parents=True, exist_ok=True)
        tmp_s = args.sync_out.with_name(f".{args.sync_out.name}.tmp.{os.getpid()}")
        repaired.to_parquet(tmp_s, compression="snappy", index=False)
        os.replace(tmp_s, args.sync_out)
        logger.info("Synced copy -> %s", args.sync_out)

    rep_path = args.report_out or (out_path.parent / "dem_repair_audit.json")
    rep_path.write_text(
        json.dumps(
            {
                "generated_at_utc": datetime.now(timezone.utc).isoformat(),
                "before": before,
                "after": after,
                "extract_stats": extract_stats,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    logger.info("Audit JSON written -> %s", rep_path)


if __name__ == "__main__":
    main()
