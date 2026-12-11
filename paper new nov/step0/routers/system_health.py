"""System health, workspace scaffolding, and asset verification helpers.

Self-contained stdlib-only Python module designed for import by `step0/server.py`
and CLI diagnostics without introducing third-party dependencies.
"""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import re
from typing import Any, Dict, List, Set, Tuple, Union


_EXCLUDED_DIR_NAMES: Set[str] = {
    "node_modules",
    ".git",
    "__pycache__",
    "dist",
}

_DRIVE_DUPLICATE_RE = re.compile(r"\s+\(\d+\)(?=\.[^.]+$|$)")
_SUBJECT_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_]{0,63}$")


def _utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 Z format."""
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _iter_files_excluding(
    root: Path,
    excluded_dir_names: Set[str],
    excluded_rel_prefixes: Tuple[Tuple[str, ...], ...] = (),
) -> List[Path]:
    """Walk `root` and return sorted regular files, skipping excluded subtrees."""
    results: List[Path] = []
    if not root.is_dir():
        return results

    for path in root.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue
        try:
            rel_parts = path.relative_to(root).parts
        except ValueError:
            continue
        dir_parts = rel_parts[:-1]
        if any(part in excluded_dir_names for part in dir_parts):
            continue
        skip_prefix = False
        for prefix in excluded_rel_prefixes:
            plen = len(prefix)
            if len(dir_parts) >= plen and dir_parts[:plen] == prefix:
                skip_prefix = True
                break
            # Also skip if the consecutive segment sequence appears nested
            for idx in range(0, len(dir_parts) - plen + 1):
                if dir_parts[idx : idx + plen] == prefix:
                    skip_prefix = True
                    break
            if skip_prefix:
                break
        if skip_prefix:
            continue
        results.append(path)

    results.sort()
    return results


def inspect_frontend_dist_freshness(frontend_dir: Union[Path, str]) -> Dict[str, Any]:
    """Compare newest mtime under `src/` vs `dist/` in a frontend directory.

    Args:
        frontend_dir: Path to the frontend root containing `src/` and `dist/`.

    Returns:
        Dictionary with keys:
        - `fresh` (bool): True when `dist/` exists, is non-empty, and is at
          least as new as every file under `src/`.
        - `src_newest_mtime` (float): Latest modification timestamp under `src/`.
        - `dist_newest_mtime` (float): Latest modification timestamp under `dist/`.
        - `stale_files` (list[str]): POSIX relative paths under `src/` newer
          than `dist_newest_mtime`.
        - `recommendation` (str): Actionable build guidance.
    """
    base = Path(frontend_dir)
    src_dir = base / "src"
    dist_dir = base / "dist"

    src_files = _iter_files_excluding(src_dir, _EXCLUDED_DIR_NAMES)
    dist_files = _iter_files_excluding(dist_dir, {"node_modules", ".git", "__pycache__"})

    src_mtimes: List[Tuple[str, float]] = []
    for path in src_files:
        try:
            mtime = float(path.stat().st_mtime)
        except OSError:
            continue
        rel = path.relative_to(base).as_posix()
        src_mtimes.append((rel, mtime))

    dist_mtimes: List[float] = []
    for path in dist_files:
        try:
            dist_mtimes.append(float(path.stat().st_mtime))
        except OSError:
            continue

    src_newest = max((m for _, m in src_mtimes), default=0.0)
    dist_newest = max(dist_mtimes, default=0.0)

    if not src_mtimes and not dist_mtimes:
        return {
            "fresh": False,
            "src_newest_mtime": 0.0,
            "dist_newest_mtime": 0.0,
            "stale_files": [],
            "recommendation": (
                "Neither src/ nor dist/ contains buildable files; verify frontend_dir path."
            ),
        }

    if not dist_mtimes:
        stale_all = sorted(rel for rel, _ in src_mtimes)
        return {
            "fresh": False,
            "src_newest_mtime": src_newest,
            "dist_newest_mtime": 0.0,
            "stale_files": stale_all,
            "recommendation": (
                "Frontend dist/ is missing or empty; run npm run build in frontend/."
            ),
        }

    stale_files = sorted(rel for rel, mtime in src_mtimes if mtime > dist_newest)
    is_fresh = (dist_newest >= src_newest) and (len(stale_files) == 0)

    if is_fresh:
        recommendation = "Frontend dist/ is up to date with src/."
    else:
        recommendation = (
            f"Frontend dist/ is stale ({len(stale_files)} newer src/ file(s)); "
            "run npm run build in frontend/ to refresh dist/."
        )

    return {
        "fresh": is_fresh,
        "src_newest_mtime": src_newest,
        "dist_newest_mtime": dist_newest,
        "stale_files": stale_files,
        "recommendation": recommendation,
    }


def detect_duplicate_drive_filenames(root_dir: Union[Path, str]) -> Dict[str, Any]:
    """Scan authored directories for Google Drive duplicate conflict suffixes.

    Matches filenames ending with patterns such as ` (1).py`, ` (2).md`, or
    ` (1).json`, while excluding `node_modules`, `.git`, `__pycache__`, `dist`,
    and `runtime/reports`.

    Args:
        root_dir: Root directory to scan recursively.

    Returns:
        Dictionary with keys `clean` (bool) and `duplicates` (list[str]).
    """
    base = Path(root_dir)
    if not base.is_dir():
        return {"clean": True, "duplicates": []}

    files = _iter_files_excluding(
        base,
        excluded_dir_names=_EXCLUDED_DIR_NAMES,
        excluded_rel_prefixes=(("runtime", "reports"),),
    )

    duplicates: List[str] = []
    for path in files:
        if _DRIVE_DUPLICATE_RE.search(path.name):
            duplicates.append(path.relative_to(base).as_posix())

    duplicates.sort()
    return {
        "clean": len(duplicates) == 0,
        "duplicates": duplicates,
    }


def scaffold_subject_workspace(
    subjects_root: Union[Path, str],
    subject_id: str,
    display_name: str,
    dry_run: bool = False,
) -> Dict[str, Any]:
    """Create an idempotent subject workspace under `subjects_root/<subject_id>`.

    Creates `current/` and `books/` subdirectories along with initial
    `current_index.json` and `SUBJECT-BRIEF.md` files if they do not already
    exist. Existing files are never overwritten.

    Args:
        subjects_root: Base directory holding subject workspaces (e.g. `work/subjects`).
        subject_id: Lowercase alphanumeric + underscore identifier.
        display_name: Human-readable subject title.
        dry_run: When True, report planned actions without writing to disk.

    Returns:
        Dictionary summarizing created directories, created files, and skipped
        existing paths.

    Raises:
        ValueError: If `subject_id` fails validation or resolves outside
            `subjects_root`.
    """
    if not isinstance(subject_id, str) or not _SUBJECT_ID_RE.match(subject_id):
        raise ValueError(
            "Invalid subject_id: must contain only lowercase letters, digits, "
            "and underscores, starting with a lowercase letter or digit."
        )

    root = Path(subjects_root).resolve()
    subject_dir = (root / subject_id).resolve()
    try:
        subject_dir.relative_to(root)
    except ValueError as exc:
        raise ValueError("Invalid subject_id: path escapes subjects_root.") from exc

    clean_display_name = (
        display_name.strip()
        if isinstance(display_name, str) and display_name.strip()
        else subject_id.replace("_", " ").title()
    )

    dirs_to_ensure = [
        subject_dir,
        subject_dir / "current",
        subject_dir / "books",
    ]

    index_path = subject_dir / "current_index.json"
    brief_path = subject_dir / "SUBJECT-BRIEF.md"

    initial_index: Dict[str, Any] = {
        "schema_version": "step0.current_index.v1",
        "subject": subject_id,
        "display_name": clean_display_name,
        "generated_at": _utc_now_iso(),
        "count": 0,
        "current_affairs_count": 0,
        "total_pages": 0,
        "current_sha256": "",
        "files": [],
        "by_file": {},
    }

    initial_brief = (
        f"# {clean_display_name} Subject Brief\n\n"
        f"- **Subject ID**: `{subject_id}`\n"
        f"- **Workspace Path**: `work/subjects/{subject_id}/`\n"
        "- **Directories**: `current/` (current affairs notes), `books/` (reference texts)\n"
        "- **Owner Gates**: Step 1 `accept_toc` and Step 5 sign-off remain manual (`PENDING`, `auto_signed: False`).\n"
    )

    created_dirs: List[str] = []
    created_files: List[str] = []
    skipped_existing: List[str] = []

    for dpath in dirs_to_ensure:
        rel_dir = dpath.relative_to(root).as_posix()
        if dpath.exists():
            skipped_existing.append(rel_dir)
        else:
            created_dirs.append(rel_dir)
            if not dry_run:
                dpath.mkdir(parents=True, exist_ok=True)

    file_specs: List[Tuple[Path, str]] = [
        (index_path, json.dumps(initial_index, indent=2, ensure_ascii=True) + "\n"),
        (brief_path, initial_brief),
    ]

    for fpath, content in file_specs:
        rel_file = fpath.relative_to(root).as_posix()
        if fpath.exists():
            skipped_existing.append(rel_file)
        else:
            created_files.append(rel_file)
            if not dry_run:
                fpath.parent.mkdir(parents=True, exist_ok=True)
                fpath.write_text(content, encoding="utf-8")

    return {
        "ok": True,
        "subject_id": subject_id,
        "display_name": clean_display_name,
        "subject_dir": str(subject_dir),
        "dry_run": bool(dry_run),
        "created_dirs": created_dirs,
        "created_files": created_files,
        "skipped_existing": skipped_existing,
    }


def _has_non_empty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def verify_geo_catalog(catalog_path: Union[Path, str]) -> Dict[str, Any]:
    """Validate a geographic asset catalog JSON file.

    Verifies that the catalog parses cleanly and that every entry contains
    non-empty values for `id`, `path`, `format`, `scope`, and at least one of
    `license` or `source`.

    Args:
        catalog_path: Path to `runtime/assets/geo/catalog.json` (or test catalog).

    Returns:
        Dictionary with keys `valid` (bool), `catalog_path` (str),
        `entry_count` (int), `errors` (list[str]), and `missing_fields`
        (dict[str, list[str]]).
    """
    path = Path(catalog_path)
    result: Dict[str, Any] = {
        "valid": False,
        "catalog_path": str(path),
        "entry_count": 0,
        "errors": [],
        "missing_fields": {},
    }

    if not path.is_file():
        result["errors"].append(f"Catalog file not found: {path}")
        return result

    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        result["errors"].append(f"Failed to parse catalog JSON: {exc}")
        return result

    entries: Any = None
    if isinstance(payload, list):
        entries = payload
    elif isinstance(payload, dict):
        if isinstance(payload.get("entries"), list):
            entries = payload["entries"]
        elif isinstance(payload.get("assets"), list):
            entries = payload["assets"]

    if not isinstance(entries, list):
        result["errors"].append(
            "Catalog must be a JSON list or an object containing an 'entries' or 'assets' list."
        )
        return result

    result["entry_count"] = len(entries)
    seen_ids: Set[str] = set()

    for idx, entry in enumerate(entries):
        if not isinstance(entry, dict):
            label = f"index_{idx}"
            result["errors"].append(f"Entry {label} must be a JSON object.")
            result["missing_fields"][label] = ["id", "path", "format", "scope", "license|source"]
            continue

        entry_id = entry.get("id")
        label = entry_id.strip() if _has_non_empty_str(entry_id) else f"index_{idx}"
        missing: List[str] = []

        if not _has_non_empty_str(entry_id):
            missing.append("id")
        else:
            norm_id = entry_id.strip()
            if norm_id in seen_ids:
                result["errors"].append(f"Duplicate catalog entry id: {norm_id}")
            seen_ids.add(norm_id)

        if not _has_non_empty_str(entry.get("path")):
            missing.append("path")

        if not _has_non_empty_str(entry.get("format")):
            missing.append("format")

        if not _has_non_empty_str(entry.get("scope")):
            missing.append("scope")

        has_license_or_source = _has_non_empty_str(entry.get("license")) or _has_non_empty_str(
            entry.get("source")
        )
        if not has_license_or_source:
            missing.append("license|source")

        if missing:
            result["missing_fields"][label] = missing
            result["errors"].append(
                f"Entry '{label}' missing required fields: {', '.join(missing)}"
            )

    result["valid"] = len(result["errors"]) == 0
    return result
