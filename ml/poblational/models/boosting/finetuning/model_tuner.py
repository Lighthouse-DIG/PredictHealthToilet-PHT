import numpy as np
import pandas as pd

from dataclasses import replace
from typing import Dict, List, Optional, Tuple, Any

from hyperopt import fmin, tpe, Trials, STATUS_OK

from finetuning.tuner_config import BoostingHyperoptTunerConfig
from model_config import BoostingConfig
from model import BoostingPipeline


class BoostingHyperoptTuner:
    """
    Hyperopt tuner wrapper for BoostingPipeline.

    This class *orchestrates* hyperparameter search,
    calling BoostingPipeline.validate_loyo(...) as the evaluation routine, and
    selecting best params by either:
      - mean loss across folds, or
      - mean + alpha * std loss across folds (stability-aware).

    Notes:
      - This class does NOT modify BoostingPipeline internals.
      - The search_space is expected to map trial params -> BoostingConfig fields
      - Underprediction penalty is computed on OOF predictions restricted to
        "severe" observations defined by y_true >= quantile(y_true) (computed on OOF).
    """

    def __init__(
        self,
        base_config: Optional[BoostingConfig],
        feature_cols: List[str],
        target_col: str,
        time_col: str,
        year_col: str,
        tuner_config: Optional[BoostingHyperoptTunerConfig] = None,
        search_space: Optional[Dict[str, Any]] = None,
    ):
        self.base_config = base_config
        self.feature_cols = list(feature_cols)
        self.target_col = target_col
        self.time_col = time_col
        self.year_col = year_col

        self.tuner_config = tuner_config or BoostingHyperoptTunerConfig()
        self.search_space = search_space or {}

        # results
        self.trials_df_: Optional[pd.DataFrame] = None
        self.best_params_: Optional[Dict[str, Any]] = None
        self.best_config_: Optional[BoostingPipeline] = None,
        self.best_summary_: Optional[Dict[str, Any]] = None


    def run(self, df_train: pd.DataFrame) -> Tuple[Dict[str, Any], pd.DataFrame, Dict[str, Any]]:
        """
        Run hyperparameter search over `search_space`.

        Returns:
          best_params, trials_df, best_summary
        """

        self._validate_config()

        trials = Trials()

        def objective(params: Dict[str, Any]) -> Dict[str, Any]:

            # 1) build config for this trial
            trial_config = self._make_trial_config(params)

            # 2) evaluate LOYO
            pipe = BoostingPipeline(
                config=trial_config,
                feature_cols=self.feature_cols,
                target_col=self.target_col,
                time_col=self.time_col,
                year_col=self.year_col,
            )

            # _ es para train_preds_df (not needed)
            metrics_df, preds_df, _, summary = pipe.validate_loyo(df_train)

            # 3) compute objective metric across folds
            obj = self._compute_metric_mean_std(metrics_df, self.tuner_config.objective_metric)

            # 4) underprediction penalty on severe cases (OOF)
            under_pen = self._underprediction_penalty(
                preds_df=preds_df,
                y_true="y_true",
                y_pred=self.tuner_config.y_pred,
                q=self.tuner_config.severity_quantile,
            )

            # loss
            loss = self._combine_loss(obj_mean=obj["mean"], obj_std=obj["std"], under_penalty=under_pen)

            # 5) log trial row
            row = {
                **{f"param__{k}": v for k, v in params.items()},
                "objective_metric": self.tuner_config.objective_metric,
                "obj_mean": obj["mean"],
                "obj_std": obj["std"],
                "under_penalty": under_pen,
                "loss": loss,
                "selection_mode": self.tuner_config.selection_mode,
                "severity_quantile": self.tuner_config.severity_quantile,
                "underprediction_lambda": self.tuner_config.underprediction_lambda,
                "stability_alpha": self.tuner_config.stability_alpha,
            }

            # Add a few load-bearing metrics for later inspection (if present)
            for col in [
                "mae",
                "rmse",
            ]:
                if col in summary:
                    row[f"summary__{col}"] = summary[col]

            self._append_trial_row(row)

            return {"loss": loss, "status": STATUS_OK}

        # run hyperopt
        _ = fmin(
            fn=objective,
            space=self.search_space,
            algo=tpe.suggest,
            max_evals=int(self.tuner_config.n_trials),
            trials=trials,
            rstate=np.random.default_rng(self.tuner_config.random_state),
            show_progressbar=False,
        )

        # determine best from trials_df_ (more transparent than hyperopt's 'best' mapping)
        if self.trials_df_ is None or self.trials_df_.empty:
            raise RuntimeError("No trials were recorded. Check objective execution.")

        best_idx = int(self.trials_df_["loss"].astype(float).idxmin())
        best_row = self.trials_df_.loc[best_idx].to_dict()

        best_params = {k.replace("param__", ""): best_row[k] for k in best_row.keys() if k.startswith("param__")}
        self.best_params_ = best_params
        self.best_config_ = self._make_trial_config(best_params)
        self.best_summary_ = {"best_loss": float(best_row["loss"]), **best_row}

        return self.best_params_, self.trials_df_.copy(), dict(self.best_summary_)


    def get_best_config(self) -> Any:
        if self.best_config_ is None:
            raise ValueError("Tuner has no best_config_. Run .run(...) first.")
        return self.best_config_


    def get_trials(self) -> pd.DataFrame:
        if self.trials_df_ is None:
            raise ValueError("Tuner has no trials_df_. Run .run(...) first.")
        return self.trials_df_.copy()


    # Private methods
    def _validate_config(self) -> None:
        if self.tuner_config.selection_mode not in {"mean", "mean_plus_std"}:
            raise ValueError("selection_mode must be 'mean' or 'mean_plus_std'.")
        if not (0.0 < float(self.tuner_config.severity_quantile) < 1.0):
            raise ValueError("severity_quantile must be in (0,1).")
        if int(self.tuner_config.n_trials) <= 0:
            raise ValueError("n_trials must be > 0.")


    def _make_trial_config(self, params: Dict[str, Any]) -> Any:
        """
        Apply trial parameters to base_config.
        Assumes params keys match BoostingConfig field names (e.g., max_depth, learning_rate).
        """
        cfg = self.base_config
        # dataclasses.replace works if BoostingConfig is a dataclass.
        # If not, fallback to setattr on a shallow copy.
        try:
            cfg2 = replace(cfg, **params)
        except Exception:
            cfg2 = cfg
            for k, v in params.items():
                setattr(cfg2, k, v)
        return cfg2


    def _append_trial_row(self, row: Dict[str, Any]) -> None:
        if self.trials_df_ is None:
            self.trials_df_ = pd.DataFrame([row])
        else:
            self.trials_df_ = pd.concat([self.trials_df_, pd.DataFrame([row])], axis=0, ignore_index=True)


    @staticmethod
    def _compute_metric_mean_std(metrics_df: pd.DataFrame, metric: str) -> Dict[str, float]:
        if metric not in metrics_df.columns:
            raise ValueError(f"Objective metric '{metric}' not found in metrics_df columns.")
        v = pd.to_numeric(metrics_df[metric], errors="coerce").dropna().to_numpy()
        if len(v) == 0:
            return {"mean": float("nan"), "std": float("nan")}
        return {"mean": float(np.mean(v)), "std": float(np.std(v, ddof=1)) if len(v) > 1 else 0.0}


    @staticmethod
    def _underprediction_penalty(
        preds_df: pd.DataFrame,
        y_true: str,
        y_pred: str,
        q: float,
    ) -> float:
        """
        Penalty for underprediction on 'severe' cases.

        Severe is defined as y_true >= quantile(y_true, q) computed on the provided preds_df.
        Penalty uses signed underprediction magnitude:
            under = max(y_true - yhat, 0)
        Returns mean(under) over severe cases, or 0.0 if no severe cases exist.
        """
        if y_true not in preds_df.columns or y_pred not in preds_df.columns:
            return 0.0

        y = pd.to_numeric(preds_df[y_true], errors="coerce").to_numpy()
        yhat = pd.to_numeric(preds_df[y_pred], errors="coerce").to_numpy()

        mask = np.isfinite(y) & np.isfinite(yhat)
        y = y[mask]
        yhat = yhat[mask]
        if len(y) == 0:
            return 0.0

        thr = np.quantile(y, q)
        severe = y >= thr
        if severe.sum() == 0:
            return 0.0

        under = np.maximum(y[severe] - yhat[severe], 0.0)
        return float(np.mean(under))


    def _combine_loss(self, obj_mean: float, obj_std: float, under_penalty: float) -> float:
        """
        Combine objective metric with stability and underprediction penalty.
        """
        loss = float(obj_mean)

        if self.tuner_config.selection_mode == "mean_plus_std":
            loss += float(self.tuner_config.stability_alpha) * float(obj_std)

        loss += float(self.tuner_config.underprediction_lambda) * float(under_penalty)
        return float(loss)
