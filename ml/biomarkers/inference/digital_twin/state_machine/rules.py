def get_last_profile_nivel_energia(var, thr):
    return var.profile_nivel_energia_72h[-1] if len(var.profile_nivel_energia_72h) > 0 else thr.ENERGY_MED

def get_average_profile_nivel_energia_72h(var, thr):
    if len(var.profile_nivel_energia_72h) == 0:
        return thr.ENERGY_MED
    return sum(var.profile_nivel_energia_72h) / len(var.profile_nivel_energia_72h)

def is_profile_mareos_24h(var):
    # ONLY ONE BOOLEAN VALUE IN 24H
    return any(var.profile_mareos_24h)

def is_profile_mareos_ocasionales_72h(var):
    # ONLY ONE BOOLEAN VALUE IN 72H
    return sum(var.profile_mareos_72h) >= 1


def is_profile_mareos_frecuentes_72h(var):
    # MORE THAN 1 BOOLEAN VALUE IN 72H
    return sum(var.profile_mareos_72h) >= 2


def E0_E1(var, thr):
    return (
        (
            thr.USG_LOW_RISK < var.actual_usg <= thr.USG_MODERATE_RISK
            or thr.CONDUCTIVIDAD_LOW_RISK < var.actual_conductividad <= thr.CONDUCTIVIDAD_MODERATE_RISK
        ) and (
            thr.ENERGY_LOW <= get_last_profile_nivel_energia(var, thr) <= thr.ENERGY_MED
            or is_profile_mareos_ocasionales_72h(var)
        )
    )

def E0_E2(var, thr):
    return (
        thr.USG_MODERATE_RISK < var.actual_usg <= thr.USG_HIGH_RISK
        or thr.CONDUCTIVIDAD_MODERATE_RISK < var.actual_conductividad <= thr.CONDUCTIVIDAD_HIGH_RISK
    )


def E0_E3(var, thr):
    return (
        var.actual_usg > thr.USG_HIGH_RISK
        or var.actual_conductividad > thr.CONDUCTIVIDAD_HIGH_RISK
    )


def E1_E0(var, thr):
    return (
        (
            var.actual_usg <= thr.USG_LOW_RISK
            or var.actual_conductividad <= thr.CONDUCTIVIDAD_LOW_RISK
        ) 
        and thr.ENERGY_MED <= get_last_profile_nivel_energia(var, thr) <= thr.ENERGY_HIGH
        and not is_profile_mareos_ocasionales_72h(var)
    )


def E1_E2(var, thr):
    return (
        thr.USG_MODERATE_RISK < var.actual_usg <= thr.USG_HIGH_RISK
        or thr.CONDUCTIVIDAD_MODERATE_RISK < var.actual_conductividad <= thr.CONDUCTIVIDAD_HIGH_RISK
    )


def E1_E3(var, thr):
    return (
        var.actual_usg > thr.USG_HIGH_RISK
        or var.actual_conductividad > thr.CONDUCTIVIDAD_HIGH_RISK
    )


def E2_E3(var, thr):
    return (
        var.actual_usg > thr.USG_HIGH_RISK
        or var.actual_conductividad > thr.CONDUCTIVIDAD_HIGH_RISK
    )


def E2_E4(var, thr):
    return (
        var.actual_usg < thr.USG_MODERATE_RISK
        and var.actual_conductividad < thr.CONDUCTIVIDAD_MODERATE_RISK
        and not is_profile_mareos_24h(var)
    )


def E3_E4(var, thr):
    return (
        var.actual_usg < thr.USG_MODERATE_RISK
        and var.actual_conductividad < thr.CONDUCTIVIDAD_MODERATE_RISK
        and not is_profile_mareos_24h(var)
    )


def E4_E0(var, thr):
    return (
        (
            max(var.usg_72h) <= thr.USG_LOW_RISK
            or max(var.conductividad_72h) < thr.CONDUCTIVIDAD_LOW_RISK
        )
        and not is_profile_mareos_ocasionales_72h(var)
        and thr.ENERGY_MED <= get_average_profile_nivel_energia_72h(var, thr) <= thr.ENERGY_HIGH
    )


def E4_E1(var, thr):
    return (
        (
            thr.USG_LOW_RISK < max(var.usg_72h) <= thr.USG_MODERATE_RISK
            or thr.CONDUCTIVIDAD_LOW_RISK < max(var.conductividad_72h) <= thr.CONDUCTIVIDAD_MODERATE_RISK
        )
        and (
            is_profile_mareos_ocasionales_72h(var)
            or thr.ENERGY_LOW <= get_average_profile_nivel_energia_72h(var, thr) <= thr.ENERGY_MED
        )
    )


def E4_E2(var, thr):
    return (
        thr.USG_MODERATE_RISK < var.actual_usg <= thr.USG_HIGH_RISK
        or thr.CONDUCTIVIDAD_MODERATE_RISK < var.actual_conductividad <= thr.CONDUCTIVIDAD_HIGH_RISK
    )


def E4_E3(var, thr):
    return (
        var.actual_usg > thr.USG_HIGH_RISK
        or var.actual_conductividad > thr.CONDUCTIVIDAD_HIGH_RISK
    )
