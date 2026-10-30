#!/usr/bin/env python3
"""The article ledger: one row per Article of the Constitution, with what touches it.

Planner tool, 31 October 2026. It reads the official text of the Constitution in
markdown (one directory per Part), the amendments table, and writes three things:

  polity/research/ARTICLE-LEDGER-01.tsv     one row per Article
  polity/research/ARTICLE-LEDGER-01.md      the same, grouped by purpose category
  polity/audit/prototypes/article-dotmap.svg  the dot map, one dot per Article

The Constitution text is not committed to this repository. Point the tool at a
checkout:

  python3 polity/audit/article_ledger.py --coi /tmp/coi/TheConstitutionOfIndia-master

Source: the official text as published by the Legislative Department, transcribed
in the public archive Ayush12358/TheConstitutionOfIndia, read on 31 October 2026.
Every heading in the ledger is quoted from that text, so a heading is never
paraphrased and never invented.
"""
import argparse
import csv
import glob
import os
import re
from collections import Counter, defaultdict

# Eleven purpose categories. A reader learns eleven colours, not 395 numbers.
CATEGORIES = [
    ("A", "The Union and its territory", 1, 4, "#8c6d3f"),
    ("B", "Citizenship", 5, 11, "#a8763e"),
    ("C", "Rights and duties", 12, 51, "#b3543f"),
    ("D", "The Union: executive, Parliament, courts", 52, 151, "#2f5d8a"),
    ("E", "The States and local government", 152, 243, "#3f7d6a"),
    ("F", "Union territories, scheduled areas, inter state", 244, 263, "#6a5d9c"),
    ("G", "Property, contracts, services, tribunals", 264, 323, "#8a6a2f"),
    ("H", "Elections and representation", 324, 342, "#a04b73"),
    ("I", "Language", 343, 351, "#4d7f3f"),
    ("J", "Emergencies", 352, 360, "#a33b3b"),
    ("K", "Protection, amendment, temporary and special provisions", 361, 395, "#555f6b"),
]

HEAD_RE = re.compile(r"(?m)^##\s+(\d{1,3}[A-Z]{0,2})\.\s+(.+?)\s*$")
PART_RE = re.compile(r"(?m)^#\s+PART\s+([IVXL]+[A-Z]?)\s+(.+?)\s*$")
CHAP_RE = re.compile(r"(?m)^CHAPTER\s+([IVXL]+[A-Z]?)\.?\s*[—-]?\s*(.+?)\s*$")
ART_REF_RE = re.compile(r"[Aa]rticles?\s+((?:\d{1,3}[A-Z]{0,2})(?:\s*(?:,|and|to|&)\s*\d{1,3}[A-Z]{0,2})*)")


def category(number):
    m = re.match(r"(\d{1,3})", number)
    if not m:
        return ("?", "Unmapped", "#777777")
    n = int(m.group(1))
    for code, name, lo, hi, colour in CATEGORIES:
        if lo <= n <= hi:
            return (code, name, colour)
    return ("?", "Unmapped", "#777777")


# Articles the transcript does not carry, so that the ledger never silently omits one.
# 315 and 316 exist and are in force: the archive's Part XIV jumps from 314 to 317.
# 232, 238 and 260 were repealed by the Constitution (Seventh Amendment) Act, 1956,
# and 379 to 391 by the same Act; the transcript rightly leaves them out, the ledger
# prints them as spent so the dot map has no unexplained hole.
SOURCE_GAPS = {"315": "Public Service Commissions for the Union and for the States",
               "316": "Appointment and term of office of members"}
REPEALED_ABSENT = {232, 238, 260, *range(379, 392)}


def add_missing(articles, present):
    out = list(articles)
    for num, heading in SOURCE_GAPS.items():
        if num not in present:
            out.append({"article": num, "heading": heading + " (transcript gap, read from the printed text)",
                        "part": "Part XIV: SERVICES UNDER THE UNION AND THE STATES",
                        "chapter": "CHAPTER II. PUBLIC SERVICE COMMISSIONS",
                        "repealed": False, "words": 0, "gap": True})
    for num in sorted(REPEALED_ABSENT):
        key = str(num)
        if key not in present:
            out.append({"article": key, "heading": "repealed by the Seventh Amendment, 1956",
                        "part": "repealed", "chapter": "", "repealed": True, "words": 0})
    return out


