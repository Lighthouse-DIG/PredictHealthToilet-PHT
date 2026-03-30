from dataclasses import dataclass
from pydantic import BaseModel

from schemas.dehydration_state import States

@dataclass
class Thresholds:
    # Urine volume (ml)
    V_LOW: float = 500
    V_MODERATE: float = 1000
    V_HIGH: float = 1500
    #V_EXTREMELY_HIGH_HYDRATED = 2000

    # USG (urine specific gravity)
    #USG_EXTREMELY_LOW_HYPOHYDRATED = 1001
    USG_LOW_RISK: float = 1015
    USG_MODERATE_RISK: float = 1020
    USG_HIGH_RISK: float = 1025

    # Conductivity (mS/cm)
    CONDUCTIVIDAD_LOW_RISK: float = 5
    CONDUCTIVIDAD_MODERATE_RISK: float = 15
    CONDUCTIVIDAD_HIGH_RISK: float = 25

    # Energy threshold in profile
    ENERGY_LOW: float = 0
    ENERGY_MED: float = 1
    ENERGY_HIGH: float = 2


class DHSVariables(BaseModel):
    profile_mareos_24h: list[bool]
    profile_mareos_72h: list[bool]
    profile_nivel_energia_72h: list[int]

    #volumen_24h: float
    #volumen_72h: float
    
    actual_usg: float
    usg_72h: list[float]

    actual_conductividad: float
    conductividad_72h: list[float]

    last_hydration_state: States
    patientId: str = "Anonymous"
    urineId: str = "No urine ID"

class ProfileInputsDHS(BaseModel):
    profile_mareos_24h: list[bool] = []
    profile_mareos_72h: list[bool] = []
    profile_nivel_energia_72h: list[int] = []

class BiomarkersInputsDHS(BaseModel):
    #volumen_24h: float
    #volumen_72h: float
    
    actual_usg: float
    usg_72h: list[float]

    actual_conductividad: float
    conductividad_72h: list[float]

class LastStateInputsDHS(BaseModel):
    last_hydration_state: States = States.E0
