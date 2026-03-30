import json
from ..column_utils import (
    GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, 
    GLOBAL_YEAR, GLOBAL_WEEK, GLOBAL_ID_COLUMNS,
    GLOBAL_MAX_TEMP_HEAT_DAYS_P90_COLUMN,
    GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN,
    GLOBAL_IS_HW_EVENT_COLUMN,
    GLOBAL_TMAX_COLUMN, GLOBAL_TMEAN_COLUMN,
    GLOBAL_TMIN_COLUMN, GLOBAL_VP_SAT_COLUMN,
    GLOBAL_RH_COLUMN, GLOBAL_VP_COLUMN,
)

YEAR_COLUMN = GLOBAL_YEAR
WEEK_COLUMN = GLOBAL_WEEK
STATE_FIPS = GLOBAL_STATE_FIPS
COUNTY_FIPS = GLOBAL_COUNTY_FIPS

ID_COLUMNS = GLOBAL_ID_COLUMNS

GEOID = "GEOID"
COUNTY = "COUNTY"

DAYMET_VARIABLES = ['dayl', 'prcp', 'srad', 'swe', 'tmax', 'tmin', 'vp']
DAYMET_URL_STR = r"https://daymet.ornl.gov/single-pixel/api/data?lat={}&lon={}"
QUERY_PARAMS_VARS = "&measuredParams="
QUERY_PARAMS_TIME = "&year="

LATITUDE_CENTROID = "CENTLAT"
LONGITUDE_CENTROID = "CENTLON"
LATITUDE_INTPT = "INTPTLAT"
LONGITUDE_INTPT = "INTPTLON"

DATE_COLUMN = "date"
DAY_OF_YEAR_DATE_COLUMN = "yday"

HW_P90_COLUMN = "hw_p90"
HW_P95_COLUMN = "hw_p95"
GROUP_ID_COLUMN = 'group_id'
CONSEC_DAYS_COLUMN = 'consecutive_days'

MAX_TEMP_HEAT_DAYS_P90_COLUMN = GLOBAL_MAX_TEMP_HEAT_DAYS_P90_COLUMN
MAX_TEMP_HEAT_DAYS_P95_COLUMN = GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN
IS_HW_COLUMN = GLOBAL_IS_HW_EVENT_COLUMN
TMAX_COLUMN = GLOBAL_TMAX_COLUMN
TMEAN_COLUMN = GLOBAL_TMEAN_COLUMN
TMIN_COLUMN = GLOBAL_TMIN_COLUMN
VP_SAT_COLUMN = GLOBAL_VP_SAT_COLUMN
RH_COLUMN = GLOBAL_RH_COLUMN
VP_COLUMN = GLOBAL_VP_COLUMN


def read_climate_columns(climate_parameter: str) -> list[str]:
    with open("glosary/USA/climate_columns.json", "r") as f:
        climate_columns = json.load(f)
    
    if climate_parameter not in climate_columns:
        raise ValueError(f"Climate parameter {climate_parameter} not found in climate_columns.json")
    
    climate_column_list = list(climate_columns[climate_parameter].keys())
    for col in ID_COLUMNS:
        if col not in climate_column_list:
            climate_column_list.append(col)
    
    return climate_column_list
