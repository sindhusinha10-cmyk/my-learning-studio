#!/usr/bin/env python3
"""Compare each chapter blueprint against the chapter actually served.

The blueprints live in `polity/blueprints/chapters/` and carry a table of what
each display holds. The served pages live on the implementor branch. When the
two disagree, the blueprint is stale and any prompt written from it describes a
book that no longer exists.

    python3 tools/blueprint_parity.py --root /tmp/p51
    python3 tools/blueprint_parity.py --root /tmp/p51 --json

Exit 0 when every blueprint matches the served book, 1 when any differs, 2 when
the index or the tree cannot be read.

A display maps to one or more page files: display 01 is served by 01a, 01b and
01c; display 03 by 03a, 03b and 03c; display 07 by 08a, 08b and 08c; display 27
by 28a to 28e; display 28 by 29a to 29e. The map below is the whole of it and is
read from the files present, not assumed.
"""
import argparse
import json
import os
import re
import sys

# built page prefix -> display number, as the book numbers them
PREFIX_TO_DISPLAY = [
    ("01a", "01"), ("01b", "01"), ("01c", "01"),
    ("02", "02"),
    ("03a", "03"), ("03b", "03"), ("03c", "03"),
    ("05", "04"), ("06", "05"), ("07", "06"),
    ("08a", "07"), ("08b", "07"), ("08c", "07"),
    ("09", "08"), ("10", "09"), ("11", "10"), ("12", "11"), ("13", "12"),
    ("14", "13"), ("15", "14"), ("16", "15"), ("17", "16"), ("18", "17"),
    ("19", "18"), ("20", "19"), ("21", "20"), ("22", "21"), ("23", "22"),
    ("24", "23"), ("25", "24"), ("26", "25"), ("27", "26"),
    ("28a", "27"), ("28b", "27"), ("28c", "27"), ("28d", "27"), ("28e", "27"),
    ("29a", "28"), ("29b", "28"), ("29c", "28"), ("29d", "28"), ("29e", "28"),
]

STATION = re.compile(r'<h2 id="([^"]+)"[^>]*data-nav=')
INDEX_ROW = re.compile(r"^\|\s*\[(\d{2})\]\(([^)]+)\)\s*\|([^|]*)\|\s*(\d+)\s*\|", re.M)
SKIP_PAGES = {"index.html", "read.html"}


def display_for(page):
    for prefix, display in PREFIX_TO_DISPLAY:
        if page.startswith(prefix):
            return display
    return None


def served_counts(root):
    book = os.path.join(root, "polity", "book")
    if not os.path.isdir(book):
        print("parity error: no polity/book under %s" % root, file=sys.stderr)
        sys.exit(2)
    counts = {}
    pages = {}
    for name in sorted(os.listdir(book)):
        if not name.endswith(".html") or name in SKIP_PAGES:
            continue
        display = display_for(name)
        if not display:
            continue
        with open(os.path.join(book, name), encoding="utf-8") as handle:
            source = handle.read()
        if "has moved" in source[:2000] and not STATION.search(source):
            continue  # a redirect stub is not a chapter
        stations = len(STATION.findall(source))
        counts[display] = counts.get(display, 0) + stations
        pages.setdefault(display, []).append(name)
    return counts, pages


def blueprint_counts(index_path):
    if not os.path.isfile(index_path):
        print("parity error: no chapter index at %s" % index_path, file=sys.stderr)
        sys.exit(2)
    with open(index_path, encoding="utf-8") as handle:
        text = handle.read()
    wanted = {}
    for display, link, title, stations in INDEX_ROW.findall(text):
        wanted[display] = {"blueprint": link, "title": title.strip(),
                           "stations": int(stations)}
    if not wanted:
        print("parity error: the index table could not be read", file=sys.stderr)
        sys.exit(2)
    return wanted


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", required=True,
                        help="a tree holding polity/book, normally an extracted implementor branch")
    parser.add_argument("--index",
                        default=os.path.join("polity", "blueprints", "chapters", "00-INDEX.md"))
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)

    served, pages = served_counts(args.root)
    wanted = blueprint_counts(args.index)

    rows = []
    for display in sorted(set(served) | set(wanted)):
        planned = wanted.get(display, {}).get("stations")
        actual = served.get(display, 0)
        delta = None if planned is None else actual - planned
        rows.append({
            "display": display,
            "blueprint_stations": planned,
            "served_stations": actual,
            "delta": delta,
            "pages": pages.get(display, []),
            "verdict": ("NO BLUEPRINT" if planned is None else
                        "MATCH" if delta == 0 else
                        "BLUEPRINT STALE" if delta > 0 else "SERVED SHORT"),
        })

    bad = [row for row in rows if row["verdict"] != "MATCH"]
    if args.as_json:
        print(json.dumps({"rows": rows, "mismatches": len(bad)}, indent=2, sort_keys=True))
    else:
        print("blueprint_parity: %d display(s), %d mismatch(es)" % (len(rows), len(bad)))
        print("%-8s %-10s %-8s %-8s %s" % ("display", "blueprint", "served", "delta", "verdict"))
        for row in rows:
            print("%-8s %-10s %-8s %-8s %s"
                  % (row["display"],
                     row["blueprint_stations"] if row["blueprint_stations"] is not None else "-",
                     row["served_stations"],
                     ("%+d" % row["delta"]) if row["delta"] is not None else "-",
                     row["verdict"]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
