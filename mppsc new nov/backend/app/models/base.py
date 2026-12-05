"""SQLAlchemy models for Step0 backend."""

from datetime import datetime, timezone
from sqlalchemy import (
    Boolean, DateTime, Float, ForeignKey, Integer, String, Text, UniqueConstraint
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Book(Base):
    """A registered book/PDF source with subject and edition metadata."""
    __tablename__ = "books"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    subject: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    edition: Mapped[str | None] = mapped_column(String(128), nullable=True)
    language: Mapped[str] = mapped_column(String(32), default="eng", nullable=False)
    relative_path: Mapped[str] = mapped_column(Text, nullable=False)
    root: Mapped[str] = mapped_column(String(255), nullable=False)
    bytes: Mapped[int] = mapped_column(Integer, default=0)
    page_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    source_stat_size: Mapped[int | None] = mapped_column(Integer, nullable=True)
    source_stat_mtime_ns: Mapped[int | None] = mapped_column(Integer, nullable=True)
    missing: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    source_changed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=utcnow, onupdate=utcnow, nullable=False
    )

    transcripts: Mapped[list["TranscriptVersion"]] = relationship(
        back_populates="book", cascade="all, delete-orphan"
    )
    jobs: Mapped[list["Job"]] = relationship(
        back_populates="book", cascade="all, delete-orphan"
    )
    validations: Mapped[list["ValidationRun"]] = relationship(
        back_populates="book", cascade="all, delete-orphan"
    )
    annotations: Mapped[list["ReviewAnnotation"]] = relationship(
        back_populates="book", cascade="all, delete-orphan"
    )
    backups: Mapped[list["ArtifactBackup"]] = relationship(
        back_populates="book", cascade="all, delete-orphan"
    )


class TranscriptVersion(Base):
    """Immutable transcript version bound to a source book."""
    __tablename__ = "transcript_versions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    book_id: Mapped[str] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True
    )
    source_hash: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    page_count: Mapped[int] = mapped_column(Integer, nullable=False)
    coverage: Mapped[str] = mapped_column(String(32), default="unknown", nullable=False)
    method: Mapped[str] = mapped_column(String(32), nullable=False)
    settings: Mapped[str] = mapped_column(Text, default="{}", nullable=False)
    quality_flags: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    artifact_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False)

    book: Mapped["Book"] = relationship(back_populates="transcripts")
    page_results: Mapped[list["PageResult"]] = relationship(
        back_populates="transcript", cascade="all, delete-orphan"
    )


class PageResult(Base):
    """Per-page extraction result for a transcript version."""
    __tablename__ = "page_results"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    transcript_id: Mapped[str] = mapped_column(
        ForeignKey("transcript_versions.id", ondelete="CASCADE"), nullable=False, index=True
    )
    page_index: Mapped[int] = mapped_column(Integer, nullable=False)
    printed_label: Mapped[str | None] = mapped_column(String(64), nullable=True)
    extraction_method: Mapped[str] = mapped_column(String(32), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    text_locator: Mapped[str | None] = mapped_column(String(255), nullable=True)
    warnings: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    review_state: Mapped[str] = mapped_column(String(32), default="unreviewed", nullable=False)

    transcript: Mapped["TranscriptVersion"] = relationship(back_populates="page_results")

    __table_args__ = (
        UniqueConstraint("transcript_id", "page_index", name="uq_transcript_page"),
    )


class Job(Base):
    """Durable job record for inspection, conversion, validation, import."""
    __tablename__ = "jobs"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    book_id: Mapped[str] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True
    )
    kind: Mapped[str] = mapped_column(String(32), nullable=False)
    state: Mapped[str] = mapped_column(String(32), nullable=False, default="QUEUED")
    phase: Mapped[str | None] = mapped_column(String(64), nullable=True)
    progress_units: Mapped[int] = mapped_column(Integer, default=0)
    progress_total: Mapped[int | None] = mapped_column(Integer, nullable=True)
    lease_expiry: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    cancel_requested: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    errors: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    attempt_lineage: Mapped[str] = mapped_column(String(64), nullable=True)
    source_settings_hash: Mapped[str] = mapped_column(String(64), nullable=True)
    output_ref: Mapped[str | None] = mapped_column(String(255), nullable=True)
    source: Mapped[str | None] = mapped_column(String(512), nullable=True)
    run_dir: Mapped[str | None] = mapped_column(String(512), nullable=True)
    storage: Mapped[str | None] = mapped_column(String(512), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False)
    started_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    book: Mapped["Book"] = relationship(back_populates="jobs")
    attempts: Mapped[list["Attempt"]] = relationship(
        back_populates="job", cascade="all, delete-orphan"
    )
    events: Mapped[list["Event"]] = relationship(
        back_populates="job", cascade="all, delete-orphan"
    )


