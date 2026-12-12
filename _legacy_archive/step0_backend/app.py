"""Step0 FastAPI application. Milestone 1: catalog, existing-transcript registration, preview and download.

Operations not yet implemented return HTTP 501 NOT_IMPLEMENTED; they never return fake success.
"""
from __future__ import annotations

import base64
import hmac
import io
import json
import re
import sys
from pathlib import Path
from typing import Iterator

from alembic import command
from alembic.config import Config
from fastapi import Depends, FastAPI, Header, HTTPException, Query, Request
from pydantic import BaseModel, Field
from fastapi.responses import FileResponse, JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import Session, sessionmaker
from starlette.exceptions import HTTPException as StarletteHTTPException

from . import __version__
from .config import BACKEND_DIR, PROJECT_DIR, Settings
from .inventory import PathRefused, record_event, safe_file, scan_books, scan_transcripts, sha256_file
from .models import Book, ImportEvent, Transcript, TranscriptVersion

STEP0_DIR = PROJECT_DIR / "step0"
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from intake_assist import extract_sample_bytes, suggest_subject  # noqa: E402
from notes_ingest import ingest_text, save_stream  # noqa: E402
from subject_pipeline import REPORT_KINDS, STEPS, SubjectPipeline, pipeline_status  # noqa: E402

PREFIX = "/api/v1/step0"
MILESTONE = 1

# Planned operations outside Milestone 1: registered so clients get a clear 501, not a 404 or fake success.
PLANNED = [
    ("POST", "/books/{book_id}/inspect", "M2"),
    ("POST", "/books/{book_id}/conversions", "M2"),
    ("GET", "/jobs", "M2"),
    ("GET", "/jobs/{job_id}", "M2"),
    ("GET", "/jobs/{job_id}/events", "M2"),
    ("POST", "/jobs/{job_id}/cancel", "M3"),
    ("POST", "/jobs/{job_id}/retry", "M3"),
    ("GET", "/transcripts/{transcript_id}/pages", "M3"),
    ("POST", "/transcripts/{transcript_id}/validate", "M3"),
    ("GET", "/validations/{validation_id}", "M3"),
    ("GET", "/transcripts/{transcript_id}/review", "M3"),
    ("POST", "/transcripts/{transcript_id}/reviews", "M3"),
    ("POST", "/backups", "M3"),
    ("GET", "/backups", "M3"),
]


class ApiError(Exception):
    def __init__(self, status: int, code: str, message: str):
        self.status, self.code, self.message = status, code, message


class SubjectCreate(BaseModel):
    subject_id: str | None = None
    id: str | None = None
    label: str
    description: str = ""


class ReportCreate(BaseModel):
    subject_id: str
    step: str
    kind: str
    status: str | None = None
    report: dict = Field(default_factory=dict)


class SuggestRequest(BaseModel):
    text: str = ""
    title: str = ""
    filename: str = ""
    pdf_base64: str | None = None


class AssignRequest(BaseModel):
    subject_id: str
    book_id: str | None = None
    text: str = ""
    title: str = ""
    filename: str = ""
    pdf_base64: str | None = None
    label: str = ""
    description: str = ""


def _norm_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", Path(name).stem.lower())


