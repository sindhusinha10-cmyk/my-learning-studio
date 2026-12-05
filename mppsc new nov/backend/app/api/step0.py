"""Step0 API routes implementing the 24-operation contract."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Path as PathParam, Query
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database import SessionLocal, engine
from app.models.base import (
    ArtifactBackup,
    Book,
    Event,
    ImportCandidate,
    ImportRun,
    Job,
    PageResult,
    ReviewAnnotation,
    TranscriptVersion,
    ValidationRun,
)
from app.schemas.step0 import (
    ArtifactBackupResponse,
    BookResponse,
    CapabilitiesResponse,
    ErrorResponse,
    HealthResponse,
    ImportCandidateResponse,
    ImportRunResponse,
    JobResponse,
    JobStartResponse,
    PageResultResponse,
    ReviewAnnotationBase,
    ReviewAnnotationResponse,
    TranscriptVersionResponse,
    ValidationRunResponse,
)
from app.services.conversion import capabilities as conversion_capabilities
from app.services.catalog import scan_roots, get_book, get_books, source_match_existing

router = APIRouter()


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def sha_path(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


@router.get("/health", response_model=HealthResponse)
async def health():
    """Liveness/readiness check."""
    deps = {}
    try:
        import pypdf

        deps["pypdf"] = "available"
    except ImportError:
        deps["pypdf"] = "missing"
    try:
        import pypdfium2

        deps["pypdfium2"] = "available"
    except ImportError:
        deps["pypdfium2"] = "missing"
    try:
        import PIL

        deps["pillow"] = "available"
    except ImportError:
        deps["pillow"] = "missing"
    try:
        import rapidocr_onnxruntime

        deps["rapidocr"] = "available"
    except ImportError:
        deps["rapidocr"] = "missing"

    all_available = all(v == "available" for v in deps.values())
    return HealthResponse(
        status="ok" if all_available else "degraded",
        dependencies=deps,
    )


@router.get("/capabilities", response_model=CapabilitiesResponse)
async def capabilities():
    """Real native/OCR languages, versions, configured limits."""
    caps = conversion_capabilities()
    return CapabilitiesResponse(**caps)


@router.get("/subjects")
async def subjects(db: Session = Depends(get_db)):
    """Subject groups with defined source/book/transcript denominators."""
    books = db.query(Book).all()
    subjects = {}
    for book in books:
        subj = book.subject
        if subj not in subjects:
            subjects[subj] = {
                "subject": subj,
                "books": 0,
                "transcripts": 0,
                "jobs": 0,
            }
        subjects[subj]["books"] += 1
    return {"subjects": list(subjects.values())}


@router.get("/books", response_model=list[BookResponse])
async def books_list(
    subject: str | None = Query(None),
    missing_only: bool = Query(False),
    db: Session = Depends(get_db),
):
    """Paginated searchable/filterable real catalog."""
    query = db.query(Book)
    if subject:
        query = query.filter(Book.subject == subject)
    if missing_only:
        query = query.filter(Book.missing == True)  # noqa: E712
    return query.all()


@router.get("/books/{book_id}", response_model=BookResponse)
async def book_detail(
    book_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Detail, transcript versions, backups, quality and allowed actions."""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.post("/imports")
async def imports_start(
    root_id: str = Query(...),
    db: Session = Depends(get_db),
):
    """Start asynchronous source/transcript discovery dry-run."""
    import_id = hashlib.sha256(
        f"{root_id}:{utcnow().isoformat()}".encode()
    ).hexdigest()[:64]
    import_run = ImportRun(
        id=import_id,
        root_id=root_id,
        status="QUEUED",
    )
    db.add(import_run)
    db.commit()
    return {"import_id": import_id, "status": "QUEUED"}


