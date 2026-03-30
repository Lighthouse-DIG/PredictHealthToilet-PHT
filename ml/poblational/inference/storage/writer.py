import pandas as pd
from pathlib import Path

def write_pandas_df(df: pd.DataFrame, output_path: Path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, sep=',', decimal='.')