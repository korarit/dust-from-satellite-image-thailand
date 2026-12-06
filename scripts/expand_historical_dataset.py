"""
5-Phase Resumable Historical Dataset Expansion Pipeline (2020-2023 + Unified ECMWF IFS 2020-2026)
Thailand Dust Nowcast (PM2.5 / PM10 Multi-Resolution Satellite Pipeline)

Expands historical training coverage from 2024-2026 back to 2020-2026 to span a full
ENSO climate cycle (La Nina 2020-2022 -> El Nino 2023-2024 -> Neutral/La Nina 2025-2026)
while maintaining strict physical consistency and zero data leakage.

Design Guarantees:
1. Year/Month-Partitioned Storage + Atomic Writes (.tmp.parquet -> os.replace):
   Safe to stop (Ctrl+C / Colab disconnect) and resume at any phase or month.
2. Unified Weather Source (W3 - Open-Meteo ECMWF IFS 9 km):
   Replaces HII (which lacks 2020-2023 history) with gap-free ECMWF IFS across ALL years
   2020-2026 so historical and 2024-2026 data share one identical meteorological distribution.
3. All Ground-Truth Providers Preserved:
   Fetches every available Thailand OpenAQ station (Air4Thai, AirGradient, etc.) while
   preserving the `provider` column for downstream provider-isolated benchmarks.
4. Full Nationwide Himawari-8/9 (Segments [3, 4, 5], 5 Core IR Bands, 12 Spatial Textures):
   Automatically switches Himawari-8 (< 2022-12-13 05:00 UTC) -> Himawari-9 (>= 2022-12-13),
   extracts all 12 genuine 3x3 and 7x7 spatial texture features directly from Satpy Scene,
   deletes raw .DAT files immediately, and checkpoints every N timestamps inside each month.
5. Non-Destructive & Anti-Leakage Assembly (Phase 5):
   NEVER overwrites the existing 2024-2026 `unified_pm25_matrix.parquet`. Outputs clean
   per-year matrices (`matrix_pm25_2020..2023.parquet`), the merged `unified_pm25_matrix_2020_2026.parquet`,
   fits `PhysicsFallbackImputer` strictly on `< split_date` (default 2026-01-01), and emits
   an H08-vs-H09 continuity + coverage audit report.

Usage Examples:
    # Check current progress across all 5 phases (offline, no network):
    python scripts/expand_historical_dataset.py --phase status --dir-data /content/drive/MyDrive/dust_project/data

    # Phase 1: Download monthly Ground Truth (2020-2023, all providers):
    python scripts/expand_historical_dataset.py --phase 1 --years 2020,2021,2022,2023

    # Phase 2: Extract monthly Himawari-8/9 IR + 12 textures (one year at a time recommended):
    python scripts/expand_historical_dataset.py --phase 2 --years 2020 --segments 3,4,5 --cadence-hours 3

    # Phase 3: Download unified Open-Meteo ECMWF IFS weather across ALL 2020-2026:
    python scripts/expand_historical_dataset.py --phase 3 --weather-years 2020,2021,2022,2023,2024,2025,2026

    # Phase 4: Build raw unimputed monthly feature matrices (2020-2023):
    python scripts/expand_historical_dataset.py --phase 4 --years 2020,2021,2022,2023

    # Phase 5: Assemble per-year + unified 2020-2026 matrix (train-only imputer + audit):
    python scripts/expand_historical_dataset.py --phase 5 --split-date 2026-01-01
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# ==============================================================================
# EARLY --dir-data INTERCEPT (must run before importing src.config.paths)
# ==============================================================================
for _idx, _arg in enumerate(sys.argv):
    if _arg == "--dir-data" and _idx + 1 < len(sys.argv):
        os.environ["DUST_DATA_DIR"] = str(Path(sys.argv[_idx + 1]).resolve())
        break
    elif _arg.startswith("--dir-data="):
        os.environ["DUST_DATA_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())
        break

import argparse
import calendar
from collections import deque
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import closing
from datetime import datetime, timezone
import gc
import hashlib
import json
import logging
import shutil
import time
from typing import Any, Dict, Iterator, List, Optional, Sequence, Set, Tuple

import numpy as np
import pandas as pd
import pyproj
from scipy.spatial import cKDTree

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config.paths import (  # noqa: E402
    DATA_DIR,
    FEATURES_DIR,
    GEO_DIR,
    HIMAWARI_CACHE_DIR,
    METADATA_DIR,
    TARGET_DIR,
)
from src.data.himawari_ir_loader import (  # noqa: E402
    HimawariIRLoader,
    get_himawari_bucket_and_sat,
)
from src.data.openaq_loader import OpenAQLoader  # noqa: E402
from src.data.openmeteo_ecmwf_loader import (  # noqa: E402
    BONUS_WEATHER_COLUMNS,
    OpenMeteoECMWFLoader,
    OpenMeteoRateLimitError,
    atomic_write_parquet,
)
from src.features.feature_matrix_builder import (  # noqa: E402
    ALL_FEATURE_COLUMNS,
    FULL_ECMWF_COLUMNS,
    FULL_MULTIMODAL_COLUMNS,
    NO_WEATHER_FEATURE_COLUMNS,
    SAT_BTD_COLUMNS,
    SAT_BT_COLUMNS,
    SAT_TEXTURE_COLUMNS,
    WEATHER_FEATURE_COLUMNS,
    WEATHER_HUMIDITY_COLUMNS,
    WEATHER_PRESSURE_COLUMNS,
    PhysicsFallbackImputer,
    attach_ecmwf_derived_features,
)
from src.features.grid_engine import (  # noqa: E402
    compute_cyclical_time_features,
    compute_solar_angles_vectorized,
)
from src.features.satellite_tabularizer import (  # noqa: E402
    CORE_5_IR_BANDS,
    apply_solar_correction_to_btd13_07,
)

logger = logging.getLogger("expand_historical_dataset")

DEFAULT_HISTORICAL_YEARS = [2020, 2021, 2022, 2023]
DEFAULT_WEATHER_YEARS = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
DEFAULT_SEGMENTS = [3, 4, 5]
HIMAWARI_9_SWITCHOVER_UTC = pd.Timestamp("2022-12-13 05:00:00")


# ==============================================================================
# PARSING & MANIFEST UTILITIES
# ==============================================================================

def parse_int_list(spec: str) -> List[int]:
    """Parses comma/range integer specs like '2020,2021,2022,2023' or '1-12' or '1-3,11-12'."""
    values: List[int] = []
    for token in str(spec).split(","):
        token = token.strip()
        if not token:
            continue
        if "-" in token:
            parts = token.split("-", 1)
            start_v, end_v = int(parts[0].strip()), int(parts[1].strip())
            if end_v < start_v:
                raise ValueError(f"Invalid range '{token}': end < start")
            values.extend(range(start_v, end_v + 1))
        else:
            values.append(int(token))
    # Preserve order, deduplicate
    seen = set()
    ordered = []
    for v in values:
        if v not in seen:
            seen.add(v)
            ordered.append(v)
    return ordered


def normalize_utc_naive(series: pd.Series) -> pd.Series:
    """Converts any timestamp series cleanly to timezone-naive UTC datetime64[ns]."""
    ts = pd.to_datetime(series, utc=True, errors="coerce")
    return ts.dt.tz_convert(None)


def month_key(year: int, month: int) -> str:
    return f"{int(year):04d}-{int(month):02d}"


def month_bounds_utc(year: int, month: int) -> Tuple[pd.Timestamp, pd.Timestamp]:
    last_day = calendar.monthrange(int(year), int(month))[1]
    start = pd.Timestamp(year=int(year), month=int(month), day=1, hour=0, minute=0, second=0, tz="UTC")
    end = pd.Timestamp(year=int(year), month=int(month), day=last_day, hour=23, minute=59, second=59, tz="UTC")
    return start, end


class ExpansionManifest:
    """Crash-safe JSON manifest tracking per-phase, per-month expansion status."""

    def __init__(self, manifest_path: Path, pollutant: str = "pm25"):
        self.path = Path(manifest_path)
        self.pollutant = pollutant.lower()
        self.data: Dict[str, Any] = self._load()

    def _load(self) -> Dict[str, Any]:
        if self.path.exists() and self.path.stat().st_size > 0:
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                if isinstance(loaded, dict):
                    return loaded
            except Exception as exc:
                logger.warning("Failed reading manifest %s (%s); starting fresh manifest.", self.path, exc)
        return {
            "pollutant": self.pollutant,
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "phases": {
                "phase1_gt": {},
                "phase2_sat": {},
                "phase3_weather": {},
                "phase4_features": {},
                "phase5_assembled": {},
            },
        }

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.data["updated_utc"] = datetime.now(timezone.utc).isoformat()
        tmp_path = self.path.with_name(self.path.name + ".tmp")
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, sort_keys=True, default=str)
        os.replace(tmp_path, self.path)

    def record(
        self,
        phase_key: str,
        item_key: str,
        status: str,
        file_path: Optional[Path] = None,
        rows: int = 0,
        stations: int = 0,
        extra: Optional[Dict[str, Any]] = None,
    ) -> None:
        phases = self.data.setdefault("phases", {})
        bucket = phases.setdefault(phase_key, {})
        entry: Dict[str, Any] = {
            "status": status,
            "rows": int(rows),
            "stations": int(stations),
            "updated_utc": datetime.now(timezone.utc).isoformat(),
        }
        if file_path is not None:
            entry["file"] = str(file_path)
            if Path(file_path).exists():
                entry["size_bytes"] = int(Path(file_path).stat().st_size)
        if extra:
            entry.update(extra)
        bucket[item_key] = entry
        self.save()


class UnavailableRegistry:
    """
    Persistent, crash-safe registry of items confirmed unavailable on upstream servers
    (e.g., JMA Himawari maintenance outages or OpenAQ months with zero records) vs.
    transient network errors that SHOULD be retried on the next auto-resume run.

    Prevents wasting time re-attempting permanently missing items while guaranteeing
    transient errors are automatically retried.
    """

    def __init__(self, json_path: Path, report_md_path: Optional[Path] = None, pollutant: str = "pm25"):
        self.path = Path(json_path)
        self.report_md_path = Path(report_md_path) if report_md_path else self.path.with_name(f"unavailable_report_{pollutant.lower()}.md")
        self.pollutant = pollutant.lower()
        self.data: Dict[str, Any] = self._load()

    def _load(self) -> Dict[str, Any]:
        if self.path.exists() and self.path.stat().st_size > 0:
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                if isinstance(loaded, dict):
                    loaded.setdefault("months", {"phase1_gt": {}, "phase2_sat": {}, "phase3_weather": {}})
                    loaded.setdefault("sat_missing_timestamps", {})
                    loaded.setdefault("sat_transient_errors", {})
                    return loaded
            except Exception as exc:
                logger.warning("Failed reading unavailable registry %s (%s); starting fresh.", self.path, exc)
        return {
            "pollutant": self.pollutant,
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "months": {
                "phase1_gt": {},
                "phase2_sat": {},
                "phase3_weather": {},
            },
            "sat_missing_timestamps": {},
            "sat_transient_errors": {},
        }

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.data["updated_utc"] = datetime.now(timezone.utc).isoformat()
        tmp_path = self.path.with_name(self.path.name + ".tmp")
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, sort_keys=True, default=str)
        os.replace(tmp_path, self.path)
        self.write_markdown_report(self.report_md_path)

    def is_month_unavailable(self, phase_key: str, mk: str) -> bool:
        return mk in self.data.get("months", {}).get(phase_key, {})

    def mark_month_unavailable(
        self,
        phase_key: str,
        mk: str,
        reason: str,
        extra: Optional[Dict[str, Any]] = None,
    ) -> None:
        bucket = self.data.setdefault("months", {}).setdefault(phase_key, {})
        entry: Dict[str, Any] = {
            "reason": reason,
            "checked_utc": datetime.now(timezone.utc).isoformat(),
        }
        if extra:
            entry.update(extra)
        bucket[mk] = entry
        self.save()

    def clear_month_unavailable(self, phase_key: str, mk: str) -> None:
        bucket = self.data.get("months", {}).get(phase_key, {})
        if mk in bucket:
            del bucket[mk]
            self.save()

    @staticmethod
    def _ts_key(ts: Any) -> str:
        return pd.Timestamp(ts).strftime("%Y-%m-%dT%H:%M:%S")

    def get_sat_missing_timestamps(self, mk: str) -> Set[pd.Timestamp]:
        raw = self.data.get("sat_missing_timestamps", {}).get(mk, {})
        out: Set[pd.Timestamp] = set()
        for k in raw.keys():
            try:
                out.add(pd.Timestamp(k))
            except Exception:
                continue
        return out

    def mark_sat_timestamp_missing(self, mk: str, ts: Any, sat_code: str, reason: str = "no_s3_scene_files") -> None:
        tk = self._ts_key(ts)
        bucket = self.data.setdefault("sat_missing_timestamps", {}).setdefault(mk, {})
        bucket[tk] = {
            "sat": str(sat_code),
            "reason": reason,
            "checked_utc": datetime.now(timezone.utc).isoformat(),
        }
        # Remove from transient errors if it was previously there
        trans = self.data.get("sat_transient_errors", {}).get(mk, {})
        if tk in trans:
            del trans[tk]
            if not trans:
                self.data["sat_transient_errors"].pop(mk, None)
        self.save()

    def record_sat_transient_error(self, mk: str, ts: Any, error: str) -> None:
        tk = self._ts_key(ts)
        bucket = self.data.setdefault("sat_transient_errors", {}).setdefault(mk, {})
        prev_attempts = int(bucket.get(tk, {}).get("attempts", 0))
        bucket[tk] = {
            "error": str(error)[:300],
            "attempts": prev_attempts + 1,
            "last_utc": datetime.now(timezone.utc).isoformat(),
        }
        self.save()

    def clear_sat_timestamp(self, mk: str, ts: Any) -> None:
        tk = self._ts_key(ts)
        changed = False
        for key in ("sat_missing_timestamps", "sat_transient_errors"):
            bucket = self.data.get(key, {}).get(mk, {})
            if tk in bucket:
                del bucket[tk]
                if not bucket:
                    self.data[key].pop(mk, None)
                changed = True
        if changed:
            self.save()

    def summary_counts(self) -> Dict[str, int]:
        months = self.data.get("months", {})
        sat_miss = sum(len(v) for v in self.data.get("sat_missing_timestamps", {}).values())
        sat_err = sum(len(v) for v in self.data.get("sat_transient_errors", {}).values())
        return {
            "phase1_gt_empty_months": len(months.get("phase1_gt", {})),
            "phase2_sat_empty_months": len(months.get("phase2_sat", {})),
            "phase3_weather_empty_months": len(months.get("phase3_weather", {})),
            "phase2_sat_missing_timestamps": sat_miss,
            "phase2_sat_transient_errors_pending_retry": sat_err,
        }

    def write_markdown_report(self, md_path: Path) -> None:
        counts = self.summary_counts()
        lines = [
            f"# Confirmed Unavailable & Pending-Retry Registry ({self.pollutant.upper()})",
            "",
            "> Items listed under **Confirmed Unavailable** were verified absent on upstream servers "
            "(OpenAQ S3 / Himawari S3 / Open-Meteo) and are **automatically skipped** on resume. "
            "Pass `--retry-unavailable` to re-check them. **Transient Errors** are retried automatically.",
            "",
            "## Summary",
            f"- Phase 1 (Ground Truth) confirmed-empty months: `{counts['phase1_gt_empty_months']}`",
            f"- Phase 2 (Himawari) confirmed-empty months: `{counts['phase2_sat_empty_months']}`",
            f"- Phase 2 (Himawari) confirmed-missing 3h timestamps: `{counts['phase2_sat_missing_timestamps']}`",
            f"- Phase 2 (Himawari) transient errors (will auto-retry): `{counts['phase2_sat_transient_errors_pending_retry']}`",
            f"- Phase 3 (ECMWF Weather) confirmed-empty months: `{counts['phase3_weather_empty_months']}`",
            "",
        ]
        for pkey, title in (
            ("phase1_gt", "Phase 1 Confirmed-Empty Months"),
            ("phase2_sat", "Phase 2 Confirmed-Empty Months"),
            ("phase3_weather", "Phase 3 Confirmed-Empty Months"),
        ):
            items = self.data.get("months", {}).get(pkey, {})
            if items:
                lines.append(f"## {title}")
                for mk_k, info in sorted(items.items()):
                    lines.append(f"- `{mk_k}`: {info.get('reason', 'empty')} (checked `{info.get('checked_utc', '')}`)")
                lines.append("")

        sat_miss = self.data.get("sat_missing_timestamps", {})
        if sat_miss:
            lines.append("## Phase 2 Confirmed-Missing Satellite Timestamps (Auto-Skipped)")
            for mk_k, ts_dict in sorted(sat_miss.items()):
                ts_list = ", ".join(sorted(ts_dict.keys())[:10])
                more = f" ... (+{len(ts_dict) - 10} more)" if len(ts_dict) > 10 else ""
                lines.append(f"- `{mk_k}` ({len(ts_dict)} missing): {ts_list}{more}")
            lines.append("")

        sat_err = self.data.get("sat_transient_errors", {})
        if sat_err:
            lines.append("## Phase 2 Transient Errors (Will Auto-Retry on Next Run)")
            for mk_k, ts_dict in sorted(sat_err.items()):
                for tk, info in sorted(ts_dict.items()):
                    lines.append(f"- `{mk_k}` `{tk}` (attempts={info.get('attempts', 1)}): {info.get('error', '')}")
            lines.append("")

        md_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_md = md_path.with_name(md_path.name + ".tmp")
        tmp_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
        os.replace(tmp_md, md_path)


def _sha256_file(path: Path, chunk_bytes: int = 4 * 1024 * 1024) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            blk = f.read(chunk_bytes)
            if not blk:
                break
            h.update(blk)
    return h.hexdigest()


def backup_existing_matrix(
    existing_matrix_path: Path,
    backup_dir: Path,
    pollutant: str = "pm25",
) -> Optional[Path]:
    """
    Creates a verified SHA-256 backup copy of the existing unified matrix before any
    merge or promotion. Deduplicates identical backups via SHA-256 so repeated runs
    never duplicate multi-hundred-MB files on Google Drive.
    """
    src = Path(existing_matrix_path)
    if not src.exists() or src.stat().st_size == 0:
        logger.info("[Backup] No existing matrix found at %s; nothing to back up.", src)
        return None

    pol = pollutant.lower()
    backup_dir = Path(backup_dir)
    backup_dir.mkdir(parents=True, exist_ok=True)

    src_size = int(src.stat().st_size)
    src_sha = _sha256_file(src)

    # Check if an identical verified backup already exists
    for meta_file in sorted(backup_dir.glob(f"unified_{pol}_matrix_backup_*.meta.json"), reverse=True):
        try:
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
            cand = Path(meta.get("backup_path", ""))
            if (
                meta.get("sha256") == src_sha
                and cand.exists()
                and int(cand.stat().st_size) == src_size
            ):
                logger.info("[Backup] Verified identical backup already exists: %s (sha256=%s...)", cand.name, src_sha[:12])
                return cand
        except Exception:
            continue

    ts_tag = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    dst = backup_dir / f"unified_{pol}_matrix_backup_{ts_tag}.parquet"
    tmp_dst = backup_dir / f".{dst.name}.tmp.{os.getpid()}"
    try:
        shutil.copy2(src, tmp_dst)
        dst_size = int(tmp_dst.stat().st_size)
        dst_sha = _sha256_file(tmp_dst)
        if dst_size != src_size or dst_sha != src_sha:
            raise RuntimeError(
                f"Backup verification failed for {src}: size {dst_size}!={src_size} or sha mismatch"
            )
        os.replace(tmp_dst, dst)
    finally:
        if tmp_dst.exists():
            try:
                tmp_dst.unlink()
            except OSError:
                pass

    meta_payload = {
        "pollutant": pol,
        "source_path": str(src),
        "backup_path": str(dst),
        "size_bytes": src_size,
        "sha256": src_sha,
        "created_utc": datetime.now(timezone.utc).isoformat(),
    }
    meta_path = dst.with_suffix(".meta.json")
    tmp_meta = meta_path.with_name(meta_path.name + ".tmp")
    tmp_meta.write_text(json.dumps(meta_payload, indent=2), encoding="utf-8")
    os.replace(tmp_meta, meta_path)
    logger.info(
        "[Backup] Verified backup saved -> %s (%.2f MB, sha256=%s...)",
        dst, src_size / (1024 * 1024), src_sha[:12],
    )
    return dst


def promote_unified_matrix(
    assembled_path: Path,
    active_target_path: Path,
    backup_dir: Path,
    pollutant: str = "pm25",
) -> Dict[str, Any]:
    """
    Safely promotes the newly assembled 2020-2026 unified matrix into the active
    `features/unified_<pol>_matrix.parquet` path used by all existing training scripts.
    ALWAYS creates & verifies a SHA-256 backup of the previous active file first.
    """
    src = Path(assembled_path)
    dst = Path(active_target_path)
    if not src.exists() or src.stat().st_size == 0:
        raise FileNotFoundError(f"Assembled unified matrix missing or empty: {src}")

    backup_path = backup_existing_matrix(dst, backup_dir=backup_dir, pollutant=pollutant)
    if dst.exists() and backup_path is None:
        raise RuntimeError(f"Refusing to promote over {dst}: backup could not be verified.")

    dst.parent.mkdir(parents=True, exist_ok=True)
    src_size = int(src.stat().st_size)
    src_sha = _sha256_file(src)
    tmp_dst = dst.with_name(f".{dst.name}.promote.{os.getpid()}")
    try:
        shutil.copy2(src, tmp_dst)
        if int(tmp_dst.stat().st_size) != src_size or _sha256_file(tmp_dst) != src_sha:
            raise RuntimeError(f"Promote copy verification failed for {dst}")
        os.replace(tmp_dst, dst)
    finally:
        if tmp_dst.exists():
            try:
                tmp_dst.unlink()
            except OSError:
                pass

    logger.info(
        "[Promote] Active training matrix updated -> %s (%.2f MB) | backup=%s",
        dst, src_size / (1024 * 1024), backup_path,
    )
    return {
        "promoted": True,
        "active_path": str(dst),
        "source_assembled": str(src),
        "backup_path": str(backup_path) if backup_path else None,
        "size_bytes": src_size,
        "sha256": src_sha,
    }


def rollback_active_matrix(
    active_target_path: Path,
    backup_dir: Path,
    pollutant: str = "pm25",
) -> Path:
    """Restores the latest verified backup back to `features/unified_<pol>_matrix.parquet`."""
    pol = pollutant.lower()
    backup_dir = Path(backup_dir)
    dst = Path(active_target_path)
    backups = sorted(backup_dir.glob(f"unified_{pol}_matrix_backup_*.parquet"), reverse=True)
    if not backups:
        raise FileNotFoundError(f"No backups found in {backup_dir} for pollutant={pol}")

    latest = backups[0]
    meta_path = latest.with_suffix(".meta.json")
    expected_sha = None
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        expected_sha = meta.get("sha256")
        if expected_sha and _sha256_file(latest) != expected_sha:
            raise RuntimeError(f"Backup integrity check failed (SHA-256 mismatch) for {latest}")

    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_dst = dst.with_name(f".{dst.name}.rollback.{os.getpid()}")
    try:
        shutil.copy2(latest, tmp_dst)
        if int(tmp_dst.stat().st_size) != int(latest.stat().st_size):
            raise RuntimeError(f"Rollback size mismatch restoring {latest} -> {dst}")
        os.replace(tmp_dst, dst)
    finally:
        if tmp_dst.exists():
            try:
                tmp_dst.unlink()
            except OSError:
                pass

    logger.info("[Rollback] Restored %s -> %s", latest.name, dst)
    return latest


def get_phase_paths(expansion_dir: Path, pollutant: str) -> Dict[str, Path]:
    pol = pollutant.lower()
    return {
        "root": expansion_dir,
        "manifest": expansion_dir / f"manifest_{pol}.json",
        "unavailable": expansion_dir / f"unavailable_{pol}.json",
        "unavailable_md": expansion_dir / f"unavailable_report_{pol}.md",
        "gt": expansion_dir / "01_ground_truth",
        "sat": expansion_dir / "02_satellite_ir",
        "weather": expansion_dir / "03_weather_ecmwf",
        "features": expansion_dir / "04_monthly_features",
        "assembled": expansion_dir / "05_assembled",
    }


def gt_month_path(paths: Dict[str, Path], pol: str, year: int, month: int) -> Path:
    return paths["gt"] / f"{year:04d}" / f"gt_{pol}_{year:04d}-{month:02d}.parquet"


def sat_month_path(paths: Dict[str, Path], year: int, month: int) -> Path:
    return paths["sat"] / f"{year:04d}" / f"sat_ir_{year:04d}-{month:02d}.parquet"


def weather_month_path(paths: Dict[str, Path], year: int, month: int) -> Path:
    return paths["weather"] / f"{year:04d}" / f"weather_ecmwf_{year:04d}-{month:02d}.parquet"


def features_month_path(paths: Dict[str, Path], pol: str, year: int, month: int) -> Path:
    return paths["features"] / f"{year:04d}" / f"features_{pol}_{year:04d}-{month:02d}.parquet"


# ==============================================================================
# PHASE 1: MONTHLY GROUND TRUTH DOWNLOAD (ALL PROVIDERS)
# ==============================================================================

def _fetch_single_station_month(
    loader: OpenAQLoader,
    loc_id: int,
    start_ts: pd.Timestamp,
    end_ts: pd.Timestamp,
    pollutant: str,
    s3_only: bool,
    s3_workers: int,
) -> pd.DataFrame:
    """Fetches one station's observations for a single month (S3 direct + optional API gap backfill)."""
    if s3_only:
        s3_keys = loader.discover_s3_station_keys(loc_id, start_ts, end_ts)
        if not s3_keys:
            return pd.DataFrame()
        df_s3, _ = loader.fetch_station_s3_bulk(
            loc_id, s3_keys, pollutant=pollutant, max_workers=s3_workers
        )
        if df_s3.empty:
            return pd.DataFrame()
        return loader.clean_and_qa_dataset(df_s3, pollutant=pollutant)

    return loader.fetch_station_hybrid(
        loc_id, start_ts, end_ts, pollutant=pollutant, s3_workers=s3_workers
    )


