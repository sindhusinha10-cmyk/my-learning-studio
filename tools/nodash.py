#!/usr/bin/env python3
"""Zero dash check (Second Auditor prototype).

Usage:
  python3 polity/audit/prototypes/nodash.py [PATH ...]

With no arguments, scans the four Chapter 02 production files plus the
Chapter 02 audit, work and prompt files. Reports every em dash (U+2014)
and en dash (U+2013) codepoint with file and line. Exit code 1 if any
codepoint is found, else 0. A copy of this file also lives at
tools/nodash.py so the calibration commands in the master brief run
as written.
"""
import glob
import os
import sys

DEFAULT_GLOBS = (
    "polity/02-making-of-constitution.html",
    "polity/03a-the-assembly.html",
    "polity/03b-the-charges.html",
    "polity/03c-the-legacy.html",
    "polity/audit/CH02-*.md",
    "polity/prompts/ch02-*.md",
    "polity/work/02/29-missed-facts.csv",
    "polity/work/02/30-representation-map.csv",
    "polity/work/02/31-clarity-inventory.csv",
)


def repo_root():
    here = os.path.dirname(os.path.abspath(__file__))
    # prototypes live in polity/audit/prototypes or in tools
    cand = os.path.abspath(os.path.join(here, "..", "..", ".."))
    if os.path.isdir(os.path.join(cand, "polity")):
        return cand
    cand = os.path.abspath(os.path.join(here, ".."))
    if os.path.isdir(os.path.join(cand, "polity")):
        return cand
    return os.getcwd()


def main(argv):
    root = repo_root()
    paths = argv[1:]
    if not paths:
        paths = []
        for pattern in DEFAULT_GLOBS:
            paths.extend(sorted(glob.glob(os.path.join(root, pattern))))
    total = 0
    scanned = 0
    for path in paths:
        if not os.path.isfile(path):
            continue
        scanned += 1
        text = open(path, encoding="utf-8", errors="replace").read()
        for lineno, line in enumerate(text.splitlines(), start=1):
            for col, ch in enumerate(line):
                if ch in ("\u2014", "\u2013"):
                    total += 1
                    name = "U+2014" if ch == "\u2014" else "U+2013"
                    print("%s:%d:%d %s" % (path, lineno, col + 1, name))
    print("nodash: scanned %d files, dash codepoints = %d"
          % (scanned, total))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
