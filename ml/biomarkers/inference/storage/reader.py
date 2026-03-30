import json
from pathlib import Path

import pandas as pd


def parse_json_bytes(blob_bytes: bytes, name: str) -> pd.DataFrame:
    suffix = Path(name).suffix.lower()
    if suffix in {".jsonl", ".ndjson"}:
        df = pd.read_json(blob_bytes.decode("utf-8"), lines=True)
        if df.empty:
            raise ValueError(f"JSONL dataset is empty: {name}")
        return df

    payload = json.loads(blob_bytes.decode("utf-8"))
    if isinstance(payload, list):
        if not payload:
            raise ValueError(f"JSON list is empty: {name}")
        return pd.DataFrame(payload)

    if isinstance(payload, dict):
        values = list(payload.values())
        if values and all(isinstance(v, (list, tuple)) for v in values):
            lengths = {len(v) for v in values}
            if len(lengths) == 1:
                return pd.DataFrame(payload)
        return pd.DataFrame([payload])

    raise ValueError("JSON payload must be a list or dict.")


def read_internal_json_dhsm(file_path: str) -> dict:
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def read_internal_pandas(file_path: Path, sep: str = ",") -> pd.DataFrame:
    """
    Internal CSV reader that automatically supports mixed cells:
      - array columns stored as stringified lists -> np.ndarray(float)
      - scalar numeric columns -> float
      - date/text/id columns -> unchanged
    """
    if not file_path.exists():
        raise FileNotFoundError(f"Internal data not found: {file_path}")

    df = pd.read_csv(file_path, low_memory=False, sep=sep)

    if df.empty:
        raise ValueError("Internal dataset is empty; cannot proceed.")

    return df