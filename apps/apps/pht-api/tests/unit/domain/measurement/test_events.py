from pht_api.domain.measurement.events import MeasurementCreatedEvent
from pht_api.shared.timestamps import now_utc


class TestMeasurementCreatedEvent:
    def test_create_event(self) -> None:
        measurement_id = "test-measurement-id"
        measurement_user_id = "test-user-id"
        measurement_type = "urine"
        created_at = now_utc()

        event = MeasurementCreatedEvent.create(
            id_=measurement_id,
            user_id=measurement_user_id,
            type_=measurement_type,
            created_at=created_at,
        )

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.measurements.created"
        assert event.attributes == {
            "id": measurement_id,
            "user_id": measurement_user_id,
            "type": measurement_type,
            "created_at": created_at.isoformat(),
        }

    def test_create_event_with_different_types(self) -> None:
        created_at = now_utc()

        urine_event = MeasurementCreatedEvent.create(
            id_="urine-id",
            user_id="test-user-id",
            type_="urine",
            created_at=created_at,
        )
        assert urine_event.attributes["type"] == "urine"

        waterflush_event = MeasurementCreatedEvent.create(
            id_="waterflush-id",
            user_id="test-user-id",
            type_="waterflush",
            created_at=created_at,
        )
        assert waterflush_event.attributes["type"] == "waterflush"
