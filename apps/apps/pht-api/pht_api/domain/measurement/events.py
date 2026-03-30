from datetime import datetime
from typing import Self

from pht_api.shared.events import Event


class MeasurementCreatedEvent(Event):
    type: str = "pht.measurements.created"

    @classmethod
    def create(
        cls,
        id_: str,
        user_id: str,
        type_: str,
        created_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": id_,
                "user_id": user_id,
                "type": type_,
                "created_at": created_at.isoformat(),
            },
        )
