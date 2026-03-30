from alembic import op
from pathlib import Path

revision = "7e6578b57109"
down_revision = "ff03321325ed"
branch_labels = None
depends_on = None

ALEMBIC_PATH = Path(__file__).parent.parent


def _run(filepath: str) -> None:
  path = ALEMBIC_PATH / filepath
  if not path.exists():
    raise RuntimeError(f"Missing SQL migration: {path}")
  op.execute(path.read_text())


def upgrade() -> None:
  _run("sql/upgrade/0005_biomarkers.sql")


def downgrade() -> None:
  _run("sql/downgrade/0005_biomarkers.sql")
