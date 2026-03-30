from pwdlib import PasswordHash

from pht_api.shared.password_hasher import PasswordHasher


class PwdlibPasswordHasher(PasswordHasher):
    __slots__ = ("_hasher",)

    def __init__(self, hasher: PasswordHash) -> None:
        self._hasher = hasher

    async def hash(self, password: str) -> str:
        return self._hasher.hash(password)

    async def verify(self, password: str, hashed_password: str) -> bool:
        return self._hasher.verify(password, hashed_password)
