from unittest.mock import AsyncMock, MagicMock

import pytest

from pht_api.application.measurement_services import CreateMeasurementInput, MeasurementCreatorService
from pht_api.domain.measurement.repositories import MeasurementPatientRepository, MeasurementRepository
from pht_api.shared.events import EventBus


class TestMeasurementCreatorService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=MeasurementRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._measurement_patient_repository = MagicMock(spec=MeasurementPatientRepository)
        self._service = MeasurementCreatorService(
            repository=self._repository,
            event_bus=self._event_bus,
            measurement_patient_repository=self._measurement_patient_repository,
        )

    @pytest.mark.asyncio
    async def test_execute_creates_measurement_successfully(self) -> None:
        measurement_input = CreateMeasurementInput(
            measure_id="test-id",
            meas_type="urine",
            ph=[],
            hematuria_score=[],
            f0=[],
            f1=[],
            f2=[],
            f3=[],
            f4=[],
            f5=[],
            f6=[],
            f7=[],
            cartridge_id=None,
            conductivity=[],
            user_id="an_external_id",
            last_urine=None,
            unit_id=None,
            urine_id=None,
            center_id=None,
            device_id=None,
            post_assembly_calibration=None,
            w_reference_id=None,
            screen_id=None,
            water_reference_8b=None,
            img=[],
            id=None,
            real=[],
            cond_value=None,
            usg=None,
            color_chart=None,
            analysis_date=None,
            last_measurement=None,
            score=None,
            organization_id=None,
            clear=[],
            devices=None,
            model=None,
            prediction_precision=None,
            last_measurement_id=None,
        )

        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()
        self._measurement_patient_repository.exists = AsyncMock(return_value=True)

        await self._service.execute(measurement_input)

        self._repository.save.assert_called_once()
        saved_measurement = self._repository.save.call_args[0][0]
        assert saved_measurement.id == "test-id"
        assert saved_measurement.type == "urine"

        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert len(call_args[0]) > 0
        assert all(event.type == "pht.measurements.created" for event in call_args[0])

        self._measurement_patient_repository.exists.assert_called_once_with("an_external_id")
        self._measurement_patient_repository.save.assert_not_called()

    @pytest.mark.asyncio
    async def test_execute_publishes_measurement_events(self) -> None:
        measurement_input = CreateMeasurementInput(
            measure_id="test-id-2",
            meas_type="waterflush",
            ph=[1.0, 2.0],
            hematuria_score=[],
            f0=[],
            f1=[],
            f2=[],
            f3=[],
            f4=[],
            f5=[],
            f6=[],
            f7=[],
            cartridge_id="cart-123",
            conductivity=[10.0],
            user_id="user-123",
            last_urine=None,
            unit_id=None,
            urine_id=None,
            center_id=None,
            device_id=None,
            post_assembly_calibration=None,
            w_reference_id=None,
            screen_id=None,
            water_reference_8b=None,
            img=[],
            id=None,
            real=[],
            cond_value=None,
            usg=None,
            color_chart=None,
            analysis_date=None,
            last_measurement=None,
            score=None,
            organization_id=None,
            clear=[],
            devices=None,
            model=None,
            prediction_precision=None,
            last_measurement_id=None,
        )

        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()
        self._measurement_patient_repository.exists = AsyncMock(return_value=False)
        self._measurement_patient_repository.save = AsyncMock()

        await self._service.execute(measurement_input)

        self._event_bus.publish.assert_called_once()
        self._repository.save.assert_called_once()
        saved_measurement = self._repository.save.call_args[0][0]

        assert saved_measurement.id == "test-id-2"
        assert saved_measurement.type == "waterflush"
        assert saved_measurement.data["measure_id"] == "test-id-2"
        assert saved_measurement.data["meas_type"] == "waterflush"

        self._measurement_patient_repository.exists.assert_called_once_with("user-123")
        self._measurement_patient_repository.save.assert_called_once_with("user-123")

    @pytest.mark.asyncio
    async def test_execute_saves_measurement_patient_when_not_exists(self) -> None:
        measurement_input = CreateMeasurementInput(
            measure_id="m-id",
            meas_type="urine",
            ph=[],
            hematuria_score=[],
            f0=[],
            f1=[],
            f2=[],
            f3=[],
            f4=[],
            f5=[],
            f6=[],
            f7=[],
            cartridge_id=None,
            conductivity=[],
            user_id="patient-99",
            last_urine=None,
            unit_id=None,
            urine_id=None,
            center_id=None,
            device_id=None,
            post_assembly_calibration=None,
            w_reference_id=None,
            screen_id=None,
            water_reference_8b=None,
            img=[],
            id=None,
            real=[],
            cond_value=None,
            usg=None,
            color_chart=None,
            analysis_date=None,
            last_measurement=None,
            score=None,
            organization_id=None,
            clear=[],
            devices=None,
            model=None,
            prediction_precision=None,
            last_measurement_id=None,
        )
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()
        self._measurement_patient_repository.exists = AsyncMock(return_value=False)
        self._measurement_patient_repository.save = AsyncMock()

        await self._service.execute(measurement_input)

        self._measurement_patient_repository.exists.assert_called_once_with("patient-99")
        self._measurement_patient_repository.save.assert_called_once_with("patient-99")

    @pytest.mark.asyncio
    async def test_execute_does_not_save_measurement_patient_when_exists(self) -> None:
        measurement_input = CreateMeasurementInput(
            measure_id="m-id",
            meas_type="urine",
            ph=[],
            hematuria_score=[],
            f0=[],
            f1=[],
            f2=[],
            f3=[],
            f4=[],
            f5=[],
            f6=[],
            f7=[],
            cartridge_id=None,
            conductivity=[],
            user_id="patient-99",
            last_urine=None,
            unit_id=None,
            urine_id=None,
            center_id=None,
            device_id=None,
            post_assembly_calibration=None,
            w_reference_id=None,
            screen_id=None,
            water_reference_8b=None,
            img=[],
            id=None,
            real=[],
            cond_value=None,
            usg=None,
            color_chart=None,
            analysis_date=None,
            last_measurement=None,
            score=None,
            organization_id=None,
            clear=[],
            devices=None,
            model=None,
            prediction_precision=None,
            last_measurement_id=None,
        )
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()
        self._measurement_patient_repository.exists = AsyncMock(return_value=True)
        self._measurement_patient_repository.save = AsyncMock()

        await self._service.execute(measurement_input)

        self._measurement_patient_repository.exists.assert_called_once_with("patient-99")
        self._measurement_patient_repository.save.assert_not_called()
