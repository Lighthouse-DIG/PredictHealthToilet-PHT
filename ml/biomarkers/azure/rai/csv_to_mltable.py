import argparse
import json
from pathlib import Path
import pandas as pd
import yaml


def _load_feature_columns(model_input: str):
    if not model_input:
        raise ValueError(
            "[csv_to_mltable] model_input is required to enforce feature alignment for RAI."
        )
    model_path = Path(model_input)
    feature_path = model_path / "feature_columns.json"
    if not feature_path.exists():
        raise FileNotFoundError(
            f"[csv_to_mltable] Missing feature_columns.json in model folder: {model_path}"
        )

    payload = json.loads(feature_path.read_text(encoding="utf-8"))
    if isinstance(payload, dict) and "feature_columns" in payload:
        payload = payload["feature_columns"]
    if not isinstance(payload, list) or not payload:
        raise ValueError(
            "[csv_to_mltable] feature_columns.json is invalid or empty."
        )
    return [str(c) for c in payload]


def _align_with_model_features(df: pd.DataFrame, feature_columns, target_column: str) -> pd.DataFrame:
    expected = [c for c in feature_columns if c != target_column]
    missing = [c for c in expected if c not in df.columns]
    extra = [c for c in df.columns if c not in expected and c != target_column]

    if missing:
        print(f"[csv_to_mltable] Adding missing model features with 0: {missing}")
    if extra:
        print(f"[csv_to_mltable] Dropping non-model columns: {extra}")

    aligned = df.reindex(columns=expected, fill_value=0)
    if target_column in df.columns:
        aligned[target_column] = df[target_column]
    return aligned


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv_input", type=str, required=True)
    parser.add_argument("--mltable_output", type=str, required=True)
    parser.add_argument("--model_input", type=str, required=True, help="MLflow model folder with feature_columns.json.")
    parser.add_argument("--target_column", type=str, default="Gold_USG", help="Target column to preserve for RAI.")
    args = parser.parse_args()

    out_dir = Path(args.mltable_output)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Read CSV
    df = pd.read_csv(args.csv_input)
    
    # Clean column names (remove quotes and spaces)
    df.columns = [col.strip().strip('"') for col in df.columns]
    
    # IMPORTANT: Verify there are no null values in the target
    print(f"Columnas: {list(df.columns)}")
    print(f"Forma del DataFrame: {df.shape}")
    print(f"Tipos de datos:\n{df.dtypes}")
    
    # Check for null values
    null_counts = df.isnull().sum()
    if null_counts.any():
        print(f"\nValores nulos por columna:\n{null_counts[null_counts > 0]}")

    # Align dataframe with model feature space when metadata is available.
    feature_columns = _load_feature_columns(args.model_input)
    df = _align_with_model_features(df, feature_columns, args.target_column)
    print(f"[csv_to_mltable] DataFrame aligned to {len(feature_columns)} model features.")
    print(f"[csv_to_mltable] New shape: {df.shape}")

    # Save as Parquet
    parquet_path = out_dir / "data.parquet"
    df.to_parquet(parquet_path, index=False, engine='pyarrow')
    
    print(f"\nConvertido CSV a Parquet con {len(df)} filas y {len(df.columns)} columnas")

    # Create the MLTable file
    mltable = {
        "paths": [{"file": "./data.parquet"}],
        "transformations": [
            {"read_parquet": {}}
        ],
    }
    
    mltable_path = out_dir / "MLTable"
    with mltable_path.open("w", encoding="utf-8") as f:
        yaml.safe_dump(mltable, f, sort_keys=False)
    
    print(f"MLTable creado en {mltable_path}")


if __name__ == "__main__":
    main()
