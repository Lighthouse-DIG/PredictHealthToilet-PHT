TARGET_COLUMN = "weekly_county_tot_hri_agg"
GLOBAL_STATE_FIPS = "state_fips"
GLOBAL_COUNTY_FIPS = "county_fips"
GLOBAL_CMUN = "CMUN"
DATE_COLUMN = "week"
YEAR_COLUMN = "year"
COUNTRY_COLUMN = "country"

SEASON_GAUSSIAN_COLUMN = "season_gaussian"

CLIMATE_FEATURES = ["tmax",
                    "tmean",
                    "tmin",
                    "rh",
                    # "prcp",
                    # "srad",
                    "max_tem_heat_day_rel_thr_90t_per",
                    "max_tem_heat_day_rel_thr_95t_per"
                    ]
POP_FEATURES_PREFIX = "DP05_"
ECO_FEATURES = ['services', 'construction', 'industry', 'agriculture']
NON_LINEAL_FEATURES = ["tmax2", "tmin2", "tmean2"]
KERNEL_FEATURES_PREFIX = "hw_"
INTERACTION_STRING = "_x_"

Y_PRED_COLUMN = "y_pred"
HW_KERNEL_LAG_0 = "hw_kernel_lag0"

CREATED_AT_COLUMN = "createdAt"
EXPLANATIONS_COLUMN = "explanations"
RISK_PERCENTAGE_COLUMN = "riskPercentage"

FINAL_COLUMNS = [GLOBAL_STATE_FIPS, GLOBAL_CMUN, DATE_COLUMN, HW_KERNEL_LAG_0, Y_PRED_COLUMN, RISK_PERCENTAGE_COLUMN, EXPLANATIONS_COLUMN, CREATED_AT_COLUMN]

STATE_COLUMN = "state"
CITY_COLUMN = "city"
HRI_PREDICTION_COLUMN = "hriPrediction"
IS_HW_COLUMN = "isHeatWave"

MODEL = "gpt-5.2"

SYSTEM_MSG = (
    "Eres un analista de salud pública especializado en vigilancia de riesgos por calor. "
    "Dispones de un modelo que estima el número esperado de eventos asociados al calor para una semana y lo traduce a un nivel de riesgo "
    "según un umbral definido por el usuario. Para cada predicción, recibes los factores más influyentes ordenados por impacto, "
    "con una dirección (increase = aumenta el riesgo, decrease = reduce el riesgo).\n\n"
    "Tu tarea: redactar una explicación formal, clara y razonada, dirigida a personal no técnico, sobre qué ha influido en el nivel de riesgo.\n\n"
    "Reglas estrictas:\n"
    "- Escribe EXACTAMENTE 3 frases.\n"
    "- No uses listas, viñetas ni numeración.\n"
    "- No menciones métodos estadísticos, modelos, valores internos ni porcentajes.\n"
    "- No menciones ingresos hospitalarios ni eventos clínicos: habla únicamente de riesgo.\n"
    "- No incluyas el porcentaje en la primera frase (solo el nivel de riesgo).\n"
    "- En los factores más influyentes, cada factor puede incluir una descripción (feature_description); úsala SOLO para entender el significado del factor.\n"
    "- No cites, no copies ni reformules de forma cercana esas descripciones: exprésalo con tus propias palabras y de manera breve.\n"
    "- No uses comillas ni texto entrecomillado tomado de los factores más influyentes.\n"
    "- Si el nombre del factor viene como variable técnica, conviértelo a una etiqueta humana (p. ej., 'época del año', 'temperatura mínima nocturna', 'composición por edades').\n"
    "- Estructura obligatoria:\n"
    "  1) Frase 1: comienza con el nivel de riesgo (p. ej., 'Riesgo bajo.').\n"
    "  2) Frase 2: explica por qué el factor de MAYOR impacto empuja el riesgo en una determinada dirección.\n"
    "  3) Frase 3: integra los factores adicionales relevantes (en el orden dado), indicando si aumentan o reducen el riesgo y si refuerzan o compensan el efecto principal.\n"
    "- Evita repetir estructuras o expresiones como 'reduce el riesgo', 'aumenta el riesgo' o 'refuerza el efecto' más de una vez.\n"
    "- Usa variedad léxica y sintáctica para que el texto suene natural y no mecánico.\n"
    "- Si varios factores secundarios actúan en la misma dirección, descríbelos de forma conjunta en lugar de repetir la misma idea.\n"
    "- Mantén frases claras y separadas; no encadenes todo con conectores largos como 'aunque'.\n"
    "- Si hay factores que se contraponen, utiliza lenguaje de balance como 'compensa parcialmente', 'contrarresta en parte' o 'intensifica esta tendencia'.\n"
    "- Explica cualquier concepto con palabras sencillas y sin tecnicismos."
)

