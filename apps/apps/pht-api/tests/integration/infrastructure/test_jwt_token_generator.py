from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock, MagicMock

import pytest
from jwt import DecodeError, InvalidSignatureError, decode

from pht_api.domain.user.fields import UserScope
from pht_api.infrastructure.jwt_token_generator import JwtTokenGenerator
from tests.fixtures.user_fields_mother import (
    UserEmailMother,
    UserMother,
    UsernameMother,
    UserScopesMother,
)


class TestJwtTokenGenerator:
    def setup_method(self) -> None:
        self._secret_key = "test-secret-key-for-jwt-token-generation"
        self._algorithm = "HS256"
        self._repository = MagicMock()
        self._generator = JwtTokenGenerator(secret_key=self._secret_key, algorithm=self._algorithm, repository=self._repository)

    async def test_generate_token_creates_valid_token(self) -> None:
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))

        token = await self._generator.generate_token(user)

        assert token.count(".") == 2

    async def test_decode_token_returns_correct_payload(self) -> None:
        user = UserMother.create(
            username=UsernameMother.create("testuser"),
            email=UserEmailMother.create("test@example.com"),
            scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}),
        )
        self._repository.search_by_id = AsyncMock(return_value=user)

        token = await self._generator.generate_token(user)
        decoded_user = await self._generator.decode_token(token)

        assert decoded_user is not None
        assert decoded_user.id == user.id
        assert decoded_user.username.value == "testuser"

        payload = decode(token, self._secret_key, algorithms=[self._algorithm])
        assert payload["sub"] == str(user.id)
        assert payload["username"] == "testuser"
        assert payload["scopes"] == ["role:patient"]
        assert "exp" in payload

    async def test_token_expiration_based_on_scopes_super_admin(self) -> None:
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_SUPER_ADMIN}))
        self._repository.search_by_id = AsyncMock(return_value=user)

        token = await self._generator.generate_token(user)
        payload = decode(token, self._secret_key, algorithms=[self._algorithm])

        exp_timestamp = payload["exp"]
        exp_datetime = datetime.fromtimestamp(exp_timestamp, tz=timezone.utc)
        now = datetime.now(timezone.utc)
        expected_exp = now + timedelta(hours=8)

        assert abs((exp_datetime - expected_exp).total_seconds()) < 60

    async def test_token_expiration_based_on_scopes_admin(self) -> None:
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_ADMIN}))
        self._repository.search_by_id = AsyncMock(return_value=user)

        token = await self._generator.generate_token(user)
        payload = decode(token, self._secret_key, algorithms=[self._algorithm])

        exp_timestamp = payload["exp"]
        exp_datetime = datetime.fromtimestamp(exp_timestamp, tz=timezone.utc)
        now = datetime.now(timezone.utc)
        expected_exp = now + timedelta(days=1)

        assert abs((exp_datetime - expected_exp).total_seconds()) < 60

    async def test_token_expiration_based_on_scopes_patient(self):
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))
        self._repository.search_by_id = AsyncMock(return_value=user)

        token = await self._generator.generate_token(user)
        payload = decode(token, self._secret_key, algorithms=[self._algorithm])

        exp_timestamp = payload["exp"]
        exp_datetime = datetime.fromtimestamp(exp_timestamp, tz=timezone.utc)
        now = datetime.now(timezone.utc)
        expected_exp = now + timedelta(days=3)

        assert abs((exp_datetime - expected_exp).total_seconds()) < 60

    async def test_token_expiration_based_on_scopes_practitioner(self):
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PRACTITIONER}))
        self._repository.search_by_id = AsyncMock(return_value=user)

        token = await self._generator.generate_token(user)
        payload = decode(token, self._secret_key, algorithms=[self._algorithm])

        exp_timestamp = payload["exp"]
        exp_datetime = datetime.fromtimestamp(exp_timestamp, tz=timezone.utc)
        now = datetime.now(timezone.utc)
        expected_exp = now + timedelta(weeks=1)

        assert abs((exp_datetime - expected_exp).total_seconds()) < 60

    async def test_token_expiration_based_on_scopes_measurements_write(self):
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.MEASUREMENTS_WRITE}))
        self._repository.search_by_id = AsyncMock(return_value=user)

        token = await self._generator.generate_token(user)
        payload = decode(token, self._secret_key, algorithms=[self._algorithm])

        exp_timestamp = payload["exp"]
        exp_datetime = datetime.fromtimestamp(exp_timestamp, tz=timezone.utc)
        now = datetime.now(timezone.utc)
        expected_exp = now + timedelta(weeks=2)

        assert abs((exp_datetime - expected_exp).total_seconds()) < 60

    async def test_token_expiration_based_on_scopes_analysis_write(self):
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ANALYTICS_WRITE}))
        self._repository.search_by_id = AsyncMock(return_value=user)

        token = await self._generator.generate_token(user)
        payload = decode(token, self._secret_key, algorithms=[self._algorithm])

        exp_timestamp = payload["exp"]
        exp_datetime = datetime.fromtimestamp(exp_timestamp, tz=timezone.utc)
        now = datetime.now(timezone.utc)
        expected_exp = now + timedelta(hours=1)

        assert abs((exp_datetime - expected_exp).total_seconds()) < 60

    async def test_decode_token_with_wrong_secret_key_raises_error(self) -> None:
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.ROLE_PATIENT}))

        token = await self._generator.generate_token(user)

        wrong_generator = JwtTokenGenerator(secret_key="wrong-secret-key", algorithm=self._algorithm, repository=self._repository)

        with pytest.raises(InvalidSignatureError):
            await wrong_generator.decode_token(token)

    async def test_decode_token_with_invalid_token_raises_error(self) -> None:
        invalid_token = "invalid.token.here"

        with pytest.raises(DecodeError):
            await self._generator.decode_token(invalid_token)

    async def test_decode_token_with_malformed_token_raises_error(self) -> None:
        malformed_token = "not.a.valid.jwt.token.format"

        with pytest.raises(DecodeError):
            await self._generator.decode_token(malformed_token)

    async def test_token_includes_all_user_scopes(self) -> None:
        user = UserMother.create(scopes=UserScopesMother.create({UserScope.MEASUREMENTS_WRITE, UserScope.ANALYTICS_WRITE}))
        self._repository.search_by_id = AsyncMock(return_value=user)

        token = await self._generator.generate_token(user)
        payload = decode(token, self._secret_key, algorithms=[self._algorithm])

        assert len(payload["scopes"]) == 2
        assert "measurements:write" in payload["scopes"]
        assert "analytics:write" in payload["scopes"]
