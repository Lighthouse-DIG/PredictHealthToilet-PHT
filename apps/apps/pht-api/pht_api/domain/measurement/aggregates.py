from datetime import datetime
from typing import Any, Self

from pht_api.domain.measurement.events import MeasurementCreatedEvent
from pht_api.shared.aggregates import AggregateRoot
from pht_api.shared.timestamps import TimestampsAggregate, now_utc


class Measurement(AggregateRoot, TimestampsAggregate):
    _id: str
    _user_id: str
    _type: str
    _data: dict[str, Any]

    def __init__(
        self,
        id_: str,
        user_id: str,
        type_: str,
        data: dict[str, Any],
        created_at: datetime,
        updated_at: datetime,
        deleted_at: datetime | None,
    ) -> None:
        AggregateRoot.__init__(self)
        TimestampsAggregate.__init__(self, created_at, updated_at, deleted_at)
        self._id = id_
        self._user_id = user_id
        self._type = type_
        self._data = data

    @classmethod
    def create(cls, id_: str, user_id: str, type_: str, data: dict[str, Any]) -> Self:
        now = now_utc()

        aggregate = cls(
            id_=id_,
            user_id=user_id,
            type_=type_,
            data=data,
            created_at=now,
            updated_at=now,
            deleted_at=None,
        )

        aggregate._record_event(MeasurementCreatedEvent.create(id_=id_, user_id=user_id, type_=type_, created_at=now))

        return aggregate

    @property
    def id(self) -> str:
        return self._id

    @property
    def user_id(self) -> str:
        return self._user_id

    @property
    def type(self) -> str:
        return self._type

    @property
    def data(self) -> dict[str, Any]:
        return self._data
