from schemas.user_profile import ActivityLevel, CaffeineLevel
from schemas.hydration_state_recommendation import RecommendationVariables
from schemas.hydration_state_sm import States


def build_recommendation(v: RecommendationVariables) -> str:
    """
    Generate a hydration recommendation based on the patient's variables.
    """
    # Risk-derived indicators
    fluid_loss = any([
        v.profile_heavy_sweating_24h,
        v.profile_vomit_diarrhea_48h,
        v.profile_fever_48h,
        v.weather_is_heat_wave,
        v.profile_activity_level_24h == ActivityLevel.ACTIVITY_HIGH
    ])

    gi_loss = v.profile_vomit_diarrhea_48h
    high_stimulants = (v.profile_caffeine_level_24h == CaffeineLevel.CAFFEINE_HIGH) or v.profile_alcohol_24h
    cardio_caution = v.clinical_history_heart_disease or v.clinical_history_diuretics
    metabolic_caution = v.clinical_history_diabetes or v.clinical_history_sglt2_inhibitor

    parts = []

    if v.actual_hydration_state == States.E0:
        parts.append(
            "Mantenga una buena hidratación: beba agua de forma regular a lo largo del día "
            "(con las comidas y entre ellas)."
        )

        if fluid_loss:
            parts.append(
                "Dado que puede estar perdiendo más líquidos (calor, sudoración, enfermedad "
                "o actividad elevada), añada un vaso extra de agua y considere un tentempié "
                "salado o una bebida con electrolitos."
            )

        if high_stimulants:
            parts.append(
                "Limite el consumo de alcohol y cafeína elevada hoy, y añada un vaso de agua "
                "por cada bebida con cafeína o alcohólica."
            )

        if cardio_caution:
            parts.append(
                "Si tiene enfermedad cardíaca o toma diuréticos, siga las indicaciones de su "
                "profesional sanitario y evite forzar grandes volúmenes de líquido rápidamente."
            )

        if metabolic_caution:
            parts.append(
                "Si tiene diabetes o toma un inhibidor SGLT2, controle la glucosa y aumente la "
                "hidratación durante el calor o la enfermedad; consulte si se encuentra mal."
            )

    elif v.actual_hydration_state == States.E1:
        parts.append(
            "Deshidratación leve: aumente la ingesta de líquidos ahora—intente beber "
            "1–2 vasos adicionales (250–500 mL) durante las próximas 2 horas."
        )

        if fluid_loss:
            parts.append(
                "Incluya electrolitos (solución de rehidratación oral o bebida con electrolitos "
                "baja en azúcar), especialmente con calor, sudoración intensa, fiebre, "
                "vómitos/diarrea o actividad elevada."
            )
        else:
            parts.append(
                "El agua suele ser suficiente; añada electrolitos si suda mucho o se siente mareado."
            )

        if high_stimulants:
            parts.append(
                "Reduzca la cafeína y evite el alcohol hasta mejorar la hidratación; "
                "acompañe cada bebida con cafeína con un vaso extra de agua."
            )

        if cardio_caution:
            parts.append(
                "Si tiene enfermedad cardíaca o usa diuréticos, aumente los líquidos de forma "
                "gradual y considere consultar con su profesional sanitario para límites personalizados."
            )

        if metabolic_caution:
            parts.append(
                "Si tiene diabetes o toma un inhibidor SGLT2, controle la glucosa; "
                "consulte si los síntomas empeoran o no puede retener líquidos."
            )

    elif v.actual_hydration_state == States.E2:
        parts.append(
            "Deshidratación moderada: inicie rehidratación oral ahora—tome sorbos de "
            "500–1000 mL durante 2–4 horas (preferiblemente solución de rehidratación oral)."
        )

        if gi_loss or v.profile_fever_48h:
            parts.append(
                "Si hay vómitos, diarrea o fiebre, priorice la solución de rehidratación oral "
                "en sorbos pequeños y frecuentes; evite bebidas muy azucaradas."
            )

        if v.weather_is_heat_wave or v.profile_heavy_sweating_24h or v.profile_activity_level_24h >= ActivityLevel.ACTIVITY_MED:
            parts.append(
                "Evite el calor y la actividad física intensa; descanse en un lugar fresco "
                "y continúe con electrolitos."
            )

        if high_stimulants:
            parts.append(
                "Evite el alcohol y mantenga la cafeína baja hasta estar completamente rehidratado."
            )

        parts.append(
            "Si no mejora en unas horas, o los síntomas son importantes (mareo, desmayo, "
            "confusión, orina muy oscura), contacte con un profesional sanitario."
        )

        if cardio_caution:
            parts.append(
                "Con enfermedad cardíaca o diuréticos, busque asesoramiento médico de forma "
                "precoz para evitar sobrecarga de líquidos o alteraciones electrolíticas."
            )

        if metabolic_caution:
            parts.append(
                "Con diabetes o inhibidores SGLT2, controle la glucosa y considere medir "
                "cetonas durante la enfermedad; acuda a un profesional si se encuentra muy mal."
            )

    elif v.actual_hydration_state == States.E3:
        parts.append(
            "Deshidratación grave: busque atención médica urgente de inmediato "
            "(mismo día o urgencias)."
        )

        parts.append(
            "No retrase la atención si presenta mareo, confusión, desmayo, muy poca orina "
            "o no puede retener líquidos."
        )

        if cardio_caution:
            parts.append(
                "Con enfermedad cardíaca o diuréticos, la evaluación urgente es especialmente importante."
            )

        if metabolic_caution:
            parts.append(
                "Con diabetes o inhibidores SGLT2, la evaluación urgente es crucial—"
                "la deshidratación durante una enfermedad puede ser peligrosa."
            )

        if gi_loss or v.profile_fever_48h or v.weather_is_heat_wave or v.profile_heavy_sweating_24h:
            parts.append(
                "Mientras espera atención, tome pequeños sorbos de solución de rehidratación oral "
                "si es posible, pero priorice la evaluación médica."
            )

    elif v.actual_hydration_state == States.E4:
        parts.append(
            "Recuperación tras deshidratación: mantenga una ingesta constante con "
            "bebidas pequeñas y frecuentes a lo largo del día y con las comidas."
        )

        if fluid_loss:
            parts.append(
                "Continúe con electrolitos durante las próximas 24 horas si persisten el calor, "
                "la sudoración, la fiebre, los vómitos o la diarrea."
            )

        parts.append(
            "Reanude la actividad de forma gradual y evite ejercicio intenso con calor "
            "hasta que la orina sea clara y los síntomas hayan desaparecido."
        )

        if high_stimulants:
            parts.append(
                "Limite el alcohol y la cafeína elevada hasta la recuperación completa."
            )

        if cardio_caution:
            parts.append(
                "Si tiene enfermedad cardíaca o toma diuréticos, siga el plan indicado por su "
                "profesional sanitario y vigile la aparición de hinchazón o dificultad respiratoria."
            )

        if metabolic_caution:
            parts.append(
                "Si tiene diabetes o toma un inhibidor SGLT2, controle la glucosa de cerca durante "
                "la recuperación y consulte si reaparecen los síntomas."
            )

    return " ".join(parts)
