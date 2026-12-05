"""Pydantic schemas for Step0 API contracts."""

from datetime import datetime
from typing import Any, Optional
from pydantic import BaseModel, ConfigDict


class BookBase(BaseModel):
    title: str
    subject: str
    edition: Optional[str] = None
    language: str = "eng"


class BookCreate(BookBase):
    relative_path: str
    root: str
    bytes: int = 0
    page_count: Optional[int] = None


class BookResponse(BookBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    relative_path: str
    root: str
    bytes: int
    page_count: Optional[int]
    source_stat_size: Optional[int]
    source_stat_mtime_ns: Optional[int]
    missing: bool
    source_changed: bool
    created_at: datetime
    updated_at: datetime


class TranscriptVersionBase(BaseModel):
    source_hash: str
    page_count: int
    coverage: str = "unknown"
    method: str
    settings: str = "{}"
    quality_flags: str = "[]"
    artifact_id: Optional[str] = None


class TranscriptVersionResponse(TranscriptVersionBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    book_id: str
    created_at: datetime


class PageResultBase(BaseModel):
    page_index: int
    printed_label: Optional[str] = None
    extraction_method: str
    status: str
    text_locator: Optional[str] = None
    warnings: str = "[]"
    review_state: str = "unreviewed"


class PageResultResponse(PageResultBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    transcript_id: str


class JobBase(BaseModel):
    book_id: str
    kind: str


class JobCreate(JobBase):
    source_settings_hash: Optional[str] = None


class JobResponse(JobBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    state: str
    phase: Optional[str] = None
    progress_units: int
    progress_total: Optional[int]
    lease_expiry: Optional[datetime]
    cancel_requested: bool
    errors: str
    attempt_lineage: Optional[str]
    source_settings_hash: Optional[str]
    output_ref: Optional[str]
    created_at: datetime
    started_at: Optional[datetime]
    finished_at: Optional[datetime]


class JobStartResponse(BaseModel):
    job_id: str


class ArtifactBackupBase(BaseModel):
    artifact_type: str
    private_locator: str
    bytes: int
    sha256: str
    verification_evidence: str = "[]"


class ArtifactBackupResponse(ArtifactBackupBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    book_id: str
    created_at: datetime


class ValidationRunBase(BaseModel):
    source_hash: str
    output_hash: str
    settings_hash: str


class ValidationRunResponse(ValidationRunBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    book_id: str
    state: str
    checks: str
    suspicious_pages: str
    review_coverage: str
    created_at: datetime
    finished_at: Optional[datetime]


class ReviewAnnotationBase(BaseModel):
    page_index: int
    issue: str
    disposition: str
    reviewer_identity: str
    artifact_hash: str
    evidence: str = "[]"


class ReviewAnnotationResponse(ReviewAnnotationBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    book_id: str
    created_at: datetime


class CapabilitiesResponse(BaseModel):
    pypdf: bool
    pdfium: bool
    pillow: bool
    rapidocr: bool
    tesseract: bool
    tesseract_languages: list[str]
    python: str
    external_ai: bool


class HealthResponse(BaseModel):
    status: str
    dependencies: dict[str, str]


class ImportCandidateBase(BaseModel):
    source_path: str
    content_hash: str
    proposed_binding: Optional[str] = None
    conflict: Optional[str] = None


class ImportCandidateResponse(ImportCandidateBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    import_run_id: str
    decision: str


class ImportRunBase(BaseModel):
    root_id: str


class ImportRunResponse(ImportRunBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    status: str
    candidates_count: int
    conflicts_count: int
    created_at: datetime
    finished_at: Optional[datetime]


class EventResponse(BaseModel):
    id: str
    job_id: str
    timestamp: datetime
    message: str
    structured: str


class ErrorResponse(BaseModel):
    error: str
    request_id: str | None = None
    code: str | None = None
    details: str | None = None