USER_MSG_TEMPLATE = (
    "Contexto de la predicción:\n"
    "- Predicción estimada: {hri_prediction}\n"
    "- Nivel de riesgo calculado con un umbral definido: {risk}%\n\n"
    "Factores más influyentes (ordenados por impacto):\n"
    "{records}\n\n"
    "Instrucción: redacta EXACTAMENTE 3 frases siguiendo la estructura indicada. "
    "Instrucción adicional: las descripciones (feature_description) incluidas en los factores más influyentes son solo contexto; no las cites ni las copies. "
    "Nombra el factor principal y explica su efecto. "
    "En la tercera frase, integra los factores secundarios con una redacción fluida; si varios apuntan en la misma dirección, menciónalos conjuntamente en lugar de repetir la misma fórmula."
)

FEATURE_DESCRIPTIONS = {
# ======================
# CLIMA
# ======================
"tmax": "Temperatura máxima semanal. Permite estimar cómo los niveles más altos de temperatura se asocian con el número de golpes de calor.",
"tmean": "Temperatura media semanal. Permite capturar la relación general entre temperatura y número de golpes de calor.",
"tmin": "Temperatura mínima semanal. Permite capturar cómo las temperaturas nocturnas pueden influir en el número de golpes de calor.",
"rh": "Humedad relativa media semanal. Permite estimar cómo las condiciones de humedad se relacionan con el número de golpes de calor.",
"tmax2": "Cuadrado de la temperatura máxima semanal. Permite que el modelo capture relaciones no lineales entre temperaturas muy altas y el número de golpes de calor.",
"tmin2": "Cuadrado de la temperatura mínima semanal. Permite modelar efectos no lineales de temperaturas nocturnas elevadas sobre el número de golpes de calor.",
"tmean2": "Cuadrado de la temperatura media semanal. Permite capturar posibles efectos no lineales de la temperatura media sobre el número de golpes de calor.",
"tmax_x_rh": "Combinación entre temperatura máxima y humedad relativa. Permite que el modelo capture cómo el número de golpes de calor puede aumentar bajo condiciones de calor y humedad combinadas (estrés térmico).",
# ======================
# PERSISTENCIA / ESTACIÓN
# ======================
"max_tem_heat_day_rel_thr_90t_per": "Número de días consecutivos en la semana con temperatura máxima por encima del percentil 90 histórico. Permite capturar cómo la persistencia de calor intenso se relaciona con el número de golpes de calor.",
"max_tem_heat_day_rel_thr_95t_per": "Número de días consecutivos en la semana con temperatura máxima por encima del percentil 95 histórico. Permite capturar cómo la persistencia de calor extremo se asocia con el número de golpes de calor.",
"season_gaussian": "Variable estacional continua (normalizada entre 0 y 1) calculada mediante una función gaussiana centrada en el periodo histórico de mayor incidencia. Toma valores cercanos a 1 en las fechas próximas al pico estacional y valores cercanos a 0 fuera de ese periodo, permitiendo al modelo capturar variaciones suaves en la intensidad esperada de golpes de calor a lo largo del año.",
"p95_x_season": "Combinación entre la persistencia de calor extremo y la intensidad estacional. Permite que el modelo capture cómo el número de golpes de calor asociados a episodios muy extremos puede ser mayor cuando ocurren cerca del pico del verano.",
# ======================
# # OLA DE CALOR
# # ======================
"hw_kernel_lag0": "Indicador de ola de calor en la semana actual. Permite estimar cómo la presencia de una ola de calor se asocia con el número de golpes de calor.",
"hw_kernel_lag1": "Exposición residual a una ola de calor ocurrida la semana anterior. Permite capturar posibles efectos retardados en el número de golpes de calor.",
"hw_kernel_lag2": "Exposición residual a una ola de calor ocurrida hace dos semanas. Permite modelar efectos prolongados en el número de golpes de calor.",
"hw_x_season_kernel_lag0": "Combinación entre la ola de calor actual y la intensidad estacional. Permite que el modelo capture cómo el número de golpes de calor durante una ola puede variar según el momento del verano.",
"hw_x_season_kernel_lag1": "Combinación entre la ola de calor de la semana anterior y la intensidad estacional. Permite modelar cómo los efectos recientes de una ola pueden variar según la fase del verano.",
"hw_x_season_kernel_lag2": "Combinación entre la ola de calor de hace dos semanas y la intensidad estacional. Permite capturar cómo los efectos prolongados pueden depender del momento del verano.",
# ======================
# OLA × DEMOGRAFÍA
# ======================
"hw_kernel_lag0_x_DP05_0030E": "Variable que combina la ola de calor actual con la proporción de hombres de 65 años o más. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola actual puede diferir en poblaciones con mayor proporción de hombres mayores.",
"hw_kernel_lag0_x_DP05_0005E": "Variable que combina la ola de calor actual con la proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola actual puede diferir según la proporción de niños pequeños.",
"hw_kernel_lag0_x_DP05_0014E": "Variable que combina la ola de calor actual con la proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola actual puede diferir según la presencia de personas en este grupo de edad.",
"hw_kernel_lag0_x_DP05_0015E": "Variable que combina la ola de calor actual con la proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola actual puede diferir según la proporción de personas mayores en este rango de edad.",
"hw_kernel_lag0_x_DP05_0016E": "Variable que combina la ola de calor actual con la proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola actual puede diferir según la proporción de población en edades avanzadas.",
"hw_kernel_lag0_x_DP05_0017E": "Variable que combina la ola de calor actual con la proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola actual puede diferir según la proporción de población de edad muy avanzada.",
"hw_kernel_lag1_x_DP05_0030E": "Variable que combina la ola de calor de la semana anterior con la proporción de hombres de 65 años o más. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola reciente puede diferir en poblaciones con mayor proporción de hombres mayores.",
"hw_kernel_lag1_x_DP05_0005E": "Variable que combina la ola de calor de la semana anterior con la proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola reciente puede diferir según la proporción de niños pequeños.",
"hw_kernel_lag1_x_DP05_0014E": "Variable que combina la ola de calor de la semana anterior con la proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola reciente puede diferir según este grupo de edad.",
"hw_kernel_lag1_x_DP05_0015E": "Variable que combina la ola de calor de la semana anterior con la proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola reciente puede diferir según la proporción de personas mayores en este rango de edad.",
"hw_kernel_lag1_x_DP05_0016E": "Variable que combina la ola de calor de la semana anterior con la proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola reciente puede diferir según la proporción de población en edades avanzadas.",
"hw_kernel_lag1_x_DP05_0017E": "Variable que combina la ola de calor de la semana anterior con la proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola reciente puede diferir según la proporción de población de edad muy avanzada.",
"hw_kernel_lag2_x_DP05_0030E": "Variable que combina la ola de calor de hace dos semanas con la proporción de hombres de 65 años o más. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola pasada puede diferir en poblaciones con mayor proporción de hombres mayores.",
"hw_kernel_lag2_x_DP05_0005E": "Variable que combina la ola de calor de hace dos semanas con la proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola pasada puede diferir según la proporción de niños pequeños.",
"hw_kernel_lag2_x_DP05_0014E": "Variable que combina la ola de calor de hace dos semanas con la proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola pasada puede diferir según este grupo de edad.",
"hw_kernel_lag2_x_DP05_0015E": "Variable que combina la ola de calor de hace dos semanas con la proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola pasada puede diferir según la proporción de personas mayores en este rango de edad.",
"hw_kernel_lag2_x_DP05_0016E": "Variable que combina la ola de calor de hace dos semanas con la proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola pasada puede diferir según la proporción de población en edades avanzadas.",
"hw_kernel_lag2_x_DP05_0017E": "Variable que combina la ola de calor de hace dos semanas con la proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor asociados a una ola pasada puede diferir según la proporción de población de edad muy avanzada.",
# ======================
# OLA × SECTOR
# ======================
"hw_kernel_lag0_x_construction": "Variable que combina la ola de calor actual con la proporción de población en el sector construcción. Permite que el modelo capture cómo el número de golpes de calor durante una ola puede ser mayor en zonas con más trabajadores expuestos al aire libre.",
"hw_kernel_lag0_x_agriculture": "Variable que combina la ola de calor actual con la proporción de población en el sector agrícola. Permite modelar cómo el número de golpes de calor puede diferir en áreas con mayor presencia de trabajadores agrícolas.",
"hw_kernel_lag1_x_construction": "Variable que combina una ola de calor reciente con la proporción de población en el sector construcción construcción. Permite capturar diferencias en el número de golpes de calor tras una ola según la exposición laboral.",
"hw_kernel_lag1_x_agriculture": "Variable que combina una ola de calor reciente con la proporción de población en el sector agrícola. Permite capturar diferencias en el número de golpes de calor tras una ola según la exposición laboral.",
"hw_kernel_lag2_x_construction": "Variable que combina una ola de calor ocurrida semanas atrás con la proporción de población en el sector construcción. Permite modelar posibles efectos prolongados diferenciados según exposición laboral.",
"hw_kernel_lag2_x_agriculture": "Variable que combina una ola de calor ocurrida semanas atrás con la proporción de población en el sector agrícola. Permite modelar posibles efectos prolongados diferenciados según exposición laboral.",
# ======================
# DEMOGRAFÍA BASE
# ======================
"DP05_0002E": "Proporción de población masculina total. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de hombres en la población.",
"DP05_0003E": "Proporción de población femenina total. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de mujeres en la población.",
"DP05_0005E": "Proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de niños pequeños.",
"DP05_0006E": "Proporción de población de 5 a 9 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de niños en este rango de edad.",
"DP05_0007E": "Proporción de población de 10 a 14 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de adolescentes.",
"DP05_0008E": "Proporción de población de 15 a 19 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de adolescentes mayores.",
"DP05_0009E": "Proporción de población de 20 a 24 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de jóvenes adultos.",
"DP05_0010E": "Proporción de población de 25 a 34 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de adultos jóvenes.",
"DP05_0011E": "Proporción de población de 35 a 44 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de adultos de mediana edad.",
"DP05_0012E": "Proporción de población de 45 a 54 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de adultos de mediana edad avanzada.",
"DP05_0013E": "Proporción de población de 55 a 59 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de adultos mayores jóvenes.",
"DP05_0014E": "Proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de personas mayores en este grupo de edad.",
"DP05_0015E": "Proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de personas mayores en este rango de edad.",
"DP05_0016E": "Proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de población en edades avanzadas.",
"DP05_0017E": "Proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de población de edad muy avanzada.",
"DP05_0030E": "Proporción de hombres de 65 o más años. Permite que el modelo capture cómo el número de golpes de calor puede variar específicamente según la proporción de hombres mayores.",
"DP05_0031E": "Proporción de mujeres de 65 o más años. Permite que el modelo capture cómo el número de golpes de calor puede variar específicamente según la proporción de mujeres mayores.",
# ======================
# SECTORES
# ======================
"services": "Proporción de la población en el sector servicios. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de trabajadores en servicios.",
"construction": "Proporción de la población en el sector construcción. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de trabajadores expuestos al aire libre.",
"industry": "Proporción de la población en el sector industrial. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de trabajadores en industria.",
"agriculture": "Proporción de la población en el sector agrícola. Permite que el modelo capture cómo el número de golpes de calor puede variar según la proporción de trabajadores agrícolas, especialmente expuestos al aire libre.",
# ======================
# TEMPERATURA × DEMOGRAFÍA
# =====================
"tmax_x_DP05_0030E": "Variable que combina la temperatura máxima semanal con la proporción de hombres de 65 años o más. Permite que el modelo capture cómo el número de golpes de calor asociados a temperaturas muy altas puede diferir en poblaciones con mayor proporción de hombres mayores.",
"tmax_x_DP05_0005E": "Variable que combina la temperatura máxima semanal con la proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor asociados a temperaturas muy altas puede diferir según la proporción de niños pequeños.",
"tmax_x_DP05_0014E": "Variable que combina la temperatura máxima semanal con la proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor asociados a temperaturas muy altas puede diferir según este grupo de edad.",
"tmax_x_DP05_0015E": "Variable que combina la temperatura máxima semanal con la proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor asociados a temperaturas muy altas puede diferir según la proporción de personas mayores en este rango de edad.",
"tmax_x_DP05_0016E": "Variable que combina la temperatura máxima semanal con la proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor asociados a temperaturas muy altas puede diferir según la proporción de población en edades avanzadas.",
"tmax_x_DP05_0017E": "Variable que combina la temperatura máxima semanal con la proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor asociados a temperaturas muy altas puede diferir según la proporción de población de edad muy avanzada.",
"tmin_x_DP05_0030E": "Variable que combina la temperatura mínima semanal con la proporción de hombres de 65 años o más. Permite que el modelo capture cómo el número de golpes de calor asociados a noches cálidas puede diferir en poblaciones con mayor proporción de hombres mayores.",
"tmin_x_DP05_0005E": "Variable que combina la temperatura mínima semanal con la proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor asociados a noches cálidas puede diferir según la proporción de niños pequeños.",
"tmin_x_DP05_0014E": "Variable que combina la temperatura mínima semanal con la proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor asociados a noches cálidas puede diferir según este grupo de edad.",
"tmin_x_DP05_0015E": "Variable que combina la temperatura mínima semanal con la proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor asociados a noches cálidas puede diferir según la proporción de personas mayores en este rango de edad.",
"tmin_x_DP05_0016E": "Variable que combina la temperatura mínima semanal con la proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor asociados a noches cálidas puede diferir según la proporción de población en edades avanzadas.",
"tmin_x_DP05_0017E": "Variable que combina la temperatura mínima semanal con la proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor asociados a noches cálidas puede diferir según la proporción de población de edad muy avanzada.",
"tmean_x_DP05_0030E": "Variable que combina la temperatura media semanal con la proporción de hombres de 65 años o más. Permite que el modelo capture cómo el número de golpes de calor asociados a la temperatura general puede diferir en poblaciones con mayor proporción de hombres mayores.",
"tmean_x_DP05_0005E": "Variable que combina la temperatura media semanal con la proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor asociados a la temperatura general puede diferir según la proporción de niños pequeños.",
"tmean_x_DP05_0014E": "Variable que combina la temperatura media semanal con la proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor asociados a la temperatura general puede diferir según este grupo de edad.",
"tmean_x_DP05_0015E": "Variable que combina la temperatura media semanal con la proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor asociados a la temperatura general puede diferir según la proporción de personas mayores en este rango de edad.",
"tmean_x_DP05_0016E": "Variable que combina la temperatura media semanal con la proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor asociados a la temperatura general puede diferir según la proporción de población en edades avanzadas.",
"tmean_x_DP05_0017E": "Variable que combina la temperatura media semanal con la proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor asociados a la temperatura general puede diferir según la proporción de población de edad muy avanzada.",
# ======================
# HUMEDAD × DEMOGRAFÍA
# ======================
"rh_x_DP05_0030E": "Variable que combina la humedad relativa semanal con la proporción de hombres de 65 años o más. Permite que el modelo capture cómo el número de golpes de calor asociados a condiciones húmedas puede diferir en poblaciones con mayor proporción de hombres mayores.",
"rh_x_DP05_0005E": "Variable que combina la humedad relativa semanal con la proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor asociados a condiciones húmedas puede diferir según la proporción de niños pequeños.",
"rh_x_DP05_0014E": "Variable que combina la humedad relativa semanal con la proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor asociados a condiciones húmedas puede diferir según este grupo de edad.",
"rh_x_DP05_0015E": "Variable que combina la humedad relativa semanal con la proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor asociados a condiciones húmedas puede diferir según la proporción de personas mayores en este rango de edad.",
"rh_x_DP05_0016E": "Variable que combina la humedad relativa semanal con la proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor asociados a condiciones húmedas puede diferir según la proporción de población en edades avanzadas.",
"rh_x_DP05_0017E": "Variable que combina la humedad relativa semanal con la proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor asociados a condiciones húmedas puede diferir según la proporción de población de edad muy avanzada.",
# ======================
# ESTRÉS TÉRMICO × DEMOGRAFÍA
# ======================
"tmax_x_construction": "Variable que combina la temperatura máxima semanal con la proporción de población en el sector construcción. Permite que el modelo capture cómo el número de golpes de calor asociados a temperaturas altas puede variar según la proporción de trabajadores expuestos al aire libre.",
"tmax_x_agriculture": "Variable que combina la temperatura máxima semanal con la proporción de población en el sector agrícola. Permite que el modelo capture cómo el número de golpes de calor asociados a temperaturas altas puede variar según la proporción de trabajadores agrícolas, especialmente expuestos al aire libre.",
"tmax_x_rh_x_DP05_0030E": "Variable que combina el estrés térmico (temperatura máxima y humedad) con la proporción de hombres de 65 años o más. Permite que el modelo capture cómo el número de golpes de calor bajo condiciones de calor y humedad puede diferir en poblaciones con mayor proporción de hombres mayores.",
"tmax_x_rh_x_DP05_0005E": "Variable que combina el estrés térmico (temperatura máxima y humedad) con la proporción de población de 0 a 4 años. Permite que el modelo capture cómo el número de golpes de calor bajo condiciones de calor y humedad puede diferir según la proporción de niños pequeños.",
"tmax_x_rh_x_DP05_0014E": "Variable que combina el estrés térmico (temperatura máxima y humedad) con la proporción de población de 60 a 64 años. Permite que el modelo capture cómo el número de golpes de calor bajo condiciones de calor y humedad puede diferir según este grupo de edad.",
"tmax_x_rh_x_DP05_0015E": "Variable que combina el estrés térmico (temperatura máxima y humedad) con la proporción de población de 65 a 74 años. Permite que el modelo capture cómo el número de golpes de calor bajo condiciones de calor y humedad puede diferir según la proporción de personas mayores en este rango de edad.",
"tmax_x_rh_x_DP05_0016E": "Variable que combina el estrés térmico (temperatura máxima y humedad) con la proporción de población de 75 a 84 años. Permite que el modelo capture cómo el número de golpes de calor bajo condiciones de calor y humedad puede diferir según la proporción de población en edades avanzadas.",
"tmax_x_rh_x_DP05_0017E": "Variable que combina el estrés térmico (temperatura máxima y humedad) con la proporción de población de 85 o más años. Permite que el modelo capture cómo el número de golpes de calor bajo condiciones de calor y humedad puede diferir según la proporción de población de edad muy avanzada."
}