#!/usr/bin/env python3
"""Chapter 02 fact probe runner (prototype, Second Auditor).

Usage:
  python3 polity/audit/prototypes/missed_facts.py [ROOT] [--register CSV]

Reads the probe register (default: ROOT/polity/work/02/29-missed-facts.csv)
with columns: id, category, fact, canonical_source, regex, status.
For every row the regex is run over the visible text of <main> in the four
Chapter 02 production files (tags stripped, whitespace normalised,
case insensitive unless the pattern says otherwise).

Status rule (mechanical proxy, to be read with the audit narrative):
  0 hits  : Absent
  1 hit   : Thin
  2+ hits : Worked

The patterns are written tight (a name plus its date, number or mechanism
inside one match window), so a passing mention does not count as taught.
"""
import csv
import html
import os
import re
import sys

CH02_FILES = (
    "polity/02-making-of-constitution.html",
    "polity/03a-the-assembly.html",
    "polity/03b-the-charges.html",
    "polity/03c-the-legacy.html",
)


def visible_main(path):
    raw = open(path, encoding="utf-8").read()
    m = re.search(r"<main[^>]*>(.*)</main>", raw, flags=re.S | re.I)
    body = m.group(1) if m else raw
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body,
                  flags=re.S | re.I)
    body = re.sub(r"<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", html.unescape(body))


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    register = None
    if "--register" in argv:
        register = argv[argv.index("--register") + 1]
    if args:
        root = args[0]
    else:
        root = os.path.abspath(os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
    if not register:
        register = os.path.join(root, "polity", "work", "02",
                                "29-missed-facts.csv")
    corpus_parts = []
    per_file = {}
    for rel in CH02_FILES:
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            print("MISSING: " + rel)
            continue
        text = visible_main(path)
        per_file[rel] = text
        corpus_parts.append(text)
    corpus = " \n ".join(corpus_parts)

    rows = []
    with open(register, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rows.append(row)
    counts = {"Absent": 0, "Thin": 0, "Worked": 0, "ERROR": 0}
    by_cat = {}
    detail = []
    for row in rows:
        pat = row.get("regex", "")
        try:
            hits = len(re.findall(pat, corpus, flags=re.I))
        except re.error as exc:
            counts["ERROR"] += 1
            detail.append((row["id"], row["category"], "ERROR", 0, str(exc)))
            continue
        status = "Absent" if hits == 0 else ("Thin" if hits == 1
                                              else "Worked")
        counts[status] += 1
        cat = row["category"]
        slot = by_cat.setdefault(cat, {"Absent": 0, "Thin": 0, "Worked": 0})
        slot[status] += 1
        detail.append((row["id"], cat, status, hits, row.get("status", "")))
    print("Chapter 02 fact probe")
    print("Root: " + root)
    print("Register: " + register + " (" + str(len(rows)) + " probes)")
    print("Absent=%d Thin=%d Worked=%d ERROR=%d"
          % (counts["Absent"], counts["Thin"], counts["Worked"],
             counts["ERROR"]))
    print("Missing or thin (Absent + Thin) = %d of %d"
          % (counts["Absent"] + counts["Thin"], len(rows)))
    for cat in sorted(by_cat):
        s = by_cat[cat]
        print("  %s: Absent=%d Thin=%d Worked=%d"
              % (cat, s["Absent"], s["Thin"], s["Worked"]))
    mism = [d for d in detail if d[4] and d[4] != d[2]]
    if mism:
        print("Rows whose stored status differs from this run: %d"
              % len(mism))
        for d in mism[:20]:
            print("  %s stored=%s run=%s hits=%d" % (d[0], d[4], d[2], d[3]))
    if "--detail" in argv:
        for d in detail:
            print("%s %s %s hits=%d" % (d[0], d[1], d[2], d[3]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
