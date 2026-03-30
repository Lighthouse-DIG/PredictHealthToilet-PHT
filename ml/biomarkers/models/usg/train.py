import argparse
import json
import os
import time
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import xgboost as xgb
import sklearn
import scipy
import cloudpickle
from hyperopt import fmin, tpe, hp, Trials, STATUS_OK, early_stop
from hyperopt.pyll.base import scope
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import Pipeline
from storage.reader import read_internal_pandas
import mlflow.sklearn
import mlflow
import mlflow.xgboost




def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("train_xgb")
    parser.add_argument("--train_data", type=str, required=True, help="Path to training data file.")
    parser.add_argument("--target_column", type=str, required=True, help="Target column name.")
    parser.add_argument("--model_output_folder", type=str, required=True, help="Output folder path for the model.")
    parser.add_argument("--max_evals", type=int, default=400, help="Hyperopt max evals.")
    parser.add_argument("--early_stop_rounds", type=int, default=1000, help="Hyperopt early stop rounds.")
    parser.add_argument("--early_stop_delta", type=float, default=0.0005, help="Hyperopt early stop delta.")
    parser.add_argument("--k_fold", type=int, default=5, help="KFold splits.")
    parser.add_argument("--random_state", type=int, default=42, help="Random seed.")
    parser.add_argument("--model_name", type=str, default="usg-model", help="Registered model name.")
    parser.add_argument("--model_version", type=str, default="1", help="Registered model version.")
    return parser.parse_args()




def load_dataset(file_path: Path, target_column: str) -> pd.DataFrame:
    df = read_internal_pandas(file_path)
    df.columns = [col.strip().strip('"') for col in df.columns]
    if target_column not in df.columns:
        raise ValueError(f"Target '{target_column}' no existe en el dataset.")
    return df