def run_phase1_ground_truth(
    paths: Dict[str, Path],
    manifest: ExpansionManifest,
    years: Sequence[int],
    months: Sequence[int],
    pollutant: str = "pm25",
    provider: str = "all",
    region: str = "all",
    max_workers: int = 6,
    s3_workers: int = 4,
    s3_only: bool = False,
    resume: bool = True,
    dry_run: bool = False,
    unavailable: Optional[UnavailableRegistry] = None,
    retry_unavailable: bool = False,
) -> None:
    """
    Phase 1: Downloads monthly OpenAQ ground-truth observations across all available
    Thailand monitoring providers and writes atomic monthly Parquets.
    """
    pol = pollutant.lower()
    tgt_col = f"observed_{pol}"
    loader = OpenAQLoader(target_dir=TARGET_DIR, metadata_dir=METADATA_DIR)

    prov_arg = None if (not provider or provider.lower() == "all") else provider
    stations_df = loader.get_thailand_stations(region=region, provider=prov_arg)
    if stations_df.empty:
        raise RuntimeError(f"No OpenAQ stations found for region={region}, provider={provider}")

    loc_ids = stations_df["location_id"].dropna().astype(int).unique().tolist()
    prov_map = (
        dict(zip(stations_df["station_code"].astype(str), stations_df["provider"].astype(str)))
        if "provider" in stations_df.columns
        else {}
    )
    name_map = (
        dict(zip(stations_df["station_code"].astype(str), stations_df["station_name"].astype(str)))
        if "station_name" in stations_df.columns
        else {}
    )
    coord_map_lat = (
        dict(zip(stations_df["station_code"].astype(str), pd.to_numeric(stations_df["latitude"], errors="coerce")))
        if "latitude" in stations_df.columns
        else {}
    )
    coord_map_lon = (
        dict(zip(stations_df["station_code"].astype(str), pd.to_numeric(stations_df["longitude"], errors="coerce")))
        if "longitude" in stations_df.columns
        else {}
    )

    logger.info(
        "=== PHASE 1: Ground Truth (%s) | years=%s | months=%s | stations=%d | provider=%s | s3_only=%s ===",
        pol.upper(), list(years), list(months), len(loc_ids), provider, s3_only,
    )

    for year in years:
        for month in months:
            mk = month_key(year, month)
            out_path = gt_month_path(paths, pol, year, month)
            if resume and out_path.exists() and out_path.stat().st_size > 0:
                try:
                    existing_df = pd.read_parquet(out_path, columns=["station_code"])
                    logger.info("[Phase 1 | %s] Resume skip: %s (%d rows)", mk, out_path.name, len(existing_df))
                    manifest.record(
                        "phase1_gt", mk, "completed", out_path,
                        rows=len(existing_df), stations=int(existing_df["station_code"].nunique()),
                    )
                    if unavailable is not None:
                        unavailable.clear_month_unavailable("phase1_gt", mk)
                    del existing_df
                    continue
                except Exception as exc:
                    logger.warning("[Phase 1 | %s] Existing parquet unreadable (%s); re-downloading.", mk, exc)

            if (
                resume
                and not retry_unavailable
                and unavailable is not None
                and unavailable.is_month_unavailable("phase1_gt", mk)
            ):
                logger.info("[Phase 1 | %s] Skip known-unavailable (confirmed empty on OpenAQ; use --retry-unavailable to recheck).", mk)
                continue

            if dry_run:
                logger.info("[Phase 1 | %s] DRY RUN -> would write %s", mk, out_path)
                continue

            start_ts, end_ts = month_bounds_utc(year, month)
            start_naive = start_ts.tz_convert(None)
            end_naive = end_ts.tz_convert(None)
            logger.info("[Phase 1 | %s] Downloading %d stations (%s .. %s)...", mk, len(loc_ids), start_ts.date(), end_ts.date())

            dfs: List[pd.DataFrame] = []
            with ThreadPoolExecutor(max_workers=max(1, int(max_workers))) as ex:
                futs = {
                    ex.submit(
                        _fetch_single_station_month,
                        loader,
                        loc_id,
                        start_ts,
                        end_ts,
                        pol,
                        s3_only,
                        s3_workers,
                    ): loc_id
                    for loc_id in loc_ids
                }
                done_cnt = 0
                for fut in as_completed(futs):
                    done_cnt += 1
                    loc_id = futs[fut]
                    try:
                        df_loc = fut.result()
                        if df_loc is not None and not df_loc.empty:
                            dfs.append(df_loc)
                    except Exception as exc:
                        logger.debug("[Phase 1 | %s] Station %d failed: %s", mk, loc_id, exc)
                    if done_cnt % 100 == 0 or done_cnt == len(loc_ids):
                        logger.info(
                            "  [Phase 1 | %s] Progress %d/%d stations (%d with data)",
                            mk, done_cnt, len(loc_ids), len(dfs),
                        )

            if not dfs:
                logger.warning("[Phase 1 | %s] 0 observations found across %d stations -> recorded in unavailable registry.", mk, len(loc_ids))
                manifest.record("phase1_gt", mk, "empty", out_path, rows=0, stations=0)
                if unavailable is not None:
                    unavailable.mark_month_unavailable(
                        "phase1_gt", mk, reason="no_openaq_records",
                        extra={"stations_checked": len(loc_ids), "s3_only": s3_only},
                    )
                continue

            month_df = pd.concat(dfs, ignore_index=True)
            del dfs

            # Normalize timestamp and strictly bound to target month
            month_df["timestamp_utc"] = normalize_utc_naive(month_df["timestamp_utc"])
            month_df = month_df[
                month_df["timestamp_utc"].notna()
                & (month_df["timestamp_utc"] >= start_naive)
                & (month_df["timestamp_utc"] <= end_naive)
            ].copy()

            if month_df.empty:
                logger.warning("[Phase 1 | %s] 0 observations remained after month boundary filter -> recorded in unavailable registry.", mk)
                manifest.record("phase1_gt", mk, "empty", out_path, rows=0, stations=0)
                if unavailable is not None:
                    unavailable.mark_month_unavailable(
                        "phase1_gt", mk, reason="no_records_within_month_bounds",
                        extra={"stations_checked": len(loc_ids), "s3_only": s3_only},
                    )
                del month_df
                gc.collect()
                continue

            # Ensure station_code, provider, coordinates are consistently populated
            month_df["station_code"] = month_df["station_code"].astype(str)
            if "provider" not in month_df.columns:
                month_df["provider"] = month_df["station_code"].map(prov_map).fillna("Unknown")
            else:
                month_df["provider"] = month_df["provider"].fillna(month_df["station_code"].map(prov_map)).fillna("Unknown")

            if "station_name" not in month_df.columns:
                month_df["station_name"] = month_df["station_code"].map(name_map).fillna(month_df["station_code"])
            if "latitude" not in month_df.columns:
                month_df["latitude"] = month_df["station_code"].map(coord_map_lat)
            else:
                month_df["latitude"] = pd.to_numeric(month_df["latitude"], errors="coerce").fillna(
                    month_df["station_code"].map(coord_map_lat)
                )
            if "longitude" not in month_df.columns:
                month_df["longitude"] = month_df["station_code"].map(coord_map_lon)
            else:
                month_df["longitude"] = pd.to_numeric(month_df["longitude"], errors="coerce").fillna(
                    month_df["station_code"].map(coord_map_lon)
                )

            month_df = loader.clean_and_qa_dataset(month_df, pollutant=pol)
            month_df = (
                month_df.drop_duplicates(subset=["station_code", "timestamp_utc"])
                .sort_values(["station_code", "timestamp_utc"])
                .reset_index(drop=True)
            )
            month_df[tgt_col] = pd.to_numeric(month_df[tgt_col], errors="coerce").astype(np.float32)

            atomic_write_parquet(month_df, out_path)
            prov_counts = month_df.groupby("provider")["station_code"].nunique().to_dict()
            logger.info(
                "[Phase 1 | %s] Saved %s | rows=%d | stations=%d | providers=%s",
                mk, out_path.name, len(month_df), month_df["station_code"].nunique(), prov_counts,
            )
            manifest.record(
                "phase1_gt", mk, "completed", out_path,
                rows=len(month_df),
                stations=int(month_df["station_code"].nunique()),
                extra={"providers": {str(k): int(v) for k, v in prov_counts.items()}},
            )
            del month_df
            gc.collect()


