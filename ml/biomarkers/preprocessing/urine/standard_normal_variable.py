import argparse
import ast
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from typing import List, Dict, Union

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df


cols_to_scale = [f'p25_p50_mean_f{i}' for i in range(8)]

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("standard_normal_variable")
    #parser.add_argument("--input_water_data_file", type=str, required=True, help="Path to the raw pickle water file.")
    parser.add_argument("--input_filtered_change_point_file", type=str, required=True, help="Path to the filtered change point output file.")
    parser.add_argument("--output_standard_normal_variable_path", type=str, required=True, help="Path to the output standard_normal_variable file path.")

    return parser.parse_args()




def _coerce_sequence(value):
    if isinstance(value, str):
        try:
            return ast.literal_eval(value)
        except (ValueError, SyntaxError):
            return value
    return value


def mean_between_percentiles(series):
    series = pd.Series(_coerce_sequence(series)).dropna()

    if series.empty:
        return np.nan

    # Calculate the 25th and 50th percentiles
    p25 = np.percentile(series, 25)
    p50 = np.percentile(series, 50)

    # Filter the series using standard Pandas boolean indexing
    # This works reliably on a Pandas Series
    filtered_values = series[(series >= p25) & (series < p50)]

    # Check if the filtered set is empty
    if filtered_values.empty:
        # This will happen if no values fall in the range
        return np.nan
        
    return filtered_values.mean()

# Your original code block (assuming 'urine_data' and 'water_data' are defined DataFrames)

def apply_row_wise_standard_scaler(
    df: pd.DataFrame, 
    cols_to_scale: List[str], 
    new_col_prefix: str = 'SNV_'
) -> pd.DataFrame:
    """
    Applies StandardScaler row-wise (SNV) to specified columns.
    """
    df = df.assign(
        **{f'p25_p50_mean_f{i}': df[f'f{i}'].apply(mean_between_percentiles) for i in range(8)}
       
    )

    # 1. Define new column names
    new_cols_scaled = [f'{new_col_prefix}{col}' for col in cols_to_scale]

    # Initialize the StandardScaler
    scaler = StandardScaler()

    # 2. Select the data
    data_to_scale = df[cols_to_scale].values
    
    if data_to_scale.size == 0:
        print("Warning: No data found in the specified columns.")
        return df

    # 3. Transpose, Scale, and Transpose back
    data_transposed = data_to_scale.T
    scaled_data_transposed = scaler.fit_transform(data_transposed)
    scaled_data_row_wise = scaled_data_transposed.T

    # 4. Assign the scaled data to the newly named columns
    df_result = df.copy() 
    
    df_result[new_cols_scaled] = scaled_data_row_wise

    return df_result


def main():
    args = parse_args()
    input_filtered_change_point_path = Path(args.input_filtered_change_point_file)
    output_standard_normal_variable_path = Path(args.output_standard_normal_variable_path)

    # Read the water data from the pickle file
    urine_data = read_internal_pandas(input_filtered_change_point_path)
 

    # Apply the function SNV
    urine_data = apply_row_wise_standard_scaler(
        df=urine_data,
        cols_to_scale=cols_to_scale,
        new_col_prefix='SNV_' # This is the default, but explicitly shown
    )
    write_pandas_df(urine_data,output_standard_normal_variable_path)

if __name__ == "__main__":
    main()
