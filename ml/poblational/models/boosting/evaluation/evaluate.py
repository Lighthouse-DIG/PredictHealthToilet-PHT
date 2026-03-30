'''
Evaluation module that performs Leave-one-year-out(LOYO) on dataset and scores model per year
'''
import argparse
import json
from pathlib import Path

import mlflow
import pandas as pd

from utils import load_dataset, joblib_filename, save_and_log_plot, parse_int_list

from column_utils import DATE_COLUMN
from model import BoostingPipeline


PARAM_COLUMNS = {
    "val_year",
    "n_val_rows",
    "pos_rate_val"
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("evaluate")
    parser.add_argument("--train_data", type=str, required=True, help="Full normalized dataset (csv or folder).")
    parser.add_argument("--target_column", type=str, required=True, help="Target column to use in model.")
    parser.add_argument("--model_input_folder", type=str, required=True, help="Folder containing the trained model artifacts.")
    parser.add_argument("--model_name",
                        type=joblib_filename,
                        required=True,
                        help="Name of the trained model artifacts."
                        )
    parser.add_argument("--eval_output", type=str, required=True, help="Folder to store evaluation artifacts.")
    parser.add_argument("--eval_metric", type=str, default="mae", help="Evaluation metric to track.")
    parser.add_argument("--deltas", type=parse_int_list, default="2,3,4",
                        help="List of deltas for analysis")
    return parser.parse_args()


def log_df_to_mlflow(
    problem_type: str,
    label_column: str,
    model_loader: str,
    model_artifact: Path,
    metrics_df: pd.DataFrame,
    summary: dict,
    report_path: Path,
) -> None:
    active_run = mlflow.active_run()
    run_context = (
        mlflow.start_run(run_name="loyo-validation-eval")
        if active_run is None
        else mlflow.start_run(run_name="loyo-validation-eval", nested=True)
    )

    with run_context as run:
        # ---- static params
        mlflow.log_param("problem_type", problem_type)
        mlflow.log_param("label_column", label_column)
        mlflow.log_param("model_loader", model_loader)
        mlflow.log_param("model_artifact", str(model_artifact))
        mlflow.log_param("n_splits", len(metrics_df))

        metric_columns = [
            c for c in metrics_df.columns if c not in PARAM_COLUMNS
        ]

        # ---- per-year logging
        for _, row in metrics_df.iterrows():
            step = int(row["val_year"])

            # log metadata as params (once per year)
            mlflow.log_param(f"n_val_rows_{step}", int(row["n_val_rows"]))
            mlflow.log_param(f"pos_rate_val_{step}", float(row["pos_rate_val"]))

            # log metrics
            for metric in metric_columns:
                value = row[metric]
                if pd.notna(value):
                    mlflow.log_metric(
                        key=metric,
                        value=float(value),
                        step=step,
                    )

        # Summary
        for metric, mean_value in summary.items():
            if pd.notna(mean_value):
                mlflow.log_metric(
                    key=f"{metric}_mean",
                    value=float(mean_value),
                )

        mlflow.log_artifact(str(report_path))

        print(f"Logged temporal evaluation to MLflow run {run.info.run_id}")


def write_df_report(
    output_dir: Path,
    problem_type: str,
    label_column: str,
    metrics_df: pd.DataFrame,
    preds: pd.DataFrame
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)

    report = {
        "problem_type": problem_type,
        "label_column": label_column,
        "n_splits": len(metrics_df),
        "results": metrics_df.to_dict(orient="records"),
    }

    report_path = output_dir / "evaluation_report.json"
    report_path.write_text(json.dumps(report, indent=2))
    print(f"Evaluation report written to {report_path}")

    predictions_df = pd.DataFrame({"actual": preds["y_true"], "prediction": preds["y_pred"]})
    predictions_path = output_dir / "val_predictions.csv"
    predictions_df.to_csv(predictions_path, index=False)
    print(f"Predictions written to {predictions_path}")

    return report_path


def main() -> None:
    args = parse_args()

    output_dir = Path(args.eval_output)
    output_dir.mkdir(parents=True, exist_ok=True)
    plots_dir = (Path(output_dir) / "plots") if output_dir is not None else Path("plots")
    plots_dir.mkdir(parents=True, exist_ok=True)

    dataset_df = load_dataset(args.train_data)

    print("Loading model for evaluation...")
    model_path = Path(args.model_input_folder) / args.model_name
    pipe = BoostingPipeline.load(model_path)
    print("Model loaded.")
    print("---"*50)
    print("Evaluating...")
    selection_metric = args.eval_metric
    metrics, val_preds, train_preds, summary = pipe.validate_loyo(dataset_df)
    print("Evaluation finished.")

    # -------- plots
    fig_val = pipe.plot_validation_by_year(
        metrics,
        metric=selection_metric,
    )
    save_and_log_plot(
        fig_val,
        plots_dir / f"validation_by_year_{selection_metric}.png",
    )

    fig_week_agg = pipe.plot_weekly_aggregate(
        val_preds,
        time_col=DATE_COLUMN,
        title="Out-of-fold: HRIs weekly aggregate totals",
    )
    save_and_log_plot(
        fig_week_agg,
        plots_dir / "weekly_aggregate_val.png",
    )

    fig_act_vs_pred = pipe.plot_actual_vs_preds(val_preds, deltas=args.deltas)
    save_and_log_plot(
        fig_act_vs_pred,
        plots_dir / "actual_vs_preds.png",
    )

    fig_err = pipe.plot_error_diagnostics_counts(
        train_preds_df=train_preds,
        val_preds_df=val_preds,
        deltas=args.deltas
    )
    save_and_log_plot(
        fig_err,
        plots_dir / "error_diagnostics_counts.png",
    )

    fig_precision = pipe.plot_precision_heatmap(val_preds, deltas=args.deltas)
    save_and_log_plot(
        fig_precision,
        plots_dir / "precision_heatmap.png",
    )

    # -------- report
    report_path = write_df_report(
        output_dir=output_dir,
        problem_type="boosting",
        label_column=args.target_column,
        metrics_df=metrics,
        preds=val_preds
    )

    # -------- MLflow
    log_df_to_mlflow(
        problem_type="boosting",
        label_column=args.target_column,
        model_loader="BoostingPipeline",
        model_artifact=model_path,
        metrics_df=metrics,
        summary=summary,
        report_path=report_path,
    )


if __name__ == "__main__":
    main()
