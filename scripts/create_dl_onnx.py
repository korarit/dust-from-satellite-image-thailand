"""
Create ONNX Models for DL v1 (day_night_dl) & DL v2 (dl_v2) Checkpoints
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Discovers trained PyTorch `fold_*.pt` checkpoints from:
  - v1 suite: <dir-output>/<pollutant>/models/day_night_dl/
      01. temporal_ir_net  02. tabm  03. itransformer  04. tft_lite
  - v2 suite: <dir-output>/<pollutant>/models/dl_v2/
      01b. ir_pinball  01c. ir_hybrid  05. vsn_tcn_patch  06. ssm_gru_vsn  08. st_sat_gnn
      (07. lag_gbdt is detected and skipped gracefully since it stores OOF/OOT arrays only.)

Exports each fold checkpoint to CPU-ready ONNX (`fold_<k>.onnx`) with dynamic batch axis,
copies fold scalers & schema into `onnx_manifest.json`, and verifies PyTorch vs ONNX Runtime
(CPUExecutionProvider) numerical parity (using real samples from `--dir-data` when available).

Usage:
  python scripts/create_dl_onnx.py \\
      --dir-data /content/drive/MyDrive/dust_project/data \\
      --dir-output /content/drive/MyDrive/dust_project/outputs \\
      --pollutant pm25 --suite all --models all
"""

from __future__ import annotations

import argparse
import gc
import inspect
import json
import logging
import os
import sys
import warnings
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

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
import onnx
import onnxruntime as ort
import pandas as pd
import torch

from src.config.paths import configure_paths, get_models_dir, get_reports_dir
from src.models.dl.onnx_utils import (
    build_synthetic_inputs,
    discover_pt_runs,
    expand_model_filter,
    extract_checkpoint_schema,
    instantiate_model_from_ckpt,
    load_unified_matrix_for_eval,
    materialize_fold_inputs,
    prepare_oot_context_for_run,
    resolve_suites,
    to_numpy_f32,
    to_tensor_cpu,
)
from src.models.dl.trainer import _safe_torch_load, resolve_matrix_path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("CreateDLOnnx")


def _export_single_fold_to_onnx(
    model: torch.nn.Module,
    sample_inputs_np: Dict[str, np.ndarray],
    ordered_input_names: List[str],
    onnx_path: Path,
    opset: int = 17,
) -> Tuple[List[Dict[str, Any]], str]:
    """Exports a PyTorch model to ONNX on CPU and returns active (input_specs, output_name)."""
    model.eval()
    onnx_path.parent.mkdir(parents=True, exist_ok=True)

    # Trace with batch >= 2 so dynamic batch axis is never specialized to 1
    dummy_tensors = tuple(to_tensor_cpu(sample_inputs_np[name], torch.float32) for name in ordered_input_names)
    dynamic_axes: Dict[str, Dict[int, str]] = {name: {0: "batch"} for name in ordered_input_names}
    dynamic_axes["output"] = {0: "batch"}

    export_kwargs: Dict[str, Any] = {
        "input_names": ordered_input_names,
        "output_names": ["output"],
        "dynamic_axes": dynamic_axes,
        "opset_version": int(opset),
        "do_constant_folding": True,
        "export_params": True,
    }
    if "dynamo" in inspect.signature(torch.onnx.export).parameters:
        # Force TorchScript exporter on PyTorch 2.9+ so `onnxscript` is not required and dynamic_axes works reliably.
        export_kwargs["dynamo"] = False

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with torch.no_grad():
            torch.onnx.export(
                model,
                dummy_tensors,
                str(onnx_path),
                **export_kwargs,
            )

    onnx_model = onnx.load(str(onnx_path))
    onnx.checker.check_model(onnx_model)

    # Inspect actual surviving inputs (Torch ONNX prunes zero-width unused inputs like empty x_stat/x_bin)
    sess_opts = ort.SessionOptions()
    sess_opts.intra_op_num_threads = 1
    sess = ort.InferenceSession(str(onnx_path), sess_options=sess_opts, providers=["CPUExecutionProvider"])

    input_specs: List[Dict[str, Any]] = []
    for inp_meta in sess.get_inputs():
        arr = sample_inputs_np[inp_meta.name]
        input_specs.append({
            "name": inp_meta.name,
            "shape": [None] + list(arr.shape[1:]),
            "dtype": "float32",
        })
    output_name = sess.get_outputs()[0].name
    del sess, onnx_model
    return input_specs, output_name


