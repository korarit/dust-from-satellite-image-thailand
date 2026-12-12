"""
CPU-Only ONNX Resource & Performance Benchmark for DL v1 & DL v2 Models
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Benchmarks exported ONNX models created by `scripts/create_dl_onnx.py` strictly on CPU
(`CPUExecutionProvider`), covering both:
  - v1 suite: <dir-output>/<pollutant>/models/onnx/day_night_dl/
  - v2 suite: <dir-output>/<pollutant>/models/onnx/dl_v2/

Measures per-model CPU resource consumption & performance:
  - Disk footprint (MB per fold & K-fold total) and parameter count
  - RAM usage via psutil: load RSS delta (MB) & peak inference RSS (MB)
  - CPU utilization (%) & CPU time vs wall time (configurable thread count)
  - Latency statistics (mean, std, P50, P95, P99 ms/batch & ms/sample) and throughput (samples/sec)
    across batch sizes (e.g., B=1 online nowcasting & B=64 batch inference)
  - End-to-end K-fold OOT accuracy (MAE, RMSE, R²) & prep/infer timing on real `--dir-data` matrix
    (with automatic synthetic fallback if `--synthetic-only` or matrix is unavailable)
  - Optional `--compare-pytorch` CPU baseline latency, speedup ratio, and numerical parity

Exports structured reports under `<dir-output>/<pollutant>/reports/onnx_benchmark/`:
  - onnx_cpu_benchmark_<pol>.csv
  - onnx_cpu_benchmark_<pol>.json
  - onnx_cpu_benchmark_<pol>.md

Usage:
  python scripts/benchmark_dl_onnx.py \\
      --dir-data /content/drive/MyDrive/dust_project/data \\
      --dir-output /content/drive/MyDrive/dust_project/outputs \\
      --pollutant pm25 --suite all --models all --batch-sizes 1,64
"""

from __future__ import annotations

import argparse
import gc
import json
import logging
import os
import platform
import sys
import threading
import time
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
import onnxruntime as ort
import pandas as pd
import psutil
import torch

from src.config.paths import configure_paths, get_models_dir, get_reports_dir
from src.models.dl.onnx_utils import (
    build_synthetic_inputs,
    discover_onnx_runs,
    expand_model_filter,
    extract_point_and_aux_np,
    instantiate_model_from_ckpt,
    load_unified_matrix_for_eval,
    materialize_fold_inputs,
    prepare_oot_context_for_run,
    resolve_suites,
    to_numpy_f32,
    to_tensor_cpu,
)
from src.models.dl.trainer import (
    _safe_torch_load,
    compute_full_slice_metrics,
    resolve_matrix_path,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("BenchmarkDLOnnx")


class _PeakRssSampler:
    """Samples process RSS at 2ms intervals in a background thread without adding inference latency."""

    def __init__(self, proc: psutil.Process, interval_sec: float = 0.002) -> None:
        self.proc = proc
        self.interval_sec = interval_sec
        self.peak_rss_bytes: int = proc.memory_info().rss
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None

    def __enter__(self) -> "_PeakRssSampler":
        self.peak_rss_bytes = self.proc.memory_info().rss
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        return self

    def _run(self) -> None:
        while not self._stop.is_set():
            try:
                rss = self.proc.memory_info().rss
                if rss > self.peak_rss_bytes:
                    self.peak_rss_bytes = rss
            except Exception:
                pass
            self._stop.wait(self.interval_sec)

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=0.5)
        try:
            rss = self.proc.memory_info().rss
            if rss > self.peak_rss_bytes:
                self.peak_rss_bytes = rss
        except Exception:
            pass


