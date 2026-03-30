import argparse
import ast
from pathlib import Path

import numpy as np
import pandas as pd

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df

F_cols = [
    
    "conductivity", "filter_f0", "filter_f1", "filter_f2", "filter_f3",
    "filter_f4", "filter_f5", "filter_f6", "filter_f7"
]

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("absorbance")
    parser.add_argument("--input_color_space_methods_file", type=str, required=True, help="Path to the calibrated urine output file.")
    parser.add_argument("--output_statistic_features_path", type=str, required=True, help="Path to the output statistic features file path.")
    return parser.parse_args()


def parse_array(cell):
    try:
        return ast.literal_eval(cell) if isinstance(cell, str) else cell
    except (ValueError, SyntaxError):
        return np.nan


def compute_statistics(arr):
    if not isinstance(arr, (list, np.ndarray)) or len(arr) == 0:
        return {
            'mean': np.nan, 'std': np.nan, 'max': np.nan, 'min': np.nan,
            'range': np.nan, 'median': np.nan, 'q25': np.nan, 'q75': np.nan,
            'skew': np.nan, 'kurtosis': np.nan, 'rms': np.nan,
            'slope': np.nan, 'entropy': np.nan
        }

    arr = np.asarray(arr, dtype=float)
    s = pd.Series(arr)
    vc = s.value_counts(normalize=True)
    entropy = -np.sum(vc * np.log(vc + 1e-12))

    return {
        'mean': float(np.mean(arr)),
        'std': float(np.std(arr)),
        'max': float(np.max(arr)),
        'min': float(np.min(arr)),
        'range': float(np.ptp(arr)),
        'median': float(np.median(arr)),
        'q25': float(np.percentile(arr, 25)),
        'q75': float(np.percentile(arr, 75)),
        'skew': float(s.skew()) if len(arr) >= 3 else np.nan,
        'kurtosis': float(s.kurtosis()) if len(arr) >= 4 else np.nan,
        'rms': float(np.sqrt(np.mean(np.square(arr)))),
        'slope': float(np.polyfit(np.arange(len(arr)), arr, 1)[0]) if len(arr) > 1 else np.nan,
        'entropy': float(entropy),
    }


def add_statistic_features(df: pd.DataFrame) -> pd.DataFrame:
    existing = [c for c in F_cols if c in df.columns]
    missing = [c for c in F_cols if c not in df.columns]
    if missing:
        print("Aviso: faltan estas columnas en df:", missing)

    new_columns = {}
    for col in existing:
        parsed = df[col].apply(parse_array)
        stats_df = parsed.apply(lambda x: pd.Series(compute_statistics(x)))
        for stat in stats_df.columns:
            new_columns[f"{col}_{stat}"] = stats_df[stat].values

    features_df = pd.DataFrame(new_columns, index=df.index)
    return pd.concat([df, features_df], axis=1)


def main():
    args = parse_args()
    input_path = Path(args.input_color_space_methods_file)
    output_path = Path(args.output_statistic_features_path)

    urine_data = read_internal_pandas(input_path)
    urine_data= add_statistic_features(urine_data)
    write_pandas_df(urine_data, output_path)


if __name__ == "__main__":
    main()
