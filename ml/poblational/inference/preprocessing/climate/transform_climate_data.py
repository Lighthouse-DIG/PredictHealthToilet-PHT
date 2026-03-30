import argparse
from pathlib import Path
import pandas as pd
import polars as pl

from storage.writer import write_pandas_df
from storage.reader import read_internal_pandas, get_parameter_folder, concat_parameter_files
from .column_utils import (
    GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_YEAR,
    STATION_CODE, DATE_COLUMN, GLOBAL_WEEK,
    CLIMATE_VARIABLE_NAME_COLUMN, CLIMATE_VARIABLE_VALUE_COLUMN,
    TMAX_COLUMN, GLOBAL_TMAX_COLUMN, 
    TMIN_COLUMN, GLOBAL_TMIN_COLUMN, 
    RH_COLUMN, GLOBAL_RH_COLUMN,
    GLOBAL_TMEAN_COLUMN,
    GLOBAL_MAX_TEMP_HEAT_DAYS_P90_COLUMN,
    GLOBAL_HW_P90_COLUMN,
    GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN,
    GLOBAL_HW_P95_COLUMN,
    GLOBAL_GROUP_ID_COLUMN,
    GLOBAL_CONSEC_DAYS_COLUMN,
    GLOBAL_IS_HW_COLUMN,
    CLIMATOLOGICAL_CAT_COLUMNS
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_climate_data_folder", type=str, required=True, help="Path to the historic climate data.")
    parser.add_argument("--climate_parameter_to_analyze", type=str, required=True, help="Name of the climate parameter to analyze.")
    parser.add_argument("--weather_station_codes_table", type=str, required=True, help="Path to the weather_station_codes file.")
    parser.add_argument("--climate_inference_table", type=str, required=True, help="Path to the aemet climate inference file.")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the processed climate inference dataframe.")
    return parser.parse_args()


def format_to_numeric_columns(climate_data: pd.DataFrame) -> pd.DataFrame:

    print("Formatting column to numeric...")
    climate_data[CLIMATE_VARIABLE_VALUE_COLUMN] = pd.to_numeric(climate_data[CLIMATE_VARIABLE_VALUE_COLUMN].str.replace(",", "."), errors="coerce")
    print("Columns formatted correctly.")
    
    return climate_data


def format_date_column(data: pd.DataFrame, date_column: str) -> pd.DataFrame:

    print("Formatting date column...")
    data[date_column] = pd.to_datetime(
        data[date_column],
        format="%d/%m/%Y",
        errors="coerce"
    )
    print("Columns formatted correctly.")

    return data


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
    climate_data[GLOBAL_TMEAN_COLUMN] = (climate_data[TMAX_COLUMN] + climate_data[TMIN_COLUMN]) / 2
    print("Calculation finished.")
    return climate_data


def rename_columns_to_global(climate_data: pd.DataFrame) -> pd.DataFrame:

    climate_data=\
    climate_data.rename(columns={
        RH_COLUMN: GLOBAL_RH_COLUMN,
        TMAX_COLUMN: GLOBAL_TMAX_COLUMN,
        TMIN_COLUMN: GLOBAL_TMIN_COLUMN,
        DATE_COLUMN: GLOBAL_WEEK,
    })

    return climate_data


def filter_needed_climate_columns(climate_data: pd.DataFrame) -> pd.DataFrame:
    out_df = climate_data.copy()
    NEEDED_CLIMATE_COLUMNS = [GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_WEEK,
                              GLOBAL_TMAX_COLUMN, GLOBAL_TMIN_COLUMN, GLOBAL_TMEAN_COLUMN, GLOBAL_RH_COLUMN
                              ]
    out_df = out_df[NEEDED_CLIMATE_COLUMNS]
    return out_df


def concat_climate_data_with_inference(climate_data: pd.DataFrame, df_climate_inference: pd.DataFrame) -> pd.DataFrame:

    print("Concatenating tables...")
    climate_data = pd.concat([climate_data, df_climate_inference]).sort_values(by=[GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_WEEK]).reset_index(drop=True)
    print("Tables concatenated successfully.")
    return climate_data


def wave_heat_checker(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Checking for heat waves...")
    climate_data[GLOBAL_WEEK] = pd.to_datetime(climate_data[GLOBAL_WEEK], format='mixed')
    # Se calcula el percentil 95 del historico de temperaturas máximas
    hw_p90 = climate_data[(climate_data[GLOBAL_WEEK].dt.month).isin([7,8])].groupby(by=GLOBAL_COUNTY_FIPS)[GLOBAL_TMAX_COLUMN].quantile(0.90)
    hw_p95 = climate_data[(climate_data[GLOBAL_WEEK].dt.month).isin([7,8])].groupby(by=GLOBAL_COUNTY_FIPS)[GLOBAL_TMAX_COLUMN].quantile(0.95)
    
    climate_data = climate_data\
        .merge(hw_p90.rename(GLOBAL_HW_P90_COLUMN), on=GLOBAL_COUNTY_FIPS)
    climate_data[GLOBAL_MAX_TEMP_HEAT_DAYS_P90_COLUMN] = climate_data[GLOBAL_TMAX_COLUMN] > climate_data[GLOBAL_HW_P90_COLUMN]
    
    climate_data = climate_data\
        .merge(hw_p95.rename(GLOBAL_HW_P95_COLUMN), on=GLOBAL_COUNTY_FIPS)\

    climate_data[GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN] = climate_data[GLOBAL_TMAX_COLUMN] > climate_data[GLOBAL_HW_P95_COLUMN]

    # Ordenamos para dar paso al cumsum y la cuenta sea ordenada
    climate_data.sort_values(by=[GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_WEEK], inplace=True)
    climate_data[GLOBAL_GROUP_ID_COLUMN] = (climate_data[GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN] != climate_data[GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN].shift()).cumsum()

    climate_data[GLOBAL_CONSEC_DAYS_COLUMN] = (climate_data.groupby([GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_GROUP_ID_COLUMN]).cumcount() + 1)
    # Se marca como ola de calor aquellos periodos con 3 o más días con temperaturas mayores o iguales al p95 calculado
    climate_data[GLOBAL_IS_HW_COLUMN] = (climate_data[GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN]) & (climate_data[GLOBAL_CONSEC_DAYS_COLUMN] >= 3)
    print("Data checked.")
    return climate_data


def weekly_climate_data(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Transforming data to weekly frequency...")
    
    climate_pl = pl.from_pandas(climate_data)
    
    climate_pl = climate_pl.with_columns(
        pl.col(GLOBAL_WEEK).cast(pl.Date)
    )
    
    climate_pl = climate_pl.group_by_dynamic(
        GLOBAL_WEEK,
        every="1w",
        period="1w",
        by=[GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS],
        closed="left"
    ).agg([
        pl.col(GLOBAL_TMAX_COLUMN).mean(),
        pl.col(GLOBAL_TMIN_COLUMN).mean(),
        pl.col(GLOBAL_TMEAN_COLUMN).mean(),
        pl.col(GLOBAL_RH_COLUMN).mean(),
        pl.col(GLOBAL_IS_HW_COLUMN).any(),
        pl.col(GLOBAL_MAX_TEMP_HEAT_DAYS_P90_COLUMN).sum(),
        pl.col(GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN).sum(),

    ])
    
    climate_data = climate_pl.to_pandas()
    
    print("Transformation finished.")
    return climate_data


def create_year_column(climate_data: pd.DataFrame) -> pd.DataFrame:
    print("Creating year column...")
    climate_data[GLOBAL_YEAR] = climate_data[GLOBAL_WEEK].dt.year
    print("Year column created.")
    return climate_data


def filter_last_n_weeks(climate_data: pd.DataFrame, n_weeks: int = 4) -> pd.DataFrame:
    
    last_weeks = (
        climate_data[GLOBAL_WEEK]
        .drop_duplicates()
        .sort_values()
        .iloc[-n_weeks:]
    )
    
    return climate_data[climate_data[GLOBAL_WEEK].isin(last_weeks)]


def main():
    args = parse_args()

    climate_parameter_to_analyze = args.climate_parameter_to_analyze 
    climate_folder_path = get_parameter_folder(args.input_climate_data_folder, climate_parameter_to_analyze)
    climate_data = concat_parameter_files(climate_folder_path, quotechar=None) # Con formato de fechas ("%d/%m/%Y")
    weather_station_codes = read_internal_pandas(Path(args.weather_station_codes_table), sep=",")
    df_climate_inference = read_internal_pandas(Path(args.climate_inference_table), sep=",") # Con formato de fechas ("%d/%m/%Y")

    climate_data = format_date_column(climate_data, date_column=DATE_COLUMN)
    df_climate_inference = format_date_column(df_climate_inference, date_column=GLOBAL_WEEK)

    climate_data = format_to_numeric_columns(climate_data)
    climate_data = pivot_climate_table(climate_data)
    climate_data = merge_climate_by_station_and_location(climate_data, weather_station_codes)
    climate_data = calculate_tmean(climate_data)
    climate_data = rename_columns_to_global(climate_data)
    climate_data = concat_climate_data_with_inference(climate_data, df_climate_inference)
    climate_data = wave_heat_checker(climate_data)
    climate_data = weekly_climate_data(climate_data)
    climate_data = create_year_column(climate_data)

    # Ahora podemos filtrar las ultimas semanas o ultimo mes
    weekly_climate_inference_data = filter_last_n_weeks(climate_data, n_weeks=4)

    write_pandas_df(weekly_climate_inference_data, Path(args.output_file))

if __name__ == "__main__":
    main()
