import json
from pathlib import Path

import numpy as np
import pandas as pd


def _serialize_csv_cell(value):
    if isinstance(value, np.ndarray):
        return json.dumps(value.tolist())
    if isinstance(value, (list, tuple)):
        return json.dumps(list(value))
    return value


def write_pandas_df(df: pd.DataFrame, output_path: Path) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    safe_df = df.copy()
    for col in safe_df.columns:
        safe_df[col] = safe_df[col].map(_serialize_csv_cell)
    safe_df.to_csv(output_path, index=False, sep=",", decimal=".")


def write_internal_json_dhsm(data: list[dict], output_path: Path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
