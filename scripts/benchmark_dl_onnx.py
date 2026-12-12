"""
CPU-Only ONNX Resource, Operator Profile & Performance Benchmark for DL v1 & DL v2 Models
Thailand Dust Prediction Satellite (PM2.5 / PM10 Nowcasting)

Benchmarks exported ONNX models created by `scripts/create_dl_onnx.py` strictly on CPU
(`CPUExecutionProvider`), covering both:
  - v1 suite: <dir-output>/<pollutant>/models/onnx/day_night_dl/
  - v2 suite: <dir-output>/<pollutant>/models/onnx/dl_v2/

Collects & logs detailed hardware CPU specifications + per-model CPU resource consumption:
  - CPU & RAM Hardware Specs: CPU model/brand, vendor, architecture, physical/logical cores,
    current/max clock (MHz), L2/L3 cache (when exposed by OS), SIMD/ISA capability (AVX2/AVX512/NEON),
    total/available RAM, ORT & PyTorch versions, and pinned thread configuration
  - Disk Footprint: `.onnx` size (MB/fold & K-fold total), `.pt` size, theoretical INT8 size, `n_params`
  - Memory (RAM & ORT Arena): `load_rss_delta_mb`, `peak_rss_mb`, `infer_rss_delta_mb`,
    `ort_arena_peak_mb`, `ort_activation_mb`, and `mem_per_sample_kb`
  - CPU Utilization & Latency: `cpu_time_sec`, `wall_time_sec`, `cpu_util_pct`, `cpu_util_norm_pct`,
    mean/std/P50/P95/P99 latency (ms), `p99_p50_ratio`, `ms_per_sample`, `throughput_samples_sec`
  - ONNX Graph & ORT Operator Profiling: node counts, top operator CPU time shares (`MatMul`/`Gemm`,
    `Conv`, `LSTM`/`GRU`, `LayerNormalization`, etc.) to pinpoint optimization bottlenecks
  - End-to-End K-Fold OOT Evaluation on `--dir-data`: `oot_prep_sec` vs `oot_infer_sec` (`oot_prep_share_pct`),
    `oot_mae`, `oot_rmse`, `oot_r2`, `oot_aqi_acc` (with automatic synthetic fallback if needed)
  - Optional `--compare-pytorch` CPU baseline latency, speedup ratio, and numerical parity

Exports detailed reports under `<dir-output>/<pollutant>/reports/onnx_benchmark/`:
  - onnx_cpu_benchmark_<pol>.csv       (full benchmark + CPU spec + bottleneck columns)
  - onnx_cpu_op_profile_<pol>.csv      (per-operator CPU time & memory profile per model)
  - onnx_cpu_benchmark_<pol>.json      (complete structured JSON)
  - onnx_cpu_benchmark_<pol>.md        (detailed Markdown report + optimization recommendations)

Usage:
  python scripts/benchmark_dl_onnx.py \\
      --dir-data /content/drive/MyDrive/dust_project/data \\
      --dir-output /content/drive/MyDrive/dust_project/outputs \\
      --pollutant pm25 --suite all --models all --batch-sizes 1,64 --compare-pytorch
"""

from __future__ import annotations

import argparse
from collections import Counter
import gc
import json
import logging
import os
import platform
import shutil
import subprocess
import sys
import tempfile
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
import onnx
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
    enable_profiling: bool = False,
    profile_prefix: Optional[str] = None,
) -> ort.InferenceSession:
    opts = ort.SessionOptions()
    opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
    if intra_threads > 0:
        opts.intra_op_num_threads = int(intra_threads)
    if inter_threads > 0:
        opts.inter_op_num_threads = int(inter_threads)
    if enable_profiling:
        opts.enable_profiling = True
        if profile_prefix:
            opts.profile_file_prefix = profile_prefix
    sess = ort.InferenceSession(
        str(onnx_path),
        sess_options=opts,
        providers=["CPUExecutionProvider"],
    )
    active = sess.get_providers()
    if active != ["CPUExecutionProvider"]:
        logger.warning("Expected ['CPUExecutionProvider'], got %s", active)
    return sess


