"""Step 1 TOC tables: toc_nodes, book_toc, consolidated_toc, step1_acceptance.

Revision ID: 0002
Revises: 0001
Create Date: 2026-11-30
"""
from alembic import op
import sqlalchemy as sa

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "toc_nodes",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("book_id", sa.String(32), sa.ForeignKey("books.id"), nullable=False),
        sa.Column("node_id", sa.String(64), nullable=False),
        sa.Column("title", sa.String(512), nullable=False),
        sa.Column("level", sa.Integer, nullable=False),
        sa.Column("page_start", sa.Integer, nullable=True),
        sa.Column("page_end", sa.Integer, nullable=True),
        sa.Column("parent_node_id", sa.String(64), nullable=True),
        sa.Column("source_sheet_start", sa.Integer, nullable=True),
        sa.Column("source_sheet_end", sa.Integer, nullable=True),
        sa.Column("is_ai_draft", sa.Boolean, default=False, nullable=False),
        sa.Column("created_at", sa.String(32), nullable=False),
        sa.UniqueConstraint("book_id", "node_id", name="uq_toc_node_book_node"),
    )
    op.create_index("ix_toc_nodes_book_id", "toc_nodes", ["book_id"])

    op.create_table(
        "book_toc",
        sa.Column("book_id", sa.String(32), sa.ForeignKey("books.id"), primary_key=True),
        sa.Column("source_sha256", sa.String(64), nullable=False),
        sa.Column("node_count", sa.Integer, nullable=False, default=0),
        sa.Column("status", sa.String(32), nullable=False, default="EXTRACTED"),
        sa.Column("updated_at", sa.String(32), nullable=False),
    )

    op.create_table(
        "consolidated_toc",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("schema_version", sa.String(32), default="step1.consolidated.v1", nullable=False),
        sa.Column("generated_at", sa.String(32), nullable=False),
        sa.Column("toc_json", sa.JSON, nullable=False),
        sa.Column("books_included", sa.JSON, nullable=False),
        sa.Column("source_toc_sha256", sa.String(64), nullable=False),
        sa.Column("is_accepted", sa.Boolean, default=False, nullable=False),
        sa.Column("accepted_at", sa.String(32), nullable=True),
        sa.Column("accepted_by", sa.String(64), nullable=True),
        sa.Column("acceptance_status", sa.String(32), default="PENDING_M4_REVIEW", nullable=False),
    )

    op.create_table(
        "step1_acceptance",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("consolidated_toc_id", sa.Integer, sa.ForeignKey("consolidated_toc.id"), nullable=False),
        sa.Column("skeleton_sha256", sa.String(64), nullable=False),
        sa.Column("toc_sha256", sa.String(64), nullable=False),
        sa.Column("acceptance_status", sa.String(32), nullable=False),
        sa.Column("is_accepted_toc", sa.Boolean, default=False, nullable=False),
        sa.Column("accepted_at", sa.String(32), nullable=False),
        sa.Column("accepted_by", sa.String(64), nullable=False),
        sa.Column("skeleton_json_sha256", sa.String(64), nullable=False),
        sa.Column("toc_json_sha256", sa.String(64), nullable=False),
        sa.Column("manifest_sha256", sa.String(64), nullable=False),
        sa.Column("toc_evidence_sha256", sa.String(64), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("step1_acceptance")
    op.drop_table("consolidated_toc")
    op.drop_table("toc_nodes")
    op.drop_table("book_toc")