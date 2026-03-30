import argparse
from pathlib import Path
import pandas as pd

from storage.writer import write_pandas_df
from storage.reader import concat_parameter_files, normalize_column_name, get_parameter_folder
from .column_utils import rename_columns_to_global
from .column_utils import (
    GENERAL_COLUMNS, COUNTY_COLUMNS, VALUE_RAW_COLUMN,
    HRI_PARAMETER, STATE_BASED_DATA_PREFIX,
    COMBINED_METRIC_COLUMN, AGGREGATED_COLUMN
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_folder", type=str, required=True, help="Path to the data folder.")
    parser.add_argument("--parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze (subfolder of HRI data).")
    parser.add_argument("--metric_columns", type=str, nargs="+", required=True, help="Columns which contain categorical information of what values represent.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the pivoted dataframe.")
    return parser.parse_args()


def clean_bad_formatted_columns(df: pd.DataFrame) -> pd.DataFrame:
    # Split column with metrics, that contain quotes in their names separating each metric
    for col in df.columns:
        if '\"' in col:
            new_cols = [c for c in col.split('\"')]
            df[new_cols] = df[col].str.split('\"', expand=True)
            df.drop(columns=[col], inplace=True)

    return df

def pivot_metric_columns(df: pd.DataFrame, parameter_to_analyze: str, metric_columns: list[str]) -> pd.DataFrame:
    for col in metric_columns:
        if col not in df.columns:
            raise ValueError(f"Column {col} not found in data for parameter {parameter_to_analyze}")

    df[COMBINED_METRIC_COLUMN] = df[metric_columns][metric_columns].astype(str).agg('_'.join, axis=1)

    geotemporal_position = GENERAL_COLUMNS.copy()
    if COUNTY_COLUMNS[0] in df.columns:
        geotemporal_position += COUNTY_COLUMNS
    
    # Create pivot table with values of each metric as separate columns
    pivot_df = pd.pivot_table(
        data=df, values=[VALUE_RAW_COLUMN], 
        index=geotemporal_position, columns=[COMBINED_METRIC_COLUMN], 
        aggfunc='first', fill_value=0
    )
    pivot_df.columns = pivot_df.columns.droplevel(0)  # Drop the 'Value' level
    pivot_df = add_total_column(pivot_df, geotemporal_position)

    for col in pivot_df.columns:
        normalized_col_name = normalize_column_name(f"{parameter_to_analyze}_{col}")
        if parameter_to_analyze == HRI_PARAMETER:
            pivot_df.rename(columns={col: f"{STATE_BASED_DATA_PREFIX}{normalized_col_name}"}, inplace=True)
        else:
            pivot_df.rename(columns={col: normalized_col_name}, inplace=True)
    
    pivot_df.reset_index(inplace=True)

    return pivot_df

def add_total_column(df: pd.DataFrame, geotemporal_position: list[str]) -> pd.DataFrame:
    # Add total column summing all metric columns
    metric_columns = [col for col in df.columns if col not in geotemporal_position]
    df[AGGREGATED_COLUMN] = df[metric_columns].sum(axis=1)
    return df

def main():
    args = parse_args()
    parameter_to_analyze = args.parameter_to_analyze
    parameter_input_folder = get_parameter_folder(args.input_folder, parameter_to_analyze)

    df = concat_parameter_files(parameter_input_folder)
    df = clean_bad_formatted_columns(df)
    pivot_df = pivot_metric_columns(df, parameter_to_analyze, args.metric_columns)
    pivot_df = rename_columns_to_global(pivot_df)

    print(f"{parameter_to_analyze}: Generated pivoted dataframe with shape {pivot_df.shape}. Showing top 5 rows:")
    print(f"{pivot_df.head(5)}")

    write_pandas_df(pivot_df, Path(args.output_file))
    

if __name__ == "__main__":
    main()