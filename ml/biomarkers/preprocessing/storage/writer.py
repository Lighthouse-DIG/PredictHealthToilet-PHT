import json
import numpy as np
import pandas as pd
from pathlib import Path

def _serialize_csv_cell(v):
    if isinstance(v, np.ndarray):
        return json.dumps(v.tolist())
    if isinstance(v, (list, tuple)):
        return json.dumps(list(v))
    return v

def write_pandas_df(df: pd.DataFrame, output_path: Path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    safe_df = df.copy()
    for col in safe_df.columns:
        safe_df[col] = safe_df[col].map(_serialize_csv_cell)
    safe_df.to_csv(output_path, index=False, sep=",", decimal=".")

def write_json(data: list[dict], output_path: Path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