# ==============================================================================
# PHASE 2: MONTHLY HIMAWARI-8/9 IR + 12 SPATIAL TEXTURES EXTRACTION
# ==============================================================================

def build_target_3h_timestamps(
    gt_df: pd.DataFrame,
    year: int,
    month: int,
    cadence_hours: int = 3,
    full_month_grid: bool = False,
) -> List[pd.Timestamp]:
    """
    Constructs sorted tz-naive UTC timestamps on the fixed `cadence_hours` grid
    (00:00, 03:00, ..., 21:00 UTC) for the given month.
    If `full_month_grid=False`, restricts to dates that have at least one ground-truth row.
    """
    start_ts, end_ts = month_bounds_utc(year, month)
    all_slots = pd.date_range(
        start=start_ts.tz_convert(None),
        end=end_ts.tz_convert(None),
        freq=f"{int(cadence_hours)}h",
    )
    if full_month_grid or gt_df.empty:
        return list(all_slots)

    gt_hours = normalize_utc_naive(gt_df["timestamp_utc"]).dropna().dt.floor("h")
    # Snap to exact cadence slots that appear in GT (or within +/-0h of cadence slot)
    cadence_hits = set(gt_hours[gt_hours.dt.hour % int(cadence_hours) == 0].unique())
    if not cadence_hits:
        # Fallback: active calendar dates
        active_dates = set(gt_hours.dt.date.unique())
        return [ts for ts in all_slots if ts.date() in active_dates]
    return sorted([pd.Timestamp(ts) for ts in all_slots if ts in cadence_hits])


def _cleanup_snapshot_files(files_by_band: Optional[Dict[str, List[Path]]]) -> None:
    """Safely unlinks raw .DAT files from a prefetched snapshot dict."""
    if not files_by_band:
        return
    for file_list in files_by_band.values():
        for p in file_list:
            try:
                Path(p).unlink(missing_ok=True)
            except OSError:
                pass


def iter_prefetched_snapshots(
    ir_loader: HimawariIRLoader,
    timestamps: Sequence[pd.Timestamp],
    bands: Sequence[str],
    segments: Sequence[int],
    prefetch_depth: int = 2,
) -> Iterator[Tuple[pd.Timestamp, pd.Timestamp, str, Optional[Dict[str, List[Path]]], Optional[Exception]]]:
    """
    Asynchronously prefetches raw Himawari .DAT.bz2 segments for the next `prefetch_depth`
    timestamps in background threads while the main thread runs Satpy calibration &
    12-texture extraction on the current timestamp.

    Yields `(ts, ts_utc, sat_code, prefetched_files_or_none, fetch_exception_or_none)`.
    Guarantees zero leftover .DAT files on disk if interrupted (Ctrl+C / exception).
    """
    bands_list = list(bands)
    seg_list = [int(s) for s in segments]

    def _to_utc_and_sat(ts: pd.Timestamp) -> Tuple[pd.Timestamp, str]:
        ts_utc = pd.Timestamp(ts)
        ts_utc = ts_utc.tz_localize("UTC") if ts_utc.tzinfo is None else ts_utc.tz_convert("UTC")
        _, sat_code = get_himawari_bucket_and_sat(ts_utc)
        return ts_utc, sat_code

    depth = max(0, int(prefetch_depth))
    if depth == 0 or len(timestamps) <= 1:
        for ts in timestamps:
            ts_utc, sat_code = _to_utc_and_sat(ts)
            yield ts, ts_utc, sat_code, None, None
        return

    executor = ThreadPoolExecutor(max_workers=depth, thread_name_prefix="himawari_prefetch")
    queue: deque = deque()
    next_i = 0

    def _enqueue_next() -> None:
        nonlocal next_i
        if next_i >= len(timestamps):
            return
        ts_next = timestamps[next_i]
        next_i += 1
        ts_utc_next, sat_code_next = _to_utc_and_sat(ts_next)
        fut = executor.submit(
            ir_loader.fetch_snapshot_files,
            ts_utc_next,
            bands_list,
            seg_list,
        )
        queue.append((ts_next, ts_utc_next, sat_code_next, fut))

    try:
        for _ in range(min(depth, len(timestamps))):
            _enqueue_next()

        while queue:
            ts_cur, ts_utc_cur, sat_code_cur, fut_cur = queue.popleft()
            # Keep the background prefetch pipeline full BEFORE waiting/processing current scene
            _enqueue_next()
            try:
                files_by_band = fut_cur.result()
                yield ts_cur, ts_utc_cur, sat_code_cur, files_by_band, None
            except Exception as exc:
                yield ts_cur, ts_utc_cur, sat_code_cur, None, exc
    finally:
        # Cancel pending downloads and delete any already-downloaded or in-flight unused .DAT files
        def _cleanup_future(f: Any) -> None:
            if not f.cancelled():
                try:
                    _cleanup_snapshot_files(f.result())
                except Exception:
                    pass

        while queue:
            _, _, _, fut_left = queue.popleft()
            if not fut_left.cancel():
                fut_left.add_done_callback(_cleanup_future)
        executor.shutdown(wait=False, cancel_futures=True)


def run_phase2_satellite(
    paths: Dict[str, Path],
    manifest: ExpansionManifest,
    years: Sequence[int],
    months: Sequence[int],
    pollutant: str = "pm25",
    cadence_hours: int = 3,
    segments: Sequence[int] = DEFAULT_SEGMENTS,
    checkpoint_interval: int = 20,
    full_month_grid: bool = False,
    resume: bool = True,
    dry_run: bool = False,
    unavailable: Optional[UnavailableRegistry] = None,
    retry_unavailable: bool = False,
    sat_prefetch: int = 2,
) -> None:
    """
    Phase 2: Extracts Himawari-8/9 5 Core IR bands + 12 genuine spatial textures
    (3x3 & rad3 7x7) + cloud_occluded_flag at all active station points per month.
    Uses async background prefetching (`sat_prefetch` upcoming timestamps) to overlap
    S3 I/O + bz2 decompression with Satpy calibration on the main thread.
    Supports both month-level and intra-month (.partial.parquet) crash-safe resume.
    """
    pol = pollutant.lower()
    seg_list = [int(s) for s in segments]
    ir_loader = HimawariIRLoader(
        cache_dir=HIMAWARI_CACHE_DIR,
        segments=seg_list,
        bands=list(CORE_5_IR_BANDS),
    )

    logger.info(
        "=== PHASE 2: Himawari-8/9 IR + 12 Textures | years=%s | months=%s | cadence=%dh | segments=%s | prefetch=%d ===",
        list(years), list(months), cadence_hours, seg_list, int(sat_prefetch),
    )

    for year in years:
        for month in months:
            mk = month_key(year, month)
            out_path = sat_month_path(paths, year, month)
            partial_path = out_path.with_name(out_path.stem + ".partial.parquet")
            gt_path = gt_month_path(paths, pol, year, month)

            if resume and out_path.exists() and out_path.stat().st_size > 0:
                try:
                    ex_df = pd.read_parquet(out_path, columns=["station_code", "timestamp_utc"])
                    logger.info("[Phase 2 | %s] Resume skip: %s (%d rows)", mk, out_path.name, len(ex_df))
                    manifest.record(
                        "phase2_sat", mk, "completed", out_path,
                        rows=len(ex_df), stations=int(ex_df["station_code"].nunique()),
                    )
                    del ex_df
                    continue
                except Exception as exc:
                    logger.warning("[Phase 2 | %s] Existing parquet unreadable (%s); re-extracting.", mk, exc)

            if (
                resume
                and not retry_unavailable
                and unavailable is not None
                and unavailable.is_month_unavailable("phase2_sat", mk)
            ):
                logger.info("[Phase 2 | %s] Skip known-unavailable month (confirmed empty on Himawari S3).", mk)
                continue

            if not gt_path.exists():
                logger.warning("[Phase 2 | %s] Skipping: Phase 1 ground truth missing (%s).", mk, gt_path)
                continue

            gt_df = pd.read_parquet(gt_path)
            if gt_df.empty:
                logger.warning("[Phase 2 | %s] Skipping: Phase 1 ground truth is empty.", mk)
                manifest.record("phase2_sat", mk, "empty", out_path, rows=0, stations=0)
                continue

            month_stations = (
                gt_df.groupby("station_code", as_index=False)[["latitude", "longitude"]]
                .median()
                .dropna(subset=["latitude", "longitude"])
                .reset_index(drop=True)
            )
            target_timestamps = build_target_3h_timestamps(
                gt_df, year, month, cadence_hours=cadence_hours, full_month_grid=full_month_grid
            )
            del gt_df

            if dry_run:
                logger.info(
                    "[Phase 2 | %s] DRY RUN -> %d timestamps x %d stations -> %s",
                    mk, len(target_timestamps), len(month_stations), out_path,
                )
                continue

            # Intra-month checkpoint resume + skip confirmed-missing S3 timestamps
            collected_frames: List[pd.DataFrame] = []
            completed_ts: set = set()
            if resume and partial_path.exists() and partial_path.stat().st_size > 0:
                try:
                    prev_partial = pd.read_parquet(partial_path)
                    if not prev_partial.empty and "timestamp_utc" in prev_partial.columns:
                        prev_partial["timestamp_utc"] = normalize_utc_naive(prev_partial["timestamp_utc"])
                        completed_ts = set(pd.Timestamp(t) for t in prev_partial["timestamp_utc"].dropna().unique())
                        collected_frames.append(prev_partial)
                        logger.info(
                            "[Phase 2 | %s] Resuming intra-month checkpoint: %d/%d timestamps already done.",
                            mk, len(completed_ts), len(target_timestamps),
                        )
                except Exception as exc:
                    logger.warning("[Phase 2 | %s] Corrupt partial checkpoint (%s); starting month fresh.", mk, exc)

            known_missing_ts: Set[pd.Timestamp] = set()
            if resume and not retry_unavailable and unavailable is not None:
                known_missing_ts = unavailable.get_sat_missing_timestamps(mk)

            remaining_ts = [
                ts for ts in target_timestamps
                if ts not in completed_ts and ts not in known_missing_ts
            ]
            logger.info(
                "[Phase 2 | %s] Status: done=%d | known_missing=%d | remaining=%d / total=%d (%d stations)",
                mk, len(completed_ts), len(known_missing_ts), len(remaining_ts), len(target_timestamps), len(month_stations),
            )

            missing_on_origin = 0
            transient_errors = 0
            since_cp = 0
            t_cp_start = time.perf_counter()

            with closing(
                iter_prefetched_snapshots(
                    ir_loader=ir_loader,
                    timestamps=remaining_ts,
                    bands=list(CORE_5_IR_BANDS),
                    segments=seg_list,
                    prefetch_depth=sat_prefetch,
                )
            ) as prefetch_iter:
                for idx, (ts, ts_utc, sat_code, prefetched_files, fetch_exc) in enumerate(prefetch_iter, start=1):
                    try:
                        if fetch_exc is not None:
                            raise fetch_exc
                        snap_df = ir_loader.fetch_and_extract_station_points(
                            target_dt=ts_utc,
                            stations_df=month_stations,
                            bands=list(CORE_5_IR_BANDS),
                            segments=seg_list,
                            lat_col="latitude",
                            lon_col="longitude",
                            cleanup_raw=True,
                            include_textures=True,
                            prefetched_files=prefetched_files,
                        )
                        if snap_df is not None and not snap_df.empty:
                            snap_df["timestamp_utc"] = pd.Timestamp(ts)
                            snap_df["satellite_source"] = sat_code
                            collected_frames.append(snap_df)
                            if unavailable is not None:
                                unavailable.clear_sat_timestamp(mk, ts)
                        else:
                            missing_on_origin += 1
                            if unavailable is not None:
                                unavailable.mark_sat_timestamp_missing(mk, ts, sat_code=sat_code, reason="no_s3_scene_files")
                    except Exception as exc:
                        _cleanup_snapshot_files(prefetched_files)
                        transient_errors += 1
                        logger.warning("[Phase 2 | %s] Timestamp %s transient error (will retry): %s", mk, ts, exc)
                        if unavailable is not None:
                            unavailable.record_sat_transient_error(mk, ts, str(exc))

                    since_cp += 1
                    if since_cp >= max(1, int(checkpoint_interval)) and collected_frames:
                        elapsed_cp = max(0.001, time.perf_counter() - t_cp_start)
                        sec_per_ts = elapsed_cp / since_cp
                        cp_df = pd.concat(collected_frames, ignore_index=True)
                        cp_df = cp_df.drop_duplicates(subset=["station_code", "timestamp_utc"])
                        atomic_write_parquet(cp_df, partial_path)
                        collected_frames = [cp_df]
                        since_cp = 0
                        t_cp_start = time.perf_counter()
                        logger.info(
                            "  [Phase 2 | %s] Checkpoint %d/%d remaining (%.2fs/ts) | total_rows=%d | origin_missing=%d | transient_err=%d",
                            mk, idx, len(remaining_ts), sec_per_ts, len(cp_df), missing_on_origin, transient_errors,
                        )
                        gc.collect()

            # If transient network errors happened, keep .partial.parquet so next run retries ONLY failed timestamps
            if transient_errors > 0:
                if collected_frames:
                    cp_df = pd.concat(collected_frames, ignore_index=True)
                    cp_df = cp_df.drop_duplicates(subset=["station_code", "timestamp_utc"])
                    atomic_write_parquet(cp_df, partial_path)
                    del cp_df
                logger.warning(
                    "[Phase 2 | %s] Month left in partial state due to %d transient error(s) — re-run to auto-retry.",
                    mk, transient_errors,
                )
                manifest.record(
                    "phase2_sat", mk, "partial", partial_path,
                    rows=sum(len(f) for f in collected_frames) if collected_frames else 0,
                    extra={"transient_errors": transient_errors, "origin_missing": missing_on_origin},
                )
                del collected_frames
                gc.collect()
                continue

            if not collected_frames:
                logger.warning(
                    "[Phase 2 | %s] 0 satellite scenes available on origin (origin_missing=%d) -> recorded unavailable.",
                    mk, missing_on_origin,
                )
                manifest.record(
                    "phase2_sat", mk, "empty", out_path, rows=0, stations=0,
                    extra={"origin_missing": missing_on_origin},
                )
                if unavailable is not None:
                    unavailable.mark_month_unavailable(
                        "phase2_sat", mk, reason="all_timestamps_missing_on_s3",
                        extra={"origin_missing": missing_on_origin},
                    )
                continue

            month_sat = pd.concat(collected_frames, ignore_index=True)
            del collected_frames
            month_sat["timestamp_utc"] = normalize_utc_naive(month_sat["timestamp_utc"])
            month_sat["station_code"] = month_sat["station_code"].astype(str)
            month_sat = (
                month_sat.drop_duplicates(subset=["station_code", "timestamp_utc"])
                .sort_values(["station_code", "timestamp_utc"])
                .reset_index(drop=True)
            )
            atomic_write_parquet(month_sat, out_path)
            if partial_path.exists():
                try:
                    partial_path.unlink()
                except OSError:
                    pass
            if unavailable is not None:
                unavailable.clear_month_unavailable("phase2_sat", mk)

            sat_sources = (
                month_sat["satellite_source"].value_counts().to_dict()
                if "satellite_source" in month_sat.columns
                else {}
            )
            logger.info(
                "[Phase 2 | %s] Saved %s | rows=%d | timestamps=%d/%d (known_missing=%d) | sat=%s",
                mk, out_path.name, len(month_sat),
                month_sat["timestamp_utc"].nunique(), len(target_timestamps),
                len(known_missing_ts) + missing_on_origin, sat_sources,
            )
            manifest.record(
                "phase2_sat", mk, "completed", out_path,
                rows=len(month_sat),
                stations=int(month_sat["station_code"].nunique()),
                extra={
                    "extracted_timestamps": int(month_sat["timestamp_utc"].nunique()),
                    "target_timestamps": int(len(target_timestamps)),
                    "origin_missing_timestamps": int(len(known_missing_ts) + missing_on_origin),
                    "satellites": {str(k): int(v) for k, v in sat_sources.items()},
                },
            )
            del month_sat
            gc.collect()


