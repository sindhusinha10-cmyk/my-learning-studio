"""Initial Step0 catalog: books, transcripts, versions, import events.

Revision ID: 0001
Revises:
Create Date: 2026-11-29
"""
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "books",
        sa.Column("id", sa.String(32), primary_key=True),
        sa.Column("root_alias", sa.String(64), nullable=False),
        sa.Column("relpath", sa.String(1024), nullable=False),
        sa.Column("subject", sa.String(128), nullable=False),
        sa.Column("filename", sa.String(512), nullable=False),
        sa.Column("sha256", sa.String(64), nullable=False),
        sa.Column("size_bytes", sa.Integer, nullable=False),
        sa.Column("page_count", sa.Integer, nullable=True),
        sa.Column("inspect_error", sa.String(256), nullable=True),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("first_seen_at", sa.String(32), nullable=False),
        sa.Column("last_seen_at", sa.String(32), nullable=False),
        sa.UniqueConstraint("root_alias", "relpath", name="uq_books_location"),
    )
    op.create_table(
        "transcripts",
        sa.Column("id", sa.String(32), primary_key=True),
        sa.Column("root_alias", sa.String(64), nullable=False),
        sa.Column("relpath", sa.String(1024), nullable=False),
        sa.Column("filename", sa.String(512), nullable=False),
        sa.Column("format", sa.String(8), nullable=False),
        sa.Column("sha256", sa.String(64), nullable=False),
        sa.Column("size_bytes", sa.Integer, nullable=False),
        sa.Column("utf8_valid", sa.Boolean, nullable=False),
        sa.Column("state", sa.String(32), nullable=False),
        sa.Column("bound_book_id", sa.String(32), sa.ForeignKey("books.id"), nullable=True),
        sa.Column("first_seen_at", sa.String(32), nullable=False),
        sa.Column("last_seen_at", sa.String(32), nullable=False),
        sa.UniqueConstraint("root_alias", "relpath", name="uq_transcripts_location"),
    )
    op.create_table(
        "transcript_versions",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("transcript_id", sa.String(32), sa.ForeignKey("transcripts.id"), nullable=False),
        sa.Column("sha256", sa.String(64), nullable=False),
        sa.Column("size_bytes", sa.Integer, nullable=False),
        sa.Column("first_seen_at", sa.String(32), nullable=False),
        sa.UniqueConstraint("transcript_id", "sha256", name="uq_transcript_version"),
    )
    op.create_table(
        "import_events",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("kind", sa.String(32), nullable=False),
        sa.Column("created_at", sa.String(32), nullable=False),
        sa.Column("summary", sa.Text, nullable=False),
    )


def downgrade() -> None:
    op.drop_table("import_events")
    op.drop_table("transcript_versions")
    op.drop_table("transcripts")
    op.drop_table("books")
