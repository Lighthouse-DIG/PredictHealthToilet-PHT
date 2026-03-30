import json

from ..column_utils import (
    GLOBAL_STATE_FIPS, GLOBAL_COUNTY_FIPS, GLOBAL_MUN
)

STATE_FIPS = GLOBAL_STATE_FIPS
COUNTY_FIPS = GLOBAL_COUNTY_FIPS

CODE_MAPPING = {
        25: "lleida",
        17: "girona",
        43: "tarragona",
        8: "barcelona"
    }

STOPWORDS_LIST = ["la", "el", "las", "los", "de", "del"]

# PROVINCIAS-MUNICIPIOS FILE
CPRO = 'CPRO'
CCOM = 'CCOM'
CMUN = 'CMUN'
DC = 'DC'
NOMBRE = "NOMBRE"

# COMARCAS-MUNICIPIOS FILE
NOM = 'nom'
CODI = 'codi'
NOM_COMARCA = 'nom_comarca'
CODI_COMARCA_GEO = 'codi_comarca'

# WEATHER STATIONS FILE
CODI_PROVINCIA = 'CODI_PROVINCIA'
CODI_COMARCA_WEATHER = 'CODI_COMARCA'
STATION_CODE = 'CODI_ESTACIO'


NAME_PRO = 'NAME_PRO'
NAME_COM = 'NAME_COM'
NAME_MUN = GLOBAL_MUN


def read_geographic_columns(geographic_parameter: str) -> list[str]:
    with open("glosary/CAT/geographic_columns.json", "r") as f:
        geographic_columns = json.load(f)
    
    if geographic_parameter not in geographic_columns:
        raise ValueError(f"Weather station parameter {geographic_parameter} not found in geographic_columns.json")
    
    geographic_column_list = list(geographic_columns[geographic_parameter].keys())
    
    return geographic_column_list