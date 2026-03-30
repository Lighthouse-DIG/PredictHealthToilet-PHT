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
    YEAR_COLUMN, AGE_COLUMN, MUN_COLUMN, GENDER_COLUMN, VALUE_COLUMN,
    GLOBAL_TOTAL_POPULATION_DEMOGRAPHIC_COLUMN,
    GLOBAL_TOTAL_MALE_POPULATION_DEMOGRAPHIC_COLUMN, 
    GLOBAL_TOTAL_FEMALE_POPULATION_DEMOGRAPHIC_COLUMN, 
    GLOBAL_TOTAL_MALE_OVER_18_POPULATION_DEMOGRAPHIC_COLUMN, 
    GLOBAL_TOTAL_FEMALE_OVER_18_POPULATION_DEMOGRAPHIC_COLUMN, 
    GLOBAL_TOTAL_MALE_OVER_65_POPULATION_DEMOGRAPHIC_COLUMN, 
    GLOBAL_TOTAL_FEMALE_OVER_65_POPULATION_DEMOGRAPHIC_COLUMN, 
    AGE_RANGES,
    read_demographic_columns
)


START_YEAR = 2021
AGE_VALUE = "total"
MALE_VALUE = "homes"
FEMALE_VALUE = "dones"
TOTAL_VALUE = "total"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--cat_geo_codes_table", type=str, required=True, help="Path to the cat_geo_codes file.")
    parser.add_argument("--input_demographic_data_folder", type=str, required=True, help="Path to the demographic data folder.")
    parser.add_argument("--demographic_parameter_to_analyze", type=str, required=True, help="Name of the demographic parameter to analyze.")
    parser.add_argument("--perform_prefilter", type=str2bool, default=False, help="Activate column prefiltering to accelerate merging")
    parser.add_argument("--last_year", type=str2bool, default=False, help="Get last year data for inference")    
    parser.add_argument("--output_file", type=str, required=True, help="Path to the demographic-census dataframe.")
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


def filter_by_year_and_age(demographic_data: pd.DataFrame) -> pd.DataFrame:
    print("Filtering data by year and age...")
    # Filtro año y edad
    demographic_data = demographic_data[(demographic_data[YEAR_COLUMN] >= START_YEAR) & (demographic_data[AGE_COLUMN] != AGE_VALUE)]
    print("Data filtered successfully.")
    return demographic_data


def clean_age_column(demographic_data: pd.DataFrame) -> pd.DataFrame:
    print("Cleaning age column...")
    demographic_data[AGE_COLUMN] = demographic_data[AGE_COLUMN].str.split("any").str[0].astype(int)
    print("Column cleaned successfully.")
    return demographic_data

def columns_to_numeric(demographic_data: pd.DataFrame) -> pd.DataFrame:
    print("Converting columns to numeric type...")
    demographic_data[AGE_COLUMN] = pd.to_numeric(demographic_data[AGE_COLUMN], errors='coerce')
    demographic_data[VALUE_COLUMN] = pd.to_numeric(demographic_data[VALUE_COLUMN], errors='coerce')
    print("Columns converted successfully.")
    return demographic_data


def clean_str_cols(demographic_data: pd.DataFrame) -> pd.DataFrame:

    print("Cleaning string columns...")
    obj_cols = demographic_data.select_dtypes("object").columns

    for str_col in obj_cols:
        demographic_data[str_col] = demographic_data[str_col].map(clean_text)
    print("String columns cleaned successfully.")

    return demographic_data


def merge_demography_by_mun(demographic_data: pd.DataFrame, geographic_data: pd.DataFrame) -> pd.DataFrame:

    print("Merging tables...")
    demographic_data = demographic_data.merge(geographic_data, left_on=MUN_COLUMN, right_on=GLOBAL_MUN, how="inner")
    print("Tables merged successfully.")
    return demographic_data