# ==============================================================================
# PHASE 3: UNIFIED OPEN-METEO ECMWF IFS WEATHER (2020-2026)
# ==============================================================================

def collect_master_station_coords(
    paths: Dict[str, Path],
    existing_matrix_path: Optional[Path] = None,
) -> pd.DataFrame:
    """
    Builds the deduplicated union of station coordinates across:
      1. OpenAQ Thailand station catalog (all providers)
      2. All Phase 1 monthly ground-truth files
      3. Existing 2024-2026 unified matrix (if available)
    """
    frames: List[pd.DataFrame] = []

    # 1. OpenAQ catalog
    try:
        loader = OpenAQLoader(target_dir=TARGET_DIR, metadata_dir=METADATA_DIR)
        cat_df = loader.get_thailand_stations(region="all", provider=None)
        if not cat_df.empty and {"station_code", "latitude", "longitude"}.issubset(cat_df.columns):
            frames.append(cat_df[["station_code", "latitude", "longitude"]].copy())
    except Exception as exc:
        logger.warning("Could not load OpenAQ catalog for station coordinates: %s", exc)

    # 2. Phase 1 monthly GT files
    if paths["gt"].exists():
        for gt_file in sorted(paths["gt"].rglob("gt_*.parquet")):
            try:
                sub = pd.read_parquet(gt_file, columns=["station_code", "latitude", "longitude"])
                frames.append(sub)
            except Exception:
                continue

    # 3. Existing 2024-2026 unified matrix
    if existing_matrix_path is not None and existing_matrix_path.exists():
        try:
            avail_cols = pd.read_parquet(existing_matrix_path).columns.tolist()
            skey = next((c for c in ("station_code", "location_id", "grid_id") if c in avail_cols), None)
            lat_c = "latitude" if "latitude" in avail_cols else ("lat" if "lat" in avail_cols else None)
            lon_c = "longitude" if "longitude" in avail_cols else ("lon" if "lon" in avail_cols else None)
            if skey and lat_c and lon_c:
                ex = pd.read_parquet(existing_matrix_path, columns=[skey, lat_c, lon_c]).rename(
                    columns={skey: "station_code", lat_c: "latitude", lon_c: "longitude"}
                )
                frames.append(ex)
        except Exception as exc:
            logger.warning("Could not extract station coords from existing matrix %s: %s", existing_matrix_path, exc)

    if not frames:
        raise RuntimeError("No station coordinates found from catalog, Phase 1 GT, or existing matrix.")

    combined = pd.concat(frames, ignore_index=True)
    combined["station_code"] = combined["station_code"].astype(str)
    combined["latitude"] = pd.to_numeric(combined["latitude"], errors="coerce")
    combined["longitude"] = pd.to_numeric(combined["longitude"], errors="coerce")
    combined = combined.dropna(subset=["station_code", "latitude", "longitude"])

    master = (
        combined.groupby("station_code", as_index=False)[["latitude", "longitude"]]
        .median()
        .sort_values("station_code")
        .reset_index(drop=True)
    )
    return master


def run_phase3_weather(
    paths: Dict[str, Path],
    manifest: ExpansionManifest,
    weather_years: Sequence[int],
    months: Sequence[int],
    cadence_hours: int = 3,
    batch_size: int = 15,
    request_delay_sec: float = 1.2,
    checkpoint_every_batches: int = 5,
    existing_matrix_path: Optional[Path] = None,
    resume: bool = True,
    dry_run: bool = False,
    unavailable: Optional[UnavailableRegistry] = None,
    retry_unavailable: bool = False,
) -> None:
    """
    Phase 3: Fetches unified Open-Meteo ECMWF IFS historical weather across
    `weather_years` (default 2020-2026) for every station in Thailand.
    """
    master_stations = collect_master_station_coords(paths, existing_matrix_path=existing_matrix_path)
    master_path = paths["weather"] / "station_master_coords.parquet"
    if not dry_run:
        atomic_write_parquet(master_stations, master_path)

    logger.info(
        "=== PHASE 3: Open-Meteo ECMWF IFS Weather | years=%s | months=%s | stations=%d | cadence=%dh | cp_batches=%d ===",
        list(weather_years), list(months), len(master_stations), cadence_hours, checkpoint_every_batches,
    )

    if dry_run:
        for y in weather_years:
            for m in months:
                out_p = weather_month_path(paths, y, m)
                logger.info("[Phase 3 | %s] DRY RUN -> would write %s", month_key(y, m), out_p)
        return

    loader = OpenMeteoECMWFLoader(
        batch_size=batch_size,
        request_delay_sec=request_delay_sec,
        checkpoint_every_batches=checkpoint_every_batches,
    )

    now_utc = pd.Timestamp.now(tz="UTC")
    for year in weather_years:
        # Filter out completely future months & known-unavailable months
        valid_months = []
        for m in months:
            if month_bounds_utc(year, m)[0] > now_utc:
                continue
            mk = month_key(year, m)
            if (
                resume
                and not retry_unavailable
                and unavailable is not None
                and unavailable.is_month_unavailable("phase3_weather", mk)
            ):
                logger.info("[Phase 3 | %s] Skip known-unavailable month (confirmed empty on Open-Meteo).", mk)
                continue
            valid_months.append(m)

        if not valid_months:
            logger.info("[Phase 3 | %d] No pending months to fetch; skipping.", year)
            continue

        try:
            saved_map = loader.fetch_year_to_monthly_parquets(
                year=year,
                months=valid_months,
                stations_df=master_stations,
                out_root=paths["weather"],
                cadence_hours=cadence_hours,
                resume=resume,
                checkpoint_every_batches=checkpoint_every_batches,
            )
            for m in valid_months:
                mk = month_key(year, m)
                saved = saved_map.get(m)
                if saved is not None and saved.exists():
                    meta_df = pd.read_parquet(saved, columns=["station_code"])
                    manifest.record(
                        "phase3_weather", mk, "completed", saved,
                        rows=len(meta_df), stations=int(meta_df["station_code"].nunique()),
                        extra={"model": loader.model},
                    )
                    if unavailable is not None:
                        unavailable.clear_month_unavailable("phase3_weather", mk)
                    del meta_df
                else:
                    manifest.record("phase3_weather", mk, "empty", weather_month_path(paths, year, m), rows=0, stations=0)
                    if unavailable is not None:
                        unavailable.mark_month_unavailable("phase3_weather", mk, reason="no_ecmwf_records")
        except OpenMeteoRateLimitError as exc:
            logger.error(
                "[Phase 3 | %d] Stopped due to Open-Meteo %s rate limit — all completed batches are saved in "
                ".partial.parquet checkpoints; re-run later to resume immediately: %s",
                year, exc.limit_type.upper(), exc,
            )
            for m in valid_months:
                mk = month_key(year, m)
                p_m = weather_month_path(paths, year, m)
                if p_m.exists() and p_m.stat().st_size > 0:
                    continue
                p_part = p_m.with_name(p_m.stem + ".partial.parquet")
                if p_part.exists() and p_part.stat().st_size > 0:
                    manifest.record(
                        "phase3_weather", mk, "partial", p_part,
                        extra={"limit_type": exc.limit_type, "error": str(exc)},
                    )
                else:
                    manifest.record(
                        "phase3_weather", mk, "failed", p_m,
                        extra={"limit_type": exc.limit_type, "error": str(exc)},
                    )
            if exc.limit_type in ("daily", "hourly"):
                logger.warning(
                    "[Phase 3] Halting remaining weather years because Open-Meteo %s quota is exhausted.",
                    exc.limit_type.upper(),
                )
                break
        except Exception as exc:
            logger.error("[Phase 3 | %d] Failed (transient, will auto-retry from checkpoint on next run): %s", year, exc)
            for m in valid_months:
                mk = month_key(year, m)
                p_m = weather_month_path(paths, year, m)
                if p_m.exists() and p_m.stat().st_size > 0:
                    continue
                p_part = p_m.with_name(p_m.stem + ".partial.parquet")
                if p_part.exists() and p_part.stat().st_size > 0:
                    manifest.record("phase3_weather", mk, "partial", p_part, extra={"error": str(exc)})
                else:
                    manifest.record("phase3_weather", mk, "failed", p_m, extra={"error": str(exc)})
        gc.collect()


# ==============================================================================
# PHASE 4 HELPERS: DIRECTIONAL WEATHER, TOPOGRAPHY, CROSS-MONTH TEMPORAL RATES
# ==============================================================================

