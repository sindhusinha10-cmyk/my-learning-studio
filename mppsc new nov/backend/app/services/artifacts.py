"""Artifact/backup service: private artifact storage and verification."""

import hashlib
import os
import shutil
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.base import ArtifactBackup, Book, Job


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def backup_source(source: Path, storage: Path, source_hash: str) -> dict[str, Any]:
    """Copy source to content-addressed backup with verification."""
    dest = storage / "backups" / source_hash / "original.pdf"
    dest.parent.mkdir(parents=True, exist_ok=True)

    if dest.exists():
        if sha(dest) != source_hash:
            raise RuntimeError(
                "Existing backup checksum mismatch. Original left untouched; "
                "repair storage before retry."
            )
        return {
            "backup_ref": str(dest.relative_to(storage)),
            "backup_sha256": sha(dest),
            "backup_verified": True,
        }

    temp = dest.with_name(uuid.uuid4().hex + ".part")
    try:
        shutil.copyfile(source, temp)
        if sha(temp) != source_hash:
            raise RuntimeError(
                "Source changed during backup or copy failed checksum verification."
            )
        os.replace(temp, dest)
    finally:
        if temp.exists():
            temp.unlink()

    return {
        "backup_ref": str(dest.relative_to(storage)),
        "backup_sha256": sha(dest),
        "backup_verified": True,
    }


def record_artifact_backup(
    db: Session,
    book: Book,
    artifact_type: str,
    private_locator: str,
    file_bytes: int,
    sha256: str,
    verification_evidence: str = "[]",
) -> ArtifactBackup:
    """Record an artifact/backup in the database."""
    backup = ArtifactBackup(
        id=sha(f"{book.id}:{private_locator}:{utcnow().isoformat()}".encode()).hexdigest()[:64],
        book_id=book.id,
        artifact_type=artifact_type,
        private_locator=private_locator,
        bytes=file_bytes,
        sha256=sha256,
        verification_evidence=verification_evidence,
    )
    db.add(backup)
    db.commit()
    db.refresh(backup)
    return backup


def verify_artifact_checksum(
    db: Session, artifact_id: str
) -> bool:
    """Verify an artifact's checksum matches the recorded hash."""
    backup = db.query(ArtifactBackup).filter(ArtifactBackup.id == artifact_id).first()
    if not backup:
        return False
    path = Path(backup.private_locator)
    if not path.is_file():
        return False
    return sha(path) == backup.sha256
