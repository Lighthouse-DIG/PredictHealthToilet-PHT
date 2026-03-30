import time
from deep_translator import GoogleTranslator

from schemas.explanations import DHSExplanation
from schemas.explanations import Language


def translate_dehydration_state_texts(
    explainability_text: str | None, recommendation_text: str | None, 
    translation_languages: list[Language]
) -> list[DHSExplanation]:
    if explainability_text is None:
        explainability_text = "No hay explicabilidad disponible."
    if recommendation_text is None:
        recommendation_text = "No hay recomendación disponible."
    
    translation_languages_codes = [lang.value for lang in translation_languages if lang != Language.SPANISH]

    # You can pass more than one object in body.
    body = [explainability_text, recommendation_text]

    explainability_translation = {'es': explainability_text}
    recommendation_translation = {'es': recommendation_text}

    time.sleep(0.35)  # Small delay to avoid hitting rate limits

    for code in translation_languages_codes:
        try:
            response = GoogleTranslator('es', code).translate_batch(body)

            explainability_translation[code] = response[0]
            recommendation_translation[code] = response[1]
        except Exception as e:
            print(f"Error generating translation: {e}. It will be send in original language 'es' instead of {code}.")
        
        time.sleep(0.1)  # Small delay to avoid hitting rate limits

    explanations = []
    for lang in translation_languages:
        explanations.append(DHSExplanation(
            language=lang,
            explanation=explainability_translation.get(lang.value, explainability_text),
            recommendation=recommendation_translation.get(lang.value, recommendation_text)
        ))

    return explanations
