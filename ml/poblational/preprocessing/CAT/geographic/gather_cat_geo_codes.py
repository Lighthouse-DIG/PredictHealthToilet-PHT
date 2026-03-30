import argparse
from pathlib import Path
import pandas as pd
from unidecode import unidecode
import re

from storage.writer import write_pandas_df
from storage.reader import get_parameter_folder, concat_parameter_files
from .column_utils import (STATE_FIPS, COUNTY_FIPS,
                           CODE_MAPPING, STOPWORDS_LIST,
                           CPRO, CCOM, CMUN, DC, NOMBRE,
                           NOM, CODI, NOM_COMARCA, CODI_COMARCA_GEO,
                           NAME_PRO, NAME_COM, NAME_MUN,
                           read_geographic_columns
                           )

START_YEAR = 2021

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")

    parser.add_argument("--input_geographic_data_folder", type=str, required=True, help="Path to the geographic data.")
    parser.add_argument("--region_parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze (subfolder of geographic data).")
    parser.add_argument("--municipality_parameter_to_analyze", type=str, required=True, help="Name of the parameter to analyze (subfolder of geographic data).")
    parser.add_argument("--parameter_to_filter", type=str, required=True, help="Name of the parameter to filter geographic final data.")
    
    parser.add_argument("--output_file", type=str, required=True, help="Path to the cat_geo_codes dataframe.")
    return parser.parse_args()


def clean_text(text: str):

    if pd.isna(text):
        return ""

    # Minúsculas
    text = text.lower()
    # Acentos
    text = unidecode(text)
    # Caracteres especiales
    text = re.sub(r"[^\w\s]", " ", text)
    # Stopwords (artículos + preps)
    tokens = [t for t in text.split() if t not in STOPWORDS_LIST]
    # Ordenación general
    tokens.sort()

    return " ".join(tokens)


def clean_str_cols(dataset: pd.DataFrame) -> pd.DataFrame:

    obj_cols = dataset.select_dtypes("object").columns

    for str_col in obj_cols:
        dataset[str_col] = dataset[str_col].map(clean_text)

    return dataset


def prepare_prov_mun_data(prov_mun_dataset: pd.DataFrame) -> pd.DataFrame:

    prov_mun_dataset = prov_mun_dataset[prov_mun_dataset[CPRO].isin(CODE_MAPPING.keys())]
    
    prov_mun_dataset[CMUN] = (prov_mun_dataset[CPRO].astype(str) + prov_mun_dataset[CMUN].astype(str).str.zfill(3) + prov_mun_dataset[DC].astype(str)).astype(int)
    
    prov_mun_dataset[NAME_PRO] = prov_mun_dataset[CPRO].map(CODE_MAPPING)

    prov_mun_dataset = clean_str_cols(prov_mun_dataset)

    prov_mun_dataset = prov_mun_dataset.rename(columns={
            CPRO: STATE_FIPS,
            NOMBRE: NAME_MUN
            })
    
    return prov_mun_dataset


def prepare_com_mun_data(dataset: pd.DataFrame) -> pd.DataFrame:

    dataset = clean_str_cols(dataset)

    dataset=\
        dataset.rename(columns={        
        CODI_COMARCA_GEO: COUNTY_FIPS,
        CODI: CMUN,
        NOM_COMARCA: NAME_COM,
        NOM: NAME_MUN        
    })

    return dataset


def merge_cat_geography_data(prov_mun_dataset: pd.DataFrame, com_mun_dataset: pd.DataFrame) -> pd.DataFrame:

    return prov_mun_dataset.merge(com_mun_dataset, on=[CMUN, NAME_MUN], how="inner")

def filter_cat_geo_data(cat_geo_data: pd.DataFrame, 
                        parameter_to_analyze: str
                        ) -> pd.DataFrame:
    print("Filtering columns...")
    expected_columns = read_geographic_columns(parameter_to_analyze)
    missing_columns = set(expected_columns) - set(cat_geo_data.columns)
    if missing_columns:
        raise ValueError(f"Missing expected columns {missing_columns} in data for parameter {parameter_to_analyze}")
    print("Data columns filtered.")
    return cat_geo_data[expected_columns]


def main():
    args = parse_args()

    parameter_to_filter = args.parameter_to_filter

    region_folder_path = get_parameter_folder(args.input_geographic_data_folder, args.region_parameter_to_analyze)
    municipality_folder_path = get_parameter_folder(args.input_geographic_data_folder, args.municipality_parameter_to_analyze)

    comarcas_municipios = concat_parameter_files(region_folder_path, quotechar=None)
    provincias_municipios = concat_parameter_files(municipality_folder_path, quotechar=None)    

    prov_mun_data = prepare_prov_mun_data(provincias_municipios)
    com_mun_data = prepare_com_mun_data(comarcas_municipios)
    cat_geographic_data = merge_cat_geography_data(prov_mun_data, com_mun_data)
    cat_geographic_data = filter_cat_geo_data(cat_geographic_data, parameter_to_filter)

    write_pandas_df(cat_geographic_data, args.output_file)
    
if __name__ == "__main__":
    main()