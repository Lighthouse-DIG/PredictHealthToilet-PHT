from alembic import context
from sqlalchemy import create_engine

from pht_migrate.utils import get_postgres_database_url


def run_migrations_online() -> None:
  engine = create_engine(get_postgres_database_url())
  with engine.connect() as connection:
    context.configure(connection=connection)
    with context.begin_transaction():
      context.run_migrations()


def run_migrations_offline() -> None:
  context.configure(
    url=get_postgres_database_url(),
    literal_binds=True,
    dialect_opts={"paramstyle": "named"},
  )
  with context.begin_transaction():
    context.run_migrations()


if context.is_offline_mode():
  run_migrations_offline()
else:
  run_migrations_online()
