"""BookState step machine: one row per book and step (1..5).

Each row carries the state (NOT_STARTED, RUNNING, RESULT_READY, ACCEPTED,
CHANGES_REQUIRED, BLOCKED, STALE), the actor and reason for the last change,
the update timestamp and a JSON detail payload. Acceptance is recorded per
step, so a downstream rerun does not erase an upstream acceptance.

This migration file stays importable where alembic is not installed: the op
import is optional and only the migration runner needs it.

Revision ID: 0004
Revises: 0003
"""
try:
    from alembic import op
except ImportError:  # alembic is only needed while a migration is being applied
    op = None

import sqlalchemy as sa

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "book_state",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("book_id", sa.String(64), nullable=False),
        sa.Column("step", sa.Integer, nullable=False),
        sa.Column("state", sa.String(32), nullable=False),
        sa.Column("actor", sa.String(128), nullable=False),
        sa.Column("reason", sa.Text, nullable=False),
        sa.Column("updated_at", sa.String(32), nullable=False),
        sa.Column("detail", sa.JSON, nullable=False),
        sa.UniqueConstraint("book_id", "step", name="uq_book_state_book_step"),
    )
    op.create_index("ix_book_state_book_id", "book_state", ["book_id"])


def downgrade() -> None:
    op.drop_index("ix_book_state_book_id", table_name="book_state")
    op.drop_table("book_state")