def transform_to_age_range(demographic_data: pd.DataFrame) -> pd.DataFrame:
    print("Creating age ranges...")
    # Agrupamos por comarca y año
    grouped = demographic_data.groupby([STATE_FIPS,
                               COUNTY_FIPS,
                               YEAR_COLUMN])
    
    results = []
    
    for (state_fips, county_fips, year), group in grouped:
        result = {
            STATE_FIPS: state_fips,
            COUNTY_FIPS: county_fips,
            YEAR_COLUMN: year
        }
        
        # Separar por sexo
        males = group[group[GENDER_COLUMN] == MALE_VALUE]
        females = group[group[GENDER_COLUMN] == FEMALE_VALUE]
        total = group[group[GENDER_COLUMN] == TOTAL_VALUE]
        
        # DP05_0001E: Total population
        result[GLOBAL_TOTAL_POPULATION_DEMOGRAPHIC_COLUMN] = total[VALUE_COLUMN].sum()
        
        # DP05_0002E: Total population Male
        result[GLOBAL_TOTAL_MALE_POPULATION_DEMOGRAPHIC_COLUMN] = males[VALUE_COLUMN].sum()
        
        # DP05_0003E: Total population Female
        result[GLOBAL_TOTAL_FEMALE_POPULATION_DEMOGRAPHIC_COLUMN] = females[VALUE_COLUMN].sum()

        # DP05_0026E: Male population 18 years and over 
        result[GLOBAL_TOTAL_MALE_OVER_18_POPULATION_DEMOGRAPHIC_COLUMN] = males[(males[AGE_COLUMN] >= 18)][VALUE_COLUMN].sum()

        # DP05_0027E: Female population 18 years and over 
        result[GLOBAL_TOTAL_FEMALE_OVER_18_POPULATION_DEMOGRAPHIC_COLUMN] = females[(females[AGE_COLUMN] >= 18)][VALUE_COLUMN].sum()

        # DP05_0030E: Male population 65 years and over
        result[GLOBAL_TOTAL_MALE_OVER_65_POPULATION_DEMOGRAPHIC_COLUMN] = males[(males[AGE_COLUMN] >= 65)][VALUE_COLUMN].sum()

        # DP05_0031E: Female population 65 years and over 
        result[GLOBAL_TOTAL_FEMALE_OVER_65_POPULATION_DEMOGRAPHIC_COLUMN] = females[(females[AGE_COLUMN] >= 65)][VALUE_COLUMN].sum()
        
        # Rangos de edad para población total
        for code, (min_age, max_age) in AGE_RANGES.items():
            result[code] = total[
                (total[AGE_COLUMN] >= min_age) & (total[AGE_COLUMN] <= max_age)
            ][VALUE_COLUMN].sum()
        
        results.append(result)
    
    demographic_data = pd.DataFrame(results)
    print("Age ranges created successfully.")
    
    return demographic_data


def rename_columns_to_global(demographic_data: pd.DataFrame) -> pd.DataFrame:
    print("Renaming columns...")
    demographic_data=\
    demographic_data.rename(columns={
        YEAR_COLUMN: GLOBAL_YEAR
    })
    print("Columns renamed successfully.")

    return demographic_data


def get_last_year_data(demographic_data: pd.DataFrame) -> pd.DataFrame:
    print("Getting last year data...")
    
    last_year = demographic_data[GLOBAL_YEAR].max()
    current_year = datetime.now().year
    
    df_last_year = demographic_data[demographic_data[GLOBAL_YEAR] == last_year].copy()
    df_last_year[GLOBAL_YEAR] = current_year
    
    print("Data prepared.")
    return df_last_year


def add_week_column(demographic_data: pd.DataFrame) -> pd.DataFrame:
    demographic_data[GLOBAL_WEEK] = ""

    return demographic_data


def filter_demographic_data(demographic_data: pd.DataFrame, 
                            parameter_to_analyze: str
                            ) -> pd.DataFrame:
    print("Filtering columns...")
    expected_columns = read_demographic_columns(parameter_to_analyze)
    missing_columns = set(expected_columns) - set(demographic_data.columns)
    if missing_columns:
        raise ValueError(f"Missing expected columns {missing_columns} in data for parameter {parameter_to_analyze}")
    print("Data columns filtered.")
    return demographic_data[expected_columns]


def main():
    args = parse_args()

    territorial_divisions = read_internal_pandas(Path(args.cat_geo_codes_table), sep=",")
    demographic_parameter_to_analyze = args.demographic_parameter_to_analyze
    demographic_folder_path = get_parameter_folder(args.input_demographic_data_folder, demographic_parameter_to_analyze)
    demographic_data = concat_parameter_files(demographic_folder_path, sep=";")

    ####
    demographic_data = filter_by_year_and_age(demographic_data)
    demographic_data = clean_age_column(demographic_data)
    demographic_data = columns_to_numeric(demographic_data)
    demographic_data = clean_str_cols(demographic_data)
    demographic_data = merge_demography_by_mun(demographic_data, territorial_divisions)
    demographic_data = transform_to_age_range(demographic_data)
    demographic_data = rename_columns_to_global(demographic_data)
    if args.last_year:
        demographic_data = get_last_year_data(demographic_data)
    #demographic_data = add_week_column(demographic_data)
    ####

    if args.perform_prefilter:
        demographic_data = filter_demographic_data(demographic_data, demographic_parameter_to_analyze)

    write_pandas_df(demographic_data, Path(args.output_file))
    

if __name__ == "__main__":
    main()