from faker import Faker

from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import (
    UserEmail,
    UserId,
    UserLanguage,
    Username,
    UsernameOrEmail,
    UserPassword,
    UserPlainPassword,
    UserScope,
    UserScopes,
)

_faker = Faker()


class UserIdMother:
    @staticmethod
    def random() -> UserId:
        return UserId(_faker.uuid4())

    @staticmethod
    def create(value: str) -> UserId:
        return UserId(value)


class UsernameMother:
    @staticmethod
    def random() -> Username:
        return Username(value=_faker.user_name())

    @staticmethod
    def create(value: str) -> Username:
        return Username(value=value)


class UserEmailMother:
    @staticmethod
    def random() -> UserEmail:
        return UserEmail(value=_faker.email())

    @staticmethod
    def create(value: str) -> UserEmail:
        return UserEmail(value=value)


class UserPasswordMother:
    @staticmethod
    def random() -> UserPassword:
        return UserPassword(value=_faker.password(length=8))

    @staticmethod
    def create(value: str) -> UserPassword:
        return UserPassword(value=value)


class UserPlainPasswordMother:
    @staticmethod
    def random() -> UserPlainPassword:
        return UserPlainPassword(value=_faker.password(length=8))

    @staticmethod
    def create(value: str) -> UserPlainPassword:
        return UserPlainPassword(value=value)


class UsernameOrEmailMother:
    @staticmethod
    def random() -> UsernameOrEmail:
        return UsernameOrEmail(value=_faker.user_name() if _faker.pybool() else _faker.email())

    @staticmethod
    def create(value: str) -> UsernameOrEmail:
        return UsernameOrEmail(value=value)


class UserScopeMother:
    @staticmethod
    def random_role() -> UserScope:
        return _faker.random.choice(list(UserScope.roles()))

    @staticmethod
    def random_non_role() -> UserScope:
        return _faker.random.choice(list(UserScope.non_roles()))

    @staticmethod
    def random() -> UserScope:
        return _faker.random.choice(list(UserScope))

    @staticmethod
    def create(value: UserScope) -> UserScope:
        return value


class UserScopesMother:
    @staticmethod
    def random_role() -> UserScopes:
        return UserScopes(value={UserScopeMother.random_role()})

    @staticmethod
    def random_non_role() -> UserScopes:
        return UserScopes(value={UserScopeMother.random_non_role()})

    @staticmethod
    def random() -> UserScopes:
        return UserScopes(value={UserScopeMother.random()})

    @staticmethod
    def create(value: set[UserScope]) -> UserScopes:
        return UserScopes(value=value)


class UserLanguageMother:
    @staticmethod
    def random() -> UserLanguage:
        return _faker.random.choice(list(UserLanguage))

    @staticmethod
    def create(value: UserLanguage) -> UserLanguage:
        return value


class UserMother:
    @staticmethod
    def random(
        id_: UserId | None = None,
        username: Username | None = None,
        email: UserEmail | None = None,
        password: UserPassword | None = None,
        scopes: UserScopes | None = None,
        preferred_language: UserLanguage | None = None,
    ) -> User:
        return User.create(
            id_=id_ or UserIdMother.random(),
            username=username or UsernameMother.random(),
            email=email or UserEmailMother.random(),
            password=password or UserPasswordMother.random(),
            scopes=scopes or UserScopesMother.random(),
            preferred_language=preferred_language or UserLanguageMother.random(),
        )

    @staticmethod
    def create(
        id_: UserId | None = None,
        username: Username | None = None,
        email: UserEmail | None = None,
        password: UserPassword | None = None,
        scopes: UserScopes | None = None,
        preferred_language: UserLanguage | None = None,
    ) -> User:
        return User.create(
            id_=id_ or UserIdMother.random(),
            username=username or UsernameMother.random(),
            email=email or UserEmailMother.random(),
            password=password or UserPasswordMother.random(),
            scopes=scopes or UserScopesMother.random(),
            preferred_language=preferred_language or UserLanguageMother.random(),
        )
