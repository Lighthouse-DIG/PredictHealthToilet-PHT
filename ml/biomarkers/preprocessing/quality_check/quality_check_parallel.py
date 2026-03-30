from typing import List
from pathlib import Path
import argparse
import mlflow
import pandas as pd

from quality_check.quality_check import run_quality_check, write_report, log_metrics_to_mlflow

parser = argparse.ArgumentParser()
parser.add_argument("--input_dir", type=str, required=True, help="Path to the raw data directory.")
parser.add_argument(
    "--output_dir",
    type=str,
    required=True,
    help="Folder containing the data quality reports of each dataset.",
)

args, _ = parser.parse_known_args()

output_dir = Path(args.output_dir)
output_dir.mkdir(parents=True, exist_ok=True)
input_dir = Path(args.input_dir)

if mlflow.active_run() is None:
    mlflow.start_run(run_name="data-quality-batch")

# Optional: set up logging, models, etc.
#def init():
    #print("Parallel data quality job init")


def run(mini_batch: List[str]) -> pd.DataFrame:
    """
    mini_batch is a list of file paths (CSV files) in this task.
    We set mini_batch_size = 1, so it's usually len(mini_batch) == 1,
    but the signature supports many.
    """
    results = []

    for csv_path in mini_batch:
        csv_path = Path(csv_path)
        raw_data_filename = csv_path.stem

        # Example: generate a dummy report file per CSV
        report_output_path = output_dir / csv_path.relative_to(input_dir)

        print(f"Running quality check for {csv_path}")

        # Call your existing logic here
        dataset_stats, column_profiles = run_quality_check(csv_path)
        report_file_path = write_report(raw_data_filename, report_output_path, dataset_stats, column_profiles)
        log_metrics_to_mlflow(raw_data_filename, dataset_stats, column_profiles, report_file_path)

        results.append({"file": str(csv_path), "report": str(report_file_path)})

    # Returning a DataFrame is optional but useful for aggregation
    return pd.DataFrame(results)
