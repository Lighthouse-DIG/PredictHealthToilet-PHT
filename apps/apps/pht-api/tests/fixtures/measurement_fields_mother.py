from typing import Any

from faker import Faker

from pht_api.domain.measurement.aggregates import Measurement

_faker = Faker()


class MeasurementIdMother:
    @staticmethod
    def random() -> str:
        return _faker.uuid4()

    @staticmethod
    def create(value: str) -> str:
        return value


class MeasurementMother:
    @staticmethod
    def random(
        id_: str | None = None,
        user_id: str | None = None,
        type_: str | None = None,
        data: dict[str, Any] | None = None,
    ) -> Measurement:
        if id_ is None:
            id_ = _faker.uuid4()
        if user_id is None:
            user_id = _faker.uuid4()
        if type_ is None:
            type_ = _faker.random.choice(["urine", "waterflush"])
        if data is None:
            data = {
                "measureID": id_,
                "measType": type_,
                "pH": [float(_faker.random.randint(0, 14)) for _ in range(3)],
                "hematuria_score": [],
                "F0": [float(_faker.random.randint(0, 1000)) for _ in range(3)],
                "F1": [float(_faker.random.randint(0, 1000)) for _ in range(3)],
                "F2": [float(_faker.random.randint(0, 1000)) for _ in range(3)],
                "F3": [float(_faker.random.randint(0, 1000)) for _ in range(3)],
                "F4": [float(_faker.random.randint(0, 1000)) for _ in range(3)],
                "F5": [float(_faker.random.randint(0, 1000)) for _ in range(3)],
                "F6": [float(_faker.random.randint(0, 1000)) for _ in range(3)],
                "F7": [float(_faker.random.randint(0, 1000)) for _ in range(3)],
                "cartridgeID": str(_faker.random.randint(1000, 9999)),
                "conductivity": [float(_faker.random.randint(0, 100)) for _ in range(3)],
                "img": [float(_faker.random.randint(-100, 100)) for _ in range(3)],
                "real": [float(_faker.random.randint(0, 100)) for _ in range(3)],
            }
        else:
            # Ensure measureID and measType are in data
            if "measureID" not in data:
                data["measureID"] = id_
            if "measType" not in data:
                data["measType"] = type_

        return Measurement.create(id_=id_, user_id=user_id, type_=type_, data=data)

    @staticmethod
    def create(
        id_: str | None = None,
        user_id: str | None = None,
        type_: str | None = None,
        data: dict[str, Any] | None = None,
    ) -> Measurement:
        return MeasurementMother.random(id_=id_, user_id=user_id, type_=type_, data=data)