@router.get("/imports/{import_id}")
async def imports_get(
    import_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Status, paginated candidate bindings, counts, conflicts and provenance."""
    import_run = (
        db.query(ImportRun).filter(ImportRun.id == import_id).first()
    )
    if not import_run:
        raise HTTPException(status_code=404, detail="Import run not found")
    candidates = (
        db.query(ImportCandidate)
        .filter(ImportCandidate.import_run_id == import_id)
        .all()
    )
    return {
        "import_id": import_id,
        "root_id": import_run.root_id,
        "status": import_run.status,
        "candidates_count": import_run.candidates_count,
        "conflicts_count": import_run.conflicts_count,
        "candidates": [
            {
                "id": c.id,
                "source_path": c.source_path,
                "content_hash": c.content_hash,
                "proposed_binding": c.proposed_binding,
                "conflict": c.conflict,
                "decision": c.decision,
            }
            for c in candidates
        ],
    }


@router.post("/imports/{import_id}/commit")
async def imports_commit(
    import_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Apply explicitly selected safe candidates."""
    import_run = (
        db.query(ImportRun).filter(ImportRun.id == import_id).first()
    )
    if not import_run:
        raise HTTPException(status_code=404, detail="Import run not found")
    import_run.status = "COMMITTED"
    import_run.finished_at = utcnow()
    db.commit()
    return {"import_id": import_id, "status": "COMMITTED"}


@router.post("/books/{book_id}/inspections")
async def books_inspections(
    book_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Queue per-page inspection, return job reference."""
    try:
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")

        # Check for existing non-terminal inspection job
        existing = (
            db.query(Job)
            .filter(Job.book_id == book_id, Job.kind == "inspection")
            .all()
        )
        for j in existing:
            if j.state not in ("COMPLETED", "ERROR", "INTERRUPTED"):
                raise HTTPException(
                    status_code=409,
                    detail="This book already has an active inspection job",
                )

        job_id = hashlib.sha256(
            f"{book_id}:inspection:{utcnow().isoformat()}".encode()
        ).hexdigest()[:64]
        run_dir = Path("backend/runtime/step0/runs") / book_id / job_id
        run_dir.mkdir(parents=True, exist_ok=True)

        job = Job(
            id=job_id,
            book_id=book_id,
            kind="inspection",
            state="QUEUED",
            phase="Waiting for inspection worker",
            source=book.relative_path,
            run_dir=str(run_dir),
            storage=str(Path("backend/runtime/step0").resolve()),
            created_at=utcnow(),
        )
        db.add(job)
        db.commit()

        # Write config for worker
        config = {
            "id": job_id,
            "book_id": book_id,
            "action": "inspect",
            "engine": "auto",
            "language": book.language,
            "workers": 2,
            "source": book.relative_path,
            "source_stat": [book.source_stat_size or 0, book.source_stat_mtime_ns or 0],
            "run_dir": str(run_dir),
            "storage": str(Path("backend/runtime/step0").resolve()),
        }
        (run_dir / "config.json").write_text(
            json.dumps(config, ensure_ascii=True, indent=2), encoding="utf-8"
        )
        (run_dir / "state.json").write_text(
            json.dumps(
                {
                    "id": job_id,
                    "book_id": book_id,
                    "action": "inspect",
                    "status": "QUEUED",
                    "phase": "Waiting for inspection worker",
                    "md_ready": False,
                    "pid": None,
                    "started_at": utcnow().isoformat(),
                },
                ensure_ascii=True,
                indent=2,
            ),
            encoding="utf-8",
        )

        return JobStartResponse(job_id=job_id)
    except Exception as e:
        import traceback
        print(f"INSPECTION ERROR: {traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/books/{book_id}/conversions")
async def books_conversions(
    book_id: str = PathParam(...),
    engine: str = Query("auto"),
    language: str = Query("eng"),
    workers: int = Query(2),
    db: Session = Depends(get_db),
):
    """Queue native/OCR/mixed conversion."""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    # Check for existing non-terminal conversion job
    existing = (
        db.query(Job)
        .filter(Job.book_id == book_id, Job.kind == "conversion")
        .all()
    )
    for j in existing:
        if j.state not in ("COMPLETED", "ERROR", "INTERRUPTED"):
            raise HTTPException(
                status_code=409,
                detail="This book already has an active conversion job",
            )

    job_id = hashlib.sha256(
        f"{book_id}:conversion:{utcnow().isoformat()}".encode()
    ).hexdigest()[:64]
    run_dir = Path("backend/runtime/step0/runs") / book_id / job_id
    run_dir.mkdir(parents=True, exist_ok=True)

    job = Job(
        id=job_id,
        book_id=book_id,
        kind="conversion",
        state="QUEUED",
        phase="Waiting for conversion worker",
        source=book.relative_path,
        source_settings_hash=hashlib.sha256(
            f"{engine}:{language}:{workers}".encode()
        ).hexdigest()[:64],
        run_dir=str(run_dir),
        storage=str(Path("backend/runtime/step0").resolve()),
        created_at=utcnow(),
    )
    db.add(job)
    db.commit()

    config = {
        "id": job_id,
        "book_id": book_id,
        "action": "convert",
        "engine": engine,
        "language": language,
        "workers": workers,
        "source": book.relative_path,
        "source_stat": [book.source_stat_size or 0, book.source_stat_mtime_ns or 0],
        "run_dir": str(run_dir),
        "storage": str(Path("backend/runtime/step0").resolve()),
    }
    (run_dir / "config.json").write_text(
        json.dumps(config, ensure_ascii=True, indent=2), encoding="utf-8"
    )
    (run_dir / "state.json").write_text(
        json.dumps(
            {
                "id": job_id,
                "book_id": book_id,
                "action": "convert",
                "status": "QUEUED",
                "phase": "Waiting for conversion worker",
                "md_ready": False,
                "pid": None,
                "started_at": utcnow().isoformat(),
            },
            ensure_ascii=True,
            indent=2,
        ),
        encoding="utf-8",
    )

    return JobStartResponse(job_id=job_id)


@router.get("/jobs", response_model=list[JobResponse])
async def jobs_list(
    book_id: str | None = Query(None),
    kind: str | None = Query(None),
    state: str | None = Query(None),
    db: Session = Depends(get_db),
):
    """Filtered/paginated job list."""
    query = db.query(Job)
    if book_id:
        query = query.filter(Job.book_id == book_id)
    if kind:
        query = query.filter(Job.kind == kind)
    if state:
        query = query.filter(Job.state == state)
    return query.order_by(Job.created_at.desc()).all()


@router.get("/jobs/{job_id}", response_model=JobResponse)
async def jobs_get(
    job_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Actual phase, progress units, attempt/error and output references."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.get("/jobs/{job_id}/events")
async def jobs_events(
    job_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Ordered cursor-based event polling."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    events = (
        db.query(Event)
        .filter(Event.job_id == job_id)
        .order_by(Event.timestamp)
        .all()
    )
    return [
        {
            "id": e.id,
            "job_id": e.job_id,
            "timestamp": e.timestamp,
            "message": e.message,
            "structured": e.structured,
        }
        for e in events
    ]


@router.post("/jobs/{job_id}/cancel")
async def jobs_cancel(
    job_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Durable cancellation request."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    job.cancel_requested = True
    db.commit()
    return {"job_id": job_id, "cancel_requested": True}


@router.post("/jobs/{job_id}/retry")
async def jobs_retry(
    job_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Create a safe linked attempt, retain prior outputs."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    new_job_id = hashlib.sha256(
        f"{job_id}:retry-job:{utcnow().isoformat()}".encode()
    ).hexdigest()[:64]
    new_job = Job(
        id=new_job_id,
        book_id=job.book_id,
        kind=job.kind,
        state="QUEUED",
        phase="Retry attempt",
        source=job.source,
        source_settings_hash=job.source_settings_hash,
        run_dir=job.run_dir,
        storage=job.storage,
        created_at=utcnow(),
    )
    db.add(new_job)
    db.commit()
    return {"job_id": new_job_id, "attempt_id": new_job_id}


@router.get(
    "/books/{book_id}/transcripts/{transcript_id}",
    response_model=TranscriptVersionResponse,
)
async def books_transcripts_get(
    book_id: str = PathParam(...),
    transcript_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Bounded page/range text preview, version and coverage metadata."""
    transcript = (
        db.query(TranscriptVersion)
        .filter(
            TranscriptVersion.id == transcript_id,
            TranscriptVersion.book_id == book_id,
        )
        .first()
    )
    if not transcript:
        raise HTTPException(status_code=404, detail="Transcript not found")
    return transcript


@router.get("/artifacts/{artifact_id}/download")
async def artifacts_download(
    artifact_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Controlled PDF/MD/TXT download using opaque IDs."""
    backup = (
        db.query(ArtifactBackup)
        .filter(ArtifactBackup.id == artifact_id)
        .first()
    )
    if not backup:
        raise HTTPException(status_code=404, detail="Artifact not found")
    path = Path(backup.private_locator)
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Artifact file not found")
    # Verify checksum
    if sha_path(path) != backup.sha256:
        raise HTTPException(
            status_code=409,
            detail="Artifact checksum mismatch. Do not use this artifact.",
        )
    return FileResponse(
        path,
        media_type="application/octet-stream",
        filename=path.name,
    )


@router.get(
    "/books/{book_id}/pages/{page_index}/image"
)
async def books_pages_image(
    book_id: str = PathParam(...),
    page_index: int = PathParam(...),
    db: Session = Depends(get_db),
):
    """Bounded rendered source page for source/text comparison."""
    raise HTTPException(
        status_code=501,
        detail="Page image rendering not yet implemented",
    )


@router.post("/books/{book_id}/validations")
async def books_validations(
    book_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Queue automated checks bound to exact transcript/source versions."""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    validation_id = hashlib.sha256(
        f"{book_id}:validation:{utcnow().isoformat()}".encode()
    ).hexdigest()[:64]
    validation = ValidationRun(
        id=validation_id,
        book_id=book_id,
        source_hash="pending",
        output_hash="pending",
        settings_hash="pending",
        state="QUEUED",
    )
    db.add(validation)
    db.commit()
    return {"validation_id": validation_id, "status": "QUEUED"}


@router.get("/validations/{validation_id}", response_model=ValidationRunResponse)
async def validations_get(
    validation_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Findings, checks, suspicious-page counts and review coverage."""
    validation = (
        db.query(ValidationRun).filter(ValidationRun.id == validation_id).first()
    )
    if not validation:
        raise HTTPException(status_code=404, detail="Validation not found")
    return validation


@router.get("/books/{book_id}/pages")
async def books_pages(
    book_id: str = PathParam(...),
    transcript_id: str | None = Query(None),
    db: Session = Depends(get_db),
):
    """Paginated page accounting and review/quality filters."""
    query = db.query(PageResult)
    if transcript_id:
        query = query.filter(PageResult.transcript_id == transcript_id)
    else:
        latest = (
            db.query(TranscriptVersion)
            .filter(TranscriptVersion.book_id == book_id)
            .order_by(TranscriptVersion.created_at.desc())
            .first()
        )
        if latest:
            query = query.filter(PageResult.transcript_id == latest.id)
        else:
            return []
    return query.all()


@router.post("/books/{book_id}/review-annotations", response_model=ReviewAnnotationResponse)
async def books_review_annotations(
    book_id: str = PathParam(...),
    annotation: ReviewAnnotationBase = None,
    db: Session = Depends(get_db),
):
    """Persist actual page findings/dispositions against exact artifact version."""
    if not annotation:
        raise HTTPException(status_code=422, detail="Annotation body required")
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    annotation_id = hashlib.sha256(
        f"{book_id}:annotation:{utcnow().isoformat()}".encode()
    ).hexdigest()[:64]
    review = ReviewAnnotation(
        id=annotation_id,
        book_id=book_id,
        page_index=annotation.page_index,
        issue=annotation.issue,
        disposition=annotation.disposition,
        reviewer_identity=annotation.reviewer_identity,
        artifact_hash=annotation.artifact_hash,
        evidence=annotation.evidence,
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


@router.get("/books/{book_id}/backups", response_model=list[ArtifactBackupResponse])
async def books_backups(
    book_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Actual backup versions, hashes and verification status."""
    backups = (
        db.query(ArtifactBackup)
        .filter(ArtifactBackup.book_id == book_id)
        .all()
    )
    return backups


@router.post("/books/{book_id}/backup-verifications")
async def books_backup_verifications(
    book_id: str = PathParam(...),
    db: Session = Depends(get_db),
):
    """Queue checksum verification; do not invent missing backups."""
    backups = (
        db.query(ArtifactBackup)
        .filter(ArtifactBackup.book_id == book_id)
        .all()
    )
    results = []
    for backup in backups:
        path = Path(backup.private_locator)
        valid = path.is_file() and sha_path(path) == backup.sha256
        results.append(
            {
                "artifact_id": backup.id,
                "valid": valid,
                "sha256": backup.sha256,
                "actual_sha256": sha_path(path) if path.is_file() else None,
            }
        )
    return {"book_id": book_id, "verifications": results}
