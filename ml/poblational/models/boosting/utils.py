from pathlib import Path
import pandas as pd
import mlflow
import matplotlib.pyplot as plt
from typing import List, Tuple
from column_utils import (CLIMATE_FEATURES, POP_FEATURES_PREFIX, ECO_FEATURES, 
                          SEASON_GAUSSIAN_COLUMN, NON_LINEAL_FEATURES, KERNEL_FEATURES_PREFIX, INTERACTION_STRING
                          )



def load_dataset(csv_path: Path) -> pd.DataFrame:
    return pd.read_csv(csv_path, quotechar='"', skipinitialspace=True)


def get_model_features(df: pd.DataFrame) -> Tuple[List[str], List[str]]:
    
    POP_FEATURES = [col for col in df if col.startswith(POP_FEATURES_PREFIX) and not col.endswith(("0001E", "0026E", "0027E"))]
    HW_KERNEL_FEATURES = [col for col in df if col.startswith(KERNEL_FEATURES_PREFIX)]
    INTERACTION_FEATURES = [col for col in df.columns if INTERACTION_STRING in col]

    FEATURE_COLUMNS = CLIMATE_FEATURES + HW_KERNEL_FEATURES + [SEASON_GAUSSIAN_COLUMN] + NON_LINEAL_FEATURES + POP_FEATURES + ECO_FEATURES + INTERACTION_FEATURES
    FEATURE_COLUMNS = list(dict.fromkeys(FEATURE_COLUMNS))

    return FEATURE_COLUMNS


def joblib_filename(value: str) -> str:
    """File ends with .joblib"""
    if not value.endswith(".joblib"):
        return f"{value}.joblib"
    return value


def save_and_log_plot(fig, output_path: Path):
    try:
        fig.savefig(output_path, bbox_inches="tight", dpi=150)
        mlflow.log_artifact(str(output_path))
    except Exception as e:
        print(f"Error saving the plot: {e}")
        raise
    finally:
        plt.close(fig)


def parse_int_list(value: str) -> list:
    """Transform '2,3,4' in [2, 3, 4]"""
    return [int(x.strip()) for x in value.split(',')]


def parse_float_list(value: str) -> list:
    """Transform '0.01,0.05,0.1' in [0.01, 0.05, 0.1]"""
    return [float(x.strip()) for x in value.split(',')]