def _verify_fold_parity(
    model: torch.nn.Module,
    onnx_path: Path,
    ordered_input_names: List[str],
    input_specs: List[Dict[str, Any]],
    output_name: str,
    verify_inputs_np: Dict[str, np.ndarray],
) -> Dict[str, Any]:
    """Verifies PyTorch CPU vs ONNX Runtime CPUExecutionProvider parity on batch=1 and multi-row batch."""
    sess_opts = ort.SessionOptions()
    sess_opts.intra_op_num_threads = 1
    sess = ort.InferenceSession(str(onnx_path), sess_options=sess_opts, providers=["CPUExecutionProvider"])
    active_names = [s["name"] for s in input_specs]

    n_total = len(next(iter(verify_inputs_np.values())))
    test_slices = [slice(0, 1)]
    if n_total > 1:
        test_slices.append(slice(0, n_total))

    max_abs_diff = 0.0
    rmse_diff = 0.0
    out_shape: List[int] = []

    model.eval()
    for sl in test_slices:
        pt_args = tuple(to_tensor_cpu(verify_inputs_np[name][sl], torch.float32) for name in ordered_input_names)
        with torch.no_grad():
            pt_out = to_numpy_f32(model(*pt_args))
        feed = {name: np.ascontiguousarray(verify_inputs_np[name][sl], dtype=np.float32) for name in active_names}
        ort_out = np.asarray(sess.run([output_name], feed)[0], dtype=np.float32)
        if not np.all(np.isfinite(ort_out)):
            raise RuntimeError(f"Non-finite ONNX output detected for {onnx_path}")
        diff = np.abs(pt_out - ort_out)
        max_abs_diff = max(max_abs_diff, float(np.max(diff)))
        rmse_diff = max(rmse_diff, float(np.sqrt(np.mean(diff * diff))))
        out_shape = [None] + list(ort_out.shape[1:])

    del sess
    return {
        "max_abs_diff": max_abs_diff,
        "rmse_diff": rmse_diff,
        "output_shape": out_shape,
    }


def _ordered_input_names(input_mode: str) -> List[str]:
    if input_mode == "tabular":
        return ["x_cont", "x_bin"]
    if input_mode == "spatiotemporal_graph":
        return ["x_dyn", "x_stat", "obs_mask", "x_nbr", "nbr_mask", "edge_feat"]
    return ["x_dyn", "x_stat", "obs_mask"]