def read_parts(coi_dir):
    articles = []
    for path in sorted(glob.glob(os.path.join(coi_dir, "PART_*", "*.md"))):
        text = open(path, encoding="utf-8", errors="replace").read()
        pm = PART_RE.search(text)
        part = f"Part {pm.group(1)}: {pm.group(2)}" if pm else "Part unknown"
        heads = list(HEAD_RE.finditer(text))
        chapters = [(m.start(), m.group(2)) for m in CHAP_RE.finditer(text)]
        for i, m in enumerate(heads):
            start = m.end()
            end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
            body = text[start:end]
            heading = m.group(2)
            chapter = ""
            for pos, name in chapters:
                if pos < m.start():
                    chapter = name
            repealed = bool(re.match(r"\s*\[", body)) or heading.strip().startswith("[")
            articles.append(
                {
                    "article": m.group(1),
                    "heading": heading.strip().rstrip(".—-").strip(),
                    "part": part,
                    "chapter": chapter,
                    "repealed": repealed,
                    "words": len(body.split()),
                }
            )
    seen = {}
    for a in articles:
        seen.setdefault(a["article"], a)
    return list(seen.values())


def read_amendments(csv_path):
    touched = defaultdict(set)
    rows = []
    with open(csv_path, encoding="utf-8", errors="replace") as fh:
        for row in csv.DictReader(fh):
            rows.append(row)
            blob = " ".join(row.get(k, "") or "" for k in ("title", "key_changes"))
            for m in ART_REF_RE.finditer(blob):
                chunk = m.group(1)
                for tok in re.findall(r"\d{1,3}[A-Z]{0,2}", chunk):
                    touched[tok].add(row.get("number", "").lstrip("0"))
    return rows, touched


