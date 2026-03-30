from pydantic import BaseModel

from pht_api.domain.user.aggregates import User
from pht_api.domain.user.errors import (
    SendWelcomeEmailError,
    UserAlreadyExistsError,
    UserAuthenticatorError,
    UserCreationError,
    UserImpersonationError,
    UserNotFoundError,
    UserPasswordUpdateError,
    UserReadError,
    UserUpdateError,
)
from pht_api.domain.user.events import UserAuthenticationFailedEvent, UserImpersonatedEvent
from pht_api.domain.user.fields import UserEmail, UserId, UserLanguage, Username, UsernameOrEmail, UserPassword, UserPlainPassword, UserScope, UserScopes
from pht_api.domain.user.repositories import EmailSender, TokenGenerator, UserRepository
from pht_api.shared.events import EventBus
from pht_api.shared.password_hasher import PasswordHasher


class UserReaderOutput(BaseModel):
    id: str
    username: str
    email: str | None
    scopes: list[str]
    preferred_language: str

    @classmethod
    def from_user(cls, user: User) -> "UserReaderOutput":
        return cls(
            id=str(user.id),
            username=user.username.value,
            email=user.email.value if user.email else None,
            scopes=[s.value for s in user.scopes.value],
            preferred_language=user.preferred_language.value,
        )


class UserListerService:
    __slots__ = ("_repository",)

    def __init__(self, repository: UserRepository) -> None:
        self._repository = repository

    async def execute(self) -> list[UserReaderOutput]:
        users = await self._repository.list_all()
        return [UserReaderOutput.from_user(user) for user in users]


class UserReaderService:
    __slots__ = ("_repository",)

    def __init__(self, repository: UserRepository) -> None:
        self._repository = repository

    async def execute(self, actor_user_id: UserId, target_user_id: UserId) -> UserReaderOutput:
        actor = await self._repository.search_by_id(actor_user_id)
        if not actor:
            raise UserNotFoundError.user_not_found(actor_user_id)

        target = await self._repository.search_by_id(target_user_id)
        if not target:
            raise UserNotFoundError.user_not_found(target_user_id)

        if actor.scopes.has_super_admin() or actor.scopes.has_admin():
            return UserReaderOutput.from_user(target)
        if actor.id == target.id:
            return UserReaderOutput.from_user(target)
        raise UserReadError.forbidden()


class UserCreatorService:
    __slots__ = ("_event_bus", "_hasher", "_repository")

    def __init__(self, repository: UserRepository, hasher: PasswordHasher, event_bus: EventBus) -> None:
        self._repository = repository
        self._hasher = hasher
        self._event_bus = event_bus

    async def execute(
        self,
        user_id: UserId,
        username: Username,
        email: UserEmail | None,
        plain_password: UserPlainPassword,
        scopes: UserScopes,
        preferred_language: UserLanguage,
    ) -> None:
        if await self._repository.exists_by_id(user_id):
            raise UserAlreadyExistsError.by_id(user_id)
        if await self._repository.exists_by_username(username):
            raise UserAlreadyExistsError.by_username(username)
        if email and await self._repository.exists_by_email(email):
            raise UserAlreadyExistsError.by_email(email)

        if not scopes.has_super_admin() and not (await self._repository.exists()):
            raise UserCreationError.no_users_and_not_super_admin()

        if scopes.has_super_admin() and await self._repository.exists_by_scope(UserScope.ROLE_SUPER_ADMIN):
            raise UserCreationError.only_one_super_admin()

        password = UserPassword(value=await self._hasher.hash(plain_password.value))

        user = User.create(
            id_=user_id,
            username=username,
            email=email,
            password=password,
            scopes=scopes,
            preferred_language=preferred_language,
        )

        await self._repository.save(user)

        await self._event_bus.publish(*user.pull_events())


class UserAuthenticatorService:
    __slots__ = ("_event_bus", "_hasher", "_repository", "_tokenizer")

    def __init__(self, repository: UserRepository, hasher: PasswordHasher, tokenizer: TokenGenerator, event_bus: EventBus) -> None:
        self._repository = repository
        self._hasher = hasher
        self._tokenizer = tokenizer
        self._event_bus = event_bus

    async def execute(self, username_or_email: UsernameOrEmail, plain_password: UserPlainPassword, scopes: UserScopes) -> str:
        try:
            user = await self._repository.search_by_username_or_email(username_or_email)

            if not user:
                raise UserAuthenticatorError.invalid_username_or_email()

            if not user.is_active():
                raise UserAuthenticatorError.user_not_active()

            if not await self._hasher.verify(plain_password.value, user.password.value):
                raise UserAuthenticatorError.invalid_password()

            if not scopes.value.issubset(user.scopes.value):
                raise UserAuthenticatorError.invalid_scopes()

            token = await self._tokenizer.generate_token(user)

            user.mark_as_authenticated()

            await self._event_bus.publish(*user.pull_events())

            return token
        except UserAuthenticatorError as err:
            await self._event_bus.publish(
                UserAuthenticationFailedEvent.create(identifier=username_or_email.value, reason=str(err)),
            )
            raise


