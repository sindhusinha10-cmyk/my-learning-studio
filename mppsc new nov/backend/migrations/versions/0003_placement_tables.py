"""Step 2 placement tables: placements, claims, conflicts, omissions.

Each row stores one register record as a JSON payload, scoped to book_id and build_id.

Revision ID: 0003
Revises: 0002
"""
from alembic import op
import sqlalchemy as sa

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None

TABLES = ("placements", "claims", "conflicts", "omissions")


def upgrade() -> None:
    for name in TABLES:
        op.create_table(
            name,
            sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
            sa.Column("book_id", sa.String(32), nullable=False),
            sa.Column("build_id", sa.String(64), nullable=False),
            sa.Column("record_id", sa.String(128), nullable=False),
            sa.Column("payload", sa.JSON, nullable=False),
            sa.Column("created_at", sa.String(32), nullable=False),
        )
        op.create_index(f"ix_{name}_book_id", name, ["book_id"])


def downgrade() -> None:
    for name in reversed(TABLES):
        op.drop_table(name)
