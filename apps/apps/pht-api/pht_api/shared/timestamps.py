from datetime import datetime, timezone


class TimestampsAggregate:
    _created_at: datetime
    _updated_at: datetime
    _deleted_at: datetime | None = None

    def __init__(self, created_at: datetime, updated_at: datetime, deleted_at: datetime | None = None) -> None:
        self._created_at = created_at
        self._updated_at = updated_at
        self._deleted_at = deleted_at

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def updated_at(self) -> datetime:
        return self._updated_at

    @property
    def deleted_at(self) -> datetime | None:
        return self._deleted_at

    def _mark_deleted(self) -> None:
        self._deleted_at = now_utc()


def now_utc() -> datetime:
    return datetime.now(timezone.utc)
