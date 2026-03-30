from asyncpg import Pool, Record

from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserEmail, UserId, UserLanguage, Username, UsernameOrEmail, UserPassword, UserScope, UserScopes
from pht_api.domain.user.repositories import UserRepository
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx


class PostgresUserRepository(UserRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def exists(self) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM users WHERE deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query)

    async def exists_by_scope(self, scope: UserScope) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM users WHERE $1 = ANY(scopes) AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, scope.value)

    async def exists_by_id(self, user_id: UserId) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM users WHERE id = $1 AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, str(user_id))

    async def exists_by_username(self, username: Username) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM users WHERE username = $1 AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, username.value)

    async def exists_by_email(self, email: UserEmail) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM users WHERE email = $1 AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, email.value)

    async def search_by_username(self, username: Username) -> User | None:
        query = "SELECT * FROM users WHERE username = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            if row := await conn.fetchrow(query, username.value):
                return self._row_to_user(row)
            return None

    async def search_by_id(self, user_id: UserId) -> User | None:
        query = "SELECT * FROM users WHERE id = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            if row := await conn.fetchrow(query, str(user_id)):
                return self._row_to_user(row)
            return None

    async def search_by_email(self, email: UserEmail) -> User | None:
        query = "SELECT * FROM users WHERE email = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            if row := await conn.fetchrow(query, email.value):
                return self._row_to_user(row)
            return None

    async def search_by_username_or_email(self, username_or_email: UsernameOrEmail) -> User | None:
        query = "SELECT * FROM users WHERE username = $1 OR email = $2 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            if row := await conn.fetchrow(query, username_or_email.value, username_or_email.value):
                return self._row_to_user(row)
        return None

    async def list_all(self) -> list[User]:
        query = "SELECT * FROM users WHERE deleted_at IS NULL ORDER BY created_at DESC"
        async with postgres_database_connection_ctx(self._pool) as conn:
            rows = await conn.fetch(query)
            return [self._row_to_user(row) for row in rows]

    async def save(self, user: User) -> None:
        query = """
        INSERT INTO users (id, username, email, password, scopes, preferred_language, created_at, updated_at, deleted_at)
        VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9)
        ON CONFLICT (id) DO UPDATE
        SET username = EXCLUDED.username,
            email = EXCLUDED.email,
            password = EXCLUDED.password,
            scopes = EXCLUDED.scopes,
            preferred_language = EXCLUDED.preferred_language,
            updated_at = EXCLUDED.updated_at,
            deleted_at = EXCLUDED.deleted_at
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                query,
                str(user.id),
                user.username.value,
                user.email.value if user.email else None,
                user.password.value,
                [str(scope.value) for scope in user.scopes.value],
                str(user.preferred_language.value),
                user.created_at,
                user.updated_at,
                user.deleted_at,
            )

    @staticmethod
    def _row_to_user(row: Record) -> User:
        return User(
            id_=UserId(str(row["id"])),
            username=Username(value=row["username"]),
            email=UserEmail(value=row["email"]) if row["email"] else None,
            password=UserPassword(value=row["password"]),
            scopes=UserScopes.from_primitives(row["scopes"]),
            preferred_language=UserLanguage(value=row["preferred_language"]),
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            deleted_at=row["deleted_at"],
        )
