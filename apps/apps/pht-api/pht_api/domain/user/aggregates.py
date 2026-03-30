from datetime import datetime
from typing import Self, cast

from pht_api.domain.user.events import (
    UserAuthenticatedEvent,
    UserCreatedEvent,
    UserDeletedEvent,
    UserPasswordUpdatedEvent,
    UserProfileUpdatedEvent,
    UserWelcomeEmailSentEvent,
)
from pht_api.domain.user.fields import UserEmail, UserId, UserLanguage, Username, UserPassword, UserScopes
from pht_api.shared.aggregates import AggregateRoot
from pht_api.shared.timestamps import TimestampsAggregate, now_utc


class User(AggregateRoot, TimestampsAggregate):
    _id: UserId
    _username: Username
    _email: UserEmail | None
    _password: UserPassword
    _scopes: UserScopes
    _preferred_language: UserLanguage

    def __init__(
        self,
        id_: UserId,
        username: Username,
        email: UserEmail | None,
        password: UserPassword,
        scopes: UserScopes,
        preferred_language: UserLanguage,
        created_at: datetime,
        updated_at: datetime,
        deleted_at: datetime | None,
    ) -> None:
        AggregateRoot.__init__(self)
        TimestampsAggregate.__init__(self, created_at, updated_at, deleted_at)
        self._id = id_
        self._username = username
        self._email = email
        self._password = password
        self._scopes = scopes
        self._preferred_language = preferred_language

    @classmethod
    def create(
        cls,
        id_: UserId,
        username: Username,
        email: UserEmail | None,
        password: UserPassword,
        scopes: UserScopes,
        preferred_language: UserLanguage,
    ) -> Self:
        now = now_utc()

        aggregate = cls(
            id_=id_,
            username=username,
            email=email,
            password=password,
            scopes=scopes,
            preferred_language=preferred_language,
            created_at=now,
            updated_at=now,
            deleted_at=None,
        )

        aggregate._record_event(UserCreatedEvent.create(id_, username, email, scopes, preferred_language, now))

        return aggregate

    def is_active(self) -> bool:
        return self.deleted_at is None

    def mark_as_authenticated(self) -> None:
        self._record_event(UserAuthenticatedEvent.create(self._id, self._username, self._email, self._scopes))

    def update_password(self, password: UserPassword) -> None:
        self._password = password
        self._updated_at = now_utc()
        self._record_event(UserPasswordUpdatedEvent.create(self._id, self._updated_at))

    def update_profile(self, username: Username, email: UserEmail | None) -> None:
        self._username = username
        self._email = email
        self._updated_at = now_utc()
        self._record_event(UserProfileUpdatedEvent.create(self._id, self._username, self._email, self._updated_at))

    def mark_as_welcome_email_sent(self) -> None:
        if self._email:
            self._record_event(UserWelcomeEmailSentEvent.create(self._id, self._username, self._email))

    def mark_as_deleted(self) -> None:
        super()._mark_deleted()
        self._record_event(
            UserDeletedEvent.create(
                id_=self._id,
                username=self._username,
                email=self._email,
                scopes=self._scopes,
                preferred_language=self._preferred_language,
                deleted_at=cast(datetime, self._deleted_at),
            )
        )

    @property
    def id(self) -> UserId:
        return self._id

    @property
    def username(self) -> Username:
        return self._username

    @property
    def email(self) -> UserEmail | None:
        return self._email

    @property
    def password(self) -> UserPassword:
        return self._password

    @property
    def scopes(self) -> UserScopes:
        return self._scopes

    @property
    def preferred_language(self) -> UserLanguage:
        return self._preferred_language