def _json_list(text: str | None) -> list:
    return json.loads(text) if text else []


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings.from_env()
    if not settings.token:
        raise RuntimeError("STEP0_TOKEN is required; the API refuses to run without authentication")

    settings.db_path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})

    @event.listens_for(engine, "connect")
    def _pragmas(dbapi_conn, _):
        cur = dbapi_conn.cursor()
        cur.execute("PRAGMA foreign_keys=ON")
        cur.execute("PRAGMA busy_timeout=5000")
        cur.close()

    cfg = Config(str(BACKEND_DIR / "alembic.ini"))
    cfg.set_main_option("script_location", str(BACKEND_DIR / "migrations"))
    cfg.set_main_option("sqlalchemy.url", settings.database_url)
    command.upgrade(cfg, "head")
    SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

    app = FastAPI(title="Step0 book conversion API", version=__version__, docs_url=f"{PREFIX}/docs",
                  openapi_url=f"{PREFIX}/openapi.json")
    app.state.settings = settings

    def get_session() -> Iterator[Session]:
        with SessionLocal() as session:
            yield session

    def require_token(authorization: str | None = Header(default=None)) -> None:
        expected = f"Bearer {settings.token}"
        if not authorization or not hmac.compare_digest(authorization, expected):
            raise ApiError(401, "UNAUTHORIZED", "Missing or invalid bearer token")

    # ---- error envelope -------------------------------------------------
    @app.exception_handler(ApiError)
    async def _api_error(_: Request, exc: ApiError):
        return JSONResponse(status_code=exc.status, content={"error": {"code": exc.code, "message": exc.message}})

    @app.exception_handler(StarletteHTTPException)
    async def _http_error(_: Request, exc: StarletteHTTPException):
        code = {404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED"}.get(exc.status_code, "HTTP_ERROR")
        return JSONResponse(status_code=exc.status_code, content={"error": {"code": code, "message": str(exc.detail)}})

    @app.exception_handler(RequestValidationError)
    async def _validation(_: Request, exc: RequestValidationError):
        return JSONResponse(status_code=422, content={"error": {"code": "VALIDATION_ERROR",
                                                               "message": "Invalid request parameters",
                                                               "details": exc.errors()[:5]}})

    api = f"{PREFIX}"

    def _pipe() -> SubjectPipeline:
        return SubjectPipeline(settings.runtime_dir)

    def _catalog_books(session: Session) -> list[dict]:
        rows = session.scalars(select(Book)).all()
        bound = {
            t.bound_book_id: t for t in session.scalars(
                select(Transcript).where(Transcript.bound_book_id.is_not(None))
            ).all()
            if t.utf8_valid and t.state != "MISSING"
        }
        items = []
        for b in rows:
            item = {
                "id": b.id,
                "title": Path(b.filename).stem.replace("_", " "),
                "subject_id": b.subject,
                "relative_path": str(b.subject) + "/" + str(b.relpath),
                "latest": {"status": b.status},
            }
            transcript = bound.get(b.id)
            if transcript is not None:
                item["md"] = {"id": transcript.id}
            items.append(item)
        return items

    def _status(session: Session, subject_id: str | None = None) -> dict:
        return pipeline_status(settings.runtime_dir, _catalog_books(session), subject_id or None)

    # ---- health and capabilities ---------------------------------------
    @app.get(f"{api}/health", tags=["health"])
    def health(session: Session = Depends(get_session)):
        session.execute(select(1))
        return {"status": "ok", "version": __version__, "milestone": MILESTONE}

    @app.get(f"{api}/capabilities", tags=["health"], dependencies=[Depends(require_token)])
    def capabilities():
        return {
            "milestone": MILESTONE,
            "implemented": [f"{m} {p}" for m, p in
                            [("GET", "/health"), ("GET", "/capabilities"), ("GET", "/subjects"),
                             ("GET", "/books"), ("GET", "/books/{book_id}"), ("GET", "/books/{book_id}/transcripts"),
                             ("GET", "/transcripts"), ("GET", "/transcripts/{transcript_id}"),
                             ("GET", "/transcripts/{transcript_id}/preview"),
                             ("GET", "/transcripts/{transcript_id}/download"),
                             ("POST", "/imports/scan"), ("GET", "/imports/events"),
                             ("POST", "/subjects"), ("GET", "/pipeline/status"), ("GET", "/pipeline/subject-status"),
                             ("GET", "/pipeline/gates"), ("GET", "/pipeline/reports"),
                             ("POST", "/pipeline/reports"), ("POST", "/intake/suggest-subject"),
                             ("POST", "/intake/assign")]],
            "planned": [{"method": m, "path": p, "milestone": ms} for m, p, ms in PLANNED],
            "conversion": {"native_extraction": "not in milestone 1", "ocr": "not in milestone 1",
                           "hindi_ocr": "unavailable: no qualified engine verified"},
            "transcript_states": ["EXISTING_UNVERIFIED", "CHANGED", "MISSING", "INVALID_UTF8"],
            "authentication": "Bearer token (STEP0_TOKEN); required for every route except /health",
        }

    # ---- books -----------------------------------------------------------
    def _book_out(b: Book, candidates: list[Transcript]) -> dict:
        return {"id": b.id, "subject": b.subject, "filename": b.filename, "root": b.root_alias,
                "relpath": b.relpath, "sha256": b.sha256, "size_bytes": b.size_bytes,
                "page_count": b.page_count, "inspect_error": b.inspect_error, "status": b.status,
                "transcript": {"bound": None, "candidate_count": len(candidates),
                               "bound_state": "NO_BOUND_TRANSCRIPT"},
                "last_seen_at": b.last_seen_at}

    @app.get(f"{api}/subjects", dependencies=[Depends(require_token)])
    def subjects(session: Session = Depends(get_session)):
        rows = session.scalars(select(Book)).all()
        counts: dict[str, int] = {}
        for b in rows:
            counts[b.subject] = counts.get(b.subject, 0) + 1
        status = _status(session)
        items = []
        for raw, count in sorted(counts.items()):
            resolved = _pipe().registry.resolve(raw)
            sid = resolved["subject_id"] if resolved else raw
            items.append({"subject": raw, "subject_id": sid, "label": resolved["label"] if resolved else raw,
                          "book_count": count, "pipeline": status["subjects"].get(sid)})
        return {"items": items, "subjects": status["subjects"], "subject_order": status["subject_order"],
                "selected_subject_id": status.get("selected_subject_id")}

    @app.post(f"{api}/subjects", status_code=201, dependencies=[Depends(require_token)])
    def create_subject(req: SubjectCreate):
        pipe = _pipe()
        try:
            created = pipe.registry.create(req.subject_id or req.id or req.label, req.label, req.description)
        except ValueError as error:
            code = "SUBJECT_EXISTS" if "already exists" in str(error) else "INVALID_SUBJECT"
            raise ApiError(409 if code == "SUBJECT_EXISTS" else 400, code, str(error))
        return {"subject": created, "subjects": pipe.registry.all()}

    @app.get(f"{api}/pipeline/status", dependencies=[Depends(require_token)])
    @app.get(f"{api}/pipeline/subject-status", dependencies=[Depends(require_token)])
    def pipeline_state(subject_id: str | None = None, session: Session = Depends(get_session)):
        try:
            status = _status(session, subject_id)
        except ValueError as error:
            raise ApiError(404, "SUBJECT_NOT_FOUND", str(error))
        if subject_id and not status.get("selected_subject_id"):
            raise ApiError(404, "SUBJECT_NOT_FOUND", "Unknown subject")
        return status

    @app.get(f"{api}/pipeline/gates", dependencies=[Depends(require_token)])
    def pipeline_gates(subject_id: str | None = None):
        pipe = _pipe()
        if subject_id:
            resolved = pipe.registry.resolve(subject_id)
            if not resolved:
                raise ApiError(404, "SUBJECT_NOT_FOUND", "Unknown subject")
            gate = pipe.ledger.subject_gate(resolved["subject_id"])
            gate["subject_label"] = resolved["label"]
            return gate
        gates = []
        for item in pipe.registry.all():
            gate = pipe.ledger.subject_gate(item["subject_id"])
            gate["subject_label"] = item["label"]
            gates.append(gate)
        return {"items": gates, "count": len(gates)}

    @app.get(f"{api}/pipeline/reports", dependencies=[Depends(require_token)])
    def pipeline_reports(subject_id: str | None = None, step: str | None = None, kind: str | None = None):
        if step and step not in STEPS:
            raise ApiError(400, "INVALID_STEP", "step must be step0 through step5")
        if kind and kind not in REPORT_KINDS:
            raise ApiError(400, "INVALID_KIND", "kind must be implementation, testing, or validation")
        pipe = _pipe()
        if subject_id:
            resolved = pipe.registry.resolve(subject_id)
            if not resolved:
                raise ApiError(404, "SUBJECT_NOT_FOUND", "Unknown subject")
            subject_ids = [resolved["subject_id"]]
        else:
            subject_ids = [item["subject_id"] for item in pipe.registry.all()]
        reports = []
        for sid in subject_ids:
            for st in ([step] if step else STEPS):
                for rk in ([kind] if kind else REPORT_KINDS):
                    item = pipe.ledger.read(sid, st, rk)
                    item.update({"subject_id": sid, "step": st})
                    reports.append(item)
        return {"items": reports, "reports": reports, "count": len(reports)}

    @app.post(f"{api}/pipeline/reports", status_code=201, dependencies=[Depends(require_token)])
    def record_report(req: ReportCreate):
        pipe = _pipe()
        resolved = pipe.registry.resolve(req.subject_id)
        if not resolved:
            raise ApiError(404, "SUBJECT_NOT_FOUND", "Unknown subject")
        try:
            recorded = pipe.ledger.record(resolved["subject_id"], req.step, req.kind, req.report, status=req.status)
        except ValueError as error:
            raise ApiError(400, "INVALID_REPORT", str(error))
        return {"report": recorded, "gate": pipe.ledger.subject_gate(resolved["subject_id"])}

    @app.post(f"{api}/intake/suggest-subject", dependencies=[Depends(require_token)])
    def suggest_intake(req: SuggestRequest):
        text = req.text
        title = req.title
        if req.pdf_base64:
            try:
                payload = base64.b64decode(req.pdf_base64, validate=True)
            except Exception:
                raise ApiError(400, "INVALID_BASE64", "pdf_base64 is not valid base64")
            sample = extract_sample_bytes(payload, req.filename or "upload.pdf")
            text = sample.get("text") or ""
            title = title or Path(req.filename or "upload.pdf").stem
            if not sample.get("ok") and not text.strip():
                raise ApiError(400, "UNREADABLE_PDF", sample.get("reason") or "Could not read PDF")
        if not text.strip() and not title.strip():
            raise ApiError(400, "INPUT_REQUIRED", "text, title, or pdf_base64 is required")
        return suggest_subject(text, title, _pipe().registry)

    @app.post(f"{api}/intake/assign", dependencies=[Depends(require_token)])
    def assign_intake(req: AssignRequest, session: Session = Depends(get_session)):
        pipe = _pipe()
        resolved = pipe.registry.resolve(req.subject_id)
        if resolved is None and req.label.strip():
            try:
                resolved = pipe.registry.create(req.subject_id or req.label.strip(), req.label.strip(), req.description.strip())
            except ValueError as error:
                raise ApiError(400, "INVALID_SUBJECT", str(error))
        if resolved is None:
            raise ApiError(404, "SUBJECT_NOT_FOUND", "Unknown subject and no label supplied")
        sid = resolved["subject_id"]
        if req.book_id:
            book = session.get(Book, req.book_id)
            if book is None:
                raise ApiError(404, "BOOK_NOT_FOUND", "No such book")
            book.subject = sid
            session.commit()
            return {"subject": resolved, "book_id": book.id, "kind": "catalog_binding"}
        if req.pdf_base64:
            try:
                payload = base64.b64decode(req.pdf_base64, validate=True)
            except Exception:
                raise ApiError(400, "INVALID_BASE64", "pdf_base64 is not valid base64")
            result = save_stream(io.BytesIO(payload), req.filename or "upload.pdf", sid, PROJECT_DIR,
                                 max_bytes=104857600, allow_custom_subject=True)
        elif req.text.strip():
            result = ingest_text(req.text, req.title or "note", sid, PROJECT_DIR, allow_custom_subject=True)
        else:
            raise ApiError(400, "INPUT_REQUIRED", "book_id, text, or pdf_base64 is required")
        if not result.get("ok"):
            raise ApiError(400, "INGEST_FAILED", result.get("error") or "Could not store the artifact")
        return {"subject": resolved, "artifact": result}

    @app.get(f"{api}/books", dependencies=[Depends(require_token)])
    def list_books(subject: str | None = None, status: str | None = None,
                   limit: int = Query(50, ge=1, le=settings.max_page_size), after: str | None = None,
                   session: Session = Depends(get_session)):
        q = select(Book).order_by(Book.id)
        if subject:
            q = q.where(Book.subject == subject)
        if status:
            q = q.where(Book.status == status)
        if after:
            q = q.where(Book.id > after)
        rows = session.scalars(q.limit(limit + 1)).all()
        page, more = rows[:limit], len(rows) > limit
        transcripts = session.scalars(select(Transcript)).all()
        by_norm: dict[str, list[Transcript]] = {}
        for t in transcripts:
            by_norm.setdefault(_norm_name(t.filename), []).append(t)
        items = [_book_out(b, by_norm.get(_norm_name(b.filename), [])) for b in page]
        return {"items": items, "next_cursor": page[-1].id if more and page else None}

    @app.get(f"{api}/books/{{book_id}}", dependencies=[Depends(require_token)])
    def get_book(book_id: str, session: Session = Depends(get_session)):
        b = session.get(Book, book_id)
        if b is None:
            raise ApiError(404, "BOOK_NOT_FOUND", "No such book")
        transcripts = session.scalars(select(Transcript)).all()
        cands = [t for t in transcripts if _norm_name(t.filename) == _norm_name(b.filename)]
        return _book_out(b, cands)

    @app.get(f"{api}/books/{{book_id}}/transcripts", dependencies=[Depends(require_token)])
    def book_transcripts(book_id: str, session: Session = Depends(get_session)):
        b = session.get(Book, book_id)
        if b is None:
            raise ApiError(404, "BOOK_NOT_FOUND", "No such book")
        cands = [t for t in session.scalars(select(Transcript)).all()
                 if _norm_name(t.filename) == _norm_name(b.filename)]
        return {"book_id": b.id, "bound": None,
                "candidates": [_transcript_out(t) for t in cands],
                "note": "Candidates match by normalized filename only. They are NOT bound and need explicit "
                        "provenance review (hash, edition, page evidence) before any reuse."}

    # ---- transcripts -----------------------------------------------------
    def _transcript_out(t: Transcript) -> dict:
        return {"id": t.id, "root": t.root_alias, "relpath": t.relpath, "filename": t.filename,
                "format": t.format, "sha256": t.sha256, "size_bytes": t.size_bytes,
                "utf8_valid": t.utf8_valid, "state": t.state, "bound_book_id": t.bound_book_id,
                "last_seen_at": t.last_seen_at}

    @app.get(f"{api}/transcripts", dependencies=[Depends(require_token)])
    def list_transcripts(state: str | None = None, limit: int = Query(50, ge=1, le=settings.max_page_size),
                         after: str | None = None, session: Session = Depends(get_session)):
        q = select(Transcript).order_by(Transcript.id)
        if state:
            q = q.where(Transcript.state == state)
        if after:
            q = q.where(Transcript.id > after)
        rows = session.scalars(q.limit(limit + 1)).all()
        page, more = rows[:limit], len(rows) > limit
        return {"items": [_transcript_out(t) for t in page], "next_cursor": page[-1].id if more and page else None}

    def _get_transcript(session: Session, transcript_id: str) -> Transcript:
        t = session.get(Transcript, transcript_id)
        if t is None:
            raise ApiError(404, "TRANSCRIPT_NOT_FOUND", "No such transcript")
        return t

    def _root(alias: str):
        for r in settings.transcript_roots:
            if r.alias == alias:
                return r
        raise ApiError(404, "ROOT_UNAVAILABLE", "Transcript root is not configured")

    @app.get(f"{api}/transcripts/{{transcript_id}}", dependencies=[Depends(require_token)])
    def get_transcript(transcript_id: str, session: Session = Depends(get_session)):
        t = _get_transcript(session, transcript_id)
        versions = session.scalars(select(TranscriptVersion).where(TranscriptVersion.transcript_id == t.id)
                                   .order_by(TranscriptVersion.id)).all()
        out = _transcript_out(t)
        out["versions"] = [{"sha256": v.sha256, "size_bytes": v.size_bytes, "first_seen_at": v.first_seen_at}
                           for v in versions]
        return out

    @app.get(f"{api}/transcripts/{{transcript_id}}/preview", dependencies=[Depends(require_token)])
    def preview(transcript_id: str, offset: int = Query(0, ge=0),
                limit: int = Query(16384, ge=1, le=settings.max_preview_bytes),
                session: Session = Depends(get_session)):
        t = _get_transcript(session, transcript_id)
        if t.state == "MISSING":
            raise ApiError(409, "FILE_MISSING", "Transcript file is no longer present")
        try:
            path = safe_file(_root(t.root_alias), t.relpath)
        except PathRefused:
            raise ApiError(403, "PATH_REFUSED", "Transcript location is outside its configured root")
        data = path.read_bytes()
        if sha256_file(path)[0] != t.sha256:
            raise ApiError(409, "STALE_CATALOG", "File changed since last scan; run /imports/scan")
        chunk = data[offset:offset + limit]
        end = offset + len(chunk)
        # Never split a UTF-8 sequence at the preview boundary.
        while True:
            try:
                text = chunk.decode("utf-8")
                break
            except UnicodeDecodeError:
                if len(chunk) == 0:
                    text = ""
                    break
                chunk = chunk[:-1]
                end -= 1
        return {"transcript_id": t.id, "sha256": t.sha256, "offset": offset, "next_offset": end,
                "total_bytes": len(data), "eof": end >= len(data), "text": text}

    @app.get(f"{api}/transcripts/{{transcript_id}}/download", dependencies=[Depends(require_token)])
    def download(transcript_id: str, session: Session = Depends(get_session)):
        t = _get_transcript(session, transcript_id)
        if t.state == "MISSING":
            raise ApiError(409, "FILE_MISSING", "Transcript file is no longer present")
        try:
            path = safe_file(_root(t.root_alias), t.relpath)
        except PathRefused:
            raise ApiError(403, "PATH_REFUSED", "Transcript location is outside its configured root")
        if sha256_file(path)[0] != t.sha256:
            raise ApiError(409, "STALE_CATALOG", "File changed since last scan; run /imports/scan")
        media = "text/markdown; charset=utf-8" if t.format == "md" else "text/plain; charset=utf-8"
        return FileResponse(path, media_type=media, filename=f"{t.id}.{t.format}",
                            headers={"X-Content-SHA256": t.sha256, "Cache-Control": "no-store"})

    # ---- imports -------------------------------------------------------
    @app.post(f"{api}/imports/scan", dependencies=[Depends(require_token)])
    def scan(session: Session = Depends(get_session)):
        books = scan_books(session, settings.source_roots)
        transcripts = scan_transcripts(session, settings.transcript_roots)
        summary = {"books": books, "transcripts": transcripts}
        record_event(session, "scan", summary)
        session.commit()
        return {"status": "completed", "summary": summary}

    @app.get(f"{api}/imports/events", dependencies=[Depends(require_token)])
    def events(limit: int = Query(20, ge=1, le=200), session: Session = Depends(get_session)):
        rows = session.scalars(select(ImportEvent).order_by(ImportEvent.id.desc()).limit(limit)).all()
        return {"items": [{"id": e.id, "kind": e.kind, "created_at": e.created_at,
                           "summary": json.loads(e.summary)} for e in rows]}

    # ---- planned, explicitly unimplemented -------------------------------
    def _not_implemented(milestone: str):
        def handler():
            raise ApiError(501, "NOT_IMPLEMENTED", f"Planned for {milestone}; not available in milestone {MILESTONE}")
        return handler

    for method, path, milestone in PLANNED:
        app.add_api_route(f"{api}{path}", _not_implemented(milestone), methods=[method],
                          dependencies=[Depends(require_token)], include_in_schema=True)

    return app
