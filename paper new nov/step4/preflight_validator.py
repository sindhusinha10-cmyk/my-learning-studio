"""
step4/preflight_validator.py: Step 3/4 HTML chapter and SVG preflight gate, run before a PDF build.

Zero U+2013 (en dash) and U+2014 (em dash) in this file. Plain ASCII hyphens only.

Four checks, every finding reported with an exact file path and a 1-based line number:

1. zero_dash_floor   - every occurrence of U+2013 and U+2014 in any chapter HTML or SVG.
2. svg_font_floor    - any <text> or <tspan> inside an inline <svg> block or inside a
                       referenced standalone .svg file whose font-size resolves to less
                       than 12px. Unitless values are treated as px.
3. broken_media_links- every <img src="..."> and every local SVG reference must resolve
                       on disk. http://, https:// and data: URIs are ignored.
4. xss_print_safety  - no <script> element, no onload=, no onerror=, no javascript: URL,
                       print CSS must exist somewhere in the scanned tree, and no HTML
                       or SVG file may contain unclosed tags.

Honest reporting rules:
- Nothing is silently skipped. An unreadable file, a non-UTF-8 file, an oversized file
  that had to be truncated, a malformed tag or a missing root each emit one violation
  for every check that could not be trusted, so status becomes FAIL.
- A root that exists but holds no HTML and no SVG also emits one violation per check,
  because no evidence was found for any of the four checks.
- Check 4 "print CSS exists" is an aggregate, root level assertion: it passes when at
  least one scanned HTML or CSS file carries a print signal (@page, @media print,
  page-break-* / break-* rules, a printable container class or id, media="print" or a
  print.css reference). SVG files are not required to carry print CSS.

Output contract (a dict with exactly four top level keys):
    {"status": "PASS"|"FAIL", "checks_passed": int, "checks_total": 4,
     "violations": [{"check": str, "file": str, "line": int, "detail": str}, ...]}

Determinism: violations are sorted by (check, file, line, detail), files are walked in
sorted order, and JSON is written with ensure_ascii=True and newline="\n", so two runs
over the same input produce byte identical output.

Standard library only. No network calls. No server, watcher or background process.
This module never writes an Owner gate and never reads gate acceptance state.
"""

from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple
from urllib.parse import unquote

# ---------------------------------------------------------------------------
# Public constants
# ---------------------------------------------------------------------------

CHECK_ZERO_DASH = "zero_dash_floor"
CHECK_SVG_FONT = "svg_font_floor"
CHECK_BROKEN_MEDIA = "broken_media_links"
CHECK_XSS_PRINT = "xss_print_safety"

ALL_CHECKS: Tuple[str, ...] = (
    CHECK_ZERO_DASH,
    CHECK_SVG_FONT,
    CHECK_BROKEN_MEDIA,
    CHECK_XSS_PRINT,
)
CHECKS_TOTAL = 4

# Written as escapes so this source file itself holds zero forbidden dash characters.
EN_DASH = "\u2013"
EM_DASH = "\u2014"
DASH_NAMES = {EN_DASH: "U+2013 (en dash)", EM_DASH: "U+2014 (em dash)"}
_DASH_RE = re.compile("[" + EN_DASH + EM_DASH + "]")

MIN_SVG_FONT_PX = 12.0
MAX_FILE_BYTES = 32 * 1024 * 1024

HTML_SUFFIXES: Tuple[str, ...] = (".html", ".htm", ".xhtml")
SVG_SUFFIXES: Tuple[str, ...] = (".svg",)
CSS_SUFFIXES: Tuple[str, ...] = (".css",)

SKIP_DIRS = frozenset(
    {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "venv",
     ".pytest_cache", ".mypy_cache", "_legacy_archive"}
)

HERE = Path(__file__).resolve().parent


def _default_repo_root() -> Path:
    """Walk up from this file until a directory containing 'paper new nov' is found."""
    for parent in HERE.parents:
        if (parent / "paper new nov").is_dir():
            return parent
    return HERE.parent.parent if len(HERE.parents) >= 2 else HERE


DEFAULT_REPO_ROOT = _default_repo_root()

