from alembic import op
from pathlib import Path

revision = "1edbdeb95ad3"
down_revision = "111780e3c478"
branch_labels = None
depends_on = None

ALEMBIC_PATH = Path(__file__).parent.parent


def _run(filepath: str) -> None:
  path = ALEMBIC_PATH / filepath
  if not path.exists():
    raise RuntimeError(f"Missing SQL migration: {path}")
  op.execute(path.read_text())


def upgrade() -> None:
  _run("sql/upgrade/0019_biomarkers.sql")


def downgrade() -> None:
  _run("sql/downgrade/0019_biomarkers.sql")
