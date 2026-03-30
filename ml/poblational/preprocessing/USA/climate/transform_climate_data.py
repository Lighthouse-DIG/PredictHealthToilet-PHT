import argparse
from pathlib import Path
import pandas as pd
import polars as pl
import numpy as np

from storage.writer import write_pandas_df
from storage.reader import get_parameter_folder, concat_parameter_files, str2bool
from .column_utils import (
    STATE_FIPS, COUNTY_FIPS,
    YEAR_COLUMN, WEEK_COLUMN,
    DATE_COLUMN, DAY_OF_YEAR_DATE_COLUMN,
    HW_P95_COLUMN, HW_P90_COLUMN, GROUP_ID_COLUMN, MAX_TEMP_HEAT_DAYS_P90_COLUMN, 
    MAX_TEMP_HEAT_DAYS_P95_COLUMN, CONSEC_DAYS_COLUMN, IS_HW_COLUMN,
    TMAX_COLUMN, TMEAN_COLUMN, TMIN_COLUMN,
    VP_SAT_COLUMN, VP_COLUMN, RH_COLUMN,
    read_climate_columns
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_climate_data_folder", type=str, required=True, help="Path to the data.")
    parser.add_argument("--parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze.")
    parser.add_argument("--perform_prefilter", type=str2bool, default=False, help="Activate column prefiltering to accelerate merging")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the climate dataframe.")
    return parser.parse_args()


def format_date_column(climate_data: pd.DataFrame) -> pd.DataFrame:

    print("Formatting date columns...")
    climate_data[DATE_COLUMN] = pd.to_datetime(climate_data[YEAR_COLUMN].astype(str) + climate_data[DAY_OF_YEAR_DATE_COLUMN].astype(str),
                                          format="%Y%j"
                                          )

    
    print("Date columns formatted correctly.")
    return climate_data

def clean_bad_formatted_columns(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Cleaning column names...")
    # Simplify column only taking the first part wich contains parameter name (discarding units description)    
    climate_data.columns = [col.split(' ')[0] for col in climate_data.columns]
    print("Column names cleaned.")
    return climate_data


def wave_heat_checker(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Checking for heat waves...")
    # Se calcula el percentil 95 del historico de temperaturas máximas
    hw_p90 = climate_data[(climate_data[DATE_COLUMN].dt.month).isin([7,8])].groupby(by=COUNTY_FIPS)[TMAX_COLUMN].quantile(0.90)
    hw_p95 = climate_data[(climate_data[DATE_COLUMN].dt.month).isin([7,8])].groupby(by=COUNTY_FIPS)[TMAX_COLUMN].quantile(0.95)
    
    climate_data = climate_data\
        .merge(hw_p90.rename(HW_P90_COLUMN), on=COUNTY_FIPS)
    climate_data[MAX_TEMP_HEAT_DAYS_P90_COLUMN] = climate_data[TMAX_COLUMN] > climate_data[HW_P90_COLUMN]
    
    climate_data = climate_data\
        .merge(hw_p95.rename(HW_P95_COLUMN), on=COUNTY_FIPS)\

    climate_data[MAX_TEMP_HEAT_DAYS_P95_COLUMN] = climate_data[TMAX_COLUMN] > climate_data[HW_P95_COLUMN]

    # Ordenamos para dar paso al cumsum y la cuenta sea ordenada
    climate_data.sort_values(by=[STATE_FIPS, COUNTY_FIPS, DATE_COLUMN], inplace=True)
    climate_data[GROUP_ID_COLUMN] = (climate_data[MAX_TEMP_HEAT_DAYS_P95_COLUMN] != climate_data[MAX_TEMP_HEAT_DAYS_P95_COLUMN].shift()).cumsum()

    climate_data[CONSEC_DAYS_COLUMN] = (climate_data.groupby([STATE_FIPS, COUNTY_FIPS, GROUP_ID_COLUMN]).cumcount() + 1)
    # Se marca como ola de calor aquellos periodos con 3 o más días con temperaturas mayores o iguales al p95 calculado
    climate_data[IS_HW_COLUMN] = (climate_data[MAX_TEMP_HEAT_DAYS_P95_COLUMN]) & (climate_data[CONSEC_DAYS_COLUMN] >= 3)
    print("Data checked.")
    return climate_data


def calculate_tmean(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Calculating mean temperature...")
    climate_data[TMEAN_COLUMN] = (climate_data[TMAX_COLUMN] + climate_data[TMIN_COLUMN]) / 2
    print("Calculation finished.")
    return climate_data


def calculate_rh(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Calculating relative humidity...")
    climate_data[VP_SAT_COLUMN] = 611.2 * np.exp((17.67 * climate_data[TMEAN_COLUMN]) / (climate_data[TMEAN_COLUMN] + 243.5))
    climate_data[RH_COLUMN] = ((climate_data[VP_COLUMN] / climate_data[VP_SAT_COLUMN]) * 100).clip(0, 100)
    print("Calculation finished.")
    return climate_data


def weekly_climate_data(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Transforming data to weekly frequency...")
    
    climate_pl = pl.from_pandas(climate_data)
    
    climate_pl = climate_pl.with_columns(
        pl.col(DATE_COLUMN).cast(pl.Date)
    )
    
    climate_pl = climate_pl.group_by_dynamic(
        DATE_COLUMN,
        every="1w",
        period="1w",
        by=[STATE_FIPS, COUNTY_FIPS],
        closed="left"
    ).agg([
        pl.col(TMAX_COLUMN).mean(),
        pl.col(TMIN_COLUMN).mean(),
        pl.col(TMEAN_COLUMN).mean(),
        pl.col(RH_COLUMN).mean(),
        pl.col(IS_HW_COLUMN).any(),
        pl.col(MAX_TEMP_HEAT_DAYS_P90_COLUMN).sum(),
        pl.col(MAX_TEMP_HEAT_DAYS_P95_COLUMN).sum(),

    ]).rename({DATE_COLUMN: WEEK_COLUMN})
    
    climate_data = climate_pl.to_pandas()
    
    print("Transformation finished.")
    return climate_data


def create_year_column(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Creating year column...")
    climate_data[YEAR_COLUMN] = climate_data[WEEK_COLUMN].dt.year
    print("Year column created.")
    return climate_data


def filter_climate_data(climate_data: pd.DataFrame, 
                        parameter_to_analyze: str
                        ) -> pd.DataFrame:
    print("Filtering columns...")
    expected_columns = read_climate_columns(parameter_to_analyze)
    missing_columns = set(expected_columns) - set(climate_data.columns)
    if missing_columns:
        raise ValueError(f"Missing expected columns {missing_columns} in data for parameter {parameter_to_analyze}")
    print("Data columns filtered.")
    return climate_data[expected_columns]


def main():
    args = parse_args()

    parameter_to_analyze = args.parameter_to_analyze 
    folder_path = get_parameter_folder(args.input_climate_data_folder, parameter_to_analyze)
    climate_data = concat_parameter_files(folder_path, quotechar=None)
    climate_data = format_date_column(climate_data)
    climate_data = clean_bad_formatted_columns(climate_data)
    climate_data = wave_heat_checker(climate_data)
    climate_data = calculate_tmean(climate_data)
    climate_data = calculate_rh(climate_data)
    climate_data = weekly_climate_data(climate_data)
    climate_data = create_year_column(climate_data)
    if args.perform_prefilter:
        climate_data = filter_climate_data(climate_data, parameter_to_analyze)

    write_pandas_df(climate_data, Path(args.output_file))
    

if __name__ == "__main__":
    main()