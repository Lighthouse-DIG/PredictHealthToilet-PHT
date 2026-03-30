"""
Feature Engineering module that prepares data to train, val or test Hurdle-GML-Boosting model to predict number os HRI's.
"""
import argparse
from pathlib import Path
import pandas as pd

from data_engineering import prepare_model_data
from filter_data import filter_data_by_month, get_last_week_for_inference


def parse_args():
    parser = argparse.ArgumentParser("train")

    parser.add_argument("--processed_inference_full_data", type=str, required=True)
    # Filte months
    parser.add_argument("--start_month", type=int, default=6)
    parser.add_argument("--end_month", type=int, default=9)
    parser.add_argument("--output_file", type=str, required=True, help="Path to save the usa csv.")

    return parser.parse_args()


def resolve_training_file(training_path: str) -> Path:
    """Return a csv file even if a directory is provided."""
    path = Path(training_path)
    if path.is_dir():
        csv_files = sorted(path.rglob("*.csv"))
        if not csv_files:
            raise FileNotFoundError(f"No csv files found under {path}")
        print(f"Training directory provided. Using first csv: {csv_files[0]}")
        return csv_files[0]
    if not path.exists():
        raise FileNotFoundError(f"Training data not found at {path}")
    return path

def load_dataset(csv_path: Path) -> pd.DataFrame:
    return pd.read_csv(csv_path, quotechar='"', skipinitialspace=True)


def persist_dataframe(df: pd.DataFrame, output_path: Path | str) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Wrote normalized dataset with shape {df.shape} to {output_path}")


def main():
    args = parse_args()

    
    csv_inference_path = resolve_training_file(args.processed_inference_full_data)

    df_inference = load_dataset(csv_inference_path)
    
    df_inference = prepare_model_data(df_inference)
    df_inference = filter_data_by_month(df_inference, args.start_month, args.end_month)
    df_inference = get_last_week_for_inference(df_inference)

    persist_dataframe(df_inference, args.output_file)


if __name__ == "__main__":
    main()