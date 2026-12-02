"""
Standalone Regional & Per-Station Evaluation Report Generator
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Generates per-region (5 Thai geographic regions) and per-station (MAE, RMSE, R²,
Pearson r, Mean Bias, AQI Accuracy, High-Risk Recall, Day/Night MAE) reports
from saved DL OOT/OOF prediction parquets (`oot_preds.parquet`, `oof_preds.parquet`).

Reuses existing repository helpers:
  - `src.config.paths` for `--dir-data` / `--dir-output` resolution
  - `src.evaluation.spatial_cv.assign_thailand_region` & `REGION_LABELS_TH`
  - `src.models.dl.trainer.compute_full_slice_metrics` & `assign_day_night_mask`

Usage (Google Colab / Local):
  python scripts/generate_regional_station_reports.py \
      --dir-data /content/drive/MyDrive/dust_project/data \
      --dir-output /content/drive/MyDrive/dust_project/outputs \
      --pollutant pm25 \
      --split oot
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Early intercept for --dir-data / --dir-output BEFORE importing src.config.paths
for _i, _arg in enumerate(sys.argv):
    if _arg in ("--dir-data", "--data-dir") and _i + 1 < len(sys.argv):
        os.environ["DUST_DATA_DIR"] = str(Path(sys.argv[_i + 1]).resolve())
    elif _arg.startswith(("--dir-data=", "--data-dir=")):
        os.environ["DUST_DATA_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())
    elif _arg in ("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir") and _i + 1 < len(sys.argv):
        os.environ["DUST_OUTPUTS_DIR"] = str(Path(sys.argv[_i + 1]).resolve())
    elif _arg.startswith(("--dir-output=", "--output-dir=", "--dir-outputs=", "--outputs-dir=")):
        os.environ["DUST_OUTPUTS_DIR"] = str(Path(_arg.split("=", 1)[1]).resolve())

import numpy as np
import pandas as pd

import src.config.paths as _paths
from src.config.paths import configure_paths, get_models_dir, get_reports_dir
from src.evaluation.spatial_cv import REGION_LABELS_TH, THAILAND_REGIONS, assign_thailand_region
from src.models.dl.trainer import (
    assign_day_night_mask,
    compute_full_slice_metrics,
    resolve_matrix_path,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("RegionalStationReporter")

_EXP_DIR_RE = re.compile(
    r"^exp_(?P<res>[^_]+)_(?P<fs>pure_satellite|full)_(?P<prov>.+?)_(?P<regime>single24h|day|night)_(?P<pol>pm25|pm10)$"
)


def _fmt_num(val: Any, digits: int = 3) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "—"
    return f"{float(val):.{digits}f}"


def _load_station_lookup(
    pollutant: str,
    explicit_matrix: Optional[str],
) -> pd.DataFrame:
    """
    Builds a deduplicated station lookup table with columns:
      station_code, station_name, latitude, longitude, region, region_th
    Combines metadata CSV/Parquet in data/metadata with the unified feature matrix
    if available.
    """
    records: List[pd.DataFrame] = []
    data_dir = _paths.DATA_DIR
    meta_dir = _paths.METADATA_DIR

    meta_candidates = [
        meta_dir / "openaq_thailand_stations.parquet",
        meta_dir / "openaq_thailand_stations.csv",
        data_dir / "metadata" / "openaq_thailand_stations.parquet",
        data_dir / "metadata" / "openaq_thailand_stations.csv",
        PROJECT_ROOT / "data" / "metadata" / "openaq_thailand_stations.parquet",
        PROJECT_ROOT / "data" / "metadata" / "openaq_thailand_stations.csv",
    ]
    for path in meta_candidates:
        if not path.exists():
            continue
        try:
            df = pd.read_parquet(path) if path.suffix == ".parquet" else pd.read_csv(path)
            if "station_code" in df.columns:
                keep = [c for c in ("station_code", "station_name", "latitude", "longitude", "lat", "lon") if c in df.columns]
                records.append(df[keep].copy())
                logger.info("Loaded station metadata from %s (%d rows)", path, len(df))
        except Exception as exc:
            logger.warning("Failed reading station metadata %s: %s", path, exc)

    try:
        mat_path = resolve_matrix_path(pollutant, explicit_matrix)
        import pyarrow.parquet as pq

        schema_names = set(pq.read_schema(mat_path).names)
        cols = [
            c for c in ("station_code", "station_name", "latitude", "longitude", "lat", "lon", "region")
            if c in schema_names
        ]
        if "station_code" in cols:
            mdf = pd.read_parquet(mat_path, columns=cols).drop_duplicates(subset=["station_code"])
            records.append(mdf)
            logger.info("Loaded station coordinates from matrix %s (%d stations)", mat_path, len(mdf))
    except FileNotFoundError:
        if explicit_matrix:
            raise
        logger.info("Unified matrix not found; relying on metadata files for coordinates.")
    except Exception as exc:
        logger.warning("Could not read station metadata from matrix: %s", exc)

    if not records:
        return pd.DataFrame(columns=["station_code", "station_name", "latitude", "longitude", "region", "region_th"])

    merged = pd.concat(records, ignore_index=True)
    if "latitude" not in merged.columns and "lat" in merged.columns:
        merged["latitude"] = merged["lat"]
    elif "lat" in merged.columns:
        merged["latitude"] = merged["latitude"].fillna(merged["lat"])

    if "longitude" not in merged.columns and "lon" in merged.columns:
        merged["longitude"] = merged["lon"]
    elif "lon" in merged.columns:
        merged["longitude"] = merged["longitude"].fillna(merged["lon"])

    for col in ("station_name", "latitude", "longitude", "region"):
        if col not in merged.columns:
            merged[col] = np.nan

    merged["station_code"] = merged["station_code"].astype(str)
    merged = (
        merged.sort_values(by=["latitude", "longitude"], na_position="last")
        .drop_duplicates(subset=["station_code"], keep="first")
        .reset_index(drop=True)
    )

    regions: List[str] = []
    regions_th: List[str] = []
    for _, row in merged.iterrows():
        lat = row.get("latitude")
        lon = row.get("longitude")
        if pd.notna(lat) and pd.notna(lon):
            reg = assign_thailand_region(float(lat), float(lon))
        elif pd.notna(row.get("region")) and str(row.get("region")) in THAILAND_REGIONS:
            reg = str(row.get("region"))
        else:
            reg = "unknown"
        regions.append(reg)
        regions_th.append(REGION_LABELS_TH.get(reg, "ไม่ทราบภาค"))

    merged["region"] = regions
    merged["region_th"] = regions_th
    return merged[["station_code", "station_name", "latitude", "longitude", "region", "region_th"]]


def _parse_exp_metadata(exp_dir: Path, arch_key: str) -> Dict[str, str]:
    """Extracts feature_set, provider, regime, resolution from regime_summary.json or folder name."""
    summary_path = exp_dir / "regime_summary.json"
    if summary_path.exists():
        try:
            with open(summary_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return {
                "arch": arch_key,
                "feature_set": str(data.get("feature_set", "unknown")),
                "provider": str(data.get("provider", "Air4Thai")),
                "regime": str(data.get("regime", "unknown")),
                "resolution": str(data.get("resolution", "2km")),
            }
        except Exception:
            pass

    m = _EXP_DIR_RE.match(exp_dir.name)
    if m:
        return {
            "arch": arch_key,
            "feature_set": m.group("fs"),
            "provider": m.group("prov"),
            "regime": m.group("regime"),
            "resolution": m.group("res"),
        }
    return {
        "arch": arch_key,
        "feature_set": "unknown",
        "provider": "unknown",
        "regime": exp_dir.name,
        "resolution": "unknown",
    }


def _discover_prediction_Runs(
    models_root: Path,
    pollutant: str,
    model_filter: Optional[List[str]],
    splits: Sequence[str],
) -> List[Dict[str, Any]]:
    """Finds all saved OOT/OOF prediction parquets under <models_dir>/day_night_dl/."""
    dl_root = models_root / "day_night_dl"
    if not dl_root.exists():
        return []

    runs: List[Dict[str, Any]] = []
    for arch_dir in sorted(dl_root.iterdir()):
        if not arch_dir.is_dir():
            continue
        arch_key = arch_dir.name
        if model_filter and arch_key not in model_filter:
            continue

        # Collect both individual exp_* dirs and stitched day+night pairs
        grouped: Dict[Tuple[str, str, str], Dict[str, Path]] = {}
        for exp_dir in sorted(arch_dir.iterdir()):
            if not exp_dir.is_dir() or not exp_dir.name.startswith("exp_"):
                continue
            if not exp_dir.name.endswith(f"_{pollutant}"):
                continue
            meta = _parse_exp_metadata(exp_dir, arch_key)
            for sp in splits:
                pq_path = exp_dir / f"{sp}_preds.parquet"
                if not pq_path.exists():
                    continue
                runs.append({**meta, "split": sp, "paths": [pq_path]})
                if meta["regime"] in ("day", "night"):
                    key = (meta["feature_set"], meta["provider"], sp)
                    grouped.setdefault(key, {})[meta["regime"]] = pq_path

        # Add stitched day_night combined evaluation when both day & night parquets exist
        for (fs_name, prov, sp), regime_paths in sorted(grouped.items()):
            if "day" in regime_paths and "night" in regime_paths:
                runs.append(
                    {
                        "arch": arch_key,
                        "feature_set": fs_name,
                        "provider": prov,
                        "regime": "day_night_stitched",
                        "resolution": "2km",
                        "split": sp,
                        "paths": [regime_paths["day"], regime_paths["night"]],
                    }
                )
    return runs


def _load_and_enrich_predictions(
    paths: Sequence[Path],
    station_lookup: pd.DataFrame,
) -> pd.DataFrame:
    frames = [pd.read_parquet(p) for p in paths]
    df = pd.concat(frames, ignore_index=True) if len(frames) > 1 else frames[0]
    if df.empty or "y_true" not in df.columns or "y_pred" not in df.columns:
        return pd.DataFrame()

    df = df.copy()
    if "station_code" not in df.columns:
        df["station_code"] = "UNKNOWN"
    df["station_code"] = df["station_code"].astype(str)

    if not station_lookup.empty:
        df = df.merge(station_lookup, on="station_code", how="left")
    else:
        df["station_name"] = np.nan
        df["latitude"] = np.nan
        df["longitude"] = np.nan
        df["region"] = "unknown"
        df["region_th"] = "ไม่ทราบภาค"

    df["region"] = df["region"].fillna("unknown")
    df["region_th"] = df["region_th"].fillna("ไม่ทราบภาค")

    if "timestamp_utc" in df.columns or "timestamp" in df.columns:
        df["is_day"] = assign_day_night_mask(df)
    else:
        df["is_day"] = np.nan

    return df


def _evaluate_run(
    run: Dict[str, Any],
    df: pd.DataFrame,
    pollutant: str,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Computes per-region and per-station metric rows for a single prediction run."""
    base_meta = {
        "arch": run["arch"],
        "feature_set": run["feature_set"],
        "provider": run["provider"],
        "regime": run["regime"],
        "split": run["split"],
    }
    has_day_mask = df["is_day"].notna().all()

    region_rows: List[Dict[str, Any]] = []
    ordered_regions = [r for r in THAILAND_REGIONS if r in set(df["region"])]
    extra_regions = sorted(set(df["region"]) - set(THAILAND_REGIONS))
    for reg in ordered_regions + extra_regions:
        sub = df[df["region"] == reg]
        m = compute_full_slice_metrics(sub["y_true"].to_numpy(), sub["y_pred"].to_numpy(), pollutant=pollutant)
        day_mae = float("nan")
        night_mae = float("nan")
        if has_day_mask:
            dm = sub["is_day"].to_numpy(dtype=bool)
            if dm.sum() >= 2:
                day_mae = compute_full_slice_metrics(sub.loc[dm, "y_true"].to_numpy(), sub.loc[dm, "y_pred"].to_numpy(), pollutant=pollutant)["mae"]
            if (~dm).sum() >= 2:
                night_mae = compute_full_slice_metrics(sub.loc[~dm, "y_true"].to_numpy(), sub.loc[~dm, "y_pred"].to_numpy(), pollutant=pollutant)["mae"]

        region_rows.append(
            {
                **base_meta,
                "region": reg,
                "region_th": REGION_LABELS_TH.get(reg, "ไม่ทราบภาค"),
                "n_stations": int(sub["station_code"].nunique()),
                **m,
                "day_mae": day_mae,
                "night_mae": night_mae,
            }
        )

    station_rows: List[Dict[str, Any]] = []
    for stn_code, sub in df.groupby("station_code", sort=True):
        m = compute_full_slice_metrics(sub["y_true"].to_numpy(), sub["y_pred"].to_numpy(), pollutant=pollutant)
        day_mae = float("nan")
        night_mae = float("nan")
        if has_day_mask:
            dm = sub["is_day"].to_numpy(dtype=bool)
            if dm.sum() >= 2:
                day_mae = compute_full_slice_metrics(sub.loc[dm, "y_true"].to_numpy(), sub.loc[dm, "y_pred"].to_numpy(), pollutant=pollutant)["mae"]
            if (~dm).sum() >= 2:
                night_mae = compute_full_slice_metrics(sub.loc[~dm, "y_true"].to_numpy(), sub.loc[~dm, "y_pred"].to_numpy(), pollutant=pollutant)["mae"]

        first = sub.iloc[0]
        y_t = sub["y_true"].to_numpy(dtype=np.float64)
        y_p = sub["y_pred"].to_numpy(dtype=np.float64)
        valid = (~np.isnan(y_t)) & (~np.isnan(y_p))
        station_rows.append(
            {
                **base_meta,
                "station_code": str(stn_code),
                "station_name": str(first["station_name"]) if pd.notna(first.get("station_name")) else "",
                "region": str(first["region"]),
                "region_th": str(first["region_th"]),
                "latitude": round(float(first["latitude"]), 5) if pd.notna(first.get("latitude")) else float("nan"),
                "longitude": round(float(first["longitude"]), 5) if pd.notna(first.get("longitude")) else float("nan"),
                "y_true_mean": round(float(np.mean(y_t[valid])), 3) if valid.any() else float("nan"),
                "y_pred_mean": round(float(np.mean(y_p[valid])), 3) if valid.any() else float("nan"),
                **m,
                "day_mae": day_mae,
                "night_mae": night_mae,
            }
        )

    return region_rows, station_rows


