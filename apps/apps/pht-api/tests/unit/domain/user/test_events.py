from pht_api.domain.user.events import (
    UserAuthenticatedEvent,
    UserAuthenticationFailedEvent,
    UserCreatedEvent,
    UserPasswordUpdatedEvent,
    UserWelcomeEmailSentEvent,
)
from pht_api.shared.timestamps import now_utc
from tests.fixtures.user_fields_mother import UserEmailMother, UserIdMother, UserLanguageMother, UsernameMother, UserScopesMother


class TestUserCreatedEvent:
    def test_create_event(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        scopes = UserScopesMother.random()
        preferred_language = UserLanguageMother.random()
        created_at = now_utc()

        event = UserCreatedEvent.create(user_id, username, email, scopes, preferred_language, created_at)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.users.created"
        assert event.attributes == {
            "id": str(user_id),
            "username": username.value,
            "email": email.value,
            "scopes": [scope.value for scope in scopes.value],
            "preferred_language": preferred_language.value,
            "created_at": created_at.isoformat(),
        }


class TestUserAuthenticatedEvent:
    def test_create_event(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        scopes = UserScopesMother.random()

        event = UserAuthenticatedEvent.create(user_id, username, email, scopes)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.users.authenticated"
        assert event.attributes == {
            "id": str(user_id),
            "username": username.value,
            "email": email.value,
            "scopes": [scope.value for scope in scopes.value],
        }


class TestUserAuthenticationFailedEvent:
    def test_create_event(self) -> None:
        identifier = "user@example.com"
        reason = "Invalid password for username or email"

        event = UserAuthenticationFailedEvent.create(identifier=identifier, reason=reason)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.users.authentication_failed"
        assert event.attributes == {
            "identifier": identifier,
            "reason": reason,
        }


class TestUserPasswordUpdatedEvent:
    def test_create_event(self) -> None:
        user_id = UserIdMother.random()
        updated_at = now_utc()

        event = UserPasswordUpdatedEvent.create(user_id, updated_at)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.users.password_updated"
        assert event.attributes == {
            "id": str(user_id),
            "updated_at": updated_at.isoformat(),
        }


class TestUserWelcomeEmailSentEvent:
    def test_create_event(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.create("welcomeuser")
        email = UserEmailMother.create("welcome@example.com")

        event = UserWelcomeEmailSentEvent.create(user_id, username, email)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.users.welcome_email_sent"
        assert event.attributes == {
            "id": str(user_id),
            "username": "welcomeuser",
            "email": "welcome@example.com",
        }
