from typing import Self

from pht_api.domain.user.fields import UserEmail, UserId, Username


class UserNotFoundError(Exception):
    @classmethod
    def user_not_found(cls, user_id: UserId) -> Self:
        return cls(f"User with id '{user_id!s}' not found")


class UserAlreadyExistsError(Exception):
    @classmethod
    def by_id(cls, user_id: UserId) -> Self:
        return cls(f"User with id '{user_id!s}' already exists")

    @classmethod
    def by_username(cls, username: Username) -> Self:
        return cls(f"User with username '{username.value}' already exists")

    @classmethod
    def by_email(cls, email: UserEmail) -> Self:
        return cls(f"User with email '{email.value}' already exists")


class UserCreationError(Exception):
    @classmethod
    def no_users_and_not_super_admin(cls) -> Self:
        return cls("No users exist and super-admin scope is not present")

    @classmethod
    def only_one_super_admin(cls) -> Self:
        return cls("Only one user with the role:super-admin is allowed")


class UserReadError(Exception):
    @classmethod
    def forbidden(cls) -> Self:
        return cls("You are not allowed to read this user")


class UserPasswordUpdateError(Exception):
    @classmethod
    def only_roles_can_update(cls) -> Self:
        return cls("Only users with a role scope can update passwords")

    @classmethod
    def forbidden(cls) -> Self:
        return cls("You are not allowed to update this user's password")


class UserUpdateError(Exception):
    @classmethod
    def forbidden(cls) -> Self:
        return cls("You are not allowed to update this user")


class SendWelcomeEmailError(Exception):
    @classmethod
    def user_has_no_email(cls) -> Self:
        return cls("User has no email")

    @classmethod
    def invalid_password(cls) -> Self:
        return cls("Password does not match user")


class UserImpersonationError(Exception):
    @classmethod
    def forbidden(cls) -> Self:
        return cls("Only super-admin can impersonate users")

    @classmethod
    def target_not_active(cls) -> Self:
        return cls("Target user is not active")


class UserAuthenticatorError(Exception):
    @classmethod
    def invalid_username_or_email(cls) -> Self:
        return cls("Invalid username or email")

    @classmethod
    def user_not_active(cls) -> Self:
        return cls("User is not active for username or email")

    @classmethod
    def invalid_password(cls) -> Self:
        return cls("Invalid password for username or email")

    @classmethod
    def invalid_scopes(cls) -> Self:
        return cls("Invalid scopes for username or email")