# ---------------------------------------------------------------------------
# Regular expressions
# ---------------------------------------------------------------------------

_SLUG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")

_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
_RAW_TEXT_RE = re.compile(
    r"<(script|style)\b[^>]*>[\s\S]*?</(?:script|style)\s*>", re.IGNORECASE
)
_TAG_RE = re.compile(
    r"<(/?)([A-Za-z][A-Za-z0-9:._-]*)((?:\"[^\"]*\"|'[^']*'|[^>\"'])*)"
)
_ATTR_RE = re.compile(
    r"([A-Za-z_:][-A-Za-z0-9_:.]*)\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s\"'=<>`]+))"
)

_SCRIPT_RE = re.compile(r"<\s*script\b", re.IGNORECASE)
_ONLOAD_RE = re.compile(r"\bonload\s*=", re.IGNORECASE)
_ONERROR_RE = re.compile(r"\bonerror\s*=", re.IGNORECASE)
_JS_URL_RE = re.compile(r"javascript\s*:", re.IGNORECASE)

_FONT_SIZE_RE = re.compile(r"^\s*([0-9]*\.?[0-9]+)\s*([A-Za-z%]*)\s*$")
_STYLE_FONT_RE = re.compile(r"font-size\s*:\s*([^;\"']+)", re.IGNORECASE)

_PRINT_SIGNALS: Tuple["re.Pattern[str]", ...] = (
    re.compile(r"@page\b", re.IGNORECASE),
    re.compile(r"@media\s+print", re.IGNORECASE),
    re.compile(r"page-break-(?:before|after|inside)", re.IGNORECASE),
    re.compile(r"\bbreak-(?:before|after|inside)\s*:", re.IGNORECASE),
    re.compile(
        r"""(?:class|id)\s*=\s*["'][^"']*\b(?:printable|print-container|print-page|paged)\b""",
        re.IGNORECASE,
    ),
    re.compile(r"""media\s*=\s*["']print["']""", re.IGNORECASE),
    re.compile(r"print\.css", re.IGNORECASE),
)

_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.\-]*:")
_EXTERNAL_SCHEMES = frozenset(
    {"http", "https", "data", "mailto", "tel", "ftp", "ftps", "ws", "wss", "blob"}
)

_VOID_ELEMENTS = frozenset(
    {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
     "meta", "param", "source", "track", "wbr"}
)

_MEDIA_TAGS = frozenset(
    {"img", "image", "embed", "source", "object", "iframe", "video", "audio", "track"}
)
_REF_ATTRS = ("src", "href", "xlink:href", "data")

# 96 CSS px per inch.
_UNIT_TO_PX: Dict[str, float] = {
    "": 1.0,
    "px": 1.0,
    "pt": 96.0 / 72.0,
    "pc": 16.0,
    "in": 96.0,
    "cm": 96.0 / 2.54,
    "mm": 96.0 / 25.4,
    "em": 16.0,
    "rem": 16.0,
    "%": 0.16,
}


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

def _violation(check: str, file_path: str, line: int, detail: str) -> Dict[str, Any]:
    return {"check": check, "file": file_path, "line": int(line), "detail": detail}


def _newline_offsets(text: str) -> List[int]:
    offsets: List[int] = []
    index = text.find("\n")
    while index != -1:
        offsets.append(index)
        index = text.find("\n", index + 1)
    return offsets


def _line_of(newlines: Sequence[int], offset: int) -> int:
    """1-based line number for a 0-based character offset."""
    return bisect.bisect_right(newlines, offset) + 1


def _blank(match: "re.Match[str]") -> str:
    """Replace a span with spaces, preserving newlines, so offsets and lines stay valid."""
    return "".join("\n" if ch == "\n" else " " for ch in match.group(0))


def _parse_attrs(raw: str) -> Tuple[List[Tuple[str, str]], bool]:
    """Return ([(lowercased_name, value), ...], self_closing)."""
    attrs: List[Tuple[str, str]] = []
    last_end = 0
    for match in _ATTR_RE.finditer(raw):
        if match.group(2) is not None:
            value = match.group(2)
        elif match.group(3) is not None:
            value = match.group(3)
        else:
            value = match.group(4) or ""
        attrs.append((match.group(1).lower(), value))
        last_end = match.end()
    tail = raw[last_end:]
    return attrs, tail.rstrip().endswith("/")


