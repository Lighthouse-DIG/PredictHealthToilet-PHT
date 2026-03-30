import os
import argparse
from pathlib import Path
import pandas as pd
import glob

from storage.writer import write_pandas_df
from storage.reader import str2bool

from .column_utils import (
    STATE_FIPS, YEAR_COLUMN,
    DATE_COLUMN, DIAGNOSIS_COLUMN, AGE_COLUMN, GENDER_COLUMN,
    GLOBAL_STATE_TOT_HRI_AGG_COLUMN, GENDER_AGE_RANGES,
    read_hri_columns
)

DIAGNOSIS_VALUE = "T67"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("normalize")
 
    parser.add_argument("--input_hri_data_folder", type=str, required=True, help="Path to the cat hri data.")
    parser.add_argument("--hri_parameter_to_analyze", type=str, required=True, help="Name of the hri parameter to analyze.")
    parser.add_argument("--perform_prefilter", type=str2bool, default=False, help="Activate column prefiltering to accelerate merging")
    parser.add_argument("--output_file", type=str, required=True, help="Path to the cat hri dataframe.")
    return parser.parse_args()

#############################

def collect_hri_data(data_folder: str) -> pd.DataFrame:
    print("Collecting HRI data...")
    data_folder = Path(data_folder)
    data = []
    for file in data_folder.glob("*.txt"):
        with open(file, encoding="utf-8") as f:
            for line in f:
                clean_line = line.strip()
                data.append({
                    STATE_FIPS: clean_line[0:2].strip(),
                    DATE_COLUMN: clean_line[3:9].strip(),
                    GENDER_COLUMN: int(clean_line[2:3].strip()),
                    AGE_COLUMN: int(clean_line[16:19].strip()),
                    DIAGNOSIS_COLUMN: clean_line[9:16].strip()
                })
    print("HRI data available.")

    return pd.DataFrame(data)


def filter_by_diagnosis(hri_data: pd.DataFrame) -> pd.DataFrame:
    print(f"Filtering data by diagnosis code {DIAGNOSIS_VALUE}...")
    hri_data = hri_data[hri_data[DIAGNOSIS_COLUMN].str.startswith(DIAGNOSIS_VALUE)]
    print("Data filtered.")
    return hri_data


def format_date_columns(hri_data: pd.DataFrame) -> pd.DataFrame:
    print("Formating date column...")
    hri_data[DATE_COLUMN] = pd.to_datetime(hri_data[DATE_COLUMN], format='%m%Y')
    print("Date column formatted successfully.")
    return hri_data



def create_year_column(hri_data: pd.DataFrame) -> pd.DataFrame:
    print("Creating year column...")
    hri_data[YEAR_COLUMN] = hri_data[DATE_COLUMN].dt.year
    print("Year column created.")

    return hri_data


def transform_to_age_gender_range(dataset: pd.DataFrame) -> pd.DataFrame:
    print("Creating gender-age ranges...")
    # Agrupamos por provincia y fecha
    grouped = dataset.groupby([STATE_FIPS,
                               YEAR_COLUMN
                              ])

    results = []
    for (STATE_CODE,
        YEAR,
        ), group in grouped:

        result = {
            STATE_FIPS: STATE_CODE,
            YEAR_COLUMN: YEAR
        }
        
        # Total HRI's
        result[GLOBAL_STATE_TOT_HRI_AGG_COLUMN] = group[DIAGNOSIS_COLUMN].count()
        
        # Rangos
        for code, (gender, min_age, max_age) in GENDER_AGE_RANGES.items():
            result[code] = group[
                (group[GENDER_COLUMN] == gender) & (group[AGE_COLUMN] >= min_age) & (group[AGE_COLUMN] <= max_age)
            ][DIAGNOSIS_COLUMN].count()
        
        results.append(result)
    print("Gender-Age ranges created successfully.")

    return pd.DataFrame(results)


def filter_hri_data(hri_data: pd.DataFrame, 
                    parameter_to_analyze: str
                    ) -> pd.DataFrame:
    print("Filtering columns...")
    expected_columns = read_hri_columns(parameter_to_analyze)
    missing_columns = set(expected_columns) - set(hri_data.columns)
    if missing_columns:
        raise ValueError(f"Missing expected columns {missing_columns} in data for parameter {parameter_to_analyze}")
    print("Data columns filtered.")
    return hri_data[expected_columns]    

#############################


def main():
    args = parse_args()

    ####
    hri_parameter_to_analyze = args.hri_parameter_to_analyze
    hri_data_folder = os.path.join(args.input_hri_data_folder, hri_parameter_to_analyze)
    hri_data = collect_hri_data(hri_data_folder)
    hri_data = filter_by_diagnosis(hri_data)
    hri_data = format_date_columns(hri_data)
    hri_data = create_year_column(hri_data)
    hri_data = transform_to_age_gender_range(hri_data)
    ####

    if args.perform_prefilter:
        hri_data = filter_hri_data(hri_data, hri_parameter_to_analyze)

    write_pandas_df(hri_data, Path(args.output_file))
    

if __name__ == "__main__":
    main()