"""
Unit tests for Core-4 DustStackingEnsemble subset support and
scripts/benchmark_day_night.py (Day 06:00-17:59 vs Night 18:00-05:59 ICT).

Deterministic fixtures only (zero random calls, fast PC execution).
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.models.ensemble_model import CORE_4_MODEL_KEYS, DustStackingEnsemble
from scripts.benchmark_day_night import (
    DayNightDustPredictor,
    assign_day_night_mask,
    run_day_night_benchmark,
)


def _deterministic_matrix(n_stations: int = 6) -> pd.DataFrame:
    """Builds a small deterministic train (2025) + OOT (2026) DataFrame."""
    rows = []
    utc_hours = [0, 3, 6, 9, 12, 15, 18, 21]  # ICT: 07,10,13,16 (Day) and 19,22,01,04 (Night)
    dates = [
        ("2025-02-01", "train"),
        ("2025-02-02", "train"),
        ("2025-02-03", "train"),
        ("2026-02-01", "test"),
        ("2026-02-02", "test"),
    ]
    for stn_i in range(n_stations):
        elev = 50.0 + stn_i * 80.0
        coast = 10.0 + stn_i * 40.0
        for date_str, _ in dates:
            for h_idx, h in enumerate(utc_hours):
                ts = pd.Timestamp(f"{date_str} {h:02d}:00:00", tz="UTC")
                is_day = h in (0, 3, 6, 9)
                bt13 = (302.0 if is_day else 291.0) - stn_i * 0.6 + h_idx * 0.4
                btd15_13 = -1.5 + 0.35 * ((stn_i + h_idx) % 5)
                bt15 = bt13 + btd15_13
                bt07 = bt13 + (5.0 if is_day else 0.8)
                bt10 = bt13 - 22.0
                bt11 = bt13 - 1.2
                pm25 = max(
                    5.0,
                    18.0
                    + (0.0 if is_day else 10.0)
                    + 6.0 * (btd15_13 + 1.5)
                    + 0.03 * elev
                    + 0.02 * coast,
                )
                rows.append({
                    "grid_id": f"G{stn_i}",
                    "station_code": f"STN_{stn_i}",
                    "provider": "Air4Thai",
                    "timestamp": ts,
                    "lat": 14.0 + stn_i * 0.8,
                    "lon": 100.0 + stn_i * 0.2,
                    "utm_x": 600000.0 + stn_i * 10000.0,
                    "utm_y": 1550000.0 + stn_i * 80000.0,
                    "bt_b07": np.float32(bt07),
                    "bt_b10": np.float32(bt10),
                    "bt_b11": np.float32(bt11),
                    "bt_b13": np.float32(bt13),
                    "bt_b15": np.float32(bt15),
                    "btd_15_13": np.float32(btd15_13),
                    "btd_13_07": np.float32(bt13 - bt07),
                    "btd_13_10": np.float32(bt13 - bt10),
                    "btd_13_11": np.float32(bt13 - bt11),
                    "b13_mean_3x3": np.float32(bt13),
                    "b13_std_3x3": np.float32(0.5 + 0.1 * stn_i),
                    "b13_min_3x3": np.float32(bt13 - 0.8),
                    "b13_max_3x3": np.float32(bt13 + 0.8),
                    "b15_mean_3x3": np.float32(bt15),
                    "b15_std_3x3": np.float32(0.5 + 0.1 * stn_i),
                    "btd_15_13_mean_3x3": np.float32(btd15_13),
                    "btd_15_13_std_3x3": np.float32(0.2),
                    "b13_mean_rad3": np.float32(bt13),
                    "b13_std_rad3": np.float32(0.7),
                    "btd_15_13_mean_rad3": np.float32(btd15_13),
                    "btd_15_13_std_rad3": np.float32(0.25),
                    "delta_bt13_rate_per_hour": np.float32(0.4 if is_day else -0.5),
                    "delta_btd15_13_rate_per_hour": np.float32(0.05),
                    "elevation_m": np.float32(elev),
                    "tpi_index": np.float32(-10.0 + stn_i * 5.0),
                    "slope_deg": np.float32(1.0 + stn_i * 0.5),
                    "aspect_sin": np.float32(0.2),
                    "aspect_cos": np.float32(0.8),
                    "elevation_std": np.float32(3.0 + stn_i),
                    "relief_m": np.float32(15.0 + stn_i * 4.0),
                    "dist_coast_km": np.float32(coast),
                    "temporal_delta_valid": np.float32(1.0),
                    "imputed_flag": np.int32(0),
                    "cloud_occluded_flag": np.int32(0),
                    "observed_pm25": np.float32(pm25),
                })
    return pd.DataFrame(rows)


def test_assign_day_night_mask_ict_boundaries():
    """Verifies UTC -> ICT (UTC+7) Day [06:00, 18:00) vs Night [18:00, 06:00)."""
    df = pd.DataFrame({
        "timestamp": [
            "2025-02-01T22:59:00Z",  # 05:59 ICT -> Night
            "2025-02-01T23:00:00Z",  # 06:00 ICT -> Day
            "2025-02-02T00:00:00Z",  # 07:00 ICT -> Day
            "2025-02-02T10:59:00Z",  # 17:59 ICT -> Day
            "2025-02-02T11:00:00Z",  # 18:00 ICT -> Night
            "2025-02-02T12:00:00Z",  # 19:00 ICT -> Night
        ]
    })
    mask = assign_day_night_mask(df, tz="Asia/Bangkok", day_start_hour=6, day_end_hour=18)
    assert mask.tolist() == [False, True, True, True, False, False]


def test_core4_ensemble_fit_save_load(tmp_path):
    """Core-4 DustStackingEnsemble trains, saves only 4 models, and reloads cleanly."""
    df = _deterministic_matrix(n_stations=5)
    f_cols = ["bt_b13", "bt_b15", "btd_15_13", "elevation_m", "dist_coast_km"]
    fast_cfg = {
        "general": {"eval_metric": "mae", "random_state": 42},
        "models": {
            "xgboost": {"n_estimators": 10, "max_depth": 3, "n_jobs": 1},
            "lightgbm": {"n_estimators": 10, "num_leaves": 7, "min_child_samples": 5, "n_jobs": 1, "verbose": -1},
            "extra_trees": {"n_estimators": 10, "max_depth": 5, "n_jobs": 1},
            "random_forest": {"n_estimators": 10, "max_depth": 5, "n_jobs": 1},
        },
    }
    ens = DustStackingEnsemble(config=fast_cfg, name="Core4Test", pollutant="pm25", model_keys=CORE_4_MODEL_KEYS)
    assert ens.model_keys == CORE_4_MODEL_KEYS
    assert list(ens.base_models.keys()) == CORE_4_MODEL_KEYS

    ens.fit(df[f_cols], df["observed_pm25"], cv=3, groups=df["station_code"])
    preds_before = ens.predict(df[f_cols])

    save_dir = tmp_path / "core4_ckpt"
    ens.save(save_dir)

    saved_joblibs = sorted(p.name for p in save_dir.glob("*.joblib"))
    assert len(saved_joblibs) == 4
    for mk in CORE_4_MODEL_KEYS:
        assert f"{mk}_model_pm25.joblib" in saved_joblibs

    loaded = DustStackingEnsemble.load(save_dir)
    assert loaded.model_keys == CORE_4_MODEL_KEYS
    assert list(loaded.base_models.keys()) == CORE_4_MODEL_KEYS
    preds_after = loaded.predict(df[f_cols])
    np.testing.assert_allclose(preds_before, preds_after, rtol=1e-5, atol=1e-5)

    attrib = loaded.get_cross_model_feature_attribution()
    assert len(attrib) == len(f_cols)
    assert pytest.approx(attrib["ensemble_importance"].sum(), abs=1e-6) == 1.0


def test_run_day_night_benchmark_end_to_end(tmp_path, monkeypatch):
    """End-to-end test of benchmark_day_night.py with saving, router reload, and reports."""
    df = _deterministic_matrix(n_stations=6)
    mat_path = tmp_path / "unified_pm25_matrix.parquet"
    df.to_parquet(mat_path, index=False)

    # Speed up base learners for unit test via patched config loader
    fast_cfg = {
        "general": {"eval_metric": "mae", "random_state": 42},
        "features": {"monotonic_constraints": {"btd_15_13": 1}},
        "models": {
            "xgboost": {"n_estimators": 10, "max_depth": 3, "n_jobs": 1},
            "lightgbm": {"n_estimators": 10, "num_leaves": 7, "min_child_samples": 5, "n_jobs": 1, "verbose": -1},
            "extra_trees": {"n_estimators": 10, "max_depth": 5, "n_jobs": 1},
            "random_forest": {"n_estimators": 10, "max_depth": 5, "n_jobs": 1},
        },
    }
    import scripts.benchmark_day_night as bdn
    monkeypatch.setattr(bdn, "load_yaml_config", lambda p: fast_cfg)
    monkeypatch.setattr(bdn, "load_tuned_params", lambda pol, explicit_path=None: {})

    models_root = tmp_path / "models_out"
    reports_root = tmp_path / "reports_out"

    res = run_day_night_benchmark(
        matrix_path=mat_path,
        pollutant="pm25",
        providers=["Air4Thai"],
        feature_sets=["pure_satellite"],
        model_keys=list(CORE_4_MODEL_KEYS),
        split_date="2026-01-01",
        tz="Asia/Bangkok",
        day_start_hour=6,
        day_end_hour=18,
        cv=3,
        per_model_checkpoint=True,
        cleanup_fold_ckpts=True,
        include_topo_baseline=True,
        models_root=models_root,
        report_dir=reports_root,
    )

    combo = res["comparisons"]["pure_satellite__air4thai"]
    assert combo["single_24h"]["oot_all"]["n"] > 0
    assert combo["day_night_split"]["oot_all"]["n"] == combo["single_24h"]["oot_all"]["n"]
    assert combo["topo_only_baseline"]["status"] == "ok"
    assert "verdict" in combo["delta_split_minus_single"]

    # Saved models + router reload works for production inference
    router_path = Path(combo["saved_paths"]["router_manifest"])
    assert router_path.exists()
    day_dir = Path(combo["saved_paths"]["day_model_dir"])
    night_dir = Path(combo["saved_paths"]["night_model_dir"])
    assert list(day_dir.glob("*_fold*_model_*.joblib")) == []
    assert list(night_dir.glob("*_fold*_model_*.joblib")) == []

    router = DayNightDustPredictor.load(router_path)
    te_df = df[pd.to_datetime(df["timestamp"], utc=True) >= pd.Timestamp("2026-01-01", tz="UTC")].copy()
    routed_preds = router.predict(te_df)
    assert len(routed_preds) == len(te_df)
    assert np.all(routed_preds >= 0.0)

    # All 4 report artifacts exist and contain comparison content
    for k in ("md", "json", "comparison_csv", "per_model_csv"):
        p = Path(res["report_paths"][k])
        assert p.exists() and p.stat().st_size > 0
    md_text = Path(res["report_paths"]["md"]).read_text(encoding="utf-8")
    assert "Single 24h" in md_text
    assert "Day/Night (06-18 ICT)" in md_text
    assert "Topo-Only" in md_text
