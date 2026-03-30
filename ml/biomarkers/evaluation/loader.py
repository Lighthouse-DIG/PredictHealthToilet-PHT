from typing import Optional
import json
import joblib
from pathlib import Path
import pandas as pd
import numpy as np

PREFERRED_MODEL_FILENAMES = [
    "model.pkl",
    "model.joblib",
    "model.bin",
    "model.sav",
    "model.pickle",
]

MODEL_SUFFIX_PRIORITY = [".pkl", ".joblib", ".pickle", ".sav", ".h5", ".keras"]


def _import_tensorflow():
    try:
        import tensorflow as tf  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "TensorFlow artifact detected but tensorflow is not installed in the scoring environment."
        ) from exc
    return tf


def detect_model_artifact(model_dir: Path) -> tuple[str, Path]:
    if not model_dir.exists():
        raise FileNotFoundError(f"Model directory not found: {model_dir}")

    for filename in PREFERRED_MODEL_FILENAMES:
        candidate = model_dir / filename
        if candidate.exists():
            return ("sklearn", candidate)

    for suffix in MODEL_SUFFIX_PRIORITY:
        matches = sorted(model_dir.rglob(f"*{suffix}"))
        if matches:
            loader = "tensorflow" if suffix in {".h5", ".keras"} else "sklearn"
            return (loader, matches[0])

    if (model_dir / "saved_model.pb").exists():
        return ("tensorflow_saved_model", model_dir)

    raise FileNotFoundError(f"No supported model files found under {model_dir}")


def load_model(model_dir: Path) -> tuple[object, str, Path]:
    loader, artifact_path = detect_model_artifact(model_dir)
    if loader == "sklearn":
        print(f"Loading scikit-learn model from {artifact_path}")
        return joblib.load(artifact_path), loader, artifact_path

    tf = _import_tensorflow()
    if loader == "tensorflow_saved_model":
        print(f"Loading TensorFlow SavedModel from {artifact_path}")
        return tf.keras.models.load_model(str(artifact_path)), loader, artifact_path
    print(f"Loading TensorFlow/Keras model from {artifact_path}")
    return tf.keras.models.load_model(str(artifact_path)), loader, artifact_path


def run_predictions(model, features: pd.DataFrame) -> np.ndarray:
    try:
        preds = model.predict(features)
    except Exception:
        preds = model.predict(features.values)
    return np.asarray(preds)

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


def split_features_labels(df: pd.DataFrame, label_column: str) -> tuple[pd.DataFrame, pd.Series]:
    if label_column not in df.columns:
        raise ValueError(f"Label column '{label_column}' is not present in the dataset.")
    features = df.drop(columns=[label_column])
    if features.empty:
        raise ValueError("Feature matrix is empty after removing the label column.")
    return features, df[label_column]


def load_cluster_species_mapping(model_dir: Path) -> dict[int, str]:
    mapping_path = model_dir / "cluster_species_mapping.json"
    if not mapping_path.exists():
        print(f"No cluster-species mapping found at {mapping_path}")
        return {}
    try:
        data = json.loads(mapping_path.read_text())
    except json.JSONDecodeError as exc:
        print(f"Failed to parse cluster-species mapping: {exc}")
        return {}

    mapping: dict[int, str] = {}
    for key, info in data.items():
        dominant = None
        if isinstance(info, dict):
            dominant = info.get("dominant_species")
        elif isinstance(info, str):
            dominant = info
        if dominant:
            try:
                mapping[int(key)] = dominant
            except ValueError:
                continue
    if mapping:
        print(f"Loaded cluster-species mapping for clusters: {sorted(mapping.keys())}")
    else:
        print("Cluster-species mapping file present but no dominant labels found.")
    return mapping


def apply_cluster_mapping(preds: np.ndarray, mapping: dict[int, str]) -> np.ndarray:
    if not mapping:
        return preds
    converted = []
    for value in preds:
        mapped = None
        try:
            mapped = mapping.get(int(value))
        except (ValueError, TypeError):
            pass
        if mapped is None:
            mapped = mapping.get(str(value)) if isinstance(value, str) else None
        converted.append(mapped if mapped is not None else value)
    return np.asarray(converted, dtype=object)


def align_predictions(
    y_true: pd.Series,
    raw_preds: np.ndarray,
    cluster_mapping: Optional[dict[int, str]] = None,
) -> np.ndarray:
    preds = np.asarray(raw_preds)
    if preds.ndim > 2:
        raise ValueError(f"Model returned predictions with unexpected shape {preds.shape}")

    if preds.ndim == 2:
        if preds.shape[1] == 1:
            preds = preds.reshape(-1)
        else:
            preds = preds.argmax(axis=1)

    preds = preds.reshape(-1)
    if len(preds) != len(y_true):
        raise ValueError("Prediction count does not match number of test rows.")

    if cluster_mapping:
        preds = apply_cluster_mapping(preds, cluster_mapping)

    unique_true = list(dict.fromkeys(y_true))
    if len(unique_true) == 2 and np.issubdtype(preds.dtype, np.floating):
        if np.all((preds >= 0.0) & (preds <= 1.0)):
            thresholded = (preds >= 0.5).astype(int)
            mapping = {0: unique_true[0], 1: unique_true[1]}
            return np.array([mapping[idx] for idx in thresholded], dtype=object)

    if y_true.dtype == object and np.issubdtype(preds.dtype, np.integer):
        max_expected = len(unique_true) - 1
        if np.all((preds >= 0) & (preds <= max_expected)):
            mapping = {idx: unique_true[idx] for idx in range(len(unique_true))}
            return np.array([mapping[int(idx)] for idx in preds], dtype=object)

    if y_true.dtype == bool:
        return preds.astype(bool)

    return preds