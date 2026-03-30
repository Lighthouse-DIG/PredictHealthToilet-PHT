'''
Nomrmalize module that standarizes/min-maxes data input
'''

import argparse
from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler, RobustScaler

SCALERS: Dict[str, type] = {
    "standard": StandardScaler,
    "minmax": MinMaxScaler,
    "robust": RobustScaler
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")
    parser.add_argument("--full_data_df", type=str, required=True, help="Path to the raw sample csv.")
    parser.add_argument("--target_column", type=str, required=True, help="Target column to use in model.")
    parser.add_argument("--processed_full_data", type=str, required=True, help="Path to save the normalized csv.")
    parser.add_argument(
        "--scaling_strategy",
        type=str,
        choices=sorted(SCALERS.keys()),
        default="standard",
        help="Scaling strategy applied to numeric columns.",
    )
    return parser.parse_args()


def load_dataframe(csv_path: Path, target_column: str) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"Input data not found: {csv_path}")
    df = pd.read_csv(csv_path, quotechar='"', skipinitialspace=True)
    df.columns = [col.strip().strip('"') for col in df.columns]
    if target_column not in df.columns:
        raise ValueError("Target column does not appear in uploaded dataset")
    return df

def _normalize_numeric_column(series: pd.Series, strategy: str) -> pd.Series:
    scaler = SCALERS[strategy]()
    scaled_values = scaler.fit_transform(series.values.reshape(-1, 1))
    return pd.Series(scaled_values.flatten(), index=series.index)

def scale_numeric(df: pd.DataFrame, strategy: str) -> pd.DataFrame:
    numeric_df = df.select_dtypes(include=[np.number])
    if numeric_df.empty:
        raise ValueError("No numeric columns detected; normalization requires at least one numeric feature.")
    scaler = SCALERS[strategy]()
    for col in numeric_df.columns:
        numeric_df[col] = _normalize_numeric_column(numeric_df[col], strategy)
    return numeric_df

def encode_categoricals(df: pd.DataFrame, target_column: str, strategy: str) -> pd.DataFrame:
    categorical_df = df.select_dtypes(exclude=[np.number])
    non_target_categorical_columns = []
    datetime_columns = []

    # Exclude datetime columns from categoricals
    for col in categorical_df.columns:
        if col == target_column: continue

        try:
            pd.to_datetime(categorical_df[col], errors='raise')
            datetime_columns.append(col)
        except (ValueError, TypeError):
            non_target_categorical_columns.append(col)

    non_target_categorical_df = categorical_df[non_target_categorical_columns]
    
    # One-hot encode non-target categorical columns
    if non_target_categorical_df.empty:
        encoded = pd.DataFrame(index=df.index)
    else:
        sanitized = non_target_categorical_df.apply(lambda col: col.astype(str).str.strip().str.strip('"').fillna("missing"))
        encoded = pd.get_dummies(sanitized, prefix_sep="__", dtype=int)

    # Encode datetime columns
    if datetime_columns:
        datetime_df = encode_datetimes(categorical_df[datetime_columns], strategy=strategy)
    else:
        datetime_df = pd.DataFrame(index=df.index)

    if target_column in categorical_df.columns:
        target_cleaned = categorical_df[target_column].astype(str).str.strip().str.strip('"')
        return pd.concat([encoded, datetime_df, target_cleaned], axis=1)
    else:
        return pd.concat([encoded, datetime_df], axis=1)

def encode_datetimes(datetime_df: pd.DataFrame, strategy: str) -> pd.DataFrame:
    datetime_features = pd.DataFrame(index=datetime_df.index)

    for col in datetime_df.columns:
        datetime_series = pd.to_datetime(datetime_df[col], errors='coerce')
        datetime_features[f"{col}__weekyear"] = _normalize_numeric_column(
            datetime_series.dt.isocalendar().week.fillna(0).astype(int),
            strategy=strategy
        )
        datetime_features[col] = datetime_series

    return datetime_features


def persist_dataframe(df: pd.DataFrame, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Wrote normalized dataset with shape {df.shape} to {output_path}")

def main() -> None:
    args = parse_args()
    source_path = Path(args.full_data_df)
    target_path = Path(args.processed_full_data)

    raw_df = load_dataframe(source_path, args.target_column)
    numeric_scaled = scale_numeric(raw_df, args.scaling_strategy)
    categorical_encoded = encode_categoricals(raw_df, args.target_column, args.scaling_strategy)
    processed_df = pd.concat([numeric_scaled, categorical_encoded], axis=1)
    processed_df = processed_df.loc[:, sorted(processed_df.columns)]
    persist_dataframe(processed_df, target_path)


if __name__ == "__main__":
    main()