import argparse
from pathlib import Path
import pandas as pd

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df
from .column_utils import GLOBAL_YEAR, GLOBAL_WEEK, GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS

def merge_tables_by_time_period_and_location(
    table_left: pd.DataFrame, table_right: pd.DataFrame, how: str = "inner"
) -> pd.DataFrame:
    """Merge two tables on any shared geo/temporal keys."""
    left_columns = list(table_left.columns)
    right_columns = list(table_right.columns)
    on_columns = []

    if GLOBAL_WEEK in left_columns and GLOBAL_WEEK in right_columns:
        on_columns.append(GLOBAL_WEEK)
    if GLOBAL_COUNTY_FIPS in left_columns and GLOBAL_COUNTY_FIPS in right_columns:
        on_columns.append(GLOBAL_COUNTY_FIPS)
    if GLOBAL_STATE_FIPS in left_columns and GLOBAL_STATE_FIPS in right_columns:
        on_columns.append(GLOBAL_STATE_FIPS)
    if GLOBAL_YEAR in left_columns and GLOBAL_YEAR in right_columns:
        on_columns.append(GLOBAL_YEAR)

    if not on_columns:
        raise ValueError(
            "No common geo/temporal columns found to merge on; "
            f"left columns={left_columns[:10]}, right columns={right_columns[:10]}"
        )
    print(
        "[merge_all_data] merging on columns "
        f"{on_columns} | left_shape={table_left.shape} right_shape={table_right.shape}"
    )
    
    for col in table_left[on_columns]:
        print(f"------- Column {col}: -------")
        print(f"Left {col}: {table_left[col].unique()}")
        print(f"Right {col}: {table_right[col].unique()}")
    
    merged_df = table_left.merge(
        table_right,
        on=on_columns,
        how=how
    )
    return merged_df


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--left_data_file", type=str, required=True, help="Path to merged HRI information dataframe file.")
    parser.add_argument("--right_data_file", type=str, required=True, help="Path to merged demographic dataframe file.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the final merged dataframe.")
    return parser.parse_args()

def main():
    args = parse_args()

    left_data_df = read_internal_pandas(Path(args.left_data_file), sep=",")
    right_data_df = read_internal_pandas(Path(args.right_data_file), sep=",")

    # Merge dataframes on common columns
    final_merged_df = merge_tables_by_time_period_and_location(left_data_df, right_data_df)

    if final_merged_df.empty:
        raise ValueError("Final merged dataframe is empty after merging HRI and demographic tables.")
    
    # Save merged dataframe
    write_pandas_df(final_merged_df, Path(args.output_file))


if __name__ == "__main__":
    main()