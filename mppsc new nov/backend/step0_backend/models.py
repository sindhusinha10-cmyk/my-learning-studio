"""SQLAlchemy 2 catalog. Identities are stable hashes of alias+relative path; content changes create versions."""
from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import ForeignKey, Integer, String, Text, UniqueConstraint, Boolean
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
