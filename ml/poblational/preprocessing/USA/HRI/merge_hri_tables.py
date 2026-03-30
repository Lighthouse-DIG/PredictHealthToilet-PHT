import argparse
from pathlib import Path
import pandas as pd

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df
from USA.merge_all_data import merge_tables_by_time_period_and_location
from .column_utils import ID_COLUMNS_GLOBAL_MAPPING

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--age_adjusted_hri_table", type=str, required=True, help="Path to the age adjusted dataframe file.")
    parser.add_argument("--total_hri_table", type=str, required=True, help="Path to the total HRI dataframe file.")
    parser.add_argument("--heat_waves_table", type=str, required=True, help="Path to the heat waves dataframe file.")
    parser.add_argument("--max_temp_heat_days_table", type=str, required=True, help="Path to the maximum temperature heat days dataframe file.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the merged dataframe.")
    return parser.parse_args()

def main():
    args = parse_args()

    age_adjusted_hri_df = read_internal_pandas(Path(args.age_adjusted_hri_table))
    print(f"Age Adjusted HRI: {args.age_adjusted_hri_table}")
    print(age_adjusted_hri_df.head())

    total_hri_df = read_internal_pandas(Path(args.total_hri_table))
    print(f"Total HRI: {args.total_hri_table}")
    print(total_hri_df.head())

    heat_waves_df = read_internal_pandas(Path(args.heat_waves_table))
    print(f"Heat Waves: {args.heat_waves_table}")
    print(heat_waves_df.head())

    max_temp_heat_days_df = read_internal_pandas(Path(args.max_temp_heat_days_table))
    print(f"Max Temp Heat Days: {args.max_temp_heat_days_table}")
    print(max_temp_heat_days_df.head())

    # Merge dataframes on common columns
    print(f"Merging HRI tables into {args.output_file}...")
    merged_df = merge_tables_by_time_period_and_location(age_adjusted_hri_df, total_hri_df)
    merged_df = merge_tables_by_time_period_and_location(merged_df, heat_waves_df)
    merged_df = merge_tables_by_time_period_and_location(merged_df, max_temp_heat_days_df)

    if merged_df.empty:
        raise ValueError("Merged HRI dataframe is empty after merging all tables.")

    # Save merged dataframe
    write_pandas_df(merged_df, Path(args.output_file))

if __name__ == "__main__":
    main()