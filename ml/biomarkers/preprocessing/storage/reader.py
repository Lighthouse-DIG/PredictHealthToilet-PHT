import argparse
import os
from pathlib import Path
from io import StringIO
import ast
import json
import numpy as np
import pandas as pd


# ----------------------------
# Coercion helpers
# ----------------------------

def _is_listy_string(s: str) -> bool:
    s = s.strip()
    return len(s) >= 2 and s[0] == "[" and s[-1] == "]"


def _parse_array_from_listy_string(s: str):
    """Best-effort parser for strings like \"[1, 2, 3]\" or \"[ 1. 2. ... 4.]\" into np.ndarray(float)."""
    s = s.strip()
    if not _is_listy_string(s):
        return None

    # 1) JSON (clean)
    try:
        parsed = json.loads(s)
        if isinstance(parsed, list):
            return np.asarray(parsed, dtype=float)
    except Exception:
        pass

    # 2) literal_eval (allows tuples)
    try:
        parsed = ast.literal_eval(s)
        if isinstance(parsed, (list, tuple)):
            return np.asarray(parsed, dtype=float)
    except Exception:
        pass

    # 3) fallback: numpy-style repr with ellipsis -> drop ellipsis and parse numbers
    trimmed = s[1:-1].strip().replace("...", "")
    if trimmed:
        arr = np.fromstring(trimmed, sep=",")
        if arr.size == 0:
            arr = np.fromstring(trimmed, sep=" ")
        if arr.size > 0:
            return arr

    return None


def _coerce_csv_cell(v):
    if v is None:
        return v
    if isinstance(v, float) and np.isnan(v):
        return v

    # ndarray/list/tuple -> np.ndarray(float) when possible
    if isinstance(v, np.ndarray):
        try:
            return np.asarray(v, dtype=float)
        except Exception:
            return v

    if isinstance(v, (list, tuple)):
        try:
            return np.asarray(v, dtype=float)
        except Exception:
            return v

    if isinstance(v, (str, np.str_)):
        s = str(v).strip()

        parsed_arr = _parse_array_from_listy_string(s)
        if parsed_arr is not None:
            return parsed_arr

        scalar = _try_parse_scalar_float(s)
        if not isinstance(scalar, (str, np.str_)):
            return scalar

        # date (if applicable)
        dt = pd.to_datetime(s, errors="coerce")
        if not pd.isna(dt):
            return dt

        return v

    return _try_parse_scalar_float(v)


def _try_parse_scalar_float(v):
    """Convert numeric scalars / numeric strings to float; leave dates/strings unchanged."""
    if v is None:
        return v
    if isinstance(v, float) and np.isnan(v):
        return v
    if isinstance(v, bool):
        return v

    if isinstance(v, (int, float, np.number)):
        return float(v)

    if isinstance(v, (str, np.str_)):
        s = str(v).strip()
        try:
            return float(s)
        except Exception:
            return v

    return v


def _detect_column_kind(series: pd.Series, sample_n: int = 50) -> str:
    """
    Returns: "array" | "scalar_numeric" | "other"
    - array: any meaningful fraction of sampled values look like arrays (ndarray/list/"[...]")
    - scalar_numeric: mostly numeric scalars
    - other: dates/text/ids/etc.
    """
    s = series.dropna()
    if s.empty:
        return "other"

    n = min(sample_n, len(s))
    sample = s.sample(n, random_state=0).tolist()

    # array detection
    array_hits = 0
    for v in sample:
        if isinstance(v, (np.ndarray, list, tuple)):
            array_hits += 1
            continue
        if isinstance(v, (str, np.str_)) and _is_listy_string(str(v)):
            array_hits += 1

    if array_hits / len(sample) >= 0.2:
        return "array"

    # scalar numeric detection
    num_hits = 0
    for v in sample:
        if isinstance(v, bool):
            continue
        if isinstance(v, (int, float, np.number)):
            num_hits += 1
            continue
        if isinstance(v, (str, np.str_)):
            try:
                float(str(v).strip())
                num_hits += 1
            except Exception:
                pass

    if num_hits / len(sample) >= 0.8:
        return "scalar_numeric"

    return "other"