def _make_cpu_session(
    onnx_path: Path,
    intra_threads: int,
    inter_threads: int,
) -> ort.InferenceSession:
    opts = ort.SessionOptions()
    opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
    if intra_threads > 0:
        opts.intra_op_num_threads = int(intra_threads)
    if inter_threads > 0:
        opts.inter_op_num_threads = int(inter_threads)
    sess = ort.InferenceSession(
        str(onnx_path),
        sess_options=opts,
        providers=["CPUExecutionProvider"],
    )
    active = sess.get_providers()
    if active != ["CPUExecutionProvider"]:
        logger.warning("Expected ['CPUExecutionProvider'], got %s", active)
    return sess


def _collect_system_info(intra_threads: int, inter_threads: int) -> Dict[str, Any]:
    vm = psutil.virtual_memory()
    freq = psutil.cpu_freq()
    return {
        "platform": platform.platform(),
        "processor": platform.processor() or platform.machine(),
        "python_version": platform.python_version(),
        "onnxruntime_version": ort.__version__,
        "available_ort_providers": ort.get_available_providers(),
        "forced_provider": "CPUExecutionProvider",
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cpus": psutil.cpu_count(logical=True),
        "cpu_freq_mhz": round(float(freq.current), 1) if freq else None,
        "total_ram_gb": round(float(vm.total) / (1024.0 ** 3), 2),
        "available_ram_gb": round(float(vm.available) / (1024.0 ** 3), 2),
        "intra_op_threads": intra_threads if intra_threads > 0 else "auto",
        "inter_op_threads": inter_threads if inter_threads > 0 else "auto",
    }


def _slice_or_tile_inputs(
    base_inputs: Dict[str, np.ndarray],
    active_names: Sequence[str],
    batch_size: int,
    seed: int,
) -> Dict[str, np.ndarray]:
    """Extracts a contiguous float32 batch of exact `batch_size` from real or synthetic inputs."""
    n_avail = len(next(iter(base_inputs.values())))
    if n_avail >= batch_size:
        idx = np.arange(batch_size, dtype=np.int64)
    else:
        rng = np.random.default_rng(seed)
        idx = rng.integers(0, n_avail, size=batch_size, dtype=np.int64)
    return {
        name: np.ascontiguousarray(base_inputs[name][idx], dtype=np.float32)
        for name in active_names
    }


def _benchmark_ort_session_batch(
    sess: ort.InferenceSession,
    output_name: str,
    feed: Dict[str, np.ndarray],
    batch_size: int,
    warmup: int,
    iters: int,
    proc: psutil.Process,
    logical_cpus: int,
    baseline_rss_bytes: int,
) -> Dict[str, Any]:
    for _ in range(max(1, warmup)):
        _ = sess.run([output_name], feed)

    latencies_ms: List[float] = []
    with _PeakRssSampler(proc) as sampler:
        cpu_0 = proc.cpu_times()
        wall_0 = time.perf_counter()
        for _ in range(max(1, iters)):
            t0 = time.perf_counter()
            out = sess.run([output_name], feed)[0]
            latencies_ms.append((time.perf_counter() - t0) * 1000.0)
        wall_sec = max(time.perf_counter() - wall_0, 1e-9)
        cpu_1 = proc.cpu_times()
        cpu_sec = max((cpu_1.user + cpu_1.system) - (cpu_0.user + cpu_0.system), 0.0)

    lat_arr = np.asarray(latencies_ms, dtype=np.float64)
    mean_ms = float(np.mean(lat_arr))
    peak_rss_mb = sampler.peak_rss_bytes / (1024.0 ** 2)
    infer_rss_delta_mb = max(0.0, (sampler.peak_rss_bytes - baseline_rss_bytes) / (1024.0 ** 2))
    cpu_util_pct = (cpu_sec / wall_sec) * 100.0
    cpu_util_norm_pct = cpu_util_pct / max(1, logical_cpus)

    return {
        "batch_size": int(batch_size),
        "lat_mean_ms": round(mean_ms, 4),
        "lat_std_ms": round(float(np.std(lat_arr)), 4),
        "lat_p50_ms": round(float(np.percentile(lat_arr, 50)), 4),
        "lat_p95_ms": round(float(np.percentile(lat_arr, 95)), 4),
        "lat_p99_ms": round(float(np.percentile(lat_arr, 99)), 4),
        "ms_per_sample": round(mean_ms / max(1, batch_size), 5),
        "throughput_samples_sec": round((batch_size * 1000.0) / max(mean_ms, 1e-9), 2),
        "wall_time_sec": round(wall_sec, 4),
        "cpu_time_sec": round(cpu_sec, 4),
        "cpu_util_pct": round(cpu_util_pct, 1),
        "cpu_util_norm_pct": round(cpu_util_norm_pct, 1),
        "peak_rss_mb": round(peak_rss_mb, 2),
        "infer_rss_delta_mb": round(infer_rss_delta_mb, 2),
        "_last_out": np.asarray(out, dtype=np.float32),
    }


