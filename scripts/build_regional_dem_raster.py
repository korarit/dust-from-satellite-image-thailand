"""
Build a compact Regional 2 km DEM Raster (`regional_dem_2km.npz`, ~0.5 MB) covering
Thailand + neighboring upwind transboundary zones (4.0°-23.0°N, 95.0°-108.0°E) from
AWS Open Data Copernicus GLO-90 COG tiles (`s3://copernicus-dem-90m/`, anonymous HTTPS).

Used by both training (`scripts/enrich_matrix_dem_and_hotspots.py`) and live inference
(`src/ingest/firms.py`) to compute:
  1. True terrain elevation (`fire_elev`) for hotspots inside Thailand, Myanmar, Laos, and Cambodia.
  2. O(1) vectorized mountain ridge barrier heights (`h_barrier`) along `fire -> station` paths
     so smoke behind mountain ranges (Thanon Thong Chai, Daen Lao, Cardamom/Banthat, etc.)
     is physically attenuated.

Usage:
  python scripts/build_regional_dem_raster.py \
      --out data/geo/regional_dem_2km.npz \
      --sync-out ../dust-predtion-inference/assets/regional_dem_2km.npz
"""

from __future__ import annotations

import argparse
import logging
import math
import os
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Optional, Tuple

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config.paths import GEO_DIR  # noqa: E402

try:
    import rasterio
    from rasterio.enums import Resampling
except ImportError as exc:  # pragma: no cover
    raise SystemExit("rasterio is required to build regional_dem_2km.npz") from exc

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("BuildRegionalDEM")

COPERNICUS_GLO90_BASE = "https://copernicus-dem-90m.s3.amazonaws.com"
DEFAULT_BBOX = (95, 4, 108, 23)  # lon_min, lat_min, lon_max, lat_max (integer degrees)


def glo90_tile_url(lat_floor: int, lon_floor: int) -> str:
    ns = "N" if lat_floor >= 0 else "S"
    ew = "E" if lon_floor >= 0 else "W"
    tname = f"Copernicus_DSM_COG_30_{ns}{abs(lat_floor):02d}_00_{ew}{abs(lon_floor):03d}_00_DEM"
    return f"{COPERNICUS_GLO90_BASE}/{tname}/{tname}.tif"


def fetch_tile_downsampled(
    lat_floor: int,
    lon_floor: int,
    cells_per_deg: int = 50,
) -> Tuple[int, int, Optional[np.ndarray], str]:
    """Reads one 1°x1° Copernicus GLO-90 COG overview directly over HTTPS into `(cells_per_deg, cells_per_deg)`."""
    url = glo90_tile_url(lat_floor, lon_floor)
    try:
        with rasterio.Env(
            GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
            CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif",
            GDAL_HTTP_TIMEOUT="20",
            GDAL_HTTP_MAX_RETRY="2",
        ):
            with rasterio.open(url) as src:
                arr = src.read(
                    1,
                    out_shape=(cells_per_deg, cells_per_deg),
                    resampling=Resampling.average,
                ).astype(np.float32)
                nodata = src.nodata
                if nodata is not None:
                    arr = np.where(arr == nodata, 0.0, arr)
                arr = np.where(np.isfinite(arr), np.clip(arr, -500.0, 9000.0), 0.0)
                return lat_floor, lon_floor, arr, "ok"
    except Exception as exc:
        msg = str(exc)
        if "404" in msg or "403" in msg or "does not exist" in msg.lower():
            return lat_floor, lon_floor, None, "ocean"
        return lat_floor, lon_floor, None, f"err:{msg[:80]}"


