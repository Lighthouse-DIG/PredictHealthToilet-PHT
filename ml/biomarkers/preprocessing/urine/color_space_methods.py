import argparse
import ast
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from typing import List, Dict, Union
import colour

from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df

cols_to_process = [f'median_f{i}' for i in range(8)]

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("color_space_methods")
    #parser.add_argument("--input_water_data_file", type=str, required=True, help="Path to the raw pickle water file.")
    parser.add_argument("--input_standard_normal_variable_file", type=str, required=True, help="Path to the standard normal variable file.")
    parser.add_argument("--output_color_space_methods_path", type=str, required=True, help="Path to the output color space methods file path.")

    return parser.parse_args()


#Transform function for color coordinates according to CIE 1976
#t: array containing X, Y and Z tristimulus values as columns

def f (t):
    return np.where(
        t > 0.008856,
        np.cbrt(t),
        (7.787*t) + (16/116)
    )

#Normalization by a D65 illuminant white point with an observer at 2 deg from illumination source
#data should be an array with X, Y and Z tristimulus values as columns

def WhitePointNormalization(data):
    whitePoint = np.array([95.047, 100, 108.883])
    return data/whitePoint


def process_urine_color(
    df: pd.DataFrame,
    cols_to_process: List[str],
    input_format: str,
    output_format: str,
    new_col_prefix: str = 'color_'
) -> pd.DataFrame:
    """
    Processes urine color data and converts between color spaces.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    cols_to_process : List[str]
        List of column names containing spectral or XYZ values
    input_format : str
        Format of input data ('8B' for 8-band spectral, '3B' for XYZ)
    output_format : str
        Desired output color space ('xyY' or 'Lab')
    new_col_prefix : str, optional
        Prefix for new output columns (default: 'color_')
    
    Returns:
    --------
    pd.DataFrame
        Original dataframe with added color space columns
    """

    df = df.assign(
    **{f'median_f{i}': df[f'f{i}'].apply(np.median) for i in range(8)}
)
    
    # 1. Select the data to process
    data_to_process = df[cols_to_process].values
    
    if data_to_process.size == 0:
        print("Warning: No data found in the specified columns.")
        return df
    
    # 2. Process input data based on format
    if input_format == '8B':
        # Convert 8-band spectral data to XYZ
        # Define color matching functions and wavelengths
        cmfs = colour.MSDS_CMFS['CIE 1931 2 Degree Standard Observer'].copy()
        wavelengths = np.array([415, 445, 480, 515, 555, 590, 630, 680])
        
        # Verify we have 8 wavelength bands
        if len(cols_to_process) != 8:
            raise ValueError(
                f"Expected 8 columns for '8B' format, got {len(cols_to_process)}"
            )
        
        # Transpose data (samples × wavelengths → wavelengths × samples)
        data_transposed = data_to_process.T
        
        # Create dataframe with wavelengths as index
        dataset = pd.DataFrame(data_transposed)
        dataset.index = wavelengths
        
        # Convert spectral data to XYZ
        spd_data = colour.MultiSpectralDistributions(dataset)
        xyz_data = pd.DataFrame(colour.sd_to_XYZ(spd_data, cmfs))
        
        # Apply white point normalization
        xyz_normalized = WhitePointNormalization(f(xyz_data))
        
    elif input_format == '3B':
        # Data is already in XYZ format
        if len(cols_to_process) != 3:
            raise ValueError(
                f"Expected 3 columns for '3B' format, got {len(cols_to_process)}"
            )
        
        xyz_data = pd.DataFrame(data_to_process)
        xyz_normalized = WhitePointNormalization(f(xyz_data))
        
    else:
        raise ValueError(
            f"Input format '{input_format}' not recognized. Use '8B' or '3B'."
        )
    
    # 3. Convert to desired output format
    if output_format == 'xyY':
        result = colour.XYZ_to_xyY(xyz_normalized)
        output_col_names = ['x', 'y', 'Y']
        
    elif output_format == 'Lab':
        result = colour.XYZ_to_Lab(xyz_normalized)
        output_col_names = ['L', 'a', 'b']
        
    else:
        raise ValueError(
            f"Output format '{output_format}' not recognized. Use 'xyY' or 'Lab'."
        )
    
    # 4. Define new column names
    new_cols = [f'{new_col_prefix}{name}' for name in output_col_names]
    
    # 5. Assign the processed data to the newly named columns
    df_result = df.copy()
    df_result[new_cols] = result
    
    return df_result



def main():
    args = parse_args()
    input_standard_normal_variable_path = Path(args.input_standard_normal_variable_file)
    output_color_space_methods_path = Path(args.output_color_space_methods_path)

    # Read the water data from the pickle file
    urine_data = read_internal_pandas(input_standard_normal_variable_path)
 
       # Apply the function
    urine_data = process_urine_color(
    df=urine_data,
    cols_to_process=cols_to_process,
    input_format='8B',
    output_format='Lab',
    new_col_prefix='Lab_'
)

    urine_data = process_urine_color(
        df=urine_data,
        cols_to_process=cols_to_process,
        input_format='8B',
        output_format='xyY',
        new_col_prefix='xyY_'
    )


    write_pandas_df(urine_data, output_color_space_methods_path)

if __name__ == "__main__":
    main()
