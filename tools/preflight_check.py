#!/usr/bin/env python3
"""Universal Commercial Print & SVG Preflight Validator.

Scans text files under a subject slug (paper new nov/runtime/step1/<slug>
and paper new nov/subjects/<slug>) or an explicit directory and reports:

  1. SVG text smaller than 12px (font-size attr and style font-size).
  2. Forbidden U+2013/U+2014 dashes in any text file.
  3. Local raster images in SVGs below the 300 px DPI baseline (WARN only).
  4. story_seed.v1 JSON schema requirements (read_only, asset hash, license).

Usage:
    python tools/preflight_check.py --subject <slug> [--out report.json]
    python tools/preflight_check.py --path <dir> [--out report.json]

Exit code: 0 when overall PASS, 1 when overall FAIL.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]

EM = chr(0x2014)   # em dash
EN = chr(0x2013)   # en dash

TEXT_EXTENSIONS = {
    ".svg", ".html", ".htm", ".md", ".json", ".py", ".css", ".js",
    ".jsx", ".ts", ".tsx", ".xml", ".yml", ".yaml",
}

RASTER_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}

SKIP_DIRS = {
    ".git", "node_modules", "__pycache__", ".pytest_cache", ".cache",
    "dist", "build", ".venv", "venv",
}

XLINK_HREF = "{http://www.w3.org/1999/xlink}href"
SVG_NS = "http://www.w3.org/2000/svg"


def _localname(tag: str) -> str:
    return tag.split("}", 1)[1] if "}" in tag else tag


def _iter_text_files(root: Path) -> List[Path]:
    files: List[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_EXTENSIONS:
            files.append(path)
    return files


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def _font_size_px(el: ET.Element) -> float | None:
    """Resolve effective font-size in px (style wins over attribute)."""
    value: float | None = None
    style = el.get("style")
    if style:
        match = re.search(r"font-size\s*:\s*([0-9.]+)\s*(px|pt|em|%)?", style, re.IGNORECASE)
        if match:
            num = float(match.group(1))
            unit = (match.group(2) or "px").lower()
            value = num * 96.0 / 72.0 if unit == "pt" else num
    if value is None:
        attr = el.get("font-size")
        if attr:
            match = re.search(r"([0-9.]+)\s*(px|pt|em|%)?", attr, re.IGNORECASE)
            if match:
                num = float(match.group(1))
                unit = (match.group(2) or "px").lower()
                value = num * 96.0 / 72.0 if unit == "pt" else num
    return value


def _clean_number(value: float) -> int | float:
    return int(value) if value == int(value) else value


def check_svg_text_12px(path: Path) -> Tuple[int, List[Dict]]:
    failed: List[Dict] = []
    try:
        tree = ET.parse(path)
    except ET.ParseError:
        return 0, failed
    for el in tree.getroot().iter():
        if _localname(el.tag) != "text":
            continue
        size = _font_size_px(el)
        if size is not None and size < 12:
            failed.append({
                "file": str(path),
                "element": _localname(el.tag),
                "font_size": _clean_number(size),
            })
    return 1, failed


def check_zero_dash(text: str, path: Path) -> List[Dict]:
    failed: List[Dict] = []
    for index, line in enumerate(text.splitlines(), start=1):
        if EM in line or EN in line:
            failed.append({"file": str(path), "line": index})
    return failed


def _image_size(path: Path) -> Tuple[int, int] | None:
    try:
        from PIL import Image  # type: ignore
        with Image.open(path) as im:
            return im.width, im.height
    except Exception:
        pass
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 <= len(data):
            if data[i] == 0xFF:
                marker = data[i + 1]
                if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC, 0xCE):
                    height = int.from_bytes(data[i + 5:i + 7], "big")
                    width = int.from_bytes(data[i + 7:i + 9], "big")
                    return width, height
                if i + 4 <= len(data):
                    i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
                    continue
            i += 1
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP" and len(data) >= 29:
        if data[12:16] == b"VP8L":
            return int.from_bytes(data[21:24], "little"), int.from_bytes(data[24:27], "little")
        if data[12:16] == b"VP8 " and data[20] == 0x2F and len(data) >= 31:
            return int.from_bytes(data[26:28], "little"), int.from_bytes(data[28:30], "little")
    return None


def check_raster_300dpi(path: Path) -> Tuple[int, List[Dict]]:
    warned: List[Dict] = []
    try:
        tree = ET.parse(path)
    except ET.ParseError:
        return 0, warned
    base = path.parent
    for el in tree.getroot().iter():
        if _localname(el.tag) != "image":
            continue
        href = el.get("href") or el.get(XLINK_HREF)
        if not href or href.startswith(("data:", "http://", "https://")):
            continue
        target = (base / href)
        if not target.is_file() or target.suffix.lower() not in RASTER_EXTENSIONS:
            continue
        size = _image_size(target)
        if size is None:
            continue
        width, height = size
        if max(width, height) < 300:
            warned.append({
                "file": str(path),
                "image": href,
                "width": width,
                "height": height,
            })
    return 1, warned


def check_story_seed_v1(path: Path) -> List[Dict]:
    try:
        data = json.loads(_read_text(path))
    except Exception:
        return []
    if not isinstance(data, dict) or data.get("schema_version") != "story_seed.v1":
        return []
    reasons: List[str] = []
    if data.get("read_only") is not True:
        reasons.append("read_only must be true")
    hash_value = data.get("asset_hash") or data.get("sha256")
    if not (isinstance(hash_value, str) and len(hash_value) == 64
            and all(c in "0123456789abcdefABCDEF" for c in hash_value)):
        reasons.append("asset_hash/sha256 must be 64 hex chars")
    if data.get("license_verified") is not True:
        reasons.append("license_verified must be true")
    if not reasons:
        return []
    return [{"file": str(path), "reason": "; ".join(reasons)}]


def _subject_roots(subject: str) -> List[Path]:
    services = [
        REPO_ROOT / "paper new nov" / "runtime" / "step1" / subject,
        REPO_ROOT / "paper new nov" / "subjects" / subject,
    ]
    return [root for root in services if root.exists()]


def run_preflight(target: Path | None, subject: str | None) -> Dict:
    if subject:
        roots = _subject_roots(subject)
        label_key = "subject"
        label_value = subject
    else:
        roots = [target]  # type: ignore[assignment]
        label_key = "path"
        label_value = str(target)

    files: List[Path] = []
    for root in roots:
        files.extend(_iter_text_files(root))
    files = sorted({f.resolve() for f in files})

    svg_files = [f for f in files if f.suffix.lower() == ".svg"]
    json_files = [f for f in files if f.suffix.lower() == ".json"]

    svg_text_failed: List[Dict] = []
    svg_text_checked = 0
    for path in svg_files:
        checked, failed = check_svg_text_12px(path)
        svg_text_checked += checked
        svg_text_failed.extend(failed)

    dash_failed: List[Dict] = []
    dash_checked = 0
    for path in files:
        dash_checked += 1
        dash_failed.extend(check_zero_dash(_read_text(path), path))

    raster_warned: List[Dict] = []
    raster_checked = 0
    for path in svg_files:
        checked, warned = check_raster_300dpi(path)
        raster_checked += checked
        raster_warned.extend(warned)

    story_failed: List[Dict] = []
    story_checked = 0
    for path in json_files:
        story_checked += 1
        story_failed.extend(check_story_seed_v1(path))

    failed_any = bool(svg_text_failed or dash_failed or story_failed)

    report: Dict = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        label_key: label_value,
        "files_scanned": len(files),
        "checks": {
            "svg_text_12px": {
                "checked": svg_text_checked,
                "failed": svg_text_failed,
                "pass": not svg_text_failed,
            },
            "zero_dash": {
                "checked": dash_checked,
                "failed": dash_failed,
                "pass": not dash_failed,
            },
            "raster_300dpi": {
                "checked": raster_checked,
                "warned": raster_warned,
                "pass": not raster_warned,
            },
            "story_seed_v1": {
                "checked": story_checked,
                "failed": story_failed,
                "pass": not story_failed,
            },
        },
        "overall": "FAIL" if failed_any else "PASS",
    }
    return report


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass

    parser = argparse.ArgumentParser(
        description="Universal Commercial Print & SVG Preflight Validator",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--subject", help="Subject slug to scan")
    group.add_argument("--path", help="Directory to scan recursively")
    parser.add_argument("--out", help="Optional JSON report output path")
    args = parser.parse_args(argv)

    if args.subject:
        report = run_preflight(None, args.subject)
    else:
        report = run_preflight(Path(args.path), None)

    payload = json.dumps(report, indent=2)
    print(payload)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload + "\n", encoding="utf-8")

    return 0 if report["overall"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
