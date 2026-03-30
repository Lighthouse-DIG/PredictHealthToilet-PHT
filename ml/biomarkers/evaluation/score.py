"""
Score module that generates full metrics report on trained model
"""

import argparse
import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import matplotlib
matplotlib.use("Agg")  # important in headless environments (Azure)
import matplotlib.pyplot as plt
import mlflow.pyfunc

import mlflow
import numpy as np
import pandas as pd
from scipy.stats import norm
from sklearn.metrics import r2_score

from metrics import compute_metrics, determine_problem_type
from loader import (
    load_dataframe, split_features_labels,
    align_predictions, run_predictions,
    load_cluster_species_mapping
)


def safe_name(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", str(s)).strip("_")


def fmt_interval(lo: float, hi: float) -> str:
    if np.isneginf(lo):
        return f"≤{hi:g}"
    if np.isposinf(hi):
        return f">{lo:g}"
    return f"({lo:g},{hi:g}]"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("score")
    parser.add_argument("--model_input_folder", type=str, required=True, help="Path of the trained model folder.")
    parser.add_argument("--target_column", type=str, required=True, help="Target column to use in model.")
    parser.add_argument("--train_data", type=str, required=True, help="CSV (or folder) with the training split.")
    parser.add_argument("--test_data", type=str, required=True, help="CSV (or folder) with the test split.")
    parser.add_argument("--score_output", type=str, required=True, help="Folder to write predictions/metrics.")

    # Error bands (defaults per target if none provided)
    parser.add_argument(
        "--error_bands",
        type=float,
        nargs="+",
        default=None,
        help="Error bands to plot ±k (e.g., --error_bands 3 5).",
    )

    # Optional thresholds for segmenting (if empty, no segmentation)
    parser.add_argument(
        "--segment_thresholds",
        type=float,
        nargs="+",
        default=[],
        help="Optional thresholds (e.g., USG: 1015 1025 1030). If empty, no segmentation.",
    )

    return parser.parse_args()


def align_feature_space(
    features: pd.DataFrame,
    reference_columns: Sequence[str],
) -> pd.DataFrame:
    missing = [col for col in reference_columns if col not in features.columns]
    if missing:
        print(f"Adding missing feature columns (filled with 0): {missing}")
    extra = [col for col in features.columns if col not in reference_columns]
    if extra:
        print(f"Dropping extra feature columns not seen during training: {extra}")
    aligned = features.reindex(columns=reference_columns, fill_value=0)
    return aligned


def load_feature_columns(model_dir: Path) -> Optional[List[str]]:
    feature_path = model_dir / "feature_columns.json"
    if not feature_path.exists():
        print(f"No feature column metadata found at {feature_path}")
        return None
    try:
        payload = json.loads(feature_path.read_text())
    except json.JSONDecodeError as exc:
        print(f"Failed to parse feature column metadata: {exc}")
        return None

    if isinstance(payload, dict) and "feature_columns" in payload:
        payload = payload["feature_columns"]

    if not isinstance(payload, list):
        print("Feature column metadata is not a list; ignoring.")
        return None

    columns: List[str] = [str(col) for col in payload]
    if not columns:
        print("Feature column metadata is empty.")
        return None

    print(f"Loaded {len(columns)} feature columns from metadata.")
    return columns


def save_outputs(
    y_true: pd.Series,
    y_pred: np.ndarray,
    metrics: Dict[str, Optional[float]],
    output_dir: Path,
) -> Tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)

    metrics_path = output_dir / "metrics.json"
    serializable = {
        k: (float(v) if isinstance(v, (np.floating, np.float64)) else v)
        for k, v in metrics.items()
    }
    metrics_path.write_text(json.dumps(serializable, indent=2))
    print(f"Metrics written to {metrics_path}")

    predictions_df = pd.DataFrame({"actual": y_true, "prediction": y_pred})
    predictions_path = output_dir / "predictions.csv"
    predictions_df.to_csv(predictions_path, index=False)
    print(f"Predictions written to {predictions_path}")

    return metrics_path, predictions_path