def _write_regional_markdown(
    out_path: Path,
    reg_df: pd.DataFrame,
    pollutant: str,
) -> None:
    lines: List[str] = [
        f"# รายงานผลการประเมินแยกตามภูมิภาค ({pollutant.upper()}) — Regional Breakdown",
        "",
        f"> Generated: `{datetime.now(timezone.utc).isoformat()}`",
        "> Regions: North (ภาคเหนือ), Northeast (ภาคอีสาน), Central (ภาคกลางและตะวันตก), East (ภาคตะวันออก), South (ภาคใต้)",
        "",
    ]
    if reg_df.empty:
        lines.append("ไม่พบข้อมูลผลทำนายสำหรับสร้างรายงานรายภาค")
        out_path.write_text("\n".join(lines), encoding="utf-8")
        return

    for (split, fs_name, prov), grp in reg_df.groupby(["split", "feature_set", "provider"], sort=True):
        lines.append(f"## Split: `{split.upper()}` | Feature Set: `{fs_name}` | Provider: `{prov}`")
        lines.append("")
        lines.append("| Model | Regime | Region | Stations | N | MAE | RMSE | R² | Pearson r | Bias | Day / Night MAE | AQI Acc (%) | High-Risk Recall (%) |")
        lines.append("| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |")
        for _, r in grp.sort_values(["arch", "regime", "mae"]).iterrows():
            dn = f"{_fmt_num(r['day_mae'], 2)} / {_fmt_num(r['night_mae'], 2)}"
            lines.append(
                f"| `{r['arch']}` | `{r['regime']}` | {r['region_th']} (`{r['region']}`) | "
                f"{int(r['n_stations'])} | {int(r['n']):,} | **{_fmt_num(r['mae'], 3)}** | "
                f"{_fmt_num(r['rmse'], 3)} | {_fmt_num(r['r2'], 4)} | {_fmt_num(r['pearson_r'], 4)} | "
                f"{_fmt_num(r['mean_bias'], 3)} | {dn} | {_fmt_num(r['aqi_acc'], 2)} | {_fmt_num(r['high_risk_recall'], 2)} |"
            )
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def _write_station_markdown(
    out_path: Path,
    stn_df: pd.DataFrame,
    pollutant: str,
    top_k: int,
    csv_name: str,
    min_samples: int = 30,
) -> None:
    lines: List[str] = [
        f"# รายงานผลการประเมินรายสถานี ({pollutant.upper()}) — Per-Station Breakdown",
        "",
        f"> Generated: `{datetime.now(timezone.utc).isoformat()}`",
        f"> Full Per-Station CSV (ทุกสถานี): [`{csv_name}`]({csv_name})",
        f"> Top-{top_k} Ranking Filter: stations with `N >= {int(min_samples)}` samples (all stations remain in CSV).",
        "",
    ]
    if stn_df.empty:
        lines.append("ไม่พบข้อมูลผลทำนายสำหรับสร้างรายงานรายสถานี")
        out_path.write_text("\n".join(lines), encoding="utf-8")
        return

    for (split, arch, fs_name, prov, regime), grp in stn_df.groupby(
        ["split", "arch", "feature_set", "provider", "regime"], sort=True
    ):
        valid_grp = grp.dropna(subset=["mae"]).copy()
        if valid_grp.empty:
            continue
        ranked_grp = valid_grp[valid_grp["n"] >= int(min_samples)].copy()
        if ranked_grp.empty:
            ranked_grp = valid_grp
        lines.append(
            f"## `{arch}` | `{regime}` | `{fs_name}` | `{prov}` "
            f"(`{split.upper()}` — {len(valid_grp)} สถานีทั้งหมด / {len(ranked_grp)} สถานีที่ N >= {int(min_samples)})"
        )
        lines.append("")
        lines.append(
            f"- Median Station MAE (N>={int(min_samples)}): **{_fmt_num(ranked_grp['mae'].median(), 3)}** | "
            f"Mean Station MAE: **{_fmt_num(ranked_grp['mae'].mean(), 3)}** | "
            f"Median Station RMSE: **{_fmt_num(ranked_grp['rmse'].median(), 3)}**"
        )
        lines.append("")

        best = ranked_grp.nsmallest(top_k, "mae")
        worst = ranked_grp.nlargest(top_k, "mae")

        for title, sub in [(f"Top {min(top_k, len(best))} สถานีที่แม่นยำที่สุด (Lowest MAE)", best),
                           (f"Top {min(top_k, len(worst))} สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)", worst)]:
            lines.append(f"### {title}")
            lines.append("| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |")
            lines.append("| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |")
            for _, r in sub.iterrows():
                name = r["station_name"] if r["station_name"] else "—"
                dn = f"{_fmt_num(r['day_mae'], 2)} / {_fmt_num(r['night_mae'], 2)}"
                lines.append(
                    f"| `{r['station_code']}` | {name} | {r['region_th']} | {int(r['n']):,} | "
                    f"{_fmt_num(r['y_true_mean'], 2)} | {_fmt_num(r['y_pred_mean'], 2)} | "
                    f"**{_fmt_num(r['mae'], 3)}** | {_fmt_num(r['rmse'], 3)} | {_fmt_num(r['r2'], 4)} | "
                    f"{_fmt_num(r['mean_bias'], 3)} | {dn} |"
                )
            lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate per-region and per-station MAE/RMSE/R² reports from saved DL prediction parquets."
    )
    parser.add_argument("--dir-data", "--data-dir", dest="dir_data", default=None, help="External data directory")
    parser.add_argument("--dir-output", "--output-dir", "--dir-outputs", dest="dir_output", default=None, help="External outputs directory")
    parser.add_argument("--pollutant", choices=["pm25", "pm10"], default="pm25", help="Target pollutant (default: pm25)")
    parser.add_argument("--matrix", default=None, help="Optional path to unified_<pol>_matrix.parquet for lat/lon lookup")
    parser.add_argument("--models", default="all", help="Comma-separated DL arch names (e.g. tft_lite,temporal_ir_net) or 'all'")
    parser.add_argument("--split", choices=["oot", "oof", "both"], default="oot", help="Which prediction split to evaluate (default: oot)")
    parser.add_argument("--report-dir", default=None, help="Output directory for generated CSV/MD reports")
    parser.add_argument("--top-k", type=int, default=15, help="Number of best/worst stations shown in Markdown tables (default: 15)")
    parser.add_argument("--min-samples", type=int, default=30, help="Minimum samples per station to appear in Top-K Markdown tables (default: 30; CSV always keeps all stations)")
    parser.add_argument("--preds-parquet", default=None, help="Optional single prediction parquet file to evaluate directly")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)

    pol = args.pollutant.lower()
    splits = ["oot", "oof"] if args.split == "both" else [args.split]
    model_filter = (
        None if not args.models or args.models.strip().lower() == "all"
        else [m.strip() for m in args.models.split(",") if m.strip()]
    )

    out_dir = Path(args.report_dir) if args.report_dir else (get_reports_dir(pol) / "day_night_dl" / "spatial_breakdown")
    out_dir.mkdir(parents=True, exist_ok=True)

    station_lookup = _load_station_lookup(pol, args.matrix)

    if args.preds_parquet:
        p = Path(args.preds_parquet)
        if not p.exists():
            raise FileNotFoundError(f"Prediction parquet not found: {p}")
        runs = [
            {
                "arch": p.parent.name,
                "feature_set": "custom",
                "provider": "custom",
                "regime": p.stem,
                "resolution": "custom",
                "split": args.split,
                "paths": [p],
            }
        ]
    else:
        runs = _discover_prediction_Runs(get_models_dir(pol), pol, model_filter, splits)

    if not runs:
        logger.warning(
            "No saved prediction parquets found under %s/day_night_dl/. "
            "Pass --dir-output pointing to your Drive outputs folder or --preds-parquet.",
            get_models_dir(pol),
        )
        return

    all_region_rows: List[Dict[str, Any]] = []
    all_station_rows: List[Dict[str, Any]] = []

    for run in runs:
        logger.info(
            "Evaluating %s | %s | %s | %s (%s)...",
            run["arch"], run["feature_set"], run["provider"], run["regime"], run["split"],
        )
        df = _load_and_enrich_predictions(run["paths"], station_lookup)
        if df.empty:
            logger.warning("Skipping empty/invalid prediction file(s): %s", run["paths"])
            continue
        reg_rows, stn_rows = _evaluate_run(run, df, pol)
        all_region_rows.extend(reg_rows)
        all_station_rows.extend(stn_rows)

    reg_df = pd.DataFrame(all_region_rows)
    stn_df = pd.DataFrame(all_station_rows)

    reg_csv = out_dir / f"regional_metrics_{pol}.csv"
    stn_csv = out_dir / f"station_metrics_{pol}.csv"
    reg_md = out_dir / f"regional_report_{pol}.md"
    stn_md = out_dir / f"station_report_{pol}.md"

    reg_df.to_csv(reg_csv, index=False)
    stn_df.to_csv(stn_csv, index=False)
    _write_regional_markdown(reg_md, reg_df, pol)
    _write_station_markdown(stn_md, stn_df, pol, top_k=args.top_k, csv_name=stn_csv.name, min_samples=args.min_samples)

    logger.info("Saved regional CSV : %s (%d rows)", reg_csv, len(reg_df))
    logger.info("Saved station CSV  : %s (%d rows)", stn_csv, len(stn_df))
    logger.info("Saved regional MD  : %s", reg_md)
    logger.info("Saved station MD   : %s", stn_md)


if __name__ == "__main__":
    main()
