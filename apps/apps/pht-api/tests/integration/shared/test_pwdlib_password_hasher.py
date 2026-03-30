from faker import Faker
from pwdlib import PasswordHash

from pht_api.shared.pwdlib_password_hasher import PwdlibPasswordHasher

_faker = Faker()


class TestPwdlibPasswordHasher:
    def setup_method(self) -> None:
        self._hasher = PwdlibPasswordHasher(PasswordHash.recommended())

    async def test_hash_and_verify_returns_true_for_correct_password(self) -> None:
        password = _faker.password()

        password_hash = await self._hasher.hash(password)

        assert password_hash != password
        assert await self._hasher.verify(password, password_hash) is True

    async def test_verify_returns_false_for_incorrect_password(self) -> None:
        password = _faker.password()
        wrong_password = _faker.password()

        password_hash = await self._hasher.hash(password)
        result = await self._hasher.verify(wrong_password, password_hash)

        assert result is False

    async def test_different_passwords_generate_different_hashes(self) -> None:
        password1 = _faker.password()
        password2 = _faker.password()

        hash1 = await self._hasher.hash(password1)
        hash2 = await self._hasher.hash(password2)

        assert hash1 != hash2

    async def test_same_password_generates_different_hashes_due_to_salt(self) -> None:
        password = _faker.password()

        hash1 = await self._hasher.hash(password)
        hash2 = await self._hasher.hash(password)

        assert hash1 != hash2
        assert await self._hasher.verify(password, hash1) is True
        assert await self._hasher.verify(password, hash2) is True

    async def test_verify_with_empty_password_returns_false(self) -> None:
        password = _faker.password()

        password_hash = await self._hasher.hash(password)
        result = await self._hasher.verify("", password_hash)

        assert result is False