def _to_px(raw: str) -> Optional[float]:
    """Convert a CSS/SVG font-size value to px. Returns None when it cannot be resolved."""
    match = _FONT_SIZE_RE.match(raw)
    if not match:
        return None
    try:
        number = float(match.group(1))
    except ValueError:
        return None
    factor = _UNIT_TO_PX.get(match.group(2).lower())
    if factor is None:
        return None
    return round(number * factor, 4)


def _own_font_size(attrs: Sequence[Tuple[str, str]]) -> Optional[str]:
    """font-size attribute first, then a font-size declaration inside style="..."."""
    raw: Optional[str] = None
    for name, value in attrs:
        if name == "font-size":
            raw = value.strip()
    if raw is not None:
        return raw
    for name, value in attrs:
        if name == "style":
            match = _STYLE_FONT_RE.search(value)
            if match:
                return match.group(1).strip()
    return None


def _iter_tags(text: str) -> Iterator[Dict[str, Any]]:
    for match in _TAG_RE.finditer(text):
        end = match.end()
        name = match.group(2).lower()
        closing = bool(match.group(1))
        if end >= len(text) or text[end] != ">":
            yield {
                "malformed": True,
                "name": name,
                "closing": closing,
                "start": match.start(),
                "attrs": [],
                "self_closing": False,
            }
            continue
        attrs, self_closing = _parse_attrs(match.group(3) or "")
        yield {
            "malformed": False,
            "name": name,
            "closing": closing,
            "start": match.start(),
            "attrs": attrs,
            "self_closing": self_closing,
        }


def _read_text(path: Path) -> Tuple[Optional[str], Optional[str], bool]:
    """Return (text, error_detail, truncated). Never raises for content problems."""
    try:
        with path.open("rb") as handle:
            raw = handle.read(MAX_FILE_BYTES + 1)
    except OSError as exc:
        return None, "unreadable file ({0})".format(exc.strerror or exc.__class__.__name__), False
    truncated = len(raw) > MAX_FILE_BYTES
    if truncated:
        raw = raw[:MAX_FILE_BYTES]
    try:
        return raw.decode("utf-8"), None, truncated
    except UnicodeDecodeError as exc:
        detail = "non-UTF-8 bytes ({0} at byte {1})".format(exc.reason, exc.start)
        return raw.decode("utf-8", errors="replace"), detail, truncated


def _is_external_ref(value: str) -> bool:
    if value.startswith("//"):
        return True
    match = _SCHEME_RE.match(value)
    if not match:
        return False
    scheme = value[: match.end() - 1].lower()
    return scheme in _EXTERNAL_SCHEMES


def _strip_ref(value: str) -> str:
    cleaned = value.strip()
    for sep in ("#", "?"):
        index = cleaned.find(sep)
        if index != -1:
            cleaned = cleaned[:index]
    if "%" in cleaned:
        try:
            cleaned = unquote(cleaned)
        except Exception:  # pragma: no cover - defensive only
            pass
    return cleaned.strip()


def _resolve_ref(value: str, base_dir: Path, root: Path) -> Optional[Path]:
    """Return the local candidate path for a reference, or None when it is external."""
    cleaned = _strip_ref(value)
    if not cleaned:
        return None
    if _is_external_ref(cleaned):
        return None
    candidate = Path(cleaned)
    if candidate.is_absolute() or (len(cleaned) > 1 and cleaned[1] == ":"):
        return candidate
    return base_dir / cleaned


def _walk_files(root: Path) -> List[Path]:
    found: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(str(root)):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        base = Path(dirpath)
        for filename in sorted(filenames):
            found.append(base / filename)
    return found


# ---------------------------------------------------------------------------
# Per file scanning
# ---------------------------------------------------------------------------

