from collections.abc import Iterable
from datetime import timedelta
from enum import StrEnum
from typing import Self

from pydantic import UUID4, BaseModel, EmailStr, Field, field_validator
from pydantic_extra_types.language_code import LanguageAlpha2


class UserScope(StrEnum):
    ROLE_PATIENT = "role:patient"
    ROLE_PRACTITIONER = "role:practitioner"
    ROLE_ADMIN = "role:admin"
    ROLE_SUPER_ADMIN = "role:super-admin"
    MEASUREMENTS_WRITE = "measurements:write"
    ANALYTICS_WRITE = "analytics:write"

    @staticmethod
    def roles() -> set["UserScope"]:
        return {
            UserScope.ROLE_PATIENT,
            UserScope.ROLE_PRACTITIONER,
            UserScope.ROLE_ADMIN,
            UserScope.ROLE_SUPER_ADMIN,
        }

    @staticmethod
    def non_roles() -> set["UserScope"]:
        return {
            UserScope.MEASUREMENTS_WRITE,
            UserScope.ANALYTICS_WRITE,
        }

    @staticmethod
    def is_role(scope: "UserScope") -> bool:
        return scope in UserScope.roles()

    @staticmethod
    def is_non_role(scope: "UserScope") -> bool:
        return scope in UserScope.non_roles()

    @staticmethod
    def admin_scopes() -> set["UserScope"]:
        return {
            UserScope.ROLE_SUPER_ADMIN,
            UserScope.ROLE_ADMIN,
        }

    @staticmethod
    def admin_and_practitioner_scopes() -> set["UserScope"]:
        return {
            UserScope.ROLE_SUPER_ADMIN,
            UserScope.ROLE_ADMIN,
            UserScope.ROLE_PRACTITIONER,
        }


class UserLanguage(StrEnum):
    EN = LanguageAlpha2("en")
    ES = LanguageAlpha2("es")
    CA = LanguageAlpha2("ca")


class UserId(UUID4): ...


class Username(BaseModel):
    value: str = Field(min_length=3, max_length=255)


class UserEmail(BaseModel):
    value: EmailStr


class UserPlainPassword(BaseModel):
    value: str = Field(min_length=8, max_length=255)


class UserPassword(BaseModel):
    value: str


class UsernameOrEmail(BaseModel):
    value: str


class UserScopes(BaseModel):
    value: set[UserScope]

    @classmethod
    def from_primitives(cls, scopes: Iterable[str]) -> Self:
        return cls(value={UserScope(value=scope) for scope in scopes})

    @field_validator("value")
    @staticmethod
    def _validate_roles_non_roles(value: set[UserScope]) -> set[UserScope]:
        roles = [scope for scope in value if scope.is_role(scope)]
        non_roles = [scope for scope in value if scope.is_non_role(scope)]

        if len(roles) > 1:
            raise ValueError("Only one role-type UserScope is allowed")
        if roles and non_roles:
            raise ValueError("Role-type UserScopes cannot coexist with non-role-type UserScopes")

        return value

    def has_super_admin(self) -> bool:
        return UserScope.ROLE_SUPER_ADMIN in self.value

    def has_admin(self) -> bool:
        return UserScope.ROLE_ADMIN in self.value

    def has_patient(self) -> bool:
        return UserScope.ROLE_PATIENT in self.value

    def has_practitioner(self) -> bool:
        return UserScope.ROLE_PRACTITIONER in self.value

    def has_measurements_write(self) -> bool:
        return UserScope.MEASUREMENTS_WRITE in self.value

    def has_analysis_write(self) -> bool:
        return UserScope.ANALYTICS_WRITE in self.value

    @staticmethod
    def _expiration_timedelta_mapping() -> dict[UserScope, timedelta]:
        return {
            UserScope.ROLE_SUPER_ADMIN: timedelta(hours=8),
            UserScope.ROLE_ADMIN: timedelta(days=1),
            UserScope.ROLE_PATIENT: timedelta(days=3),
            UserScope.ROLE_PRACTITIONER: timedelta(weeks=1),
            UserScope.MEASUREMENTS_WRITE: timedelta(weeks=2),
            UserScope.ANALYTICS_WRITE: timedelta(hours=1),
        }

    def token_expiration_timedelta(self) -> timedelta:
        mapping = self._expiration_timedelta_mapping()
        priority_scopes = [
            (UserScope.ROLE_SUPER_ADMIN, self.has_super_admin),
            (UserScope.ROLE_ADMIN, self.has_admin),
            (UserScope.ROLE_PATIENT, self.has_patient),
            (UserScope.ROLE_PRACTITIONER, self.has_practitioner),
            (UserScope.MEASUREMENTS_WRITE, self.has_measurements_write),
            (UserScope.ANALYTICS_WRITE, self.has_analysis_write),
        ]

        for scope, has_scope in priority_scopes:
            if has_scope():
                return mapping[scope]

        return timedelta(minutes=60)
