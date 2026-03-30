'''
Nomrmalize module that standarizes/min-maxes data input
'''

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")
    parser.add_argument("--full_data_df", type=str, required=True, help="Path to the raw sample csv.")
    parser.add_argument("--processed_full_data", type=str, required=True, help="Path to save the normalized csv.")
    
   
    return parser.parse_args()


def nan_inf_cleaner(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.replace([np.inf, -np.inf], np.nan).dropna()
    n_bad = len(df) - len(cleaned_df)
    print(f"Filas eliminadas por NaN/±inf: {n_bad}")
    return cleaned_df



def _load_dataframe(path: Path) -> pd.DataFrame:
    try:
        return pd.read_pickle(path)
    except Exception as e:
        print(f"Warning: read_pickle failed ({e}); trying read_csv.")
        return pd.read_csv(path, quotechar='"', skipinitialspace=True)


def main() -> None:
    args = parse_args()
    source_path = Path(args.full_data_df)
    target_path = Path(args.processed_full_data)

    df = _load_dataframe(source_path)
    df = nan_inf_cleaner(df)
    df.to_csv(target_path, index=False)

if __name__ == "__main__":
    main()