def log_regression_plots_with_mlflow(
    y_train: Optional[pd.Series],
    y_pred_train: Optional[np.ndarray],
    y_test: pd.Series,
    y_pred_test: np.ndarray,
    target_name: str,
    error_bands: Sequence[float],
    segment_thresholds: Sequence[float] = (),
    artifact_subdir: str = "plots",
    output_dir: Optional[Path] = None,
) -> Path:
    """
    Dynamic yet resilient:
      - Titles/axes based on target_name
      - Configurable ±k bands (error_bands)
      - Optional segmentation (segment_thresholds). If empty, it is omitted.
      - Saves PNGs under output_dir/plots/ and logs them to MLflow.
    """
    t = str(target_name)
    t_slug = safe_name(t)

    # ---- sanitize arrays ----
    y_test_arr = pd.Series(y_test).astype(float).to_numpy().ravel()
    y_pred_test_arr = pd.Series(y_pred_test).astype(float).to_numpy().ravel()

    have_train = y_train is not None and y_pred_train is not None
    if have_train:
        y_train_arr = pd.Series(y_train).astype(float).to_numpy().ravel()
        y_pred_train_arr = pd.Series(y_pred_train).astype(float).to_numpy().ravel()

    # ---- R2 ----
    r2_test = float(r2_score(y_test_arr, y_pred_test_arr))
    r2_train = float("nan")
    if have_train:
        r2_train = float(r2_score(y_train_arr, y_pred_train_arr))

    # Physical plots_dir (outputs)
    plots_dir = (Path(output_dir) / artifact_subdir) if output_dir is not None else Path(artifact_subdir)
    plots_dir.mkdir(parents=True, exist_ok=True)

    # =========================================================
    # FIG 1: Predicted vs Gold
    # =========================================================
    fig1, ax = plt.subplots(figsize=(14, 10))
    ax.set_title(f"Predicted_{t} vs {t} | Train R2:{r2_train:.3f} | Test R2:{r2_test:.3f}")

    ax.plot(y_test_arr, y_pred_test_arr, "o", color="orange", label="Test", alpha=1)
    if have_train:
        ax.plot(y_train_arr, y_pred_train_arr, "bo", label="Train", alpha=0.6)

    # diagonal + bands
    y_min = float(np.min(y_test_arr if not have_train else np.concatenate([y_train_arr, y_test_arr])))
    y_max = float(np.max(y_test_arr if not have_train else np.concatenate([y_train_arr, y_test_arr])))
    y_line = np.linspace(y_min, y_max, 200)

    ax.plot(y_line, y_line, "x", color="black", label="Ideal")

    # Dynamic ±k bands
    for k in error_bands:
        ax.plot(y_line, y_line + k, "-", color="black", alpha=0.5, label=f"{t} Difference ± {k:g}")
        ax.plot(y_line, y_line - k, "-", color="black", alpha=0.5)

    ax.grid(which="both", linestyle=":", linewidth=0.5, color="black")
    ax.minorticks_on()
    ax.tick_params(which="minor", direction="in", length=2, width=1, color="gray")
    ax.legend()
    ax.set_xlabel(f"{t}")
    ax.set_ylabel(f"Predicted_{t}")
    fig1.tight_layout()

    # Unique filename per target
    fig1_fname = f"predicted_vs_{t_slug}.png"
    fig1_path = plots_dir / fig1_fname
    fig1.savefig(fig1_path, dpi=150, bbox_inches="tight")
    mlflow.log_figure(fig1, f"{artifact_subdir}/{fig1_fname}")
    plt.close(fig1)

    # ---- metrics (for viewing curves in Azure ML) ----
    # Pred vs Gold: average prediction per gold bin (test)
    bins_for_metrics = 30
    gold_bins = np.linspace(y_min, y_max, bins_for_metrics + 1)
    gold_bin_idx = np.digitize(y_test_arr, gold_bins) - 1
    for b in range(bins_for_metrics):
        mask = gold_bin_idx == b
        if not np.any(mask):
            continue
        mean_pred = float(np.mean(y_pred_test_arr[mask]))
        # step = index of the bin, metric = mean prediction in that bin
        mlflow.log_metric(f"{t_slug}_pred_vs_mean_pred", mean_pred, step=b)

    # =========================================================
    # FIG 2: Error analysis
    # =========================================================
    error_test = y_test_arr - y_pred_test_arr
    if have_train:
        error_train = y_train_arr - y_pred_train_arr
    else:
        error_train = None

    def frac_within(err: np.ndarray, k: float) -> float:
        return float(np.mean((err >= -k) & (err <= k)))

    band_stats_test = {float(k): frac_within(error_test, float(k)) for k in [1.0,2.0,3.0, 5.0]}
    band_stats_train = None
    if have_train:
        band_stats_train = {float(k): frac_within(error_train, float(k)) for k in [1.0,2.0,3.0, 5.0]}

    # Optional segmentation (by intervals defined via thresholds)
    seg_lines: List[str] = []
    thresholds = sorted([float(x) for x in segment_thresholds]) if segment_thresholds else []
    if thresholds:
        edges = [-np.inf] + thresholds + [np.inf]
        k_main = float(error_bands[0]) if len(error_bands) > 0 else 3.0

        for lo, hi in zip(edges[:-1], edges[1:]):
            mask = (y_test_arr > lo) & (y_test_arr <= hi)
            n = int(np.sum(mask))
            if n == 0:
                frac = float("nan")
            else:
                frac = float(np.mean(((error_test >= -k_main) & (error_test <= k_main)) & mask))
            seg_lines.append(f"±{k_main:g} in {fmt_interval(lo, hi)}: {frac:.3f} (n={n})")
        seg_lines = seg_lines[:6]

    n_bins = 70
    fig2, axes = plt.subplots(3, 1, figsize=(20, 18))

    # 1) Error vs Gold
    axes[0].set_title(f"{t} Model - Error Computation")
    axes[0].plot(y_test_arr, error_test, "o", color="orange", label="Test", alpha=1)
    if have_train:
        axes[0].plot(y_train_arr, error_train, "bo", label="Train", alpha=0.6)

    for k in error_bands:
        axes[0].axhline(k, color="k", linestyle="--", linewidth=1, label=f"± {k:g} {t}")
        axes[0].axhline(-k, color="k", linestyle="--", linewidth=1)

    axes[0].grid(which="both", linestyle="--", color="black", alpha=0.3)
    axes[0].legend()
    axes[0].set_xlabel(f"{t}")
    axes[0].set_ylabel(f"Error ({t} - Predicted_{t})")

    # 2) Train hist (if available)
    if have_train:
        mu_train, std_train = norm.fit(error_train)
        band_txt_train = ", ".join([f"±{k:g}={band_stats_train[float(k)]:.3f}" for k in [1.0,2.0,3.0, 5.0]])
        axes[1].set_title(
            rf"Train Error Distribution | mu={mu_train:.3f} | std={std_train:.3f} | {band_txt_train}"
        )
        _, bins_train, _ = axes[1].hist(error_train, bins=n_bins, density=False, label="Train Error Histogram")
        bin_w_train = bins_train[1] - bins_train[0]
        x_train = np.linspace(bins_train.min(), bins_train.max(), 400)
        y_train_norm = norm.pdf(x_train, mu_train, std_train) * len(error_train) * bin_w_train
        axes[1].plot(x_train, y_train_norm, linestyle="--", linewidth=2, label="Normal fit")
        axes[1].set_xticks(np.linspace(bins_train.min(), bins_train.max(), 11))
        axes[1].tick_params(axis="x", rotation=45)
        for v in [v for k in error_bands for v in (k, -k)]:
            axes[1].axvline(x=v, color="k", linestyle="--", linewidth=1)
        axes[1].legend()
        axes[1].grid()
    else:
        axes[1].set_title("Train Error Distribution (not available in scoring step)")
        axes[1].axis("off")

    # 3) Test hist
    mu_test, std_test = norm.fit(error_test)
    band_txt_test = ", ".join([f"±{k:g}={band_stats_test[float(k)]:.3f}" for k in [1.0,2.0,3.0, 5.0]])
    title = rf"Test Error Distribution | mu={mu_test:.3f} | std={std_test:.3f} | {band_txt_test}"
    if seg_lines:
        title += "\n" + " | ".join(seg_lines)

    axes[2].set_title(title)
    _, bins_test, _ = axes[2].hist(error_test, bins=n_bins, density=False, color="orange", label="Test Error Histogram")
    bin_w_test = bins_test[1] - bins_test[0]
    x_test = np.linspace(bins_test.min(), bins_test.max(), 400)
    y_test_norm = norm.pdf(x_test, mu_test, std_test) * len(error_test) * bin_w_test
    axes[2].plot(x_test, y_test_norm, linestyle="--", linewidth=2, label="Normal fit")
    axes[2].set_xticks(np.linspace(bins_test.min(), bins_test.max(), 11))
    axes[2].tick_params(axis="x", rotation=45)
    for v in [v for k in error_bands for v in (k, -k)]:
        axes[2].axvline(x=v, color="k", linestyle="--", linewidth=1)
    axes[2].grid()
    axes[2].legend()

    fig2.tight_layout()

    # Unique filename per target
    fig2_fname = f"error_analysis_{t_slug}.png"
    fig2_path = plots_dir / fig2_fname
    fig2.savefig(fig2_path, dpi=150, bbox_inches="tight")
    mlflow.log_figure(fig2, f"{artifact_subdir}/{fig2_fname}")
    plt.close(fig2)

    # ---- metrics (error histogram in Azure ML) ----
    hist_bins = 30
    counts, bin_edges = np.histogram(error_test, bins=hist_bins)
    for b, count in enumerate(counts):
        mlflow.log_metric(f"{t_slug}_error_hist_count", float(count), step=b)

    return plots_dir


