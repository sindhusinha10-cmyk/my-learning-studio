#!/usr/bin/env python3
"""Measure a PDF resource shelf without changing the shelf.

The script records SHA 256, page count, size and embedded text volume.
It writes page marked text only for byte unique PDFs.
It does not OCR image only pages.
It does not judge authority, accuracy or lawful acquisition.
"""

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="Measure a PDF resource shelf")
    parser.add_argument("--resource-root", required=True, help="Folder holding PDF files")
    parser.add_argument("--out-dir", required=True, help="Folder for text output and index.json")
    parser.add_argument(
        "--pymupdf-path",
        default="",
        help="Optional folder holding a local PyMuPDF install target",
    )
    return parser.parse_args()


def sha256_for(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def slug_for(name, digest):
    stem = re.sub(r"[^A-Za-z0-9]+", "-", name.lower()).strip("-")[:80]
    return f"{stem}-{digest[:8]}"


def main():
    args = parse_args()
    if args.pymupdf_path:
        sys.path.insert(0, args.pymupdf_path)
    try:
        import pymupdf
    except ImportError as error:
        raise SystemExit("PyMuPDF is required. Install it or pass --pymupdf-path.") from error

    base = Path(args.resource_root).resolve()
    out_dir = Path(args.out_dir).resolve()
    if not base.is_dir():
        raise SystemExit(f"Resource root is not a directory: {base}")
    out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    seen = {}
    pdf_paths = sorted(path for path in base.rglob("*") if path.suffix.lower() == ".pdf")

    for path in pdf_paths:
        relative = path.relative_to(base).as_posix()
        digest = sha256_for(path)
        size = path.stat().st_size
        if digest in seen:
            rows.append(
                {
                    "file": relative,
                    "sha": digest,
                    "size": size,
                    "duplicate_of": seen[digest],
                }
            )
            continue
        seen[digest] = relative
        try:
            with pymupdf.open(path) as document:
                try:
                    toc_count = len(document.get_toc(simple=True))
                except Exception:
                    toc_count = 0
                pages = []
                for index, page in enumerate(document, start=1):
                    pages.append(f"\n=== PAGE {index} ===\n" + page.get_text("text"))
                text = "".join(pages)
                text_name = slug_for(path.name, digest) + ".txt"
                (out_dir / text_name).write_text(text, encoding="utf-8", errors="ignore")
                page_lengths = [len(page_text) for page_text in pages]
                rows.append(
                    {
                        "file": relative,
                        "sha": digest,
                        "size": size,
                        "pages": len(document),
                        "chars": len(text),
                        "words": len(re.findall(r"\b[\w'-]+\b", text)),
                        "chars_per_page": round(len(text) / max(1, len(document)), 1),
                        "zero_pages": sum(length < 20 for length in page_lengths),
                        "txt": text_name,
                        "toc_count": toc_count,
                        "metadata": document.metadata,
                        "duplicate_of": "",
                    }
                )
                print(relative, len(document), len(text), rows[-1]["words"], flush=True)
        except Exception as error:
            rows.append(
                {
                    "file": relative,
                    "sha": digest,
                    "size": size,
                    "error": str(error),
                    "duplicate_of": "",
                }
            )

    (out_dir / "index.json").write_text(
        json.dumps(rows, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
