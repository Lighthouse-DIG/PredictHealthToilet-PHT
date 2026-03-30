from pht_api.domain.user.events import (
    UserAuthenticatedEvent,
    UserCreatedEvent,
    UserWelcomeEmailSentEvent,
)
from pht_api.shared.timestamps import now_utc
from tests.fixtures.user_fields_mother import (
    UserEmailMother,
    UserIdMother,
    UserLanguageMother,
    UserMother,
    UsernameMother,
    UserPasswordMother,
    UserScopesMother,
)


class TestUser:
    def test_create_user(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        password = UserPasswordMother.random()
        scopes = UserScopesMother.random()
        preferred_language = UserLanguageMother.random()

        before_creation = now_utc()
        user = UserMother.create(
            id_=user_id,
            username=username,
            email=email,
            password=password,
            scopes=scopes,
            preferred_language=preferred_language,
        )
        after_creation = now_utc()

        assert user.id == user_id
        assert user.username == username
        assert user.email == email
        assert user.password == password
        assert user.scopes == scopes
        assert user.preferred_language == preferred_language

        assert user.created_at >= before_creation
        assert user.created_at <= after_creation
        assert user.updated_at >= before_creation
        assert user.updated_at <= after_creation
        assert user.created_at == user.updated_at
        assert user.deleted_at is None

        events = user.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], UserCreatedEvent)

    def test_mark_as_authenticated(self) -> None:
        user = UserMother.random()
        user.mark_as_authenticated()

        events = user.pull_events()
        assert len(events) == 2
        assert isinstance(events[0], UserCreatedEvent)
        assert isinstance(events[1], UserAuthenticatedEvent)

    def test_record_welcome_email_sent(self) -> None:
        user = UserMother.create(
            email=UserEmailMother.create("welcome@example.com"),
            username=UsernameMother.create("welcomeuser"),
        )
        user.mark_as_welcome_email_sent()

        events = user.pull_events()
        assert len(events) == 2
        assert isinstance(events[0], UserCreatedEvent)
        assert isinstance(events[1], UserWelcomeEmailSentEvent)
        assert events[1].type == "pht.users.welcome_email_sent"
        assert events[1].attributes["id"] == str(user.id)
        assert events[1].attributes["username"] == "welcomeuser"
        assert events[1].attributes["email"] == "welcome@example.com"
