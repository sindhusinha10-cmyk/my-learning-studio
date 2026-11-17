#!/usr/bin/env python3
"""Census the built Polity book surface against the remediation contract.

This is the acceptance command family for the Polity remediation work units
P-U-01 to P-U-08. It reads built pages only. It never reads source fragments,
never reads asset files that are not served, and never edits anything.

Every check has a code. Each check has a threshold that can be set on the
command line, so the same tool proves a defect on a seeded fixture and proves
the cure on a repaired tree. The tool exits 1 when any check is over its
threshold, 0 when every check is within it, and 2 when the tree cannot be
read. An exit code of 0 therefore means something, which is the point of it.

Checks:

  SV01  station sections with no figure, table or image
  DV01  station IDs repeated on one page
  LS01  pages over a word floor that carry no list
  PW01  pages over a word ceiling
  IX01  pages carrying no interactive element
  RF01  distinct rasters served across the book
  QP01  examination items carrying no provenance label
  FC01  chapters carrying no fact or myth block
  MD01  facsimile diagrams carrying fewer than the label floor
  SC01  scene figures that break the overlay contract

Usage:

  python3 tools/census_built_surface.py --root polity/book
  python3 tools/census_built_surface.py --root polity/book --check SV01 --json
  python3 tools/census_built_surface.py --root polity/book --list-thresholds
"""
import argparse
import json
import os
import re
import sys

# Pages that duplicate or index the chapters rather than being chapters.
NON_CHAPTER = {"index.html", "read.html"}

# Pages that carry generated examination apparatus rather than teaching.
BACK_MATTER = re.compile(r"^(28|29)")

# A station heading is any h2 carrying data-nav. The book uses five ID
# families: s2-1, p3-s7, s3a-0, s3b-4, s3c-11. Matching only the first family
# skipped 110 stations on six chapters, which is the failure this tool exists
# to catch, so the pattern is the heading's own anchor and nothing narrower.
STATION_HEADING = re.compile(r'<h2 id="([^"]+)"[^>]*data-nav="([^"]*)"')
STATION_AFTER_ID = re.compile(r'<h2 id="([^"]+)"[^>]*data-nav=')

STYLE_OR_SCRIPT = re.compile(r"<style.*?</style>|<script.*?</script>", re.S | re.I)
TAG = re.compile(r"<[^>]+>")

VISUAL = re.compile(r"<figure|<table|<img", re.I)
LIST = re.compile(r"<ul|<ol|<dl", re.I)
INTERACTIVE = re.compile(
    r"<details|<button|<summary|<canvas|<iframe|aria-expanded|\bonclick=", re.I
)

QUESTION_ID = re.compile(r"\bP-[UM]-\d{3}\b")
PROVENANCE = re.compile(r"\bPYQ_OFFICIAL\b|\bMODEL\b|\bPYQ\b|\bMODEL_ITEM\b")

FACT_BLOCK = re.compile(r'class="[^"]*fact|class="[^"]*myth|\bMYTH\b|\bFACT CHECK\b', re.I)

TEXT_LABEL = re.compile(r"<text\b", re.I)
RASTER_SRC = re.compile(r'<img[^>]*src="([^"]+)"', re.I)

APPARATUS = re.compile(
    r"^(the card|current affairs|questions|mains|the exam lens|sources)$", re.I)

SCENE_FIGURE = re.compile(r'<figure class="[^"]*\bscene\b[^"]*"[^>]*>', re.I)
FIGURE_BLOCK = re.compile(r"<figure\b.*?</figure>", re.S | re.I)
SVG_BLOCK = re.compile(r"<svg\b.*?</svg>", re.S | re.I)

DEFAULTS = {
    "station_silent_max": 0,
    "station_min_words": 120,
    "list_min_words": 4000,
    "page_max_words": 20000,
    "interactive_min_pages": None,  # None means every page must carry one
    "raster_pages_min": None,       # None means every chapter must serve one
    "mains_labels_min": 6,
    "scene_facts_min": 3,
}


def strip_words(fragment):
    text = TAG.sub(" ", STYLE_OR_SCRIPT.sub(" ", fragment))
    return len(text.split())


class CensusError(Exception):
    """A tree the census cannot read. Exits 2, because that is not a pass."""


def read_pages(root):
    pages = {}
    if not os.path.isdir(root):
        raise CensusError("root is not a directory: %s" % root)
    for name in sorted(os.listdir(root)):
        if not name.endswith(".html") or name in NON_CHAPTER:
            continue
        with open(os.path.join(root, name), encoding="utf-8") as handle:
            pages[name] = handle.read()
    if not pages:
        raise CensusError("no built pages under %s" % root)
    return pages