def log_results_with_mlflow(
    model_loader: str,
    model_artifact: Path,
    label_column: str,
    test_size: int,
    metrics: Dict[str, Optional[float]],
    metrics_path: Path,
    predictions_path: Path,
    cluster_mapping_available: bool,
    problem_type: str,
    y_train: pd.Series,
    y_pred_train: np.ndarray,
    y_test: pd.Series,
    y_pred_test: np.ndarray,
    score_output_dir: Path,
    error_bands: Sequence[float],
    segment_thresholds: Sequence[float],
) -> None:
    active_run = mlflow.active_run()
    run_context = (
        mlflow.start_run(run_name="model-scoring")
        if active_run is None
        else mlflow.start_run(run_name="model-scoring", nested=True)
    )

    with run_context as run:
        mlflow.log_param("label_column", label_column)
        mlflow.log_param("test_rows", test_size)
        mlflow.log_param("model_loader", model_loader)
        mlflow.log_param("model_artifact", str(model_artifact))
        mlflow.log_param("cluster_species_mapping", cluster_mapping_available)
        mlflow.log_param("error_bands", ",".join(str(x) for x in error_bands))
        mlflow.log_param("segment_thresholds", ",".join(str(x) for x in error_bands))

        for name, value in metrics.items():
            if isinstance(value, (int, float)) and value is not None:
                mlflow.log_metric(name, float(value))

        mlflow.log_artifact(str(metrics_path))
        mlflow.log_artifact(str(predictions_path))

        # plots only for regression
        if problem_type == "regression":
            plots_dir = log_regression_plots_with_mlflow(
                y_train=y_train,
                y_pred_train=y_pred_train,
                y_test=y_test,
                y_pred_test=y_pred_test,
                target_name=label_column,
                error_bands=error_bands,
                segment_thresholds=segment_thresholds,
                artifact_subdir="plots",
                output_dir=score_output_dir,
            )
            # optional but useful: log the entire folder (in case the UI doesn't index images)

        print(f"Metrics, predictions and plots logged to MLflow run {run.info.run_id}")


