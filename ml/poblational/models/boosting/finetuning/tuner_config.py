from dataclasses import dataclass


@dataclass
class BoostingHyperoptTunerConfig:
    """
    Configuration for Hyperopt-based tuning of BoostingPipeline.

    selection_mode:
      - "mean": optimize mean loss across LOYO folds
      - "mean_plus_std": optimize mean + alpha*std across LOYO folds (stability-aware)

    objective_metric:
      - metric name expected to exist in the per-fold metrics dataframe returned by validate_loyo
    """
    n_trials: int = 50
    random_state: int = 42

    # which metric to optimize
    objective_metric: str = "mae"

    # penalize underprediction on severe cases
    severity_quantile: float = 0.95
    underprediction_lambda: float = 0.0

    # stability-aware selection
    selection_mode: str = "mean"  # "mean" or "mean_plus_std"
    stability_alpha: float = 0.0  # (used only if selection_mode="mean_plus_std")
    y_pred: str = "y_pred"