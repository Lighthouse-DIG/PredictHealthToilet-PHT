from pytest import raises

from pht_api.domain.user.fields import (
    UserLanguage,
    UserScope,
    UserScopes,
)
from tests.fixtures.user_fields_mother import UserScopeMother


class TestUserScope:
    def test_all_scope_values_exist(self) -> None:
        assert UserScope.ROLE_PATIENT == "role:patient"
        assert UserScope.ROLE_PRACTITIONER == "role:practitioner"
        assert UserScope.ROLE_ADMIN == "role:admin"
        assert UserScope.ROLE_SUPER_ADMIN == "role:super-admin"
        assert UserScope.MEASUREMENTS_WRITE == "measurements:write"
        assert UserScope.ANALYTICS_WRITE == "analytics:write"

    def test_roles_method_returns_all_roles(self) -> None:
        roles = UserScope.roles()
        assert UserScope.ROLE_PATIENT in roles
        assert UserScope.ROLE_PRACTITIONER in roles
        assert UserScope.ROLE_ADMIN in roles
        assert UserScope.ROLE_SUPER_ADMIN in roles
        assert len(roles) == 4

    def test_non_roles_method_returns_all_non_roles(self) -> None:
        non_roles = UserScope.non_roles()
        assert UserScope.MEASUREMENTS_WRITE in non_roles
        assert UserScope.ANALYTICS_WRITE in non_roles
        assert len(non_roles) == 2

    def test_roles_and_non_roles_are_disjoint(self) -> None:
        roles = set(UserScope.roles())
        non_roles = set(UserScope.non_roles())
        assert roles.isdisjoint(non_roles)


class TestUserLanguage:
    def test_all_language_values_exist(self) -> None:
        assert UserLanguage.EN == "en"
        assert UserLanguage.ES == "es"
        assert UserLanguage.CA == "ca"

    def test_language_values_are_strings(self) -> None:
        assert isinstance(UserLanguage.EN, str)
        assert isinstance(UserLanguage.ES, str)
        assert isinstance(UserLanguage.CA, str)


class TestUserScopes:
    def test_create_non_role_scope(self) -> None:
        scope = UserScopeMother.random_non_role()
        user_scopes = UserScopes(value={scope})
        assert user_scopes.value == {scope}

    def test_create_role_scope(self) -> None:
        scope = UserScopeMother.random_role()
        user_scopes = UserScopes(value={scope})
        assert user_scopes.value == {scope}

    def test_validate_roles_non_roles(self) -> None:
        with raises(ValueError):
            UserScopes(value=UserScope.roles())
        with raises(ValueError):
            UserScopes(value={UserScopeMother.random_role(), UserScopeMother.random_non_role()})
