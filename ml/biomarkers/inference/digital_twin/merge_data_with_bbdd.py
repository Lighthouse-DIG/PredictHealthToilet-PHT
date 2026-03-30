import argparse
import pandas as pd
from pydantic import BaseModel
from datetime import datetime, timedelta, timezone

from api.token import retrieve_access_token
from storage.writer import write_internal_json_dhsm
from digital_twin.get_user_info_from_bbdd import (
    UserAnalyticsBBDDInfoFetcher
)
from column_utils import (
    ACTIVITY_LEVEL, CAFFEINE_LEVEL, HEAVY_SWEATING, 
    ALCOHOL_CONSUMPTION, DIGESTIVE_SYMPTOMS, FEVER,
    DIZZINESS, ENERGY_LEVEL, VOLUME, USG, CONDUCTIVITY,
    CREATED_AT_TIMESTAMP, USER_ID, URINE_ID
)
from schemas.user_profile import ActivityLevel, CaffeineLevel
from schemas.hydration_state_sm import (
    ProfileInputsDHS,
    BiomarkersInputsDHS,
    LastStateInputsDHS
)
from schemas.hydration_state_recommendation import (
    ProfileRecommendationVars, 
    ClinicalHistoryRecommendationVars,
    WeatherRecommendationVars
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("merge_data_with_bbdd")

    parser.add_argument("--wsc_api_token_response", type=str, required=True, help="Path to the generated WSC API token for this session.")
    parser.add_argument("--inference_urine_data_file", type=str, required=True, help="Path to urine inference dataframe file.")
    parser.add_argument("--dehydration_state_output_data_file", type=str, required=True, help="Path to the final merged dataframe to produce dehydration state.")
    parser.add_argument("--recommendation_output_data_file", type=str, required=True, help="Path to the final merged dataframe to produce hydration recommendation.")
    return parser.parse_args()


def transform_pydantic_list_to_dataframe(basemodel_list: list[BaseModel]):
    return pd.DataFrame([b.model_dump() for b in basemodel_list])


def merge_urine_data_with_bbdd(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher, actual_urine_data: pd.DataFrame) -> pd.DataFrame:
    user_data = user_bbdd_fetcher.get_user_urine_info_from_wsc_api()
    if len(user_data) == 0:
        return actual_urine_data
    
    bbdd_urine_data_df = transform_pydantic_list_to_dataframe(user_data)
    
    # Apply filter to get urine data and profile data separately
    return pd.concat([bbdd_urine_data_df, actual_urine_data])


def process_urine_data(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher, actual_urine_data: pd.DataFrame) -> BiomarkersInputsDHS:
    df = merge_urine_data_with_bbdd(user_bbdd_fetcher, actual_urine_data)
    df[CREATED_AT_TIMESTAMP] = pd.to_datetime(df[CREATED_AT_TIMESTAMP], utc=True)

    #now = datetime.now(timezone.utc)
    #time_24h = now - timedelta(hours=24)

    # ----------- _24h columns ----------
    # CASE: If there is no data or only urinations in the last 24h, return empty list
    #       (since volume cannot be computed until 24h have elapsed)
    """if df.empty or df[CREATED_AT_TIMESTAMP].min() > time_24h:
        volumen_24h = 0.0
        volumen_72h = 0.0
    else:
        mask_24h = df[CREATED_AT_TIMESTAMP] >= time_24h
        volumen_24h = df.loc[mask_24h, VOLUME].sum()
        volumen_72h = df[VOLUME].sum()"""

    # ----------- _72h columns ----------
    #volumen_72h = df[VOLUME].sum()
    usg_72h = df[USG].tolist()
    conductividad_72h = df[CONDUCTIVITY].tolist()

    # Simple values
    df_sorted = df.sort_values(CREATED_AT_TIMESTAMP)
    last_row = df_sorted.iloc[-1]

    return BiomarkersInputsDHS(
        #volumen_24h = volumen_24h,
        #volumen_72h = volumen_72h,
        actual_usg = last_row[USG],
        usg_72h = usg_72h,
        actual_conductividad = last_row[CONDUCTIVITY],
        conductividad_72h = conductividad_72h,
    )

def process_profile_dehydration_state_data(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher) -> ProfileInputsDHS:
    profile_data = user_bbdd_fetcher.get_user_profile_info_from_wsc_api()
    if len(profile_data) == 0:
        return ProfileInputsDHS()
    
    profile_data_df = transform_pydantic_list_to_dataframe(profile_data)
    profile_data_df[CREATED_AT_TIMESTAMP] = pd.to_datetime(profile_data_df[CREATED_AT_TIMESTAMP], utc=True)

    now = datetime.now(timezone.utc)
    time_24h = now - timedelta(hours=24)
    mask_24h = profile_data_df[CREATED_AT_TIMESTAMP] >= time_24h

    return ProfileInputsDHS(
        profile_mareos_24h = profile_data_df.loc[mask_24h, DIZZINESS].tolist(),
        profile_mareos_72h = profile_data_df[DIZZINESS].tolist(),
        profile_nivel_energia_72h = profile_data_df[ENERGY_LEVEL].tolist(),
    )

def process_profile_recommendation_data(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher) -> ProfileRecommendationVars:
    profile_data = user_bbdd_fetcher.get_user_profile_info_from_wsc_api()
    if len(profile_data) == 0:
        return ProfileRecommendationVars()
    
    profile_data_df = transform_pydantic_list_to_dataframe(profile_data)
    profile_data_df[CREATED_AT_TIMESTAMP] = pd.to_datetime(profile_data_df[CREATED_AT_TIMESTAMP], utc=True)

    now = datetime.now(timezone.utc)
    time_24h = now - timedelta(hours=24)
    time_48h = now - timedelta(hours=48)
    mask_24h = profile_data_df[CREATED_AT_TIMESTAMP] >= time_24h
    mask_48h = profile_data_df[CREATED_AT_TIMESTAMP] >= time_48h

    activity_level_24h = profile_data_df.loc[mask_24h, ACTIVITY_LEVEL]
    caffeine_level_24h = profile_data_df.loc[mask_24h, CAFFEINE_LEVEL]

    return ProfileRecommendationVars(
        profile_activity_level_24h = int(activity_level_24h.max()) if not activity_level_24h.empty else ActivityLevel.ACTIVITY_LOW,
        profile_caffeine_level_24h = int(caffeine_level_24h.max()) if not caffeine_level_24h.empty else CaffeineLevel.CAFFEINE_LOW,
        profile_heavy_sweating_24h = bool(profile_data_df.loc[mask_24h, HEAVY_SWEATING].any()),
        profile_alcohol_24h = bool(profile_data_df.loc[mask_24h, ALCOHOL_CONSUMPTION].any()),
        profile_vomit_diarrhea_48h = bool(profile_data_df.loc[mask_48h, DIGESTIVE_SYMPTOMS].any()),
        profile_fever_48h = bool(profile_data_df.loc[mask_48h, FEVER].any()),
    )

def process_clinical_history_data(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher) -> ClinicalHistoryRecommendationVars:
    clinical_history_data = user_bbdd_fetcher.get_user_clinical_history_from_wsc_api()
    
    if clinical_history_data is None:
        return ClinicalHistoryRecommendationVars()
    
    return ClinicalHistoryRecommendationVars(
        clinical_history_diabetes = clinical_history_data.isDiabetic,
        clinical_history_heart_disease = clinical_history_data.hasHeartDisease,
        clinical_history_diuretics = clinical_history_data.takesDiuretics,
        clinical_history_sglt2_inhibitor = clinical_history_data.takesSglt2Inhibitors,
    )

def process_weather_data(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher) -> WeatherRecommendationVars:
    weather_data = user_bbdd_fetcher.get_weather_info_from_wsc_api()
    if weather_data is None:
        return WeatherRecommendationVars()
    
    return WeatherRecommendationVars(
        weather_is_heat_wave = weather_data.isHeatWave
    )

def process_last_hydration_state_data(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher) -> LastStateInputsDHS:
    hydration_state_data = user_bbdd_fetcher.get_last_hydration_state_from_wsc_api()
    if hydration_state_data is None:
        return LastStateInputsDHS()
    
    return LastStateInputsDHS(
        last_hydration_state = hydration_state_data.state
    )

def merge_all_dehydration_state_data(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher, actual_urine_data: pd.DataFrame) -> dict:
    urine_data_processed = process_urine_data(user_bbdd_fetcher, actual_urine_data)
    profile_data_processed = process_profile_dehydration_state_data(user_bbdd_fetcher)
    last_hydration_state_data_processed = process_last_hydration_state_data(user_bbdd_fetcher)

    combined_data = {
        **urine_data_processed.model_dump(), 
        **profile_data_processed.model_dump(), 
        **last_hydration_state_data_processed.model_dump()
    }

    return combined_data

def merge_all_recommendation_data(user_bbdd_fetcher: UserAnalyticsBBDDInfoFetcher) -> dict:
    profile_data_processed = process_profile_recommendation_data(user_bbdd_fetcher)
    clinical_history_data_processed = process_clinical_history_data(user_bbdd_fetcher)
    weather_data_processed = process_weather_data(user_bbdd_fetcher)

    combined_data = {
        **profile_data_processed.model_dump(), 
        **clinical_history_data_processed.model_dump(), 
        **weather_data_processed.model_dump()
    }

    return combined_data

def preprocess_all_users_data(actual_urine_data: pd.DataFrame, api_token: str) -> tuple[list[dict], list[dict]]:
    # Assuming user_id is in a column named 'user_id' in the dataframe
    all_users_dehydration_state_data = []
    all_users_recommendation_data = []

    user_list = actual_urine_data[USER_ID].unique()
    for external_user_id in user_list:
        user_bbdd_fetcher = UserAnalyticsBBDDInfoFetcher(user_id=external_user_id, api_token=api_token)
        
        merged_recommendation_data = merge_all_recommendation_data(user_bbdd_fetcher)
        merged_recommendation_data[USER_ID] = external_user_id  # Add user ID to the final dict

        # CASE: User has two or more urinations between inferences (VERY RARE CASE)
        # SOLUTION: To avoid errors, analyze each urine cumulatively,
        #           as if they occurred at different times
        actual_urine_user_data = actual_urine_data[actual_urine_data[USER_ID] == external_user_id]

        for accumulative_index in range(len(actual_urine_user_data)):
            urine_user_data_to_analyze = actual_urine_user_data.iloc[:accumulative_index + 1]

            try:
                merged_dehydration_state_data = merge_all_dehydration_state_data(user_bbdd_fetcher, urine_user_data_to_analyze)
            except Exception as e:
                print(f"Error processing data for user {external_user_id} with urine data up to index {accumulative_index}: {e}")
                continue

            merged_dehydration_state_data[USER_ID] = external_user_id  # Add user ID to the final dict

            # Add related urine ID
            urine_id = urine_user_data_to_analyze[URINE_ID].iloc[-1]
            merged_dehydration_state_data[URINE_ID] = urine_id
            merged_recommendation_data_with_urine_id = {**merged_recommendation_data, URINE_ID: urine_id}

            all_users_dehydration_state_data.append(merged_dehydration_state_data)
            all_users_recommendation_data.append(merged_recommendation_data_with_urine_id)
    
    return all_users_dehydration_state_data, all_users_recommendation_data


def main():
    args = parse_args()

    # Load access token for the WSC API
    api_token = retrieve_access_token(args.wsc_api_token_response)

    # Load urine data from the provided file
    actual_urine_data = pd.read_csv(args.inference_urine_data_file)

    all_users_dehydration_state_data, all_users_recommendation_data = preprocess_all_users_data(
        actual_urine_data=actual_urine_data,
        api_token = api_token
    )

    # Save combined data to a JSON file
    write_internal_json_dhsm(all_users_dehydration_state_data, args.dehydration_state_output_data_file)
    write_internal_json_dhsm(all_users_recommendation_data, args.recommendation_output_data_file)


if __name__ == "__main__":
    main()
