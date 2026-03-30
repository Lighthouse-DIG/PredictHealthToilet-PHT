from typing import Dict, Optional, List
import pandas as pd
import numpy as np
from sklearn.metrics import (
    mean_absolute_error,
    mean_absolute_percentage_error,
    mean_squared_error,
    median_absolute_error,
    r2_score,
)

METRIC_KEYS = [
    "mae",
    "mse",
    "mape",
    "median_absolute_error",
    "r2",
]

def determine_problem_type(labels: pd.Series) -> str:
    # We always work in regression
    return "regression"


def compute_metrics(problem_type: str, y_true: pd.Series, y_pred: np.ndarray) -> Dict[str, Optional[float]]:
    metrics: Dict[str, Optional[float]] = {key: None for key in METRIC_KEYS}
    print("Analyzing regression metrics...")
    numeric_metrics = _compute_numeric_metrics(y_true, y_pred)
    metrics.update(numeric_metrics)
    return metrics


def _compute_numeric_metrics(y_true: pd.Series, y_pred: np.ndarray) -> Dict[str, Optional[float]]:
    try:
        actual = pd.Series(y_true).astype(float).to_numpy()
        predicted = pd.Series(y_pred).astype(float).to_numpy()
    except (TypeError, ValueError):
        return {"mae": None, "mse": None, "mape": None, "median_absolute_error": None, "r2": None}


    output = {
    "mae": float(mean_absolute_error(actual, predicted)),
    "mse": float(mean_squared_error(actual, predicted)),
    "median_absolute_error": float(median_absolute_error(actual, predicted)),
    "r2": float(r2_score(actual, predicted)),  
}

    try:
        mape_value = mean_absolute_percentage_error(actual, predicted)
        output["mape"] = float(mape_value) if np.isfinite(mape_value) else None
    except ValueError:
        output["mape"] = None

    return output


def aggregate_metrics(per_fold: List[Dict[str, Optional[float]]]) -> Dict[str, Optional[float]]:
    aggregate: Dict[str, Optional[float]] = {}
    for metric in METRIC_KEYS:
        values = [fold[metric] for fold in per_fold if fold.get(metric) is not None]
        if not values:
            aggregate[f"mean_{metric}"] = None
            aggregate[f"std_{metric}"] = None
            continue
        aggregate[f"mean_{metric}"] = float(np.mean(values))
        aggregate[f"std_{metric}"] = float(np.std(values))
    return aggregate
