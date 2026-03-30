import argparse
from pathlib import Path
import shutil

from api.token import retrieve_access_token
from storage.reader import read_internal_pandas, read_internal_json_dhsm
from api.biomarkers import register_biomarkers
from api.dehydration_state import register_dehydration_state
from api.exceptions.custom_exception import AlreadyDefinedException
from schemas.dehydration_state import DehydrationStateOutput
from schemas.biomarkers import BiomarkerOutput
from column_utils import (
    URINE_ID, USER_ID, FILENAME_COLUMN, 
    URINE_FOLDER, PROCESSED_FOLDER
)

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("register_inference_in_bbdd")

    parser.add_argument("--wsc_api_token_response", type=str, required=True, help="Path to the generated WSC API token for this session.")
    parser.add_argument("--biomarkers_predictions_file", type=str, required=True, help="Path to the file of the biomarkers predictions.")
    parser.add_argument("--dehydration_state_output_predictions_file", type=str, required=True, help="Path to digital twin state machine output data file.")
    parser.add_argument("--blob_storage_output_folder", type=str, required=True, help="Path to the folder in blob storage where output files are stored.")
    return parser.parse_args()

def move_file_to_processed_folder(blob_storage_output_folder: Path, filename: str):
        output_ref_urine_folder = blob_storage_output_folder / URINE_FOLDER
        output_processed_folder = blob_storage_output_folder / PROCESSED_FOLDER
        output_processed_folder.mkdir(parents=True, exist_ok=True)

        src_path = output_ref_urine_folder / filename
        dest_path = output_processed_folder / filename
        shutil.move(src_path, dest_path)

def main():
    args = parse_args()
    
    # Load access token for the WSC API
    api_token = retrieve_access_token(args.wsc_api_token_response)
    
    # Load input data from the provided JSON file
    biomarker_predictions = read_internal_pandas(Path(args.biomarkers_predictions_file))
    dehydration_state_outputs = read_internal_json_dhsm(args.dehydration_state_output_predictions_file)
    blob_storage_output_folder = Path(args.blob_storage_output_folder)

    # 1. Move files with missing patientId to the processed folder and skip their registration
    empty_patient_predictions = biomarker_predictions[
        (biomarker_predictions[USER_ID] == "") |
        (biomarker_predictions[USER_ID].isna())
    ]

    for _, row in empty_patient_predictions.iterrows():
        print(f"Skipping biomarker prediction with missing patientId: {row.to_dict()}")
        filename = row[FILENAME_COLUMN]
        move_file_to_processed_folder(blob_storage_output_folder, filename)
    
    # 2. For each dehydration state output, find the corresponding biomarker predictions and register both in the database
    for dehydration_state in dehydration_state_outputs:
        dehydration_state_output = DehydrationStateOutput.model_validate(dehydration_state)

        actual_urine_biomarker_predictions = biomarker_predictions[
            (biomarker_predictions[URINE_ID] == dehydration_state_output.id) &
            (biomarker_predictions[USER_ID] == dehydration_state_output.patientId)
        ].iloc[0].to_dict()
        
        filename = actual_urine_biomarker_predictions.pop(FILENAME_COLUMN, None)
        
        try:
            biomarker_output = BiomarkerOutput.model_validate(actual_urine_biomarker_predictions)
            register_biomarkers(biomarker_output, api_token)
        except AlreadyDefinedException as e:
            print(
                f"Biomarkers for patient {actual_urine_biomarker_predictions.get('patientId', 'Unknown')} with urine ID {actual_urine_biomarker_predictions.get('urineId', 'Unknown')} already registered: {e}. "
                "Skipping biomarker registration and proceeding to dehydration state registration."
            )
        except Exception as e:
            print(f"Error registering biomarkers for patient {actual_urine_biomarker_predictions.get('patientId', 'Unknown')} with urine ID {actual_urine_biomarker_predictions.get('urineId', 'Unknown')}: {e}")
            continue

        try:
            register_dehydration_state(dehydration_state_output, api_token)
            print(f"Dehydration state for patient {dehydration_state_output.patientId} with urine ID {dehydration_state_output.id} registered successfully.")
        except AlreadyDefinedException as e:
            print(f"Dehydration state for patient {dehydration_state_output.patientId} with urine ID {dehydration_state_output.id} already registered: {e}. Skipping registration.")
        except Exception as e:
            print(f"Error registering dehydration state for patient {dehydration_state_output.patientId} with urine ID {dehydration_state_output.id}: {e}")
            continue

        move_file_to_processed_folder(blob_storage_output_folder, filename)
    
if __name__ == "__main__":
    main()
