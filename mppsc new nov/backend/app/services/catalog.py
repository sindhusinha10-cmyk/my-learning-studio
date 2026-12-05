"""Catalog service: book inventory and source matching."""

import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.base import Book, TranscriptVersion, PageResult, ArtifactBackup, Job


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def scan_roots(roots: list[str], db: Session) -> dict[str, Any]:
    """Scan configured root folders for PDF books and update catalog."""
    found: dict[str, dict] = {}
    skipped = 0

    for root in roots:
        root_path = Path(root).resolve()
        if not root_path.is_dir():
            continue
        for path in sorted(root_path.rglob("*")):
            if not path.is_file() or path.suffix.lower() != ".pdf":
                continue
            if path.is_symlink():
                skipped += 1
                continue
            real = path.resolve()
            try:
                if not real.is_relative_to(root_path):
                    skipped += 1
                    continue
            except ValueError:
                skipped += 1
                continue
            key = hashlib.sha256(str(real).encode()).hexdigest()[:24]
            if key in found:
                continue
            stat = real.stat()
            old = db.query(Book).filter(Book.id == key).first()
            entry = {
                "id": key,
                "title": real.stem,
                "path": str(real),
                "relative_path": str(real.relative_to(root_path)),
                "root": str(root),
                "bytes": stat.st_size,
                "source_stat": [stat.st_size, stat.st_mtime_ns],
                "language": old.language if old else "eng",
                "missing": False,
            }
            found[key] = entry

    # Mark missing books
    for book in db.query(Book).all():
        if book.id not in found:
            book.missing = True
            book.source_changed = False
        else:
            entry = found[book.id]
            book.title = entry["title"]
            book.relative_path = entry["relative_path"]
            book.root = entry["root"]
            book.bytes = entry["bytes"]
            book.source_stat_size = entry["source_stat"][0]
            book.source_stat_mtime_ns = entry["source_stat"][1]
            book.missing = False

    # Add new books
    for key, entry in found.items():
        if not db.query(Book).filter(Book.id == key).first():
            book = Book(
                id=entry["id"],
                title=entry["title"],
                subject="history",
                relative_path=entry["relative_path"],
                root=entry["root"],
                bytes=entry["bytes"],
                source_stat_size=entry["source_stat"][0],
                source_stat_mtime_ns=entry["source_stat"][1],
                language=entry["language"],
                missing=False,
            )
            db.add(book)

    db.commit()
    return {
        "books_found": sum(1 for b in found.values() if not b["missing"]),
        "missing": sum(1 for b in found.values() if b["missing"]),
        "skipped_symlinks": skipped,
    }


def get_book(db: Session, book_id: str) -> Book | None:
    return db.query(Book).filter(Book.id == book_id).first()


def get_books(db: Session, subject: str | None = None, missing_only: bool = False):
    query = db.query(Book)
    if subject:
        query = query.filter(Book.subject == subject)
    if missing_only:
        query = query.filter(Book.missing == True)  # noqa: E712
    return query.all()


def source_match_existing(db: Session, source_path: str, source_hash: str) -> Book | None:
    """Check if an existing book matches this source by hash or path."""
    real = Path(source_path).resolve()
    key = hashlib.sha256(str(real).encode()).hexdigest()[:24]
    book = db.query(Book).filter(Book.id == key).first()
    if book and book.source_stat_size is not None:
        return book
    # Also check by source hash match in transcripts
    transcript = (
        db.query(TranscriptVersion)
        .filter(TranscriptVersion.source_hash == source_hash)
        .first()
    )
    if transcript:
        return transcript.book
    return None
