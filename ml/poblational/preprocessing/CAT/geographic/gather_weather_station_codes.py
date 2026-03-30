import argparse
from pathlib import Path
import pandas as pd

from storage.writer import write_pandas_df
from storage.reader import get_parameter_folder, concat_parameter_files, read_internal_pandas
from .column_utils import (STATE_FIPS, COUNTY_FIPS,
                           CPRO, CODI_PROVINCIA, CODI_COMARCA_WEATHER,
                           read_geographic_columns
                           )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_geographic_data_folder", type=str, required=True, help="Path to the geographic data.")
    parser.add_argument("--weather_parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze (subfolder of geographic data).")
    parser.add_argument("--cat_geo_codes_table", type=str, required=True, help="Path to the cat_geo_codes file.")
    
    parser.add_argument("--output_file", type=str, required=True, help="Path to the weather station codes dataframe.")
    return parser.parse_args()


def prepare_station_codes_data(territorial_divisions: pd.DataFrame,
                               weather_stations: pd.DataFrame
                               ) -> pd.DataFrame:

    weather_station_codes = weather_stations[weather_stations[CODI_PROVINCIA].isin(territorial_divisions[STATE_FIPS].unique())]

    weather_station_codes = weather_station_codes.rename(columns= {
        CODI_PROVINCIA: STATE_FIPS,
        CODI_COMARCA_WEATHER: COUNTY_FIPS
    })

    return weather_station_codes

def filter_weather_stations_data(weather_station_data: pd.DataFrame, 
                                 parameter_to_analyze: str
                                 ) -> pd.DataFrame:
    print("Filtering columns...")
    expected_columns = read_geographic_columns(parameter_to_analyze)
    missing_columns = set(expected_columns) - set(weather_station_data.columns)
    if missing_columns:
        raise ValueError(f"Missing expected columns {missing_columns} in data for parameter {parameter_to_analyze}")
    print("Data columns filtered.")
    return weather_station_data[expected_columns]


def main():
    args = parse_args()

    weather_parameter_to_analyze = args.weather_parameter_to_analyze

    weather_folder_path = get_parameter_folder(args.input_geographic_data_folder, weather_parameter_to_analyze)
    weather_stations = concat_parameter_files(weather_folder_path, quotechar=None)

    territorial_divisions = read_internal_pandas(Path(args.cat_geo_codes_table), sep=",")

    weather_station_codes = prepare_station_codes_data(territorial_divisions, weather_stations)
    weather_station_codes = filter_weather_stations_data(weather_station_codes, weather_parameter_to_analyze)

    write_pandas_df(weather_station_codes, args.output_file)
    
    
if __name__ == "__main__":
    main()