class _Scanner:
    """Collects violations for one root."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.violations: List[Dict[str, Any]] = []
        self.print_signal = False
        self.html_files: List[str] = []
        self.scanned: set = set()
        self.pending_svg: List[Path] = []

    # -- helpers ---------------------------------------------------------
    def add(self, check: str, file_path: str, line: int, detail: str) -> None:
        self.violations.append(_violation(check, file_path, line, detail))

    def integrity(self, file_path: str, detail: str) -> None:
        for check in ALL_CHECKS:
            self.add(check, file_path, 0, "input integrity: " + detail)

    # -- entry point -----------------------------------------------------
    def scan(self, path: Path) -> None:
        try:
            resolved = path.resolve()
        except OSError:
            resolved = path
        if resolved in self.scanned:
            return
        self.scanned.add(resolved)

        label = str(resolved)
        suffix = path.suffix.lower()
        is_svg = suffix in SVG_SUFFIXES
        is_html = suffix in HTML_SUFFIXES
        is_css = suffix in CSS_SUFFIXES
        if not (is_svg or is_html or is_css):
            return
        if is_html:
            self.html_files.append(label)

        text, error, truncated = _read_text(path)
        if text is None:
            self.integrity(label, error or "unreadable file")
            return

        problems: List[str] = []
        if error:
            problems.append(error)
        if truncated:
            problems.append(
                "file larger than {0} bytes, only the first {0} bytes were checked".format(
                    MAX_FILE_BYTES
                )
            )
        for problem in problems:
            self.integrity(label, problem)

        if is_css:
            self._scan_print_signals(text)
            return

        self._scan_dashes(text, label)
        self._scan_xss(text, label)
        self._scan_print_signals(text)
        self._scan_structure(text, label, path, is_svg)

    # -- check 1 ---------------------------------------------------------
    def _scan_dashes(self, text: str, label: str) -> None:
        newlines = _newline_offsets(text)
        for match in _DASH_RE.finditer(text):
            offset = match.start()
            line = _line_of(newlines, offset)
            start_of_line = newlines[line - 2] + 1 if line >= 2 else 0
            column = offset - start_of_line + 1
            self.add(
                CHECK_ZERO_DASH,
                label,
                line,
                "{0} at column {1}".format(DASH_NAMES[match.group(0)], column),
            )

    # -- check 4 (pattern half) -----------------------------------------
    def _scan_xss(self, text: str, label: str) -> None:
        body = _COMMENT_RE.sub(_blank, text)
        newlines = _newline_offsets(body)
        patterns = (
            (_SCRIPT_RE, "script element"),
            (_ONLOAD_RE, "inline onload= handler"),
            (_ONERROR_RE, "inline onerror= handler"),
            (_JS_URL_RE, "javascript: URL"),
        )
        for pattern, description in patterns:
            for match in pattern.finditer(body):
                self.add(
                    CHECK_XSS_PRINT,
                    label,
                    _line_of(newlines, match.start()),
                    "forbidden {0} found".format(description),
                )

    def _scan_print_signals(self, text: str) -> None:
        if self.print_signal:
            return
        for pattern in _PRINT_SIGNALS:
            if pattern.search(text):
                self.print_signal = True
                return

    # -- checks 2, 3 and 4 (structure half) ------------------------------
    def _scan_structure(self, text: str, label: str, path: Path, is_svg: bool) -> None:
        scan_text = _COMMENT_RE.sub(_blank, text)
        scan_text = _RAW_TEXT_RE.sub(_blank, scan_text)
        newlines = _newline_offsets(scan_text)
        base_dir = path.parent

        # Each entry: (name, opening line, own font raw or None)
        stack: List[Tuple[str, int, Optional[str]]] = []

        for tag in _iter_tags(scan_text):
            line = _line_of(newlines, tag["start"])
            name = tag["name"]

            if tag["malformed"]:
                self.add(
                    CHECK_XSS_PRINT,
                    label,
                    line,
                    "malformed tag <{0}: no terminating '>'".format(name),
                )
                continue

            if tag["closing"]:
                index = None
                for position in range(len(stack) - 1, -1, -1):
                    if stack[position][0] == name:
                        index = position
                        break
                if index is None:
                    self.add(
                        CHECK_XSS_PRINT,
                        label,
                        line,
                        "closing tag </{0}> has no matching opening tag".format(name),
                    )
                else:
                    # Everything above the matched element was never closed.
                    for orphan_name, orphan_line, _raw in stack[index + 1:]:
                        self.add(
                            CHECK_XSS_PRINT,
                            label,
                            orphan_line,
                            "unclosed tag <{0}> (implicitly closed by </{1}>)".format(
                                orphan_name, name
                            ),
                        )
                    del stack[index:]
                continue

            attrs = tag["attrs"]
            in_svg = is_svg or any(entry[0] == "svg" for entry in stack)

            if in_svg and name in ("text", "tspan"):
                self._check_font(label, line, name, attrs, stack)

            self._check_refs(label, line, name, attrs, base_dir)

            if name in _VOID_ELEMENTS and not tag["self_closing"]:
                continue
            if tag["self_closing"]:
                continue
            stack.append((name, line, _own_font_size(attrs)))

        for name, line, _raw in stack:
            self.add(
                CHECK_XSS_PRINT,
                label,
                line,
                "unclosed tag <{0}> (never closed before end of file)".format(name),
            )

    # -- check 2 ---------------------------------------------------------
    def _check_font(
        self,
        label: str,
        line: int,
        name: str,
        attrs: Sequence[Tuple[str, str]],
        stack: Sequence[Tuple[str, int, Optional[str]]],
    ) -> None:
        chain: List[Optional[str]] = [_own_font_size(attrs)]
        chain.extend(entry[2] for entry in reversed(stack))
        for raw in chain:
            if raw is None:
                continue
            px = _to_px(raw)
            if px is None:
                self.add(
                    CHECK_SVG_FONT,
                    label,
                    line,
                    "<{0}> font-size '{1}' could not be resolved to px".format(name, raw),
                )
                return
            if px < MIN_SVG_FONT_PX:
                self.add(
                    CHECK_SVG_FONT,
                    label,
                    line,
                    "<{0}> font-size '{1}' resolves to {2}px, below the {3}px floor".format(
                        name, raw, px, MIN_SVG_FONT_PX
                    ),
                )
            return

    # -- check 3 ---------------------------------------------------------
    def _check_refs(
        self,
        label: str,
        line: int,
        name: str,
        attrs: Sequence[Tuple[str, str]],
        base_dir: Path,
    ) -> None:
        for attr_name, value in attrs:
            if attr_name not in _REF_ATTRS:
                continue
            stripped = _strip_ref(value)
            looks_like_svg = stripped.lower().endswith(".svg")
            if not (name in _MEDIA_TAGS or looks_like_svg):
                continue
            if not value.strip():
                self.add(
                    CHECK_BROKEN_MEDIA,
                    label,
                    line,
                    "<{0}> has an empty {1} reference".format(name, attr_name),
                )
                continue
            if _is_external_ref(value.strip()):
                continue
            if not stripped:
                continue
            candidate = _resolve_ref(value, base_dir, self.root)
            if candidate is None:
                continue
            alternatives = [candidate]
            if not candidate.is_absolute() and stripped.startswith("/"):
                alternatives.append(self.root / stripped.lstrip("/"))
            if not any(alt.exists() for alt in alternatives):
                self.add(
                    CHECK_BROKEN_MEDIA,
                    label,
                    line,
                    "<{0} {1}=\"{2}\"> does not resolve on disk (tried {3})".format(
                        name, attr_name, value.strip(), candidate
                    ),
                )
            elif looks_like_svg:
                for alt in alternatives:
                    if alt.exists():
                        self.pending_svg.append(alt)
                        break


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def resolve_subject_root(subject: str, repo_root: Optional[Path] = None) -> Path:
    """
    Resolve a subject slug to the directory that holds its Step 3/4 HTML and SVG output.

    Candidates are tried in a fixed order and the first existing directory wins. When no
    candidate exists the primary (Step 3 chapters) candidate is returned unchanged, so a
    subject with no produced output never raises here; validate_root reports it instead.
    Raises ValueError for a slug that is empty or that could escape the candidate roots.
    """
    slug = (subject or "").strip()
    if not _SLUG_RE.match(slug):
        raise ValueError(
            "invalid subject slug {0!r}: expected [A-Za-z0-9][A-Za-z0-9._-]*".format(subject)
        )
    base = Path(repo_root) if repo_root is not None else DEFAULT_REPO_ROOT
    candidates = [
        base / "paper new nov" / "runtime" / "step3" / "subjects" / slug,
        base / "paper new nov" / "runtime" / "step4" / "subjects" / slug,
        base / "subjects" / slug / "pipeline",
        base / "work" / "subjects" / slug,
    ]
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    return candidates[0]


def validate_root(root: Path) -> Dict[str, Any]:
    """
    Validate every HTML and SVG file under `root` and return the preflight result dict.

    The returned dict has exactly the keys: status, checks_passed, checks_total, violations.
    Violations are sorted by (check, file, line, detail) so repeated runs are identical.
    """
    root_path = Path(root)
    scanner = _Scanner(root_path)

    if not root_path.is_dir():
        for check in ALL_CHECKS:
            scanner.add(
                check,
                str(root_path),
                0,
                "root directory does not exist, check not performed",
            )
        return _result(scanner.violations)

    discovered_html_or_svg = False
    for path in _walk_files(root_path):
        suffix = path.suffix.lower()
        if suffix in HTML_SUFFIXES or suffix in SVG_SUFFIXES or suffix in CSS_SUFFIXES:
            scanner.scan(path)
        if suffix in HTML_SUFFIXES or suffix in SVG_SUFFIXES:
            discovered_html_or_svg = True

    # Referenced standalone SVG files that live outside the walked tree.
    while scanner.pending_svg:
        pending = scanner.pending_svg.pop(0)
        scanner.scan(pending)

    if not discovered_html_or_svg:
        for check in ALL_CHECKS:
            scanner.add(
                check,
                str(root_path),
                0,
                "no HTML or SVG files found under root, check not performed",
            )

    if scanner.html_files and not scanner.print_signal:
        scanner.add(
            CHECK_XSS_PRINT,
            sorted(scanner.html_files)[0],
            0,
            "no print CSS found in the scanned tree (expected @page, @media print, "
            "page-break-* or break-* rules, a printable container class or id, "
            "media=\"print\" or a print.css reference)",
        )

    return _result(scanner.violations)


def validate_subject(subject: str, repo_root: Optional[Path] = None) -> Dict[str, Any]:
    """Convenience wrapper: resolve a subject slug then validate that root."""
    return validate_root(resolve_subject_root(subject, repo_root))


def _result(violations: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    ordered = sorted(
        violations, key=lambda item: (item["check"], item["file"], item["line"], item["detail"])
    )
    failed = {item["check"] for item in ordered}
    passed = sum(1 for check in ALL_CHECKS if check not in failed)
    return {
        "status": "FAIL" if ordered else "PASS",
        "checks_passed": passed,
        "checks_total": CHECKS_TOTAL,
        "violations": list(ordered),
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="preflight_validator.py",
        description="Validate Step 3/4 HTML chapters and SVGs before a PDF build.",
    )
    parser.add_argument("--subject", help="Subject slug, resolved to its Step 3/4 root")
    parser.add_argument("--root", type=Path, help="Explicit directory to validate")
    parser.add_argument("--repo-root", type=Path, help="Repository root used for slug resolution")
    parser.add_argument("--out", type=Path, help="Path to write the JSON result to")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.root is not None:
        root = args.root
    elif args.subject:
        try:
            root = resolve_subject_root(args.subject, args.repo_root)
        except ValueError as exc:
            print("error: {0}".format(exc), file=sys.stderr)
            return 2
    else:
        parser.error("one of --subject or --root is required")

    result = validate_root(root)
    payload = json.dumps(result, indent=2, ensure_ascii=True) + "\n"

    if args.out is not None:
        try:
            if args.out.parent and str(args.out.parent) not in ("", "."):
                args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("w", encoding="utf-8", newline="\n") as handle:
                handle.write(payload)
        except OSError as exc:
            print("error: cannot write {0}: {1}".format(args.out, exc), file=sys.stderr)
            return 2
    else:
        sys.stdout.write(payload)

    print(
        "root: {0} | status: {1} | checks_passed: {2}/{3} | violations: {4}".format(
            root, result["status"], result["checks_passed"], result["checks_total"],
            len(result["violations"]),
        )
    )
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
