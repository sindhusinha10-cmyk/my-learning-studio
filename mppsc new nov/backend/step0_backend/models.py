"""SQLAlchemy 2 catalog. Identities are stable hashes of alias+relative path; content changes create versions."""
from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import ForeignKey, Integer, String, Text, UniqueConstraint, Boolean, JSON
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Base(DeclarativeBase):
    pass


class Book(Base):
    """A PDF found under a configured source root."""

    __tablename__ = "books"
    __table_args__ = (UniqueConstraint("root_alias", "relpath", name="uq_books_location"),)

    id: Mapped[str] = mapped_column(String(32), primary_key=True)
    root_alias: Mapped[str] = mapped_column(String(64))
    relpath: Mapped[str] = mapped_column(String(1024))
    subject: Mapped[str] = mapped_column(String(128))
    filename: Mapped[str] = mapped_column(String(512))
    sha256: Mapped[str] = mapped_column(String(64))
    size_bytes: Mapped[int] = mapped_column(Integer)
    page_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    inspect_error: Mapped[str | None] = mapped_column(String(256), nullable=True)
    status: Mapped[str] = mapped_column(String(32))  # PRESENT | CHANGED | MISSING
    first_seen_at: Mapped[str] = mapped_column(String(32))
    last_seen_at: Mapped[str] = mapped_column(String(32))


class Transcript(Base):
    """A MD/TXT file found under a configured transcript root. Never auto-bound to a book."""

    __tablename__ = "transcripts"
    __table_args__ = (UniqueConstraint("root_alias", "relpath", name="uq_transcripts_location"),)

    id: Mapped[str] = mapped_column(String(32), primary_key=True)
    root_alias: Mapped[str] = mapped_column(String(64))
    relpath: Mapped[str] = mapped_column(String(1024))
    filename: Mapped[str] = mapped_column(String(512))
    format: Mapped[str] = mapped_column(String(8))  # md | txt
    sha256: Mapped[str] = mapped_column(String(64))
    size_bytes: Mapped[int] = mapped_column(Integer)
    utf8_valid: Mapped[bool] = mapped_column(Boolean)
    # EXISTING_UNVERIFIED: found, no provenance binding yet. CHANGED: content differs from last registered version.
    # MISSING: file no longer present. INVALID_UTF8: not valid UTF-8 (not usable as canonical text).
    state: Mapped[str] = mapped_column(String(32))
    bound_book_id: Mapped[str | None] = mapped_column(ForeignKey("books.id"), nullable=True)
    first_seen_at: Mapped[str] = mapped_column(String(32))
    last_seen_at: Mapped[str] = mapped_column(String(32))


