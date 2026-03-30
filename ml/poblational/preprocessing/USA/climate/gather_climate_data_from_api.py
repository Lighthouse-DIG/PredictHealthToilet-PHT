import argparse
from pathlib import Path
import pandas as pd
import requests
from time import sleep

from storage.writer import write_pandas_df
from storage.reader import get_parameter_folder, concat_parameter_files
from .column_utils import (STATE_FIPS, COUNTY_FIPS, GEOID, COUNTY,
                           DAYMET_VARIABLES, DAYMET_URL_STR, QUERY_PARAMS_VARS, QUERY_PARAMS_TIME,
                           LATITUDE_CENTROID, LONGITUDE_CENTROID, LATITUDE_INTPT, LONGITUDE_INTPT,
                           )

METRICS_FOLDER = "metrics"
METRICS_FILE_NAME = "climate_metrics_{year}.csv"
MAX_RETRIES = 3

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_climate_data_folder", type=str, required=True, help="Path to the data climate folder.")
    parser.add_argument("--parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze.")
    parser.add_argument("--start_year", type=int, required=True, help="Climate data start year")
    parser.add_argument("--end_year", type=int, required=True, help="Climate data end year.")
    parser.add_argument("--output_folder", type=str, required=True, help="Path to the climate metrics folder.")
    return parser.parse_args()


def request_api_information(state_counties_climate_data: pd.DataFrame,
                            row: pd.Series,
                            var_str: str,
                            years_str: str,
                            failed_coordinates: list[tuple[str]]
                            ) -> pd.DataFrame:
    
    coordinate_types = [[row[LATITUDE_CENTROID], row[LONGITUDE_CENTROID]], [row[LATITUDE_INTPT], row[LONGITUDE_INTPT]]]

    for coord_type in coordinate_types:
        curr_url = DAYMET_URL_STR.format(coord_type[0], coord_type[1]) + var_str + years_str

        print("Processing:", curr_url)

        for _ in range(MAX_RETRIES):
            response = requests.get(curr_url)

            if not response.ok:
                print("Could not access the following URL:", curr_url)
                sleep(3)
                
            else:            
                text_str = response.content
                headers = [field for field in text_str.decode().splitlines()[6:][0].split(",")]
                values = [values.split(",") for values in text_str.decode().splitlines()[6:][1:]]

                climate_data = pd.DataFrame(values, columns=headers)
                climate_data[COUNTY_FIPS] = str(row[GEOID])
                climate_data[STATE_FIPS] = str(row[GEOID])[:2]

                state_counties_climate_data = pd.concat([state_counties_climate_data, climate_data], ignore_index=True)
                response.close()

                return state_counties_climate_data
            
    failed_coordinates.append((row[LATITUDE_CENTROID], row[LONGITUDE_CENTROID]))
    return state_counties_climate_data


def get_climate_data(state_county_coordinates: pd.DataFrame,
                     start_year: int,
                     end_year: int
                     ) -> pd.DataFrame:

    # Measured variables
    requested_vars = ",".join(DAYMET_VARIABLES)
    var_str = QUERY_PARAMS_VARS + requested_vars
    # Time variables
    DAYMET_YEARS = [str(year) for year in range(start_year, end_year)]
    requested_years = ",".join(DAYMET_YEARS)
    years_str = QUERY_PARAMS_TIME + requested_years

    state_counties_climate_data = pd.DataFrame()

    failed_coordinates = []

    for _, row in state_county_coordinates.iterrows():    
        state_counties_climate_data = request_api_information(
            state_counties_climate_data,
            row,
            var_str,
            years_str,
            failed_coordinates
        )

        sleep(0.1)

    print("Failed coordinates:")
    print(failed_coordinates)

    return state_counties_climate_data


def main():
    args = parse_args()

    parameter_to_analyze = args.parameter_to_analyze 
    folder_path = get_parameter_folder(args.input_climate_data_folder, parameter_to_analyze)
    state_county_coordinates = concat_parameter_files(folder_path, quotechar=None)
    output_folder_path = Path(args.output_folder)
    metric_output_folder_path = output_folder_path / METRICS_FOLDER

    for year in range(args.start_year, args.end_year):
        output_file_path = metric_output_folder_path / METRICS_FILE_NAME.format(year=year)

        if not output_file_path.exists():
            state_counties_climate_data = get_climate_data(state_county_coordinates= state_county_coordinates,
                                                           start_year= year,
                                                           end_year= (year + 1)
                                                           )

            print(f"Climate dataset extracted with shape {state_counties_climate_data.shape}. Showing top 5 rows:")
            print(f"{state_counties_climate_data.head(5)}")
            
            write_pandas_df(state_counties_climate_data, output_file_path)
    
    
if __name__ == "__main__":
    main()