"""
The Quartet Stacking Ensemble & Cross-Model Feature Attribution Engine (Phase 4)
Thailand Dust Prediction Satellite (Multi-Resolution PM2.5 Nowcasting)

Integrates:
- 4 Base Learners: LightGBM, CatBoost, XGBoost, Random Forest
- K-Fold Out-Of-Fold (OOF) Cross-Validation Matrix
- Non-Negative Least Squares (NNLS) Meta-Regressor (w_i >= 0, sum(w) = 1.0)
- Cross-Model Feature Attribution Engine (Multi-model Consensus)
- Deterministic Persistence & End-to-End Inference
"""

import json
import time
import logging
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple, Union, Any
import joblib
import numpy as np
import pandas as pd
from scipy.optimize import nnls, minimize
from sklearn.model_selection import KFold, GroupKFold, GroupShuffleSplit

from src.models.base_model import BaseDustModel, compute_dust_metrics
from src.models.lgbm_model import LGBMDustModel
from src.models.catboost_model import CatBoostDustModel
from src.models.xgboost_model import XGBoostDustModel
from src.models.random_forest_model import RandomForestDustModel
from src.models.extra_trees_model import ExtraTreesDustModel
from src.models.figs_model import FIGSDustModel
from src.models.nystroem_model import NystroemRidgeDustModel
from src.models.hist_gbr_model import HistGBRDustModel
from src.models.ebm_model import EBMDustModel

logger = logging.getLogger(__name__)

MODEL_KEYS = [
    "lightgbm",
    "catboost",
    "xgboost",
    "extra_trees",
    "figs",
    "nystroem",
    "random_forest",
    "hist_gbr",
    "ebm",
]

# Production Core-4 learners that received 100% of NNLS stacking weight across
# all 41 real multi-year / seasonal experiments (2026-10-24 benchmark).
# All 4 support native SHAP TreeExplainer, fast multi-core inference, and save/load.
CORE_4_MODEL_KEYS = [
    "xgboost",
    "lightgbm",
    "extra_trees",
    "random_forest",
]


