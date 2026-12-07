"""
Materialize each book's extracted book.md next to its source PDF so the repo's
natural source folders (history/resource/modern/, economy/resource/, etc.) show
the MD content instead of only PDFs.

The extracted MDs currently live in gitignored runtime/step0/runs/ and in the
tracked mppsc new nov/book_md/<book_id>.md copies. Step 0 discovery
(server.py) looks for a same-stem .md beside each .pdf, so writing the MD next
to the PDF makes the source folders self-describing and tracked in git.

This copies bytes verbatim from book_md/<book_id>.md to <pdf stem>.md. It never
edits content. Zero U+2013/U+2014 in authored text.
"""
import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CATALOG = REPO / "mppsc new nov" / "runtime" / "step0" / "catalog.json"
BOOK_MD = REPO / "mppsc new nov" / "book_md"
DRY = "--dry-run" in sys.argv


def main():
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    written, skipped_no_md, skipped_no_pdf, skipped_exists = 0, 0, 0, 0
    for bid, entry in catalog.items():
        src_path = entry.get("path") or entry.get("pdf_path") or ""
        if not src_path:
            skipped_no_pdf += 1
            continue
        pdf = Path(src_path)
        try:
            rel = pdf.resolve().relative_to(REPO)
        except Exception:
            skipped_no_pdf += 1
            continue
        md_src = BOOK_MD / ("%s.md" % bid)
        if not md_src.is_file():
            skipped_no_md += 1
            continue
        md_dst = pdf.with_suffix(".md")
        if md_dst.is_file() and md_dst.stat().st_size == md_src.stat().st_size:
            skipped_exists += 1
            continue
        if not DRY:
            md_dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(md_src, md_dst)
        written += 1
    print("dry_run" if DRY else "written", written,
          "| no_md", skipped_no_md, "| no_pdf", skipped_no_pdf, "| already_same", skipped_exists)


if __name__ == "__main__":
    main()
