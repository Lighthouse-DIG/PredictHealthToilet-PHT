from unittest.mock import AsyncMock, MagicMock

import pytest

from pht_api.application.user_services import (
    SendWelcomeEmailService,
    UserAuthenticatorService,
    UserCreatorService,
    UserDeleterService,
    UserListerService,
    UserPasswordUpdaterService,
    UserReaderService,
    UserUpdaterService,
)
from pht_api.domain.user.errors import (
    SendWelcomeEmailError,
    UserAlreadyExistsError,
    UserAuthenticatorError,
    UserCreationError,
    UserNotFoundError,
    UserPasswordUpdateError,
    UserReadError,
    UserUpdateError,
)
from pht_api.domain.user.fields import UserEmail, Username, UserPlainPassword, UserScope
from pht_api.domain.user.repositories import EmailSender, TokenGenerator, UserRepository
from pht_api.shared.events import EventBus
from pht_api.shared.password_hasher import PasswordHasher
from tests.fixtures.user_fields_mother import (
    UserEmailMother,
    UserIdMother,
    UserLanguageMother,
    UserMother,
    UsernameMother,
    UsernameOrEmailMother,
    UserPasswordMother,
    UserPlainPasswordMother,
    UserScopeMother,
    UserScopesMother,
)


class TestUserCreatorService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=UserRepository)
        self._hasher = MagicMock(spec=PasswordHasher)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = UserCreatorService(
            repository=self._repository,
            hasher=self._hasher,
            event_bus=self._event_bus,
        )

    async def test_execute_creates_user_successfully(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.create({UserScope.ROLE_PATIENT})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.exists_by_username = AsyncMock(return_value=False)
        self._repository.exists_by_email = AsyncMock(return_value=False)
        self._repository.exists = AsyncMock(return_value=True)
        self._repository.save = AsyncMock(return_value=MagicMock())
        self._hasher.hash = AsyncMock(return_value="hashed_password")
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            user_id=user_id,
            username=username,
            email=email,
            plain_password=plain_password,
            scopes=scopes,
            preferred_language=preferred_language,
        )

        self._repository.exists_by_id.assert_called_once_with(user_id)
        self._repository.exists_by_username.assert_called_once_with(username)
        self._repository.exists_by_email.assert_called_once_with(email)
        self._hasher.hash.assert_called_once_with(plain_password.value)
        self._repository.save.assert_called_once()
        self._event_bus.publish.assert_called_once()

    async def test_execute_raises_error_when_user_exists_by_id(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.create({UserScopeMother.random()})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=True)

        with pytest.raises(UserAlreadyExistsError) as exc_info:
            await self._service.execute(
                user_id=user_id,
                username=username,
                email=email,
                plain_password=plain_password,
                scopes=scopes,
                preferred_language=preferred_language,
            )

        assert str(user_id) in str(exc_info.value)
        self._repository.exists_by_id.assert_called_once_with(user_id)
        self._repository.exists_by_username.assert_not_called()
        self._repository.save.assert_not_called()

    async def test_execute_raises_error_when_user_exists_by_username(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.create({UserScope.ROLE_PATIENT})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.exists_by_username = AsyncMock(return_value=True)

        with pytest.raises(UserAlreadyExistsError) as exc_info:
            await self._service.execute(
                user_id=user_id,
                username=username,
                email=email,
                plain_password=plain_password,
                scopes=scopes,
                preferred_language=preferred_language,
            )

        assert username.value in str(exc_info.value)
        self._repository.exists_by_username.assert_called_once_with(username)
        self._repository.exists_by_email.assert_not_called()
        self._repository.save.assert_not_called()

    async def test_execute_raises_error_when_user_exists_by_email(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.create({UserScope.ROLE_PATIENT})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.exists_by_username = AsyncMock(return_value=False)
        self._repository.exists_by_email = AsyncMock(return_value=True)

        with pytest.raises(UserAlreadyExistsError) as exc_info:
            await self._service.execute(
                user_id=user_id,
                username=username,
                email=email,
                plain_password=plain_password,
                scopes=scopes,
                preferred_language=preferred_language,
            )

        assert email.value in str(exc_info.value)
        self._repository.exists_by_email.assert_called_once_with(email)
        self._repository.save.assert_not_called()

    async def test_execute_raises_error_when_no_users_exist_and_not_super_admin(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.create({UserScope.ROLE_PATIENT})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.exists_by_username = AsyncMock(return_value=False)
        self._repository.exists_by_email = AsyncMock(return_value=False)
        self._repository.exists = AsyncMock(return_value=False)

        with pytest.raises(UserCreationError) as exc_info:
            await self._service.execute(
                user_id=user_id,
                username=username,
                email=email,
                plain_password=plain_password,
                scopes=scopes,
                preferred_language=preferred_language,
            )

        assert "No users exist" in str(exc_info.value)
        self._repository.exists.assert_called_once()
        self._repository.save.assert_not_called()

    async def test_execute_raises_error_when_super_admin_already_exists(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.create({UserScope.ROLE_SUPER_ADMIN})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.exists_by_username = AsyncMock(return_value=False)
        self._repository.exists_by_email = AsyncMock(return_value=False)
        self._repository.exists_by_scope = AsyncMock(return_value=True)

        with pytest.raises(UserCreationError) as exc_info:
            await self._service.execute(
                user_id=user_id,
                username=username,
                email=email,
                plain_password=plain_password,
                scopes=scopes,
                preferred_language=preferred_language,
            )

        assert "Only one user with the role:super-admin" in str(exc_info.value)
        self._repository.exists_by_scope.assert_called_once_with(UserScope.ROLE_SUPER_ADMIN)
        self._repository.save.assert_not_called()

    async def test_execute_allows_super_admin_when_no_users_exist(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.create({UserScope.ROLE_SUPER_ADMIN})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.exists_by_username = AsyncMock(return_value=False)
        self._repository.exists_by_email = AsyncMock(return_value=False)
        self._repository.exists_by_scope = AsyncMock(return_value=False)
        self._repository.save = AsyncMock(return_value=MagicMock())
        self._hasher.hash = AsyncMock(return_value="hashed_password")
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            user_id=user_id,
            username=username,
            email=email,
            plain_password=plain_password,
            scopes=scopes,
            preferred_language=preferred_language,
        )

        self._repository.exists_by_scope.assert_called_once_with(UserScope.ROLE_SUPER_ADMIN)
        self._repository.save.assert_called_once()
        self._event_bus.publish.assert_called_once()

    async def test_execute_hashes_password(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.create("plainpassword123")
        scopes = UserScopesMother.create({UserScope.ROLE_PATIENT})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.exists_by_username = AsyncMock(return_value=False)
        self._repository.exists_by_email = AsyncMock(return_value=False)
        self._repository.exists = AsyncMock(return_value=True)
        self._repository.save = AsyncMock(return_value=MagicMock())
        self._hasher.hash = AsyncMock(return_value="hashed_password_123")
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            user_id=user_id,
            username=username,
            email=email,
            plain_password=plain_password,
            scopes=scopes,
            preferred_language=preferred_language,
        )

        self._hasher.hash.assert_called_once_with("plainpassword123")

    async def test_execute_publishes_user_events(self) -> None:
        user_id = UserIdMother.random()
        username = UsernameMother.random()
        email = UserEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.create({UserScope.ROLE_PATIENT})
        preferred_language = UserLanguageMother.random()

        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.exists_by_username = AsyncMock(return_value=False)
        self._repository.exists_by_email = AsyncMock(return_value=False)
        self._repository.exists = AsyncMock(return_value=True)
        self._repository.save = AsyncMock(return_value=MagicMock())
        self._hasher.hash = AsyncMock(return_value="hashed_password")
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            user_id=user_id,
            username=username,
            email=email,
            plain_password=plain_password,
            scopes=scopes,
            preferred_language=preferred_language,
        )

        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert len(call_args[0]) > 0
        assert all(event.type == "pht.users.created" for event in call_args[0])


class TestUserAuthenticatorService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=UserRepository)
        self._hasher = MagicMock(spec=PasswordHasher)
        self._tokenizer = MagicMock(spec=TokenGenerator)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = UserAuthenticatorService(
            repository=self._repository,
            hasher=self._hasher,
            tokenizer=self._tokenizer,
            event_bus=self._event_bus,
        )

    async def test_execute_authenticates_user_successfully(self) -> None:
        username_or_email = UsernameOrEmailMother.random()
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.random()
        user_password = UserPasswordMother.random()

        user = UserMother.create(
            password=user_password,
            scopes=scopes,
        )

        self._repository.search_by_username_or_email = AsyncMock(return_value=user)
        self._hasher.verify = AsyncMock(return_value=True)
        self._tokenizer.generate_token = AsyncMock(return_value="token")
        self._event_bus.publish = AsyncMock()

        token = await self._service.execute(username_or_email, plain_password, scopes)

        assert token == "token"
        self._repository.search_by_username_or_email.assert_called_once_with(username_or_email)
        self._hasher.verify.assert_called_once_with(plain_password.value, user_password.value)
        self._tokenizer.generate_token.assert_called_once()
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert len(call_args[0]) > 0
        assert any(event.type == "pht.users.authenticated" for event in call_args[0])

    async def test_execute_publishes_authentication_failed_event_when_failure(self) -> None:
        username_or_email = UsernameOrEmailMother.create("failed@example.com")
        plain_password = UserPlainPasswordMother.random()
        scopes = UserScopesMother.random()

        self._repository.search_by_username_or_email = AsyncMock(return_value=None)
        self._event_bus.publish = AsyncMock()

        with pytest.raises(UserAuthenticatorError):
            await self._service.execute(username_or_email, plain_password, scopes)

        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert len(call_args[0]) == 1
        event = call_args[0][0]
        assert event.type == "pht.users.authentication_failed"
        assert event.attributes["identifier"] == "failed@example.com"
        assert "reason" in event.attributes

    async def test_execute_publishes_authentication_failed_event_when_invalid_password(self) -> None:
        username_or_email = UsernameOrEmailMother.create("user@example.com")
        plain_password = UserPlainPasswordMother.create("wrongpassword")
        scopes = UserScopesMother.random()
        user = UserMother.create(scopes=scopes)

        self._repository.search_by_username_or_email = AsyncMock(return_value=user)
        self._hasher.verify = AsyncMock(return_value=False)
        self._event_bus.publish = AsyncMock()

        with pytest.raises(UserAuthenticatorError):
            await self._service.execute(username_or_email, plain_password, scopes)

        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert len(call_args[0]) == 1
        event = call_args[0][0]
        assert event.type == "pht.users.authentication_failed"
        assert event.attributes["identifier"] == "user@example.com"
        assert "Invalid password" in event.attributes["reason"] or "reason" in event.attributes


class TestUserPasswordUpdaterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=UserRepository)
        self._hasher = MagicMock(spec=PasswordHasher)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = UserPasswordUpdaterService(
            repository=self._repository,
            hasher=self._hasher,
            event_bus=self._event_bus,
        )

    async def test_execute_updates_password_and_publishes_event(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_SUPER_ADMIN}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        new_password = UserPlainPasswordMother.create("newpassword123")

        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])
        self._hasher.hash = AsyncMock(return_value="hashed_new_password")
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            actor_user_id=actor.id,
            target_user_id=target.id,
            new_plain_password=new_password,
        )

        self._repository.search_by_id.assert_any_call(actor.id)
        self._repository.search_by_id.assert_any_call(target.id)
        self._hasher.hash.assert_called_once_with("newpassword123")
        self._repository.save.assert_called_once()
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert len(call_args[0]) > 0
        assert any(event.type == "pht.users.password_updated" for event in call_args[0])

    async def test_execute_raises_when_actor_not_found(self) -> None:
        actor_user_id = UserIdMother.random()
        target_user_id = UserIdMother.random()
        new_password = UserPlainPasswordMother.random()

        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(UserNotFoundError) as exc_info:
            await self._service.execute(
                actor_user_id=actor_user_id,
                target_user_id=target_user_id,
                new_plain_password=new_password,
            )

        assert "not found" in str(exc_info.value).lower()
        self._repository.search_by_id.assert_called_once_with(actor_user_id)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()

    async def test_execute_raises_only_roles_can_update(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.MEASUREMENTS_WRITE}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        new_password = UserPlainPasswordMother.random()

        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])

        with pytest.raises(UserPasswordUpdateError) as exc_info:
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target.id,
                new_plain_password=new_password,
            )

        assert "role" in str(exc_info.value).lower()
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()

    async def test_execute_raises_when_target_not_found(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_ADMIN}))
        target_user_id = UserIdMother.random()
        new_password = UserPlainPasswordMother.random()

        self._repository.search_by_id = AsyncMock(side_effect=[actor, None])

        with pytest.raises(UserNotFoundError) as exc_info:
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target_user_id,
                new_plain_password=new_password,
            )

        assert "not found" in str(exc_info.value).lower()
        assert str(target_user_id) in str(exc_info.value)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()

    async def test_execute_raises_forbidden_when_admin_tries_super_admin(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_ADMIN}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_SUPER_ADMIN}))
        new_password = UserPlainPasswordMother.random()

        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])

        with pytest.raises(UserPasswordUpdateError) as exc_info:
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target.id,
                new_plain_password=new_password,
            )

        assert "forbidden" in str(exc_info.value).lower() or "not allowed" in str(exc_info.value).lower()
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()

    async def test_execute_raises_forbidden_when_patient_tries_other_user(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        new_password = UserPlainPasswordMother.random()

        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])

        with pytest.raises(UserPasswordUpdateError) as exc_info:
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target.id,
                new_plain_password=new_password,
            )

        assert "forbidden" in str(exc_info.value).lower() or "not allowed" in str(exc_info.value).lower()
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()

    async def test_execute_success_when_patient_updates_self(self) -> None:
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        new_password = UserPlainPasswordMother.create("mynewpassword")

        self._repository.search_by_id = AsyncMock(side_effect=[user, user])
        self._hasher.hash = AsyncMock(return_value="hashed")
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            actor_user_id=user.id,
            target_user_id=user.id,
            new_plain_password=new_password,
        )

        self._repository.save.assert_called_once()
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert any(event.type == "pht.users.password_updated" for event in call_args[0])


