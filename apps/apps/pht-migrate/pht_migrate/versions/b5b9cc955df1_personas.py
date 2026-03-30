from alembic import op
from pathlib import Path

revision = "b5b9cc955df1"
down_revision = "5eaf5f7169fc"
branch_labels = None
depends_on = None

ALEMBIC_PATH = Path(__file__).parent.parent


def _run(filepath: str) -> None:
  path = ALEMBIC_PATH / filepath
  if not path.exists():
    raise RuntimeError(f"Missing SQL migration: {path}")
  op.execute(path.read_text())


def upgrade() -> None:
  _run("sql/upgrade/0003_personas.sql")


def downgrade() -> None:
  _run("sql/downgrade/0003_personas.sql")
