import numpy as np
import pandas as pd

from dataclasses import asdict
from typing import Dict, List, Optional, Tuple

import matplotlib.pyplot as plt
import joblib

from sklearn.base import BaseEstimator
# from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.preprocessing import StandardScaler, RobustScaler, MinMaxScaler, FunctionTransformer
from sklearn.pipeline import Pipeline

import lightgbm as lgb

from model_config import BoostingConfig
from model_metrics import _stage_metrics, _weekly_aggregate_metrics, _calculate_precision
from column_utils import TARGET_COLUMN, DATE_COLUMN, YEAR_COLUMN


class BoostingPipeline(BaseEstimator):
    """
    
    """

    def __init__(
        self,
        config: Optional[BoostingConfig] = None,
        feature_cols: Optional[List[str]] = None,
        target_col: str = TARGET_COLUMN,
        time_col: str = DATE_COLUMN,
        year_col: str = YEAR_COLUMN
    ):
        self.config = config or BoostingConfig()
        self.feature_cols = feature_cols
        self.target_col = target_col
        self.time_col = time_col
        self.year_col = year_col

        # learned / fitted artifacts
        self.lightgbm_: Optional[Pipeline] = None
        self.is_fitted_: bool = False

    # uso de early stop y objective(poisson o tweedie)
    def fit(
        self,
        X_train: pd.DataFrame,
        y_train: np.ndarray
    ) -> "BoostingPipeline":
        
        objective = self.config.objective
        tweedie_variance_power = self.config.tweedie_variance_power

        if objective !="tweedie":
            tweedie_variance_power = None

        self.lightgbm_ = Pipeline(
            [
                ("scaler_x", self._scaler_selector(self.config.scaler_x)),
                ("model", lgb.LGBMRegressor(
                    objective=objective if objective != "None" else "regression",
                    tweedie_variance_power=tweedie_variance_power,
                    n_estimators=self.config.n_estimators,
                    max_depth=self.config.max_depth,
                    learning_rate=self.config.learning_rate,
                    num_leaves=self.config.num_leaves,
                    min_child_samples=self.config.min_child_samples,
                    reg_alpha=self.config.reg_alpha,
                    reg_lambda=self.config.reg_lambda,
                    subsample=self.config.subsample,
                    colsample_bytree=self.config.colsample_bytree,
                    max_bin=self.config.max_bin,
                    random_state=self.config.random_state
                )),
            ]
        )

        print("Training Boosting model...")
        self.lightgbm_.fit(X_train, y_train)
        print("Training completed.")
        self.is_fitted_ = True
        return self
    

    def predict_components(self, df: pd.DataFrame) -> pd.DataFrame:

        if not self.is_fitted_:
            raise ValueError("Pipeline not fitted.")

        X = df[self.feature_cols].copy()

        comps = self._predict_components_from_X(X=X)

        out = df[[self.time_col]].copy()
        out["y_pred"] = comps["y_pred"]

        if self.target_col in df.columns:
            out["y_true"] = df[self.target_col].to_numpy()
        if self.year_col in df.columns:
            out[self.year_col] = df[self.year_col].to_numpy()
        return out


    def predict(self, df: pd.DataFrame) -> np.ndarray:

        df = self._ensure_datetime(df)
        self._check_features(df)

        return self.predict_components(df)["y_pred"].to_numpy()


    def validate_loyo(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, Dict[str, float]]:
        
        df = self._ensure_datetime(df)
        self._check_features(df)

        years = sorted(df[self.year_col].unique())
        metrics_rows = []
        train_preds_rows = []
        preds_rows = []

        for y in years:
            train = df[df[self.year_col] != y].copy()
            val = df[df[self.year_col] == y].copy()


            X_train = train[self.feature_cols].copy()
            y_train = train[self.target_col].to_numpy()

            fold_model = BoostingPipeline(
                config=self.config,
                feature_cols=self.feature_cols,
                target_col=self.target_col,
                time_col=self.time_col,
                year_col=self.year_col,
            ).fit(X_train=X_train, y_train=y_train)

            train_comps = fold_model.predict_components(train)
            comps = fold_model.predict_components(val)
            y_true = comps["y_true"].to_numpy()

            metrics = _stage_metrics(y_true=y_true, y_pred=comps["y_pred"].to_numpy())
            metrics.update(_weekly_aggregate_metrics(comps[[self.time_col, "y_true", "y_pred"]], self.time_col))

            metrics["val_year"] = int(y)
            metrics["n_val_rows"] = len(val)
            metrics["pos_rate_val"] = float((val[self.target_col] > 0).mean())

            metrics_rows.append(metrics)

            train_comps = train_comps.copy()
            comps = comps.copy()
            train_comps["split"] = "train"
            train_comps["val_year"] = int(y)
            comps["split"] = "val"
            comps["val_year"] = int(y)
            train_preds_rows.append(train_comps)
            preds_rows.append(comps)

        metrics_df = pd.DataFrame(metrics_rows).sort_values("val_year").reset_index(drop=True)
        preds_df = pd.concat(preds_rows, axis=0).sort_values(self.time_col).reset_index(drop=True)
        train_preds_df = pd.concat(train_preds_rows, axis=0).sort_values(self.time_col).reset_index(drop=True)

        summary = metrics_df.drop(columns=["val_year"]).mean(numeric_only=True).to_dict()
        
        return metrics_df, preds_df, train_preds_df, summary


    def fit_final(self, df: pd.DataFrame) -> "BoostingPipeline":

        df = self._ensure_datetime(df)
        self._check_features(df)

        # Build design matrices
        X = df[self.feature_cols].copy()
        y = df[self.target_col].to_numpy()

        return self.fit(X, y)
    

    def evaluate(self, df: pd.DataFrame) -> Tuple[Dict[str, float], pd.DataFrame]:

        df = self._ensure_datetime(df)
        self._check_features(df)

        preds = self.predict_components(df)

        if "y_true" not in preds.columns:
            raise ValueError("Target column not found in df for evaluation.")
        
        y_true = preds["y_true"].to_numpy()

        metrics = _stage_metrics(
            y_true=y_true,
            y_pred=preds["y_pred"].to_numpy()
        )
        metrics.update(_weekly_aggregate_metrics(preds[[self.time_col, "y_true", "y_pred"]], self.time_col))
        metrics.update(_calculate_precision(y_true=preds["y_true"], y_pred=preds["y_pred"], deltas=self.config.deltas))

        return metrics, preds
    

    # --------- Persistence ---------
    def save(self, path: str) -> None:
        payload = {
            "config": asdict(self.config),
            "feature_cols": self.feature_cols,
            "target_col": self.target_col,
            "time_col": self.time_col,
            "year_col": self.year_col,
            "lightgbm_": self.lightgbm_,
            "is_fitted_": self.is_fitted_
        }
        joblib.dump(payload, path)

    @staticmethod
    def load(path: str) -> "BoostingPipeline":
        payload = joblib.load(path)
        cfg = BoostingConfig(**payload["config"])

        obj = BoostingPipeline(
            config=cfg,
            feature_cols=payload.get("feature_cols", None),
            target_col=payload["target_col"],
            time_col=payload["time_col"],
            year_col=payload["year_col"],
        )

        # fitted model
        obj.lightgbm_ = payload.get("lightgbm_", None)

        obj.is_fitted_ = bool(payload.get("is_fitted_", False))

        return obj


    # --------- Plotting  ---------
    @staticmethod
    def plot_validation_by_year(metrics_df: pd.DataFrame, metric: str = "mae") -> None:
        if metric not in metrics_df.columns:
            raise ValueError(f"{metric} not in metrics_df.")

        fig, ax = plt.subplots()

        ax.bar(metrics_df["val_year"].astype(str), metrics_df[metric])
        ax.set_xlabel("Hold-out year")
        ax.set_ylabel(metric)
        ax.set_title(f"LOYO validation: {metric} by year")
        ax.grid(True, axis="y")

        return fig

    @staticmethod
    def plot_weekly_aggregate(preds_df: pd.DataFrame, time_col: str = "week", title: str = "Weekly totals") -> None:
        need = {time_col, "y_true", "y_pred"}
        missing = need - set(preds_df.columns)
        if missing:
            raise ValueError(f"Missing columns for plot: {missing}")

        agg = preds_df.groupby(time_col, as_index=False).sum(numeric_only=True)

        fig, ax = plt.subplots()

        ax.plot(agg[time_col], agg["y_true"], marker="o", label="Observed")
        ax.plot(agg[time_col], agg["y_pred"], marker="o", label="Predicted (final)")

        ax.set_xlabel(time_col)
        ax.set_ylabel("Sum over counties")
        ax.set_title(title)
        ax.legend()
        ax.grid(True)

        return fig

    @staticmethod
    def plot_actual_vs_preds(preds_df: pd.DataFrame, deltas: list, only_pos: bool = True):
        y_col="y_true"
        y_pred="y_pred"

        if only_pos:
            preds_df = preds_df[preds_df[y_col] > 0].copy()

        # Create figure with subplots
        fig, axes = plt.subplots(1, 1, figsize=(12, 6))

        # 1. Scatter plot: Actual vs Predicted
        axes.scatter(preds_df[y_col], preds_df[y_pred], alpha=0.6, s=30, color='orange', edgecolors='black', linewidth=0.5)

        # Perfect prediction line
        lims = [
            min(preds_df[y_col].min(), preds_df[y_pred].min()),
            max(preds_df[y_col].max(), preds_df[y_pred].max()),
        ]
        axes.plot(lims, lims, 'x--', color='black', lw=1, label='Perfect Prediction Line')

        colors = ["green", "red", "blue", "purple"]
        colors_selected = colors[:len(deltas)]
        for delta, color in zip(deltas, colors_selected):
            axes.plot(lims, [l+delta for l in lims], color=color, alpha=0.4, label=f'±{delta} HRI')
            axes.plot(lims, [l-delta for l in lims], color=color, alpha=0.4)

        axes.set_xlabel("Actual HRI's", fontsize=11)
        axes.set_ylabel("Predicted HRI's", fontsize=11)
        axes.set_title("Actual vs Predicted HRI's", fontsize=12, fontweight='bold')
        axes.legend(loc='best', fontsize=9)
        axes.grid(which='both', linestyle=':', linewidth='0.5', color='black')
        
        return fig

    @staticmethod
    def plot_error_diagnostics_counts(
        train_preds_df,
        val_preds_df,
        deltas: list,
        only_pos=True,
        bins_y=(1, 2, 4, 8, 16, np.inf),   # bins de intensidad
        n_bins_hist=60
    ):
        y_true="y_true"
        y_pred="y_pred"

        def frac_within(err, delta):
            err = np.asarray(err)
            return np.mean((err >= -delta) & (err <= delta))

        # --- filter positives ---
        train = train_preds_df.copy()
        val = val_preds_df.copy()
        if only_pos:
            train = train[train[y_true] > 0].copy()
            val = val[val[y_true] > 0].copy()

        # --- errors (y - y_pred) ---
        err_train = train[y_true].to_numpy() - train[y_pred].to_numpy()
        err_val = val[y_true].to_numpy() - val[y_pred].to_numpy()

        # --- fractions within ±delta ---
        frac_train = {delta: frac_within(err_train, delta) for delta in deltas}
        frac_val = {delta: frac_within(err_val, delta) for delta in deltas}

        # --- masks by y_true bins (validation only) ---
        y_val = val[y_true].to_numpy()
        bin_edges = np.array(bins_y, dtype=float)

        # bins define ranges: [b0,b1), [b1,b2), ...
        masks = []
        labels = []
        for i in range(len(bin_edges) - 1):
            lo, hi = bin_edges[i], bin_edges[i + 1]
            m = (y_val >= lo) & (y_val < hi)
            masks.append(m)
            if np.isinf(hi):
                labels.append(f">={int(lo)}")
            else:
                labels.append(f"{int(lo)}–{int(hi-1)}" if hi-lo > 1 else f"{int(lo)}")

        # --- figure ---
        fig, axes = plt.subplots(3, 1, figsize=(18, 16))

        for ax in axes:
            ax.grid(True, linestyle="--", alpha=0.3)

        def add_reference_lines(ax, deltas, colors, orientation='vertical'):
            """
            Añade líneas de referencia ±delta
            
            Parameters:
            -----------
            ax : matplotlib axis
            deltas : list of numeric values
            colors : list of colors
            orientation : 'vertical' or 'horizontal'
            """
            line_func = ax.axvline if orientation == 'vertical' else ax.axhline
            
            line_func(0, color="black", linewidth=1)
            for delta, color in zip(deltas, colors):
                line_func(delta, color=color, linestyle="--", linewidth=1, alpha=0.7, label=f'±{delta} HRI')
                line_func(-delta, color=color, linestyle="--", linewidth=1, alpha=0.7)

        # Colores para deltas
        colors = ["green", "red", "blue", "purple"][:len(deltas)]

        # 1) Error vs y_true (train + val)
        axes[0].set_title(f"HRI's - Error vs {y_true} ({'positives' if only_pos else 'all'})")
        axes[0].scatter(val[y_true], err_val, alpha=0.35, s=18, color="orange", label="Val (OOF)")
        axes[0].scatter(train[y_true], err_train, alpha=0.15, s=18, color="grey", label="Train (in-fold)")
        add_reference_lines(axes[0], deltas, colors, orientation='horizontal')
        axes[0].set(xlabel=y_true, ylabel=f"Error = {y_true} - {y_pred}")
        axes[0].legend()

        # Configuración común para histogramas
        hist_config = {'bins': n_bins_hist, 'density': False, 'alpha': 0.8}

        # 2) Train error histogram
        title_train = "Train error distribution | " + " | ".join([f"±{delta}={frac_train[delta]:.3f}" for delta in deltas])
        axes[1].set_title(title_train)
        axes[1].hist(err_train, **hist_config, color="grey", label="Train")
        add_reference_lines(axes[1], deltas, colors, orientation='vertical')
        axes[1].set(xlabel="Error", ylabel="Count")
        axes[1].legend()

        # 3) Val error histogram
        title_val = "Val (OOF) error distribution | " + " | ".join([f"±{delta}={frac_val[delta]:.3f}" for delta in deltas])
        axes[2].set_title(title_val)
        axes[2].hist(err_val, **hist_config, color="orange", label="Val (OOF)")
        add_reference_lines(axes[2], deltas, colors, orientation='vertical')
        axes[2].set(xlabel="Error", ylabel="Count")
        axes[2].legend()

        plt.tight_layout()
        
        return fig
    

    @staticmethod
    def plot_precision_heatmap(preds_df: pd.DataFrame, deltas: list, only_pos: bool = True):

        y_true="y_true"
        y_pred="y_pred"

        if only_pos:
            preds_df = preds_df[preds_df[y_true] > 0].copy()

        n_total = len(preds_df[y_true])

        def error_tolerance_vector(y_true, y_pred, deltas):
            y_true = np.asarray(y_true)
            y_pred = np.asarray(y_pred)

            error = np.abs(y_pred - y_true)

            bins = [np.sum(error == 0)]
            prev = 0
            for d in deltas:
                bins.append(np.sum((error > prev) & (error <= d)))
                prev = d

            bins.append(np.sum(error > deltas[-1]))
            return bins

        # Create figure with subplots
        fig, axes = plt.subplots(1, 1, figsize=(12, 6))

        tolerance_vector = error_tolerance_vector(y_true=preds_df[y_true], y_pred=preds_df[y_pred], deltas=deltas)
        tolerance_matrix = np.array([tolerance_vector])

        # Labels
        tol_labels = (
            ["=0"]
            + [f"(0–{deltas[0]}]"]
            + [f"({deltas[i-1]}–{deltas[i]}]" for i in range(1, len(deltas))]
            + [f">{deltas[-1]}"]
        )

        # Plot
        im = axes.imshow(
            tolerance_matrix,
            cmap="YlOrRd",
            aspect="auto",
            vmin=0,
            vmax=n_total
        )

        axes.set_xticks(range(len(tol_labels)))
        axes.set_xticklabels(tol_labels, rotation=45, ha="right")
        axes.set_yticks([0])
        axes.set_yticklabels(["Precision"])

        # Annotate cells: count + percentage
        for j, count in enumerate(tolerance_vector):
            pct = 100 * count / n_total if n_total > 0 else 0
            axes.text(
                j,
                0,
                f"{count}\n({pct:.1f}%)",
                ha="center",
                va="center",
                fontsize=8,
                fontweight="bold",
                color="black"
            )

        axes.set_title(
            f"Error Tolerance Distribution (n={n_total})",
            fontsize=12,
            fontweight="bold"
        )

        # Optional: colorbar
        cbar = plt.colorbar(im, ax=axes, fraction=0.046, pad=0.04)
        cbar.set_label("Number of HRI's")

        plt.tight_layout()

        return fig
    

    # ---------------------- Private methods -----------------------
    def _ensure_datetime(self, df: pd.DataFrame) -> pd.DataFrame:
        out = df.copy()
        out[self.time_col] = pd.to_datetime(out[self.time_col])
        return out


    def _check_features(self, df: pd.DataFrame) -> None:
        # --- validate columns config ---
        if self.feature_cols is None or len(self.feature_cols) == 0:
            raise ValueError("You must pass feature_cols at init.")

        missing = [c for c in self.feature_cols if c not in df.columns]
        if missing:
            raise ValueError(f"Missing required columns in df: {missing}")
        

    @classmethod
    def _identity(cls, X):
        return X


    @classmethod
    def _scaler_selector(cls, option: str , **kwargs):

        scaler_map = {
            "standard": StandardScaler,
            "robust": RobustScaler,
            "minmax": MinMaxScaler,
            "None": FunctionTransformer,
        }

        if option not in scaler_map:
            raise ValueError(
                f"Invalid scale option '{option}'. "
                f"Allowed: {list(scaler_map.keys())}"
            )

        if option == "None":
            return scaler_map[option](cls._identity, validate=False)

        return scaler_map[option](**kwargs)
    

    def _predict_components_from_X(self, X: pd.DataFrame, y_true: Optional[np.ndarray] = None) -> Dict[str, np.ndarray]:
        """
        Returns LightGBM predictions
        """
        if not (self.lightgbm_):
            raise ValueError("Pipeline not fitted.")

        # LightGBM
        y_pred = self.lightgbm_.predict(X)

        out = {
            "y_pred": y_pred,
        }

        if y_true is not None:
            out["y_true"] = np.asarray(y_true)

        return out
    