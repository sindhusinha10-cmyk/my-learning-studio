#!/usr/bin/env python3
"""Windows-safe Drive sync planner and manifest generator for Learning Studio.

Enforces strict copyright separation:
  - Raw source PDFs are routed ONLY to GDRIVE_PRIVATE_SOURCES_FOLDER_ID.
  - Generated outputs (books, reports, HTML, PDF proofs) go to GDRIVE_OUTPUTS_FOLDER_ID.
  - Secrets (secrets.env, secrets/gdrive_token.json, .env.keys) are NEVER synced.
  - Replaced/old Drive files route to mppsc/_gemini_backup/can be delete/.

This is a plan/audit tool only. Defaults to --dry-run so no remote upload
happens unless explicitly requested, and even then no upload is implemented.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List

REPO_ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_NAMES = {"secrets.env", ".env.keys", "gdrive_token.json"}
FORBIDDEN_PARTS = {".git", "secrets", "node_modules", "__pycache__", ".cache", "can_be_deleted"}
PRIVATE_SOURCE_EXTS = {".pdf", ".epub"}

# Replaced/old Drive files route here.
BACKUP_DELETE_FOLDER_ID = "mppsc/_gemini_backup/can be delete/"

# Read-only Drive logo/ folder planning (no download, no local write).
DRIVE_LOGO_FOLDER_ID_READONLY = "DRIVE_LOGO_FOLDER_ID (read-only, pending Owner upload)"
LOGO_FILES = ["Sinha-Family-Logo.svg", "sinha_family_logo.svg"]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def is_forbidden(path: Path) -> bool:
    if path.name in FORBIDDEN_NAMES:
        return True
    return any(part in FORBIDDEN_PARTS for part in path.parts)


def is_replacement(path: Path) -> bool:
    """Heuristic: True for files being replaced/deleted (stub)."""
    name = path.name
    if name.endswith((".bak", ".old", ".previous")):
        return True
    parent = path.parent.name.lower()
    return "old" in parent or "previous" in parent


def classify_target(path: Path, private_folder: str, outputs_folder: str) -> str:
    if path.suffix.lower() in PRIVATE_SOURCE_EXTS or "sources" in path.parts:
        return private_folder or "UNCONFIGURED_PRIVATE_SOURCES_FOLDER"
    return outputs_folder or "UNCONFIGURED_OUTPUTS_FOLDER"


def plan_logo_section() -> List[Dict[str, str]]:
    """Planned read-only listing of the Drive logo/ folder.

    Maps the Sinha Family .svg logo to local frontend/public/brand/.
    Read-only: nothing is downloaded and nothing is written locally.
    """
    entries: List[Dict[str, str]] = []
    for filename in LOGO_FILES:
        entries.append({
            "filename": filename,
            "local_target": f"frontend/public/brand/{filename}",
            "target_folder_id": DRIVE_LOGO_FOLDER_ID_READONLY,
            "lane": "logo_readonly",
            "status": "pending_owner_upload",
        })
    return entries


def build_sync_plan(source_dir: Path, private_folder: str, outputs_folder: str) -> List[Dict[str, str]]:
    plan: List[Dict[str, str]] = []
    if not source_dir.exists():
        return plan
    for path in sorted(source_dir.rglob("*")):
        if not path.is_file() or is_forbidden(path):
            continue
        rel = path.relative_to(REPO_ROOT).as_posix() if path.is_relative_to(REPO_ROOT) else path.as_posix()
        if is_replacement(path):
            plan.append({
                "relative_path": rel,
                "sha256": sha256_file(path),
                "size_bytes": str(path.stat().st_size),
                "target_folder_id": BACKUP_DELETE_FOLDER_ID,
                "lane": "backup_delete",
            })
            continue
        plan.append({
            "relative_path": rel,
            "sha256": sha256_file(path),
            "size_bytes": str(path.stat().st_size),
            "target_folder_id": classify_target(path, private_folder, outputs_folder),
            "lane": "private_sources" if path.suffix.lower() in PRIVATE_SOURCE_EXTS else "outputs",
        })
    return plan


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Learning Studio Drive sync planner")
    parser.add_argument("--dir", default=str(REPO_ROOT / "work" / "reports"), help="Directory to plan/sync")
    parser.add_argument("--dry-run", action="store_true", default=True, help="Plan only (default: true)")
    parser.add_argument("--logo", action="store_true", default=False, help="Include planned read-only logo/ section")
    parser.add_argument("--out", default="", help="Optional JSON manifest output path")
    args = parser.parse_args(argv)

    if not args.dry_run:
        print("[drive_sync] WARNING: no remote upload is implemented in this planner; it is a plan/audit tool only. Producing plan only, no remote upload.")

    sys.path.insert(0, str(REPO_ROOT / "paper new nov"))
    try:
        from step0.config import GDRIVE_OUTPUTS_FOLDER_ID, GDRIVE_PRIVATE_SOURCES_FOLDER_ID
    except Exception:
        GDRIVE_PRIVATE_SOURCES_FOLDER_ID = ""
        GDRIVE_OUTPUTS_FOLDER_ID = ""

    plan = build_sync_plan(Path(args.dir), GDRIVE_PRIVATE_SOURCES_FOLDER_ID, GDRIVE_OUTPUTS_FOLDER_ID)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dry_run": bool(args.dry_run),
        "source_dir": str(Path(args.dir)),
        "file_count": len(plan),
        "files": plan,
    }
    if args.logo:
        payload["logo"] = plan_logo_section()
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[drive_sync] dry_run={payload['dry_run']} files={len(plan)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
