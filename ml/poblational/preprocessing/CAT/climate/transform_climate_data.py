import argparse
from pathlib import Path
import pandas as pd
import polars as pl

from storage.writer import write_pandas_df
from storage.reader import get_parameter_folder, concat_parameter_files, read_internal_pandas, str2bool
from .column_utils import (
    STATE_FIPS, COUNTY_FIPS, STATION_CODE,
    YEAR_COLUMN, WEEK_COLUMN,
    DATE_COLUMN,
    CLIMATE_VARIABLE_NAME_COLUMN, CLIMATE_VARIABLE_VALUE_COLUMN,
    CLIMATOLOGICAL_CAT_COLUMNS,
    HW_P95_COLUMN, HW_P90_COLUMN, GROUP_ID_COLUMN, CONSEC_DAYS_COLUMN,
    MAX_TEMP_HEAT_DAYS_P90_COLUMN, MAX_TEMP_HEAT_DAYS_P95_COLUMN, IS_HW_COLUMN,
    TMAX_COLUMN, TMEAN_COLUMN, TMIN_COLUMN,
    RH_COLUMN,
    GLOBAL_TMAX_COLUMN, GLOBAL_TMIN_COLUMN, GLOBAL_RH_COLUMN,
    read_climate_columns
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_climate_data_folder", type=str, required=True, help="Path to the climate data.")
    parser.add_argument("--climate_parameter_to_analyze", type=str, required=True, help="Name of the climate parameter to analyze.")
    parser.add_argument("--weather_station_codes_table", type=str, required=True, help="Path to the weather_station_codes file.")
    parser.add_argument("--perform_prefilter", type=str2bool, default=False, help="Activate column prefiltering to accelerate merging")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the climate dataframe.")
    return parser.parse_args()

#############################

def format_columns(climate_data: pd.DataFrame) -> pd.DataFrame:

    print("Formatting column to numeric...")
    climate_data[CLIMATE_VARIABLE_VALUE_COLUMN] = pd.to_numeric(climate_data[CLIMATE_VARIABLE_VALUE_COLUMN].str.replace(",", "."), errors="coerce")

    print("Formatting date column...")
    climate_data[DATE_COLUMN] = pd.to_datetime(climate_data[DATE_COLUMN], format='mixed')

    print("Columns formatted correctly.")
    return climate_data


def pivot_climate_table(climate_data: pd.DataFrame) -> pd.DataFrame:

    climate_data = climate_data[climate_data[CLIMATE_VARIABLE_NAME_COLUMN].isin(CLIMATOLOGICAL_CAT_COLUMNS)].copy()

    print("Pivoting climate table...")
    climate_data=\
    climate_data.pivot_table(index=[STATION_CODE, DATE_COLUMN],
                        columns=CLIMATE_VARIABLE_NAME_COLUMN,
                        values=CLIMATE_VARIABLE_VALUE_COLUMN,
                        aggfunc='mean',
                        fill_value=0
                        ).reset_index().rename_axis(None, axis=1).sort_values(by=DATE_COLUMN)
    
    print("Pivot table generation completed.")
    return climate_data


def merge_climate_by_station_and_location(climate_data: pd.DataFrame, weather_station_data: pd.DataFrame) -> pd.DataFrame:

    print("Merging tables...")
    climate_data = weather_station_data.merge(climate_data, on=STATION_CODE, how='inner')
    print("Tables merged successfully.")
    return climate_data


def calculate_tmean(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Calculating mean temperature...")
    climate_data[TMEAN_COLUMN] = (climate_data[TMAX_COLUMN] + climate_data[TMIN_COLUMN]) / 2
    print("Calculation finished.")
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

def rename_columns_to_global(climate_data: pd.DataFrame) -> pd.DataFrame:

    climate_data=\
    climate_data.rename(columns={
        RH_COLUMN: GLOBAL_RH_COLUMN,
        TMAX_COLUMN: GLOBAL_TMAX_COLUMN,
        TMIN_COLUMN: GLOBAL_TMIN_COLUMN
    })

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

    climate_parameter_to_analyze = args.climate_parameter_to_analyze 
    climate_folder_path = get_parameter_folder(args.input_climate_data_folder, climate_parameter_to_analyze)
    climate_data = concat_parameter_files(climate_folder_path, quotechar=None)

    weather_station_codes = read_internal_pandas(Path(args.weather_station_codes_table), sep=",")

    climate_data = format_columns(climate_data)
    climate_data = pivot_climate_table(climate_data)
    climate_data = merge_climate_by_station_and_location(climate_data, weather_station_codes)

    climate_data = wave_heat_checker(climate_data)
    climate_data = calculate_tmean(climate_data)
    climate_data = weekly_climate_data(climate_data)
    climate_data = create_year_column(climate_data)
    climate_data = rename_columns_to_global(climate_data)

    if args.perform_prefilter:
        climate_data = filter_climate_data(climate_data, climate_parameter_to_analyze)

    write_pandas_df(climate_data, Path(args.output_file))
    

if __name__ == "__main__":
    main()