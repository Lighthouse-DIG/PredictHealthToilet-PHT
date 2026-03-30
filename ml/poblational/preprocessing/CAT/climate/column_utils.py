import json
from ..column_utils import (
    GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, 
    GLOBAL_YEAR, GLOBAL_WEEK, GLOBAL_ID_COLUMNS,
    GLOBAL_HW_P90_COLUMN, GLOBAL_HW_P95_COLUMN,
    GLOBAL_GROUP_ID_COLUMN,
    GLOBAL_MAX_TEMP_HEAT_DAYS_P90_COLUMN, GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN,
    GLOBAL_CONSEC_DAYS_COLUMN, GLOBAL_IS_HW_COLUMN,
    GLOBAL_TMAX_COLUMN, GLOBAL_TMEAN_COLUMN, GLOBAL_TMIN_COLUMN,
    GLOBAL_RH_COLUMN,
)

STATE_FIPS = GLOBAL_STATE_FIPS
COUNTY_FIPS = GLOBAL_COUNTY_FIPS

YEAR_COLUMN = GLOBAL_YEAR
WEEK_COLUMN = GLOBAL_WEEK
CODI_PROVINCIA = 'CODI_PROVINCIA'
CODI_COMARCA = 'CODI_COMARCA'
STATION_CODE = 'CODI_ESTACIO'

ID_COLUMNS = GLOBAL_ID_COLUMNS

DATE_COLUMN = "DATA_LECTURA"

CLIMATE_VARIABLE_NAME_COLUMN = 'NOM_VARIABLE'
CLIMATE_VARIABLE_VALUE_COLUMN = 'VALOR'


HW_P90_COLUMN = GLOBAL_HW_P90_COLUMN
HW_P95_COLUMN = GLOBAL_HW_P95_COLUMN
GROUP_ID_COLUMN = GLOBAL_GROUP_ID_COLUMN
MAX_TEMP_HEAT_DAYS_P90_COLUMN = GLOBAL_MAX_TEMP_HEAT_DAYS_P90_COLUMN
MAX_TEMP_HEAT_DAYS_P95_COLUMN = GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN
CONSEC_DAYS_COLUMN = GLOBAL_CONSEC_DAYS_COLUMN
IS_HW_COLUMN = GLOBAL_IS_HW_COLUMN
TMEAN_COLUMN = GLOBAL_TMEAN_COLUMN
TMAX_COLUMN = "Temperatura màxima diària + hora"
TMIN_COLUMN = 'Temperatura mínima diària + hora'
RH_COLUMN = 'Humitat relativa mitjana diària'
PRCP_COLUMN = 'Precipitació acumulada diària'
SRAD_COLUMN = 'Irradiació solar global diària'

CLIMATOLOGICAL_CAT_COLUMNS = [TMAX_COLUMN, TMIN_COLUMN, RH_COLUMN]


def read_climate_columns(climate_parameter: str) -> list[str]:
    with open("glosary/CAT/climate_columns.json", "r") as f:
        climate_columns = json.load(f)
    
    if climate_parameter not in climate_columns:
        raise ValueError(f"Climate parameter {climate_parameter} not found in climate_columns.json")
    
    climate_column_list = list(climate_columns[climate_parameter].keys())
    for col in ID_COLUMNS:
        if col not in climate_column_list:
            climate_column_list.append(col)
    
    return climate_column_list