def _read_cpu_details_os() -> Dict[str, Any]:
    """Extracts detailed CPU brand, vendor, cache, and SIMD flags across Windows, Linux, and macOS."""
    details: Dict[str, Any] = {
        "cpu_brand": platform.processor() or platform.machine(),
        "cpu_vendor": None,
        "cpu_cache_info": None,
        "cpu_isa_flags": None,
        "registry_mhz": None,
    }
    sys_name = platform.system().lower()

    if sys_name == "windows":
        try:
            import winreg
            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            ) as key:
                try:
                    details["cpu_brand"] = str(winreg.QueryValueEx(key, "ProcessorNameString")[0]).strip()
                except Exception:
                    pass
                try:
                    details["cpu_vendor"] = str(winreg.QueryValueEx(key, "VendorIdentifier")[0]).strip()
                except Exception:
                    pass
                try:
                    details["registry_mhz"] = float(winreg.QueryValueEx(key, "~MHz")[0])
                except Exception:
                    pass
        except Exception:
            pass
        try:
            ps_cmd = "(Get-CimInstance Win32_Processor | Select-Object -First 1 L2CacheSize,L3CacheSize) | ConvertTo-Json"
            out = subprocess.check_output(
                ["powershell", "-NoProfile", "-Command", ps_cmd],
                text=True,
                timeout=3,
                stderr=subprocess.DEVNULL,
            )
            c_info = json.loads(out)
            caches: List[str] = []
            for label, field in (("L2", "L2CacheSize"), ("L3", "L3CacheSize")):
                kb = c_info.get(field)
                if kb:
                    kb_f = float(kb)
                    caches.append(f"{label}={kb_f / 1024.0:.1f} MB" if kb_f >= 1024 else f"{label}={int(kb_f)} KB")
            if caches:
                details["cpu_cache_info"] = "; ".join(caches)
        except Exception:
            pass
    elif sys_name == "linux":
        cpuinfo_path = Path("/proc/cpuinfo")
        if cpuinfo_path.exists():
            try:
                text = cpuinfo_path.read_text(encoding="utf-8", errors="ignore")
                flags_set: set[str] = set()
                for line in text.splitlines():
                    if ":" not in line:
                        continue
                    k, v = [p.strip() for p in line.split(":", 1)]
                    if k == "model name" and v:
                        details["cpu_brand"] = v
                    elif k == "vendor_id" and v and not details["cpu_vendor"]:
                        details["cpu_vendor"] = v
                    elif k == "cache size" and v and not details["cpu_cache_info"]:
                        details["cpu_cache_info"] = v
                    elif k == "cpu MHz" and v and details["registry_mhz"] is None:
                        try:
                            details["registry_mhz"] = float(v)
                        except ValueError:
                            pass
                    elif k in ("flags", "Features") and v and not flags_set:
                        interesting = ("avx512f", "avx512_vnni", "avx2", "avx", "fma", "f16c", "sse4_2", "neon", "asimd")
                        tokens = set(v.lower().split())
                        flags_set.update(f for f in interesting if f in tokens)
                if flags_set:
                    details["cpu_isa_flags"] = ",".join(sorted(flags_set))
            except Exception:
                pass
        if shutil.which("lscpu"):
            try:
                out = subprocess.check_output(["lscpu"], text=True, timeout=2, stderr=subprocess.DEVNULL)
                caches: List[str] = []
                for line in out.splitlines():
                    if ":" not in line:
                        continue
                    k, v = [p.strip() for p in line.split(":", 1)]
                    if k in ("L1d cache", "L1i cache", "L2 cache", "L3 cache"):
                        caches.append(f"{k.replace(' cache', '')}={v}")
                    elif k == "Model name" and v and details["cpu_brand"] == (platform.processor() or platform.machine()):
                        details["cpu_brand"] = v
                if caches:
                    details["cpu_cache_info"] = "; ".join(caches)
            except Exception:
                pass
    elif sys_name == "darwin" and shutil.which("sysctl"):
        try:
            brand = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True, timeout=2).strip()
            if brand:
                details["cpu_brand"] = brand
        except Exception:
            pass

    return details


def _collect_system_info(intra_threads: int, inter_threads: int) -> Dict[str, Any]:
    vm = psutil.virtual_memory()
    freq = psutil.cpu_freq()
    os_cpu = _read_cpu_details_os()

    try:
        pt_cpu_cap = str(torch.backends.cpu.get_cpu_capability())
    except Exception:
        pt_cpu_cap = "unknown"

    isa_display = os_cpu["cpu_isa_flags"] or pt_cpu_cap
    if os_cpu["cpu_isa_flags"] and pt_cpu_cap and pt_cpu_cap.lower() not in os_cpu["cpu_isa_flags"].lower():
        isa_display = f"{pt_cpu_cap} ({os_cpu['cpu_isa_flags']})"

    freq_cur = round(float(freq.current), 1) if freq and freq.current else os_cpu["registry_mhz"]
    freq_max = round(float(freq.max), 1) if freq and freq.max else os_cpu["registry_mhz"]
    freq_min = round(float(freq.min), 1) if freq and freq.min else None

    return {
        "platform": platform.platform(),
        "architecture": platform.machine(),
        "cpu_brand": os_cpu["cpu_brand"],
        "cpu_vendor": os_cpu["cpu_vendor"] or "unknown",
        "cpu_cache_info": os_cpu["cpu_cache_info"] or "N/A",
        "cpu_simd_capability": isa_display,
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cpus": psutil.cpu_count(logical=True),
        "cpu_freq_current_mhz": freq_cur,
        "cpu_freq_max_mhz": freq_max,
        "cpu_freq_min_mhz": freq_min,
        "total_ram_gb": round(float(vm.total) / (1024.0 ** 3), 2),
        "available_ram_gb": round(float(vm.available) / (1024.0 ** 3), 2),
        "used_ram_gb": round(float(vm.used) / (1024.0 ** 3), 2),
        "ram_used_pct": round(float(vm.percent), 1),
        "python_version": platform.python_version(),
        "pytorch_version": torch.__version__,
        "onnxruntime_version": ort.__version__,
        "available_ort_providers": ort.get_available_providers(),
        "forced_provider": "CPUExecutionProvider",
        "intra_op_threads": intra_threads if intra_threads > 0 else "auto",
        "inter_op_threads": inter_threads if inter_threads > 0 else "auto",
    }


def _log_system_specs(sys_info: Dict[str, Any]) -> None:
    logger.info("=" * 84)
    logger.info("🖥️  CPU & SYSTEM SPECIFICATIONS (CPU-ONLY EXECUTION)")
    logger.info("  • CPU Model       : %s (%s | %s)", sys_info["cpu_brand"], sys_info["cpu_vendor"], sys_info["architecture"])
    logger.info("  • Cores / Threads : %s physical / %s logical | Freq: cur=%s MHz, max=%s MHz",
                sys_info["physical_cores"], sys_info["logical_cpus"],
                sys_info["cpu_freq_current_mhz"], sys_info["cpu_freq_max_mhz"])
    logger.info("  • Cache / SIMD    : Cache=%s | SIMD=%s", sys_info["cpu_cache_info"], sys_info["cpu_simd_capability"])
    logger.info("  • System RAM      : %.2f GB total | %.2f GB available (%.1f%% used)",
                sys_info["total_ram_gb"], sys_info["available_ram_gb"], sys_info["ram_used_pct"])
    logger.info("  • Runtime         : ORT %s (%s) | PyTorch %s | Python %s",
                sys_info["onnxruntime_version"], sys_info["forced_provider"],
                sys_info["pytorch_version"], sys_info["python_version"])
    logger.info("  • ORT Thread Pool : intra_op=%s | inter_op=%s",
                sys_info["intra_op_threads"], sys_info["inter_op_threads"])
    logger.info("=" * 84)


