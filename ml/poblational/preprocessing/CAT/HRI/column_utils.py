import json
from ..column_utils import (
    GLOBAL_STATE_FIPS, GLOBAL_YEAR, GLOBAL_ID_COLUMNS,
    GLOBAL_STATE_TOT_HRI_AGG_COLUMN,
    GLOBAL_STATE_TOT_HRI_0_TO_4_MALE_COLUMN,
    GLOBAL_STATE_TOT_HRI_5_TO_14_MALE_COLUMN,
    GLOBAL_STATE_TOT_HRI_15_TO_34_MALE_COLUMN,
    GLOBAL_STATE_TOT_HRI_35_TO_64_MALE_COLUMN,
    GLOBAL_STATE_TOT_HRI_OVER_65_MALE_COLUMN,
    GLOBAL_STATE_TOT_HRI_0_TO_4_FEM_COLUMN,
    GLOBAL_STATE_TOT_HRI_5_TO_14_FEM_COLUMN,
    GLOBAL_STATE_TOT_HRI_15_TO_34_FEM_COLUMN,
    GLOBAL_STATE_TOT_HRI_35_TO_64_FEM_COLUMN,
    GLOBAL_STATE_TOT_HRI_OVER_65_FEM_COLUMN,

)

STATE_FIPS = GLOBAL_STATE_FIPS
YEAR_COLUMN = GLOBAL_YEAR

ID_COLUMNS = GLOBAL_ID_COLUMNS

DATE_COLUMN = "date"
AGE_COLUMN = "age"
GENDER_COLUMN = "gender"
DIAGNOSIS_COLUMN = "diagnosis"

GENDER_AGE_RANGES = {
        GLOBAL_STATE_TOT_HRI_0_TO_4_MALE_COLUMN: (1, 0, 4),
        GLOBAL_STATE_TOT_HRI_5_TO_14_MALE_COLUMN: (1, 5, 14),
        GLOBAL_STATE_TOT_HRI_15_TO_34_MALE_COLUMN: (1, 15, 34),
        GLOBAL_STATE_TOT_HRI_35_TO_64_MALE_COLUMN: (1, 35, 64),
        GLOBAL_STATE_TOT_HRI_OVER_65_MALE_COLUMN: (1, 65, 999),
        GLOBAL_STATE_TOT_HRI_0_TO_4_FEM_COLUMN: (2, 0, 4),
        GLOBAL_STATE_TOT_HRI_5_TO_14_FEM_COLUMN: (2, 5, 14),
        GLOBAL_STATE_TOT_HRI_15_TO_34_FEM_COLUMN: (2, 15, 34),
        GLOBAL_STATE_TOT_HRI_35_TO_64_FEM_COLUMN: (2, 35, 64),
        GLOBAL_STATE_TOT_HRI_OVER_65_FEM_COLUMN: (2, 65, 999)
    }



def read_hri_columns(hri_parameter: str) -> list[str]:
    with open("glosary/CAT/hri_columns.json", "r") as f:
        hri_columns = json.load(f)
    
    if hri_parameter not in hri_columns:
        raise ValueError(f"HRI parameter {hri_parameter} not found in hri_columns.json")
    
    hri_column_list = list(hri_columns[hri_parameter].keys())
    for col in ID_COLUMNS:
        if col not in hri_column_list:
            hri_column_list.append(col)
    
    return hri_column_list