def export_run_to_onnx(
    run: Dict[str, Any],
    onnx_exp_dir: Path,
    df_matrix: Optional[pd.DataFrame],
    pol: str,
    target_col: str,
    args: argparse.Namespace,
) -> Optional[Dict[str, Any]]:
    manifest_path = onnx_exp_dir / "onnx_manifest.json"
    fold_ckpts: List[Path] = run["fold_ckpts"]
    if args.max_folds is not None and args.max_folds > 0:
        fold_ckpts = fold_ckpts[: args.max_folds]

    if args.resume and manifest_path.exists():
        try:
            with open(manifest_path, "r", encoding="utf-8") as f:
                existing = json.load(f)
            existing_folds = existing.get("folds", [])
            if len(existing_folds) == len(fold_ckpts) and all((onnx_exp_dir / Path(fe["onnx_file"]).name).exists() for fe in existing_folds):
                logger.info("  ♻ Resume hit: %s (%d fold(s) already exported)", onnx_exp_dir, len(existing_folds))
                return existing
        except Exception:
            pass

    first_ckpt = _safe_torch_load(fold_ckpts[0])
    schema = extract_checkpoint_schema(first_ckpt, run, default_split_date=args.split_date)
    del first_ckpt

    arch_key = schema["arch_key"]
    input_mode = schema["input_mode"]
    ordered_names = _ordered_input_names(input_mode)

    oot_ctx: Optional[Dict[str, Any]] = None
    if df_matrix is not None and not args.skip_data_verify:
        oot_ctx = prepare_oot_context_for_run(
            df_matrix=df_matrix,
            provider=run["provider"],
            regime=run["regime"],
            split_date=schema["split_date"],
            target_col=target_col,
            input_mode=input_mode,
            roles=schema["roles"],
            seq_len=schema["seq_len"],
            cadence_hours=schema["cadence_hours"],
            k_neighbors=schema["k_neighbors"],
            max_dist_km=schema["max_dist_km"],
            n_nbr_lags=schema["n_nbr_lags"],
            tz=args.tz,
            day_start_hour=args.day_start_hour,
            day_end_hour=args.day_end_hour,
            max_rows=args.verify_samples,
        )

    synth_trace_inputs = build_synthetic_inputs(
        input_mode=input_mode,
        batch_size=max(2, min(4, args.verify_samples)),
        seq_len=schema["seq_len"],
        roles=schema["roles"],
        k_neighbors=schema["k_neighbors"],
        n_nbr_lags=schema["n_nbr_lags"],
        seed=args.seed,
    )
    synth_verify_inputs = build_synthetic_inputs(
        input_mode=input_mode,
        batch_size=max(2, args.verify_samples),
        seq_len=schema["seq_len"],
        roles=schema["roles"],
        k_neighbors=schema["k_neighbors"],
        n_nbr_lags=schema["n_nbr_lags"],
        seed=args.seed + 7,
    )

    onnx_exp_dir.mkdir(parents=True, exist_ok=True)
    fold_entries: List[Dict[str, Any]] = []
    max_diff_across_folds = 0.0

    for ckpt_path in fold_ckpts:
        fold_idx = int(ckpt_path.stem.split("_")[1]) if "_" in ckpt_path.stem and ckpt_path.stem.split("_")[1].isdigit() else 0
        ckpt = _safe_torch_load(ckpt_path)
        model = instantiate_model_from_ckpt(arch_key, ckpt)

        onnx_file = onnx_exp_dir / f"{ckpt_path.stem}.onnx"
        input_specs, output_name = _export_single_fold_to_onnx(
            model=model,
            sample_inputs_np=synth_trace_inputs,
            ordered_input_names=ordered_names,
            onnx_path=onnx_file,
            opset=args.opset,
        )

        if oot_ctx is not None:
            verify_inputs = materialize_fold_inputs(oot_ctx, schema["roles"], ckpt.get("scalers", {}))
            verify_source = "real_oot_data"
        else:
            verify_inputs = synth_verify_inputs
            verify_source = "synthetic"

        parity = _verify_fold_parity(
            model=model,
            onnx_path=onnx_file,
            ordered_input_names=ordered_names,
            input_specs=input_specs,
            output_name=output_name,
            verify_inputs_np=verify_inputs,
        )
        max_diff_across_folds = max(max_diff_across_folds, parity["max_abs_diff"])

        pt_mb = ckpt_path.stat().st_size / (1024.0 * 1024.0)
        onnx_mb = onnx_file.stat().st_size / (1024.0 * 1024.0)
        n_params = int(ckpt.get("n_params", sum(p.numel() for p in model.parameters())))

        fold_entries.append({
            "fold": fold_idx,
            "onnx_file": onnx_file.name,
            "pt_ckpt_path": str(ckpt_path),
            "pt_file_mb": round(pt_mb, 4),
            "onnx_file_mb": round(onnx_mb, 4),
            "n_params": n_params,
            "best_val_mae": float(ckpt.get("best_val_mae", float("nan"))),
            "input_specs": input_specs,
            "output_name": output_name,
            "output_shape": parity["output_shape"],
            "parity_source": verify_source,
            "parity_max_abs_diff": parity["max_abs_diff"],
            "parity_rmse_diff": parity["rmse_diff"],
            "scalers": ckpt.get("scalers", {}),
        })

        logger.info(
            "  ✓ [%s|%s|%s] %s -> %s (%.2f MB -> %.2f MB | max_diff=%.2e [%s])",
            run["suite"],
            run["pipeline_key"],
            run["regime"],
            ckpt_path.name,
            onnx_file.name,
            pt_mb,
            onnx_mb,
            parity["max_abs_diff"],
            verify_source,
        )

        del model, ckpt
        gc.collect()

    manifest = {
        "suite": run["suite"],
        "suite_subdir": run["suite_subdir"],
        "pipeline_key": run["pipeline_key"],
        "arch_key": arch_key,
        "pollutant": pol,
        "target_col": target_col,
        "feature_set": run["feature_set"],
        "provider": run["provider"],
        "regime": run["regime"],
        "resolution": run["resolution"],
        "input_mode": input_mode,
        "ordered_input_names": ordered_names,
        "loss_name": schema["loss_name"],
        "quantiles": schema["quantiles"],
        "seq_len": schema["seq_len"],
        "cadence_hours": schema["cadence_hours"],
        "k_neighbors": schema["k_neighbors"],
        "max_dist_km": schema["max_dist_km"],
        "n_nbr_lags": schema["n_nbr_lags"],
        "split_date": schema["split_date"],
        "feature_cols": schema["feature_cols"],
        "roles": schema["roles"],
        "opset_version": int(args.opset),
        "max_parity_diff": max_diff_across_folds,
        "total_onnx_mb": round(sum(f["onnx_file_mb"] for f in fold_entries), 4),
        "total_pt_mb": round(sum(f["pt_file_mb"] for f in fold_entries), 4),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "folds": fold_entries,
    }
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    return manifest


