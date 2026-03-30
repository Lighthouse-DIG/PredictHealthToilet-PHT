import argparse
from pathlib import Path

from api.token import retrieve_access_token
from schemas.explanations import Language
from translator.translator import translate_explainability_texts
from storage.reader import read_internal_pandas
from api.population_dehydration import register_population_dehydration
from api.exceptions.custom_exception import AlreadyDefinedException
from schemas.population_dehydration import PopulationDehydrationOutput

TRANSLATION_LANGUAGES = [
    Language.ENGLISH,
    Language.CATALAN,
    Language.SPANISH
]

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("register_inference_in_bbdd")

    parser.add_argument("--wsc_api_token_response", type=str, required=True, help="Path to the generated WSC API token for this session.")
    parser.add_argument("--poblational_dehydration_predictions_file", type=str, required=True, help="Path to the file of the poblational dehydration predictions.")
    return parser.parse_args()

def main():
    args = parse_args()
    
    # Cargar token de acceso a WSC API
    api_token = retrieve_access_token(args.wsc_api_token_response)
    
    # Cargar datos de entrada desde el archivo JSON proporcionado
    poblational_dehydration_predictions = read_internal_pandas(
        Path(args.poblational_dehydration_predictions_file), dtype={"state": str, "city": str}
    )
    poblational_dehydration_predictions["state"] = poblational_dehydration_predictions["state"].str.zfill(2)
    poblational_dehydration_predictions["city"] = poblational_dehydration_predictions["city"].str.zfill(3)
    
    for _, row in poblational_dehydration_predictions.iterrows():
        row_data = row.to_dict()
        explainability_translations = translate_explainability_texts(
            explainability_text=row_data.pop("explanations", None),
            translation_languages=TRANSLATION_LANGUAGES
        )
        population_dehydration_output = PopulationDehydrationOutput.model_validate(row_data)
        population_dehydration_output.explanations = explainability_translations
        try:
            register_population_dehydration(population_dehydration_output, api_token)
        except AlreadyDefinedException as e:
            print(
                f"Population dehydration for country {population_dehydration_output.country}, state {population_dehydration_output.state} and city {population_dehydration_output.city} already registered: {e}. "
                "Skipping population dehydration registration."
            )
        except Exception as e:
            print(f"Error registering population dehydration for country {population_dehydration_output.country}, state {population_dehydration_output.state} and city {population_dehydration_output.city}: {e}")

if __name__ == "__main__":
    main()