import sys
sys.path.append("..") # Adds higher directory to python modules path.

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict

import mlflow
import numpy as np
import pandas as pd
from pandas.api.types import is_bool_dtype, is_numeric_dtype

from storage.reader import read_pandas


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("data_quality_check")
    parser.add_argument("--raw_data_path", type=str, required=True, help="Path to the raw data path (folder or CSV).")
    parser.add_argument("--skip_rows", type=int, nargs='*', help="Number of rows to skip at the start of the CSV file.")
    parser.add_argument(
        "--data_quality_report_folder",
        type=str,
        required=True,
        help="Folder containing the data quality reports of each dataset.",
    )
    return parser.parse_args()


def load_raw_data(csv_path: Path, skip_rows: list[int] | None) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"Raw data not found: {csv_path}")
    
    # Check for special case where skip_rows is [-1], meaning no rows to skip
    if skip_rows is not None and len(skip_rows) == 1 and skip_rows[0] == -1:
        skip_rows = None  # No rows to skip
    
    df = read_pandas(csv_path, skip_rows)

    if df.empty:
        raise ValueError("Raw dataset is empty; cannot run data quality checks.")
    return df


def pct(numerator: float, denominator: float) -> float:
    return float(numerator) / float(denominator) * 100 if denominator else 0.0


def sanitize_mlflow_key(key: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]", "_", key)


def profile_column(series: pd.Series, total_rows: int) -> Dict[str, Any]:
    non_null_series = series.dropna()
    missing_count = total_rows - len(non_null_series)
    missing_pct = pct(missing_count, total_rows)
    unique_count = int(non_null_series.nunique(dropna=False))
    unique_pct = pct(unique_count, total_rows)
    is_numeric = is_numeric_dtype(series) and not is_bool_dtype(series)

    profile: Dict[str, Any] = {
        "dtype": str(series.dtype),
        "non_null_count": int(len(non_null_series)),
        "missing_count": int(missing_count),
        "missing_%": missing_pct,
        "completeness_%": 100 - missing_pct,
        "unique_count": unique_count,
        "unique_%": unique_pct,
        "is_numeric": is_numeric,
    }

    if is_numeric and len(non_null_series) > 0:
        numeric = pd.to_numeric(non_null_series, errors="coerce").dropna()
        if len(numeric) == 0:
            profile.update(
                {
                    "mean": None,
                    "std": None,
                    "min": None,
                    "max": None,
                    "median": None,
                    "zero_count": 0,
                    "zero_%": 0.0,
                    "outlier_count_iqr": 0,
                    "outlier_%_iqr": 0.0,
                }
            )
        else:
            zero_count = int((numeric == 0).sum())
            desc = numeric.describe()
            q1, q3 = numeric.quantile(0.25), numeric.quantile(0.75)
            iqr = q3 - q1
            lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
            outlier_mask = (numeric < lower) | (numeric > upper)
            outlier_count = int(outlier_mask.sum())

            profile.update(
                {
                    "mean": float(desc["mean"]),
                    "std": float(desc["std"]) if not np.isnan(desc["std"]) else None,
                    "min": float(desc["min"]),
                    "max": float(desc["max"]),
                    "median": float(desc["50%"]),
                    "zero_count": zero_count,
                    "zero_%": pct(zero_count, total_rows),
                    "outlier_count_iqr": outlier_count,
                    "outlier_%_iqr": pct(outlier_count, len(numeric)),
                }
            )
    else:
        top_value = non_null_series.mode().iloc[0] if not non_null_series.empty else None
        top_freq = int((non_null_series == top_value).sum()) if top_value is not None else 0
        profile.update(
            {
                "most_frequent": str(top_value) if top_value is not None else None,
                "most_frequent_%": pct(top_freq, len(non_null_series)) if len(non_null_series) else 0.0,
            }
        )

    return profile


def build_column_profiles(df: pd.DataFrame) -> Dict[str, Dict[str, Any]]:
    total_rows = len(df)
    return {col: profile_column(df[col], total_rows) for col in df.columns}