class TestSendWelcomeEmailService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=UserRepository)
        self._email_sender = MagicMock(spec=EmailSender)
        self._event_bus = MagicMock(spec=EventBus)
        self._hasher = MagicMock(spec=PasswordHasher)
        self._service = SendWelcomeEmailService(
            repository=self._repository,
            email_sender=self._email_sender,
            event_bus=self._event_bus,
            hasher=self._hasher,
        )

    async def test_execute_sends_welcome_email_and_publishes_event_when_user_exists_and_password_matches(
        self,
    ) -> None:
        user = UserMother.create(
            email=UserEmailMother.create("welcome@example.com"),
            username=UsernameMother.create("welcomeuser"),
        )
        plain_password = UserPlainPasswordMother.create("secretpass123")

        self._repository.search_by_id = AsyncMock(return_value=user)
        self._hasher.verify = AsyncMock(return_value=True)
        self._email_sender.send_welcome = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(user_id=user.id, plain_password=plain_password)

        self._hasher.verify.assert_called_once_with("secretpass123", user.password.value)

        self._repository.search_by_id.assert_called_once_with(user.id)
        self._email_sender.send_welcome.assert_called_once_with(
            to_email=UserEmail(value="welcome@example.com"),
            username=Username(value="welcomeuser"),
            password=UserPlainPassword(value="secretpass123"),
        )
        self._event_bus.publish.assert_called_once()
        published_events = self._event_bus.publish.call_args[0]
        welcome_event = next(e for e in published_events if e.type == "pht.users.welcome_email_sent")
        assert welcome_event.attributes["id"] == str(user.id)
        assert welcome_event.attributes["username"] == "welcomeuser"
        assert welcome_event.attributes["email"] == "welcome@example.com"

    async def test_execute_raises_error_when_user_not_found(self) -> None:
        user_id = UserIdMother.random()
        plain_password = UserPlainPasswordMother.random()

        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(UserNotFoundError) as exc_info:
            await self._service.execute(user_id=user_id, plain_password=plain_password)

        assert "not found" in str(exc_info.value).lower()
        assert str(user_id) in str(exc_info.value)
        self._email_sender.send_welcome.assert_not_called()
        self._event_bus.publish.assert_not_called()

    async def test_execute_raises_error_when_password_does_not_match(self) -> None:
        user = UserMother.create(
            email=UserEmailMother.create("welcome@example.com"),
            username=UsernameMother.create("welcomeuser"),
        )
        plain_password = UserPlainPasswordMother.create("wrongpassword")

        self._repository.search_by_id = AsyncMock(return_value=user)
        self._hasher.verify = AsyncMock(return_value=False)

        with pytest.raises(SendWelcomeEmailError) as exc_info:
            await self._service.execute(user_id=user.id, plain_password=plain_password)

        assert "password" in str(exc_info.value).lower()
        self._hasher.verify.assert_called_once_with("wrongpassword", user.password.value)
        self._email_sender.send_welcome.assert_not_called()
        self._event_bus.publish.assert_not_called()


class TestUserUpdaterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=UserRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = UserUpdaterService(repository=self._repository, event_bus=self._event_bus)

    async def test_execute_updates_when_actor_is_self(self) -> None:
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        new_username = UsernameMother.create("newpatient")
        new_email = UserEmailMother.create("newpatient@example.com")
        user.pull_events()

        self._repository.search_by_id = AsyncMock(side_effect=[user, user])
        self._repository.search_by_username = AsyncMock(return_value=None)
        self._repository.search_by_email = AsyncMock(return_value=None)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            actor_user_id=user.id,
            target_user_id=user.id,
            username=new_username,
            email=new_email,
        )

        self._repository.save.assert_called_once()
        saved_user = self._repository.save.call_args[0][0]
        assert saved_user.username == new_username
        assert saved_user.email == new_email

    async def test_execute_raises_forbidden_when_actor_is_not_self_or_admin(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PRACTITIONER}))

        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])

        with pytest.raises(UserUpdateError):
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target.id,
                username=UsernameMother.create("new-name"),
                email=UserEmailMother.create("new-name@example.com"),
            )

        self._repository.save.assert_not_called()

    async def test_execute_raises_conflict_when_username_belongs_to_other_user(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_ADMIN}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        other = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PRACTITIONER}))
        new_username = UsernameMother.create("duplicated-user")

        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])
        self._repository.search_by_username = AsyncMock(return_value=other)

        with pytest.raises(UserAlreadyExistsError):
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target.id,
                username=new_username,
                email=None,
            )

        self._repository.search_by_email.assert_not_called()
        self._repository.save.assert_not_called()

    async def test_execute_raises_conflict_when_email_belongs_to_other_user(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_SUPER_ADMIN}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        other = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_ADMIN}))
        new_email = UserEmailMother.create("duplicated@example.com")

        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])
        self._repository.search_by_username = AsyncMock(return_value=None)
        self._repository.search_by_email = AsyncMock(return_value=other)

        with pytest.raises(UserAlreadyExistsError):
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target.id,
                username=UsernameMother.create("new-username"),
                email=new_email,
            )

        self._repository.save.assert_not_called()