class Attempt(Base):
    """Attempt lineage for a job (retry creates new attempt, retains prior outputs)."""
    __tablename__ = "attempts"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    job_id: Mapped[str] = mapped_column(
        ForeignKey("jobs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    attempt_no: Mapped[int] = mapped_column(Integer, nullable=False)
    state: Mapped[str] = mapped_column(String(32), nullable=False)
    output_ref: Mapped[str | None] = mapped_column(String(255), nullable=True)
    errors: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    job: Mapped["Job"] = relationship(back_populates="attempts")


class Event(Base):
    """Durable ordered job event."""
    __tablename__ = "events"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    job_id: Mapped[str] = mapped_column(
        ForeignKey("jobs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False, index=True)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    structured: Mapped[str] = mapped_column(Text, default="{}", nullable=False)

    job: Mapped["Job"] = relationship(back_populates="events")


class ArtifactBackup(Base):
    """Opaque artifact/backup record with hash and verification."""
    __tablename__ = "artifact_backups"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    book_id: Mapped[str] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True
    )
    artifact_type: Mapped[str] = mapped_column(String(32), nullable=False)
    private_locator: Mapped[str] = mapped_column(String(512), nullable=False)
    bytes: Mapped[int] = mapped_column(Integer, nullable=False)
    sha256: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    verification_evidence: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False)

    book: Mapped["Book"] = relationship(back_populates="backups")


class ValidationRun(Base):
    """Automated validation bound to exact source/output versions."""
    __tablename__ = "validation_runs"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    book_id: Mapped[str] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True
    )
    source_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    output_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    settings_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    state: Mapped[str] = mapped_column(String(32), nullable=False, default="QUEUED")
    checks: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    suspicious_pages: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    review_coverage: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    book: Mapped["Book"] = relationship(back_populates="validations")


class ReviewAnnotation(Base):
    """Reviewer annotation bound to exact artifact version."""
    __tablename__ = "review_annotations"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    book_id: Mapped[str] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True
    )
    page_index: Mapped[int] = mapped_column(Integer, nullable=False)
    issue: Mapped[str] = mapped_column(String(64), nullable=False)
    disposition: Mapped[str] = mapped_column(String(64), nullable=False)
    reviewer_identity: Mapped[str] = mapped_column(String(128), nullable=False)
    artifact_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    evidence: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False)

    book: Mapped["Book"] = relationship(back_populates="annotations")


class ImportCandidate(Base):
    """Import candidate from discovery dry-run."""
    __tablename__ = "import_candidates"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    import_run_id: Mapped[str] = mapped_column(
        ForeignKey("import_runs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    source_path: Mapped[str] = mapped_column(String(512), nullable=False)
    content_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    proposed_binding: Mapped[str | None] = mapped_column(String(64), nullable=True)
    conflict: Mapped[str] = mapped_column(String(255), nullable=True)
    decision: Mapped[str] = mapped_column(String(32), default="pending", nullable=False)

    import_run: Mapped["ImportRun"] = relationship(back_populates="candidates")


class ImportRun(Base):
    """Import discovery run with revisions."""
    __tablename__ = "import_runs"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    root_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="QUEUED")
    candidates_count: Mapped[int] = mapped_column(Integer, default=0)
    conflicts_count: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, nullable=False)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    candidates: Mapped[list["ImportCandidate"]] = relationship(
        back_populates="import_run", cascade="all, delete-orphan"
    )
