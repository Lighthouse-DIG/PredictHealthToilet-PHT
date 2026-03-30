from argparse import ArgumentParser
from subprocess import call  # nosec: B404
from pathlib import Path
from sys import exit, stderr
from glob import glob

from sqlalchemy import create_engine, text

from pht_migrate.utils import get_postgres_database_url


ROOT_DIR = Path(__file__).resolve().parent

SQL_UPGRADE_DIR = ROOT_DIR / "sql" / "upgrade"
SQL_SEEDERS_DIR = ROOT_DIR / "sql" / "seeders"
SQL_DOWNGRADE_DIR = ROOT_DIR / "sql" / "downgrade"
VERSIONS_DIR = ROOT_DIR / "versions"


def _run_uv_alembic(args: list[str]) -> int:
  return call(["uv", "run", "alembic", *args])  # nosec: B603, B607


def _get_next_migration_number() -> str:
  """Returns next migration number as a zero-padded 4-digit string."""
  sql_files = [sql_file.name for sql_file in SQL_UPGRADE_DIR.glob("*.sql")]
  nums: list[int] = []
  for sql_file in sql_files:
    if len(sql_file) >= 4:
      nums.append(int(sql_file[:4]))
  next_num = max(nums, default=-1) + 1
  return f"{next_num:04d}"


def _snake_case(s: str) -> str:
  return s.strip().replace("-", "_").replace(" ", "_").replace(".", "_").lower()


def make_migration(description: str) -> None:
  filename_stub = f"{_get_next_migration_number()}_{_snake_case(description)}"
  upgrade_file = SQL_UPGRADE_DIR / f"{filename_stub}.sql"
  downgrade_file = SQL_DOWNGRADE_DIR / f"{filename_stub}.sql"

  if not upgrade_file.exists():
    upgrade_file.write_text("-- TODO")
  if not downgrade_file.exists():
    downgrade_file.write_text("-- TODO")

  before_files = set(glob(str(VERSIONS_DIR / "*.py")))
  exitcode = _run_uv_alembic(["revision", "-m", _snake_case(description)])
  after_files = set(glob(str(VERSIONS_DIR / "*.py")))
  generated_files = list(after_files - before_files)
  generated_file = Path(generated_files[0]) if generated_files else None

  if generated_file and generated_file.exists():
    generated_file.write_text(generated_file.read_text().replace("0000_UNKNOWN.sql", f"{filename_stub}.sql"))

  if exitcode == 0:
    print(f"  Generating {upgrade_file} ...  done")
    print(f"  Generating {downgrade_file} ...  done")
  else:
    print("Alembic revision generation failed", file=stderr)
    exit(exitcode)


def _run_seeders() -> None:
  with create_engine(get_postgres_database_url()).begin() as connection:
    for seed_file in sorted(SQL_SEEDERS_DIR.glob("*.sql"), key=lambda p: p.name):
      print(f"Running seeder: {seed_file}")
      with open(seed_file, "r", encoding="utf-8") as file:
        connection.execute(text(file.read()))


def main() -> None:
  parser = ArgumentParser(prog="pht-migrate", description="PHT migration tool")
  subparsers = parser.add_subparsers(dest="command", required=True)

  make_parser = subparsers.add_parser("make:migration", help="Create a the migration files.")
  make_parser.add_argument("description", help="The migration name or description.")

  migrate_parser = subparsers.add_parser("migrate", help="Upgrade the database to the latest migration.")
  migrate_parser.add_argument("--seed", action="store_true", help="Run seeders after migrating.", default=False)
  subparsers.add_parser("migrate:rollback", help="Rollback the last migration.")
  subparsers.add_parser("migrate:reset", help="Reset the database to the latest migration.")
  refresh_parser = subparsers.add_parser("migrate:refresh", help="Rollback all migrations and run them again.")
  refresh_parser.add_argument("--seed", action="store_true", help="Run seeders after refreshing migrations.", default=False)

  args = parser.parse_args()

  if args.command == "make:migration":
    make_migration(args.description)
  elif args.command == "migrate":
    _run_uv_alembic(["upgrade", "head"])
    if args.seed:
      _run_seeders()
  elif args.command == "migrate:rollback":
    _run_uv_alembic(["downgrade", "-1"])
  elif args.command == "migrate:reset":
    _run_uv_alembic(["downgrade", "base"])
  elif args.command == "migrate:refresh":
    _run_uv_alembic(["downgrade", "base"])
    _run_uv_alembic(["upgrade", "head"])
    if args.seed:
      _run_seeders()
  else:
    parser.print_help()