class TranscriptVersion(Base):
    """Immutable record of each content hash seen for a transcript location."""

    __tablename__ = "transcript_versions"
    __table_args__ = (UniqueConstraint("transcript_id", "sha256", name="uq_transcript_version"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    transcript_id: Mapped[str] = mapped_column(ForeignKey("transcripts.id"))
    sha256: Mapped[str] = mapped_column(String(64))
    size_bytes: Mapped[int] = mapped_column(Integer)
    first_seen_at: Mapped[str] = mapped_column(String(32))


class ImportEvent(Base):
    __tablename__ = "import_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    kind: Mapped[str] = mapped_column(String(32))
    created_at: Mapped[str] = mapped_column(String(32))
    summary: Mapped[str] = mapped_column(Text)  # JSON text


# ========== Step 1: TOC Extraction & Consolidation ==========

class TocNode(Base):
    """A node (topic/subtopic) in a book's extracted TOC."""

    __tablename__ = "toc_nodes"
    __table_args__ = (
        UniqueConstraint("book_id", "node_id", name="uq_toc_node_book_node"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    book_id: Mapped[str] = mapped_column(ForeignKey("books.id"), nullable=False, index=True)
    node_id: Mapped[str] = mapped_column(String(64), nullable=False)  # stable ID from extractor
    title: Mapped[str] = mapped_column(String(512), nullable=False)
    level: Mapped[int] = mapped_column(Integer, nullable=False)  # 1=chapter, 2=section, etc.
    page_start: Mapped[int | None] = mapped_column(Integer, nullable=True)
    page_end: Mapped[int | None] = mapped_column(Integer, nullable=True)
    parent_node_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    source_sheet_start: Mapped[int | None] = mapped_column(Integer, nullable=True)
    source_sheet_end: Mapped[int | None] = mapped_column(Integer, nullable=True)
    is_ai_draft: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[str] = mapped_column(String(32), default=utcnow)


class ConsolidatedToc(Base):
    """Merged TOC across all books, with deduplicated topics."""

    __tablename__ = "consolidated_toc"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    schema_version: Mapped[str] = mapped_column(String(32), default="step1.consolidated.v1")
    generated_at: Mapped[str] = mapped_column(String(32), default=utcnow)
    toc_json: Mapped[dict] = mapped_column(JSON, nullable=False)  # full merged TOC structure
    books_included: Mapped[list] = mapped_column(JSON, nullable=False)  # list of book IDs
    source_toc_sha256: Mapped[str] = mapped_column(String(64), nullable=False)  # hash of input TOCs
    is_accepted: Mapped[bool] = mapped_column(Boolean, default=False)
    accepted_at: Mapped[str | None] = mapped_column(String(32), nullable=True)
    accepted_by: Mapped[str | None] = mapped_column(String(64), nullable=True)
    acceptance_status: Mapped[str] = mapped_column(String(32), default="PENDING_M4_REVIEW")  # PENDING_M4_REVIEW | ACCEPTED_M4


class Step1Acceptance(Base):
    """Owner acceptance record for Step 1 consolidated TOC."""

    __tablename__ = "step1_acceptance"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    consolidated_toc_id: Mapped[int] = mapped_column(ForeignKey("consolidated_toc.id"), nullable=False)
    skeleton_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    toc_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    acceptance_status: Mapped[str] = mapped_column(String(32), nullable=False)  # ACCEPTED_M4
    is_accepted_toc: Mapped[bool] = mapped_column(Boolean, default=False)
    accepted_at: Mapped[str] = mapped_column(String(32), nullable=False)
    accepted_by: Mapped[str] = mapped_column(String(64), nullable=False)
    # Four-hash binding for audit trail
    skeleton_json_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    toc_json_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    manifest_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    toc_evidence_sha256: Mapped[str] = mapped_column(String(64), nullable=False)


class BookToc(Base):
    """Per-book TOC header: which book's TOC was extracted, from which source, and how many nodes."""

    __tablename__ = "book_toc"

    book_id: Mapped[str] = mapped_column(ForeignKey("books.id"), primary_key=True)
    source_sha256: Mapped[str] = mapped_column(String(64), nullable=False)  # hash of the TOC input
    node_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="EXTRACTED")
    updated_at: Mapped[str] = mapped_column(String(32), default=utcnow)


# ========== Step 2: Source Placement ==========

class PlacementRecord(Base):
    """Base for Step 2 register rows: one JSON payload per record, scoped to a book and build."""

    __abstract__ = True

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    book_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    build_id: Mapped[str] = mapped_column(String(64), nullable=False)
    record_id: Mapped[str] = mapped_column(String(128), nullable=False)
    payload: Mapped[dict] = mapped_column(JSON, nullable=False)
    created_at: Mapped[str] = mapped_column(String(32), default=utcnow)


class Placement(PlacementRecord):
    __tablename__ = "placements"


class Claim(PlacementRecord):
    __tablename__ = "claims"


class Conflict(PlacementRecord):
    __tablename__ = "conflicts"


class Omission(PlacementRecord):
    __tablename__ = "omissions"


# ========== Phase 3: Book State (strict step gating) ==========

class BookState(Base):
    """One state row per book and step (1..5): what happened, who did it, and when.

    States are NOT_STARTED, RUNNING, RESULT_READY, ACCEPTED, CHANGES_REQUIRED,
    BLOCKED and STALE. Acceptance of step N is recorded on its own row, so a rerun
    can invalidate downstream rows without erasing the acceptance history of an
    upstream step that is still accepted.
    """

    __tablename__ = "book_state"
    __table_args__ = (UniqueConstraint("book_id", "step", name="uq_book_state_book_step"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    book_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    step: Mapped[int] = mapped_column(Integer, nullable=False)  # 1..5
    state: Mapped[str] = mapped_column(String(32), nullable=False, default="NOT_STARTED")
    actor: Mapped[str] = mapped_column(String(128), nullable=False, default="")
    reason: Mapped[str] = mapped_column(Text, nullable=False, default="")
    updated_at: Mapped[str] = mapped_column(String(32), nullable=False, default=utcnow)
    detail: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
