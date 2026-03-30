import argparse
from pathlib import Path
import pandas as pd

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df

from .column_utils import (
    ECONOMICAL_MAPPING, TOTAL_POPULATION_CENSUS_COLUMN, 
    TOTAL_WORKING_POPULATION_ECONOMICAL_COLUMN
)
from ..merge_all_data import merge_tables_by_time_period_and_location

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--census_data_file", type=str, required=True, help="Path to the census dataframe file.")
    parser.add_argument("--economical_data_file", type=str, required=True, help="Path to the economical dataframe file.")
    #parser.add_argument("--private_insurance_data_file", type=str, required=True, help="Path to the private insurance dataframe file.")
    #parser.add_argument("--public_insurance_data_file", type=str, required=True, help="Path to the public insurance dataframe file.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the merged dataframe.")
    return parser.parse_args()

### USA dataset economical percentages is based on working population, so it is converted to based on total population ###
def set_economical_by_total_population(merged_df: pd.DataFrame) -> pd.DataFrame:
    merged_df[list(ECONOMICAL_MAPPING.keys())] = \
        (merged_df[list(ECONOMICAL_MAPPING.keys())]
            .mul(merged_df[TOTAL_WORKING_POPULATION_ECONOMICAL_COLUMN], axis=0)
            .div(merged_df[TOTAL_POPULATION_CENSUS_COLUMN], axis=0)
        )
    return merged_df

def main():
    args = parse_args()

    print("Reading demographic tables...", flush=True)

    census_df = read_internal_pandas(Path(args.census_data_file))
    print(f"Census Data: {args.census_data_file}", flush=True)
    print(census_df.head(), flush=True)

    economical_df = read_internal_pandas(Path(args.economical_data_file))
    print(f"Economical Data: {args.economical_data_file}", flush=True)
    print(economical_df.head(), flush=True)

    #private_insurance_df = read_internal_pandas(Path(args.private_insurance_data_file))
    #print(f"Private Insurance Data: {args.private_insurance_data_file}", flush=True)
    #print(private_insurance_df.head(), flush=True)
#
    #public_insurance_df = read_internal_pandas(Path(args.public_insurance_data_file))
    #print(f"Public Insurance Data: {args.public_insurance_data_file}", flush=True)
    #print(public_insurance_df.head(), flush=True)

    print(f"Merging demographic tables into {args.output_file}...", flush=True)
    # Merge dataframes on common columns
    merged_df = merge_tables_by_time_period_and_location(census_df, economical_df)
    #merged_df = merge_tables_by_time_period_and_location(merged_df, private_insurance_df)
    #merged_df = merge_tables_by_time_period_and_location(merged_df, public_insurance_df)
    
    
    if merged_df.empty:
        raise ValueError("Merged demographic dataframe is empty after merging all tables.")
    
    merged_df = set_economical_by_total_population(merged_df)

    print(f"Finished merging tables. Writing to output file...", flush=True)

    # Save merged dataframe
    write_pandas_df(merged_df, Path(args.output_file))

if __name__ == "__main__":
    main()
