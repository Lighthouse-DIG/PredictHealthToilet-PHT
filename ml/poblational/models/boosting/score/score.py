'''
Evaluation module that performs Leave-one-year-out(LOYO) on dataset and scores model per year
'''
import argparse
import json
from pathlib import Path

import mlflow
import pandas as pd

from utils import load_dataset, joblib_filename, save_and_log_plot, parse_int_list

from column_utils import GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, DATE_COLUMN
from model import BoostingPipeline


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("evaluate")
    parser.add_argument("--test_data", type=str, required=True, help="Full normalized test dataset (csv or folder).")
    parser.add_argument("--target_column", type=str, required=True, help="Target column to use in model.")
    parser.add_argument("--model_input_folder", type=str, required=True, help="Folder containing the trained model artifacts.")
    parser.add_argument("--model_name",
                        type=joblib_filename,
                        required=True,
                        help="Name of the trained model artifacts."
                        )
    parser.add_argument("--scoring_report_folder", type=str, required=True, help="Folder to store evaluation artifacts.")
    parser.add_argument("--deltas", type=parse_int_list, default="2,3,4",
                        help="List of deltas for analysis")
    return parser.parse_args()


def log_to_mlflow(
    problem_type: str,
    label_column: str,
    model_loader: str,
    model_artifact: Path,
    metrics: dict,
    report_path: Path,
) -> None:
    active_run = mlflow.active_run()
    run_context = (
        mlflow.start_run(run_name="scoring")
        if active_run is None
        else mlflow.start_run(run_name="scoring", nested=True)
    )

    with run_context as run:
        # ---- static params
        mlflow.log_param("problem_type", problem_type)
        mlflow.log_param("label_column", label_column)
        mlflow.log_param("model_loader", model_loader)
        mlflow.log_param("model_artifact", str(model_artifact))

        # Summary
        for metric, mean_value in metrics.items():
            if pd.notna(mean_value):
                mlflow.log_metric(
                    key=f"{metric}_mean",
                    value=float(mean_value),
                )

        mlflow.log_artifact(str(report_path))

        print(f"Logged temporal evaluation to MLflow run {run.info.run_id}")


def write_report(
    output_dir: Path,
    problem_type: str,
    label_column: str,
    metrics: dict,
    preds: pd.DataFrame,
    test_data: pd.DataFrame
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)

    report = {
        "problem_type": problem_type,
        "label_column": label_column,
        "results": metrics,
    }

    report_path = output_dir / "metrics.json"
    report_path.write_text(json.dumps(report, indent=2))
    print(f"Metrics written to {report_path}")

    predictions_df = test_data[[GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, DATE_COLUMN]].copy()
    predictions_df["actual"] = preds["y_true"]
    predictions_df["prediction"] = preds["y_pred"]

    predictions_path = output_dir / "predictions.csv"
    predictions_df.to_csv(predictions_path, index=False)
    print(f"Predictions written to {predictions_path}")

    return report_path


def main() -> None:
    args = parse_args()

    output_dir = Path(args.scoring_report_folder)
    output_dir.mkdir(parents=True, exist_ok=True)
    plots_dir = output_dir / "plots"
    plots_dir.mkdir(exist_ok=True)

    dataset_df = load_dataset(args.test_data)

    print("Loading model for scoring...")
    model_path = Path(args.model_input_folder) / args.model_name
    pipe = BoostingPipeline.load(model_path)
    print("Model loaded.")
    print("---"*50)
    print("Scoring...")
    metrics, test_preds = pipe.evaluate(dataset_df)
    print("Scoring finished.")

    # -------- plots
    fig_week_agg = pipe.plot_weekly_aggregate(
        test_preds,
        time_col=DATE_COLUMN,
        title="HRIs weekly aggregate totals",
    )
    save_and_log_plot(
        fig_week_agg,
        plots_dir / "weekly_aggregate_test.png",
    )

    fig_act_vs_pred = pipe.plot_actual_vs_preds(test_preds, deltas=args.deltas)
    save_and_log_plot(
        fig_act_vs_pred,
        plots_dir / "actual_vs_preds.png",
    )

    fig_precision = pipe.plot_precision_heatmap(test_preds, deltas=args.deltas)
    save_and_log_plot(
        fig_precision,
        plots_dir / "precision_heatmap.png",
    )

    # -------- report
    report_path = write_report(
        output_dir=output_dir,
        problem_type="boosting",
        label_column=args.target_column,
        metrics=metrics,
        preds=test_preds,
        test_data=dataset_df
    )

    # -------- MLflow
    log_to_mlflow(
        problem_type="boosting",
        label_column=args.target_column,
        model_loader="BoostingPipeline",
        model_artifact=model_path,
        metrics=metrics,
        report_path=report_path,
    )

if __name__ == "__main__":
    main()
