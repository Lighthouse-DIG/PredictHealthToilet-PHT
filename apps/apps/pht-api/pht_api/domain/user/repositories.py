from abc import ABC, abstractmethod

from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserEmail, UserId, Username, UsernameOrEmail, UserPlainPassword, UserScope


class UserRepository(ABC):
    @abstractmethod
    async def exists(self) -> bool: ...

    @abstractmethod
    async def exists_by_scope(self, scope: UserScope) -> bool: ...

    @abstractmethod
    async def exists_by_id(self, user_id: UserId) -> bool: ...

    @abstractmethod
    async def exists_by_username(self, username: Username) -> bool: ...

    @abstractmethod
    async def exists_by_email(self, email: UserEmail) -> bool: ...

    @abstractmethod
    async def search_by_username(self, username: Username) -> User | None: ...

    @abstractmethod
    async def search_by_id(self, user_id: UserId) -> User | None: ...

    @abstractmethod
    async def search_by_email(self, email: UserEmail) -> User | None: ...

    @abstractmethod
    async def search_by_username_or_email(self, username_or_email: UsernameOrEmail) -> User | None: ...

    @abstractmethod
    async def save(self, user: User) -> None: ...

    @abstractmethod
    async def list_all(self) -> list[User]: ...


class TokenGenerator(ABC):
    @abstractmethod
    async def generate_token(self, user: User) -> str: ...

    @abstractmethod
    async def decode_token(self, token: str) -> User | None: ...


class EmailSender(ABC):
    @abstractmethod
    async def send_welcome(self, to_email: UserEmail, username: Username, password: UserPlainPassword) -> None: ...
