
from pathlib import Path
import pandas as pd



def read_internal_pandas(file_path: Path, sep: str = ",", sample_n: int = 50) -> pd.DataFrame:
    """
    Internal CSV reader that automatically"""
    if not file_path.exists():
        raise FileNotFoundError(f"Internal data not found: {file_path}")
   

    df = pd.read_csv(file_path, low_memory=False, sep=sep)

    if df.empty:
        raise ValueError("Internal dataset is empty; cannot proceed.")

    
    return df


