from alembic import op
from pathlib import Path

revision = "ff2799a94443"
down_revision = "840ecf486046"
branch_labels = None
depends_on = None

ALEMBIC_PATH = Path(__file__).parent.parent


def _run(filepath: str) -> None:
  path = ALEMBIC_PATH / filepath
  if not path.exists():
    raise RuntimeError(f"Missing SQL migration: {path}")
  op.execute(path.read_text())


def upgrade() -> None:
  _run("sql/upgrade/0007_alerts.sql")


def downgrade() -> None:
  _run("sql/downgrade/0007_alerts.sql")
