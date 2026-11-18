#!/usr/bin/env python3
"""Verify factual claims in a chapter against canonical UPSC sources in the repository.

Builds a page level text index of the source PDFs, then locates every fact from a
chapter page and reports the PDF page numbers where it appears.

A PDF page number is a real locator. It is not a printed page number, and the
report says so, because the two differ.

Usage:
    python tools/verifyfacts.py --build
    python tools/verifyfacts.py history/book/src/16-advent-europeans-expansion-v2.html
    python tools/verifyfacts.py <page.html> --out work/topics/history-modern/FACT-VALIDATION.md
"""
import json
import re
import sys
import tempfile
import pathlib

SOURCES = {
    "Spectrum": "history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf",
    "NCERT12": "history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf",
}
CACHE = pathlib.Path(tempfile.gettempdir()) / "mppsc-history-source-index.json"

STOP = {
    "The", "This", "That", "These", "Those", "His", "Her", "Its", "Their", "In", "On", "At",
    "By", "For", "From", "With", "And", "But", "After", "Before", "During", "When", "While",
    "He", "She", "It", "They", "First", "Second", "Third", "Fourth", "Fifth", "Sixth",
    "Part", "Chapter", "Station", "Note", "Source", "Sources", "Look", "Check", "Detail",
    "However", "Thus", "Therefore", "Also", "Then", "There", "Where", "Which", "Who",
    "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
    "Confidence", "Colour", "English", "France", "French", "Dutch", "Danish", "British",
    "Portuguese", "India", "Indian", "Europe", "European", "Asia", "Asian", "Africa",
}


def norm(s: str) -> str:
    s = re.sub(r"'s\b", "", s)
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def build() -> None:
    from pypdf import PdfReader

    idx = {}
    for name, rel in SOURCES.items():
        p = pathlib.Path(rel)
        if not p.exists():
            print(f"  skip, not found: {rel}")
            continue
        reader = PdfReader(str(p))
        pages = []
        for pg in reader.pages:
            try:
                pages.append(norm(pg.extract_text() or ""))
            except Exception:
                pages.append("")
        idx[name] = pages
        print(f"  indexed {name}: {len(pages)} pages")
    CACHE.write_text(json.dumps(idx), encoding="utf-8")
    print(f"cache: {CACHE}")


def load() -> dict:
    if not CACHE.exists():
        print("no index yet, building it now")
        build()
    return json.loads(CACHE.read_text(encoding="utf-8"))


def facts_of(html: str) -> list:
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S)
    raw = re.sub(r"<svg.*?</svg>", " ", raw, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", raw)
    txt = re.sub(r"\s+", " ", txt)

    out = set()
    for m in re.findall(r"\b1[0-9]{3}\b", txt):
        out.add(m)
    for m in re.findall(r"\b\d+(?:[.,]\d+)?\s?(?:crore|lakh|thousand|million|percent|times|pounds|zat)\b", txt, re.I):
        out.add(re.sub(r"\s+", " ", m.strip()))
    for m in re.findall(r"\b[A-Z][a-zA-Z'\-]+(?: [A-Z][a-zA-Z'\-]+){1,2}\b", txt):
        m = re.sub(r"'s$", "", m.strip())
        toks = m.split()
        if toks[0] in STOP or any(t in STOP for t in toks):
            continue
        if len(norm(m)) > 42:
            continue
        out.add(m)
    return sorted(out, key=lambda s: (len(s), s))


def locate(idx: dict, fact: str, limit: int = 6) -> dict:
    key = norm(fact)
    hits = {}
    if len(key) < 3:
        return hits
    for name, pages in idx.items():
        found = [i + 1 for i, page in enumerate(pages) if key in page]
        if found:
            hits[name] = found[:limit]
    return hits


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--build" in sys.argv:
        build()
        if not args:
            return 0
    if not args:
        print(__doc__)
        return 2

    page = pathlib.Path(args[0])
    out = None
    if "--out" in sys.argv:
        out = pathlib.Path(sys.argv[sys.argv.index("--out") + 1])

    idx = load()
    facts = facts_of(page.read_text(encoding="utf-8", errors="replace"))

    rows, both, one, none = [], 0, 0, 0
    for f in facts:
        h = locate(idx, f)
        if len(h) >= 2:
            status, both = "VERIFIED in both", both + 1
        elif h:
            status, one = "verified in one", one + 1
        else:
            status, none = "NOT FOUND", none + 1
        loc = " ; ".join(f"{k} p.{','.join(map(str, v))}" for k, v in h.items()) or "none"
        rows.append((f, status, loc))

    print(f"facts checked {len(facts)}")
    print(f"  in both sources  {both}")
    print(f"  in one source    {one}")
    print(f"  not found        {none}")

    if out:
        lines = [
            f"# Fact validation, {page.name}",
            "",
            f"Sources: {', '.join(f'`{v}`' for v in SOURCES.values())}",
            "",
            "Locators are **PDF page numbers**, not printed page numbers. The two differ in these files, so a printed page must be confirmed before this is called page verified.",
            "",
            f"Facts checked: {len(facts)}. In both sources: {both}. In one: {one}. Not found: {none}.",
            "",
            "| Fact | Status | Locator |",
            "| --- | --- | --- |",
        ]
        for f, s, l in rows:
            lines.append(f"| {f} | {s} | {l} |")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"wrote {out}")

    print("\nNot found in either source, these need a human decision:")
    for f, s, l in rows:
        if s == "NOT FOUND":
            print("   ", f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
