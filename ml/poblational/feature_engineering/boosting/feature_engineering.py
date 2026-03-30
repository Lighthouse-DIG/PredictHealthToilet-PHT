"""
Feature Engineering module that prepares data to train, val or test Hurdle-GML-Boosting model to predict number os HRI's.
"""
import argparse
from pathlib import Path
import pandas as pd

from data_engineering import prepare_model_data
from filter_data import filter_data_by_month


def parse_args():
    parser = argparse.ArgumentParser("train")

    parser.add_argument("--train_data", type=str, required=True)
    parser.add_argument("--test_data", type=str, required=True)
    # Filte months
    parser.add_argument("--start_month", type=int, default=6)
    parser.add_argument("--end_month", type=int, default=9)

    parser.add_argument("--usa_train_data", type=str, required=True, help="Path to save the usa csv.")
    parser.add_argument("--cat_test_data", type=str, required=True, help="Path to save thecat_test_data cat csv.")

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

    
    csv_train_path = resolve_training_file(args.train_data)
    csv_test_path = resolve_training_file(args.test_data)

    df_train = load_dataset(csv_train_path)
    df_test = load_dataset(csv_test_path)
    
    df_train = prepare_model_data(df_train)
    df_train = filter_data_by_month(df_train, args.start_month, args.end_month)
    df_test = prepare_model_data(df_test)
    df_test = filter_data_by_month(df_test, args.start_month, args.end_month)

    persist_dataframe(df_train, args.usa_train_data)
    persist_dataframe(df_test, args.cat_test_data)

if __name__ == "__main__":
    main()