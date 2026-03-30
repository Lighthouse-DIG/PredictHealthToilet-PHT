from typing import Any

from pydantic import BaseModel

from pht_api.domain.measurement.aggregates import Measurement
from pht_api.domain.measurement.repositories import MeasurementPatientRepository, MeasurementRepository
from pht_api.shared.events import EventBus


class CreateMeasurementInput(BaseModel):
    measure_id: str
    ph: list[float]
    hematuria_score: list[float]
    f0: list[float]
    f1: list[float]
    f2: list[float]
    f3: list[float]
    f4: list[float]
    f5: list[float]
    f6: list[float]
    f7: list[float]
    cartridge_id: str | None
    conductivity: list[float]
    user_id: str
    last_urine: str | None
    unit_id: str | None
    urine_id: str | None
    center_id: str | None
    device_id: str | None
    post_assembly_calibration: dict[str, Any] | None
    w_reference_id: str | None
    screen_id: str | None
    water_reference_8b: dict[str, list[float]] | None
    img: list[float]
    id: str | None
    meas_type: str
    real: list[float]
    cond_value: float | None
    usg: float | None
    color_chart: int | None
    analysis_date: int | None
    last_measurement: str | None
    score: int | None
    organization_id: str | None
    clear: list[float]
    devices: dict[str, str] | None
    model: dict[str, list[float]] | None
    prediction_precision: str | None
    last_measurement_id: str | None


class MeasurementCreatorService:
    __slots__ = ("_event_bus", "_measurement_patient_repository", "_repository")

    def __init__(self, repository: MeasurementRepository, event_bus: EventBus, measurement_patient_repository: MeasurementPatientRepository) -> None:
        self._repository = repository
        self._event_bus = event_bus
        self._measurement_patient_repository = measurement_patient_repository

    async def execute(self, measurement_input: CreateMeasurementInput) -> None:
        measurement = Measurement.create(
            id_=measurement_input.measure_id,
            user_id=measurement_input.user_id,
            type_=measurement_input.meas_type,
            data=measurement_input.model_dump(),
        )

        await self._repository.save(measurement)

        await self._event_bus.publish(*measurement.pull_events())

        if not await self._measurement_patient_repository.exists(measurement_input.user_id):
            await self._measurement_patient_repository.save(measurement_input.user_id)