def station_sections(source):
    """Yield (station_id, nav, section_html) for every station heading."""
    marks = list(STATION_HEADING.finditer(source))
    for index, match in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(source)
        yield match.group(1), match.group(2), source[match.start():end]


def chapter_pages(pages):
    return {name: src for name, src in pages.items() if not BACK_MATTER.match(name)}


def check_sv01(pages, thresholds):
    findings = []
    floor = thresholds["station_min_words"]
    for name, source in sorted(pages.items()):
        for station_id, nav, section in station_sections(source):
            if APPARATUS.match(nav.strip()):
                continue
            if strip_words(section) < floor:
                continue
            if not VISUAL.search(section):
                findings.append({
                    "code": "SV01", "page": name, "station": station_id,
                    "detail": "station section carries no figure, table or image",
                    "words": strip_words(section), "nav": nav,
                })
    limit = thresholds["station_silent_max"]
    return findings, len(findings) <= limit


def check_dv01(pages, thresholds):
    findings = []
    for name, source in sorted(pages.items()):
        seen = {}
        for match in STATION_AFTER_ID.finditer(source):
            seen[match.group(1)] = seen.get(match.group(1), 0) + 1
        for station_id, count in sorted(seen.items()):
            if count > 1:
                findings.append({
                    "code": "DV01", "page": name, "station": station_id,
                    "detail": "station ID appears %d times on the page" % count,
                    "words": 0, "nav": "",
                })
    return findings, not findings


def check_ls01(pages, thresholds):
    findings = []
    floor = thresholds["list_min_words"]
    for name, source in sorted(pages.items()):
        words = strip_words(source)
        if words > floor and not LIST.search(source):
            findings.append({
                "code": "LS01", "page": name, "station": "",
                "detail": "page over the word floor carries no list markup",
                "words": words, "nav": "",
            })
    return findings, not findings


def check_pw01(pages, thresholds):
    findings = []
    ceiling = thresholds["page_max_words"]
    for name, source in sorted(pages.items()):
        words = strip_words(source)
        if words > ceiling:
            findings.append({
                "code": "PW01", "page": name, "station": "",
                "detail": "page over the word ceiling",
                "words": words, "nav": "",
            })
    return findings, not findings


def check_ix01(pages, thresholds):
    findings = []
    for name, source in sorted(pages.items()):
        if not INTERACTIVE.search(source):
            findings.append({
                "code": "IX01", "page": name, "station": "",
                "detail": "page carries no interactive element",
                "words": strip_words(source), "nav": "",
            })
    need = thresholds["interactive_min_pages"]
    if need is None:
        return findings, not findings
    with_element = len(pages) - len(findings)
    return findings, with_element >= need


def check_rf01(pages, thresholds):
    served = {}
    for name, source in sorted(pages.items()):
        for src in RASTER_SRC.findall(source):
            served.setdefault(src, set()).add(name)
    pages_with = {page for pageset in served.values() for page in pageset}
    findings = []
    for name in sorted(chapter_pages(pages)):
        if name not in pages_with:
            findings.append({
                "code": "RF01", "page": name, "station": "",
                "detail": "chapter page serves no raster",
                "words": strip_words(pages[name]), "nav": "",
            })
    need = thresholds["raster_pages_min"]
    ok = not findings if need is None else len(pages_with) >= need
    return findings, ok, {"distinct_rasters": len(served), "pages_with_raster": len(pages_with)}


def check_qp01(pages, thresholds):
    findings = []
    seen = 0
    unique = set()
    for name, source in sorted(pages.items()):
        if not BACK_MATTER.match(name):
            continue
        for row in re.findall(r"<tr\b.*?</tr>", source, re.S | re.I):
            for item_id in set(QUESTION_ID.findall(row)):
                seen += 1
                unique.add(item_id)
                if not PROVENANCE.search(row):
                    findings.append({
                        "code": "QP01", "page": name, "station": item_id,
                        "detail": "examination item carries no provenance label",
                        "words": 0, "nav": "",
                    })
    return findings, not findings, {"items_seen": seen, "unique_items": len(unique)}


def check_fc01(pages, thresholds):
    findings = []
    for name, source in sorted(chapter_pages(pages).items()):
        if not FACT_BLOCK.search(source):
            findings.append({
                "code": "FC01", "page": name, "station": "",
                "detail": "chapter carries no fact or myth block",
                "words": strip_words(source), "nav": "",
            })
    return findings, not findings