def compute_directional_weather_features(
    target_df: pd.DataFrame,
    weather_df: pd.DataFrame,
    exclusion_radius_km: float = 2.0,
    max_search_radius_km: float = 150.0,
    idw_power: float = 1.0,
) -> pd.DataFrame:
    """
    Computes genuine 4-directional pressure & surrounding humidity features
    (exact 4-quadrant IDW + ISA barometric gradient physics of DirectionalWeatherEngine)
    from station-level ECMWF IFS weather, plus attaches local ECMWF bonus columns.

    Pre-indexes static UTM station neighbors once per month so 75,000+ rows run in <1s.
    """
    out = target_df.copy()
    n = len(out)
    if n == 0:
        return out

    # Ensure output columns exist initialized to NaN
    for col in WEATHER_FEATURE_COLUMNS:
        out[col] = np.float32(np.nan)
    for col in BONUS_WEATHER_COLUMNS:
        if col not in out.columns:
            out[col] = np.float32(np.nan) if col != "weather_source" else None

    if weather_df is None or weather_df.empty:
        return out

    w = weather_df.copy()
    w["station_code"] = w["station_code"].astype(str)
    w["timestamp_utc"] = normalize_utc_naive(w["timestamp_utc"]).dt.floor("h")
    w = w.dropna(subset=["station_code", "timestamp_utc"]).drop_duplicates(["station_code", "timestamp_utc"])

    out["_ts_hour"] = normalize_utc_naive(out["timestamp_utc"]).dt.floor("h")
    out["_stn"] = out["station_code"].astype(str)

    # 1. Attach station-local ECMWF bonus columns (blh_m, wind_u10, wind_v10, temp_2m_c, etc.)
    bonus_present = [c for c in BONUS_WEATHER_COLUMNS if c in w.columns]
    if bonus_present:
        local_cols = ["station_code", "timestamp_utc"] + bonus_present
        local_w = w[local_cols].rename(columns={"station_code": "_stn", "timestamp_utc": "_ts_hour"})
        merged_local = out[["_stn", "_ts_hour"]].merge(local_w, on=["_stn", "_ts_hour"], how="left")
        for c in bonus_present:
            if c == "weather_source":
                out[c] = merged_local[c].values
            else:
                out[c] = pd.to_numeric(merged_local[c], errors="coerce").to_numpy(dtype=np.float32)

    # 2. Precompute static UTM neighbor graph for 4-quadrant directional gradients
    lat_c = "latitude" if "latitude" in out.columns else "lat"
    lon_c = "longitude" if "longitude" in out.columns else "lon"
    w_lat_c = "latitude" if "latitude" in w.columns else "lat"
    w_lon_c = "longitude" if "longitude" in w.columns else "lon"

    w_stns = (
        w.groupby("station_code", as_index=False)[[w_lat_c, w_lon_c]]
        .median()
        .dropna(subset=[w_lat_c, w_lon_c])
        .reset_index(drop=True)
    )
    if w_stns.empty:
        return out.drop(columns=["_ts_hour", "_stn"])

    to_utm = pyproj.Transformer.from_crs("EPSG:4326", "EPSG:32647", always_xy=True)
    wx_m, wy_m = to_utm.transform(
        w_stns[w_lon_c].to_numpy(dtype=float),
        w_stns[w_lat_c].to_numpy(dtype=float),
    )
    w_coords_km = np.column_stack([wx_m / 1000.0, wy_m / 1000.0])
    w_codes = w_stns["station_code"].astype(str).tolist()
    w_code_to_idx = {c: i for i, c in enumerate(w_codes)}
    n_w = len(w_codes)
    w_tree = cKDTree(w_coords_km)

    # Unique target stations
    t_stns = (
        out.groupby("_stn", as_index=False)[[lat_c, lon_c]]
        .median()
        .dropna(subset=[lat_c, lon_c])
        .reset_index(drop=True)
    )
    tx_m, ty_m = to_utm.transform(
        t_stns[lon_c].to_numpy(dtype=float),
        t_stns[lat_c].to_numpy(dtype=float),
    )
    t_coords_km = np.column_stack([tx_m / 1000.0, ty_m / 1000.0])
    t_codes = t_stns["_stn"].tolist()

    # Cache per target station: (nbr_w_idx, dx, dy, weights, m_n, m_s, m_e, m_w, self_w_idx)
    nbr_cache: Dict[str, Tuple[Any, ...]] = {}
    all_nbrs = w_tree.query_ball_point(t_coords_km, r=float(max_search_radius_km))
    for i, scode in enumerate(t_codes):
        cand = all_nbrs[i]
        self_idx = w_code_to_idx.get(scode, -1)
        if not cand:
            nbr_cache[scode] = (np.empty(0, dtype=np.int32), None, None, None, None, None, None, None, self_idx)
            continue
        cand_arr = np.asarray(cand, dtype=np.int32)
        offsets = w_coords_km[cand_arr] - t_coords_km[i]
        dists = np.hypot(offsets[:, 0], offsets[:, 1])
        keep = dists >= float(exclusion_radius_km)
        if not np.any(keep):
            nbr_cache[scode] = (np.empty(0, dtype=np.int32), None, None, None, None, None, None, None, self_idx)
            continue
        valid_idx = cand_arr[keep]
        dx = offsets[keep, 0].astype(np.float32)
        dy = offsets[keep, 1].astype(np.float32)
        d_val = dists[keep].astype(np.float32)
        weights = (1.0 / np.maximum(d_val, 0.1) ** float(idw_power)).astype(np.float32)
        abs_dx = np.abs(dx)
        abs_dy = np.abs(dy)
        m_n = (dy > 0.0) & (abs_dy >= abs_dx)
        m_s = (dy < 0.0) & (abs_dy >= abs_dx)
        m_e = (dx > 0.0) & (abs_dx > abs_dy)
        m_w = (dx < 0.0) & (abs_dx > abs_dy)
        nbr_cache[scode] = (valid_idx, dx, dy, weights, m_n, m_s, m_e, m_w, self_idx)

    # Index weather table by timestamp -> (w_idx, pressure, humidity)
    w["_w_idx"] = w["station_code"].map(w_code_to_idx)
    w_valid = w.dropna(subset=["_w_idx"]).copy()
    w_valid["_w_idx"] = w_valid["_w_idx"].astype(np.int32)
    has_p = "surface_pressure" in w_valid.columns
    has_rh = "relative_humidity_2m" in w_valid.columns

    ts_weather_map: Dict[pd.Timestamp, Tuple[np.ndarray, np.ndarray]] = {}
    for ts_val, grp in w_valid.groupby("timestamp_utc", sort=False):
        p_vec = np.full(n_w, np.nan, dtype=np.float32)
        rh_vec = np.full(n_w, np.nan, dtype=np.float32)
        idxs = grp["_w_idx"].to_numpy(dtype=np.int32)
        if has_p:
            p_vec[idxs] = pd.to_numeric(grp["surface_pressure"], errors="coerce").to_numpy(dtype=np.float32)
        if has_rh:
            rh_vec[idxs] = pd.to_numeric(grp["relative_humidity_2m"], errors="coerce").to_numpy(dtype=np.float32)
        ts_weather_map[pd.Timestamp(ts_val)] = (p_vec, rh_vec)

    # Allocate output arrays
    p_n = np.full(n, np.nan, dtype=np.float32)
    p_s = np.full(n, np.nan, dtype=np.float32)
    p_e = np.full(n, np.nan, dtype=np.float32)
    p_w = np.full(n, np.nan, dtype=np.float32)
    dp_ns = np.full(n, np.nan, dtype=np.float32)
    dp_ew = np.full(n, np.nan, dtype=np.float32)
    p_grad = np.full(n, np.nan, dtype=np.float32)
    p_mean = np.full(n, np.nan, dtype=np.float32)
    h_mean = np.full(n, np.nan, dtype=np.float32)
    h_std = np.full(n, np.nan, dtype=np.float32)
    h_grad = np.full(n, np.nan, dtype=np.float32)

    elevs = (
        pd.to_numeric(out["elevation_m"], errors="coerce").to_numpy(dtype=float)
        if "elevation_m" in out.columns
        else np.zeros(n, dtype=float)
    )
    stns_arr = out["_stn"].to_numpy()
    excl = float(exclusion_radius_km)

    def _quad_stats(vals, dx_v, dy_v, w_v, m_n, m_s, m_e, m_w, is_pressure: bool, z_m: float):
        w_sum_all = float(np.sum(w_v))
        overall = float(np.sum(w_v * vals) / w_sum_all)

        def _q(mask):
            if np.any(mask):
                ws = w_v[mask]
                wsum = float(np.sum(ws))
                return (
                    float(np.sum(ws * vals[mask]) / wsum),
                    float(np.sum(ws * dx_v[mask]) / wsum),
                    float(np.sum(ws * dy_v[mask]) / wsum),
                    True,
                )
            return overall, 0.0, 0.0, False

        qn, dxn, dyn, hn = _q(m_n)
        qs, dxs, dys, hs = _q(m_s)
        qe, dxe, dye, he = _q(m_e)
        qw, dxw, dyw, hw = _q(m_w)
        vq = int(hn) + int(hs) + int(he) + int(hw)

        if vq == 1 and is_pressure:
            z_clamped = max(z_m if np.isfinite(z_m) else 0.0, 0.0)
            f_baro = (1.0 - (0.0065 * z_clamped) / 288.15) ** 5.25588
            p_ref = 1013.25 * f_baro
            if hn:
                eff = max(float(np.hypot(dxn, dyn)), excl, 5.0)
                d_ns = (qn - 1013.25) * f_baro if qn >= 980.0 else (qn - p_ref)
                gy, gx, d_ew = d_ns / eff, 0.0, 0.0
                qs = qn - d_ns
            elif hs:
                eff = max(float(np.hypot(dxs, dys)), excl, 5.0)
                d_ns = (1013.25 - qs) * f_baro if qs >= 980.0 else (p_ref - qs)
                gy, gx, d_ew = d_ns / eff, 0.0, 0.0
                qn = qs + d_ns
            elif he:
                eff = max(float(np.hypot(dxe, dye)), excl, 5.0)
                d_ew = (qe - 1013.25) * f_baro if qe >= 980.0 else (qe - p_ref)
                gx, gy, d_ns = d_ew / eff, 0.0, 0.0
                qw = qe - d_ew
            else:
                eff = max(float(np.hypot(dxw, dyw)), excl, 5.0)
                d_ew = (1013.25 - qw) * f_baro if qw >= 980.0 else (p_ref - qw)
                gx, gy, d_ns = d_ew / eff, 0.0, 0.0
                qe = qw + d_ew
            gmag = float(np.clip(np.hypot(gx, gy) * 100.0, 0.2, 5.0))
        elif vq >= 2:
            if hn and hs:
                d_ns = qn - qs
                gy = d_ns / max(abs(dyn - dys), 2.0 * excl, 10.0)
            elif hn:
                d_ns = qn - overall
                gy = d_ns / max(abs(dyn), excl, 5.0)
            elif hs:
                d_ns = overall - qs
                gy = d_ns / max(abs(dys), excl, 5.0)
            else:
                d_ns, gy = 0.0, 0.0

            if he and hw:
                d_ew = qe - qw
                gx = d_ew / max(abs(dxe - dxw), 2.0 * excl, 10.0)
            elif he:
                d_ew = qe - overall
                gx = d_ew / max(abs(dxe), excl, 5.0)
            elif hw:
                d_ew = overall - qw
                gx = d_ew / max(abs(dxw), excl, 5.0)
            else:
                d_ew, gx = 0.0, 0.0

            raw_g = float(np.hypot(gx, gy) * 100.0)
            gmag = float(np.clip(raw_g, 0.0, 5.0)) if is_pressure else float(max(raw_g, 0.0))
        else:
            d_ns, d_ew, gmag = 0.0, 0.0, 0.0

        v_std = float(np.std(vals)) if len(vals) > 1 else 0.0
        return qn, qs, qe, qw, d_ns, d_ew, gmag, overall, v_std

    # Process grouped by timestamp
    for ts_val, row_indices in out.groupby("_ts_hour", sort=False).indices.items():
        vecs = ts_weather_map.get(pd.Timestamp(ts_val))
        if vecs is None:
            continue
        p_vec, rh_vec = vecs
        for r_idx in row_indices:
            info = nbr_cache.get(stns_arr[r_idx])
            if info is None:
                continue
            v_idx, dx, dy, weights, m_n, m_s, m_e, m_w, self_idx = info

            # Pressure
            if len(v_idx) > 0:
                pv = p_vec[v_idx]
                ok = np.isfinite(pv)
                if np.any(ok):
                    qn, qs, qe, qw, d_ns, d_ew, gmag, overall, _ = _quad_stats(
                        pv[ok], dx[ok], dy[ok], weights[ok],
                        m_n[ok], m_s[ok], m_e[ok], m_w[ok],
                        is_pressure=True, z_m=elevs[r_idx],
                    )
                    p_n[r_idx], p_s[r_idx], p_e[r_idx], p_w[r_idx] = qn, qs, qe, qw
                    dp_ns[r_idx], dp_ew[r_idx], p_grad[r_idx], p_mean[r_idx] = d_ns, d_ew, gmag, overall
                elif self_idx >= 0 and np.isfinite(p_vec[self_idx]):
                    loc_p = float(p_vec[self_idx])
                    p_n[r_idx] = p_s[r_idx] = p_e[r_idx] = p_w[r_idx] = p_mean[r_idx] = loc_p
                    dp_ns[r_idx] = dp_ew[r_idx] = p_grad[r_idx] = 0.0
            elif self_idx >= 0 and np.isfinite(p_vec[self_idx]):
                loc_p = float(p_vec[self_idx])
                p_n[r_idx] = p_s[r_idx] = p_e[r_idx] = p_w[r_idx] = p_mean[r_idx] = loc_p
                dp_ns[r_idx] = dp_ew[r_idx] = p_grad[r_idx] = 0.0

            # Humidity
            if len(v_idx) > 0:
                hv = rh_vec[v_idx]
                ok = np.isfinite(hv)
                if np.any(ok):
                    _, _, _, _, _, _, gmag_h, overall_h, std_h = _quad_stats(
                        hv[ok], dx[ok], dy[ok], weights[ok],
                        m_n[ok], m_s[ok], m_e[ok], m_w[ok],
                        is_pressure=False, z_m=elevs[r_idx],
                    )
                    h_mean[r_idx], h_std[r_idx], h_grad[r_idx] = overall_h, std_h, gmag_h
                elif self_idx >= 0 and np.isfinite(rh_vec[self_idx]):
                    h_mean[r_idx] = float(rh_vec[self_idx])
                    h_std[r_idx] = 0.0
                    h_grad[r_idx] = 0.0
            elif self_idx >= 0 and np.isfinite(rh_vec[self_idx]):
                h_mean[r_idx] = float(rh_vec[self_idx])
                h_std[r_idx] = 0.0
                h_grad[r_idx] = 0.0

    out["p_north"] = p_n
    out["p_south"] = p_s
    out["p_east"] = p_e
    out["p_west"] = p_w
    out["delta_p_ns"] = dp_ns
    out["delta_p_ew"] = dp_ew
    out["pressure_grad_mag"] = p_grad
    out["pressure_mean_surround"] = p_mean
    out["humidity_mean_surround"] = h_mean
    out["humidity_std_surround"] = h_std
    out["humidity_grad_mag"] = h_grad

    return out.drop(columns=["_ts_hour", "_stn"])


class MasterGridTopographyAttacher:
    """
    Loads thailand_2km_master_grid.parquet once and attaches Copernicus DEM features
    plus authentic TPI (r=6 km) and Relief (r=2 km) via UTM KDTree.
    """

    def __init__(self, master_grid_path: Optional[Path] = None):
        candidates = []
        if master_grid_path is not None:
            candidates.append(Path(master_grid_path))
        candidates.extend([
            GEO_DIR / "thailand_2km_master_grid.parquet",
            PROJECT_ROOT / "data" / "geo" / "thailand_2km_master_grid.parquet",
        ])
        self.grid_path = next((p for p in candidates if p.exists() and p.stat().st_size > 0), None)
        self.grid_df: Optional[pd.DataFrame] = None
        self.latlon_tree: Optional[cKDTree] = None
        self.utm_tree: Optional[cKDTree] = None
        self.grid_elev: Optional[np.ndarray] = None
        self.to_utm = pyproj.Transformer.from_crs("EPSG:4326", "EPSG:32647", always_xy=True)

        if self.grid_path is not None:
            self.grid_df = pd.read_parquet(self.grid_path)
            if {"centroid_lat", "centroid_lon"}.issubset(self.grid_df.columns):
                glat = self.grid_df["centroid_lat"].to_numpy(dtype=float)
                glon = self.grid_df["centroid_lon"].to_numpy(dtype=float)
                self.latlon_tree = cKDTree(np.column_stack([glat, glon]))
                gx, gy = self.to_utm.transform(glon, glat)
                self.utm_tree = cKDTree(np.column_stack([gx / 1000.0, gy / 1000.0]))
                if "elevation_m" in self.grid_df.columns:
                    self.grid_elev = self.grid_df["elevation_m"].to_numpy(dtype=float)
                logger.info("Loaded Master Grid Topography (%d cells) from %s", len(self.grid_df), self.grid_path)
        else:
            logger.warning("Master grid parquet not found; topography columns will remain NaN until Phase 5/repair.")

    def attach(self, df: pd.DataFrame) -> pd.DataFrame:
        out = df.copy()
        lat_c = "latitude" if "latitude" in out.columns else "lat"
        lon_c = "longitude" if "longitude" in out.columns else "lon"
        if lat_c not in out.columns or lon_c not in out.columns:
            return out

        lats = pd.to_numeric(out[lat_c], errors="coerce").to_numpy(dtype=float)
        lons = pd.to_numeric(out[lon_c], errors="coerce").to_numpy(dtype=float)
        ux, uy = self.to_utm.transform(lons, lats)
        out["utm_x"] = ux.astype(np.float32)
        out["utm_y"] = uy.astype(np.float32)

        if self.grid_df is None or self.latlon_tree is None:
            return out

        # Deduplicate station coordinates before KDTree queries
        uniq = out[[lat_c, lon_c]].drop_duplicates().dropna().reset_index(drop=True)
        u_lat = uniq[lat_c].to_numpy(dtype=float)
        u_lon = uniq[lon_c].to_numpy(dtype=float)
        _, nn_idxs = self.latlon_tree.query(np.column_stack([u_lat, u_lon]))

        topo_cols = [
            c for c in ["elevation_m", "elevation_std", "slope_deg", "aspect_sin", "aspect_cos", "dist_coast_km"]
            if c in self.grid_df.columns
        ]
        for c in topo_cols:
            uniq[c] = self.grid_df.iloc[nn_idxs][c].to_numpy(dtype=np.float32)

        # Compute genuine TPI (r=6 km) and Relief (r=2 km)
        if self.utm_tree is not None and self.grid_elev is not None and "elevation_m" in uniq.columns:
            u_ux, u_uy = self.to_utm.transform(u_lon, u_lat)
            u_coords_km = np.column_stack([u_ux / 1000.0, u_uy / 1000.0])
            nbr6 = self.utm_tree.query_ball_point(u_coords_km, r=6.0)
            nbr2 = self.utm_tree.query_ball_point(u_coords_km, r=2.0)
            selev = uniq["elevation_m"].to_numpy(dtype=float)
            tpi = np.zeros(len(uniq), dtype=np.float32)
            rel = np.zeros(len(uniq), dtype=np.float32)
            for i in range(len(uniq)):
                if len(nbr6[i]) > 0 and np.isfinite(selev[i]):
                    m6 = float(np.nanmean(self.grid_elev[nbr6[i]]))
                    tpi[i] = np.float32(selev[i] - m6) if np.isfinite(m6) else np.float32(0.0)
                if len(nbr2[i]) > 1:
                    vals2 = self.grid_elev[nbr2[i]]
                    rel[i] = np.float32(np.nanmax(vals2) - np.nanmin(vals2))
            uniq["tpi_index"] = tpi
            uniq["relief_m"] = rel
            topo_cols = topo_cols + ["tpi_index", "relief_m"]

        out = out.drop(columns=[c for c in topo_cols if c in out.columns], errors="ignore")
        out = out.merge(uniq, on=[lat_c, lon_c], how="left")
        return out


def compute_cross_month_temporal_rates(
    month_df: pd.DataFrame,
    prev_tail_df: Optional[pd.DataFrame] = None,
    max_dt_hours: float = 24.0,
) -> pd.DataFrame:
    """
    Computes `delta_bt13_rate_per_hour`, `delta_btd15_13_rate_per_hour`,
    `delta_bt13_cadence`, `delta_btd15_13_cadence`, and `temporal_delta_valid`
    while seamlessly carrying the previous month's last valid observation per station
    across the month boundary.
    """
    df = month_df.copy()
    df["_is_current_month"] = True

    if prev_tail_df is not None and not prev_tail_df.empty:
        need_cols = [c for c in ["station_code", "timestamp_utc", "bt_b13", "btd_15_13"] if c in prev_tail_df.columns]
        if {"station_code", "timestamp_utc", "bt_b13"}.issubset(need_cols):
            tail = prev_tail_df[need_cols].copy()
            tail["station_code"] = tail["station_code"].astype(str)
            tail["timestamp_utc"] = normalize_utc_naive(tail["timestamp_utc"])
            tail["_is_current_month"] = False
            work = pd.concat([tail, df], ignore_index=True, sort=False)
        else:
            work = df
    else:
        work = df

    work = work.sort_values(["station_code", "timestamp_utc"]).reset_index(drop=True)
    dt_h = work.groupby("station_code")["timestamp_utc"].diff().dt.total_seconds() / 3600.0
    valid_cadence = (dt_h > 0.0) & (dt_h <= float(max_dt_hours))
    dt_valid = dt_h.where(valid_cadence, np.nan)

    d_bt13 = work.groupby("station_code")["bt_b13"].diff() if "bt_b13" in work.columns else pd.Series(np.nan, index=work.index)
    d_btd = work.groupby("station_code")["btd_15_13"].diff() if "btd_15_13" in work.columns else pd.Series(np.nan, index=work.index)
    has_prev = d_bt13.notna() & d_btd.notna()

    work["temporal_delta_valid"] = (valid_cadence & has_prev).astype(np.float32)
    work["delta_bt13_rate_per_hour"] = (d_bt13 / dt_valid).astype(np.float32)
    work["delta_btd15_13_rate_per_hour"] = (d_btd / dt_valid).astype(np.float32)
    work["delta_bt13_cadence"] = d_bt13.where(valid_cadence, np.nan).astype(np.float32)
    work["delta_btd15_13_cadence"] = d_btd.where(valid_cadence, np.nan).astype(np.float32)

    cur = work[work["_is_current_month"] == True].drop(columns=["_is_current_month"]).reset_index(drop=True)  # noqa: E712
    return cur


def _load_previous_month_tail(paths: Dict[str, Path], pol: str, year: int, month: int) -> Optional[pd.DataFrame]:
    """Loads last observation per station from the immediately preceding calendar month (for boundary continuity)."""
    prev_year, prev_month = (year - 1, 12) if month == 1 else (year, month - 1)
    for cand in (features_month_path(paths, pol, prev_year, prev_month), sat_month_path(paths, prev_year, prev_month)):
        if cand.exists() and cand.stat().st_size > 0:
            try:
                cols = ["station_code", "timestamp_utc", "bt_b13", "btd_15_13"]
                df_prev = pd.read_parquet(cand)
                keep = [c for c in cols if c in df_prev.columns]
                if {"station_code", "timestamp_utc", "bt_b13"}.issubset(keep):
                    df_prev = df_prev[keep].copy()
                    df_prev["timestamp_utc"] = normalize_utc_naive(df_prev["timestamp_utc"])
                    return (
                        df_prev.sort_values(["station_code", "timestamp_utc"])
                        .groupby("station_code", as_index=False)
                        .tail(1)
                        .reset_index(drop=True)
                    )
            except Exception:
                continue
    return None