def build_regional_dem(
    lon_min: int = DEFAULT_BBOX[0],
    lat_min: int = DEFAULT_BBOX[1],
    lon_max: int = DEFAULT_BBOX[2],
    lat_max: int = DEFAULT_BBOX[3],
    step_deg: float = 0.02,
    workers: int = 12,
) -> Tuple[np.ndarray, float, float, float, float]:
    """
    Builds a north-up `(H, W)` int16 elevation raster in meters covering
    `[lat_min, lat_max] x [lon_min, lon_max]` at `step_deg` resolution.
    Row 0 corresponds to `lat_max - 0.5 * step_deg` (top edge `lat_max`),
    Col 0 corresponds to `lon_min + 0.5 * step_deg` (left edge `lon_min`).
    """
    cells_per_deg = int(round(1.0 / float(step_deg)))
    if abs(cells_per_deg * step_deg - 1.0) > 1e-6:
        raise ValueError(f"1.0 / step_deg must be an integer, got step_deg={step_deg}")

    n_lat_tiles = int(lat_max - lat_min)
    n_lon_tiles = int(lon_max - lon_min)
    height = n_lat_tiles * cells_per_deg
    width = n_lon_tiles * cells_per_deg
    raster = np.zeros((height, width), dtype=np.int16)

    tile_keys = [
        (lt, ln)
        for lt in range(lat_min, lat_max)
        for ln in range(lon_min, lon_max)
    ]
    logger.info(
        "Fetching %d Copernicus GLO-90 tiles (%d°-%d°N, %d°-%d°E, step=%.3f° -> %dx%d)...",
        len(tile_keys), lat_min, lat_max, lon_min, lon_max, step_deg, height, width,
    )

    n_ok = 0
    n_ocean = 0
    n_err = 0
    with ThreadPoolExecutor(max_workers=max(1, int(workers))) as ex:
        futs = [ex.submit(fetch_tile_downsampled, lt, ln, cells_per_deg) for lt, ln in tile_keys]
        for fut in as_completed(futs):
            lt, ln, arr, status = fut.result()
            if status == "ok" and arr is not None:
                # North-up raster: top row = lat_max, so tile [lt, lt+1] sits at row offset (lat_max - (lt + 1)) * cpd
                r0 = (lat_max - (lt + 1)) * cells_per_deg
                c0 = (ln - lon_min) * cells_per_deg
                raster[r0 : r0 + cells_per_deg, c0 : c0 + cells_per_deg] = np.rint(arr).astype(np.int16)
                n_ok += 1
            elif status == "ocean":
                n_ocean += 1
            else:
                n_err += 1
                logger.warning("Tile N%02dE%03d skipped (%s)", lt, ln, status)

    logger.info(
        "Completed regional DEM: %d land tiles, %d ocean tiles, %d errors | elev min=%dm, max=%dm",
        n_ok, n_ocean, n_err, int(raster.min()), int(raster.max()),
    )
    return raster, float(lat_min), float(lat_max), float(lon_min), float(lon_max)


def save_regional_dem_npz(
    path: Path,
    elev_m: np.ndarray,
    lat_min: float,
    lat_max: float,
    lon_min: float,
    lon_max: float,
    step_deg: float,
) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp.npz")
    np.savez_compressed(
        tmp,
        elev_m=np.asarray(elev_m, dtype=np.int16),
        lat_min=np.array(lat_min, dtype=np.float64),
        lat_max=np.array(lat_max, dtype=np.float64),
        lon_min=np.array(lon_min, dtype=np.float64),
        lon_max=np.array(lon_max, dtype=np.float64),
        step_deg=np.array(step_deg, dtype=np.float64),
    )
    os.replace(tmp, path)
    logger.info("Saved regional DEM -> %s (%.2f MB)", path, path.stat().st_size / 1e6)
    return path


def main() -> None:
    p = argparse.ArgumentParser(description="Build regional 2 km DEM raster covering Thailand + upwind neighbors.")
    p.add_argument("--out", type=Path, default=GEO_DIR / "regional_dem_2km.npz")
    p.add_argument("--sync-out", type=Path, default=None, help="Optional second output path (e.g. inference assets/).")
    p.add_argument("--step-deg", type=float, default=0.02, help="Grid step in degrees (default 0.02 ~= 2.2 km).")
    p.add_argument("--workers", type=int, default=12)
    args = p.parse_args()

    elev, lat_min, lat_max, lon_min, lon_max = build_regional_dem(
        step_deg=args.step_deg,
        workers=args.workers,
    )
    save_regional_dem_npz(args.out, elev, lat_min, lat_max, lon_min, lon_max, args.step_deg)
    if args.sync_out is not None:
        save_regional_dem_npz(args.sync_out, elev, lat_min, lat_max, lon_min, lon_max, args.step_deg)


if __name__ == "__main__":
    main()