def _benchmark_pytorch_cpu_batch(
    pt_model: torch.nn.Module,
    ordered_input_names: Sequence[str],
    full_feed: Dict[str, np.ndarray],
    warmup: int,
    iters: int,
) -> Tuple[float, np.ndarray]:
    pt_args = tuple(to_tensor_cpu(full_feed[name], torch.float32) for name in ordered_input_names)
    pt_model.eval()
    with torch.no_grad():
        for _ in range(max(1, warmup)):
            _ = pt_model(*pt_args)
        lat_ms: List[float] = []
        last_out = None
        for _ in range(max(1, iters)):
            t0 = time.perf_counter()
            last_out = pt_model(*pt_args)
            lat_ms.append((time.perf_counter() - t0) * 1000.0)
    assert last_out is not None
    return float(np.mean(lat_ms)), to_numpy_f32(last_out)


def _eval_kfold_oot_onnx(
    run: Dict[str, Any],
    oot_ctx: Dict[str, Any],
    folds: Sequence[Dict[str, Any]],
    intra_threads: int,
    inter_threads: int,
    eval_batch_size: int = 512,
) -> Dict[str, Any]:
    """Runs K-fold ONNX ensemble on real OOT matrix strictly on CPU and measures timing & metrics."""
    manifest = run["manifest"]
    roles = manifest["roles"]
    loss_name = str(manifest.get("loss_name", "tweedie"))
    quantiles = manifest.get("quantiles", [0.1, 0.5, 0.9])
    pol = str(manifest.get("pollutant", "pm25"))
    y_true = oot_ctx["y_true"]
    n_rows = len(y_true)

    prep_sec_total = 0.0
    infer_sec_total = 0.0
    fold_preds: List[np.ndarray] = []

    for f_entry in folds:
        t_prep0 = time.perf_counter()
        fold_inputs = materialize_fold_inputs(oot_ctx, roles, f_entry.get("scalers", {}))
        prep_sec_total += time.perf_counter() - t_prep0

        sess = _make_cpu_session(f_entry["onnx_path"], intra_threads=intra_threads, inter_threads=inter_threads)
        active_names = [s["name"] for s in f_entry["input_specs"]]
        out_name = f_entry["output_name"]

        preds_chunks: List[np.ndarray] = []
        t_inf0 = time.perf_counter()
        for start in range(0, n_rows, eval_batch_size):
            end = min(start + eval_batch_size, n_rows)
            feed = {
                name: np.ascontiguousarray(fold_inputs[name][start:end], dtype=np.float32)
                for name in active_names
            }
            raw_out = sess.run([out_name], feed)[0]
            pt_pred, _ = extract_point_and_aux_np(raw_out, loss_name=loss_name, quantiles=quantiles)
            preds_chunks.append(pt_pred)
        infer_sec_total += time.perf_counter() - t_inf0

        fold_preds.append(np.concatenate(preds_chunks, axis=0))
        del sess, fold_inputs
        gc.collect()

    ensemble_pred = np.maximum(np.mean(np.stack(fold_preds, axis=0), axis=0), 0.0).astype(np.float64)
    metrics = compute_full_slice_metrics(y_true.astype(np.float64), ensemble_pred, pollutant=pol)
    return {
        "oot_n_rows": int(n_rows),
        "oot_prep_sec": round(prep_sec_total, 4),
        "oot_infer_sec": round(infer_sec_total, 4),
        "oot_total_sec": round(prep_sec_total + infer_sec_total, 4),
        "oot_mae": round(float(metrics["mae"]), 4),
        "oot_rmse": round(float(metrics["rmse"]), 4),
        "oot_r2": round(float(metrics["r2"]), 4),
        "oot_aqi_acc": round(float(metrics["aqi_acc"]), 2),
    }


