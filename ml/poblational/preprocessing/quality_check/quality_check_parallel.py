from pathlib import Path
import argparse
import mlflow
import pandas as pd

from storage.reader import str2bool
from quality_check.quality_check import run_quality_check, write_report, log_metrics_to_mlflow

parser = argparse.ArgumentParser()
parser.add_argument("--input_dir", type=str, required=True, help="Path to the raw data directory.")
parser.add_argument("--skip_rows", type=int, nargs='*', help="Number of rows to skip at the start of the CSV file.")
parser.add_argument("--activate_data_quality", type=str2bool, help="Flag to activate data quality.")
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


def _process_files(csv_files: list[Path]) -> pd.DataFrame:
    results = []
    if not args.activate_data_quality:
        print("Data quality check skipped (activate_data_quality=false)")
        skipped_file = output_dir / "SKIPPED.txt"
        skipped_file.write_text("skipped\n", encoding="utf-8")
        return pd.DataFrame([{"file": "", "report": str(skipped_file)}])

    for csv_path in csv_files:
        raw_data_filename = csv_path.stem

        report_output_path = output_dir / csv_path.relative_to(input_dir)

        print(f"Running quality check for {csv_path}")

        # Call your existing logic here
        dataset_stats, column_profiles = run_quality_check(csv_path, args.skip_rows)
        report_file_path = write_report(raw_data_filename, report_output_path, dataset_stats, column_profiles)
        log_metrics_to_mlflow(raw_data_filename, dataset_stats, column_profiles, report_file_path)

        results.append({"file": str(csv_path), "report": str(report_file_path)})

    return pd.DataFrame(results)


def run(mini_batch: list[str]) -> pd.DataFrame:
    """Compatibility entrypoint for AzureML parallel run_function."""
    csv_files = [Path(path) for path in mini_batch]
    return _process_files(csv_files)


def main() -> None:
    csv_files = sorted(input_dir.rglob("*.csv"))
    if not csv_files:
        print(f"No CSV files found under {input_dir}")
        skipped_file = output_dir / "NO_INPUT_FILES.txt"
        skipped_file.write_text("no csv files\n", encoding="utf-8")
        return
    _process_files(csv_files)


if __name__ == "__main__":
    main()
