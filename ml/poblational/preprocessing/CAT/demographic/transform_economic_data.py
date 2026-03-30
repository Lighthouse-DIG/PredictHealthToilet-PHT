import argparse
from pathlib import Path
import pandas as pd
from unidecode import unidecode
from datetime import datetime
import re

from storage.writer import write_pandas_df
from storage.reader import get_parameter_folder, concat_parameter_files, str2bool, read_internal_pandas

from .column_utils import (
    STATE_FIPS, COUNTY_FIPS, GLOBAL_YEAR, GLOBAL_WEEK, GLOBAL_MUN,
    YEAR_COLUMN, MUN_COLUMN, VALUE_COLUMN,
    ACTIVITY_SECTOR_COLUMN,
    AGRICULTURE_COLUMN, GLOBAL_AGRICULTURE_COLUMN,
    CONSTRUCTION_COLUMN, GLOBAL_CONSTRUCTION_COLUMN,
    INDUSTRY_COLUMN, GLOBAL_INDUSTRY_COLUMN,
    SERVICES_COLUMN, GLOBAL_SERVICES_COLUMN,
    read_demographic_columns
)


START_YEAR = 2021
TOTAL_VALUE = "total"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--cat_geo_codes_table", type=str, required=True, help="Path to the cat_geo_codes file.")    
    parser.add_argument("--input_demographic_data_folder", type=str, required=True, help="Path to the demographic data.")
    parser.add_argument("--demographic_parameter_to_analyze", type=str, required=True, help="Name of the demographic parameter to analyze.")
    parser.add_argument("--perform_prefilter", type=str2bool, default=False, help="Activate column prefiltering to accelerate merging")
    parser.add_argument("--last_year", type=str2bool, default=False, help="Get last year data for inference")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the demographic-economic dataframe.")
    return parser.parse_args()

#############################

def clean_text(text: str):

    if pd.isna(text):
        return ""

    # Minúsculas
    text = text.lower()

    # Quitar acentos
    text = unidecode(text)

    # Eliminar caracteres especiales
    text = re.sub(r"[^\w\s]", " ", text)

    # Quitar artículos comunes (ajusta si hace falta)
    stopwords = ["la", "el", "las", "los", "de", "del"]
    tokens = [t for t in text.split() if t not in stopwords]

    # Ordenar tokens para evitar problemas de orden
    tokens.sort()

    return " ".join(tokens)


def filter_by_year_and_sector(economic_data: pd.DataFrame) -> pd.DataFrame:
    print("Filtering data by year and sector...")
    # Filtro año y sector
    economic_data = economic_data[(economic_data[YEAR_COLUMN] >= START_YEAR) & (economic_data[ACTIVITY_SECTOR_COLUMN] != TOTAL_VALUE)]
    print("Data filtered successfully.")
    return economic_data


def clean_str_cols(economic_data: pd.DataFrame) -> pd.DataFrame:

    print("Cleaning string columns...")
    obj_cols = economic_data.select_dtypes("object").columns

    for str_col in obj_cols:
        economic_data[str_col] = economic_data[str_col].map(clean_text)
    print("String columns cleaned successfully.")

    return economic_data


def merge_economic_by_mun(economic_data: pd.DataFrame, geographic_data: pd.DataFrame) -> pd.DataFrame:

    print("Merging tables...")
    economic_data = economic_data.merge(geographic_data, left_on=MUN_COLUMN, right_on=GLOBAL_MUN, how="inner")
    print("Tables merged successfully.")
    return economic_data


def pivot_eco_table(economic_data: pd.DataFrame) -> pd.DataFrame:
    economic_data = economic_data.pivot_table(
        index=[STATE_FIPS, COUNTY_FIPS, YEAR_COLUMN],
        columns=ACTIVITY_SECTOR_COLUMN,
        values=VALUE_COLUMN,
        aggfunc='sum',
        fill_value=0
        ).reset_index().rename_axis(None, axis=1)

    return economic_data


def rename_columns_to_global(economic_data: pd.DataFrame) -> pd.DataFrame:
    print("Renaming columns...")
    economic_data=\
    economic_data.rename(columns={
        YEAR_COLUMN: GLOBAL_YEAR,
        AGRICULTURE_COLUMN: GLOBAL_AGRICULTURE_COLUMN,
        CONSTRUCTION_COLUMN: GLOBAL_CONSTRUCTION_COLUMN,
        INDUSTRY_COLUMN: GLOBAL_INDUSTRY_COLUMN,
        SERVICES_COLUMN: GLOBAL_SERVICES_COLUMN
    })
    print("Columns renamed successfully.")

    return economic_data


def add_week_column(economic_data: pd.DataFrame) -> pd.DataFrame:
    economic_data[GLOBAL_WEEK] = ""

    return economic_data


def filter_economic_data(economic_data: pd.DataFrame, 
                         parameter_to_analyze: str
                        ) -> pd.DataFrame:
    print("Filtering columns...")
    expected_columns = read_demographic_columns(parameter_to_analyze)
    missing_columns = set(expected_columns) - set(economic_data.columns)
    if missing_columns:
        raise ValueError(f"Missing expected columns {missing_columns} in data for parameter {parameter_to_analyze}")
    print("Data columns filtered.")
    return economic_data[expected_columns]


def get_last_year_data(economic_data: pd.DataFrame) -> pd.DataFrame:
    print("Getting last year data...")
    
    last_year = economic_data[GLOBAL_YEAR].max()
    current_year = datetime.now().year
    
    df_last_year = economic_data[economic_data[GLOBAL_YEAR] == last_year].copy()
    df_last_year[GLOBAL_YEAR] = current_year
    
    print("Data prepared.")
    return df_last_year


def main():
    args = parse_args()

    territorial_divisions = read_internal_pandas(Path(args.cat_geo_codes_table), sep=",")
    demographic_parameter_to_analyze = args.demographic_parameter_to_analyze
    economic_folder_path = get_parameter_folder(args.input_demographic_data_folder, demographic_parameter_to_analyze)
    economic_data = concat_parameter_files(economic_folder_path, sep=";")

    ####
    economic_data = filter_by_year_and_sector(economic_data)
    economic_data = clean_str_cols(economic_data)    
    economic_data = merge_economic_by_mun(economic_data, territorial_divisions)
    economic_data = pivot_eco_table(economic_data)
    economic_data = rename_columns_to_global(economic_data)
    if args.last_year:
        economic_data = get_last_year_data(economic_data)
    #economic_data = add_week_column(economic_data)
    ####

    if args.perform_prefilter:
        economic_data = filter_economic_data(economic_data, demographic_parameter_to_analyze)

    write_pandas_df(economic_data, Path(args.output_file))
    

if __name__ == "__main__":
    main()