def _benchmark_single_run(
    run: Dict[str, Any],
    df_matrix: Optional[pd.DataFrame],
    batch_sizes: Sequence[int],
    args: argparse.Namespace,
    proc: psutil.Process,
    logical_cpus: int,
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    manifest = run["manifest"]
    folds = run["folds"]
    if args.max_folds is not None and args.max_folds > 0:
        folds = folds[: args.max_folds]

    input_mode = str(manifest["input_mode"])
    ordered_names = list(manifest["ordered_input_names"])
    roles = manifest["roles"]
    pol = str(manifest["pollutant"])
    target_col = str(manifest["target_col"])

    oot_ctx: Optional[Dict[str, Any]] = None
    if df_matrix is not None and not args.synthetic_only:
        oot_ctx = prepare_oot_context_for_run(
            df_matrix=df_matrix,
            provider=run["provider"],
            regime=run["regime"],
            split_date=str(manifest.get("split_date", args.split_date)),
            target_col=target_col,
            input_mode=input_mode,
            roles=roles,
            seq_len=int(manifest["seq_len"]),
            cadence_hours=float(manifest["cadence_hours"]),
            k_neighbors=int(manifest.get("k_neighbors", 6)),
            max_dist_km=float(manifest.get("max_dist_km", 250.0)),
            n_nbr_lags=int(manifest.get("n_nbr_lags", 4)),
            tz=args.tz,
            day_start_hour=args.day_start_hour,
            day_end_hour=args.day_end_hour,
            max_rows=args.max_eval_rows,
        )

    oot_eval: Dict[str, Any] = {}
    if oot_ctx is not None:
        oot_eval = _eval_kfold_oot_onnx(
            run=run,
            oot_ctx=oot_ctx,
            folds=folds,
            intra_threads=args.threads,
            inter_threads=args.inter_threads,
            eval_batch_size=args.eval_batch_size,
        )

    # Profile fold 0 by default, or all folds if --all-folds is passed
    profile_folds = folds if args.all_folds else folds[:1]
    max_bs = max(batch_sizes)
    rows: List[Dict[str, Any]] = []

    for f_entry in profile_folds:
        onnx_path: Path = f_entry["onnx_path"]
        active_names = [s["name"] for s in f_entry["input_specs"]]
        out_name = str(f_entry["output_name"])

        if oot_ctx is not None:
            sample_pool = materialize_fold_inputs(oot_ctx, roles, f_entry.get("scalers", {}))
            input_source = "real_oot_data"
        else:
            sample_pool = build_synthetic_inputs(
                input_mode=input_mode,
                batch_size=max(max_bs, 16),
                seq_len=int(manifest["seq_len"]),
                roles=roles,
                k_neighbors=int(manifest.get("k_neighbors", 6)),
                n_nbr_lags=int(manifest.get("n_nbr_lags", 4)),
                seed=args.seed,
            )
            input_source = "synthetic"

        gc.collect()
        rss_before_load = proc.memory_info().rss
        sess = _make_cpu_session(onnx_path, intra_threads=args.threads, inter_threads=args.inter_threads)
        rss_after_load = proc.memory_info().rss
        load_rss_delta_mb = max(0.0, (rss_after_load - rss_before_load) / (1024.0 ** 2))

        pt_model: Optional[torch.nn.Module] = None
        if args.compare_pytorch:
            pt_ckpt_path = Path(str(f_entry.get("pt_ckpt_path", "")))
            if pt_ckpt_path.exists():
                ckpt = _safe_torch_load(pt_ckpt_path)
                pt_model = instantiate_model_from_ckpt(manifest["arch_key"], ckpt)
                del ckpt

        for bs in batch_sizes:
            full_feed = _slice_or_tile_inputs(sample_pool, ordered_names, batch_size=bs, seed=args.seed + bs)
            ort_feed = {name: full_feed[name] for name in active_names}

            stat = _benchmark_ort_session_batch(
                sess=sess,
                output_name=out_name,
                feed=ort_feed,
                batch_size=bs,
                warmup=args.warmup,
                iters=args.iters,
                proc=proc,
                logical_cpus=logical_cpus,
                baseline_rss_bytes=rss_after_load,
            )
            ort_out = stat.pop("_last_out")

            pt_lat_ms: Optional[float] = None
            speedup_x: Optional[float] = None
            pt_max_diff: Optional[float] = None
            if pt_model is not None:
                pt_lat_ms, pt_out = _benchmark_pytorch_cpu_batch(
                    pt_model=pt_model,
                    ordered_input_names=ordered_names,
                    full_feed=full_feed,
                    warmup=args.warmup,
                    iters=args.iters,
                )
                pt_lat_ms = round(pt_lat_ms, 4)
                speedup_x = round(pt_lat_ms / max(stat["lat_mean_ms"], 1e-9), 2)
                pt_max_diff = float(np.max(np.abs(pt_out - ort_out)))

            row = {
                "suite": run["suite"],
                "pipeline_key": run["pipeline_key"],
                "arch_key": manifest["arch_key"],
                "feature_set": run["feature_set"],
                "provider": run["provider"],
                "regime": run["regime"],
                "input_mode": input_mode,
                "loss_name": manifest.get("loss_name", ""),
                "fold": int(f_entry["fold"]),
                "n_folds_total": len(folds),
                "n_params": int(f_entry.get("n_params", 0)),
                "onnx_file_mb": float(f_entry.get("onnx_file_mb", 0.0)),
                "total_onnx_mb": float(manifest.get("total_onnx_mb", 0.0)),
                "pt_file_mb": float(f_entry.get("pt_file_mb", 0.0)),
                "load_rss_delta_mb": round(load_rss_delta_mb, 2),
                "input_source": input_source,
                **stat,
                "pt_lat_mean_ms": pt_lat_ms,
                "speedup_vs_pt": speedup_x,
                "pt_onnx_max_diff": pt_max_diff,
                **oot_eval,
            }
            rows.append(row)

            pt_msg = f" | PT={pt_lat_ms:.2f}ms ({speedup_x:.2f}x)" if pt_lat_ms is not None else ""
            logger.info(
                "  ✓ [%s|%s|%s|F%d|B=%d] %.2f ms (P95=%.2f ms) | %.0f samp/s | RSS=%.1f MB (+%.1f MB) | CPU=%.1f%%%s",
                run["suite"],
                run["pipeline_key"],
                run["regime"],
                int(f_entry["fold"]),
                bs,
                row["lat_mean_ms"],
                row["lat_p95_ms"],
                row["throughput_samples_sec"],
                row["peak_rss_mb"],
                row["load_rss_delta_mb"],
                row["cpu_util_pct"],
                pt_msg,
            )

        del sess, pt_model, sample_pool
        gc.collect()

    run_summary = {
        "suite": run["suite"],
        "pipeline_key": run["pipeline_key"],
        "arch_key": manifest["arch_key"],
        "feature_set": run["feature_set"],
        "provider": run["provider"],
        "regime": run["regime"],
        "n_folds": len(folds),
        "total_onnx_mb": float(manifest.get("total_onnx_mb", 0.0)),
        **oot_eval,
    }
    return rows, run_summary


def _fmt(val: Any, digits: int = 2) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "—"
    return f"{float(val):.{digits}f}"


def _write_reports(
    report_dir: Path,
    pol: str,
    sys_info: Dict[str, Any],
    rows: List[Dict[str, Any]],
    run_summaries: List[Dict[str, Any]],
    skipped: List[Dict[str, str]],
) -> Tuple[Path, Path, Path]:
    report_dir.mkdir(parents=True, exist_ok=True)
    csv_path = report_dir / f"onnx_cpu_benchmark_{pol}.csv"
    json_path = report_dir / f"onnx_cpu_benchmark_{pol}.json"
    md_path = report_dir / f"onnx_cpu_benchmark_{pol}.md"

    df = pd.DataFrame(rows)
    df.to_csv(csv_path, index=False)

    payload = {
        "pollutant": pol,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "system": sys_info,
        "n_benchmark_rows": len(rows),
        "run_summaries": run_summaries,
        "skipped": skipped,
        "rows": rows,
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    has_pt = any(r.get("pt_lat_mean_ms") is not None for r in rows)
    has_oot = any(r.get("oot_mae") is not None for r in rows)

    md: List[str] = [
        f"# DL v1 & v2 ONNX CPU-Only Resource Benchmark ({pol.upper()})",
        "",
        "## System & Execution Environment",
        "",
        f"- **Provider**: `{sys_info['forced_provider']}` (ONNX Runtime `{sys_info['onnxruntime_version']}`)",
        f"- **Platform / CPU**: `{sys_info['platform']}` | `{sys_info['processor']}`",
        f"- **Cores**: {sys_info['physical_cores']} physical / {sys_info['logical_cpus']} logical | RAM: {sys_info['total_ram_gb']} GB",
        f"- **Threads**: `intra_op={sys_info['intra_op_threads']}`, `inter_op={sys_info['inter_op_threads']}`",
        "",
        "## CPU Latency, Memory & Utilization",
        "",
    ]

    hdr = "| Suite | Pipeline | Feature Set | Regime | Batch | Params | ONNX (MB) | Load RSS +MB | Peak RSS (MB) | Mean (ms) | P95 (ms) | Samp/s | CPU % |"
    sep = "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |"
    if has_pt:
        hdr += " PT CPU (ms) | Speedup |"
        sep += " :---: | :---: |"
    md.extend([hdr, sep])

    for r in rows:
        line = (
            f"| `{r['suite']}` | `{r['pipeline_key']}` | `{r['feature_set']}` | `{r['regime']}` | "
            f"{r['batch_size']} | {r['n_params']:,} | {r['onnx_file_mb']:.2f} | "
            f"+{r['load_rss_delta_mb']:.2f} | {r['peak_rss_mb']:.1f} | "
            f"**{r['lat_mean_ms']:.3f}** | {r['lat_p95_ms']:.3f} | {r['throughput_samples_sec']:.1f} | "
            f"{r['cpu_util_pct']:.1f}% |"
        )
        if has_pt:
            line += f" {_fmt(r.get('pt_lat_mean_ms'), 3)} | {_fmt(r.get('speedup_vs_pt'), 2)}x |"
        md.append(line)

    if has_oot:
        md += [
            "",
            "## K-Fold ONNX CPU End-to-End OOT Accuracy & Runtime",
            "",
            "| Suite | Pipeline | Feature Set | Regime | Folds | Total ONNX (MB) | OOT Rows | Prep (s) | Infer (s) | OOT MAE | OOT RMSE | R² |",
            "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
        for s in run_summaries:
            if "oot_mae" not in s:
                continue
            md.append(
                f"| `{s['suite']}` | `{s['pipeline_key']}` | `{s['feature_set']}` | `{s['regime']}` | "
                f"{s['n_folds']} | {s['total_onnx_mb']:.2f} | {s['oot_n_rows']} | "
                f"{s['oot_prep_sec']:.3f} | {s['oot_infer_sec']:.3f} | "
                f"**{s['oot_mae']:.3f}** | {s['oot_rmse']:.3f} | {s['oot_r2']:.4f} |"
            )

    if skipped:
        md += ["", "## Skipped Directories", ""]
        for sk in skipped:
            md.append(f"- `[{sk['suite']}] {sk['pipeline']}/{sk['exp_dir']}`: {sk['reason']}")

    md_path.write_text("\n".join(md) + "\n", encoding="utf-8")
    return csv_path, json_path, md_path


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Benchmark exported DL v1 & DL v2 ONNX models strictly on CPU (latency, RAM, CPU %, OOT accuracy)."
    )
    p.add_argument("--dir-data", "--data-dir", dest="dir_data", default=None, help="External data directory")
    p.add_argument("--dir-output", "--output-dir", "--dir-outputs", "--outputs-dir", dest="dir_output", default=None, help="External outputs directory")
    p.add_argument("--matrix", default=None, help="Optional explicit path to unified_<pol>_matrix.parquet")
    p.add_argument("--onnx-dir", default=None, help="Optional override for ONNX models root (default: <dir-output>/<pol>/models/onnx)")
    p.add_argument("--report-dir", default=None, help="Optional override for benchmark report dir (default: <dir-output>/<pol>/reports/onnx_benchmark)")
    p.add_argument("--pollutant", choices=["pm25", "pm10"], default="pm25", help="Target pollutant (default: pm25)")
    p.add_argument("--suite", choices=["auto", "all", "v1", "v2"], default="all", help="Which DL suite(s) to benchmark (default: all)")
    p.add_argument("--models", default="all", help="Comma-separated models/aliases or 'all'")
    p.add_argument("--feature-sets", default=None, help="Optional comma filter: pure_satellite,full,full_ecmwf")
    p.add_argument("--regimes", default=None, help="Optional comma filter: single24h,day,night")
    p.add_argument("--providers", default=None, help="Optional comma filter: Air4Thai,AirGradient,Combined")
    p.add_argument("--split-date", default="2026-01-01", help="Fallback OOT split date")
    p.add_argument("--tz", default="Asia/Bangkok")
    p.add_argument("--day-start-hour", type=int, default=6)
    p.add_argument("--day-end-hour", type=int, default=18)

    # Benchmark controls
    p.add_argument("--batch-sizes", default="1,64", help="Comma-separated batch sizes for CPU latency profiling (default: 1,64)")
    p.add_argument("--warmup", type=int, default=10, help="Warmup forward iterations per batch size (default: 10)")
    p.add_argument("--iters", type=int, default=50, help="Timed forward iterations per batch size (default: 50)")
    p.add_argument("--threads", type=int, default=0, help="CPU intra-op threads (0=auto, e.g. 1 or 4)")
    p.add_argument("--inter-threads", type=int, default=1, help="ONNX Runtime inter-op threads (default: 1)")
    p.add_argument("--all-folds", action="store_true", default=False, help="Micro-benchmark all folds instead of fold 0 only")
    p.add_argument("--max-folds", type=int, default=None, help="Optional cap on folds per run")
    p.add_argument("--synthetic-only", action="store_true", default=False, help="Skip loading real data matrix and benchmark with synthetic tensors only")
    p.add_argument("--max-eval-rows", type=int, default=None, help="Optional cap on OOT evaluation rows")
    p.add_argument("--eval-batch-size", type=int, default=512, help="Batch size for OOT accuracy evaluation (default: 512)")
    p.add_argument("--compare-pytorch", action="store_true", default=False, help="Also time PyTorch CPU baseline for speedup comparison")
    p.add_argument("--seed", type=int, default=42)
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> None:
    args = parse_args(argv)
    configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)

    # Enforce CPU thread pinning on PyTorch as well if --threads > 0
    if args.threads > 0:
        torch.set_num_threads(int(args.threads))

    pol = args.pollutant.lower()
    target_col = "observed_pm10" if pol == "pm10" else "observed_pm25"
    batch_sizes = [max(1, int(x.strip())) for x in args.batch_sizes.split(",") if x.strip()]
    if not batch_sizes:
        batch_sizes = [1, 64]

    model_filter = expand_model_filter(args.models)
    fs_filter = [x.strip().lower() for x in args.feature_sets.split(",") if x.strip()] if args.feature_sets else None
    regime_filter = [x.strip().lower() for x in args.regimes.split(",") if x.strip()] if args.regimes else None
    prov_filter = [x.strip().lower() for x in args.providers.split(",") if x.strip()] if args.providers else None

    onnx_root = Path(args.onnx_dir).resolve() if args.onnx_dir else (get_models_dir(pol) / "onnx")
    report_dir = Path(args.report_dir).resolve() if args.report_dir else (get_reports_dir(pol) / "onnx_benchmark")

    runs, skipped = discover_onnx_runs(
        onnx_root=onnx_root,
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
        scanned = ", ".join(str(onnx_root / sub) for _, sub in resolve_suites(args.suite))
        logger.warning("No exported ONNX manifests found under [%s]. Run scripts/create_dl_onnx.py first.", scanned)
        return

    df_matrix: Optional[pd.DataFrame] = None
    if not args.synthetic_only:
        try:
            matrix_path = resolve_matrix_path(pol, args.matrix)
            if matrix_path.exists():
                df_matrix = load_unified_matrix_for_eval(matrix_path, target_col=target_col)
                logger.info("Loaded %d rows from %s for real OOT ONNX evaluation.", len(df_matrix), matrix_path)
        except Exception as exc:
            logger.warning("Matrix unavailable (%s); benchmarking CPU resources with synthetic tensors.", exc)

    proc = psutil.Process(os.getpid())
    logical_cpus = psutil.cpu_count(logical=True) or 1
    sys_info = _collect_system_info(args.threads, args.inter_threads)

    logger.info("=" * 80)
    logger.info("⚡ DL ONNX CPU-ONLY BENCHMARK (%s) | Discovered %d run(s)", pol.upper(), len(runs))
    logger.info("  • ONNX Root   : %s", onnx_root)
    logger.info("  • Report Dir  : %s", report_dir)
    logger.info("  • Batch Sizes : %s | Warmup=%d | Iters=%d | Threads=%s",
                batch_sizes, args.warmup, args.iters, sys_info["intra_op_threads"])
    logger.info("=" * 80)

    all_rows: List[Dict[str, Any]] = []
    run_summaries: List[Dict[str, Any]] = []

    for idx, run in enumerate(runs, start=1):
        logger.info("\n▶ Benchmarking [%d/%d]: [%s] %s / %s", idx, len(runs), run["suite"], run["pipeline_key"], run["exp_dir"].name)
        try:
            rows, r_sum = _benchmark_single_run(
                run=run,
                df_matrix=df_matrix,
                batch_sizes=batch_sizes,
                args=args,
                proc=proc,
                logical_cpus=logical_cpus,
            )
            all_rows.extend(rows)
            run_summaries.append(r_sum)
        except Exception as exc:
            logger.exception("Failed benchmarking [%s] %s/%s: %s", run["suite"], run["pipeline_key"], run["exp_dir"].name, exc)

    csv_path, json_path, md_path = _write_reports(
        report_dir=report_dir,
        pol=pol,
        sys_info=sys_info,
        rows=all_rows,
        run_summaries=run_summaries,
        skipped=skipped,
    )

    logger.info("\n" + "=" * 80)
    logger.info("✅ ONNX CPU BENCHMARK COMPLETE (%s): %d row(s) across %d run(s)", pol.upper(), len(all_rows), len(run_summaries))
    logger.info("  • CSV  : %s", csv_path)
    logger.info("  • JSON : %s", json_path)
    logger.info("  • MD   : %s", md_path)
    logger.info("=" * 80)


if __name__ == "__main__":
    main()
