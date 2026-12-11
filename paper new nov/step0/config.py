"""Unified configuration loader for Learning Studio (port 8089 default).

Reads root secrets.env using Python stdlib only (no external dotenv dependency)
without overriding environment variables that are already set in the process.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Dict

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SECRETS_FILE = REPO_ROOT / "secrets.env"
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8089


def parse_env_file(path: Path) -> Dict[str, str]:
    """Parse KEY=VALUE lines from an env file, skipping comments and encrypted blobs."""
    values: Dict[str, str] = {}
    if not path.is_file():
        return values
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return values
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, val = stripped.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key and not val.startswith("encrypted:"):
            values[key] = val
    return values


def load_secrets_env(path: Path = DEFAULT_SECRETS_FILE) -> Dict[str, str]:
    """Load non-encrypted key-value pairs into os.environ via setdefault."""
    parsed = parse_env_file(path)
    for key, val in parsed.items():
        os.environ.setdefault(key, val)
    return parsed


load_secrets_env()


def get_port(default: int = DEFAULT_PORT) -> int:
    raw = os.environ.get("LEARNING_STUDIO_PORT", "").strip()
    if not raw:
        return default
    try:
        port = int(raw)
        return port if 1 <= port <= 65535 else default
    except ValueError:
        return default


LEARNING_STUDIO_HOST: str = os.environ.get("LEARNING_STUDIO_HOST", DEFAULT_HOST).strip() or DEFAULT_HOST
LEARNING_STUDIO_PORT: int = get_port(DEFAULT_PORT)
DATABASE_URL: str = os.environ.get("DATABASE_URL", "").strip()
GDRIVE_PRIVATE_SOURCES_FOLDER_ID: str = os.environ.get("GDRIVE_PRIVATE_SOURCES_FOLDER_ID", "").strip()
GDRIVE_OUTPUTS_FOLDER_ID: str = os.environ.get("GDRIVE_OUTPUTS_FOLDER_ID", "").strip()
ARCHIVE_DONE_PDFS_DIR: str = os.environ.get("ARCHIVE_DONE_PDFS_DIR", "").strip()
