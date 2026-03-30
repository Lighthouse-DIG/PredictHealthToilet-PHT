from alembic import op
from pathlib import Path

revision = "ef5e5909088b"
down_revision = "46147b67762c"
branch_labels = None
depends_on = None

ALEMBIC_PATH = Path(__file__).parent.parent


def _run(filepath: str) -> None:
  path = ALEMBIC_PATH / filepath
  if not path.exists():
    raise RuntimeError(f"Missing SQL migration: {path}")
  op.execute(path.read_text())


def upgrade() -> None:
  _run("sql/upgrade/0011_users.sql")


def downgrade() -> None:
  _run("sql/downgrade/0011_users.sql")
