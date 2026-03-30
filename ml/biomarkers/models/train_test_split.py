'''
Train test split module that divides dataset into train/test data
'''

import argparse
import json
from pathlib import Path
from typing import Tuple
import pandas as pd
from sklearn.model_selection import train_test_split


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("train_test_split")
    parser.add_argument("--processed_full_data", type=str, required=True, help="Normalized csv to split.")
    parser.add_argument("--target_column", type=str, required=True, help="Target column to use in model.")
    parser.add_argument("--train_data", type=str, required=True, help="Output path for the training csv.")
    parser.add_argument("--test_data", type=str, required=True, help="Output path for the test csv.")
    parser.add_argument("--train_fraction", type=float, default=0.8, help="Fraction of rows routed to the train split.")
    parser.add_argument("--shuffle", type=_str2bool, default=True, help="Shuffle data before splitting.")
    parser.add_argument("--random_seed", type=int, default=42, help="Random seed for reproducible shuffling.")
    
    return parser.parse_args()


def _str2bool(value):
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    val = str(value).strip().lower()
    if val in {"true", "1", "yes", "y", "t"}:
        return True
    if val in {"false", "0", "no", "n", "f"}:
        return False
    raise argparse.ArgumentTypeError(f"Invalid boolean value: {value}")


def load_processed(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Normalized data not found: {path}")

    try:
        df = pd.read_pickle(path)
    except Exception:
        df = pd.read_csv(path, quotechar='"', skipinitialspace=True)

    df.columns = [col.strip().strip('"') for col in df.columns]
    if df.empty:
        raise ValueError("Normalized dataset is empty; cannot perform train/test split.")
    return df


def validate_fraction(train_fraction: float) -> None:
    if not 0.0 < train_fraction < 1.0:
        raise ValueError(f"train_fraction must be between 0 and 1 (exclusive); received {train_fraction}.")


def write_output(df: pd.DataFrame, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.suffix.lower() in {".pkl", ".pickle"}:
        df.to_pickle(output_path)
    else:
        df.to_csv(output_path, index=False)
    print(f"Wrote {len(df)} rows to {output_path}")


def _is_continuous_target(target: pd.Series) -> bool:
    target_non_null = target.dropna()
    if target_non_null.empty:
        return False
    if pd.api.types.is_bool_dtype(target_non_null):
        return False
    if not pd.api.types.is_numeric_dtype(target_non_null):
        return False
    n_samples = len(target_non_null)
    unique_values = target_non_null.nunique(dropna=True)
    unique_ratio = unique_values / n_samples

    # Heuristic: treat as "label" when there are few unique values and as
    # "continuous" when the unique ratio is high (regression-like).
    if pd.api.types.is_integer_dtype(target_non_null):
        return unique_ratio >= 0.8

    return True



def split_dataframe(
    df: pd.DataFrame, target_column: str, 
    train_fraction: float, shuffle: bool, random_seed: int
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    if target_column not in df.columns:
        raise KeyError(f"Target column '{target_column}' not found in dataframe.")

    target = df[target_column]
    is_continuous_target = _is_continuous_target(target)

    
      
    train_df, test_df = train_test_split(
        df,
        train_size=train_fraction,
 
        random_state=random_seed if shuffle else None,
        stratify=None if is_continuous_target or not shuffle else target,
    )
    return train_df.reset_index(drop=True), test_df.reset_index(drop=True)


def main() -> None:
    args = parse_args()
    validate_fraction(args.train_fraction)

    normalized_df = load_processed(Path(args.processed_full_data))
    train_df, test_df = split_dataframe(
        normalized_df,
        target_column=args.target_column,
        train_fraction=args.train_fraction,
        shuffle=args.shuffle,
        random_seed=args.random_seed
    )

    write_output(train_df, Path(args.train_data))
    write_output(test_df, Path(args.test_data))


if __name__ == "__main__":
    main()