def main() -> None:
    args = parse_args()

    # Defaults per target (if you don't pass --error_bands)
    DEFAULT_ERROR_BANDS = {
        "gold_usg": [3.0, 5.0],
        "gold_conductivity": [5.0, 10.0],
        "gold_volume": [25.0, 50.0],
    }

    # Resolve final bands
    target_key = args.target_column.strip().lower()
    if args.error_bands is None:
        error_bands = DEFAULT_ERROR_BANDS.get(target_key, [3.0, 5.0])
    else:
        error_bands = list(args.error_bands)

    segment_thresholds = list(args.segment_thresholds) if args.segment_thresholds else []

    # Always load data (in your version it was inside the if and broke)
    train_df = load_dataframe(args.train_data)
    test_df = load_dataframe(args.test_data)

    # Load model and metadata
    model_dir = Path(args.model_input_folder)

# Load the registered model in Azure ML as MLFLOW_MODEL / or a folder with MLmodel
    model = mlflow.pyfunc.load_model(str(model_dir))

    # For parameter logging
    loader = "mlflow_pyfunc"
    artifact_path = model_dir / "MLmodel"

    # If you keep saving these json files next to the model, this still works:
    cluster_mapping = load_cluster_species_mapping(model_dir)


    # Features/labels
    X_test, y_test = split_features_labels(test_df, args.target_column)

    if args.target_column in train_df.columns:
        train_features = train_df.drop(columns=[args.target_column])
    else:
        train_features = train_df.copy()

    feature_columns = load_feature_columns(model_dir) or list(train_features.columns)

    # --- TRAIN preds ---
    X_train, y_train = split_features_labels(train_df, args.target_column)
    X_train = align_feature_space(X_train, feature_columns)
    raw_pred_train = run_predictions(model, X_train)
    y_pred_train = align_predictions(y_train, raw_pred_train, cluster_mapping=cluster_mapping)

    # --- TEST preds ---
    X_test = align_feature_space(X_test, feature_columns)
    raw_predictions = run_predictions(model, X_test)
    aligned_predictions = align_predictions(y_test, raw_predictions, cluster_mapping=cluster_mapping)

    problem_type = determine_problem_type(y_test)
    metrics = compute_metrics(problem_type, y_test, aligned_predictions)

    score_output_dir = Path(args.score_output)
    metrics_path, predictions_path = save_outputs(
        y_test, aligned_predictions, metrics, score_output_dir
    )

    log_results_with_mlflow(
        model_loader=loader,
        model_artifact=artifact_path,
        label_column=args.target_column,
        test_size=len(y_test),
        metrics=metrics,
        metrics_path=metrics_path,
        predictions_path=predictions_path,
        cluster_mapping_available=bool(cluster_mapping),
        problem_type=problem_type,
        y_train=y_train,
        y_pred_train=y_pred_train,
        y_test=y_test,
        y_pred_test=aligned_predictions,
        score_output_dir=score_output_dir,
        error_bands=error_bands,
        segment_thresholds=segment_thresholds,
    )


if __name__ == "__main__":
    main()