class DustStackingEnsemble(BaseDustModel):
    """
    Stacking & Blending Ensemble supporting either the full 9-model suite or
    any validated subset via ``model_keys`` (e.g. ``CORE_4_MODEL_KEYS``:
    XGBoost, LightGBM, Extra Trees, Random Forest).
    """

    def __init__(
        self,
        config: Optional[Dict[str, Any]] = None,
        name: str = "StackingEnsemble",
        pollutant: str = "pm25",
        target_col: Optional[str] = None,
        model_keys: Optional[List[str]] = None,
    ) -> None:
        super().__init__(model_params=config, name=name)
        self.config: Dict[str, Any] = config or {}
        self.pollutant = pollutant.lower()
        self.target_col = target_col or ("observed_pm10" if self.pollutant == "pm10" else "observed_pm25")

        if model_keys is None:
            resolved_keys = list(MODEL_KEYS)
        else:
            resolved_keys = []
            for k in model_keys:
                k_norm = str(k).strip().lower()
                if k_norm not in MODEL_KEYS:
                    raise ValueError(f"Unknown model key '{k}'. Valid keys: {MODEL_KEYS}")
                if k_norm not in resolved_keys:
                    resolved_keys.append(k_norm)
            if not resolved_keys:
                raise ValueError("model_keys must contain at least one valid model key.")
        self.model_keys: List[str] = resolved_keys

        # Extract sub-configs
        feat_cfg = self.config.get("features", {})
        self.mono_constraints: Dict[str, int] = feat_cfg.get("monotonic_constraints", {})

        # Instantiate only the active base learners
        self.base_models: Dict[str, BaseDustModel] = {
            k: self._create_base_model_instance(k) for k in self.model_keys
        }

        # Meta-learner weights: uniform initialization
        self.weights: Dict[str, float] = {k: 1.0 / len(self.model_keys) for k in self.model_keys}
        self.oof_predictions_: Optional[pd.DataFrame] = None
        self.oof_metrics_: Dict[str, Dict[str, float]] = {}

    def fit(
        self,
        X: Union[pd.DataFrame, np.ndarray],
        y: Union[pd.Series, np.ndarray],
        eval_set: Optional[Tuple[Union[pd.DataFrame, np.ndarray], Union[pd.Series, np.ndarray]]] = None,
        feature_names: Optional[List[str]] = None,
        cv: int = 5,
        random_state: int = 42,
        benchmark_callback: Optional[Callable[[Dict[str, Any]], None]] = None,
        groups: Optional[Union[pd.Series, np.ndarray, List[str]]] = None,
        checkpoint_dir: Optional[Union[str, Path]] = None,
        resume_from_checkpoint: bool = True,
    ) -> "DustStackingEnsemble":
        """
        Fits the ensemble using K-Fold Out-Of-Fold (OOF) stacking:
        1. Generates out-of-fold prediction matrix S (N x 4)
        2. Optimizes meta-learner non-negative weights (w_i >= 0, sum(w) = 1.0)
        3. Trains full base learners on 100% of the training dataset

        P0-1 fix (15-10-2026): pass groups (station_id / grid_id / province) to
        use GroupKFold instead of row-level KFold. Without groups the old
        row-shuffle leaks adjacent hours + same station into train and val.
        If ``benchmark_callback`` is provided, it is invoked immediately after each
        base learner finishes training, receiving that model's benchmark record
        (metrics, estimator name, fit time) for the current resolution/experiment.

        Per-model checkpoint (Colab crash-safety): pass ``checkpoint_dir`` to save
        every base learner to ``{model_key}_model_{pollutant}.joblib`` immediately
        after it finishes training (instead of only saving the whole ensemble at
        the end). A ``checkpoint_progress_{pollutant}.json`` manifest tracks what
        is done; with ``resume_from_checkpoint=True`` (default) a restarted run
        reloads finished models (and the KFold OOF matrix) instead of retraining.
        Stale checkpoints (different row count / features / hyper-params / cv mode)
        are ignored and retrained.

        In K-Fold mode, EVERY base learner is additionally checkpointed per fold
        (``{model_key}_fold{n}_model_{pollutant}.joblib`` + its OOF predictions in
        ``oof_{model_key}_fold{n}_{pollutant}.npz``) right after it finishes, so a
        crash mid-fold only loses that single model, not the entire fold.
        """
        X_arr, f_names = self._prepare_inputs(X, feature_names)
        y_arr = self._prepare_target(y)
        self.feature_names_ = f_names
        groups_arr = np.asarray(groups).ravel() if groups is not None else None
        if groups_arr is not None and len(groups_arr) != len(y_arr):
            logger.warning("groups length mismatch (%d vs %d); ignoring groups.", len(groups_arr), len(y_arr))
            groups_arr = None

        n_samples = len(y_arr)
        effective_cv = min(cv, n_samples)
        ckpt_mode = "holdout" if effective_cv < 2 else "kfold"
        ckpt_dir: Optional[Path] = Path(checkpoint_dir) if checkpoint_dir is not None else None
        ckpt_manifest: Dict[str, Any] = {}
        if ckpt_dir is not None:
            ckpt_dir.mkdir(parents=True, exist_ok=True)
            ckpt_manifest = self._read_ckpt_manifest(self._ckpt_manifest_path(ckpt_dir))
            if not self._ckpt_matches(ckpt_manifest, n_samples, f_names, ckpt_mode, cv):
                if ckpt_manifest:
                    logger.info("Checkpoint manifest mismatch (data/params/mode changed); starting fresh in %s.", ckpt_dir)
                ckpt_manifest = {"completed_folds": [], "completed_models": []}
            elif ckpt_manifest.get("status") == "complete":
                logger.info("Checkpoint %s already complete; resuming still re-validates weights.", ckpt_dir)
        if effective_cv < 2:
            logger.info("Fast Direct Training Mode (No K-Fold): Training Quartet on %d samples...", n_samples)
            # P0-1 fix: group-aware holdout when groups supplied (no station in both sides).
            if groups_arr is not None and len(np.unique(groups_arr)) >= 5:
                gss = GroupShuffleSplit(n_splits=1, test_size=0.15, random_state=random_state)
                tr_idx, val_idx = next(gss.split(X_arr, y_arr, groups_arr))
                eval_mode = "group_holdout"
            else:
                if groups_arr is not None:
                    logger.warning(
                        "Too few groups (%d) for group holdout; using seeded row shuffle.",
                        len(np.unique(groups_arr)),
                    )
                val_size = min(int(n_samples * 0.15), 50000)
                train_size = n_samples - val_size
                indices = np.arange(n_samples)
                np.random.RandomState(random_state).shuffle(indices)
                tr_idx, val_idx = indices[:train_size], indices[train_size:]
                eval_mode = "holdout"

            X_tr, y_tr = X_arr[tr_idx], y_arr[tr_idx]
            X_vl, y_vl = X_arr[val_idx], y_arr[val_idx]

            logger.info("  • Training partition  : %d samples", len(X_tr))
            logger.info("  • Validation partition: %d samples", len(X_vl))

            val_preds_matrix = np.zeros((len(X_vl), len(self.model_keys)), dtype=np.float32)

            for m_idx, m_key in enumerate(self.model_keys, 1):
                model = self.base_models[m_key]
                ckpt_hit = (
                    ckpt_dir is not None and resume_from_checkpoint
                    and m_key in ckpt_manifest.get("completed_models", [])
                    and self._ckpt_model_path(ckpt_dir, m_key).exists()
                )
                if ckpt_hit:
                    try:
                        model = self._load_ckpt_base_model(m_key, self._ckpt_model_path(ckpt_dir, m_key))
                        self.base_models[m_key] = model
                        logger.info("  ↩️ [%d/%d] %-14s resumed from checkpoint (no retrain).",
                                    m_idx, len(self.model_keys), model.name)
                        t_elapsed = 0.0
                    except Exception as exc:
                        logger.warning("  ⚠️ [%d/%d] %-14s checkpoint load failed (%s); retraining.",
                                        m_idx, len(self.model_keys), model.name, exc)
                        ckpt_hit = False
                if not ckpt_hit:
                    logger.info("  [%d/%d] Training %s on %d samples...", m_idx, len(self.model_keys), model.name, len(X_tr))
                    t_start = time.perf_counter()
                    model.fit(X_tr, y_tr, eval_set=(X_vl, y_vl), feature_names=self.feature_names_)
                    t_elapsed = time.perf_counter() - t_start
                    if ckpt_dir is not None:
                        self._save_ckpt_base_model(ckpt_dir, m_key, model, ckpt_manifest,
                                                   n_samples, f_names, ckpt_mode, cv)

                preds = model.predict(X_vl)
                val_preds_matrix[:, m_idx - 1] = preds
                m_metrics = compute_dust_metrics(y_vl, preds, pollutant=self.pollutant)
                self.oof_metrics_[m_key] = m_metrics
                logger.info("  ✓ [%d/%d] %-14s completed in %6.1fs | Val MAE: %6.3f | RMSE: %6.3f | R²: %6.4f",
                            m_idx, len(self.model_keys), model.name, t_elapsed,
                            m_metrics["mae"], m_metrics["rmse"], m_metrics["r2"])

                if benchmark_callback is not None:
                    benchmark_callback({
                        "model": m_key,
                        "model_name": model.name,
                        "eval_mode": eval_mode,
                        "n_train": int(len(X_tr)),
                        "n_eval": int(len(X_vl)),
                        "fit_seconds": round(float(t_elapsed), 2),
                        "mae": m_metrics["mae"],
                        "rmse": m_metrics["rmse"],
                        "r2": m_metrics["r2"],
                        "pearson_r": m_metrics["pearson_r"],
                        "aqi_acc": m_metrics["aqi_acc"],
                    })

            loss_metric = self.config.get("general", {}).get("eval_metric", "mae").lower()

            def objective(w: np.ndarray) -> float:
                pred = val_preds_matrix @ w
                diff = pred - y_vl
                if loss_metric == "mae":
                    return float(np.mean(np.sqrt(diff ** 2 + 1e-6)))
                return float(np.mean(diff ** 2))

            init_w = np.ones(len(self.model_keys), dtype=np.float64) / len(self.model_keys)
            bounds = [(0.0, 1.0) for _ in range(len(self.model_keys))]
            constraints = {"type": "eq", "fun": lambda w: float(np.sum(w) - 1.0)}

            opt_res = minimize(objective, init_w, method="SLSQP", bounds=bounds, constraints=constraints)
            if opt_res.success and np.sum(opt_res.x) > 0:
                normalized_weights = np.clip(opt_res.x, 0.0, 1.0)
                normalized_weights = normalized_weights / np.sum(normalized_weights)
            else:
                raw_weights, _ = nnls(val_preds_matrix, y_vl)
                sum_w = np.sum(raw_weights)
                normalized_weights = raw_weights / sum_w if sum_w > 1e-7 else init_w

            self.weights = {m_key: float(normalized_weights[i]) for i, m_key in enumerate(self.model_keys)}
            # P2-3 fix: concentrate dilute ensemble — zero out noise weights (<2%) and
            # renormalize so the blend does not average weak learners equally.
            tiny = {k: v for k, v in self.weights.items() if v < 0.02}
            if tiny and len(tiny) < len(self.weights):
                for k in tiny:
                    self.weights[k] = 0.0
                s = sum(self.weights.values())
                if s > 1e-9:
                    self.weights = {k: v / s for k, v in self.weights.items()}
                logger.info("Pruned dilute weights (<2%%): %s", sorted(tiny))
            logger.info("Optimal Non-Negative Meta-Weights: %s",
                    {k: round(v, 4) for k, v in self.weights.items()})

            ens_val_preds = np.sum(val_preds_matrix * np.array([self.weights[k] for k in self.model_keys]), axis=1)
            self.oof_metrics_["ensemble"] = compute_dust_metrics(y_vl, ens_val_preds, pollutant=self.pollutant)
            logger.info("  ⭐ VAL ENSEMBLE  MAE: %.3f µg/m³, RMSE: %.3f, R2: %.4f",
                        self.oof_metrics_["ensemble"]["mae"],
                        self.oof_metrics_["ensemble"]["rmse"],
                        self.oof_metrics_["ensemble"]["r2"])

            self.oof_predictions_ = pd.DataFrame(
                val_preds_matrix,
                columns=[f"oof_{k}" for k in self.model_keys]
            )
            self.oof_predictions_["oof_ensemble"] = ens_val_preds
            self.oof_predictions_[self.target_col] = y_vl
            if self.target_col != "observed_pm25":
                self.oof_predictions_["observed_pm25"] = y_vl

            self.is_fitted_ = True
            if ckpt_dir is not None:
                self._mark_ckpt_complete(ckpt_dir, ckpt_manifest, n_samples, f_names, ckpt_mode, cv)
            return self

        # ----------------------------------------------------------------------
        # Step 1: Out-Of-Fold (OOF) Prediction Matrix
        # ----------------------------------------------------------------------
        oof_matrix = np.zeros((n_samples, len(self.model_keys)), dtype=np.float32)
        # P0-1 fix: GroupKFold by station/cell when groups supplied; row KFold otherwise.
        if groups_arr is not None and len(np.unique(groups_arr)) >= effective_cv:
            splitter = GroupKFold(n_splits=effective_cv)
            splits = splitter.split(X_arr, y_arr, groups_arr)
            logger.info(
                "Executing %d-Fold GROUP Cross-Validation (by station/cell, %d groups)...",
                effective_cv, len(np.unique(groups_arr)),
            )
        else:
            if groups is not None:
                logger.warning("Falling back to row-level KFold (too few groups for GroupKFold).")
            splitter = KFold(n_splits=effective_cv, shuffle=True, random_state=random_state)
            splits = splitter.split(X_arr)
            logger.info("Executing %d-Fold Cross-Validation for OOF Stacking Matrix...", effective_cv)
        # KFold resume: reload the persisted OOF matrix and skip finished folds.
        # Splits are deterministic (GroupKFold / seeded KFold) so fold indices align.
        done_folds = set(ckpt_manifest.get("completed_folds", [])) if ckpt_dir is not None else set()
        done_cells = set(ckpt_manifest.get("completed_fold_models", [])) if ckpt_dir is not None else set()
        if ckpt_dir is not None and done_folds and resume_from_checkpoint:
            try:
                _re = np.load(self._ckpt_oof_path(ckpt_dir))
                if _re.shape == oof_matrix.shape:
                    oof_matrix = _re.astype(np.float32)
                    logger.info("  ↩️ Resuming OOF matrix from checkpoint (folds done: %s).", sorted(done_folds))
                else:
                    logger.warning("  ⚠️ OOF checkpoint shape mismatch; recomputing all folds.")
                    done_folds = set()
            except Exception as exc:
                logger.warning("  ⚠️ Could not load OOF checkpoint (%s); recomputing all folds.", exc)
                done_folds = set()
        n_models = len(self.model_keys)
        for fold_idx, (train_idx, val_idx) in enumerate(splits):
            if fold_idx in done_folds:
                logger.info(">>> [Fold %d/%d] Skipped (checkpoint).", fold_idx + 1, effective_cv)
                continue
            X_tr, y_tr = X_arr[train_idx], y_arr[train_idx]
            X_vl, y_vl = X_arr[val_idx], y_arr[val_idx]

            logger.info(">>> [Fold %d/%d] Training base models on %d samples (validation: %d samples)...",
                        fold_idx + 1, effective_cv, len(X_tr), len(X_vl))
            for m_idx, m_key in enumerate(self.model_keys, 1):
                fold_model = self._create_base_model_instance(m_key)
                cell_key = f"{m_key}|{fold_idx}"
                vec_path = self._ckpt_cell_oof_path(ckpt_dir, m_key, fold_idx) if ckpt_dir is not None else None
                # Per-(model, fold) checkpoint resume: reload the persisted OOF
                # predictions instead of retraining this model in this fold.
                if (
                    ckpt_dir is not None
                    and resume_from_checkpoint
                    and cell_key in done_cells
                ):
                    if vec_path.exists():
                        try:
                            _cell = np.load(vec_path)
                            if np.array_equal(_cell["val_idx"].astype(val_idx.dtype), val_idx):
                                oof_matrix[val_idx, m_idx - 1] = _cell["preds"].astype(np.float32)
                                logger.info("  ↩️ [Fold %d/%d] [%d/%d] %s OOF resumed from checkpoint (no retrain).",
                                            fold_idx + 1, effective_cv, m_idx, n_models, fold_model.name)
                                continue
                            logger.warning("  ⚠️ [Fold %d/%d] [%d/%d] %s OOF cell stale (split changed); retraining.",
                                           fold_idx + 1, effective_cv, m_idx, n_models, fold_model.name)
                        except Exception as exc:
                            logger.warning("  ⚠️ [Fold %d/%d] [%d/%d] %s OOF cell load failed (%s); retraining.",
                                           fold_idx + 1, effective_cv, m_idx, n_models, fold_model.name, exc)
                    else:
                        logger.warning("  ⚠️ [Fold %d/%d] [%d/%d] %s OOF cell file missing; retraining.",
                                       fold_idx + 1, effective_cv, m_idx, n_models, fold_model.name)
                logger.info("  [Fold %d/%d] [%d/%d] Training %s...", fold_idx + 1, effective_cv, m_idx, n_models, fold_model.name)
                t_fstart = time.perf_counter()
                fold_model.fit(X_tr, y_tr, eval_set=(X_vl, y_vl), feature_names=self.feature_names_)
                t_felapsed = time.perf_counter() - t_fstart
                oof_matrix[val_idx, m_idx - 1] = fold_model.predict(X_vl)
                logger.info("  ✓ [Fold %d/%d] [%d/%d] %s completed in %.1fs",
                            fold_idx + 1, effective_cv, m_idx, n_models, fold_model.name, t_felapsed)
                # Crash-safety: persist fold model + OOF predictions IMMEDIATELY
                # after each base learner finishes (not only at fold completion).
                if ckpt_dir is not None:
                    try:
                        np.savez(
                            vec_path,
                            preds=oof_matrix[val_idx, m_idx - 1].astype(np.float32),
                            val_idx=val_idx.astype(np.int64),
                        )
                        fold_model.save(self._ckpt_cell_model_path(ckpt_dir, m_key, fold_idx))
                        ckpt_manifest.setdefault("completed_fold_models", [])
                        if cell_key not in ckpt_manifest["completed_fold_models"]:
                            ckpt_manifest["completed_fold_models"].append(cell_key)
                        self._write_ckpt_manifest(ckpt_dir, ckpt_manifest, n_samples, f_names, ckpt_mode, cv)
                        logger.info("  💾 [CKPT] %s (fold %d) -> %s", m_key, fold_idx + 1, ckpt_dir.name)
                    except Exception as exc:
                        logger.warning("Could not save fold checkpoint for %s: %s", m_key, exc)
            if ckpt_dir is not None:
                try:
                    np.save(self._ckpt_oof_path(ckpt_dir), oof_matrix)
                except Exception as exc:
                    logger.warning("Could not save OOF checkpoint: %s", exc)
                done_folds.add(fold_idx)
                ckpt_manifest["completed_folds"] = sorted(done_folds)
                self._write_ckpt_manifest(ckpt_dir, ckpt_manifest, n_samples, f_names, ckpt_mode, cv)

        # Store OOF DataFrame
        self.oof_predictions_ = pd.DataFrame(
            oof_matrix,
            columns=[f"oof_{k}" for k in self.model_keys]
        )
        self.oof_predictions_[self.target_col] = y_arr
        if self.target_col != "observed_pm25":
            self.oof_predictions_["observed_pm25"] = y_arr

        # Compute individual base model OOF performance
        for m_idx, m_key in enumerate(self.model_keys):
            self.oof_metrics_[m_key] = compute_dust_metrics(y_arr, oof_matrix[:, m_idx], pollutant=self.pollutant)
            logger.info("  • OOF %-14s MAE: %.3f µg/m³, RMSE: %.3f, R2: %.4f",
                        m_key.upper(),
                        self.oof_metrics_[m_key]["mae"],
                        self.oof_metrics_[m_key]["rmse"],
                        self.oof_metrics_[m_key]["r2"])

        # ----------------------------------------------------------------------
        # Step 2: Meta-Learner Optimization (Constrained Convex Optimization)
        # ----------------------------------------------------------------------
        loss_metric = self.config.get("general", {}).get("eval_metric", "mae").lower()

        def objective(w: np.ndarray) -> float:
            pred = oof_matrix @ w
            diff = pred - y_arr
            if loss_metric == "mae":
                # Smooth Charbonnier / Pseudo-Huber loss approximating L1
                return float(np.mean(np.sqrt(diff ** 2 + 1e-6)))
            return float(np.mean(diff ** 2))

        init_w = np.ones(len(self.model_keys), dtype=np.float64) / len(self.model_keys)
        bounds = [(0.0, 1.0) for _ in range(len(self.model_keys))]
        constraints = {"type": "eq", "fun": lambda w: float(np.sum(w) - 1.0)}

        opt_res = minimize(objective, init_w, method="SLSQP", bounds=bounds, constraints=constraints)
        if opt_res.success and np.sum(opt_res.x) > 0:
            normalized_weights = np.clip(opt_res.x, 0.0, 1.0)
            normalized_weights = normalized_weights / np.sum(normalized_weights)
        else:
            # Fallback to Simplex-projected NNLS if SLSQP fails
            raw_weights, _ = nnls(oof_matrix, y_arr)
            sum_w = np.sum(raw_weights)
            if sum_w > 1e-7:
                normalized_weights = raw_weights / sum_w
            else:
                normalized_weights = init_w

        self.weights = {m_key: float(normalized_weights[i]) for i, m_key in enumerate(self.model_keys)}
        # P2-3 fix: concentrate dilute ensemble (see holdout path).
        tiny = {k: v for k, v in self.weights.items() if v < 0.02}
        if tiny and len(tiny) < len(self.weights):
            for k in tiny:
                self.weights[k] = 0.0
            s = sum(self.weights.values())
            if s > 1e-9:
                self.weights = {k: v / s for k, v in self.weights.items()}
            logger.info("Pruned dilute weights (<2%%): %s", sorted(tiny))
            normalized_weights = np.array([self.weights[k] for k in self.model_keys])
        logger.info("Optimal Non-Negative Meta-Weights: %s",
                    {k: round(v, 4) for k, v in self.weights.items()})

        # Calculate Ensemble OOF Performance
        oof_ensemble = np.sum(oof_matrix * normalized_weights, axis=1)
        self.oof_predictions_["oof_ensemble"] = oof_ensemble
        self.oof_metrics_["ensemble"] = compute_dust_metrics(y_arr, oof_ensemble, pollutant=self.pollutant)
        logger.info("  ⭐ OOF ENSEMBLE    MAE: %.3f µg/m³, RMSE: %.3f, R2: %.4f",
                    self.oof_metrics_["ensemble"]["mae"],
                    self.oof_metrics_["ensemble"]["rmse"],
                    self.oof_metrics_["ensemble"]["r2"])

        # ----------------------------------------------------------------------
        # Step 3: Full Base Model Training on 100% of Data
        # ----------------------------------------------------------------------
        logger.info("Training %d Base Learners on 100%% of training dataset...", n_models)
        for m_idx, (m_key, m) in enumerate(self.base_models.items(), 1):
            ckpt_hit = (
                ckpt_dir is not None and resume_from_checkpoint
                and m_key in ckpt_manifest.get("completed_models", [])
                and self._ckpt_model_path(ckpt_dir, m_key).exists()
            )
            if ckpt_hit:
                try:
                    m = self._load_ckpt_base_model(m_key, self._ckpt_model_path(ckpt_dir, m_key))
                    self.base_models[m_key] = m
                    logger.info("  ↩️ [100%% Fit %d/%d] %s resumed from checkpoint (no retrain).", m_idx, n_models, m.name)
                    t_mfit = 0.0
                except Exception as exc:
                    logger.warning("  ⚠️ [100%% Fit %d/%d] %s checkpoint load failed (%s); retraining.",
                                   m_idx, n_models, m.name, exc)
                    ckpt_hit = False
            if not ckpt_hit:
                logger.info("  [100%% Fit %d/%d] Training %s on %d samples...", m_idx, n_models, m.name, len(X_arr))
                t_mstart = time.perf_counter()
                m.fit(X_arr, y_arr, eval_set=eval_set, feature_names=self.feature_names_)
                t_mfit = time.perf_counter() - t_mstart
                logger.info("  ✓ [100%% Fit %d/%d] %s completed in %.1fs", m_idx, n_models, m.name, t_mfit)
                if ckpt_dir is not None:
                    self._save_ckpt_base_model(ckpt_dir, m_key, m, ckpt_manifest,
                                               n_samples, f_names, ckpt_mode, cv)

            if benchmark_callback is not None:
                mm = self.oof_metrics_.get(m_key, {})
                benchmark_callback({
                    "model": m_key,
                    "model_name": m.name,
                    "eval_mode": "oof",
                    "n_train": int(len(X_arr)),
                    "n_eval": int(len(X_arr)),
                    "fit_seconds": round(float(t_mfit), 2),
                    "weight": float(self.weights.get(m_key, 0.0)),
                    "mae": mm.get("mae", 0.0),
                    "rmse": mm.get("rmse", 0.0),
                    "r2": mm.get("r2", 0.0),
                    "pearson_r": mm.get("pearson_r", 0.0),
                    "aqi_acc": mm.get("aqi_acc", 0.0),
                })

        self.is_fitted_ = True
        if ckpt_dir is not None:
            self._mark_ckpt_complete(ckpt_dir, ckpt_manifest, n_samples, f_names, ckpt_mode, cv)
        return self

    # ------------------------------------------------------------------
    # Per-model checkpoint helpers (crash-safe training + resume)
    # ------------------------------------------------------------------
    def _ckpt_manifest_path(self, ckpt_dir: Path) -> Path:
        return ckpt_dir / f"checkpoint_progress_{self.pollutant.lower()}.json"

    def _ckpt_model_path(self, ckpt_dir: Path, model_key: str) -> Path:
        return ckpt_dir / f"{model_key}_model_{self.pollutant.lower()}.joblib"

    def _ckpt_oof_path(self, ckpt_dir: Path) -> Path:
        return ckpt_dir / f"oof_matrix_{self.pollutant.lower()}.npy"

    def _ckpt_cell_model_path(self, ckpt_dir: Path, model_key: str, fold_idx: int) -> Path:
        return ckpt_dir / f"{model_key}_fold{fold_idx + 1}_model_{self.pollutant.lower()}.joblib"

    def _ckpt_cell_oof_path(self, ckpt_dir: Path, model_key: str, fold_idx: int) -> Path:
        return ckpt_dir / f"oof_{model_key}_fold{fold_idx + 1}_{self.pollutant.lower()}.npz"

    @staticmethod
    def _read_ckpt_manifest(path: Path) -> Dict[str, Any]:
        try:
            if path.exists():
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, dict):
                    return data
        except Exception as exc:  # checkpoint must never break training
            logger.warning("Could not read checkpoint manifest %s: %s", path, exc)
        return {}

    def _ckpt_fingerprint(self) -> str:
        """Fingerprint of current hyper-params; stale checkpoints are retrained."""
        try:
            parts = {k: (getattr(m, "params", {}) or {}) for k, m in self.base_models.items()}
            return json.dumps(parts, sort_keys=True, default=str)
        except Exception:
            return ""

    def _ckpt_matches(
        self,
        manifest: Dict[str, Any],
        n_rows: int,
        feature_names: List[str],
        mode: str,
        cv: int,
    ) -> bool:
        if not manifest:
            return False
        try:
            saved_keys = manifest.get("model_keys")
            keys_ok = (saved_keys is None and self.model_keys == MODEL_KEYS) or (
                saved_keys is not None and list(saved_keys) == list(self.model_keys)
            )
            return (
                keys_ok
                and manifest.get("n_train_rows") == int(n_rows)
                and list(manifest.get("feature_names", [])) == list(feature_names)
                and manifest.get("mode") == mode
                and manifest.get("cv") == int(cv)
                and manifest.get("params_fingerprint", "") == self._ckpt_fingerprint()
            )
        except Exception:
            return False

    def _write_ckpt_manifest(
        self,
        ckpt_dir: Path,
        manifest: Dict[str, Any],
        n_rows: int,
        feature_names: List[str],
        mode: str,
        cv: int,
    ) -> None:
        manifest.update({
            "experiment": self.name,
            "pollutant": self.pollutant,
            "model_keys": list(self.model_keys),
            "n_train_rows": int(n_rows),
            "feature_names": list(feature_names),
            "mode": mode,
            "cv": int(cv),
            "params_fingerprint": self._ckpt_fingerprint(),
        })
        manifest.setdefault("completed_folds", [])
        manifest.setdefault("completed_models", [])
        manifest.setdefault("status", "in_progress")
        try:
            tmp = self._ckpt_manifest_path(ckpt_dir).with_suffix(".json.tmp")
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(manifest, f, indent=2, default=str)
            tmp.replace(self._ckpt_manifest_path(ckpt_dir))
        except Exception as exc:
            logger.warning("Could not write checkpoint manifest: %s", exc)

    def _save_ckpt_base_model(
        self,
        ckpt_dir: Path,
        model_key: str,
        model: BaseDustModel,
        manifest: Dict[str, Any],
        n_rows: int,
        feature_names: List[str],
        mode: str,
        cv: int,
    ) -> None:
        try:
            model.save(self._ckpt_model_path(ckpt_dir, model_key))
            logger.info("  💾 [CKPT] saved %-14s -> %s", model_key, ckpt_dir.name)
        except Exception as exc:
            logger.warning("Could not save per-model checkpoint for %s: %s", model_key, exc)
            return
        done = manifest.get("completed_models", [])
        if model_key not in done:
            done.append(model_key)
        manifest["completed_models"] = done
        self._write_ckpt_manifest(ckpt_dir, manifest, n_rows, feature_names, mode, cv)

    def _load_ckpt_base_model(self, model_key: str, path: Path) -> BaseDustModel:
        model_classes = {
            "lightgbm": LGBMDustModel,
            "catboost": CatBoostDustModel,
            "xgboost": XGBoostDustModel,
            "extra_trees": ExtraTreesDustModel,
            "figs": FIGSDustModel,
            "nystroem": NystroemRidgeDustModel,
            "random_forest": RandomForestDustModel,
            "hist_gbr": HistGBRDustModel,
            "ebm": EBMDustModel,
        }
        cls_type = model_classes.get(model_key)
        if cls_type is None:
            raise ValueError(f"Unknown model key: {model_key}")
        return cls_type.load(path)

    def _mark_ckpt_complete(
        self,
        ckpt_dir: Path,
        manifest: Dict[str, Any],
        n_rows: int,
        feature_names: List[str],
        mode: str,
        cv: int,
    ) -> None:
        manifest["completed_models"] = list(self.model_keys)
        manifest["weights"] = {k: float(v) for k, v in self.weights.items()}
        manifest["status"] = "complete"
        self._write_ckpt_manifest(ckpt_dir, manifest, n_rows, feature_names, mode, cv)

    def predict(self, X: Union[pd.DataFrame, np.ndarray]) -> np.ndarray:
        """
        Blended PM2.5 Prediction:
        y_final = sum(w_i * y_hat_i) clamped to >= 0.0 µg/m³.
        """
        if not self.is_fitted_:
            raise RuntimeError(f"{self.name} must be fitted before predict.")

        X_arr, _ = self._prepare_inputs(X, feature_names=self.feature_names_)
        blended = np.zeros(len(X_arr), dtype=np.float64)

        for m_key, m in self.base_models.items():
            w = self.weights.get(m_key, 0.0)
            if w > 0.0:
                blended += w * m.predict(X_arr)

        return np.maximum(blended, 0.0)

    def predict_components(
        self,
        X: Union[pd.DataFrame, np.ndarray]
    ) -> pd.DataFrame:
        """Generates individual predictions for all 4 models alongside final blend."""
        if not self.is_fitted_:
            raise RuntimeError(f"{self.name} must be fitted before predict.")

        X_arr, _ = self._prepare_inputs(X, feature_names=self.feature_names_)
        comp_dict = {}

        for m_key, m in self.base_models.items():
            comp_dict[f"pred_{m_key}"] = m.predict(X_arr)

        # Final blend
        blended = np.zeros(len(X_arr), dtype=np.float64)
        for m_key in self.model_keys:
            w = self.weights.get(m_key, 0.0)
            blended += w * comp_dict[f"pred_{m_key}"]

        comp_dict["pred_ensemble"] = np.maximum(blended, 0.0)
        return pd.DataFrame(comp_dict)

    def get_feature_importance(self, importance_type: str = "gain") -> pd.DataFrame:
        """Returns ensemble-weighted feature importance table."""
        attrib_df = self.get_cross_model_feature_attribution()
        res = attrib_df[["feature", "ensemble_importance"]].copy()
        res.columns = ["feature", "importance"]
        res["normalized_importance"] = res["importance"]
        return res

    def get_cross_model_feature_attribution(self) -> pd.DataFrame:
        """
        Cross-Model Feature Attribution Engine:
        Gathers normalized feature importance from all active base models and
        computes consensus weighted importance based on meta-learner weights.
        """
        if not self.is_fitted_:
            raise RuntimeError(f"{self.name} is not fitted.")

        records = {fn: {} for fn in self.feature_names_}

        for m_key, m in self.base_models.items():
            imp_df = m.get_feature_importance()
            # Map normalized importance
            imp_map = dict(zip(imp_df["feature"], imp_df["normalized_importance"]))
            for fn in self.feature_names_:
                records[fn][f"{m_key}_importance"] = float(imp_map.get(fn, 0.0))

        rows = []
        for fn, vals in records.items():
            row = {"feature": fn}
            row.update(vals)
            # Weighted importance
            w_imp = sum(self.weights.get(k, 0.0) * row[f"{k}_importance"] for k in self.model_keys)
            row["ensemble_importance"] = float(w_imp)
            rows.append(row)

        df = pd.DataFrame(rows)
        # Normalize ensemble importance to sum to 1.0
        total_w = df["ensemble_importance"].sum()
        if total_w > 0:
            df["ensemble_importance"] = df["ensemble_importance"] / total_w

        df = df.sort_values(by="ensemble_importance", ascending=False).reset_index(drop=True)
        df["rank"] = df.index + 1
        return df

    def save(self, dir_path: Union[str, Path]) -> None:
        """Persists all base models and ensemble metadata (P3-3: single write, no duplication)."""
        save_dir = Path(dir_path)
        save_dir.mkdir(parents=True, exist_ok=True)

        pol = self.pollutant.lower()
        # P3-3 fix: write each base model ONCE (pollutant-suffixed). Loader still
        # accepts legacy unsuffixed names, so back-compat is preserved on read.
        for m_key, m in self.base_models.items():
            m.save(save_dir / f"{m_key}_model_{pol}.joblib")

        # Save metadata and weights
        meta = {
            "name": self.name,
            "pollutant": self.pollutant,
            "target_col": self.target_col,
            "model_keys": list(self.model_keys),
            "weights": self.weights,
            "feature_names_": self.feature_names_,
            "is_fitted_": self.is_fitted_,
            "oof_metrics": self.oof_metrics_,
            "monotonic_constraints": self.mono_constraints,
        }
        with open(save_dir / f"ensemble_meta_{pol}.json", "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2)
        with open(save_dir / "ensemble_meta.json", "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2)

        # Save OOF predictions if present (single file; loader accepts both names)
        if self.oof_predictions_ is not None:
            self.oof_predictions_.to_parquet(save_dir / f"oof_predictions_{pol}.parquet", index=False)

    @classmethod
    def load(cls, dir_path: Union[str, Path]) -> "DustStackingEnsemble":
        """Loads ensemble checkpoint and all constituent base models."""
        load_dir = Path(dir_path)
        meta_path = load_dir / "ensemble_meta.json"
        if not meta_path.exists():
            candidates = list(load_dir.glob("ensemble_meta*.json"))
            if candidates:
                meta_path = candidates[0]
            else:
                raise FileNotFoundError(f"Missing ensemble metadata at {load_dir}")

        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)

        pol = meta.get("pollutant", "pm25")
        saved_keys = meta.get("model_keys")
        if not saved_keys:
            w_keys = [k for k in MODEL_KEYS if k in (meta.get("weights") or {})]
            saved_keys = w_keys or list(MODEL_KEYS)
        ensemble = cls(
            config={"features": {"monotonic_constraints": meta.get("monotonic_constraints", {})}},
            name=meta.get("name", "StackingEnsemble"),
            pollutant=pol,
            target_col=meta.get("target_col"),
            model_keys=saved_keys,
        )
        ensemble.feature_names_ = meta["feature_names_"]
        ensemble.weights = meta["weights"]
        ensemble.is_fitted_ = meta["is_fitted_"]
        ensemble.oof_metrics_ = meta.get("oof_metrics", {})

        # Load each active base model
        model_classes = {
            "lightgbm": LGBMDustModel,
            "catboost": CatBoostDustModel,
            "xgboost": XGBoostDustModel,
            "extra_trees": ExtraTreesDustModel,
            "figs": FIGSDustModel,
            "nystroem": NystroemRidgeDustModel,
            "random_forest": RandomForestDustModel,
            "hist_gbr": HistGBRDustModel,
            "ebm": EBMDustModel,
        }
        for m_key in ensemble.model_keys:
            cls_type = model_classes[m_key]
            m_path_pol = load_dir / f"{m_key}_model_{pol}.joblib"
            m_path_std = load_dir / f"{m_key}_model.joblib"
            if m_path_pol.exists():
                ensemble.base_models[m_key] = cls_type.load(m_path_pol)
            elif m_path_std.exists():
                ensemble.base_models[m_key] = cls_type.load(m_path_std)
            else:
                logger.warning("Base model checkpoint for %s not found in %s", m_key, load_dir)

        # Load OOF predictions if present
        oof_path_pol = load_dir / f"oof_predictions_{pol}.parquet"
        oof_path_std = load_dir / "oof_predictions.parquet"
        if oof_path_pol.exists():
            ensemble.oof_predictions_ = pd.read_parquet(oof_path_pol)
        elif oof_path_std.exists():
            ensemble.oof_predictions_ = pd.read_parquet(oof_path_std)

        return ensemble

    def _create_base_model_instance(self, model_key: str) -> BaseDustModel:
        """Instantiates a fresh base learner copy for fold training."""
        models_cfg = self.config.get("models", {})
        if model_key == "lightgbm":
            return LGBMDustModel(
                model_params=models_cfg.get("lightgbm", {}),
                monotonic_constraints=self.mono_constraints,
            )
        elif model_key == "catboost":
            return CatBoostDustModel(
                model_params=models_cfg.get("catboost", {}),
                monotonic_constraints=self.mono_constraints,
            )
        elif model_key == "xgboost":
            return XGBoostDustModel(
                model_params=models_cfg.get("xgboost", {}),
                monotonic_constraints=self.mono_constraints,
            )
        elif model_key == "extra_trees":
            return ExtraTreesDustModel(
                model_params=models_cfg.get("extra_trees", {}),
            )
        elif model_key == "figs":
            return FIGSDustModel(
                model_params=models_cfg.get("figs", {}),
            )
        elif model_key == "nystroem":
            return NystroemRidgeDustModel(
                model_params=models_cfg.get("nystroem", {}),
            )
        elif model_key == "random_forest":
            return RandomForestDustModel(
                model_params=models_cfg.get("random_forest", {}),
            )
        elif model_key == "hist_gbr":
            return HistGBRDustModel(
                model_params=models_cfg.get("hist_gbr", {}),
                monotonic_constraints=self.mono_constraints,
            )
        elif model_key == "ebm":
            return EBMDustModel(
                model_params=models_cfg.get("ebm", {}),
            )
        else:
            raise ValueError(f"Unknown model key: {model_key}")
