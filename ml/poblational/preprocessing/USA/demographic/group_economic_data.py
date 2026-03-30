import argparse
from pathlib import Path
import pandas as pd

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df
from .column_utils import ECONOMICAL_MAPPING

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--economical_data_file", type=str, required=True, help="Path to the economical dataframe file.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the economical dataframe with grouped sectors.")
    return parser.parse_args()


def compute_grouped_economical_column(economical_df: pd.DataFrame, raw_column_list: list[str]):
    return economical_df[raw_column_list].sum(axis=1, numeric_only=True)


def main():
    args = parse_args()

    print("Reading demographic tables...", flush=True)

    economical_df = read_internal_pandas(Path(args.economical_data_file))
    print(f"Economical Data: {args.economical_data_file}", flush=True)
    print(economical_df.head(), flush=True)
    
    if economical_df.empty:
        raise ValueError("Input economical dataframe is empty.")
    
    for group_col in ECONOMICAL_MAPPING:
        economical_df[group_col] = compute_grouped_economical_column(economical_df, ECONOMICAL_MAPPING[group_col])

    print(f"Finished merging tables. Writing to output file...", flush=True)
    # Save merged dataframe
    write_pandas_df(economical_df, Path(args.output_file))

if __name__ == "__main__":
    main()
