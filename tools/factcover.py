#!/usr/bin/env python3
"""Fact cover. Checks that a rebuilt page keeps every fact from the page it replaces.

A fact is a year, a number, or a proper noun. Nothing may be dropped to make
prose read better, so this tool is the one that makes that rule real.

Usage:
    python tools/factcover.py old.html new.html
    python tools/factcover.py old.html new.html --list-missing

Exit 0 when every fact is retained, exit 1 when any is missing.
Text twin tables count as coverage, because the fact is still on the page.
"""
import re
import sys
import pathlib

STOP = {
    "The", "This", "That", "These", "Those", "His", "Her", "Its", "Their", "In", "On", "At",
    "By", "For", "From", "With", "And", "But", "After", "Before", "During", "When", "While",
    "He", "She", "It", "They", "First", "Second", "Third", "Fourth", "Fifth", "Sixth",
    "Part", "Chapter", "Station", "Note", "Source", "Look", "Before", "After", "Check",
    "However", "Thus", "Therefore", "Also", "Then", "There", "Where", "Which", "Who",
    "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
}


def text_of(path: pathlib.Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
    return re.sub(r"<[^>]+>", " ", raw)


def facts(txt: str) -> set:
    found = set()

    # years, and years with a range tail
    for m in re.findall(r"\b1[0-9]{3}\b", txt):
        found.add(m)

    # amounts and counts, keep the unit when present
    for m in re.findall(r"\b\d+(?:[.,]\d+)?\s?(?:crore|lakh|thousand|million|billion|percent|times)\b", txt, re.I):
        found.add(re.sub(r"\s+", " ", m.lower().strip()))

    # proper nouns, single and multi word
    for m in re.findall(r"\b[A-Z][a-zA-Z'\-]+(?:\s+[A-Z][a-zA-Z'\-]+)*", txt):
        m = re.sub(r"'s$", "", m.strip())
        head = m.split()[0]
        if head in STOP or len(head) < 3:
            continue
        found.add(m)
    return found


def norm(s: str) -> str:
    s = re.sub(r"'s", "", s)
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    old, new = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    show = "--list-missing" in sys.argv

    of, nf = facts(text_of(old)), facts(text_of(new))
    nblob = norm(text_of(new))

    kept, missing = [], []
    for f in sorted(of):
        (kept if norm(f) in nblob else missing).append(f)

    pct = len(kept) / len(of) * 100 if of else 100.0
    print(f"old: {old.name}")
    print(f"new: {new.name}")
    print(f"facts in old      {len(of)}")
    print(f"retained          {len(kept)}")
    print(f"missing           {len(missing)}")
    print(f"retention         {pct:.1f} percent")
    if missing:
        print("\nMISSING FACTS, restore these:")
        for m in (missing if show or len(missing) <= 60 else missing[:60]):
            print("   ", m)
        if not show and len(missing) > 60:
            print(f"    ... and {len(missing) - 60} more, rerun with --list-missing")
    print("\nverdict:", "PASS, every fact retained" if not missing else "FAIL, facts were dropped")
    return 0 if not missing else 1


if __name__ == "__main__":
    sys.exit(main())
