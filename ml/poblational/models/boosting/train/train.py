"""
Training module that uses Boosting model to predict number os HRI's.
"""
import argparse
from pathlib import Path
import mlflow

from utils import load_dataset, joblib_filename, parse_int_list, get_model_features
from model_config import BoostingConfig
from model import BoostingPipeline

from column_utils import (DATE_COLUMN, YEAR_COLUMN)


def parse_args():
    parser = argparse.ArgumentParser("train")

    # I/O
    parser.add_argument("--train_data", type=str, required=True)
    parser.add_argument("--target_column", type=str, required=True)
    parser.add_argument("--model_output_folder", type=str, required=True)
    parser.add_argument("--model_name",
                        type=joblib_filename,
                        required=True,
                        help="Model filename"
                        )

    # Boosting hyperparameters
    parser.add_argument("--objective", type=str, default="tweedie", help="LightGBM objective function (e.g. tweedie, poisson, regression)")
    parser.add_argument("--tweedie_variance_power", type=float, default=1.2, help="Tweedie variance power parameter (between 1 and 2, only used if objective='tweedie')")
    parser.add_argument("--n_estimators", type=int, default=300, help="Maximum number of boosting iterations")
    parser.add_argument("--max_depth", type=int, default=6, help="Maximum depth of individual trees")
    parser.add_argument("--learning_rate", type=float, default=0.05, help="Boosting learning rate (shrinkage)")
    parser.add_argument("--num_leaves", type=int, default=31, help="Maximum number of leaves per tree")
    parser.add_argument("--min_child_samples", type=int, default=30, help="Minimum number of samples required in a leaf")
    parser.add_argument("--reg_alpha", type=float, default=0.1, help="L1 regularization strength (alpha)")
    parser.add_argument("--reg_lambda", type=float, default=1.0, help="L2 regularization strength (lambda)")
    parser.add_argument("--subsample", type=float, default=0.8, help="Row subsample ratio used for each boosting iteration")
    parser.add_argument("--colsample_bytree", type=float, default=0.8, help="Column subsample ratio used for each tree")
    parser.add_argument("--max_bin", type=int, default=255, help="Maximum number of bins for feature discretization")
    parser.add_argument("--random_state", type=int, default=42, help="Random seed for reproducibility")
    # Scaling options
    parser.add_argument("--scaler_x", type=str, default="None", choices=["standard", "robust", "minmax", "None"],
                        help="Scaler for X features")
    # Custom deltas
    parser.add_argument("--deltas", type=parse_int_list, default="2,3,4",
                        help="List of deltas for analysis")
    return parser.parse_args()

def resolve_training_file(training_path: str) -> Path:
    """Return a csv file even if a directory is provided."""
    path = Path(training_path)
    if path.is_dir():
        csv_files = sorted(path.rglob("*.csv"))
        if not csv_files:
            raise FileNotFoundError(f"No csv files found under {path}")
        print(f"Training directory provided. Using first csv: {csv_files[0]}")
        return csv_files[0]
    if not path.exists():
        raise FileNotFoundError(f"Training data not found at {path}")
    return path


def main():
    args = parse_args()

    model_output_folder = Path(args.model_output_folder)
    model_path = model_output_folder / args.model_name

    TARGET_COLUMN = args.target_column
    
    csv_path = resolve_training_file(args.train_data)
    df_train = load_dataset(csv_path)

    config = BoostingConfig(
        objective=args.objective,
        tweedie_variance_power=args.tweedie_variance_power,
        n_estimators = args.n_estimators,
        max_depth = args.max_depth,
        learning_rate = args.learning_rate,
        num_leaves = args.num_leaves,
        min_child_samples = args.min_child_samples,
        reg_alpha = args.reg_alpha,
        reg_lambda = args.reg_lambda,
        subsample = args.subsample,
        colsample_bytree = args.colsample_bytree,
        max_bin = args.max_bin,
        random_state = args.random_state,
        scaler_x = args.scaler_x,
        deltas = args.deltas
    )

    FEATURE_COLUMNS = get_model_features(df_train)

    pipe = BoostingPipeline(
        config=config,
        feature_cols=FEATURE_COLUMNS,
        target_col=TARGET_COLUMN,
        time_col=DATE_COLUMN,
        year_col=YEAR_COLUMN,
    )

    # Train Hurdle model
    print("Training Boosting Model...")
    pipe.fit_final(df_train)
    print("Boosting Model trained successfully.")
    pipe.save(model_path)
    mlflow.log_artifact(model_path)
    print("Boosting Model saved.")

if __name__ == "__main__":
    main()