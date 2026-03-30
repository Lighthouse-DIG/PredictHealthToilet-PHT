import re
import argparse
from pathlib import Path
import pandas as pd

from storage.writer import write_pandas_df
from storage.reader import read_pandas, get_parameter_folder, str2bool
from .column_utils import (
    YEAR_COLUMN, STATE_FIPS, COUNTY_FIPS, ID_COLUMNS, 
    COUNTY_NAME_COLUMN, GEOGRAPHIC_ID, MANDATORY_COLUMNS
)

NULL_CODES = ['-', '(X)', 'N', '*****', '']


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_folder", type=str, required=True, help="Path to the data folder.")
    parser.add_argument("--parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze (subfolder of HRI data).")
    parser.add_argument("--perform_prefilter", type=str2bool, default=False, help="Activate column prefiltering to accelerate merging")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the pivoted dataframe.")
    return parser.parse_args()

def filter_columns(df: pd.DataFrame) -> pd.DataFrame:
    estimate_columns = [col for col in df.columns if col[-1] == 'E'] # Represents estimate columns only
    for col in MANDATORY_COLUMNS:
        if col in df.columns:
            estimate_columns.append(col)
    return df[estimate_columns + ID_COLUMNS]

def format_state_and_county_id(df: pd.DataFrame) -> pd.DataFrame:
    if GEOGRAPHIC_ID in df.columns:
        df[COUNTY_FIPS] = df[GEOGRAPHIC_ID].astype(str).str[-5:] # Keep last 5 characters representing county FIPS code
        df[STATE_FIPS] = df[GEOGRAPHIC_ID].astype(str).str[-5:-3] # Keep 2 characters from the county FIPS representing state FIPS code
        df.drop(columns=[GEOGRAPHIC_ID, COUNTY_NAME_COLUMN], inplace=True)
    return df

def concat_parameter_files(
    file_list: list[Path], 
    skip_rows: list[int] | None = None
) -> pd.DataFrame:
    merged_df = None
    for file_path in file_list:
        df = read_pandas(file_path, skip_rows=skip_rows)
        # Demographic file names contain year info. We need to extract year from file name and add it as a column

        match = re.search(r"(?<=Y)\d+(?=\.)", file_path.stem)   # Assuming format 'AC<data-code>Y<year>.<file-code>-Data.csv' 
        if match:                                               # the year appears after the literal Y and before the dot .
            year_str = match.group()
            df[YEAR_COLUMN] = int(year_str)
        else:
            raise ValueError(f"Year not found in file name {file_path.name}. Format must be 'AC<data-code>Y<year>.<file-code>-Data.csv'")    
         
        if merged_df is None:
            merged_df = df
        else:
            merged_df = pd.concat([merged_df, df], ignore_index=True)
    
    if merged_df is None:
        raise ValueError("No data files to concatenate...")
    return merged_df

def clean_nulls_from_table(data: pd.DataFrame, value: str | float = "mean") -> pd.DataFrame:
    filtered_data = data.copy()

    for i, col_name in enumerate(filtered_data.columns):
        if col_name in ID_COLUMNS:
            continue
        series = filtered_data.iloc[:, i]
        if series.dtype != object:
            continue

        series = (
            series.astype(str)
            .str.replace("-", "", regex=False)
            .str.replace(",", ".", regex=False)
            .str.replace("+", "", regex=False)
        )

        if isinstance(value, str):
            if value == "mean":
                num_values = pd.to_numeric(series, errors="coerce")
                replace_value = num_values.mean() if len(num_values) > 0 else None
            else:
                raise ValueError("Function passed as replacement value not found. Options are: ['mean']")
        else:
            replace_value = value

        for null_code in NULL_CODES:
            series = series.replace(null_code, replace_value)

        filtered_data.iloc[:, i] = series.astype(float)

    return filtered_data


def main():
    args = parse_args()
    parameter_to_analyze = args.parameter_to_analyze
    parameter_input_folder = get_parameter_folder(args.input_folder, parameter_to_analyze)
    
    file_list = list(parameter_input_folder.glob('*.csv'))
    if len(file_list) == 0:
        raise ValueError(f"No files found in folder: {parameter_input_folder}")

    df = concat_parameter_files(file_list, skip_rows=[1])
    df = format_state_and_county_id(df)

    if args.perform_prefilter:
        df = filter_columns(df)
    
    df = clean_nulls_from_table(df)

    print(f"{parameter_to_analyze}: Generated filtered dataframe with shape {df.shape}. Showing top 5 rows:")
    print(f"{df.head(5)}")

    write_pandas_df(df, Path(args.output_file))
    

if __name__ == "__main__":
    main()