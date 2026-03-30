import argparse
from pathlib import Path

import pandas as pd

from column_utils import (
                          TOTAL_POPULATION_COLUMN, CENSUS_COLUMNS
                          )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("prepare_inference_data")
    parser.add_argument("--inference_full_data_df", type=str, required=True, help="Path to the raw sample csv.")
    parser.add_argument("--processed_inference_full_data", type=str, required=True, help="Path to save the filtered inference csv.")
    return parser.parse_args()


def load_dataframe(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"Input data not found: {csv_path}")
    df = pd.read_csv(csv_path, quotechar='"', skipinitialspace=True)
    df.columns = [col.strip().strip('"') for col in df.columns]
    
    return df

def persist_dataframe(df: pd.DataFrame, output_path: Path | str) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Wrote normalized dataset with shape {df.shape} to {output_path}")


def calculate_population_percentage(df: pd.DataFrame) -> pd.DataFrame:
    df_percentage = df.copy()

    for column in CENSUS_COLUMNS:
        df_percentage[column] = (df_percentage[column] / df[TOTAL_POPULATION_COLUMN]) * 100

    return df_percentage


def main() -> None:
    args = parse_args()
    inference_source_path = Path(args.inference_full_data_df)
    inference_raw_df = load_dataframe(inference_source_path)
    inference_raw_df_filtered = calculate_population_percentage(inference_raw_df)


    persist_dataframe(inference_raw_df_filtered, args.processed_inference_full_data)


if __name__ == "__main__":
    main()