class UserImpersonatorService:
    __slots__ = ("_event_bus", "_repository", "_tokenizer")

    def __init__(self, repository: UserRepository, tokenizer: TokenGenerator, event_bus: EventBus) -> None:
        self._repository = repository
        self._tokenizer = tokenizer
        self._event_bus = event_bus

    async def execute(self, actor_user_id: UserId, target_user_id: UserId) -> str:
        actor = await self._repository.search_by_id(actor_user_id)
        if not actor:
            raise UserNotFoundError.user_not_found(actor_user_id)

        if not actor.scopes.has_super_admin():
            raise UserImpersonationError.forbidden()

        target = await self._repository.search_by_id(target_user_id)
        if not target:
            raise UserNotFoundError.user_not_found(target_user_id)

        if not target.is_active():
            raise UserImpersonationError.target_not_active()

        token = await self._tokenizer.generate_token(target)

        await self._event_bus.publish(
            UserImpersonatedEvent.create(
                impersonator_id=actor_user_id,
                target_id=target.id,
                target_username=target.username,
            )
        )

        return token


class UserPasswordUpdaterService:
    __slots__ = ("_event_bus", "_hasher", "_repository")

    def __init__(self, repository: UserRepository, hasher: PasswordHasher, event_bus: EventBus) -> None:
        self._repository = repository
        self._hasher = hasher
        self._event_bus = event_bus

    async def execute(
        self,
        actor_user_id: UserId,
        target_user_id: UserId,
        new_plain_password: UserPlainPassword,
    ) -> None:
        actor = await self._repository.search_by_id(actor_user_id)
        if not actor:
            raise UserNotFoundError.user_not_found(actor_user_id)

        if not (actor.scopes.value & UserScope.roles()):
            raise UserPasswordUpdateError.only_roles_can_update()

        user = await self._repository.search_by_id(target_user_id)
        if not user:
            raise UserNotFoundError.user_not_found(target_user_id)

        if actor.scopes.has_super_admin():
            pass
        elif actor.scopes.has_admin():
            if user.scopes.has_super_admin():
                raise UserPasswordUpdateError.forbidden()
        elif actor.id != user.id:
            raise UserPasswordUpdateError.forbidden()

        hashed = await self._hasher.hash(new_plain_password.value)

        user.update_password(UserPassword(value=hashed))

        await self._repository.save(user)

        await self._event_bus.publish(*user.pull_events())


class UserUpdaterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: UserRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(
        self,
        actor_user_id: UserId,
        target_user_id: UserId,
        username: Username | None,
        email: UserEmail | None,
    ) -> None:
        actor = await self._repository.search_by_id(actor_user_id)
        if not actor:
            raise UserNotFoundError.user_not_found(actor_user_id)

        target = await self._repository.search_by_id(target_user_id)
        if not target:
            raise UserNotFoundError.user_not_found(target_user_id)

        if not (actor.scopes.has_super_admin() or actor.scopes.has_admin() or actor.id == target.id):
            raise UserUpdateError.forbidden()

        next_username = username if username is not None else target.username
        next_email = email if email is not None else target.email

        existing_by_username = await self._repository.search_by_username(next_username)
        if existing_by_username and existing_by_username.id != target.id:
            raise UserAlreadyExistsError.by_username(next_username)

        if next_email:
            existing_by_email = await self._repository.search_by_email(next_email)
            if existing_by_email and existing_by_email.id != target.id:
                raise UserAlreadyExistsError.by_email(next_email)

        target.update_profile(username=next_username, email=next_email)

        await self._repository.save(target)

        await self._event_bus.publish(*target.pull_events())


class SendWelcomeEmailService:
    __slots__ = ("_email_sender", "_event_bus", "_hasher", "_repository")

    def __init__(
        self,
        repository: UserRepository,
        email_sender: EmailSender,
        event_bus: EventBus,
        hasher: PasswordHasher,
    ) -> None:
        self._repository = repository
        self._email_sender = email_sender
        self._event_bus = event_bus
        self._hasher = hasher

    async def execute(self, user_id: UserId, plain_password: UserPlainPassword) -> None:
        user = await self._repository.search_by_id(user_id)
        if not user:
            raise UserNotFoundError.user_not_found(user_id)

        if not await self._hasher.verify(plain_password.value, user.password.value):
            raise SendWelcomeEmailError.invalid_password()

        if not user.email:
            raise SendWelcomeEmailError.user_has_no_email()

        await self._email_sender.send_welcome(
            to_email=user.email,
            username=user.username,
            password=plain_password,
        )

        user.mark_as_welcome_email_sent()

        await self._event_bus.publish(*user.pull_events())


class UserDeleterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: UserRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, user_id: UserId) -> None:
        user = await self._repository.search_by_id(user_id)
        if not user:
            raise UserNotFoundError.user_not_found(user_id)

        user.mark_as_deleted()

        await self._repository.save(user)

        await self._event_bus.publish(*user.pull_events())
