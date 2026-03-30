import argparse
from pathlib import Path
from datetime import datetime, timezone
import pandas as pd
import numpy as np
import time
import random
import shap
from openai import OpenAI, RateLimitError

from storage.reader import get_parameter_folder, concat_parameter_files
from utils import load_dataset, joblib_filename
from model import BoostingPipeline
from inference.key_vault import APICredentials
from column_utils import (
    GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_CMUN, COUNTRY_COLUMN,
    Y_PRED_COLUMN, CREATED_AT_COLUMN, HW_KERNEL_LAG_0,
    FINAL_COLUMNS, STATE_COLUMN, CITY_COLUMN, HRI_PREDICTION_COLUMN, 
    IS_HW_COLUMN, RISK_PERCENTAGE_COLUMN, EXPLANATIONS_COLUMN,
    MODEL, SYSTEM_MSG, USER_MSG_TEMPLATE, FEATURE_DESCRIPTIONS
)

COUNTRY = "ES"
HRI_RISK_THRESHOLD = 3


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("model_inference")
    parser.add_argument("--model_folder", type=str, required=True, help="Path to the boosting model folder.")
    parser.add_argument("--model_name",
                        type=joblib_filename,
                        required=True,
                        help="Name of the trained model artifacts."
                        )
    parser.add_argument("--inference_data", type=str, required=True, help="CSV inference data.")
     # Region codes para mergear left con predicciones
    parser.add_argument("--input_geographic_data_folder", type=str, required=True, help="Path to the geographic data.")
    parser.add_argument("--parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze (subfolder of geographic data).")
    parser.add_argument("--output_predictions_file", type=str, required=True, help="CSV output with predictions.")
    return parser.parse_args()


def persist_dataframe(df: pd.DataFrame, output_path: Path | str) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Wrote normalized dataset with shape {df.shape} to {output_path}")


def get_risk_percentage(inference_df: pd.DataFrame, threshold: int):
    inference_df[RISK_PERCENTAGE_COLUMN] = (
        inference_df[Y_PRED_COLUMN] / threshold * 100
    ).clip(upper=100)

    return inference_df


def map_risk_level(risk):
    if risk < 40:
        return "Bajo"
    elif risk <= 60:
        return "Medio"
    else:
        return "Alto"


def get_openai_explanation(hri_prediction: float,
                           risk: float,
                           records: list,
                           openai_api_key: str,
                           max_retries: int = 5
                           ) -> str:

    user_msg = USER_MSG_TEMPLATE.format(
        hri_prediction=hri_prediction,
        risk=risk,
        records=records
    )

    client = OpenAI(
            api_key=openai_api_key,
        )

    for attempt in range(max_retries):
        try:
            completion = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "developer", "content": SYSTEM_MSG},
                    {"role": "user", "content": user_msg},
                ],
            )
            return completion.choices[0].message.content.replace("#", "")

        except RateLimitError:
            wait_time = (2 ** attempt) + random.uniform(0, 1)
            time.sleep(wait_time)

        except Exception:
            return "No hay información disponible"

    return "No hay información disponible"


def generate_model_explainability(pipe: BoostingPipeline,
                                  preds: np.array,
                                  inference_df: pd.DataFrame,
                                  first_n: int = 3
                                  ) -> pd.DataFrame:

    openai_api_key = APICredentials().get_openai_api_key()
    out_df = inference_df.copy()
    out_df[Y_PRED_COLUMN] = preds

    out_df = get_risk_percentage(out_df, HRI_RISK_THRESHOLD)

    # SHAP explainability
    model = pipe.lightgbm_["model"]
    feature_cols = pipe.feature_cols
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(out_df[feature_cols])

    explanations = []
    for shap_value, row in zip(shap_values, out_df.iterrows()):
        values = row[1]
        hri_prediction = round(values[Y_PRED_COLUMN], 2)
        risk = map_risk_level(values[RISK_PERCENTAGE_COLUMN])
        feature_values = values[feature_cols]

        rows = []
        for feature, shap_val in zip(feature_cols, shap_value):
            impact_pct = (np.exp(shap_val) - 1) * 100
            
            rows.append({
                "feature": feature,
                "feature_description": FEATURE_DESCRIPTIONS[feature],
                "feature_value": feature_values[feature],
                "impact_percent": round(impact_pct, 2),
                "direction": "increase" if impact_pct > 0 else "decrease"
            })

        explanation_df = pd.DataFrame(rows)
        explanation_df["abs_impact"] = explanation_df["impact_percent"].abs()
        explanation_df = explanation_df.sort_values("abs_impact", ascending=False)
        records = explanation_df.head(first_n).to_dict(orient='records')

        explanation = get_openai_explanation(hri_prediction, risk, records, openai_api_key)
        explanations.append(explanation)

    out_df[EXPLANATIONS_COLUMN] = explanations
    return out_df


def prepare_predictions_results(predictions_with_exp: pd.DataFrame,
                                region_codes: pd.DataFrame
                                ) -> pd.DataFrame:

    out_df = predictions_with_exp.copy()
    timestamp = datetime.now(timezone.utc).isoformat()
    out_df[CREATED_AT_COLUMN] = timestamp
    out_df = out_df.merge(region_codes, how="left", on=[GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS])[FINAL_COLUMNS]

    out_df[COUNTRY_COLUMN] = COUNTRY

    out_df = out_df.rename(columns= {
        GLOBAL_STATE_FIPS: STATE_COLUMN,
        GLOBAL_CMUN: CITY_COLUMN,
        Y_PRED_COLUMN: HRI_PREDICTION_COLUMN,
        HW_KERNEL_LAG_0: IS_HW_COLUMN
    })

    return out_df


def main() -> None:
    args = parse_args()

    region_codes_folder_path = get_parameter_folder(args.input_geographic_data_folder, args.parameter_to_analyze)
    region_codes = concat_parameter_files(region_codes_folder_path, sep=",", dtype={GLOBAL_CMUN: str})
    inference_df = load_dataset(args.inference_data)
    
    print("Loading model for inference...")
    model_path = Path(args.model_folder) / args.model_name
    pipe = BoostingPipeline.load(model_path)
    print("Model loaded.")
    print("---"*50)
    print("Predicting...")
    preds = pipe.predict(inference_df)
    print("Prediction finished.")

    print("Generating explainability...")
    predictions_with_exp = generate_model_explainability(pipe, preds, inference_df)
    print("Explainability generated.")

    print("Preparing results...")
    out_df = prepare_predictions_results(predictions_with_exp, region_codes)
    persist_dataframe(out_df, args.output_predictions_file)
    print("Results saved successfully.")


if __name__ == "__main__":
    main()