def main() -> None:
    args = parse_args()
    df = load_dataset(Path(args.train_data), args.target_column)

    X = df.drop(columns=[args.target_column])
    y = df[args.target_column]

    base_params = {
        "regressor__n_estimators": 450,
        "regressor__max_depth": 2,
        "regressor__learning_rate": 0.02,
        "regressor__colsample_bytree": 0.55,
        "regressor__subsample": 0.45,
        "regressor__reg_alpha": 1.0,
        "regressor__reg_lambda": 20.0,
        "regressor__gamma": 4.0,
        "regressor__min_child_weight": 12.0,
        "regressor__max_bin": 56,
        "regressor__booster": "gbtree",
    }

    n_cores = os.cpu_count() or 1
    reserve = 0
    n_jobs_cv = min(args.k_fold, max(1, n_cores - reserve))
    n_jobs_xgb = max(1, (n_cores - reserve) // n_jobs_cv)
    steps = [
        ("regressor", xgb.XGBRegressor(tree_method="hist",
            n_jobs=n_jobs_xgb,
            verbosity=0,
            random_state=args.random_state,
            booster=base_params["regressor__booster"],))
    ]
    pipeline = Pipeline(steps)
    
  
    def clip(v, lo, hi):
        return max(lo, min(hi, v))

    n_est_lo = clip(int(base_params["regressor__n_estimators"] * 0.6), 50, 5000)
    n_est_hi = clip(int(base_params["regressor__n_estimators"] * 1.4), 50, 5000)
    lr_lo = max(1e-4, base_params["regressor__learning_rate"] * 0.6)
    lr_hi = base_params["regressor__learning_rate"] * 1.6
    cs_lo = clip(base_params["regressor__colsample_bytree"] - 0.10, 0.2, 1.0)
    cs_hi = clip(base_params["regressor__colsample_bytree"] + 0.10, 0.2, 1.0)
    ss_lo = clip(base_params["regressor__subsample"] - 0.10, 0.2, 1.0)
    ss_hi = clip(base_params["regressor__subsample"] + 0.10, 0.2, 1.0)
    ra_lo = max(1e-6, base_params["regressor__reg_alpha"] / 5.0)
    ra_hi = base_params["regressor__reg_alpha"] * 5.0
    rl_lo = max(1e-6, base_params["regressor__reg_lambda"] / 3.0)
    rl_hi = base_params["regressor__reg_lambda"] * 3.0
    g_lo = max(1e-6, base_params["regressor__gamma"] / 3.0)
    g_hi = base_params["regressor__gamma"] * 3.0
    mcw_lo = max(1e-3, base_params["regressor__min_child_weight"] / 3.0)
    mcw_hi = base_params["regressor__min_child_weight"] * 3.0
    mb_lo = clip(base_params["regressor__max_bin"] - 24, 16, 512)
    mb_hi = clip(base_params["regressor__max_bin"] + 24, 16, 512)

    space = {
        "regressor__n_estimators": scope.int(hp.quniform("n_estimators", n_est_lo, n_est_hi, 25)),
        "regressor__learning_rate": hp.loguniform("learning_rate", np.log(lr_lo), np.log(lr_hi)),
        "regressor__max_depth": base_params["regressor__max_depth"],
        "regressor__colsample_bytree": hp.uniform("colsample_bytree", cs_lo, cs_hi),
        "regressor__subsample": hp.uniform("subsample", ss_lo, ss_hi),
        "regressor__gamma": hp.loguniform("gamma", np.log(g_lo), np.log(g_hi)),
        "regressor__min_child_weight": hp.loguniform("min_child_weight", np.log(mcw_lo), np.log(mcw_hi)),
        "regressor__reg_alpha": hp.loguniform("reg_alpha", np.log(ra_lo), np.log(ra_hi)),
        "regressor__reg_lambda": hp.loguniform("reg_lambda", np.log(rl_lo), np.log(rl_hi)),
        "regressor__max_bin": scope.int(hp.quniform("max_bin", mb_lo, mb_hi, 8)),
    }

    cv = KFold(n_splits=args.k_fold, shuffle=True, random_state=args.random_state)

    def objective(params):
        pipeline.set_params(**params)
        t0 = time.time()
        score = cross_val_score(
            pipeline,
            X, y,
            cv=cv,
            scoring="neg_mean_absolute_error",
            n_jobs=n_jobs_cv
        ).mean()
        elapsed = time.time() - t0
        mae = -score
        print(f"Trial done | MAE={mae:.6f} | sec={elapsed:.1f}")
        return {"loss": mae, "status": STATUS_OK}

    trials = Trials()
    rstate = np.random.default_rng(73)
    best = fmin(
        fn=objective,
        space=space,
        algo=tpe.suggest,
        max_evals=args.max_evals,
        early_stop_fn=early_stop.no_progress_loss(args.early_stop_rounds, args.early_stop_delta),
        trials=trials,
        rstate=rstate,
        verbose=True,
    )

    best_params = dict(base_params)
    best_params.update({
        "regressor__n_estimators": int(best["n_estimators"]),
        "regressor__learning_rate": float(best["learning_rate"]),
        "regressor__colsample_bytree": float(best["colsample_bytree"]),
        "regressor__subsample": float(best["subsample"]),
        "regressor__reg_alpha": float(best["reg_alpha"]),
        "regressor__reg_lambda": float(best["reg_lambda"]),
        "regressor__gamma": float(best["gamma"]),
        "regressor__min_child_weight": float(best["min_child_weight"]),
        "regressor__max_bin": int(best["max_bin"]),
    })

    pipeline.set_params(**best_params)
    pipeline.fit(X, y)
    out_dir = Path(args.model_output_folder)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Minimum conda env to avoid conflicts in RAI (uses the model's deps)
    conda_env = {
        "name": "mlflow-env",
        "channels": ["conda-forge"],
        "dependencies": [
            "python=3.10",
            "pip",
            {
                "pip": [
                    f"mlflow=={mlflow.__version__}",
                    f"cloudpickle=={cloudpickle.__version__}",
                    f"scikit-learn=={sklearn.__version__}",
                    f"xgboost=={xgb.__version__}",
                    f"numpy=={np.__version__}",
                    f"pandas=={pd.__version__}",
                    f"scipy=={scipy.__version__}",
                ]
            },
        ],
    }

    trained_model = pipeline.named_steps["regressor"]
    mlflow.xgboost.save_model(
        xgb_model=trained_model,
        path=str(out_dir),
        conda_env=conda_env,
    )
    #os.makedirs(args.model_output_folder, exist_ok=True)
    #with open(os.path.join(args.model_output_folder, "best_params.json"), "w", encoding="utf-8") as f:
    #    json.dump(best_params, f, indent=2)
#
    # Feature columns order for inference
    feature_cols = list(X.columns)
    (out_dir / "feature_columns.json").write_text(json.dumps(feature_cols, indent=2))


if __name__ == "__main__":
    main()
