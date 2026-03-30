import pandas as pd
import numpy as np
from typing import Dict, List, Tuple

from sklearn.metrics import (mean_absolute_error, mean_squared_error, r2_score)


def _filter_positive_targets(y_true: np.ndarray,
                            y_pred: np.ndarray
                            ) -> Tuple[np.ndarray, np.ndarray]:

    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    if y_true.shape != y_pred.shape:
        raise ValueError("y_true and y_pred must have the same shape")

    mask = y_true > 0

    return y_true[mask], y_pred[mask]


def _mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """
    Mean Absolute Percentage Error (MAPE)
    Asume que y_true no contiene ceros.
    """
    if len(y_true) == 0:
        return np.nan

    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100


def _stage_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:

    y_true_pos, y_pred_pos = _filter_positive_targets(y_true, y_pred)

    out = {
        "mae": mean_absolute_error(y_true, y_pred),
        "rmse": np.sqrt(mean_squared_error(y_true, y_pred)), 
        "r2": r2_score(y_true, y_pred),
        "pos_r2": r2_score(y_true_pos, y_pred_pos),
        "pos_MAPE": _mape(y_true_pos, y_pred_pos)
    }

    return out


def _weekly_aggregate_metrics(preds_df: pd.DataFrame, time_col: str) -> Dict[str, float]:
    """
    preds_df needs: [time_col, y_true, y_pred]
    Aggregates across counties per week (sum).
    """
    agg = preds_df.groupby(time_col, as_index=False).sum(numeric_only=True)

    out = {
        "mae_week_sum": mean_absolute_error(agg["y_true"], agg["y_pred"]),
        "rmse_week_sum": np.sqrt(mean_squared_error(agg["y_true"], agg["y_pred"])),
    }

    return out


def _calculate_precision(y_true: pd.Series,
                         y_pred: pd.Series,
                         deltas: List[int]
                         ) -> Dict[str, float]:
    
    mask = (y_true > 0).to_numpy() if hasattr(y_true, "to_numpy") else (y_true > 0)
    y_pos_true = y_true[mask]
    y_pos_pred = y_pred[mask]

    precision = {}

    for d in deltas:
        total_precision = (
            sum(1 if (y_p - d <= y_t <= y_p + d) else 0
                for y_p, y_t in zip(y_pred, y_true))
            * 100 / len(y_true)
        )
        precision[f"total_precision_delta{d}"] = total_precision

        if len(y_pos_true) == 0:
            total_pos_precision = np.nan
            precision[f"total_pos_precision_delta{d}"] = total_pos_precision
        else:
            total_pos_precision = (
                sum(1 if (y_pred - d <= y_true <= y_pred + d) else 0
                    for y_pred, y_true in zip(y_pos_pred, y_pos_true))
                * 100 / len(y_pos_true)
            )
            precision[f"total_pos_precision_delta{d}"] = total_pos_precision

    return precision