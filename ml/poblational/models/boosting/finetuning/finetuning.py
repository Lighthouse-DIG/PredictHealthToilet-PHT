"""
Finetuning module based on a Hurdle GML Boosting model for predicting the number of HRIs.
"""
import argparse
from pathlib import Path
import mlflow

import numpy as np
from hyperopt import hp

from utils import load_dataset, joblib_filename, parse_int_list, parse_float_list, get_model_features
from model_config import BoostingConfig
from model import BoostingPipeline
from finetuning.tuner_config import BoostingHyperoptTunerConfig
from finetuning.model_tuner import BoostingHyperoptTuner

from column_utils import (DATE_COLUMN, YEAR_COLUMN, Y_PRED_COLUMN)

def parse_args():
    parser = argparse.ArgumentParser("finetuning")

    # I/O
    parser.add_argument("--train_data", type=str, required=True)
    parser.add_argument("--target_column", type=str, required=True)
    parser.add_argument("--eval_metric", type=str, default="mae", choices=["mae", "rmse", "mse"], help="Metric to optimize.")
    parser.add_argument("--model_output_folder", type=str, required=True)
    parser.add_argument("--model_name",
                        type=joblib_filename,
                        required=True,
                        help="Model filename (must end with .joblib)"
                        )
    # Tuner config
    parser.add_argument("--n_trials", type=int, default=400, help="Hyperopt number of trials")
    parser.add_argument("--random_state", type=int, default=42)
    parser.add_argument("--severity_quantile", type=float, default=0.90, help="Quantile to define severe cases")
    parser.add_argument("--underprediction_lambda", type=float, default=2.0, help="Penalty for underprediction in severe cases")
    parser.add_argument("--selection_mode", type=str, default="mean_plus_std",choices=["mean", "mean_plus_std"], help="Optimization loss across LOYO folds")
    parser.add_argument("--stability_alpha", type=float, default=0.25,help="Std weight in selection_mode mean_plus_std")
    # Booster params
    parser.add_argument("--objective", type=str, default="tweedie", help="LightGBM objective function (tweedie, poisson, regression)")
    parser.add_argument("--tweedie_variance_power", type=float, default=1.2, help="Tweedie variance power parameter (used only if objective='tweedie')")
    parser.add_argument("--n_estimators", type=parse_int_list, default="200,400,600,800,1200,1600,2000", help="Maximum number of boosting iterations (upper bound when using early stopping)")
    parser.add_argument("--max_depth", type=parse_int_list, default="3,4,5,6,7,8", help="Maximum depth of individual trees")
    parser.add_argument("--learning_rate", type=parse_float_list, default="0.01,0.1", help="Boosting learning rate (shrinkage)")
    parser.add_argument("--num_leaves", type=parse_int_list, default="7,15,31,63,127", help="Maximum number of leaves per tree")
    parser.add_argument("--min_child_samples", type=parse_int_list, default="10,20,30,50,80,120", help="Minimum number of samples required in a leaf")
    parser.add_argument("--reg_alpha", type=parse_float_list, default="1e-3,1.0", help="L1 regularization strength (alpha)")
    parser.add_argument("--reg_lambda", type=parse_float_list, default="1e-2,10.0", help="L2 regularization strength (lambda)")
    parser.add_argument("--subsample", type=parse_float_list, default="0.6,1.0", help="Row subsample ratio used for each boosting iteration")
    parser.add_argument("--colsample_bytree", type=parse_float_list, default="0.6,1.0", help="Column subsample ratio used for each tree")
    parser.add_argument("--max_bin", type=parse_int_list, default="127,255,511", help="Maximum number of bins for feature discretization")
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

    objective = args.objective
    tweedie_variance_power = args.tweedie_variance_power
    n_estimators = args.n_estimators
    max_depth = args.max_depth
    learning_rate = sorted(args.learning_rate)
    num_leaves = args.num_leaves
    min_child_samples = args.min_child_samples
    reg_alpha = sorted(args.reg_alpha)
    reg_lambda = sorted(args.reg_lambda)
    subsample = sorted(args.subsample)
    colsample_bytree = sorted(args.colsample_bytree)
    max_bin = args.max_bin

    # 1) Tuner config: stability-aware + underprediction penalty on severe tail
    tuner_cfg = BoostingHyperoptTunerConfig(
        n_trials=args.n_trials,
        random_state=args.random_state,
        objective_metric=args.eval_metric,                        # row-level objective
        severity_quantile=args.severity_quantile,                 # severe = top 5% of y_true (OOF)
        underprediction_lambda=args.underprediction_lambda,
        selection_mode=args.selection_mode,                       # mean + alpha*std across LOYO folds
        stability_alpha=args.stability_alpha,
        y_pred=Y_PRED_COLUMN,
    )

    # 2) Base config:
    base_cfg = BoostingConfig(
        objective = objective,
        tweedie_variance_power = tweedie_variance_power,
        n_estimators = n_estimators[0],
        max_depth = max_depth[0],
        learning_rate = learning_rate[0],
        num_leaves = num_leaves[0],
        min_child_samples = min_child_samples[0],
        reg_alpha = reg_alpha[0],
        reg_lambda = reg_lambda[0],
        subsample = subsample[0],
        colsample_bytree = colsample_bytree[0],
        max_bin = max_bin[0],
        random_state = args.random_state,
        scaler_x = args.scaler_x,
        deltas = args.deltas
    )

    # 3) Hyperopt search space
    search_space = {
        # tweedie_variance_power
        "tweedie_variance_power": hp.uniform("tweedie_variance_power", (tweedie_variance_power - 0.1), (tweedie_variance_power + 0.1)),
        # profundidad
        "n_estimators": hp.choice("n_estimators", n_estimators),
        # complejidad del árbol
        "max_depth": hp.choice("max_depth", max_depth),
        "num_leaves": hp.choice("num_leaves", num_leaves),
        # regularización
        "min_child_samples": hp.choice("min_child_samples", min_child_samples),
        "reg_alpha": hp.loguniform("reg_alpha", np.log(reg_alpha[0]), np.log(reg_alpha[-1])),   # L1
        "reg_lambda": hp.loguniform("reg_lambda", np.log(reg_lambda[0]), np.log(reg_lambda[-1])),# L2
        # muestreo
        "subsample": hp.uniform("subsample", subsample[0], subsample[-1]),
        "colsample_bytree": hp.uniform("colsample_bytree", colsample_bytree[0], colsample_bytree[-1]),
        # step size
        "learning_rate": hp.loguniform("learning_rate", np.log(learning_rate[0]), np.log(learning_rate[-1])),
        "max_bin": hp.choice("max_bin", max_bin),
    }

    FEATURE_COLUMNS = get_model_features(df_train)

    tuner = BoostingHyperoptTuner(
        base_config=base_cfg,
        feature_cols=FEATURE_COLUMNS,
        target_col=TARGET_COLUMN,
        time_col=DATE_COLUMN,
        year_col=YEAR_COLUMN,
        tuner_config=tuner_cfg,
        search_space=search_space,
    )

    # Fine-tuning Boosting model
    print("Fine-tuning Boosting Model...")
    _, _, _ = tuner.run(df_train=df_train) # devuelve best_params, trials_df, best_summary
    print("Boosting Model best parameters found.")
    best_cfg = tuner.get_best_config()

    best_pipe = BoostingPipeline(
        config=best_cfg,
        feature_cols=FEATURE_COLUMNS,
        target_col=TARGET_COLUMN,
        time_col=DATE_COLUMN,
        year_col=YEAR_COLUMN,
    )

    # Train Boosting model
    print("Training Best Boosting Model...")
    best_pipe.fit_final(df_train)
    print("Boosting Model trained successfully.")
    best_pipe.save(model_path)
    mlflow.log_artifact(model_path)
    print("Boosting Model saved.")


if __name__ == "__main__":
    main()