# ==============================================================================
# PHASE 4: MONTHLY FEATURE ENGINEERING (RAW / UNIMPUTED)
# ==============================================================================

def run_phase4_features(
    paths: Dict[str, Path],
    manifest: ExpansionManifest,
    years: Sequence[int],
    months: Sequence[int],
    pollutant: str = "pm25",
    cadence_hours: int = 3,
    master_grid_path: Optional[Path] = None,
    weather_max_radius_km: float = 150.0,
    resume: bool = True,
    dry_run: bool = False,
) -> None:
    """
    Phase 4: Joins monthly GT + Satellite IR/Textures + ECMWF IFS directional weather +
    Copernicus DEM topography + cross-month temporal dynamics.
    Deliberately keeps raw NaNs (NO pre-split imputation).
    """
    pol = pollutant.lower()
    tgt_col = f"observed_{pol}"
    topo_attacher = MasterGridTopographyAttacher(master_grid_path=master_grid_path) if not dry_run else None

    logger.info(
        "=== PHASE 4: Monthly Feature Engineering | years=%s | months=%s | cadence=%dh ===",
        list(years), list(months), cadence_hours,
    )

    prev_tail: Optional[pd.DataFrame] = None
    prev_ym: Optional[Tuple[int, int]] = None
    for year in sorted(years):
        for month in sorted(months):
            mk = month_key(year, month)
            out_path = features_month_path(paths, pol, year, month)
            gt_path = gt_month_path(paths, pol, year, month)
            sat_path = sat_month_path(paths, year, month)
            w_path = weather_month_path(paths, year, month)

            # Invalidate in-memory prev_tail if we jumped over a calendar month
            expected_prev = (year - 1, 12) if month == 1 else (year, month - 1)
            if prev_ym != expected_prev:
                prev_tail = None

            if resume and out_path.exists() and out_path.stat().st_size > 0:
                try:
                    ex = pd.read_parquet(out_path, columns=["station_code", "timestamp_utc", "bt_b13", "btd_15_13"])
                    ex["timestamp_utc"] = normalize_utc_naive(ex["timestamp_utc"])
                    prev_tail = (
                        ex.sort_values(["station_code", "timestamp_utc"])
                        .groupby("station_code", as_index=False)
                        .tail(1)
                        .reset_index(drop=True)
                    )
                    prev_ym = (year, month)
                    logger.info("[Phase 4 | %s] Resume skip: %s (%d rows)", mk, out_path.name, len(ex))
                    manifest.record(
                        "phase4_features", mk, "completed", out_path,
                        rows=len(ex), stations=int(ex["station_code"].nunique()),
                    )
                    del ex
                    continue
                except Exception as exc:
                    logger.warning("[Phase 4 | %s] Existing parquet unreadable (%s); rebuilding.", mk, exc)

            if not gt_path.exists() or not sat_path.exists():
                logger.warning(
                    "[Phase 4 | %s] Skipping: missing prerequisites (gt=%s, sat=%s).",
                    mk, gt_path.exists(), sat_path.exists(),
                )
                prev_tail = None
                prev_ym = None
                continue

            if dry_run:
                logger.info("[Phase 4 | %s] DRY RUN -> would assemble %s", mk, out_path)
                continue

            gt_df = pd.read_parquet(gt_path)
            sat_df = pd.read_parquet(sat_path)
            if gt_df.empty or sat_df.empty:
                logger.warning("[Phase 4 | %s] Empty GT or Sat; skipping.", mk)
                manifest.record("phase4_features", mk, "empty", out_path, rows=0, stations=0)
                prev_tail = None
                continue

            # 1. Align GT & Satellite on (station_code, timestamp_utc) at hourly/cadence precision
            gt_df["station_code"] = gt_df["station_code"].astype(str)
            gt_df["timestamp_utc"] = normalize_utc_naive(gt_df["timestamp_utc"]).dt.floor("h")
            # Collapse any multiple readings within the same hour via median target
            agg_dict: Dict[str, Any] = {tgt_col: "median"}
            for meta_c in ("latitude", "longitude"):
                if meta_c in gt_df.columns:
                    agg_dict[meta_c] = "median"
            for str_c in ("provider", "station_name", "source", "location_id"):
                if str_c in gt_df.columns:
                    agg_dict[str_c] = "first"
            gt_agg = gt_df.groupby(["station_code", "timestamp_utc"], as_index=False).agg(agg_dict)
            del gt_df

            sat_df["station_code"] = sat_df["station_code"].astype(str)
            sat_df["timestamp_utc"] = normalize_utc_naive(sat_df["timestamp_utc"]).dt.floor("h")
            sat_df = sat_df.drop_duplicates(subset=["station_code", "timestamp_utc"])
            # Avoid duplicating latitude/longitude columns from sat_df
            sat_drop = [c for c in ("latitude", "longitude", "lat", "lon") if c in sat_df.columns]
            sat_clean = sat_df.drop(columns=sat_drop)
            del sat_df

            merged = gt_agg.merge(sat_clean, on=["station_code", "timestamp_utc"], how="inner")
            del gt_agg, sat_clean
            if merged.empty:
                logger.warning("[Phase 4 | %s] 0 rows after GT x Satellite inner join.", mk)
                manifest.record("phase4_features", mk, "empty", out_path, rows=0, stations=0)
                prev_tail = None
                continue

            # Ensure canonical BTD columns exist (raw pre-solar correction first)
            if "bt_b15" in merged.columns and "bt_b13" in merged.columns and "btd_15_13" not in merged.columns:
                merged["btd_15_13"] = (merged["bt_b15"] - merged["bt_b13"]).astype(np.float32)
            if "bt_b13" in merged.columns and "bt_b07" in merged.columns:
                merged["btd_13_07"] = (merged["bt_b13"] - merged["bt_b07"]).astype(np.float32)
            if "bt_b13" in merged.columns and "bt_b10" in merged.columns and "btd_13_10" not in merged.columns:
                merged["btd_13_10"] = (merged["bt_b13"] - merged["bt_b10"]).astype(np.float32)
            if "bt_b13" in merged.columns and "bt_b11" in merged.columns and "btd_13_11" not in merged.columns:
                merged["btd_13_11"] = (merged["bt_b13"] - merged["bt_b11"]).astype(np.float32)

            # 2. Topography + TPI + Relief
            assert topo_attacher is not None
            merged = topo_attacher.attach(merged)

            # 3. Unified ECMWF IFS directional weather
            if w_path.exists() and w_path.stat().st_size > 0:
                w_df = pd.read_parquet(w_path)
                merged = compute_directional_weather_features(
                    merged,
                    w_df,
                    exclusion_radius_km=2.0,
                    max_search_radius_km=weather_max_radius_km,
                )
                del w_df
            else:
                logger.warning("[Phase 4 | %s] Weather file missing (%s); weather cols remain NaN.", mk, w_path)
                for col in WEATHER_FEATURE_COLUMNS:
                    merged[col] = np.float32(np.nan)

            # 4. Solar & cyclical time metadata (META ONLY; used for day/night eval & B07 correction)
            sza, is_day = compute_solar_angles_vectorized(
                merged["timestamp_utc"],
                merged["latitude"].to_numpy(dtype=float),
                merged["longitude"].to_numpy(dtype=float),
            )
            merged["solar_zenith_angle"] = sza.astype(np.float32)
            merged["solar_zenith_deg"] = sza.astype(np.float32)
            merged["is_daytime"] = is_day.astype(np.float32)
            merged["is_night"] = (1.0 - is_day).astype(np.float32)

            time_feats = compute_cyclical_time_features(merged["timestamp_utc"])
            for col in ("hour_sin", "hour_cos", "day_of_year_sin", "day_of_year_cos", "month_sin", "month_cos"):
                if col in time_feats:
                    merged[col] = time_feats[col].to_numpy(dtype=np.float32)

            # 5. Cross-month continuous temporal rates
            if prev_tail is None:
                prev_tail = _load_previous_month_tail(paths, pol, year, month)
            merged = compute_cross_month_temporal_rates(merged, prev_tail_df=prev_tail, max_dt_hours=24.0)

            # Capture tail for next month
            tail_cols = [c for c in ["station_code", "timestamp_utc", "bt_b13", "btd_15_13"] if c in merged.columns]
            prev_tail = (
                merged[tail_cols]
                .sort_values(["station_code", "timestamp_utc"])
                .groupby("station_code", as_index=False)
                .tail(1)
                .reset_index(drop=True)
            )
            prev_ym = (year, month)

            # 6. Apply daytime B07 solar correction for standalone Phase 4 readability
            # (Note: Phase 5 PhysicsFallbackImputer resets btd_13_07 = bt_b13 - bt_b07 and
            # then re-applies apply_solar_correction_to_btd13_07 ONCE so it is never double-applied.)
            merged = apply_solar_correction_to_btd13_07(merged)

            # 7. Align key columns
            merged["timestamp"] = merged["timestamp_utc"]
            merged["lat"] = merged["latitude"].astype(np.float32)
            merged["lon"] = merged["longitude"].astype(np.float32)
            merged["grid_id"] = merged["station_code"].astype(str)
            if "cloud_occluded_flag" not in merged.columns:
                b13 = pd.to_numeric(merged["bt_b13"], errors="coerce")
                merged["cloud_occluded_flag"] = (b13.isna() | (b13 < 260.0)).astype(np.int32)

            atomic_write_parquet(merged, out_path)
            p_cov = float(merged["pressure_mean_surround"].notna().mean()) if "pressure_mean_surround" in merged.columns else 0.0
            logger.info(
                "[Phase 4 | %s] Saved %s | rows=%d | stations=%d | weather_cov=%.1f%%",
                mk, out_path.name, len(merged), merged["station_code"].nunique(), p_cov * 100.0,
            )
            manifest.record(
                "phase4_features", mk, "completed", out_path,
                rows=len(merged),
                stations=int(merged["station_code"].nunique()),
                extra={"weather_coverage": round(p_cov, 4)},
            )
            del merged
            gc.collect()


# ==============================================================================
# PHASE 5: ASSEMBLE PER-YEAR + UNIFIED 2020-2026 MATRIX + AUDIT REPORT
# ==============================================================================

