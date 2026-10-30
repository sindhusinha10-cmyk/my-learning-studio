#!/usr/bin/env python3
"""Shelf coverage: every fact class in the volumes, checked against every served page.

Planner measurement tool, 31 October 2026. It reads the shelf, not a sample of it:
all 30 unique volumes, all 10,382 pages, extracted with pymupdf. It then reads the
32 served source pages and reports, per fact class, what the volumes carry and the
book does not.

Classes: Articles of the Constitution, amendment numbers, Schedules, named cases,
named Acts and Codes, and named bodies.

Usage:
    python3 polity/audit/shelf_coverage.py \
        --shelf polity/resource --book polity/book/src --out polity/audit/SHELF-COVERAGE-01.md

The shelf text is cached in a temp directory so a second run is instant.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import sys
import tempfile
from collections import Counter, defaultdict

CACHE = os.path.join(tempfile.gettempdir(), "shelf-text")

ARTICLE_RE = re.compile(r"Article\s+(\d{1,3}[A-Z]?)\b")
AMEND_RE = re.compile(r"\b(\d{1,3})(?:st|nd|rd|th)\s+(?:Constitutional\s+)?Amendment\b", re.I)
SCHEDULE_RE = re.compile(
    r"\b(First|Second|Third|Fourth|Fifth|Sixth|Seventh|Eighth|Ninth|Tenth|Eleventh|Twelfth)\s+Schedule\b"
)
CASE_RE = re.compile(
    r"\b([A-Z][A-Za-z\.\'&()]*(?:\s+[A-Z][A-Za-z\.\'&()]*){0,6})\s+(?:v\.|vs\.?|versus)\s+"
    r"([A-Z][A-Za-z\.\'&()]*(?:\s+[A-Z][A-Za-z\.\'&()]*){0,6})"
)
ACT_RE = re.compile(
    r"\b([A-Z][A-Za-z\.\'()\-]*(?:\s+[A-Z][A-Za-z\.\'()\-]*){0,7}\s+(?:Act|Code))"
    r"(?:,?\s*(?:of\s+)?((?:18|19|20)\d\d))?"
)
BODY_RE = re.compile(
    r"\b([A-Z][A-Za-z\.\'()\-]*(?:\s+[A-Z][A-Za-z\.\'()\-]*){0,5}\s+"
    r"(?:Commission|Council|Board|Tribunal|Authority|Committee|Corporation|Bank))\b"
)


# Ranges of the Constitution to the display chapter that owns them, used to tell
# an implementor where a missing Article is owed. The numbers are the Articles,
# the names are the source page stems on the book branch.
ARTICLE_CHAPTER = [
    (1, 4, "07-union-and-territories"),
    (5, 11, "06-citizenship"),
    (12, 35, "08a-08b-08c fundamental rights"),
    (36, 51, "09-dpsp"),
    (52, 78, "12-union-executive"),
    (79, 122, "13-union-legislature"),
    (123, 151, "15-state-legislature"),
    (153, 167, "14-state-executive"),
    (168, 212, "15-state-legislature"),
    (213, 231, "17-high-courts"),
    (233, 237, "21-local-government"),
    (243, 243, "21-local-government"),
    (244, 244, "22-uts-scheduled-tribal-areas"),
    (245, 263, "19-centre-state-relations"),
    (264, 300, "20-inter-state-relations"),
    (301, 307, "20-inter-state-relations"),
    (308, 323, "23-constitutional-bodies"),
    (324, 329, "26-elections-rpa"),
    (330, 342, "22-uts-scheduled-tribal-areas"),
    (343, 351, "official language, chapter 13 or 27"),
    (352, 360, "18-emergency"),
    (361, 367, "12-union-executive"),
    (368, 368, "10-amendment-basic-structure"),
    (369, 392, "23-constitutional-bodies or 24"),
    (393, 395, "02-making-of-constitution"),
]

GENERIC_SIDE = {"union", "state", "unknown", "others", "india", "union of india", "state of india"}
FOREIGN_CASES = {"marbury v madison", "mcculloch v maryland", "lochner v new york"}


def chapter_for_article(key):
    m = re.match(r"^(\\d{1,3})", key)
    if not m:
        return "unmapped"
    num = int(m.group(1))
    for lo, hi, chapter in ARTICLE_CHAPTER:
        if lo <= num <= hi:
            return chapter
    return "unmapped"


def triage(cls, key, volumes):
    """A first status for every row, so no row reaches a human as a blank."""
    k = str(key)
    if cls == "amendments":
        return "owed"
    if cls == "articles":
        return "owed: check the substance, then print the number"
    if cls == "cases":
        parts = [p.strip() for p in k.split(" v ")]
        if len(parts) != 2 or any(p in GENERIC_SIDE for p in parts):
            return "artefact: extraction fragment, check by hand"
        if k in FOREIGN_CASES:
            return "not owed: foreign case, context only"
        return "owed: named case"
    if cls == "acts":
        if "amendment act" in k:
            return "covered by the amendment number"
        if k.startswith(("disruptive", "improper", "social", "said", "such", "this", "any")):
            return "artefact: extraction fragment, check by hand"
        return "owed: named Act or Code"
    if cls == "bodies":
        generic = {"high level committee", "committee", "commission", "council", "board"}
        if k in generic:
            return "artefact: no name"
        return "owed: named body"
    return "untriaged"


def strip_html(s: str) -> str:
    s = re.sub(r"<svg.*?</svg>", " ", s, flags=re.S)
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"&[a-z]+;", " ", s)
    return re.sub(r"\s+", " ", s)


def norm(s: str) -> str:
    s = s.lower()
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u2013", "-").replace("\u2014", "-")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def shelf_text(resource: str, force: bool = False):
    """Yield (volume_name, text, pages, blank_pages) for one copy of each unique file."""
    import pymupdf  # imported here so the report half can run without it

    os.makedirs(CACHE, exist_ok=True)
    index = {}
    for pdf in sorted(glob.glob(os.path.join(resource, "**", "*.pdf"), recursive=True)):
        digest = hashlib.sha256(open(pdf, "rb").read()).hexdigest()
        index.setdefault(digest, pdf)
    out = []
    for digest, pdf in sorted(index.items()):
        slug = digest[:16]
        cache = os.path.join(CACHE, slug + ".json")
        if os.path.exists(cache) and not force:
            row = json.load(open(cache))
        else:
            doc = pymupdf.open(pdf)
            pages = len(doc)
            blank = 0
            chunks = []
            for page in doc:
                text = page.get_text()
                if len(text.strip()) < 40:
                    blank += 1
                chunks.append(text)
            doc.close()
            row = {
                "name": os.path.basename(pdf),
                "pages": pages,
                "blank": blank,
                "chars": sum(len(c) for c in chunks),
                "text": "\n".join(chunks),
            }
            json.dump(row, open(cache, "w"))
        out.append(row)
    return out


def collect(volumes):
    arts = defaultdict(set)
    amends = defaultdict(set)
    scheds = defaultdict(set)
    cases = defaultdict(set)
    acts = defaultdict(set)
    bodies = defaultdict(set)
    for row in volumes:
        t = row["text"]
        n = row["name"]
        if len(t.strip()) < 5000:
            continue
        for m in ARTICLE_RE.finditer(t):
            key = norm(m.group(1))
            if valid_article(key):
                arts[key].add(n)
        for m in AMEND_RE.finditer(t):
            num = int(m.group(1))
            if 1 <= num <= 110:
                amends[num].add(n)
        for m in SCHEDULE_RE.finditer(t):
            scheds[m.group(1).lower()].add(n)
        for m in CASE_RE.finditer(t):
            key = norm(m.group(1) + " v " + m.group(2))
            if 6 <= len(key) <= 90:
                cases[key].add(n)
        for m in ACT_RE.finditer(t):
            key = norm(m.group(1)) + (" " + m.group(2) if m.group(2) else "")
            if 8 <= len(key) <= 90:
                acts[key].add(n)
        for m in BODY_RE.finditer(t):
            key = norm(m.group(1))
            if 8 <= len(key) <= 80:
                bodies[key].add(n)
    return {
        "articles": arts,
        "amendments": amends,
        "schedules": scheds,
        "cases": cases,
        "acts": acts,
        "bodies": bodies,
    }


def book_text(book_dir):
    parts = []
    for p in sorted(glob.glob(os.path.join(book_dir, "*.html"))):
        parts.append(strip_html(open(p, encoding="utf-8", errors="replace").read()))
    return norm(" ".join(parts))


STOP = {
    "the", "of", "and", "in", "on", "for", "to", "a", "an", "act", "code", "case", "court",
    "state", "states", "union", "india", "indian", "v", "vs", "versus", "others", "ors",
    "commission", "committee", "council", "board", "tribunal", "authority", "corporation",
    "bank", "national", "central", "joint", "general", "this", "that", "any", "such", "said",
    "constitutional", "amendment", "constitution", "government", "ministry", "department",
    "public", "service", "services", "high", "supreme", "district", "local", "new", "by", "at",
    "under", "with", "from", "no", "not", "as", "is", "it", "its", "his", "her", "their",
}


def distinctive(key: str):
    return [t for t in key.split() if t not in STOP and len(t) > 2 and not t.isdigit()]


def loose_present(key: str, book_norm: str) -> bool:
    """True when every distinctive token of the fact appears somewhere in the book."""
    toks = distinctive(key)
    if not toks:
        return True
    return all(t in book_norm for t in toks)


def case_present(key: str, book_norm: str) -> bool:
    """A case is carried when every distinctive token of either party is present.

    Citations are written in many shapes, "Kihoto Hollohan v Zachillhu" and
    "Kihoto Hollohan (1992)" are the same case to a reader, so one full side is
    enough. This is deliberately generous: a false present costs a missed
    register row, a false absent costs a wasted triage.
    """
    parts = [p.strip() for p in key.split(" v ")]
    if not any(distinctive(p) for p in parts):
        return True  # nothing distinctive to look for: a fragment, not a fact
    for part in parts:
        toks = distinctive(part)
        if toks and all(t in book_norm for t in toks):
            return True
    return False


def valid_article(key: str) -> bool:
    m = re.match(r"^(\d{1,3})([a-z]{0,2})$", key)
    if not m:
        return False
    return 1 <= int(m.group(1)) <= 395


def missing(shelf_map, book_norm, min_volumes=2, limit=None, loose=True):
    rows = [(k, len(v)) for k, v in shelf_map.items() if len(v) >= min_volumes]
    rows.sort(key=lambda r: (-r[1], r[0]))
    out = []
    for key, n in rows:
        needle = key if isinstance(key, str) else str(key)
        if needle and needle in book_norm:
            continue
        if loose and case_present(str(needle), book_norm):
            continue
        out.append((key, n))
        if limit and len(out) >= limit:
            break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shelf", default="polity/resource")
    ap.add_argument("--book", default="polity/book/src")
    ap.add_argument("--out", default="polity/audit/SHELF-COVERAGE-01.md")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--json", default="")
    ap.add_argument("--register", default="")
    args = ap.parse_args()

    volumes = shelf_text(args.shelf, force=args.force)
    readable = [v for v in volumes if len(v["text"].strip()) > 5000]
    blind = [v for v in volumes if len(v["text"].strip()) <= 5000]
    data = collect(volumes)
    book = book_text(args.book)

    block = {}
    loose_classes = {"cases", "acts", "bodies"}
    for cls in ("articles", "amendments", "schedules", "cases", "acts", "bodies"):
        block[cls] = missing(data[cls], book, loose=cls in loose_classes)

    summary = {
        "volumes": len(volumes),
        "readable": len(readable),
        "blind": [v["name"] for v in blind],
        "pages": sum(v["pages"] for v in volumes),
        "blank_pages": sum(v["blank"] for v in volumes),
        "classes": {
            cls: {
                "distinct": len(data[cls]),
                "in_two_or_more": sum(1 for v in data[cls].values() if len(v) >= 2),
                "missing_from_book": len(block[cls]),
            }
            for cls in block
        },
    }

    if args.register:
        rows = []
        for cls in ("articles", "amendments", "cases", "acts", "bodies"):
            for key, count in block[cls]:
                rows.append(
                    {
                        "class": cls,
                        "fact": str(key),
                        "volumes": count,
                        "status": triage(cls, key, count),
                        "where": chapter_for_article(key) if cls == "articles" else "",
                    }
                )
        order = {"owed": 0, "owed: check the substance, then print the number": 1,
                 "owed: named case": 2, "owed: named Act or Code": 3, "owed: named body": 4,
                 "covered by the amendment number": 5, "artefact: extraction fragment, check by hand": 6,
                 "not owed: foreign case, context only": 7}
        rows.sort(key=lambda r: (order.get(r["status"], 9), -r["volumes"], r["fact"]))
        lines = []
        lines.append("# Missing facts register: what the shelf carries and the book does not\n")
        lines.append("**Generated by `polity/audit/shelf_coverage.py --register`. Do not edit by hand; re-run it.**\n")
        lines.append("**This is machine triage, not a ruling.** Every row carries a first status so no row reaches a human blank. "
                     "A row is closed only when it is `printed`, `covered by the amendment number`, `artefact` after a human read, "
                     "or `not owed` with the reason on the row.\n")
        lines.append(f"**Rows: {len(rows)}. Volumes read: {len(readable)}. Volumes blind: {len(blind)}. "
                     f"Pages with no text: {sum(v['blank'] for v in volumes)}.**\n")
        counts = Counter(r["status"] for r in rows)
        lines.append("| Status | Rows |")
        lines.append("|---|---:|")
        for status, n in counts.most_common():
            lines.append(f"| {status} | {n} |")
        lines.append("\n## The rows\n")
        lines.append("| # | Class | Fact | Volumes | Where it is owed | Status |")
        lines.append("|---:|---|---|---:|---|---|")
        for i, r in enumerate(rows, 1):
            lines.append(f"| {i} | {r['class']} | {r['fact']} | {r['volumes']} | {r['where']} | {r['status']} |")
        lines.append("")
        open(args.register, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        print("register written", args.register, len(rows), "rows")

    if args.json:
        payload = {
            "summary": summary,
            "missing": {k: [[str(a), b] for a, b in v] for k, v in block.items()},
        }
        json.dump(payload, open(args.json, "w"), indent=1)

    lines = []
    w = lines.append
    w("# Shelf coverage: every fact class in the volumes against every served page\n")
    w("**Generated by `polity/audit/shelf_coverage.py`. Do not edit by hand; re-run it.**\n")
    w(f"**Shelf read: {summary['volumes']} unique volumes, {summary['pages']} pages, "
      f"{summary['blank_pages']} pages with no text.**\n")
    w(f"**Volumes with readable text: {summary['readable']}. Volumes with none: {len(blind)}** "
      f"({', '.join('`' + v['name'][:52] + '`' for v in blind)}).\n")
    w("## 1. The six classes\n")
    w("| Class | Distinct in the volumes | Carried by two or more volumes | Absent from the book |")
    w("|---|---:|---:|---:|")
    for cls, s in summary["classes"].items():
        w(f"| {cls} | {s['distinct']} | {s['in_two_or_more']} | {s['missing_from_book']} |")
    w("")
    titles = {
        "articles": "Articles of the Constitution absent from the book, carried by two or more volumes",
        "amendments": "Amendment numbers absent from the book, carried by two or more volumes",
        "schedules": "Schedules absent from the book",
        "cases": "Named cases absent from the book, carried by two or more volumes",
        "acts": "Acts and Codes absent from the book, carried by two or more volumes",
        "bodies": "Named bodies absent from the book, carried by two or more volumes",
    }
    n = 2
    for cls in ("articles", "amendments", "schedules", "cases", "acts", "bodies"):
        rows = block[cls]
        w(f"## {n}. {titles[cls]}\n")
        n += 1
        if not rows:
            w("None.\n")
            continue
        w("| Fact | Volumes carrying it |")
        w("|---|---:|")
        for key, count in rows[:120]:
            w(f"| {str(key)} | {count} |")
        if len(rows) > 120:
            w(f"| **and {len(rows) - 120} more in the JSON** |  |")
        w("")
    text = "\n".join(lines) + "\n"
    open(args.out, "w", encoding="utf-8").write(text)
    print(json.dumps(summary, indent=1))
    print("written", args.out, len(text), "bytes")


if __name__ == "__main__":
    main()