def _write_export_summary(
    onnx_root: Path,
    pol: str,
    manifests: List[Dict[str, Any]],
    skipped: List[Dict[str, str]],
) -> Tuple[Path, Path]:
    summary_json = onnx_root / f"onnx_export_summary_{pol}.json"
    summary_md = onnx_root / f"onnx_export_summary_{pol}.md"

    payload = {
        "pollutant": pol,
        "onnx_root": str(onnx_root),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "exported_runs": len(manifests),
        "skipped_runs": skipped,
        "runs": [
            {
                "suite": m["suite"],
                "pipeline_key": m["pipeline_key"],
                "arch_key": m["arch_key"],
                "feature_set": m["feature_set"],
                "provider": m["provider"],
                "regime": m["regime"],
                "input_mode": m["input_mode"],
                "n_folds": len(m["folds"]),
                "n_params": m["folds"][0]["n_params"] if m["folds"] else 0,
                "total_pt_mb": m["total_pt_mb"],
                "total_onnx_mb": m["total_onnx_mb"],
                "max_parity_diff": m["max_parity_diff"],
            }
            for m in manifests
        ],
    }
    with open(summary_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    lines = [
        f"# DL v1 & v2 ONNX Export Summary ({pol.upper()})",
        "",
        f"- **ONNX Root**: `{onnx_root}`",
        f"- **Exported Runs**: {len(manifests)}",
        "",
        "| Suite | Pipeline | Arch | Feature Set | Regime | Mode | Folds | Params | PT (MB) | ONNX (MB) | Max Diff |",
        "| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in payload["runs"]:
        lines.append(
            f"| `{r['suite']}` | `{r['pipeline_key']}` | `{r['arch_key']}` | `{r['feature_set']}` | "
            f"`{r['regime']}` | `{r['input_mode']}` | {r['n_folds']} | {r['n_params']:,} | "
            f"{r['total_pt_mb']:.2f} | {r['total_onnx_mb']:.2f} | `{r['max_parity_diff']:.2e}` |"
        )
    if skipped:
        lines += ["", "## Skipped Directories", ""]
        for sk in skipped:
            lines.append(f"- `[{sk['suite']}] {sk['pipeline']}/{sk['exp_dir']}`: {sk['reason']}")

    summary_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return summary_json, summary_md


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Export trained DL v1 (day_night_dl) & DL v2 (dl_v2) PyTorch checkpoints to CPU ONNX models."
    )
    p.add_argument("--dir-data", "--data-dir", dest="dir_data", default=None, help="External data directory")
    p.add_argument("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir", dest="dir_output", default=None, help="External outputs directory")
    p.add_argument("--matrix", default=None, help="Optional explicit path to unified_<pol>_matrix.parquet")
    p.add_argument("--models-root", default=None, help="Optional override for source models directory (default: <dir-output>/<pol>/models)")
    p.add_argument("--onnx-dir", default=None, help="Optional override for output ONNX root directory (default: <dir-output>/<pol>/models/onnx)")
    p.add_argument("--pollutant", choices=["pm25", "pm10"], default="pm25", help="Target pollutant (default: pm25)")
    p.add_argument("--suite", choices=["auto", "all", "v1", "v2"], default="all", help="Which DL suite(s) to export (default: all)")
    p.add_argument("--models", default="all", help="Comma-separated models/aliases (e.g. 01,02,03,04,05,06,08) or 'all'")
    p.add_argument("--feature-sets", default=None, help="Optional comma filter: pure_satellite,full,full_ecmwf")
    p.add_argument("--regimes", default=None, help="Optional comma filter: single24h,day,night")
    p.add_argument("--providers", default=None, help="Optional comma filter: Air4Thai,AirGradient,Combined")
    p.add_argument("--split-date", default="2026-01-01", help="Fallback OOT split date when not in report JSON")
    p.add_argument("--tz", default="Asia/Bangkok", help="Local timezone for Day/Night slicing")
    p.add_argument("--day-start-hour", type=int, default=6)
    p.add_argument("--day-end-hour", type=int, default=18)
    p.add_argument("--opset", type=int, default=17, help="ONNX opset version (default: 17)")
    p.add_argument("--max-folds", type=int, default=None, help="Optional cap on folds per run")
    p.add_argument("--verify-samples", type=int, default=32, help="Samples used for PyTorch vs ONNX parity check (default: 32)")
    p.add_argument("--skip-data-verify", action="store_true", default=False, help="Verify parity using synthetic tensors instead of loading matrix")
    p.add_argument("--resume", dest="resume", action="store_true", default=True, help="Skip already exported valid ONNX runs (default: True)")
    p.add_argument("--no-resume", dest="resume", action="store_false", help="Force re-exporting all runs")
    p.add_argument("--seed", type=int, default=42)
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> None:
    args = parse_args(argv)
    configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)

    pol = args.pollutant.lower()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"

    model_filter = expand_model_filter(args.models)
    fs_filter = [x.strip().lower() for x in args.feature_sets.split(",") if x.strip()] if args.feature_sets else None
    regime_filter = [x.strip().lower() for x in args.regimes.split(",") if x.strip()] if args.regimes else None
    prov_filter = [x.strip().lower() for x in args.providers.split(",") if x.strip()] if args.providers else None

    models_root = Path(args.models_root).resolve() if args.models_root else get_models_dir(pol)
    reports_root = get_reports_dir(pol)
    onnx_root = Path(args.onnx_dir).resolve() if args.onnx_dir else (get_models_dir(pol) / "onnx")

    runs, skipped = discover_pt_runs(
        models_root=models_root,
        reports_root=reports_root,
        pollutant=pol,
        suite=args.suite,
        model_filter=model_filter,
        fs_filter=fs_filter,
        regime_filter=regime_filter,
        provider_filter=prov_filter,
    )

    for sk in skipped:
        logger.info("⏭ Skipping [%s] %s/%s: %s", sk["suite"], sk["pipeline"], sk["exp_dir"], sk["reason"])

    if not runs:
        scanned = ", ".join(str(models_root / sub) for _, sub in resolve_suites(args.suite))
        logger.warning("No DL fold_*.pt checkpoints found under [%s].", scanned)
        return

    df_matrix: Optional[pd.DataFrame] = None
    if not args.skip_data_verify:
        try:
            matrix_path = resolve_matrix_path(pol, args.matrix)
            if matrix_path.exists():
                df_matrix = load_unified_matrix_for_eval(matrix_path, target_col=target_col)
                logger.info("Loaded %d rows from %s for real-data ONNX parity verification.", len(df_matrix), matrix_path)
        except Exception as exc:
            logger.warning("Matrix unavailable for parity check (%s); falling back to synthetic parity check.", exc)

    logger.info("=" * 80)
    logger.info("📦 DL ONNX EXPORTER (%s) | Ops=%d | Discovered %d run(s)", pol.upper(), args.opset, len(runs))
    logger.info("  • Source Models : %s", models_root)
    logger.info("  • Output ONNX   : %s", onnx_root)
    logger.info("=" * 80)

    manifests: List[Dict[str, Any]] = []
    for idx, run in enumerate(runs, start=1):
        onnx_exp_dir = onnx_root / run["suite_subdir"] / run["pipeline_key"] / run["exp_dir"].name
        logger.info("\n▶ Exporting [%d/%d]: [%s] %s / %s", idx, len(runs), run["suite"], run["pipeline_key"], run["exp_dir"].name)
        try:
            man = export_run_to_onnx(
                run=run,
                onnx_exp_dir=onnx_exp_dir,
                df_matrix=df_matrix,
                pol=pol,
                target_col=target_col,
                args=args,
            )
            if man is not None:
                manifests.append(man)
        except Exception as exc:
            logger.exception("Failed exporting [%s] %s/%s: %s", run["suite"], run["pipeline_key"], run["exp_dir"].name, exc)

    onnx_root.mkdir(parents=True, exist_ok=True)
    sum_json, sum_md = _write_export_summary(onnx_root, pol, manifests, skipped)
    logger.info("\n" + "=" * 80)
    logger.info("✅ ONNX EXPORT COMPLETE (%s): %d/%d runs exported", pol.upper(), len(manifests), len(runs))
    logger.info("  • Summary JSON : %s", sum_json)
    logger.info("  • Summary MD   : %s", sum_md)
    logger.info("=" * 80)


if __name__ == "__main__":
    main()