def _refresh_existing_matrix_with_ecmwf(
    existing_df: pd.DataFrame,
    paths: Dict[str, Path],
    weather_max_radius_km: float = 150.0,
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Replaces weather columns of the existing 2024-2026 matrix (IN MEMORY ONLY) using
    Phase 3 monthly ECMWF IFS weather files so 2020-2023 and 2024-2026 share one identical
    physical weather distribution.
    """
    df = existing_df.copy()
    ts_col = "timestamp_utc" if "timestamp_utc" in df.columns else "timestamp"
    df["timestamp_utc"] = normalize_utc_naive(df[ts_col])
    if "station_code" not in df.columns:
        skey = next((c for c in ("location_id", "grid_id") if c in df.columns), None)
        df["station_code"] = df[skey].astype(str) if skey else "UNKNOWN"
    else:
        df["station_code"] = df["station_code"].astype(str)

    if "latitude" not in df.columns and "lat" in df.columns:
        df["latitude"] = pd.to_numeric(df["lat"], errors="coerce")
    if "longitude" not in df.columns and "lon" in df.columns:
        df["longitude"] = pd.to_numeric(df["lon"], errors="coerce")

    df["_ym"] = df["timestamp_utc"].dt.strftime("%Y-%m")
    refreshed_parts: List[pd.DataFrame] = []
    months_refreshed = 0
    months_kept_original = 0

    for ym, grp in df.groupby("_ym", sort=True):
        try:
            y_str, m_str = str(ym).split("-")
            y_int, m_int = int(y_str), int(m_str)
        except Exception:
            refreshed_parts.append(grp.drop(columns=["_ym"]))
            months_kept_original += 1
            continue

        w_path = weather_month_path(paths, y_int, m_int)
        if w_path.exists() and w_path.stat().st_size > 0:
            w_df = pd.read_parquet(w_path)
            part = compute_directional_weather_features(
                grp.drop(columns=["_ym"]),
                w_df,
                exclusion_radius_km=2.0,
                max_search_radius_km=weather_max_radius_km,
            )
            del w_df
            refreshed_parts.append(part)
            months_refreshed += 1
        else:
            refreshed_parts.append(grp.drop(columns=["_ym"]))
            months_kept_original += 1
        gc.collect()

    out = pd.concat(refreshed_parts, ignore_index=True) if refreshed_parts else df.drop(columns=["_ym"])
    info = {
        "existing_rows": int(len(out)),
        "months_refreshed_with_ecmwf": int(months_refreshed),
        "months_kept_original_weather": int(months_kept_original),
    }
    return out, info


def _build_audit_report(
    combined: pd.DataFrame,
    pol: str,
    split_date: str,
    imputer_fit_rows: int,
    weather_refresh_info: Dict[str, Any],
    out_matrix_path: Path,
) -> Dict[str, Any]:
    """Generates comprehensive coverage, provider, weather, and H08-vs-H09 continuity diagnostics."""
    tgt_col = f"observed_{pol}"
    ts = normalize_utc_naive(combined["timestamp_utc"])
    years = ts.dt.year

    per_year: Dict[str, Any] = {}
    for y, grp in combined.groupby(years, sort=True):
        if pd.isna(y):
            continue
        y_key = str(int(y))
        tgt = pd.to_numeric(grp[tgt_col], errors="coerce") if tgt_col in grp.columns else pd.Series(dtype=float)
        prov_counts = (
            {str(k): int(v) for k, v in grp["provider"].astype(str).value_counts().to_dict().items()}
            if "provider" in grp.columns
            else {}
        )
        per_year[y_key] = {
            "rows": int(len(grp)),
            "stations": int(grp["station_code"].nunique()) if "station_code" in grp.columns else 0,
            "months_present": sorted(int(m) for m in normalize_utc_naive(grp["timestamp_utc"]).dt.month.dropna().unique()),
            "providers": prov_counts,
            "target_mean": round(float(tgt.mean()), 3) if tgt.notna().any() else None,
            "target_median": round(float(tgt.median()), 3) if tgt.notna().any() else None,
            "target_p95": round(float(tgt.quantile(0.95)), 3) if tgt.notna().any() else None,
            "imputed_rate": round(float(grp["imputed_flag"].mean()), 4) if "imputed_flag" in grp.columns else None,
            "cloud_occluded_rate": round(float(grp["cloud_occluded_flag"].mean()), 4) if "cloud_occluded_flag" in grp.columns else None,
        }

    # Himawari-8 vs Himawari-9 radiometric continuity audit
    h08_mask = ts < HIMAWARI_9_SWITCHOVER_UTC
    h09_mask = ts >= HIMAWARI_9_SWITCHOVER_UTC
    sat_check_cols = [c for c in ("bt_b07", "bt_b10", "bt_b11", "bt_b13", "bt_b15", "btd_15_13") if c in combined.columns]
    h08_vs_h09: Dict[str, Any] = {
        "switchover_utc": str(HIMAWARI_9_SWITCHOVER_UTC),
        "h08_rows": int(h08_mask.sum()),
        "h09_rows": int(h09_mask.sum()),
        "bands": {},
    }
    for col in sat_check_cols:
        s8 = pd.to_numeric(combined.loc[h08_mask, col], errors="coerce")
        s9 = pd.to_numeric(combined.loc[h09_mask, col], errors="coerce")
        m8 = float(s8.mean()) if s8.notna().any() else None
        m9 = float(s9.mean()) if s9.notna().any() else None
        h08_vs_h09["bands"][col] = {
            "h08_mean": round(m8, 3) if m8 is not None else None,
            "h08_std": round(float(s8.std()), 3) if s8.notna().any() else None,
            "h09_mean": round(m9, 3) if m9 is not None else None,
            "h09_std": round(float(s9.std()), 3) if s9.notna().any() else None,
            "delta_h09_minus_h08": round(m9 - m8, 3) if (m8 is not None and m9 is not None) else None,
        }

    # Feature completeness check
    present_full = [c for c in FULL_MULTIMODAL_COLUMNS if c in combined.columns]
    missing_full = [c for c in FULL_MULTIMODAL_COLUMNS if c not in combined.columns]
    nan_cols = {
        c: int(combined[c].isna().sum())
        for c in present_full
        if int(combined[c].isna().sum()) > 0
    }

    split_dt = pd.to_datetime(split_date, utc=True)
    ts_utc = pd.to_datetime(ts, utc=True)
    oot_rows = int((ts_utc >= split_dt).sum())

    weather_sources = (
        {str(k): int(v) for k, v in combined["weather_source"].fillna("legacy_or_missing").value_counts().to_dict().items()}
        if "weather_source" in combined.columns
        else {}
    )

    return {
        "pollutant": pol,
        "output_matrix": str(out_matrix_path),
        "total_rows": int(len(combined)),
        "total_stations": int(combined["station_code"].nunique()) if "station_code" in combined.columns else 0,
        "date_min_utc": str(ts.min()) if len(ts) else None,
        "date_max_utc": str(ts.max()) if len(ts) else None,
        "anti_leakage": {
            "split_date": split_date,
            "imputer_fit_rows": int(imputer_fit_rows),
            "oot_test_rows": oot_rows,
            "target_in_features": bool(tgt_col in FULL_MULTIMODAL_COLUMNS),
        },
        "schema_check": {
            "full_multimodal_expected": len(FULL_MULTIMODAL_COLUMNS),
            "full_multimodal_present": len(present_full),
            "missing_columns": missing_full,
            "remaining_nan_columns": nan_cols,
        },
        "weather_unification": {
            **weather_refresh_info,
            "weather_sources": weather_sources,
        },
        "per_year": per_year,
        "himawari8_vs_himawari9": h08_vs_h09,
    }


def _write_audit_markdown(report: Dict[str, Any], md_path: Path) -> None:
    lines = [
        f"# Historical Dataset Expansion Audit ({report['pollutant'].upper()})",
        "",
        f"- **Output Matrix**: `{report['output_matrix']}`",
        f"- **Total Rows**: `{report['total_rows']:,}` across `{report['total_stations']}` unique stations",
        f"- **Date Range (UTC)**: `{report['date_min_utc']}` → `{report['date_max_utc']}`",
        f"- **Anti-Leakage Split**: Imputer fit strictly on `< {report['anti_leakage']['split_date']}` "
        f"(`{report['anti_leakage']['imputer_fit_rows']:,}` train rows; `{report['anti_leakage']['oot_test_rows']:,}` OOT rows)",
        f"- **Schema Completeness**: `{report['schema_check']['full_multimodal_present']}/"
        f"{report['schema_check']['full_multimodal_expected']}` `FULL_MULTIMODAL_COLUMNS` present, "
        f"`{len(report['schema_check']['remaining_nan_columns'])}` columns with NaNs",
        "",
        "## Per-Year Coverage",
        "",
        "| Year | Rows | Stations | Months | Mean Target | Median | P95 | Imputed % | Cloud % |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for y_key, info in sorted(report["per_year"].items()):
        imp_pct = f"{info['imputed_rate'] * 100:.1f}%" if info["imputed_rate"] is not None else "-"
        cld_pct = f"{info['cloud_occluded_rate'] * 100:.1f}%" if info["cloud_occluded_rate"] is not None else "-"
        lines.append(
            f"| {y_key} | {info['rows']:,} | {info['stations']} | {len(info['months_present'])} | "
            f"{info['target_mean']} | {info['target_median']} | {info['target_p95']} | {imp_pct} | {cld_pct} |"
        )

    lines.extend([
        "",
        "## Weather Unification (W3: Open-Meteo ECMWF IFS)",
        "",
        f"- Existing 2024-2026 months refreshed with ECMWF IFS: `{report['weather_unification'].get('months_refreshed_with_ecmwf', 0)}`",
        f"- Existing 2024-2026 months kept original weather: `{report['weather_unification'].get('months_kept_original_weather', 0)}`",
        f"- `weather_source` breakdown: `{report['weather_unification'].get('weather_sources', {})}`",
        "",
        "## Himawari-8 vs Himawari-9 Radiometric Continuity Check",
        "",
        f"- Switchover UTC: `{report['himawari8_vs_himawari9']['switchover_utc']}` "
        f"(H08 rows: `{report['himawari8_vs_himawari9']['h08_rows']:,}`, H09 rows: `{report['himawari8_vs_himawari9']['h09_rows']:,}`)",
        "",
        "| Band / BTD | H08 Mean (K) | H08 Std | H09 Mean (K) | H09 Std | Delta (H09 - H08) |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for b, stats in report["himawari8_vs_himawari9"]["bands"].items():
        lines.append(
            f"| `{b}` | {stats['h08_mean']} | {stats['h08_std']} | "
            f"{stats['h09_mean']} | {stats['h09_std']} | {stats['delta_h09_minus_h08']} |"
        )

    md_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = md_path.with_name(md_path.name + ".tmp")
    tmp_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    os.replace(tmp_path, md_path)


def _backfill_missing_providers(df: pd.DataFrame) -> pd.DataFrame:
    """Fills any missing/Unknown provider labels from OpenAQ Thailand station catalog."""
    if df.empty or "station_code" not in df.columns:
        return df
    out = df.copy()
    try:
        loader = OpenAQLoader(target_dir=TARGET_DIR, metadata_dir=METADATA_DIR)
        cat = loader.get_thailand_stations(region="all", provider=None)
        if not cat.empty and {"station_code", "provider"}.issubset(cat.columns):
            pmap = dict(zip(cat["station_code"].astype(str), cat["provider"].astype(str)))
            if "provider" not in out.columns:
                out["provider"] = out["station_code"].astype(str).map(pmap)
            else:
                cur = out["provider"].astype(str).str.strip()
                bad = out["provider"].isna() | cur.str.lower().isin({"", "none", "nan", "unknown"})
                if bool(bad.any()):
                    out.loc[bad, "provider"] = out.loc[bad, "station_code"].astype(str).map(pmap)
    except Exception as exc:
        logger.debug("Provider backfill skipped: %s", exc)
    return out


def run_phase5_assemble(
    paths: Dict[str, Path],
    manifest: ExpansionManifest,
    years: Sequence[int],
    months: Sequence[int],
    pollutant: str = "pm25",
    split_date: str = "2026-01-01",
    existing_matrix_path: Optional[Path] = None,
    merge_existing: bool = True,
    refresh_existing_weather: bool = True,
    master_grid_path: Optional[Path] = None,
    weather_max_radius_km: float = 150.0,
    dry_run: bool = False,
    auto_backup: bool = True,
    backup_dir: Optional[Path] = None,
    promote: bool = False,
) -> Optional[Path]:
    """
    Phase 5: Assembles Phase 4 monthly features into:
      - Verified SHA-256 backup of existing `unified_<pol>_matrix.parquet` (auto_backup=True)
      - Standalone per-year files (`05_assembled/matrix_<pol>_<YYYY>.parquet`)
      - Merged multi-year matrix (`05_assembled/unified_<pol>_matrix_2020_2026.parquet`)
      - Audit reports (`expansion_audit_report_<pol>.json` and `.md`)
      - Optional `--promote`: atomically swaps `unified_<pol>_matrix_2020_2026.parquet` into
        `features/unified_<pol>_matrix.parquet` (ONLY after backup verification succeeds) so
        all existing training scripts immediately use the 2020-2026 dataset.
    """
    pol = pollutant.lower()
    out_dir = paths["assembled"]
    out_dir.mkdir(parents=True, exist_ok=True)
    resolved_backup_dir = (
        Path(backup_dir)
        if backup_dir is not None
        else ((existing_matrix_path.parent / "backups") if existing_matrix_path is not None else (FEATURES_DIR / "backups"))
    )

    # Collect available Phase 4 monthly feature files
    monthly_files: List[Tuple[int, int, Path]] = []
    for y in sorted(years):
        for m in sorted(months):
            p = features_month_path(paths, pol, y, m)
            if p.exists() and p.stat().st_size > 0:
                monthly_files.append((y, m, p))

    logger.info(
        "=== PHASE 5: Assemble & Train-Only Impute | monthly_files=%d | merge_existing=%s | split_date=%s | promote=%s ===",
        len(monthly_files), merge_existing, split_date, promote,
    )
    if not monthly_files and not (merge_existing and existing_matrix_path and existing_matrix_path.exists()):
        raise RuntimeError("No Phase 4 monthly feature files (and no existing matrix) found to assemble.")

    out_unified = out_dir / f"unified_{pol}_matrix_2020_2026.parquet"
    if dry_run:
        logger.info("[Phase 5] DRY RUN -> would assemble %d monthly files + existing=%s -> %s (promote=%s)",
                    len(monthly_files), existing_matrix_path, out_unified, promote)
        return out_unified

    # 0. Automatic verified backup of the existing 2024-2026 matrix BEFORE anything else
    # (Skip if active file is already byte-identical to a previously promoted out_unified)
    backup_path: Optional[Path] = None
    if auto_backup and existing_matrix_path is not None and existing_matrix_path.exists():
        already_promoted = (
            out_unified.exists()
            and out_unified.stat().st_size == existing_matrix_path.stat().st_size
            and _sha256_file(out_unified) == _sha256_file(existing_matrix_path)
        )
        if not already_promoted:
            backup_path = backup_existing_matrix(existing_matrix_path, backup_dir=resolved_backup_dir, pollutant=pol)
        else:
            logger.info("[Backup] Active matrix is already identical to %s; keeping original pre-expansion backup intact.", out_unified.name)

    # 1. Load historical monthly feature frames
    hist_frames: List[pd.DataFrame] = []
    for y, m, p in monthly_files:
        df_m = pd.read_parquet(p)
        if not df_m.empty:
            hist_frames.append(df_m)
    hist_df = pd.concat(hist_frames, ignore_index=True) if hist_frames else pd.DataFrame()
    del hist_frames
    gc.collect()

    # 2. Load & optionally ECMWF-refresh existing 2024-2026 matrix (NON-DESTRUCTIVE!)
    weather_refresh_info: Dict[str, Any] = {
        "existing_rows": 0,
        "months_refreshed_with_ecmwf": 0,
        "months_kept_original_weather": 0,
    }
    existing_df = pd.DataFrame()
    if merge_existing and existing_matrix_path is not None and existing_matrix_path.exists():
        logger.info("[Phase 5] Loading existing matrix (read-only): %s", existing_matrix_path)
        existing_raw = pd.read_parquet(existing_matrix_path)
        if refresh_existing_weather:
            existing_df, weather_refresh_info = _refresh_existing_matrix_with_ecmwf(
                existing_raw, paths, weather_max_radius_km=weather_max_radius_km
            )
            logger.info(
                "[Phase 5] Existing 2024-2026 weather unification: refreshed=%d months, kept_original=%d months",
                weather_refresh_info["months_refreshed_with_ecmwf"],
                weather_refresh_info["months_kept_original_weather"],
            )
        else:
            existing_df = existing_raw
            weather_refresh_info["existing_rows"] = int(len(existing_df))
        del existing_raw

        # Ensure TPI/relief exist on existing matrix if missing or all-zero
        if not existing_df.empty and (
            "tpi_index" not in existing_df.columns
            or existing_df["tpi_index"].isna().all()
            or (pd.to_numeric(existing_df["tpi_index"], errors="coerce").fillna(0.0) == 0.0).all()
        ):
            topo_attacher = MasterGridTopographyAttacher(master_grid_path=master_grid_path)
            if topo_attacher.grid_df is not None:
                existing_df = topo_attacher.attach(existing_df)
        gc.collect()

    # 3. Concatenate historical + existing, normalize timestamps & deduplicate
    frames_to_merge = [f for f in (hist_df, existing_df) if not f.empty]
    del hist_df, existing_df
    combined = pd.concat(frames_to_merge, ignore_index=True, sort=False)
    del frames_to_merge
    gc.collect()

    ts_col = "timestamp_utc" if "timestamp_utc" in combined.columns else "timestamp"
    combined["timestamp_utc"] = normalize_utc_naive(combined[ts_col])
    combined["timestamp"] = combined["timestamp_utc"]
    if "station_code" not in combined.columns:
        skey = next((c for c in ("location_id", "grid_id") if c in combined.columns), None)
        combined["station_code"] = combined[skey].astype(str) if skey else "UNKNOWN"
    else:
        combined["station_code"] = combined["station_code"].astype(str)

    combined = (
        combined.dropna(subset=["timestamp_utc"])
        .drop_duplicates(subset=["station_code", "timestamp_utc"], keep="last")
        .sort_values(["station_code", "timestamp_utc"])
        .reset_index(drop=True)
    )

    # 4. Seam repair for cross-year boundary temporal dynamics (e.g. 2023-12-31 -> 2024-01-01)
    if "bt_b13" in combined.columns and "btd_15_13" in combined.columns:
        dt_h = combined.groupby("station_code")["timestamp_utc"].diff().dt.total_seconds() / 3600.0
        valid_cadence = (dt_h > 0.0) & (dt_h <= 24.0)
        d_bt13 = combined.groupby("station_code")["bt_b13"].diff()
        d_btd = combined.groupby("station_code")["btd_15_13"].diff()
        can_fill = valid_cadence & d_bt13.notna() & d_btd.notna()
        if "temporal_delta_valid" in combined.columns:
            needs_fill = (combined["temporal_delta_valid"].fillna(0) == 0) & can_fill
        else:
            needs_fill = can_fill
            combined["temporal_delta_valid"] = np.float32(0.0)
        if bool(needs_fill.any()):
            combined.loc[needs_fill, "delta_bt13_rate_per_hour"] = (d_bt13[needs_fill] / dt_h[needs_fill]).astype(np.float32)
            combined.loc[needs_fill, "delta_btd15_13_rate_per_hour"] = (d_btd[needs_fill] / dt_h[needs_fill]).astype(np.float32)
            combined.loc[needs_fill, "temporal_delta_valid"] = np.float32(1.0)

    # 5. Strict Anti-Leakage Train-Only Imputation (fit strictly on < split_date)
    split_dt = pd.to_datetime(split_date, utc=True)
    ts_utc = pd.to_datetime(combined["timestamp_utc"], utc=True)
    train_mask = ts_utc < split_dt
    imputer = PhysicsFallbackImputer()
    if bool(train_mask.any()):
        imputer.fit(combined.loc[train_mask])
        imputer_fit_rows = int(train_mask.sum())
    else:
        imputer.fit(combined)
        imputer_fit_rows = int(len(combined))
        logger.warning("[Phase 5] No rows before split_date=%s; imputer fit on all %d rows.", split_date, imputer_fit_rows)

    combined = imputer.transform(combined)

    # Re-apply daytime B07 solar correction ONCE right after PhysicsFallbackImputer
    # (PhysicsFallbackImputer.impute_features recalculates raw btd_13_07 = bt_b13 - bt_b07).
    combined = apply_solar_correction_to_btd13_07(combined)
    # Attach deterministic zero-leakage ECMWF derived physics features (dewpoint_depression, bt13_minus_t2m)
    combined = attach_ecmwf_derived_features(combined)

    # Guarantee key columns alignment + backfill missing provider labels from OpenAQ catalog
    if "lat" not in combined.columns and "latitude" in combined.columns:
        combined["lat"] = pd.to_numeric(combined["latitude"], errors="coerce").astype(np.float32)
    if "lon" not in combined.columns and "longitude" in combined.columns:
        combined["lon"] = pd.to_numeric(combined["longitude"], errors="coerce").astype(np.float32)
    if "grid_id" not in combined.columns:
        combined["grid_id"] = combined["station_code"].astype(str)
    combined = _backfill_missing_providers(combined)

    # 6. Export standalone per-year matrices (for requested historical years) + unified 2020-2026 matrix
    year_series = combined["timestamp_utc"].dt.year
    for y in sorted(years):
        sub_y = combined[year_series == int(y)].reset_index(drop=True)
        if not sub_y.empty:
            y_path = out_dir / f"matrix_{pol}_{int(y):04d}.parquet"
            atomic_write_parquet(sub_y, y_path)
            logger.info("[Phase 5] Saved per-year matrix %s (%d rows, %d stations)",
                        y_path.name, len(sub_y), sub_y["station_code"].nunique())
            manifest.record(
                "phase5_assembled", f"year_{int(y):04d}", "completed", y_path,
                rows=len(sub_y), stations=int(sub_y["station_code"].nunique()),
            )
        del sub_y

    atomic_write_parquet(combined, out_unified)
    logger.info("[Phase 5] Saved unified matrix %s (%d rows, %d stations)",
                out_unified, len(combined), combined["station_code"].nunique())

    # 6b. Optional safe promotion into active `features/unified_<pol>_matrix.parquet`
    promote_info: Dict[str, Any] = {
        "promoted": False,
        "backup_path": str(backup_path) if backup_path else None,
        "active_path": str(existing_matrix_path) if existing_matrix_path else None,
    }
    if promote and existing_matrix_path is not None:
        promote_info = promote_unified_matrix(
            assembled_path=out_unified,
            active_target_path=existing_matrix_path,
            backup_dir=resolved_backup_dir,
            pollutant=pol,
        )

    manifest.record(
        "phase5_assembled", "unified_2020_2026", "completed", out_unified,
        rows=len(combined), stations=int(combined["station_code"].nunique()),
        extra={
            "split_date": split_date,
            "imputer_fit_rows": imputer_fit_rows,
            "backup_path": promote_info.get("backup_path"),
            "promoted": bool(promote_info.get("promoted", False)),
        },
    )

    # 7. Write Audit Reports (JSON + Markdown)
    audit = _build_audit_report(
        combined=combined,
        pol=pol,
        split_date=split_date,
        imputer_fit_rows=imputer_fit_rows,
        weather_refresh_info=weather_refresh_info,
        out_matrix_path=out_unified,
    )
    audit["backup_and_promotion"] = promote_info
    audit_json = out_dir / f"expansion_audit_report_{pol}.json"
    tmp_json = audit_json.with_name(audit_json.name + ".tmp")
    with open(tmp_json, "w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2, default=str)
    os.replace(tmp_json, audit_json)

    audit_md = out_dir / f"expansion_audit_report_{pol}.md"
    _write_audit_markdown(audit, audit_md)
    logger.info("[Phase 5] Wrote audit reports: %s & %s", audit_json.name, audit_md.name)

    del combined
    gc.collect()
    return out_unified


# ==============================================================================
# STATUS DASHBOARD (--phase status)
# ==============================================================================

def print_status_report(
    paths: Dict[str, Path],
    manifest: ExpansionManifest,
    years: Sequence[int],
    weather_years: Sequence[int],
    months: Sequence[int],
    pollutant: str,
    unavailable: Optional[UnavailableRegistry] = None,
    existing_matrix_path: Optional[Path] = None,
    backup_dir: Optional[Path] = None,
) -> None:
    """Prints an offline progress matrix across all 5 phases by inspecting disk + manifest + unavailable registry."""
    pol = pollutant.lower()
    print(f"\n=== Historical Expansion Status ({pol.upper()}) ===")
    print(f"Expansion Dir    : {paths['root']}")
    print(f"Manifest File    : {paths['manifest']}")
    print(f"Unavailable List : {paths['unavailable']}\n")

    def _mark(phase_key: str, y: int, m: int, p: Path, partial: Optional[Path] = None) -> str:
        if p.exists() and p.stat().st_size > 0:
            return "OK"
        if partial is not None and partial.exists() and partial.stat().st_size > 0:
            return ".."
        if unavailable is not None and unavailable.is_month_unavailable(phase_key, month_key(y, m)):
            return "NA"
        return "--"

    header = "Year | " + " ".join(f"{m:02d}" for m in months) + " | Done  NA"
    sep = "-----+" + "---" * len(months) + "+---------"

    phase_specs = [
        ("Phase 1: Ground Truth (01_ground_truth)", "phase1_gt", years, lambda y, m: (gt_month_path(paths, pol, y, m), None)),
        ("Phase 2: Himawari IR + Textures (02_satellite_ir)", "phase2_sat", years,
         lambda y, m: (sat_month_path(paths, y, m), sat_month_path(paths, y, m).with_name(sat_month_path(paths, y, m).stem + ".partial.parquet"))),
        ("Phase 3: Open-Meteo ECMWF IFS (03_weather_ecmwf)", "phase3_weather", weather_years,
         lambda y, m: (weather_month_path(paths, y, m), weather_month_path(paths, y, m).with_name(weather_month_path(paths, y, m).stem + ".partial.parquet"))),
        ("Phase 4: Monthly Features (04_monthly_features)", "phase4_features", years, lambda y, m: (features_month_path(paths, pol, y, m), None)),
    ]

    for title, pkey, y_list, path_fn in phase_specs:
        print(title)
        print(header)
        print(sep)
        for y in y_list:
            marks = []
            done = 0
            na_cnt = 0
            for m in months:
                p, partial = path_fn(y, m)
                mk_str = _mark(pkey, y, m, p, partial)
                if mk_str == "OK":
                    done += 1
                elif mk_str == "NA":
                    na_cnt += 1
                marks.append(mk_str)
            print(f"{y:4d} | " + " ".join(marks) + f" | {done:2d}/{len(months):<2d} {na_cnt:2d}")
        print()

    if unavailable is not None:
        u_counts = unavailable.summary_counts()
        print("Confirmed Unavailable / Pending-Retry Summary:")
        print(f"  Phase 1 empty months (auto-skipped)          : {u_counts['phase1_gt_empty_months']}")
        print(f"  Phase 2 empty months (auto-skipped)          : {u_counts['phase2_sat_empty_months']}")
        print(f"  Phase 2 missing 3h timestamps (auto-skipped) : {u_counts['phase2_sat_missing_timestamps']}")
        print(f"  Phase 2 transient errors (will auto-retry)   : {u_counts['phase2_sat_transient_errors_pending_retry']}")
        print(f"  Phase 3 empty months (auto-skipped)          : {u_counts['phase3_weather_empty_months']}")
        if paths["unavailable_md"].exists():
            print(f"  Full missing list report                     : {paths['unavailable_md']}")
        print()

    print("Phase 5: Assembled Outputs & Active Training Matrix")
    for y in years:
        yp = paths["assembled"] / f"matrix_{pol}_{y:04d}.parquet"
        sz = f"{yp.stat().st_size / (1024 * 1024):.1f} MB" if yp.exists() else "missing"
        print(f"  matrix_{pol}_{y:04d}.parquet : {sz}")
    up = paths["assembled"] / f"unified_{pol}_matrix_2020_2026.parquet"
    usz = f"{up.stat().st_size / (1024 * 1024):.1f} MB" if up.exists() else "missing"
    print(f"  unified_{pol}_matrix_2020_2026.parquet : {usz}")
    if existing_matrix_path is not None:
        esz = f"{existing_matrix_path.stat().st_size / (1024 * 1024):.1f} MB" if existing_matrix_path.exists() else "missing"
        print(f"  Active training matrix ({existing_matrix_path.name}) : {esz}")
    if backup_dir is not None and Path(backup_dir).exists():
        bks = sorted(Path(backup_dir).glob(f"unified_{pol}_matrix_backup_*.parquet"), reverse=True)
        print(f"  Verified backups in {backup_dir} : {len(bks)}" + (f" (latest: {bks[0].name})" if bks else ""))
    print("  Legend: OK = saved | .. = partial/retryable | NA = confirmed missing on source (auto-skipped) | -- = pending\n")


# ==============================================================================
# CLI ENTRYPOINT
# ==============================================================================

def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="5-Phase Resumable Historical Dataset Expansion (2020-2023 + Unified ECMWF IFS 2020-2026)."
    )
    p.add_argument(
        "--phase",
        required=True,
        choices=["1", "2", "3", "4", "5", "auto", "all", "status", "rollback"],
        help=(
            "Phase to execute: 1=GT, 2=Satellite, 3=ECMWF Weather, 4=Monthly Features, 5=Assemble, "
            "auto=auto-check & continue pending work across Phases 1-5, all=same as auto, "
            "status=offline progress grid, rollback=restore latest backup to active training matrix."
        ),
    )
    p.add_argument("--dir-data", default=None, help="Override root data directory (sets DUST_DATA_DIR).")
    p.add_argument("--expansion-dir", default=None, help="Directory for monthly expansion workspace (default: <dir-data>/historical_expansion).")
    p.add_argument("--pollutant", default="pm25", choices=["pm25", "pm10"], help="Target pollutant (default: pm25).")
    p.add_argument("--years", default="2020,2021,2022,2023", help="Historical years for Phases 1,2,4,5 (default: 2020,2021,2022,2023).")
    p.add_argument("--weather-years", default="2020,2021,2022,2023,2024,2025,2026", help="Years for Phase 3 ECMWF IFS weather (default: 2020..2026).")
    p.add_argument("--months", default="1-12", help="Month filter, e.g. '1-12' or '1,2,3' (default: 1-12).")
    p.add_argument("--cadence-hours", type=int, default=3, help="Fixed temporal cadence in hours (default: 3).")
    p.add_argument("--segments", default="3,4,5", help="Himawari-8/9 nationwide segments (default: 3,4,5).")
    p.add_argument("--provider", default="all", help="OpenAQ provider filter for Phase 1 ('all', 'Air4Thai', 'AirGradient'; default: all).")
    p.add_argument("--region", default="all", help="Thailand region filter for Phase 1 (default: all).")
    p.add_argument("--gt-workers", type=int, default=6, help="Parallel station workers for Phase 1 OpenAQ S3 fetch (default: 6).")
    p.add_argument("--s3-workers", type=int, default=4, help="Per-station S3 download threads in Phase 1 (default: 4).")
    p.add_argument("--s3-only", action="store_true", help="Phase 1: use anonymous AWS S3 archive only (skip OpenAQ API v3 gap backfill).")
    p.add_argument("--checkpoint-interval", type=int, default=20, help="Phase 2 intra-month checkpoint interval in snapshots (default: 20).")
    p.add_argument("--sat-prefetch", type=int, default=2, help="Phase 2 async background prefetch depth in timestamps (0=sequential, default: 2).")
    p.add_argument("--full-month-grid", action="store_true", help="Phase 2: extract every 3h UTC slot in the month instead of target-driven GT dates.")
    p.add_argument("--weather-batch-size", type=int, default=15, help="Phase 3 stations per Open-Meteo HTTP request (default: 15).")
    p.add_argument("--weather-delay-sec", type=float, default=1.2, help="Phase 3 polite delay between Open-Meteo requests in seconds (default: 1.2).")
    p.add_argument("--weather-checkpoint-batches", type=int, default=5, help="Phase 3 intra-year disk checkpoint interval in station batches (1=every batch, default: 5).")
    p.add_argument("--weather-max-radius-km", type=float, default=150.0, help="Phase 4/5 max neighbor radius (km) for 4-directional weather gradients (default: 150.0).")
    p.add_argument("--master-grid", default=None, help="Path to thailand_2km_master_grid.parquet (optional override).")
    p.add_argument("--existing-matrix", default=None, help="Existing 2024-2026 unified matrix parquet (default: <dir-data>/features/unified_<pol>_matrix.parquet).")
    p.add_argument("--backup-dir", default=None, help="Directory for verified backups of existing unified matrix (default: <dir-data>/features/backups).")
    p.add_argument("--no-auto-backup", action="store_true", help="Disable automatic SHA-256 backup of existing matrix in Phase 5 (ignored if --promote is set).")
    p.add_argument("--promote", action="store_true", help="Phase 5 / auto: backup existing matrix then atomically promote unified 2020-2026 matrix to active features/unified_<pol>_matrix.parquet.")
    p.add_argument("--no-merge-existing", action="store_true", help="Phase 5: assemble only historical 2020-2023 without merging existing 2024-2026 matrix.")
    p.add_argument("--no-refresh-existing-weather", action="store_true", help="Phase 5: keep original weather columns on existing 2024-2026 matrix instead of replacing with Phase 3 ECMWF IFS.")
    p.add_argument("--split-date", default="2026-01-01", help="Phase 5 strict train/OOT cutoff for PhysicsFallbackImputer fit (default: 2026-01-01).")
    p.add_argument("--retry-unavailable", action="store_true", help="Re-check months/timestamps previously recorded in unavailable_<pol>.json.")
    p.add_argument("--no-resume", action="store_true", help="Force re-running already completed months.")
    p.add_argument("--dry-run", action="store_true", help="Plan and log what would run without downloading or writing.")
    p.add_argument("--log-level", default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    return p


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=getattr(logging, args.log_level),
        format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    pol = args.pollutant.lower()
    years = parse_int_list(args.years)
    weather_years = parse_int_list(args.weather_years)
    months = parse_int_list(args.months)
    segments = parse_int_list(args.segments)
    resume = not args.no_resume

    for m in months:
        if m < 1 or m > 12:
            raise ValueError(f"Month out of range [1, 12]: {m}")

    exp_dir = Path(args.expansion_dir) if args.expansion_dir else (DATA_DIR / "historical_expansion")
    paths = get_phase_paths(exp_dir, pol)
    manifest = ExpansionManifest(paths["manifest"], pollutant=pol)
    unavailable = UnavailableRegistry(paths["unavailable"], paths["unavailable_md"], pollutant=pol)

    existing_matrix_path = (
        Path(args.existing_matrix)
        if args.existing_matrix
        else (FEATURES_DIR / f"unified_{pol}_matrix.parquet")
    )
    backup_dir = Path(args.backup_dir) if args.backup_dir else (existing_matrix_path.parent / "backups")
    master_grid_path = Path(args.master_grid) if args.master_grid else None

    if args.phase == "status":
        print_status_report(
            paths, manifest, years, weather_years, months, pol,
            unavailable=unavailable,
            existing_matrix_path=existing_matrix_path,
            backup_dir=backup_dir,
        )
        return 0

    if args.phase == "rollback":
        restored = rollback_active_matrix(
            active_target_path=existing_matrix_path,
            backup_dir=backup_dir,
            pollutant=pol,
        )
        print(f"Rolled back {existing_matrix_path} from verified backup: {restored}")
        return 0

    if args.phase in ("auto", "all"):
        print_status_report(
            paths, manifest, years, weather_years, months, pol,
            unavailable=unavailable,
            existing_matrix_path=existing_matrix_path,
            backup_dir=backup_dir,
        )
        phases_to_run = ["1", "2", "3", "4", "5"]
    else:
        phases_to_run = [args.phase]

    for ph in phases_to_run:
        if ph == "1":
            run_phase1_ground_truth(
                paths=paths,
                manifest=manifest,
                years=years,
                months=months,
                pollutant=pol,
                provider=args.provider,
                region=args.region,
                max_workers=args.gt_workers,
                s3_workers=args.s3_workers,
                s3_only=args.s3_only,
                resume=resume,
                dry_run=args.dry_run,
                unavailable=unavailable,
                retry_unavailable=args.retry_unavailable,
            )
        elif ph == "2":
            run_phase2_satellite(
                paths=paths,
                manifest=manifest,
                years=years,
                months=months,
                pollutant=pol,
                cadence_hours=args.cadence_hours,
                segments=segments,
                checkpoint_interval=args.checkpoint_interval,
                full_month_grid=args.full_month_grid,
                resume=resume,
                dry_run=args.dry_run,
                unavailable=unavailable,
                retry_unavailable=args.retry_unavailable,
                sat_prefetch=args.sat_prefetch,
            )
        elif ph == "3":
            run_phase3_weather(
                paths=paths,
                manifest=manifest,
                weather_years=weather_years,
                months=months,
                cadence_hours=args.cadence_hours,
                batch_size=args.weather_batch_size,
                request_delay_sec=args.weather_delay_sec,
                checkpoint_every_batches=args.weather_checkpoint_batches,
                existing_matrix_path=existing_matrix_path,
                resume=resume,
                dry_run=args.dry_run,
                unavailable=unavailable,
                retry_unavailable=args.retry_unavailable,
            )
        elif ph == "4":
            run_phase4_features(
                paths=paths,
                manifest=manifest,
                years=years,
                months=months,
                pollutant=pol,
                cadence_hours=args.cadence_hours,
                master_grid_path=master_grid_path,
                weather_max_radius_km=args.weather_max_radius_km,
                resume=resume,
                dry_run=args.dry_run,
            )
        elif ph == "5":
            run_phase5_assemble(
                paths=paths,
                manifest=manifest,
                years=years,
                months=months,
                pollutant=pol,
                split_date=args.split_date,
                existing_matrix_path=existing_matrix_path,
                merge_existing=not args.no_merge_existing,
                refresh_existing_weather=not args.no_refresh_existing_weather,
                master_grid_path=master_grid_path,
                weather_max_radius_km=args.weather_max_radius_km,
                dry_run=args.dry_run,
                auto_backup=(not args.no_auto_backup) or args.promote,
                backup_dir=backup_dir,
                promote=args.promote,
            )

    if args.phase in ("auto", "all"):
        print_status_report(
            paths, manifest, years, weather_years, months, pol,
            unavailable=unavailable,
            existing_matrix_path=existing_matrix_path,
            backup_dir=backup_dir,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
