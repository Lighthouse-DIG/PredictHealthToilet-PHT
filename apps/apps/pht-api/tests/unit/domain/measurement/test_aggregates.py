from pht_api.domain.measurement.events import MeasurementCreatedEvent
from pht_api.shared.timestamps import now_utc
from tests.fixtures.measurement_fields_mother import MeasurementMother


class TestMeasurement:
    def test_create_measurement(self) -> None:
        measurement_id = "test-measurement-id"
        measurement_user_id = "test-user-id"
        measurement_type = "urine"
        measurement_data = {
            "measureID": measurement_id,
            "measType": measurement_type,
            "pH": [7.0, 7.1, 7.2],
            "hematuria_score": [],
            "F0": [100.0, 101.0, 102.0],
        }

        before_creation = now_utc()
        measurement = MeasurementMother.create(
            id_=measurement_id,
            user_id=measurement_user_id,
            type_=measurement_type,
            data=measurement_data,
        )
        after_creation = now_utc()

        assert measurement.id == measurement_id
        assert measurement.user_id == measurement_user_id
        assert measurement.type == measurement_type
        assert measurement.data == measurement_data

        assert measurement.created_at >= before_creation
        assert measurement.created_at <= after_creation
        assert measurement.updated_at >= before_creation
        assert measurement.updated_at <= after_creation
        assert measurement.created_at == measurement.updated_at
        assert measurement.deleted_at is None

        events = measurement.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], MeasurementCreatedEvent)

    def test_create_measurement_with_random_data(self) -> None:
        measurement = MeasurementMother.random()

        assert measurement.id is not None
        assert measurement.user_id is not None
        assert measurement.type is not None
        assert measurement.data is not None
        assert "measureID" in measurement.data
        assert "measType" in measurement.data
        assert measurement.data["measureID"] == measurement.id
        assert measurement.data["measType"] == measurement.type

        assert measurement.created_at is not None
        assert measurement.updated_at is not None
        assert measurement.created_at == measurement.updated_at
        assert measurement.deleted_at is None

        events = measurement.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], MeasurementCreatedEvent)
