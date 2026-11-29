"""Inventory of configured roots: hashing, page counts, UTF-8 checks and path containment.

Scanning never moves, deletes or rewrites source files. Paths are only ever resolved under configured roots.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

from pypdf import PdfReader
from sqlalchemy import select
from sqlalchemy.orm import Session

from .config import Root
from .models import Book, ImportEvent, Transcript, TranscriptVersion, utcnow

TRANSCRIPT_SUFFIXES = {".md": "md", ".txt": "txt"}
CHUNK = 1024 * 1024


class PathRefused(Exception):
    """A requested location escapes its configured root or crosses a symlink."""


def sha256_file(path: Path) -> tuple[str, int]:
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as fh:
        while chunk := fh.read(CHUNK):
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def stable_id(prefix: str, alias: str, relpath: str) -> str:
    digest = hashlib.sha1(f"{alias}|{relpath}".encode("utf-8")).hexdigest()[:16]
    return f"{prefix}_{digest}"


def safe_file(root: Root, relpath: str) -> Path:
    """Resolve a root-relative path, refusing traversal, absolute paths and symlinks anywhere below the root."""
    if not relpath or relpath.startswith(("/", "\\")) or ".." in Path(relpath).parts:
        raise PathRefused("relative path escapes root")
    base = root.path.resolve()
    current = base
    for part in Path(relpath).parts:
        current = current / part
        if os.path.islink(current):
            raise PathRefused("symlink refused")
    resolved = current.resolve()
    try:
        resolved.relative_to(base)
    except ValueError as exc:
        raise PathRefused("path outside root") from exc
    return resolved


def _page_count(path: Path) -> tuple[int | None, str | None]:
    try:
        reader = PdfReader(str(path), strict=False)
        if reader.is_encrypted:
            return None, "ENCRYPTED"
        return len(reader.pages), None
    except Exception as exc:  # broken PDFs are recorded, not fatal
        return None, f"UNREADABLE:{type(exc).__name__}"


def _iter_files(root: Root, suffixes: set[str]):
    base = root.path.resolve()
    if not base.is_dir():
        return
    for dirpath, dirnames, filenames in os.walk(base):
        # Do not descend into symlinked directories.
        dirnames[:] = [d for d in dirnames if not os.path.islink(os.path.join(dirpath, d))]
        for name in filenames:
            full = Path(dirpath) / name
            if os.path.islink(full):
                continue
            if full.suffix.lower() in suffixes:
                yield full


def scan_books(session: Session, roots: list[Root]) -> dict:
    now = utcnow()
    counts = {"seen": 0, "new": 0, "changed": 0, "missing": 0, "unchanged": 0}
    seen_ids: set[str] = set()
    for root in roots:
        if not root.path.is_dir():
            counts.setdefault("roots_unavailable", []).append(root.alias)
            continue
        for full in _iter_files(root, {".pdf"}):
            relpath = full.relative_to(root.path.resolve()).as_posix()
            book_id = stable_id("bk", root.alias, relpath)
            seen_ids.add(book_id)
            counts["seen"] += 1
            digest, size = sha256_file(full)
            subject = root.subject or relpath.split("/")[0]
            row = session.get(Book, book_id)
            if row is None:
                pages, err = _page_count(full)
                session.add(Book(id=book_id, root_alias=root.alias, relpath=relpath, subject=subject,
                                 filename=full.name, sha256=digest, size_bytes=size, page_count=pages,
                                 inspect_error=err, status="PRESENT", first_seen_at=now, last_seen_at=now))
                counts["new"] += 1
            elif row.sha256 != digest or row.size_bytes != size:
                pages, err = _page_count(full)
                row.sha256, row.size_bytes, row.page_count, row.inspect_error = digest, size, pages, err
                row.status, row.last_seen_at = "CHANGED", now
                counts["changed"] += 1
            else:
                row.status, row.last_seen_at = "PRESENT", now
                counts["unchanged"] += 1
    for row in session.scalars(select(Book)):
        if row.id not in seen_ids and row.root_alias in {r.alias for r in roots}:
            if row.status != "MISSING":
                row.status = "MISSING"
                counts["missing"] += 1
    session.flush()
    return counts


def _utf8_ok(path: Path) -> bool:
    try:
        path.read_bytes().decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def scan_transcripts(session: Session, roots: list[Root]) -> dict:
    now = utcnow()
    counts = {"seen": 0, "new": 0, "changed": 0, "missing": 0, "unchanged": 0, "invalid_utf8": 0}
    seen_ids: set[str] = set()
    for root in roots:
        if not root.path.is_dir():
            counts.setdefault("roots_unavailable", []).append(root.alias)
            continue
        for full in _iter_files(root, set(TRANSCRIPT_SUFFIXES)):
            relpath = full.relative_to(root.path.resolve()).as_posix()
            tid = stable_id("tr", root.alias, relpath)
            seen_ids.add(tid)
            counts["seen"] += 1
            digest, size = sha256_file(full)
            valid = _utf8_ok(full)
            if not valid:
                counts["invalid_utf8"] += 1
            row = session.get(Transcript, tid)
            if row is None:
                row = Transcript(id=tid, root_alias=root.alias, relpath=relpath, filename=full.name,
                                 format=TRANSCRIPT_SUFFIXES[full.suffix.lower()], sha256=digest, size_bytes=size,
                                 utf8_valid=valid, state="INVALID_UTF8" if not valid else "EXISTING_UNVERIFIED",
                                 first_seen_at=now, last_seen_at=now)
                session.add(row)
                session.flush()
                session.add(TranscriptVersion(transcript_id=tid, sha256=digest, size_bytes=size, first_seen_at=now))
                counts["new"] += 1
            elif row.sha256 != digest:
                # New content is a new immutable version; the old version record is kept.
                row.sha256, row.size_bytes, row.utf8_valid = digest, size, valid
                row.state = "INVALID_UTF8" if not valid else "CHANGED"
                row.last_seen_at = now
                session.add(TranscriptVersion(transcript_id=tid, sha256=digest, size_bytes=size, first_seen_at=now))
                session.flush()
                counts["changed"] += 1
            else:
                row.last_seen_at = now
                row.state = "INVALID_UTF8" if not valid else ("EXISTING_UNVERIFIED" if row.bound_book_id is None else row.state)
                counts["unchanged"] += 1
    for row in session.scalars(select(Transcript)):
        if row.id not in seen_ids and row.root_alias in {r.alias for r in roots} and row.state != "MISSING":
            row.state = "MISSING"
            counts["missing"] += 1
    session.flush()
    return counts


def record_event(session: Session, kind: str, summary: dict) -> None:
    session.add(ImportEvent(kind=kind, created_at=utcnow(), summary=json.dumps(summary, sort_keys=True)))
