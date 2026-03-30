import random

import digital_twin.state_machine.rules as rules
from schemas.hydration_state_sm import DHSVariables, Thresholds

INTRO_LABELS = {
    "E0": [
        "Tu hidratación está dentro de rangos saludables",
        "Tu rutina se mantiene estable"
    ],
    "E1": [
        "Hay señales de que tu hidratación podría haberse deteriorado",
        "Hemos detectado cambios leves en tu hidratación"
    ],
    "E2": [
        "Tu hidratación muestra signos de desbalance",
        "Algunos indicadores sugieren que no estás tan hidratado como deberías"
    ],
    "E3": [
        "Tu hidratación parece estar en un estado preocupante",
        "Tu cuerpo muestra señales claras de deshidratación que no conviene ignorar"
    ],
    "E4": [
        "Has mejorado tu hidratación recientemente",
        "Tu cuerpo está respondiendo positivamente a tus esfuerzos por hidratarte"
    ]
}

def _fmt_num(x: float) -> str:
    return f"{x:.0f}"

def one_line_explanation(source_id: str, target_id: str, var: DHSVariables, thr: Thresholds) -> str:
    # ------------ GENERATE INTRODUCTION TO EXPLANATION ------------
    if source_id == target_id:
        if source_id == "E4":
            reason_txt = f"Has mejorado tu hidratación recientemente y, aunque requiere un tiempo, has mantenido estables algunos"
        else:
            reason_txt = f"No se han detectado cambios en la orina desde la última micción, manteniendo "
    else:
        reason_txt = f"{random.choice(INTRO_LABELS[target_id])}, destacando "

    # ------------ GENERATE DIZZYNESS AND POWER CONSUMPTION EXPLANATION IF NEEDED FOR STATE ------------

    if target_id == "E0" or target_id == "E1" or target_id == "E4":
        is_mareos = rules.is_profile_mareos_ocasionales_72h(var)
        low_nivel_energia = rules.get_last_profile_nivel_energia(var, thr) < thr.ENERGY_MED
        if is_mareos or low_nivel_energia:
            additional_explanation = " y presentando signos de"
            additional_explanation += " mareos recientes" if is_mareos else ""
            additional_explanation += " o" if is_mareos and low_nivel_energia else ""
            additional_explanation += f" falta de energía" if low_nivel_energia else ""
        else:
            if target_id == "E1":
                additional_explanation = ". No obstante, "
            else:
                additional_explanation = ". Además, "
            additional_explanation += " mantienes un nivel de energía adecuado sin signos de mareos ocasionales"
    else:
        additional_explanation = ""

    # ------------ GENERATE BIOMARKERS EXPLANATION ------------
    #v24 = var.volumen_24h
    usg = var.actual_usg
    cond = var.actual_conductividad

    # compact “why”: pick the strongest signals
    signals = []
    if target_id == "E0" or target_id == "E4":
        reason_txt += "buenos bioindicadores"
        #if v24 != 0 and v24 >= thr.V_HIGH:
        #    signals.append(f"adequate urine volume ({_fmt_num(v24)} ml)")
        if usg <= thr.USG_LOW_RISK:
            signals.append(f"orina diluida (USG {_fmt_num(usg)})")
        if cond <= thr.CONDUCTIVIDAD_LOW_RISK:
            signals.append(f"bajas sales en orina ({_fmt_num(cond)} µS/cm)")
    else:
        reason_txt += "señales de alerta"

        """
        if v24 != 0:
            if v24 < thr.V_MODERATE: signals.append(f"orina baja ({_fmt_num(v24)} ml)")
            elif v24 < thr.V_HIGH: signals.append(f"orina algo baja ({_fmt_num(v24)} ml)")
        """
        
        if usg > thr.USG_MODERATE_RISK: signals.append(f"orina concentrada (USG {_fmt_num(usg)})")
        elif usg > thr.USG_LOW_RISK: signals.append(f"orina algo concentrada (USG {_fmt_num(usg)})")

        if cond > thr.CONDUCTIVIDAD_MODERATE_RISK: signals.append(f"sales altas en orina ({_fmt_num(cond)} µS/cm)")
        elif cond > thr.CONDUCTIVIDAD_LOW_RISK: signals.append(f"sales algo altas en orina ({_fmt_num(cond)} µS/cm)")

    if not signals:
        signals.append("tus medidas están dentro de rangos esperables")

    if len(signals) == 0:
        why = ""
    elif len(signals) >= 3:
        why = ", como " + ", ".join(signals[:len(signals)-1]) + " o " + signals[-1]
    else:
        why = ", como " + ", ".join(signals[:len(signals)])  # keep it one line
    
    return f"{reason_txt}{why}{additional_explanation}."