def _inspect_onnx_graph(onnx_path: Path) -> Dict[str, Any]:
    """Counts ONNX graph nodes and operator families for static bottleneck analysis."""
    model = onnx.load(str(onnx_path), load_external_data=False)
    op_counts = Counter(node.op_type for node in model.graph.node)
    total_nodes = int(sum(op_counts.values()))
    top_ops_str = ", ".join(f"{op}:{cnt}" for op, cnt in op_counts.most_common(6))
    return {
        "onnx_node_count": total_nodes,
        "onnx_op_counts": dict(op_counts),
        "top_onnx_ops": top_ops_str,
    }


def _profile_ort_operators(
    onnx_path: Path,
    feed: Dict[str, np.ndarray],
    output_name: str,
    intra_threads: int,
    inter_threads: int,
    iters: int = 5,
) -> Dict[str, Any]:
    """Runs an isolated ORT profiling pass to measure per-operator CPU time and arena memory."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        prefix = str(Path(tmp_dir) / "ort_prof")
        sess = _make_cpu_session(
            onnx_path,
            intra_threads=intra_threads,
            inter_threads=inter_threads,
            enable_profiling=True,
            profile_prefix=prefix,
        )
        _ = sess.run([output_name], feed)  # warmup
        for _ in range(max(1, iters)):
            _ = sess.run([output_name], feed)
        prof_path = Path(sess.end_profiling())
        del sess

        with open(prof_path, "r", encoding="utf-8") as f:
            events = json.load(f)

    op_stats: Dict[str, Dict[str, Any]] = {}
    max_arena_bytes = 0
    total_act_bytes = 0
    total_dur_us = 0.0

    for ev in events:
        if ev.get("cat") != "Node":
            continue
        args = ev.get("args", {}) or {}
        op_name = str(args.get("op_name", "Unknown"))
        dur_us = float(ev.get("dur", 0.0))
        total_dur_us += dur_us

        arena_peak = int(args.get("mem_in_use_peak", 0) or 0)
        act_bytes = int(args.get("activation_size", 0) or 0)
        param_bytes = int(args.get("parameter_size", 0) or 0)
        max_arena_bytes = max(max_arena_bytes, arena_peak)
        total_act_bytes += act_bytes

        rec = op_stats.setdefault(op_name, {
            "op_name": op_name,
            "exec_count": 0,
            "total_dur_us": 0.0,
            "total_activation_bytes": 0,
            "total_param_bytes": 0,
        })
        rec["exec_count"] += 1
        rec["total_dur_us"] += dur_us
        rec["total_activation_bytes"] += act_bytes
        rec["total_param_bytes"] += param_bytes

    n_runs = max(1, iters) + 1  # warmup + iters
    sorted_ops = sorted(op_stats.values(), key=lambda x: x["total_dur_us"], reverse=True)
    op_rows: List[Dict[str, Any]] = []
    for rec in sorted_ops:
        pct = (rec["total_dur_us"] / total_dur_us * 100.0) if total_dur_us > 0 else 0.0
        op_rows.append({
            "op_name": rec["op_name"],
            "calls_per_infer": round(rec["exec_count"] / n_runs, 2),
            "dur_us_per_infer": round(rec["total_dur_us"] / n_runs, 2),
            "cpu_time_share_pct": round(pct, 2),
            "activation_kb_per_infer": round(rec["total_activation_bytes"] / n_runs / 1024.0, 2),
            "param_kb_per_infer": round(rec["total_param_bytes"] / n_runs / 1024.0, 2),
        })

    def _group_pct(names: Sequence[str]) -> float:
        return round(sum(r["cpu_time_share_pct"] for r in op_rows if r["op_name"] in names), 2)

    top_labels = [
        f"{r['op_name']} ({r['cpu_time_share_pct']:.1f}%, {r['dur_us_per_infer'] / 1000.0:.3f}ms)"
        for r in op_rows[:3]
    ]
    while len(top_labels) < 3:
        top_labels.append("—")

    return {
        "ort_arena_peak_mb": round(max_arena_bytes / (1024.0 ** 2), 3),
        "ort_activation_mb": round((total_act_bytes / n_runs) / (1024.0 ** 2), 3),
        "matmul_gemm_pct": _group_pct(("MatMul", "Gemm", "QLinearMatMul", "MatMulInteger", "FusedMatMul")),
        "conv_pct": _group_pct(("Conv", "QLinearConv", "ConvInteger", "FusedConv")),
        "rnn_pct": _group_pct(("LSTM", "GRU", "RNN")),
        "norm_softmax_pct": _group_pct(("LayerNormalization", "SkipLayerNormalization", "Softmax")),
        "top_cpu_op_1": top_labels[0],
        "top_cpu_op_2": top_labels[1],
        "top_cpu_op_3": top_labels[2],
        "op_rows": op_rows,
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
    min_bench_sec: float,
    proc: psutil.Process,
    logical_cpus: int,
    baseline_rss_bytes: int,
) -> Dict[str, Any]:
    for _ in range(max(1, warmup)):
        _ = sess.run([output_name], feed)

    latencies_ms: List[float] = []
    min_iters = max(1, int(iters))
    max_iters = max(min_iters, 5000)
    with _PeakRssSampler(proc) as sampler:
        cpu_0 = proc.cpu_times()
        wall_0 = time.perf_counter()
        while len(latencies_ms) < max_iters:
            t0 = time.perf_counter()
            out = sess.run([output_name], feed)[0]
            latencies_ms.append((time.perf_counter() - t0) * 1000.0)
            if len(latencies_ms) >= min_iters and (time.perf_counter() - wall_0) >= min_bench_sec:
                break
        wall_sec = max(time.perf_counter() - wall_0, 1e-9)
        cpu_1 = proc.cpu_times()
        cpu_sec = max((cpu_1.user + cpu_1.system) - (cpu_0.user + cpu_0.system), 0.0)

    lat_arr = np.asarray(latencies_ms, dtype=np.float64)
    mean_ms = float(np.mean(lat_arr))
    p50_ms = float(np.percentile(lat_arr, 50))
    p95_ms = float(np.percentile(lat_arr, 95))
    p99_ms = float(np.percentile(lat_arr, 99))
    peak_rss_mb = sampler.peak_rss_bytes / (1024.0 ** 2)
    infer_rss_delta_mb = max(0.0, (sampler.peak_rss_bytes - baseline_rss_bytes) / (1024.0 ** 2))
    cpu_util_pct = (cpu_sec / wall_sec) * 100.0
    cpu_util_norm_pct = cpu_util_pct / max(1, logical_cpus)
    throughput = (batch_size * 1000.0) / max(mean_ms, 1e-9)

    return {
        "batch_size": int(batch_size),
        "n_timed_iters": len(latencies_ms),
        "lat_mean_ms": round(mean_ms, 4),
        "lat_std_ms": round(float(np.std(lat_arr)), 4),
        "lat_p50_ms": round(p50_ms, 4),
        "lat_p95_ms": round(p95_ms, 4),
        "lat_p99_ms": round(p99_ms, 4),
        "p99_p50_ratio": round(p99_ms / max(p50_ms, 1e-6), 2),
        "ms_per_sample": round(mean_ms / max(1, batch_size), 5),
        "throughput_samples_sec": round(throughput, 2),
        "samp_per_core_sec": round(throughput / max(1, logical_cpus), 2),
        "wall_time_sec": round(wall_sec, 4),
        "cpu_time_sec": round(cpu_sec, 4),
        "cpu_util_pct": round(cpu_util_pct, 1),
        "cpu_util_norm_pct": round(cpu_util_norm_pct, 1),
        "peak_rss_mb": round(peak_rss_mb, 2),
        "infer_rss_delta_mb": round(infer_rss_delta_mb, 2),
        "mem_per_sample_kb": round((infer_rss_delta_mb * 1024.0) / max(1, batch_size), 2),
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
    total_sec = prep_sec_total + infer_sec_total
    prep_share = (prep_sec_total / total_sec * 100.0) if total_sec > 0 else 0.0
    return {
        "oot_n_rows": int(n_rows),
        "oot_prep_sec": round(prep_sec_total, 4),
        "oot_infer_sec": round(infer_sec_total, 4),
        "oot_total_sec": round(total_sec, 4),
        "oot_prep_share_pct": round(prep_share, 1),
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
    sys_info: Dict[str, Any],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], Dict[str, Any]]:
    manifest = run["manifest"]
    folds = run["folds"]
    if args.max_folds is not None and args.max_folds > 0:
        folds = folds[: args.max_folds]

    logical_cpus = int(sys_info.get("logical_cpus") or 1)
    input_mode = str(manifest["input_mode"])
    ordered_names = list(manifest["ordered_input_names"])
    roles = manifest["roles"]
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

    profile_folds = folds if args.all_folds else folds[:1]
    max_bs = max(batch_sizes)
    rows: List[Dict[str, Any]] = []
    op_profile_rows: List[Dict[str, Any]] = []

    for f_entry in profile_folds:
        onnx_path: Path = f_entry["onnx_path"]
        active_names = [s["name"] for s in f_entry["input_specs"]]
        out_name = str(f_entry["output_name"])
        graph_info = _inspect_onnx_graph(onnx_path)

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
                min_bench_sec=args.min_bench_sec,
                proc=proc,
                logical_cpus=logical_cpus,
                baseline_rss_bytes=rss_after_load,
            )
            ort_out = stat.pop("_last_out")

            op_prof: Dict[str, Any] = {
                "ort_arena_peak_mb": None,
                "ort_activation_mb": None,
                "matmul_gemm_pct": None,
                "conv_pct": None,
                "rnn_pct": None,
                "norm_softmax_pct": None,
                "top_cpu_op_1": "—",
                "top_cpu_op_2": "—",
                "top_cpu_op_3": "—",
            }
            if not args.skip_op_profile:
                prof_res = _profile_ort_operators(
                    onnx_path=onnx_path,
                    feed=ort_feed,
                    output_name=out_name,
                    intra_threads=args.threads,
                    inter_threads=args.inter_threads,
                    iters=min(5, max(2, args.iters // 5)),
                )
                for r_op in prof_res.pop("op_rows", []):
                    op_profile_rows.append({
                        "suite": run["suite"],
                        "pipeline_key": run["pipeline_key"],
                        "arch_key": manifest["arch_key"],
                        "feature_set": run["feature_set"],
                        "regime": run["regime"],
                        "fold": int(f_entry["fold"]),
                        "batch_size": int(bs),
                        **r_op,
                    })
                op_prof = prof_res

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

            onnx_mb = float(f_entry.get("onnx_file_mb", 0.0))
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
                "onnx_file_mb": onnx_mb,
                "est_int8_mb": round(onnx_mb * 0.25, 4),
                "total_onnx_mb": float(manifest.get("total_onnx_mb", 0.0)),
                "pt_file_mb": float(f_entry.get("pt_file_mb", 0.0)),
                "onnx_node_count": graph_info["onnx_node_count"],
                "top_onnx_ops": graph_info["top_onnx_ops"],
                "load_rss_delta_mb": round(load_rss_delta_mb, 2),
                "input_source": input_source,
                "cpu_brand": sys_info["cpu_brand"],
                "physical_cores": sys_info["physical_cores"],
                "logical_cpus": logical_cpus,
                "cpu_freq_max_mhz": sys_info["cpu_freq_max_mhz"],
                "cpu_simd_capability": sys_info["cpu_simd_capability"],
                "intra_op_threads": sys_info["intra_op_threads"],
                **stat,
                **op_prof,
                "pt_lat_mean_ms": pt_lat_ms,
                "speedup_vs_pt": speedup_x,
                "pt_onnx_max_diff": pt_max_diff,
                **oot_eval,
            }
            rows.append(row)

            pt_msg = f" | PT={pt_lat_ms:.2f}ms ({speedup_x:.2f}x)" if pt_lat_ms is not None else ""
            op_msg = f" | TopOp={op_prof['top_cpu_op_1']}" if op_prof["top_cpu_op_1"] != "—" else ""
            logger.info(
                "  ✓ [%s|%s|%s|F%d|B=%d] %.2f ms (P50=%.2f P95=%.2f) | %.0f samp/s | RSS=%.1f MB (+%.1f) | CPU=%.1f%%%s%s",
                run["suite"],
                run["pipeline_key"],
                run["regime"],
                int(f_entry["fold"]),
                bs,
                row["lat_mean_ms"],
                row["lat_p50_ms"],
                row["lat_p95_ms"],
                row["throughput_samples_sec"],
                row["peak_rss_mb"],
                row["load_rss_delta_mb"],
                row["cpu_util_pct"],
                pt_msg,
                op_msg,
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
    return rows, op_profile_rows, run_summary


def _build_optimization_insights(
    rows: List[Dict[str, Any]],
    run_summaries: List[Dict[str, Any]],
    sys_info: Dict[str, Any],
) -> List[str]:
    """Derives concrete, data-driven CPU optimization insights strictly from measured benchmark data."""
    if not rows:
        return []
    insights: List[str] = []
    df = pd.DataFrame(rows)

    # 1. Fastest & slowest at smallest batch size (typically B=1 online latency)
    min_bs = int(df["batch_size"].min())
    df_b1 = df[df["batch_size"] == min_bs].sort_values("lat_mean_ms")
    if not df_b1.empty:
        fast = df_b1.iloc[0]
        slow = df_b1.iloc[-1]
        insights.append(
            f"**Online Single-Sample Latency (B={min_bs})**: Fastest is `{fast['suite']}/{fast['pipeline_key']}` "
            f"(`{fast['lat_mean_ms']:.3f} ms`), while slowest is `{slow['suite']}/{slow['pipeline_key']}` "
            f"(`{slow['lat_mean_ms']:.3f} ms`, **{slow['lat_mean_ms'] / max(fast['lat_mean_ms'], 1e-6):.1f}x** slower)."
        )

    # 2. Largest batch throughput
    max_bs = int(df["batch_size"].max())
    if max_bs > min_bs:
        df_bm = df[df["batch_size"] == max_bs].sort_values("throughput_samples_sec", ascending=False)
        top_tp = df_bm.iloc[0]
        b1_match = df_b1[df_b1["pipeline_key"] == top_tp["pipeline_key"]]
        scale_note = ""
        if not b1_match.empty:
            gain = top_tp["throughput_samples_sec"] / max(float(b1_match.iloc[0]["throughput_samples_sec"]), 1e-6)
            scale_note = f" ({gain:.1f}x higher throughput than B={min_bs})"
        insights.append(
            f"**Batch Scaling (B={max_bs})**: Peak throughput reaches `{top_tp['throughput_samples_sec']:.1f} samples/s` "
            f"on `{top_tp['suite']}/{top_tp['pipeline_key']}`{scale_note}; batching grid/station inference to B>={max_bs} "
            f"amortizes ONNX runtime dispatch overhead."
        )

    # 3. Quantization (INT8) candidates based on MatMul/Gemm share
    if "matmul_gemm_pct" in df.columns and df["matmul_gemm_pct"].notna().any():
        mm_heavy = df[df["batch_size"] == max_bs].dropna(subset=["matmul_gemm_pct"])
        mm_heavy = mm_heavy[mm_heavy["matmul_gemm_pct"] >= 35.0].sort_values("matmul_gemm_pct", ascending=False)
        if not mm_heavy.empty:
            names = ", ".join(f"`{r['pipeline_key']}` ({r['matmul_gemm_pct']:.1f}%)" for _, r in mm_heavy.head(4).iterrows())
            simd = str(sys_info.get("cpu_simd_capability", ""))
            insights.append(
                f"**INT8 Dynamic Quantization Candidates**: {names} spend >=35% of CPU op time in `MatMul`/`Gemm`. "
                f"On `{simd}` CPUs, `onnxruntime.quantization.quantize_dynamic` (`QInt8`) can shrink weights ~4x and accelerate linear layers (verify MAE delta on OOT)."
            )

    # 4. Sequential / RNN bottlenecks
    if "rnn_pct" in df.columns and df["rnn_pct"].notna().any():
        rnn_rows = df[df["batch_size"] == max_bs].dropna(subset=["rnn_pct"])
        rnn_rows = rnn_rows[rnn_rows["rnn_pct"] >= 20.0].sort_values("rnn_pct", ascending=False)
        if not rnn_rows.empty:
            names = ", ".join(f"`{r['pipeline_key']}` ({r['rnn_pct']:.1f}%)" for _, r in rnn_rows.iterrows())
            insights.append(
                f"**Sequential RNN Bottleneck**: {names} spend >=20% of CPU time in `LSTM`/`GRU` recurrence, which limits intra-op thread scaling; "
                f"prefer `Conv`/TCN-based architectures or multi-process worker parallelism across stations/folds."
            )

    # 5. Prep vs ONNX Infer ratio on OOT
    oot_rows = [s for s in run_summaries if "oot_prep_share_pct" in s]
    if oot_rows:
        prep_dom = [s for s in oot_rows if s["oot_prep_share_pct"] >= 50.0]
        if prep_dom:
            names = ", ".join(f"`{s['pipeline_key']}` ({s['oot_prep_share_pct']:.1f}% prep)" for s in prep_dom[:4])
            insights.append(
                f"**Data Prep vs Inference Bottleneck**: For {names}, CPU preprocessing (`CausalTimelineIndex` / scaling / graph lookup) "
                f"takes >=50% of total OOT runtime. Optimizing timeline caching or sharing one timeline across folds will yield larger end-to-end speedups than model-level tweaks alone."
            )

    # 6. Tail latency jitter
    high_jitter = df[df["p99_p50_ratio"] >= 2.0].sort_values("p99_p50_ratio", ascending=False)
    if not high_jitter.empty:
        r0 = high_jitter.iloc[0]
        insights.append(
            f"**Tail Latency Jitter**: `{r0['pipeline_key']}` (B={int(r0['batch_size'])}) showed `P99/P50 = {r0['p99_p50_ratio']:.2f}x` "
            f"(P50={r0['lat_p50_ms']:.2f} ms vs P99={r0['lat_p99_ms']:.2f} ms). Pinning `--threads 1` or `--threads <physical_cores>` often stabilizes P99 on shared CPUs."
        )

    return insights


def _log_console_summary(
    sys_info: Dict[str, Any],
    rows: List[Dict[str, Any]],
    run_summaries: List[Dict[str, Any]],
    insights: List[str],
) -> None:
    if not rows:
        return
    logger.info("\n" + "=" * 116)
    logger.info("📊 ONNX CPU BENCHMARK SUMMARY (%s | %s logical CPUs | threads=%s)",
                sys_info["cpu_brand"], sys_info["logical_cpus"], sys_info["intra_op_threads"])
    logger.info("-" * 116)
    header = (
        f"{'Suite':<4} {'Pipeline':<16} {'Regime':<9} {'B':>4} {'ONNX MB':>7} "
        f"{'Mean ms':>8} {'P95 ms':>8} {'Samp/s':>8} {'RSS MB':>8} {'Arena MB':>8} {'CPU %':>7} {'Top Op Bottleneck':<26}"
    )
    logger.info(header)
    logger.info("-" * 116)
    for r in rows:
        arena = f"{r['ort_arena_peak_mb']:.2f}" if r.get("ort_arena_peak_mb") is not None else "—"
        top_op = str(r.get("top_cpu_op_1", "—"))[:26]
        logger.info(
            f"{r['suite']:<4} {r['pipeline_key']:<16} {r['regime']:<9} {r['batch_size']:>4} "
            f"{r['onnx_file_mb']:>7.2f} {r['lat_mean_ms']:>8.3f} {r['lat_p95_ms']:>8.3f} "
            f"{r['throughput_samples_sec']:>8.1f} {r['peak_rss_mb']:>8.1f} {arena:>8} "
            f"{r['cpu_util_pct']:>6.1f}% {top_op:<26}"
        )

    oot_rows = [s for s in run_summaries if "oot_mae" in s]
    if oot_rows:
        logger.info("-" * 116)
        logger.info("🎯 K-FOLD OOT EVALUATION SUMMARY (Prep vs ONNX CPU Infer)")
        for s in oot_rows:
            logger.info(
                "  • [%s] %-16s (%-9s | %d folds, %.2f MB): rows=%d | prep=%.3fs (%.1f%%) | infer=%.3fs | MAE=%.3f | RMSE=%.3f | R2=%.4f",
                s["suite"], s["pipeline_key"], s["regime"], s["n_folds"], s["total_onnx_mb"],
                s["oot_n_rows"], s["oot_prep_sec"], s["oot_prep_share_pct"], s["oot_infer_sec"],
                s["oot_mae"], s["oot_rmse"], s["oot_r2"],
            )

    if insights:
        logger.info("-" * 116)
        logger.info("💡 OPTIMIZATION INSIGHTS")
        for ins in insights:
            logger.info("  • %s", ins.replace("**", "").replace("`", ""))
    logger.info("=" * 116)


def _fmt(val: Any, digits: int = 2) -> str:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return "—"
    return f"{float(val):.{digits}f}"


def _write_reports(
    report_dir: Path,
    pol: str,
    sys_info: Dict[str, Any],
    rows: List[Dict[str, Any]],
    op_profile_rows: List[Dict[str, Any]],
    run_summaries: List[Dict[str, Any]],
    insights: List[str],
    skipped: List[Dict[str, str]],
) -> Tuple[Path, Path, Path, Optional[Path]]:
    report_dir.mkdir(parents=True, exist_ok=True)
    csv_path = report_dir / f"onnx_cpu_benchmark_{pol}.csv"
    json_path = report_dir / f"onnx_cpu_benchmark_{pol}.json"
    md_path = report_dir / f"onnx_cpu_benchmark_{pol}.md"
    op_csv_path: Optional[Path] = None

    df = pd.DataFrame(rows)
    df.to_csv(csv_path, index=False)

    if op_profile_rows:
        op_csv_path = report_dir / f"onnx_cpu_op_profile_{pol}.csv"
        pd.DataFrame(op_profile_rows).to_csv(op_csv_path, index=False)

    payload = {
        "pollutant": pol,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "system": sys_info,
        "n_benchmark_rows": len(rows),
        "run_summaries": run_summaries,
        "optimization_insights": insights,
        "skipped": skipped,
        "rows": rows,
        "op_profiles": op_profile_rows,
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    has_pt = any(r.get("pt_lat_mean_ms") is not None for r in rows)
    has_op = any(r.get("ort_arena_peak_mb") is not None for r in rows)
    has_oot = any(r.get("oot_mae") is not None for r in run_summaries)

    md: List[str] = [
        f"# DL v1 & v2 ONNX CPU-Only Resource & Optimization Benchmark ({pol.upper()})",
        "",
        "## 1. Hardware & CPU Specifications",
        "",
        "| Property | Value |",
        "| :--- | :--- |",
        f"| **CPU Model** | `{sys_info['cpu_brand']}` ({sys_info['cpu_vendor']}) |",
        f"| **Architecture / OS** | `{sys_info['architecture']}` / `{sys_info['platform']}` |",
        f"| **Cores / Threads** | {sys_info['physical_cores']} physical / {sys_info['logical_cpus']} logical |",
        f"| **CPU Clock (MHz)** | Current: `{sys_info['cpu_freq_current_mhz']}` / Max: `{sys_info['cpu_freq_max_mhz']}` |",
        f"| **Cache / SIMD ISA** | Cache: `{sys_info['cpu_cache_info']}` / SIMD: `{sys_info['cpu_simd_capability']}` |",
        f"| **System RAM** | {sys_info['total_ram_gb']} GB total ({sys_info['available_ram_gb']} GB available, {sys_info['ram_used_pct']}% used) |",
        f"| **Execution Provider** | `{sys_info['forced_provider']}` (ONNX Runtime `{sys_info['onnxruntime_version']}`, PyTorch `{sys_info['pytorch_version']}`) |",
        f"| **Thread Pool** | `intra_op={sys_info['intra_op_threads']}`, `inter_op={sys_info['inter_op_threads']}` |",
        "",
        "## 2. CPU Latency, Throughput, Memory & Utilization",
        "",
    ]

    hdr = "| Suite | Pipeline | Feature Set | Regime | Batch | Params | ONNX (MB) | Est INT8 (MB) | Load +MB | Peak RSS (MB) | Mean (ms) | P50 (ms) | P95 (ms) | P99/P50 | ms/sample | Samp/s | CPU % |"
    sep = "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |"
    if has_pt:
        hdr += " PT CPU (ms) | Speedup |"
        sep += " :---: | :---: |"
    md.extend([hdr, sep])

    for r in rows:
        line = (
            f"| `{r['suite']}` | `{r['pipeline_key']}` | `{r['feature_set']}` | `{r['regime']}` | "
            f"{r['batch_size']} | {r['n_params']:,} | {r['onnx_file_mb']:.2f} | {r['est_int8_mb']:.2f} | "
            f"+{r['load_rss_delta_mb']:.2f} | {r['peak_rss_mb']:.1f} | "
            f"**{r['lat_mean_ms']:.3f}** | {r['lat_p50_ms']:.3f} | {r['lat_p95_ms']:.3f} | "
            f"{r['p99_p50_ratio']:.2f}x | {r['ms_per_sample']:.4f} | {r['throughput_samples_sec']:.1f} | "
            f"{r['cpu_util_pct']:.1f}% |"
        )
        if has_pt:
            line += f" {_fmt(r.get('pt_lat_mean_ms'), 3)} | {_fmt(r.get('speedup_vs_pt'), 2)}x |"
        md.append(line)

    if has_op:
        md += [
            "",
            "## 3. ONNX Graph & Operator CPU Bottleneck Breakdown",
            "",
            "| Suite | Pipeline | Regime | Batch | Nodes | Arena Peak (MB) | Act (MB) | MatMul/Gemm % | Conv % | RNN % | Norm/Softmax % | Top CPU Bottleneck Operators |",
            "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
        ]
        for r in rows:
            if r.get("ort_arena_peak_mb") is None:
                continue
            tops = " ; ".join(x for x in (r["top_cpu_op_1"], r["top_cpu_op_2"], r["top_cpu_op_3"]) if x != "—")
            md.append(
                f"| `{r['suite']}` | `{r['pipeline_key']}` | `{r['regime']}` | {r['batch_size']} | "
                f"{r['onnx_node_count']} | {r['ort_arena_peak_mb']:.2f} | {r['ort_activation_mb']:.2f} | "
                f"{r['matmul_gemm_pct']:.1f}% | {r['conv_pct']:.1f}% | {r['rnn_pct']:.1f}% | "
                f"{r['norm_softmax_pct']:.1f}% | {tops} |"
            )

    if has_oot:
        md += [
            "",
            "## 4. K-Fold ONNX CPU End-to-End OOT Accuracy & Runtime Breakdown",
            "",
            "| Suite | Pipeline | Feature Set | Regime | Folds | Total ONNX (MB) | OOT Rows | Prep (s) | Prep % | Infer (s) | OOT MAE | OOT RMSE | R² |",
            "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
        for s in run_summaries:
            if "oot_mae" not in s:
                continue
            md.append(
                f"| `{s['suite']}` | `{s['pipeline_key']}` | `{s['feature_set']}` | `{s['regime']}` | "
                f"{s['n_folds']} | {s['total_onnx_mb']:.2f} | {s['oot_n_rows']} | "
                f"{s['oot_prep_sec']:.3f} | {s['oot_prep_share_pct']:.1f}% | {s['oot_infer_sec']:.3f} | "
                f"**{s['oot_mae']:.3f}** | {s['oot_rmse']:.3f} | {s['oot_r2']:.4f} |"
            )

    if insights:
        md += ["", "## 5. CPU Optimization Findings & Next Steps", ""]
        for ins in insights:
            md.append(f"- {ins}")

    if skipped:
        md += ["", "## 6. Skipped Directories", ""]
        for sk in skipped:
            md.append(f"- `[{sk['suite']}] {sk['pipeline']}/{sk['exp_dir']}`: {sk['reason']}")

    md_path.write_text("\n".join(md) + "\n", encoding="utf-8")
    return csv_path, json_path, md_path, op_csv_path


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Benchmark exported DL v1 & DL v2 ONNX models strictly on CPU (specs, latency, RAM, op profile, OOT accuracy)."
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
    p.add_argument("--iters", type=int, default=50, help="Minimum timed forward iterations per batch size (default: 50)")
    p.add_argument("--min-bench-sec", type=float, default=0.2, help="Minimum timed duration (sec) per batch size for accurate CPU%% sampling (default: 0.2)")
    p.add_argument("--threads", type=int, default=0, help="CPU intra-op threads (0=auto, e.g. 1 or 4)")
    p.add_argument("--inter-threads", type=int, default=1, help="ONNX Runtime inter-op threads (default: 1)")
    p.add_argument("--all-folds", action="store_true", default=False, help="Micro-benchmark all folds instead of fold 0 only")
    p.add_argument("--max-folds", type=int, default=None, help="Optional cap on folds per run")
    p.add_argument("--synthetic-only", action="store_true", default=False, help="Skip loading real data matrix and benchmark with synthetic tensors only")
    p.add_argument("--max-eval-rows", type=int, default=None, help="Optional cap on OOT evaluation rows")
    p.add_argument("--eval-batch-size", type=int, default=512, help="Batch size for OOT accuracy evaluation (default: 512)")
    p.add_argument("--compare-pytorch", action="store_true", default=False, help="Also time PyTorch CPU baseline for speedup comparison")
    p.add_argument("--skip-op-profile", action="store_true", default=False, help="Skip per-operator ORT CPU profiling pass")
    p.add_argument("--seed", type=int, default=42)
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> None:
    args = parse_args(argv)
    configure_paths(data_dir=args.dir_data, outputs_dir=args.dir_output)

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

    proc = psutil.Process(os.getpid())
    sys_info = _collect_system_info(args.threads, args.inter_threads)
    _log_system_specs(sys_info)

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

    logger.info("⚡ DL ONNX CPU-ONLY BENCHMARK (%s) | Discovered %d run(s)", pol.upper(), len(runs))
    logger.info("  • ONNX Root   : %s", onnx_root)
    logger.info("  • Report Dir  : %s", report_dir)
    logger.info("  • Batch Sizes : %s | Warmup=%d | Iters=%d | OpProfile=%s",
                batch_sizes, args.warmup, args.iters, "OFF" if args.skip_op_profile else "ON")

    all_rows: List[Dict[str, Any]] = []
    all_op_rows: List[Dict[str, Any]] = []
    run_summaries: List[Dict[str, Any]] = []

    for idx, run in enumerate(runs, start=1):
        logger.info("\n▶ Benchmarking [%d/%d]: [%s] %s / %s", idx, len(runs), run["suite"], run["pipeline_key"], run["exp_dir"].name)
        try:
            rows, op_rows, r_sum = _benchmark_single_run(
                run=run,
                df_matrix=df_matrix,
                batch_sizes=batch_sizes,
                args=args,
                proc=proc,
                sys_info=sys_info,
            )
            all_rows.extend(rows)
            all_op_rows.extend(op_rows)
            run_summaries.append(r_sum)
        except Exception as exc:
            logger.exception("Failed benchmarking [%s] %s/%s: %s", run["suite"], run["pipeline_key"], run["exp_dir"].name, exc)

    insights = _build_optimization_insights(all_rows, run_summaries, sys_info)
    _log_console_summary(sys_info, all_rows, run_summaries, insights)

    csv_path, json_path, md_path, op_csv_path = _write_reports(
        report_dir=report_dir,
        pol=pol,
        sys_info=sys_info,
        rows=all_rows,
        op_profile_rows=all_op_rows,
        run_summaries=run_summaries,
        insights=insights,
        skipped=skipped,
    )

    logger.info("\n✅ ONNX CPU BENCHMARK COMPLETE (%s): %d row(s) across %d run(s)", pol.upper(), len(all_rows), len(run_summaries))
    logger.info("  • Benchmark CSV  : %s", csv_path)
    if op_csv_path is not None:
        logger.info("  • Op Profile CSV : %s", op_csv_path)
    logger.info("  • JSON Report    : %s", json_path)
    logger.info("  • Markdown       : %s", md_path)


if __name__ == "__main__":
    main()
