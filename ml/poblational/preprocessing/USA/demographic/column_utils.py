import json
from ..column_utils import (
    GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_YEAR
)

YEAR_COLUMN = GLOBAL_YEAR
STATE_FIPS = GLOBAL_STATE_FIPS
COUNTY_FIPS = GLOBAL_COUNTY_FIPS

ID_COLUMNS = [YEAR_COLUMN, STATE_FIPS, COUNTY_FIPS]

ECONOMICAL_MAPPING = {
    "agriculture": ["S0802_C01_049E"],
    "construction": ["S0802_C01_050E"],
    "industry": ["S0802_C01_051E"],
    "services": [
        "S0802_C01_052E",
        "S0802_C01_053E",
        "S0802_C01_054E",
        "S0802_C01_055E",
        "S0802_C01_056E",
        "S0802_C01_057E",
        "S0802_C01_058E",
        "S0802_C01_059E",
        "S0802_C01_060E",
        "S0802_C01_061E"
    ]
}

GEOGRAPHIC_ID = "GEO_ID"
COUNTY_NAME_COLUMN = "NAME"

TOTAL_POPULATION_CENSUS_COLUMN = "DP05_0001E"
TOTAL_WORKING_POPULATION_ECONOMICAL_COLUMN = "S0802_C01_001E"
MANDATORY_COLUMNS = [TOTAL_POPULATION_CENSUS_COLUMN, TOTAL_WORKING_POPULATION_ECONOMICAL_COLUMN]


def read_demographic_columns(demographic_parameter: str) -> list[str]:
    with open("glosary/USA/demographic_columns.json", "r") as f:
        demographic_columns = json.load(f)
    
    if demographic_parameter not in demographic_columns:
        raise ValueError(f"Demographic parameter {demographic_parameter} not found in demographic_columns.json")
    
    demographic_column_list = list(demographic_columns[demographic_parameter].keys())

    for col in ID_COLUMNS:
        if col not in demographic_column_list:
            demographic_column_list.append(col)
    return demographic_column_list