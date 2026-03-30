from dataclasses import dataclass, field
from typing import Literal


@dataclass
class BoostingConfig:

    objective: str = "tweedie"
    tweedie_variance_power: float = 1.2
    n_estimators: int = 300
    max_depth: int = 6
    learning_rate: float = 0.05
    num_leaves: int = 31
    min_child_samples: int = 30
    reg_alpha: float = 0.1 
    reg_lambda: float = 1.0 
    subsample: float = 0.8
    colsample_bytree: float = 0.8
    max_bin: int = 255 
    random_state: int = 42
    # Scale options
    scaler_x: Literal["standard", "robust", "minmax", "None"] = "None"
    # Metrics config
    deltas: list[int] = field(default_factory=lambda: [2,3,4])