# ----------------------------
# Readers
# ----------------------------
def read_pickle(pickle_path: Path, index: bool = False) -> pd.DataFrame:
    if not pickle_path.exists():
        raise FileNotFoundError(f"Pickle file not found: {pickle_path}")

    obj = pd.read_pickle(pickle_path)

    if isinstance(obj, pd.DataFrame):
        df = obj
    elif isinstance(obj, pd.Series):
        df = obj.to_frame()
    else:
        df = pd.DataFrame(obj)

    if df.empty:
        raise ValueError("Pickle dataset is empty; cannot proceed.")

    for col in df.columns:
        df[col] = df[col].map(_coerce_csv_cell)

    # CSV in-memory validation (no file write)
    _buffer = StringIO()
    df.to_csv(_buffer, index=index)
    _ = _buffer.getvalue()

    return df


def read_pandas(
    csv_path: Path,
    skip_rows: list[int] | None = None,
    quotechar: str | None = '"',
    sep: str | None = ",",
    header: int | None = 1
) -> pd.DataFrame:
    csv_args = {}
    excel_args = {}

    if skip_rows is not None and len(skip_rows) > 0:
        csv_args["skiprows"] = skip_rows
        excel_args["skiprows"] = skip_rows
    if quotechar is not None:
        csv_args["quotechar"] = quotechar
    if sep is not None:
        csv_args["sep"] = sep
    if header is not None:
        # If you want consistent behavior across csv/excel:
        csv_args["header"] = header
        excel_args["header"] = header

    if csv_path.suffix.lower() == ".csv":
        df = pd.read_csv(csv_path, skipinitialspace=True, **csv_args)
    elif csv_path.suffix.lower() in (".xlsx", ".xls"):
        df = pd.read_excel(csv_path, **excel_args)
    else:
        raise ValueError(f"Not supported format: {csv_path.suffix}")

    df.columns = [col.strip() for col in df.columns]
    return df


def read_internal_pandas(file_path: Path, sep: str = ",", sample_n: int = 50) -> pd.DataFrame:
    """
    Internal CSV reader that automatically supports mixed cells:
      - array columns stored as stringified lists -> np.ndarray(float)
      - scalar numeric columns -> float
      - date/text/id columns -> unchanged
    """
    if not file_path.exists():
        raise FileNotFoundError(f"Internal data not found: {file_path}")

    if file_path.suffix.lower() in (".pkl", ".pickle"):
        return read_pickle(file_path)

    df = pd.read_csv(file_path, low_memory=False, sep=sep)

    if df.empty:
        raise ValueError("Internal dataset is empty; cannot proceed.")

    for col in df.columns:
        kind = _detect_column_kind(df[col], sample_n=sample_n)

        if kind in ("array", "scalar_numeric"):
            # key: apply coercion only where it makes sense
            df[col] = df[col].map(_coerce_csv_cell)
        else:
            # leave as-is (dates, ids, text, etc.)
            pass

    return df



# ----------------------------
# Utilities
# ----------------------------

def normalize_column_name(column_name: str) -> str:
    normalized_column_name = column_name.strip().replace(" ", "_").replace(":", "").lower()
    return "_".join(
        [sub if sub == "male" or sub == "heat" else sub[:3] for sub in normalized_column_name.split("_")]
    )


def get_parameter_folder(folder_input: str, selected_parameter: str) -> Path:
    for root, dirs, _ in os.walk(folder_input):
        for dir_name in dirs:
            if dir_name == selected_parameter:
                return Path(root) / dir_name
    raise FileNotFoundError(f"{selected_parameter} not found in folder {folder_input}")


def concat_parameter_files(parameter_input_folder: Path) -> pd.DataFrame:
    file_list = [
        file for ext in ("*.pkl", "*.pickle")
        for file in parameter_input_folder.glob(ext)
    ]
    if len(file_list) == 0:
        raise ValueError(f"No files found in folder: {parameter_input_folder}")

    merged_df = None
    for file_path in file_list:
        df = read_pickle(file_path)
        if merged_df is None:
            merged_df = df
        else:
            merged_df = pd.concat([merged_df, df], ignore_index=True)

    if merged_df is None:
        raise ValueError("No data files to concatenate...")
    return merged_df


def str2bool(v):
    if isinstance(v, bool):
        return v
    if v.lower() in ("yes", "true", "t", "1", "y"):
        return True
    if v.lower() in ("no", "false", "f", "0", "n"):
        return False
    raise argparse.ArgumentTypeError("Boolean value expected.")