def summarize_dataset(df: pd.DataFrame, column_profiles: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    total_rows, total_cols = df.shape
    duplicate_rows = int(df.duplicated().sum())
    overall_completeness_pct = 100 - pct(df.isna().values.sum(), total_rows * total_cols)
    row_completeness = 100 - df.isna().mean(axis=1) * 100

    numeric_cols = [col for col, stats in column_profiles.items() if stats.get("is_numeric")]
    avg_outlier_pct = (
        float(np.mean([column_profiles[c].get("outlier_%_iqr", 0.0) for c in numeric_cols]))
        if numeric_cols
        else 0.0
    )

    fully_missing = [col for col, stats in column_profiles.items() if stats["missing_count"] == total_rows]
    high_missing = [col for col, stats in column_profiles.items() if stats["missing_%"] >= 30]
    constant_columns = [col for col, stats in column_profiles.items() if stats["unique_count"] == 1]

    return {
        "rows": total_rows,
        "columns": total_cols,
        "duplicate_rows": duplicate_rows,
        "duplicate_row_%": pct(duplicate_rows, total_rows),
        "overall_completeness_%": overall_completeness_pct,
        "avg_column_completeness_%": float(
            np.mean([stats["completeness_%"] for stats in column_profiles.values()])
        ),
        "row_completeness_min_%": float(row_completeness.min()),
        "row_completeness_median_%": float(row_completeness.median()),
        "numeric_columns": len(numeric_cols),
        "categorical_columns": total_cols - len(numeric_cols),
        "avg_outlier_%_iqr": avg_outlier_pct,
        "fully_missing_columns": fully_missing,
        "high_missing_columns_over_30%": high_missing,
        "constant_columns": constant_columns,
    }

def write_report(
    data_filename: str, output_dir: Path, dataset_stats: Dict[str, Any], 
    column_profiles: Dict[str, Dict[str, Any]]
) -> Path:
    report_filename = f"data_quality_report_{data_filename}.json"
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / report_filename
    report = {"dataset": dataset_stats, "columns": column_profiles}
    report_path.write_text(json.dumps(report, indent=2, default=str))
    print(f"Data quality report saved to {report_path}")
    return report_path


def log_metrics_to_mlflow(
    data_filename: str, dataset_stats: Dict[str, Any], 
    column_profiles: Dict[str, Dict[str, Any]], report_path: Path
) -> None:
    experiment_name = f"data-quality-check-{data_filename}"
    active_run = mlflow.active_run()
    run_context = (
        mlflow.start_run(run_name=experiment_name)
        if active_run is None
        else mlflow.start_run(run_name=experiment_name, nested=True)
    )

    with run_context as run:
        for name in [
            "rows",
            "columns",
            "duplicate_rows",
            "duplicate_row_%",
            "overall_completeness_%",
            "avg_column_completeness_%",
            "row_completeness_min_%",
            "row_completeness_median_%",
            "numeric_columns",
            "categorical_columns",
            "avg_outlier_%_iqr",
        ]:
            value = dataset_stats.get(name)
            if value is not None:
                mlflow.log_metric(name, float(value))

        mlflow.log_param("fully_missing_columns", ",".join(dataset_stats.get("fully_missing_columns", [])))
        mlflow.log_param("high_missing_columns_over_30%", ",".join(dataset_stats.get("high_missing_columns_over_30%", [])))
        mlflow.log_param("constant_columns", ",".join(dataset_stats.get("constant_columns", [])))

        for col, stats in column_profiles.items():
            col_prefix = sanitize_mlflow_key(col)
            for metric_name in [
                "missing_%",
                "completeness_%",
                "unique_%",
                "zero_%",
                "outlier_%_iqr",
            ]:
                value = stats.get(metric_name)
                if value is not None:
                    mlflow.log_metric(f"{col_prefix}.{metric_name}", float(value))

        mlflow.log_artifact(str(report_path))
        print(f"Logged data quality metrics to MLflow run {run.info.run_id}")


def run_quality_check(
    raw_data_path: Path, skip_rows: list[int] | None = None
) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    
    raw_df = load_raw_data(raw_data_path, skip_rows)
    column_profiles = build_column_profiles(raw_df)
    dataset_stats = summarize_dataset(raw_df, column_profiles)

    return dataset_stats, column_profiles

def main():
    args = parse_args()
    raw_data_path = Path(args.raw_data_path)
    report_output_dir = Path(args.data_quality_report_folder)
    raw_data_filename = raw_data_path.stem
    
    dataset_stats, column_profiles = run_quality_check(raw_data_path, args.skip_rows)
    report_path = write_report(raw_data_filename, report_output_dir, dataset_stats, column_profiles)
    log_metrics_to_mlflow(raw_data_filename, dataset_stats, column_profiles, report_path)

if __name__ == "__main__":
    main()