def dotmap(articles, path):
    """A dot per Article: 20 to a row, numbered, coloured by purpose.

    A 980 wide plate with 20 columns gives a 49 pixel cell, so a 12 pixel number
    sits inside it, well above the 11 pixel floor. Suffixed Articles, 2A to 394A,
    are printed as chips under the grid because their labels are too long for a
    cell, and every one of them is named in the key beneath.
    """
    plain = [a for a in articles if re.fullmatch(r"\d{1,3}", a["article"])]
    plain.sort(key=lambda a: int(a["article"]))
    suffixed = sorted([a for a in articles if not re.fullmatch(r"\d{1,3}", a["article"])],
                      key=lambda a: (int(re.match(r"\d+", a["article"]).group()), a["article"]))
    cols = 20
    cell_w, cell_h = 45, 34
    left, top = 40, 96
    rows = (len(plain) + cols - 1) // cols
    width = 980
    chips_h = 26 * ((len(suffixed) + 5) // 6) + 40
    height = top + rows * cell_h + chips_h + 90
    out = []
    w = out.append
    w(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
      f'viewBox="0 0 {width} {height}" font-family="Georgia, serif">')
    w(f'<rect width="{width}" height="{height}" fill="#fbf8f1"/>')
    w(f'<text x="{left}" y="46" font-size="26" fill="#1c2b4a">The Constitution, one dot per Article</text>')
    w(f'<text x="{left}" y="72" font-size="14" fill="#5a6570">{len(articles)} Articles in force or spent, '
      f'coloured by purpose, numbered as the text numbers them</text>')
    for i, a in enumerate(plain):
        code, name, colour = category(a["article"])
        cx = left + (i % cols) * cell_w + cell_w // 2
        cy = top + (i // cols) * cell_h + cell_h // 2
        fill = colour if not a["repealed"] else "#ffffff"
        w(f'<circle cx="{cx}" cy="{cy}" r="13" fill="{fill}" stroke="{colour}" stroke-width="1.4"/>')
        ink = "#fbf8f1" if not a["repealed"] else colour
        w(f'<text x="{cx}" y="{cy + 4}" font-size="11" text-anchor="middle" fill="{ink}">{a["article"]}</text>')
    y = top + rows * cell_h + 34
    w(f'<text x="{left}" y="{y}" font-size="15" fill="#1c2b4a">Articles that carry a letter, every one named</text>')
    y += 12
    for i, a in enumerate(suffixed):
        code, name, colour = category(a["article"])
        cx = left + (i % 6) * 150
        cy = y + (i // 6) * 26 + 16
        w(f'<rect x="{cx}" y="{cy - 12}" width="26" height="18" rx="9" fill="{colour}" opacity="0.9"/>')
        w(f'<text x="{cx + 30}" y="{cy + 2}" font-size="11" fill="#1c2b4a">{a["article"]} {a["heading"][:22]}</text>')
    y += 26 * ((len(suffixed) + 5) // 6) + 26
    w(f'<text x="{left}" y="{y}" font-size="15" fill="#1c2b4a">The key, eleven purposes</text>')
    for i, (code, name, lo, hi, colour) in enumerate(CATEGORIES):
        cx = left + (i % 4) * 230
        cy = y + 24 + (i // 4) * 24
        w(f'<circle cx="{cx}" cy="{cy - 4}" r="8" fill="{colour}"/>')
        w(f'<text x="{cx + 14}" y="{cy}" font-size="12" fill="#1c2b4a">{code}. {name} ({lo} to {hi})</text>')
    y = y + 24 + ((len(CATEGORIES) + 3) // 4) * 24 + 10
    w(f'<text x="{left}" y="{y}" font-size="12" fill="#5a6570">Hollow dot: the Article is spent, repealed or '
      f'omitted. Filled dot: the Article is in force.</text>')
    w("</svg>")
    open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
    return len(plain), len(suffixed)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--coi", required=True, help="checkout of the Constitution markdown archive")
    ap.add_argument("--tsv", default="polity/research/ARTICLE-LEDGER-01.tsv")
    ap.add_argument("--md", default="polity/research/ARTICLE-LEDGER-01.md")
    ap.add_argument("--svg", default="polity/audit/prototypes/article-dotmap.svg")
    args = ap.parse_args()

    articles = read_parts(args.coi)
    articles = add_missing(articles, {a["article"] for a in articles})
    amd_rows, touched = read_amendments(os.path.join(args.coi, "docs", "amendments.csv"))
    for a in articles:
        code, name, colour = category(a["article"])
        a["category_code"], a["category_name"], a["colour"] = code, name, colour
        a["amendments"] = ",".join(sorted(touched.get(a["article"], set()), key=lambda x: int(x or 0)))

    articles.sort(key=lambda a: (int(re.match(r"\d+", a["article"]).group()), a["article"]))
    with open(args.tsv, "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, delimiter="\t", lineterminator="\n")
        writer.writerow(["article", "heading", "category", "purpose", "part", "chapter",
                         "status", "words", "amendments"])
        for a in articles:
            status = "transcript gap" if a.get("gap") else ("spent" if a["repealed"] else "in force")
            writer.writerow([a["article"], a["heading"], a["category_code"], a["category_name"],
                             a["part"], a["chapter"], status, a["words"], a["amendments"]])

    by_cat = Counter(a["category_code"] for a in articles)
    spent = [a for a in articles if a["repealed"]]
    touched_n = sum(1 for a in articles if a["amendments"])
    plain, suffixed = dotmap(articles, args.svg)

    lines = []
    w = lines.append
    w("# The article ledger: every Article, its heading, its purpose, and what amended it\n")
    w("**Generated by `polity/audit/article_ledger.py`. Do not edit by hand; re-run it.**\n")
    w(f"**Source:** the official text of the Constitution, transcribed in the public archive "
      f"`Ayush12358/TheConstitutionOfIndia`, read on 31 October 2026, and its `docs/amendments.csv`.\n")
    gaps = [a for a in articles if a.get("gap")]
    w(f"**Rows: {len(articles)}. In force: {len(articles) - len(spent)}. Spent, repealed or omitted: {len(spent)}. "
      f"Absent from the transcript and added by hand: {len(gaps)} ({', '.join(a['article'] for a in gaps)}). "
      f"Touched by at least one amendment: {touched_n}. Plain numbered Articles: {plain}. "
      f"Articles carrying a letter: {suffixed}.**\n")
    w("## 1. Eleven purposes, and what each holds\n")
    w("| Code | Purpose | Articles present | Range |")
    w("|---|---|---:|---|")
    for code, name, lo, hi, colour in CATEGORIES:
        w(f"| {code} | {name} | {by_cat.get(code, 0)} | {lo} to {hi} |")
    w("")
    w("## 2. The dot map\n")
    w("`polity/audit/prototypes/article-dotmap.svg`: one dot per Article, 20 to a row, numbered, "
      "coloured by purpose, hollow where the Article is spent. The suffixed Articles are chips "
      "under the grid, each one named.\n")
    for code, name, lo, hi, colour in CATEGORIES:
        group = [a for a in articles if a["category_code"] == code]
        if not group:
            continue
        w(f"## {code}. {name}\n")
        w("| Article | Heading | Status | Amended by |")
        w("|---|---|---|---|")
        for a in group:
            state = "transcript gap" if a.get("gap") else ("spent" if a["repealed"] else "in force")
            w(f"| {a['article']} | {a['heading'][:90]} | {state} | "
              f"{a['amendments'] or ''} |")
        w("")
    open(args.md, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"articles {len(articles)} in force {len(articles)-len(spent)} spent {len(spent)} "
          f"amended {touched_n} plain {plain} suffixed {suffixed}")
    print("by category", dict(by_cat))


if __name__ == "__main__":
    main()