class TestUserListerService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=UserRepository)
        self._service = UserListerService(repository=self._repository)

    async def test_execute_returns_empty_list_when_no_users(self) -> None:
        self._repository.list_all = AsyncMock(return_value=[])

        result = await self._service.execute()

        self._repository.list_all.assert_called_once()
        assert result == []

    async def test_execute_returns_user_reader_outputs(self) -> None:
        user1 = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        user2 = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_ADMIN}))
        user1.pull_events()
        user2.pull_events()
        self._repository.list_all = AsyncMock(return_value=[user1, user2])

        result = await self._service.execute()

        self._repository.list_all.assert_called_once()
        assert len(result) == 2
        assert result[0].id == str(user1.id)
        assert result[0].username == user1.username.value
        assert UserScope.ROLE_PATIENT.value in result[0].scopes
        assert result[1].id == str(user2.id)
        assert UserScope.ROLE_ADMIN.value in result[1].scopes


class TestUserReaderService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=UserRepository)
        self._service = UserReaderService(repository=self._repository)

    async def test_execute_returns_target_when_actor_is_super_admin(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_SUPER_ADMIN}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        actor.pull_events()
        target.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])

        result = await self._service.execute(
            actor_user_id=actor.id,
            target_user_id=target.id,
        )

        assert result.id == str(target.id)
        assert result.username == target.username.value
        assert result.email == target.email.value if target.email else None

    async def test_execute_returns_target_when_actor_is_admin(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_ADMIN}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PRACTITIONER}))
        actor.pull_events()
        target.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])

        result = await self._service.execute(
            actor_user_id=actor.id,
            target_user_id=target.id,
        )

        assert result.id == str(target.id)

    async def test_execute_returns_self_when_actor_is_target(self) -> None:
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        user.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[user, user])

        result = await self._service.execute(
            actor_user_id=user.id,
            target_user_id=user.id,
        )

        assert result.id == str(user.id)
        assert result.username == user.username.value

    async def test_execute_raises_forbidden_when_other_user_reads_another(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        target = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PRACTITIONER}))
        actor.pull_events()
        target.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[actor, target])

        with pytest.raises(UserReadError) as exc_info:
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target.id,
            )

        assert "not allowed" in str(exc_info.value).lower()

    async def test_execute_raises_when_actor_not_found(self) -> None:
        actor_id = UserIdMother.random()
        target_id = UserIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(UserNotFoundError) as exc_info:
            await self._service.execute(
                actor_user_id=actor_id,
                target_user_id=target_id,
            )

        assert str(actor_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(actor_id)

    async def test_execute_raises_when_target_not_found(self) -> None:
        actor = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        target_id = UserIdMother.random()
        actor.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[actor, None])

        with pytest.raises(UserNotFoundError) as exc_info:
            await self._service.execute(
                actor_user_id=actor.id,
                target_user_id=target_id,
            )

        assert str(target_id) in str(exc_info.value)
        self._repository.search_by_id.assert_any_call(actor.id)
        self._repository.search_by_id.assert_any_call(target_id)


class TestUserDeleterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=UserRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = UserDeleterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_soft_deletes_and_saves_and_publishes(self) -> None:
        user = UserMother.create()
        user.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=user)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(user_id=user.id)

        self._repository.search_by_id.assert_called_once_with(user.id)
        self._repository.save.assert_called_once()
        saved_user = self._repository.save.call_args[0][0]
        assert saved_user.deleted_at is not None
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert len(call_args) > 0
        assert any(e.type == "pht.users.deleted" for e in call_args)

    async def test_execute_raises_when_user_not_found(self) -> None:
        user_id = UserIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(UserNotFoundError) as exc_info:
            await self._service.execute(user_id=user_id)

        assert str(user_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(user_id)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()
