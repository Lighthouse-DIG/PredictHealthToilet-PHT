from pht_api.domain.analytics.aggregates import Biomarker
from pht_api.domain.analytics.events import BiomarkerCreatedEvent
from pht_api.domain.analytics.fields import BiomarkerHydrationScoreExplanation, BiomarkerId
from pht_api.domain.user.fields import UserLanguage
from pht_api.shared.timestamps import now_utc
from tests.fixtures.persona_fields_mother import PersonaExternalIdMother


class TestBiomarker:
    def test_create_records_event_and_has_correct_properties(self) -> None:
        biomarker_id = BiomarkerId("b0a1b2c3-d4e5-4f6a-8b9c-0d1e2f3a4b5c")
        patient_id = PersonaExternalIdMother.random()
        score_explanations = [
            BiomarkerHydrationScoreExplanation(language=UserLanguage.EN, explanation="Well hydrated."),
            BiomarkerHydrationScoreExplanation(language=UserLanguage.ES, explanation="Bien hidratado."),
        ]

        before = now_utc()
        biomarker = Biomarker.create(
            id_=biomarker_id,
            patient_id=patient_id,
            usg=1.010,
            conductivity=15.5,
            volume=200.0,
            flowmetry=12.0,
            hematuria=0.0,
            ph=6.2,
            colorimetry=1,
            hydration_score=85,
            score_explanations=score_explanations,
            occurred_at=now_utc(),
        )
        after = now_utc()

        assert biomarker.id == biomarker_id
        assert biomarker.patient_id == patient_id
        assert biomarker.usg == 1.010
        assert biomarker.conductivity == 15.5
        assert biomarker.volume == 200.0
        assert biomarker.flowmetry == 12.0
        assert biomarker.hematuria == 0.0
        assert biomarker.ph == 6.2
        assert biomarker.colorimetry == 1
        assert biomarker.hydration_score == 85
        assert len(biomarker.score_explanations) == 2
        assert biomarker.score_explanations[0].language == UserLanguage.EN
        assert biomarker.score_explanations[0].explanation == "Well hydrated."
        assert biomarker.score_explanations[1].language == UserLanguage.ES
        assert biomarker.created_at >= before
        assert biomarker.created_at <= after
        assert biomarker.updated_at == biomarker.created_at
        assert biomarker.deleted_at is None

        events = biomarker.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], BiomarkerCreatedEvent)
        assert events[0].type == "pht.analytics.biomarker_created"
        assert events[0].attributes["id"] == str(biomarker_id)
        assert events[0].attributes["patient_id"] == str(patient_id)
        assert events[0].attributes["hydration_score"] == 85
        assert "created_at" in events[0].attributes

    def test_create_with_empty_explanations(self) -> None:
        biomarker = Biomarker.create(
            id_=BiomarkerId("id-1"),
            patient_id=PersonaExternalIdMother.random(),
            usg=1.0,
            conductivity=0.0,
            volume=0.0,
            flowmetry=0.0,
            hematuria=0.0,
            ph=7.0,
            colorimetry=0,
            hydration_score=50,
            score_explanations=[],
            occurred_at=now_utc(),
        )

        assert biomarker.score_explanations == []
        events = biomarker.pull_events()
        assert len(events) == 1
        assert events[0].type == "pht.analytics.biomarker_created"
