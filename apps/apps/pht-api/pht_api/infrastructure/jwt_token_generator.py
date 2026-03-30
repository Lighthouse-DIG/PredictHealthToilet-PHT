from typing import Any

from jwt import decode, encode

from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserId
from pht_api.domain.user.repositories import TokenGenerator, UserRepository
from pht_api.shared.timestamps import now_utc


class JwtTokenGenerator(TokenGenerator):
    __slots__ = ("_algorithm", "_repository", "_secret_key")

    def __init__(self, secret_key: str, algorithm: str, repository: UserRepository) -> None:
        self._secret_key = secret_key
        self._algorithm = algorithm
        self._repository = repository

    async def generate_token(self, user: User) -> str:
        payload = self._encode_payload(user)

        return encode(payload, self._secret_key, algorithm=self._algorithm)

    async def decode_token(self, token: str) -> User | None:
        payload: dict[str, Any] | None = decode(token, self._secret_key, algorithms=[self._algorithm])

        if payload is None or not isinstance(payload, dict) or "sub" not in payload:
            return None

        if user := await self._repository.search_by_id(UserId(payload["sub"])):
            return user

        return None

    @staticmethod
    def _encode_payload(user: User) -> dict[str, Any]:
        expire = now_utc() + user.scopes.token_expiration_timedelta()
        return {
            "sub": str(user.id),
            "username": user.username.value,
            "scopes": [scope.value for scope in user.scopes.value],
            "exp": expire.timestamp(),
        }