def check_md01(pages, thresholds):
    findings = []
    floor = thresholds["mains_labels_min"]
    seen = 0
    for name, source in sorted(pages.items()):
        if not BACK_MATTER.match(name):
            continue
        blocks = FIGURE_BLOCK.findall(source)
        blocks.extend(SVG_BLOCK.findall(source))
        for block in blocks:
            labels = len(TEXT_LABEL.findall(block))
            if labels < floor:
                seen += 1
                findings.append({
                    "code": "MD01", "page": name, "station": "",
                    "detail": "facsimile diagram carries %d text labels, floor is %d"
                              % (labels, floor),
                    "words": labels, "nav": "",
                })
    return findings, not findings, {"diagrams_below_floor": seen}


def check_sc01(pages, thresholds):
    findings = []
    need = thresholds["scene_facts_min"]
    seen = 0
    for name, source in sorted(pages.items()):
        for block in FIGURE_BLOCK.findall(source):
            if not re.search(r'class="[^"]*\bscene\b', block, re.I):
                continue
            seen += 1
            problems = []
            if "<img" not in block.lower():
                problems.append("no raster base layer")
            if not re.search(r'<svg[^>]*class="[^"]*\bannot\b', block, re.I):
                problems.append("no annotation svg")
            legend = re.search(r'<ol[^>]*class="[^"]*\blegend\b[^"]*"[^>]*>(.*?)</ol>',
                               block, re.S | re.I)
            facts = len(re.findall(r"<li\b", legend.group(1))) if legend else 0
            if facts < need:
                problems.append("legend carries %d facts, floor is %d" % (facts, need))
            if problems:
                findings.append({
                    "code": "SC01", "page": name, "station": "",
                    "detail": "; ".join(problems), "words": facts, "nav": "",
                })
    return findings, not findings, {"scene_figures": seen}


def run(root, thresholds, only=None):
    pages = read_pages(root)
    results = {}
    extra = {}
    for code, fn in [
        ("SV01", check_sv01), ("DV01", check_dv01), ("LS01", check_ls01), ("PW01", check_pw01),
        ("IX01", check_ix01), ("RF01", check_rf01), ("QP01", check_qp01),
        ("FC01", check_fc01), ("MD01", check_md01), ("SC01", check_sc01),
    ]:
        if only and only != code:
            continue
        out = fn(pages, thresholds)
        findings, ok = out[0], out[1]
        if len(out) > 2:
            extra[code] = out[2]
        results[code] = {"ok": ok, "findings": findings}
    return pages, results, extra


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=os.path.join("polity", "book"))
    parser.add_argument("--check", default=None)
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--list-thresholds", action="store_true")
    parser.add_argument("--max-report", type=int, default=12)
    for key, value in DEFAULTS.items():
        parser.add_argument("--%s" % key.replace("_", "-"), type=int, default=value,
                            dest=key)
    args = parser.parse_args(argv)

    if args.list_thresholds:
        for key in DEFAULTS:
            print("%-24s %s" % (key, getattr(args, key)))
        return 0

    thresholds = {key: getattr(args, key) for key in DEFAULTS}
    try:
        pages, results, extra = run(args.root, thresholds, args.check)
    except CensusError as error:
        print("census_built_surface: cannot read tree: %s" % error, file=sys.stderr)
        return 2

    if args.as_json:
        payload = {
            "root": args.root,
            "pages": len(pages),
            "checks": {code: {"ok": value["ok"], "findings": value["findings"]}
                       for code, value in results.items()},
            "extra": extra,
        }
        print(json.dumps(payload, indent=2, sort_keys=True))
    else:
        print("census_built_surface: root=%s pages=%d" % (args.root, len(pages)))
        for code in sorted(results):
            value = results[code]
            mark = "OK" if value["ok"] else "FAIL"
            print("%s %s findings=%d" % (mark, code, len(value["findings"])))
            if code in extra:
                print("     %s" % ", ".join("%s=%s" % item for item in sorted(extra[code].items())))
            for finding in value["findings"][:args.max_report]:
                where = finding["station"] or finding["page"]
                print("     %-34s %-26s %s" % (finding["page"], where, finding["detail"]))
            hidden = len(value["findings"]) - args.max_report
            if hidden > 0:
                print("     ... %d more %s findings" % (hidden, code))
        failed = [code for code in sorted(results) if not results[code]["ok"]]
        print("census_built_surface: %d check(s) failed: %s"
              % (len(failed), " ".join(failed) if failed else "none"))
    return 1 if any(not value["ok"] for value in results.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
