import argparse
import ast
from pathlib import Path
import pandas as pd
import numpy as np
import ruptures as rpt
import numpy as np
from scipy.signal import savgol_filter

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df

# Parameters for Savitzky-Golay filter
window_length = 7  # Must be odd and <= number of data points
polyorder = 1      # Polynomial order, less than window_length
feature_to_norm = [f'f{i}' for i in range(8)] 


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("filtered_change_point")
    parser.add_argument("--input_urine_data_file", type=str, required=True, help="Path to the raw pickle urine file.")
    parser.add_argument("--output_filtered_change_point_path", type=str, required=True, help="Path to the output filtered change point file path.")

    return parser.parse_args()

# **Savgol filter** is applied to smooth the data and reduce noise while preserving important features like peaks. 
# This is crucial for accurate analysis in spectroscopic data.
def apply_savgol_filter_to_sequences(df, columns, window_length, polyorder):
    import numpy as np
    from scipy.signal import savgol_filter

    for col in columns:
        # Apply filter to each list in the column
        df[f'filter_{col}'] = df[col].apply(
            lambda x: savgol_filter(x, window_length=window_length, polyorder=polyorder)
                      if len(x) >= window_length else np.array(x)
        )
    df = df.assign(
        **{f'mean_filter_f{i}': df[f'filter_f{i}'].apply(np.mean) for i in range(8)}
    )
    return df



    

def main():
    args = parse_args()
    input_urine_data_file = Path(args.input_urine_data_file)
    output_filtered_change_point_path = Path(args.output_filtered_change_point_path)
    urine_data = read_internal_pandas(input_urine_data_file)
    # Read the water data from the pickle file
    
    # Apply Savitzky-Golay filter
    urine_data = apply_savgol_filter_to_sequences(urine_data, feature_to_norm, window_length=window_length, polyorder=polyorder)

    write_pandas_df(urine_data, output_filtered_change_point_path)

if __name__ == "__main__":
    main()
