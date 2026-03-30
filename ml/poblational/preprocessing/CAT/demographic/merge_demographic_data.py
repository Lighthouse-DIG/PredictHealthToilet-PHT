import argparse
from pathlib import Path
import pandas as pd

from storage.writer import write_pandas_df
from storage.reader import read_internal_pandas

from CAT.merge_all_data import merge_tables_by_time_period_and_location

from .column_utils import (
    WORK_AGE_RANGES_COLUMNS,
    GLOBAL_MANDATORY_ECONOMIC_COLUMNS
)

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--cat_census_table", type=str, required=True, help="Path to the cat_census file.")
    parser.add_argument("--cat_economic_table", type=str, required=True, help="Path to the cat_economic file.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the merged dataframe.")
    return parser.parse_args()


def economic_to_percentage(merged_df: pd.DataFrame) -> pd.DataFrame:

    for activity_col in GLOBAL_MANDATORY_ECONOMIC_COLUMNS:
        merged_df[activity_col] = (merged_df[activity_col] / merged_df[WORK_AGE_RANGES_COLUMNS].sum(axis=1)) * 100

    return merged_df


def main():
    args = parse_args()

    print("Reading demographic tables...", flush=True)

    census_df = read_internal_pandas(Path(args.cat_census_table), sep=",")
    print(f"Census Data: {args.cat_census_table}", flush=True)
    print(census_df.head(), flush=True)

    economic_df = read_internal_pandas(Path(args.cat_economic_table), sep=",")
    print(f"Economic Data: {args.cat_economic_table}", flush=True)
    print(economic_df.head(), flush=True)

    print(f"Merging demographic tables into {args.output_file}...", flush=True)
    # Merge dataframes on common columns
    merged_df = merge_tables_by_time_period_and_location(census_df, economic_df)
    
    if merged_df.empty:
        raise ValueError("Merged demographic dataframe is empty after merging all tables.")
    print(f"Finished merging tables.", flush=True)

    print(f"Converting economic data to percentage...")
    merged_df = economic_to_percentage(merged_df)
    print(f"Data converted successfully.", flush=True)

    print(f"Writing to output file...", flush=True)
    # Save merged dataframe
    write_pandas_df(merged_df, Path(args.output_file))
    print(f"File saved.", flush=True)

if __name__ == "__main__":
    main()