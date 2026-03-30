import argparse
import json
from pathlib import Path
from typing import List, Optional, Sequence

import mlflow.pyfunc
import numpy as np
import pandas as pd
from datetime import datetime, timezone


DEFAULT_DROP_COLUMNS = {"Gold_USG", "Gold_Conductivity", "Gold_Volume"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("predict_3models")
    parser.add_argument("--model_usg", type=str, required=True, help="Path to the USG model folder.")
    parser.add_argument("--model_conductivity", type=str, required=True, help="Path to the Conductivity model folder.")
    parser.add_argument("--model_volume", type=str, required=True, help="Path to the Volume model folder.")
    parser.add_argument("--data_file", type=str, required=True, help="CSV (or folder) with the inference data.")
    parser.add_argument("--id_file", type=str, required=True, help="CSV with urine_reference column.")
    parser.add_argument("--output_predictions_file", type=str, required=True, help="CSV output with predictions.")
    return parser.parse_args()


def _strip_cols(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [str(c).strip().strip('"') for c in df.columns]
    return df


def resolve_csv_path(location: Path) -> Path:
    if location.is_file():
        return location
    if not location.exists():
        raise FileNotFoundError(f"Provided path does not exist: {location}")
    csv_files = sorted(location.rglob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No *.csv files found under {location}")
    if len(csv_files) > 1:
        print(f"Multiple CSV files under {location}; using {csv_files[0]}")
    return csv_files[0]


def load_dataframe(source: str) -> pd.DataFrame:
    csv_path = resolve_csv_path(Path(source))
    df = pd.read_csv(csv_path, quotechar='"', skipinitialspace=True)
    df.columns = [col.strip().strip('"') for col in df.columns]
    if df.empty:
        raise ValueError(f"Dataset at {csv_path} is empty.")
    return df


def run_predictions(model, features: pd.DataFrame) -> np.ndarray:
    try:
        preds = model.predict(features)
    except Exception:
        preds = model.predict(features.values)
    return np.asarray(preds)


def align_feature_space(
    features: pd.DataFrame,
    reference_columns: Sequence[str],
) -> pd.DataFrame:
    missing = [col for col in reference_columns if col not in features.columns]
    extra = [col for col in features.columns if col not in reference_columns]

    if missing or extra:
        raise ValueError(
            "Feature mismatch detected. "
            f"Missing: {missing if missing else '[]'}, "
            f"Extra: {extra if extra else '[]'}"
        )

    # Exact alignment (just reindex to ensure order)
    return features.reindex(columns=reference_columns)


def load_feature_columns(model_dir: Path) -> Optional[List[str]]:
    feature_path = model_dir / "feature_columns.json"
    if not feature_path.exists():
        print(f"No feature column metadata found at {feature_path}")
        return None
    try:
        payload = json.loads(feature_path.read_text())
    except json.JSONDecodeError as exc:
        print(f"Failed to parse feature column metadata: {exc}")
        return None

    if isinstance(payload, dict) and "feature_columns" in payload:
        payload = payload["feature_columns"]

    if not isinstance(payload, list):
        print("Feature column metadata is not a list; ignoring.")
        return None

    columns: List[str] = [str(col) for col in payload]
    if not columns:
        print("Feature column metadata is empty.")
        return None

    print(f"Loaded {len(columns)} feature columns from metadata.")
    return columns


def _coerce_predictions(preds: np.ndarray) -> np.ndarray:
    preds = np.asarray(preds)
    if preds.ndim == 2:
        if preds.shape[1] == 1:
            preds = preds.reshape(-1)
        else:
            preds = preds.argmax(axis=1)
    return preds.reshape(-1)


def _predict_one(model_path: str, feature_df: pd.DataFrame) -> np.ndarray:
    model_dir = Path(model_path)
    model = mlflow.pyfunc.load_model(str(model_dir))

    drop_cols = set(DEFAULT_DROP_COLUMNS)
    feature_subset = feature_df.drop(columns=[c for c in drop_cols if c in feature_df.columns], errors="ignore")
    if feature_subset.empty:
        raise ValueError("Feature matrix is empty after dropping non-feature columns.")

    feature_columns = load_feature_columns(model_dir)
    if not feature_columns:
        print(f"[ERROR] Modelo sin alineacion de features: {model_dir}")
        raise ValueError(
            f"feature_columns.json is required for inference alignment but was not found or was invalid for model: {model_dir}"
        )
    feature_subset = align_feature_space(feature_subset, feature_columns)

    raw_preds = run_predictions(model, feature_subset)
    return _coerce_predictions(raw_preds)


def main() -> None:
    args = parse_args()

    df = _strip_cols(load_dataframe(args.data_file))
    id_df = _strip_cols(pd.read_csv(args.id_file))

    preds_usg = _predict_one(args.model_usg, df)
    preds_cond = _predict_one(args.model_conductivity, df)
    preds_vol = _predict_one(args.model_volume, df)

    if not (len(preds_usg) == len(preds_cond) == len(preds_vol) == len(id_df)):
        raise ValueError(
            "Prediction count mismatch across models or with id file. "
            f"usg={len(preds_usg)} cond={len(preds_cond)} vol={len(preds_vol)} ids={len(id_df)}"
        )
    
    out_df = pd.DataFrame({id_column: id_df[id_column].values for id_column in id_df.columns})

    # Model predictions
    out_df["usg"] = preds_usg
    out_df["conductivity"] = preds_cond
    out_df["volume"] = preds_vol

    # Random clinical fields
    rng = np.random.default_rng()
    out_df["flowmetry"] = rng.integers(10, 30, size=len(out_df))
    out_df["hematuria"] = rng.integers(0, 2, size=len(out_df))  # boolean 0/1
    out_df["pH"] = rng.integers(0, 11, size=len(out_df))
    # Colorimetry derived from USG: ceil((USG - 1000) / 5) clamped to [1, 8]
    usg_vals = out_df["usg"].astype(float)
    colorimetry = np.ceil((usg_vals - 1000.0) / 5.0)
    out_df["colorimetry"] = np.clip(colorimetry, 1, 8).astype(int)

    # Hydration score: numeric 0–100, linear from USG 1000 -> 100 to USG 1040 -> 0
    hydration = 100.0 * (1040.0 - usg_vals) / 40.0
    out_df["hydration_score"] = np.rint(np.clip(hydration, 0.0, 100.0)).astype(int)

    # Inference timestamp
    timestamp = datetime.now(timezone.utc).isoformat()
    out_df["createdAt"] = timestamp

    out_path = Path(args.output_predictions_file)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_df.to_csv(out_path, index=False)


if __name__ == "__main__":
    main()
