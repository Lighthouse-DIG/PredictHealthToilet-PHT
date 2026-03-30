import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Tuple
import numpy as np
import ast
import pandas as pd

from storage.reader import parse_json_bytes
from storage.writer import write_pandas_df
from column_utils import (
    URINE_ID, USER_ID, OCCURRED_AT_TIMESTAMP,
    URINE_FOLDER, FILENAME_COLUMN
)

F_COLUMNS = [f"f{i}" for i in range(8)]

def to_1d_float_array(x) -> np.ndarray:
    if x is None:
        return np.array([], dtype=float)
    if isinstance(x, float) and np.isnan(x):
        return np.array([], dtype=float)

    if isinstance(x, str):
        s = x.strip()
        if s == "":
            return np.array([], dtype=float)
        x = ast.literal_eval(s)

    return np.asarray(x, dtype=float).ravel()

def to_datetime(timestamp: str | int) -> str:
    try:
        if isinstance(timestamp, str):
            casted_timestamp = int(timestamp)
        else:
            casted_timestamp = timestamp
        dt = datetime.fromtimestamp(casted_timestamp, tz=timezone.utc)
    except ValueError as e:
        print(f"Invalid timestamp string: {timestamp}. Error: {e}")
        dt = datetime.now(tz=timezone.utc)
    
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


REQUIRED_FEATURE_COLUMNS = [
    "f0",
    "f1",
    "f2",
    "f3",
    "f4",
    "f5",
    "f6",
    "f7",
    "conductivity",
    "condvalue",  # model artifacts expect this spelling (no underscore)
]
ID_COLUMNS = ["measure_id", "user_id", "analysis_date"]
MEASURE_ID_CANDIDATES = {"measure_id", "measureid"}
CONVERTED_ID_COLUMNS = {
    "measure_id": URINE_ID,
    "user_id": USER_ID,
    "analysis_date": OCCURRED_AT_TIMESTAMP,
}

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("read_inference_files")
    parser.add_argument(
        "--input_inference_folder",
        type=str,
        required=True,
        help="Local folder with inference files (json/jsonl/ndjson). Provided by AML as a mounted path.",
    )
    parser.add_argument(
        "--output_inference_data_file",
        type=str,
        required=True,
        help="Path to the output inference data file (csv).",
    )
    parser.add_argument(
        "--output_urine_reference_file",
        type=str,
        required=True,
        help="Path to the output urine reference (patient and urine IDs with origin filename) file (csv).",
    )
    return parser.parse_args()


def _ensure_columns(df: pd.DataFrame) -> pd.DataFrame:
    # Normalize conductivity feature naming from possible 'cond_value' to 'condvalue'
    if "cond_value" in df.columns and "condvalue" not in df.columns:
        df = df.rename(columns={"cond_value": "condvalue"})

    if not any(col in df.columns for col in MEASURE_ID_CANDIDATES):
        raise ValueError("JSON payload is missing required id column: measure_id or measureID")

    missing_features = [col for col in REQUIRED_FEATURE_COLUMNS if col not in df.columns]
    if missing_features:
        raise ValueError(f"JSON payload is missing required columns: {missing_features}")

    if "measure_id" not in df.columns and "measureid" in df.columns:
        df = df.rename(columns={"measureid": "measure_id"})

    ordered_cols = ID_COLUMNS + REQUIRED_FEATURE_COLUMNS
    return df.loc[:, ordered_cols].copy()


def _enumerate_json_files(folder: Path) -> List[Path]:
    suffixes = {".json", ".jsonl", ".ndjson"}
    return [p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in suffixes]


def _load_from_folder(input_inference_folder: str) -> Tuple[pd.DataFrame, List[str]]:
    input_inference_folder_path = Path(input_inference_folder)
    urine_folder_path = input_inference_folder_path / URINE_FOLDER

    if not input_inference_folder_path.exists():
        raise FileNotFoundError(f"inference_folder not found: {input_inference_folder_path}")
    if not input_inference_folder_path.is_dir():
        raise ValueError(f"inference_folder must be a directory: {input_inference_folder_path}")

    paths = _enumerate_json_files(urine_folder_path)
    if not paths:
        raise ValueError(f"No JSON files found under folder '{input_inference_folder_path}'.")

    frames = []
    rel_paths: List[str] = []
    for p in paths:
        rel = p.relative_to(urine_folder_path).as_posix()   # File name with subfolders, using '/' as separator
        rel_paths.append(rel)
        frames.append(parse_json_bytes(p.read_bytes(), rel))

    df = pd.concat(frames, ignore_index=True)
    return df, rel_paths


def _strip_cols(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [str(c).strip().strip('"').lower() for c in df.columns]
    return df


def main() -> None:
    args = parse_args()
    input_inference_folder = args.input_inference_folder.strip()
    output_inference_data_file = args.output_inference_data_file.strip()
    output_urine_reference_file = args.output_urine_reference_file.strip()

    raw_df, rel_paths = _load_from_folder(input_inference_folder=input_inference_folder)
    df = _strip_cols(raw_df)
    ordered_df = _ensure_columns(df)
    for col in F_COLUMNS:
        ordered_df[col] = ordered_df[col].apply(to_1d_float_array)

    for id_column in ID_COLUMNS:
        if id_column not in ordered_df.columns:
            raise ValueError(
                f"ID column '{id_column}' missing from JSON payload. Available columns: {list(ordered_df.columns)}"
            )

    id_df = ordered_df[ID_COLUMNS].astype(str)
    features = ordered_df.drop(columns=ID_COLUMNS)

    # CHANGE ID COLUMNS NAMES TO MATCH API EXPECTATIONS
    id_df = id_df.rename(columns=CONVERTED_ID_COLUMNS)
    id_df[OCCURRED_AT_TIMESTAMP] = id_df[OCCURRED_AT_TIMESTAMP].apply(lambda x: to_datetime(x))  # Convert timestamp to ISO format
    id_df[FILENAME_COLUMN] = rel_paths  # Add filename column to keep track of source file for each record

    if features.empty:
        raise ValueError("No feature columns remain after dropping the id column.")

    write_pandas_df(features, Path(output_inference_data_file))
    write_pandas_df(id_df, Path(output_urine_reference_file))

    print(f"Successfully processed {len(df)} records from {len(rel_paths)} files")


if __name__ == "__main__":
    main()
