import json
import argparse
from pathlib import Path
import pandas as pd

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df
from .column_utils import reorder_columns, GLOBAL_ID_TYPES


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("filter_table")

    parser.add_argument("--data_file", type=str, required=True, help="Path to dataframe file.")
    parser.add_argument("--region", type=str, required=True, help="Region to use for searching glosaries.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the final merged dataframe.")
    return parser.parse_args()

def read_glosary_columns(region: str) -> dict[str, dict[str, str]]:
    glosary_path = Path(f"glosary/{region}")
    if not glosary_path.exists():
        raise ValueError(f"Glosary of region {region} does not exist.")
    
    file_list = list(glosary_path.glob('*.json'))
    if len(file_list) == 0:
        raise ValueError(f"No glosaries found in folder: {glosary_path}")
    
    all_glosaries = {}
    for file_path in file_list:
        with open(file_path, "r") as f:
            cat_glosary = json.load(f)
            all_glosaries = dict(all_glosaries, **cat_glosary)
    
    return all_glosaries

def filter_table(data_df: pd.DataFrame, all_glosaries: dict[str, dict[str, str]]):
    glosary_to_filter = {
        kk: vv
        for _, inner in all_glosaries.items()
        for kk, vv in inner.items()
    }
    
    for global_id in GLOBAL_ID_TYPES:
        glosary_to_filter[global_id] = GLOBAL_ID_TYPES[global_id]

    data_columns = data_df.columns
    columns_that_exist = []
    valid_dtypes = {}

    for col in list(glosary_to_filter.keys()):
        if col in data_columns:
            columns_that_exist.append(col)
            valid_dtypes[col] = glosary_to_filter[col]
        else:
            print(f"Ignoring column {col}: Does not exist in raw data")

    return data_df[columns_that_exist].astype(valid_dtypes)

def main():
    args = parse_args()

    data_df = read_internal_pandas(Path(args.data_file))
    all_glosaries = read_glosary_columns(args.region)

    filtered_df = filter_table(data_df, all_glosaries)

    # Check that filtered table is not empty
    if filtered_df.empty:
        raise ValueError("Filtered dataframe is empty.")
    
    filtered_df = reorder_columns(filtered_df)
    
    # Save merged dataframe
    write_pandas_df(filtered_df, Path(args.output_file))


if __name__ == "__main__":
    main()
