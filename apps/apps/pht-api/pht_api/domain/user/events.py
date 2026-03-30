from datetime import datetime
from typing import Self

from pht_api.domain.user.fields import UserEmail, UserId, UserLanguage, Username, UserScopes
from pht_api.shared.events import Event


class UserCreatedEvent(Event):
    type: str = "pht.users.created"

    @classmethod
    def create(
        cls,
        id_: UserId,
        username: Username,
        email: UserEmail | None,
        scopes: UserScopes,
        preferred_language: UserLanguage,
        created_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "username": username.value,
                "email": email.value if email else None,
                "scopes": [scope.value for scope in scopes.value],
                "preferred_language": preferred_language.value,
                "created_at": created_at.isoformat(),
            },
        )


class UserAuthenticatedEvent(Event):
    type: str = "pht.users.authenticated"

    @classmethod
    def create(
        cls,
        id_: UserId,
        username: Username,
        email: UserEmail | None,
        scopes: UserScopes,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "username": username.value,
                "email": email.value if email else None,
                "scopes": [scope.value for scope in scopes.value],
            },
        )


class UserAuthenticationFailedEvent(Event):
    type: str = "pht.users.authentication_failed"

    @classmethod
    def create(cls, identifier: str, reason: str) -> Self:
        return cls(
            attributes={
                "identifier": identifier,
                "reason": reason,
            },
        )


class UserPasswordUpdatedEvent(Event):
    type: str = "pht.users.password_updated"

    @classmethod
    def create(cls, id_: UserId, updated_at: datetime) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "updated_at": updated_at.isoformat(),
            },
        )


class UserProfileUpdatedEvent(Event):
    type: str = "pht.users.profile_updated"

    @classmethod
    def create(cls, id_: UserId, username: Username, email: UserEmail | None, updated_at: datetime) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "username": username.value,
                "email": email.value if email else None,
                "updated_at": updated_at.isoformat(),
            },
        )


class UserWelcomeEmailSentEvent(Event):
    type: str = "pht.users.welcome_email_sent"

    @classmethod
    def create(cls, id_: UserId, username: Username, email: UserEmail) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "username": username.value,
                "email": email.value,
            },
        )


class UserImpersonatedEvent(Event):
    type: str = "pht.users.impersonated"

    @classmethod
    def create(
        cls,
        impersonator_id: UserId,
        target_id: UserId,
        target_username: Username,
    ) -> Self:
        return cls(
            attributes={
                "impersonator_id": str(impersonator_id),
                "target_id": str(target_id),
                "target_username": target_username.value,
            },
        )


class UserDeletedEvent(Event):
    type: str = "pht.users.deleted"

    @classmethod
    def create(cls, id_: UserId, username: Username, email: UserEmail | None, scopes: UserScopes, preferred_language: UserLanguage, deleted_at: datetime) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "username": username.value,
                "email": email.value if email else None,
                "scopes": [scope.value for scope in scopes.value],
                "preferred_language": preferred_language.value,
                "deleted_at": deleted_at.isoformat(),
            },
        )
