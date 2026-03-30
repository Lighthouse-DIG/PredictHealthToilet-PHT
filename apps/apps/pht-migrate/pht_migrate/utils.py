from os import environ


def get_postgres_database_url() -> str:
  return (
    f"postgresql+psycopg2://{environ['POSTGRES_USER']}:"
    f"{environ['POSTGRES_PASSWORD']}@{environ.get('POSTGRES_HOST', 'localhost')}:"
    f"{environ.get('POSTGRES_PORT', '5432')}/"
    f"{environ['POSTGRES_DB']}"
  )
