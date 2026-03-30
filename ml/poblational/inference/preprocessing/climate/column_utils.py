import json

GLOBAL_WEEK = "week"
GLOBAL_YEAR = "year"
GLOBAL_STATE_FIPS = "state_fips"
GLOBAL_COUNTY_FIPS = "county_fips"

GLOBAL_ID_TYPES = {
    GLOBAL_YEAR: 'str',
    GLOBAL_WEEK: 'datetime64[ns]',
    GLOBAL_STATE_FIPS: 'str',
    GLOBAL_COUNTY_FIPS: 'str',
}

GLOBAL_ID_COLUMNS = list(GLOBAL_ID_TYPES.keys())

GLOBAL_MUN = "NAME_MUN"
GLOBAL_CMUN = "CMUN"
GLOBAL_CMUN_AEMET = "CMUN_AEMET"
CODI_VARIABLE = "CODI_VARIABLE"

GLOBAL_STATE_PREFIX = "state_"
GLOBAL_COUNTY_PREFIX = "county_"
GLOBAL_WEEKLY_PREFIX = "weekly_"

GLOBAL_RHMIN_COLUMN = 'rhmin'
GLOBAL_RHMAX_COLUMN = 'rhmax'

GLOBAL_HW_P90_COLUMN = "hw_p90"
GLOBAL_HW_P95_COLUMN = "hw_p95"
GLOBAL_GROUP_ID_COLUMN = 'group_id'
GLOBAL_MAX_TEMP_HEAT_DAYS_P90_COLUMN = 'max_tem_heat_day_rel_thr_90t_per'
GLOBAL_MAX_TEMP_HEAT_DAYS_P95_COLUMN = 'max_tem_heat_day_rel_thr_95t_per'
GLOBAL_CONSEC_DAYS_COLUMN = 'consecutive_days'
GLOBAL_IS_HW_COLUMN = 'is_heat_wave'
GLOBAL_TMAX_COLUMN = "tmax"
GLOBAL_TMEAN_COLUMN = 'tmean'
GLOBAL_TMIN_COLUMN = 'tmin'
GLOBAL_RH_COLUMN = 'rh'

CODI_PROVINCIA = 'CODI_PROVINCIA'
CODI_COMARCA = 'CODI_COMARCA'
STATION_CODE = 'CODI_ESTACIO'
CLIMATE_VARIABLE_NAME_COLUMN = 'NOM_VARIABLE'
CLIMATE_VARIABLE_VALUE_COLUMN = 'VALOR'
DATE_COLUMN = "DATA_LECTURA"

TMAX_COLUMN = "Temperatura màxima diària + hora"
TMIN_COLUMN = 'Temperatura mínima diària + hora'
RH_COLUMN = 'Humitat relativa mitjana diària'
CLIMATOLOGICAL_CAT_COLUMNS = [TMAX_COLUMN, TMIN_COLUMN, RH_COLUMN]

# Variables AEMET
AEMET_TMAX_COLUMN = "temperatura.maxima"
AEMET_TMIN_COLUMN = "temperatura.minima"
AEMET_RHMIN_COLUMN = "humedadRelativa.minima"
AEMET_RHMAX_COLUMN = "humedadRelativa.maxima"
AEMET_DATE_COLUMN = "fecha"

# Variables XEMA
HORA_TU_API = 'HORA_TU'
HORA_TU_STATIC = 'HORA _TU'
ESTAT_API = 'ESTAT'
ESTAT_STATIC = 'Estat'


def read_climate_columns(climate_parameter: str) -> list[str]:
    with open("glosary/CAT/climate_columns.json", "r") as f:
        climate_columns = json.load(f)
    
    if climate_parameter not in climate_columns:
        raise ValueError(f"Climate parameter {climate_parameter} not found in climate_columns.json")
    
    climate_column_list = list(climate_columns[climate_parameter].keys())
    for col in GLOBAL_ID_COLUMNS:
        if col not in climate_column_list:
            climate_column_list.append(col)
    
    return climate_column_list
