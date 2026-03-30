import argparse
from pathlib import Path

from digital_twin.state_machine.hydration_state_sm import HidratacionSM
from digital_twin.state_machine.recommendation import build_recommendation
from translator.translator import translate_dehydration_state_texts
from schemas.dehydration_state import DehydrationStateOutput
from schemas.hydration_state_sm import DHSVariables, Thresholds, States
from schemas.hydration_state_recommendation import RecommendationVariables
from storage.reader import read_internal_json_dhsm
from storage.writer import write_internal_json_dhsm
from column_utils import USER_ID
from schemas.explanations import Language
import digital_twin.state_machine.explainability as sm_explain

sm = HidratacionSM()

LANGUAGES = [Language.SPANISH, Language.ENGLISH, Language.CATALAN]

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("sm_inference")

    parser.add_argument("--dehydration_state_input_data_file", type=str, required=True, help="Path to the final merged dataframe to produce dehydration state")
    parser.add_argument("--recommendation_input_data_file", type=str, required=True, help="Path to the final merged dataframe to produce recommendations.")
    parser.add_argument("--dehydration_state_output_predictions_file", type=str, required=True, help="Path to the state machine prediction results.")
    return parser.parse_args()


def get_actual_hydration_state(
    updated_hydration_state: dict[str, States], user_dehydration_state_inputs: dict, 
    user_recommendation_inputs: dict, thresholds: Thresholds, translation_languages: list[Language]
) -> DehydrationStateOutput:
    patient_id = user_dehydration_state_inputs[USER_ID]
    dhs_variables = DHSVariables.model_validate(user_dehydration_state_inputs)
    
    if patient_id in updated_hydration_state:
        initial_state_id = f"E{int(updated_hydration_state[patient_id])}"
    else:
        initial_state_id = f"E{int(dhs_variables.last_hydration_state)}"
    
    sm.current_state = getattr(sm, initial_state_id)
    sm.evaluate(dhs_variables, thresholds)

    print(f"State machine evaluation completed with initial state {initial_state_id} to current state {sm.current_state.id}")

    # Build explainability based on the new state and the input variables
    explainability = sm_explain.one_line_explanation(initial_state_id, sm.current_state.id, dhs_variables, thresholds)
    print(f"Explainability generated sucessfully...")

    # Build recommendation variables based on the user recommendation inputs and the new hydration state
    rec_variables = RecommendationVariables.model_validate(user_recommendation_inputs)
    rec_variables.actual_hydration_state = sm.current_state_value
    recommendation = build_recommendation(rec_variables)
    print("Recommendation generated successfully...")

    all_explanations = translate_dehydration_state_texts(
        explainability, recommendation, translation_languages=translation_languages
    )
    
    return DehydrationStateOutput(
        id=dhs_variables.urineId,
        patientId=patient_id,
        state=sm.current_state_value,
        explanations=all_explanations
    )


def main():
    args = parse_args()
    
    # Load thresholds from the provided JSON file
    thresholds = Thresholds()
    
    # Load input data from the provided JSON file
    user_dehydration_state_data = read_internal_json_dhsm(args.dehydration_state_input_data_file)
    user_recommendation_data = read_internal_json_dhsm(args.recommendation_input_data_file)

    # In case of more than one urine of same user in 30 min, we save the changes in their 
    # dehydration state to follow their changes
    updated_hydration_state = {}
    dehydration_state_result = []
    for user_dehydration_state_inputs, user_recommendation_inputs in zip(user_dehydration_state_data, user_recommendation_data):
        try:
            hydration_state = get_actual_hydration_state(
                updated_hydration_state, user_dehydration_state_inputs, 
                user_recommendation_inputs, thresholds, translation_languages=LANGUAGES
            )
        except Exception as e:
            print(f"Error processing dehydration state for patient {user_dehydration_state_inputs.get('patientId', 'Unknown')} with urine ID {user_dehydration_state_inputs.get('urineId', 'Unknown')}: {e}")
            continue

        updated_hydration_state[hydration_state.patientId] = hydration_state.state

        print(f"Dehydration state for patient {hydration_state.patientId} with urine ID {hydration_state.id} processed successfully: {hydration_state}")
        dehydration_state_result.append(hydration_state.model_dump())

    dehydration_state_output_path = Path(args.dehydration_state_output_predictions_file)
    dehydration_state_output_path.parent.mkdir(parents=True, exist_ok=True)
    write_internal_json_dhsm(dehydration_state_result, dehydration_state_output_path)


if __name__ == "__main__":
    main()
