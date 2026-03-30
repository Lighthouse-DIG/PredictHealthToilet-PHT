import time
from deep_translator import GoogleTranslator

from schemas.explanations import PopulationDehydrationExplanation, Language


def translate_explainability_texts(
    explainability_text: str | None, 
    translation_languages: list[Language]
) -> list[PopulationDehydrationExplanation]:
    if explainability_text is None:
        explainability_text = "No hay explicabilidad disponible."
    
    translation_languages_codes = [lang.value for lang in translation_languages if lang != Language.SPANISH]

    explainability_translation = {'es': explainability_text}

    time.sleep(0.35)  # Small delay to avoid hitting rate limits

    for code in translation_languages_codes:
        try:
            response = GoogleTranslator('es', code).translate(text=explainability_text)
            explainability_translation[code] = response
        except Exception as e:
            print(f"Error generating translation: {e}. It will be sent in original language 'es' instead of {code}.")
        
        time.sleep(0.1)  # Small delay to avoid hitting rate limits

    explanations = []
    for lang in translation_languages:
        explanations.append(PopulationDehydrationExplanation(
            language=lang,
            explanation=explainability_translation.get(lang.value, explainability_text)
        ))

    return explanations
