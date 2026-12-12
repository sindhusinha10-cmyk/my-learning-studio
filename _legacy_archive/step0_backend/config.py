"""Runtime settings for the Step0 backend. Paths are configured, never taken from requests."""
from __future__ import annotations

from dataclasses import dataclass, field
import os
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]   # .../mppsc new nov/backend
PROJECT_DIR = BACKEND_DIR.parent                     # .../mppsc new nov
CHECKOUT_DIR = PROJECT_DIR.parent                    # .../mppsc (git checkout root)


@dataclass(frozen=True)
class Root:
    alias: str
    path: Path
    subject: str | None = None  # None: first path segment below the root


def _default_source_roots() -> list[Root]:
    return [
        Root("history-resource", CHECKOUT_DIR / "history" / "resource", "history"),
        Root("economy-resource", CHECKOUT_DIR / "economy" / "resource", "economy"),
        Root("polity-resource", CHECKOUT_DIR / "polity" / "resource", "polity"),
        Root("english-resource", CHECKOUT_DIR / "language" / "english" / "resource", "english"),
        Root("project-sources", PROJECT_DIR / "sources" / "pdfs", None),
    ]


def _default_transcript_roots() -> list[Root]:
    return [
        Root("polity-ocr-work", CHECKOUT_DIR / "polity" / "work" / "01" / "ocr", None),
        Root("polity-responses", CHECKOUT_DIR / "polity" / "prompts" / "responses", None),
    ]


def _parse_roots(value: str) -> list[Root]:
    """STEP0_SOURCE_ROOTS / STEP0_TRANSCRIPT_ROOTS: 'alias=absolute path;alias=path'."""
    roots = []
    for item in value.split(";"):
        item = item.strip()
        if not item:
            continue
        alias, _, raw = item.partition("=")
        roots.append(Root(alias.strip(), Path(raw.strip()).resolve()))
    return roots


@dataclass
class Settings:
    db_path: Path = field(default_factory=lambda: BACKEND_DIR / "runtime" / "step0.sqlite")
    source_roots: list[Root] = field(default_factory=_default_source_roots)
    transcript_roots: list[Root] = field(default_factory=_default_transcript_roots)
    token: str = ""
    max_preview_bytes: int = 65536
    max_page_size: int = 200
    runtime_dir: Path = field(default_factory=lambda: PROJECT_DIR / "runtime" / "step0")

    @classmethod
    def from_env(cls) -> "Settings":
        s = cls()
        if os.environ.get("STEP0_DB"):
            s.db_path = Path(os.environ["STEP0_DB"]).resolve()
        if os.environ.get("STEP0_SOURCE_ROOTS"):
            s.source_roots = _parse_roots(os.environ["STEP0_SOURCE_ROOTS"])
        if os.environ.get("STEP0_TRANSCRIPT_ROOTS"):
            s.transcript_roots = _parse_roots(os.environ["STEP0_TRANSCRIPT_ROOTS"])
        s.token = os.environ.get("STEP0_TOKEN", "")
        if os.environ.get("STEP0_RUNTIME"):
            s.runtime_dir = Path(os.environ["STEP0_RUNTIME"]).resolve()
        return s

    @property
    def database_url(self) -> str:
        return f"sqlite:///{self.db_path.as_posix()}"
