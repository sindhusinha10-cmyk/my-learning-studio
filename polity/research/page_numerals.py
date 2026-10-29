#!/usr/bin/env python3
"""
page_numerals.py · find the numbers on a book page that no research block pays for.

Why this exists. Four pages have now been read line by line against their blocks, and
three of the four blockers were numbers, not years: 33 judges where 38 serve, a
superlative that 2013 refutes, 98 and 59 entries where the Seventh Schedule holds 100
and 61. The year scan (AUDIT-PAGES-YEARS-01.md) cannot see any of them, because none of
them is a year. This script pulls every other numeral out of the page and asks one
question of each: is this number anywhere in the research for this chapter?

A hit is a FLAG, not a verdict. Same three outcomes as the year scan: it becomes a
block, it is deleted, or it prints as "to verify" with the date of the search.

What is deliberately not counted:
  - four digit years, because the year scan owns them;
  - a number that is an article, entry, section, clause, schedule or amendment number,
    because those are citations and the citation is checked by reading, not by a string;
  - the integers 1 to 12, which are list positions far more often than they are claims.

Usage:
    python3 polity/research/page_numerals.py --report
    python3 polity/research/page_numerals.py --page polity/book/16-supreme-court.html
"""

import argparse
import glob
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BOOK = os.path.join(ROOT, "polity", "book")
PARTS = os.path.join(ROOT, "polity", "research", "PACK-01", "parts")

# A numeral, with optional decimals/thousands separators.
NUM = re.compile(r"(?<![0-9A-Za-z.])([0-9][0-9,]*(?:\.[0-9]+)?)(?![0-9])")

# Words that turn the numeral before them into a citation rather than a claim.
CITATION_BEFORE = re.compile(
    r"(article|articles|art\.|entry|entries|section|sections|clause|clauses|"
    r"schedule|schedules|amendment|amendments|list|para|paragraph|question|q\.)\s*$",
    re.I,
)

# Context kept on each side of a hit, for the report.
WINDOW = 90



WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen "
    "fourteen fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * (i + 2) for i, w in enumerate(
    "twenty thirty forty fifty sixty seventy eighty ninety".split())}
WORD_NUM = re.compile(
    r"\b((?:(?:" + "|".join(list(TENS) + list(WORDS)[1:]) + r")[\s-])*"
    r"(?:" + "|".join(list(TENS) + list(WORDS)[1:]) + r"))\b", re.I)


def words_to_digits(text):
    """Thirty three judges becomes 33 judges, so a number spelled out is still a number."""
    def conv(m):
        parts = re.split(r"[\s-]+", m.group(1).lower())
        total = 0
        for part in parts:
            if part in TENS:
                total += TENS[part]
            elif part in WORDS:
                total += WORDS[part]
        return f" {total} " if total else m.group(0)
    return WORD_NUM.sub(conv, text)


SUPERLATIVE = re.compile(
    r"\b(largest|largest ever|biggest|highest|lowest|greatest|first ever|only ever|"
    r"the first|the only|never|ever|unique|unprecedented|record|all time)\b", re.I)


def strip_tags(html, prose_only=False):
    """Page text. In prose_only mode the tables and the plates are dropped, because a
    table cell is a fragment and a plate label is a repeat: the claim is in the prose."""
    text = re.sub(r"<script.*?</script>", " ", html, flags=re.S)
    if prose_only:
        text = re.sub(r"<table.*?</table>", " ", text, flags=re.S)
        text = re.sub(r"<svg.*?</svg>", " ", text, flags=re.S)
        text = re.sub(r'<div class="grid.*?</div>', " ", text, flags=re.S)
    # the book's own furniture: contents lists, running heads, page numbers
    text = re.sub(r"<nav.*?</nav>", " ", text, flags=re.S)
    text = re.sub(r'<span class="n">.*?</span>', " ", text, flags=re.S)
    text = re.sub(r'<span class="fignum">.*?</span>', " ", text, flags=re.S)
    text = re.sub(r'<div class="runhead">.*?</div>', " ", text, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("&nbsp;", " ").replace("&amp;", "&")
    text = words_to_digits(re.sub(r"\s+", " ", text))
    return text


def normalise(token):
    """1000 separators and trailing .0 removed, so 9,47,409 matches 947409."""
    t = token.replace(",", "")
    if "." in t:
        t = t.rstrip("0").rstrip(".") or "0"
    return t


UNIT = re.compile(
    r"\s*(per cent|percent|%|crore|lakh|trillion|billion|million|kilometre|km|"
    r"judges?|seats?|entries|entry|members?|states?|days?|months?|weeks?|hours?|"
    r"languages?|schedules?|articles?|blocks?|districts?|constituencies|"
    r"votes?|electors?|candidates?|parties|part\b|commissions?|amendments?)",
    re.I,
)


UNIT_ALIASES = {
    "per cent": "percent", "%": "percent", "percent": "percent",
    "judge": "judges", "seat": "seats", "entry": "entries", "member": "members",
    "state": "states", "day": "days", "month": "months", "week": "weeks",
    "hour": "hours", "language": "languages", "schedule": "schedules",
    "article": "articles", "block": "blocks", "district": "districts",
    "vote": "votes", "elector": "electors", "candidate": "candidates",
    "party": "parties", "commission": "commissions", "amendment": "amendments",
}


def unit_key(word):
    w = word.lower().strip()
    return UNIT_ALIASES.get(w, w)


def numerals(text):
    """Yield (raw, normalised, context, kind) for every numeral worth checking.

    kind A is a quantity with a unit, the kind of number a page can be wrong about and a
    reader cannot check from the sentence. kind B is a bare integer, kept for the count
    but not for the report, because list positions and citations look identical to it.
    """
    for m in NUM.finditer(text):
        raw = m.group(1)
        before = text[max(0, m.start() - 40):m.start()]
        if CITATION_BEFORE.search(before):
            continue
        val = normalise(raw)
        if re.fullmatch(r"[0-9]{1,2}\.[0-9]{1,2}", val):
            continue
        digits = val.replace(".", "")
        if len(digits) == 4 and 1000 <= int(float(val)) <= 2100 and "." not in val:
            continue
        if "." not in val and int(val) <= 12:
            continue
        after = text[m.end():m.end() + 24]
        um = UNIT.match(after)
        kind = "A" and "A" if um else "B"
        unit = unit_key(um.group(1)) if um else ""
        ctx = text[max(0, m.start() - WINDOW):m.end() + WINDOW]
        yield raw, val, ctx, kind, unit


def chapter_of(html):
    """The chapter number, read from the station ids on the page."""
    ids = re.findall(r'id="s([0-9]+)-[0-9]+"', html)
    if not ids:
        return None
    return Counter(ids).most_common(1)[0][0]


def blocks_by_chapter():
    """Every research block, keyed by the chapter its HOME line names."""
    out = defaultdict(list)
    for path in sorted(glob.glob(os.path.join(PARTS, "part-*.md"))):
        text = open(path, encoding="utf-8").read()
        chunks = re.split(r"\n(?=### \[)", text)
        for chunk in chunks:
            # a correction block quotes the error it corrects, so it cannot be used
            # to prove the error is sourced. [X-] blocks and WRONG_IN blocks are out.
            if chunk.lstrip().startswith("### [X-") or "WRONG_IN:" in chunk:
                continue
            for ch in set(re.findall(r"HOME: ch([0-9]+) ", chunk)):
                out[ch].append(chunk)
    return out


def corpus_numerals(chunks):
    """The set of normalised numerals the research for one chapter contains."""
    found = set()
    pairs = set()
    for chunk in chunks:
        for _, val, _, _, unit in numerals(strip_tags(chunk)):
            found.add(val)
            if unit:
                pairs.add((val, unit))
        # numbers inside a block are citations too: keep them all, this is a
        # lenient test by design, because a false accusation wastes a reader's day
        for m in NUM.finditer(chunk):
            found.add(normalise(m.group(1)))
    return found, pairs


def superlatives(html, backed_text):
    """Sentences that claim a superlative the chapter's research never makes."""
    text = strip_tags(html, prose_only=True)
    out = []
    for sent in re.split(r"(?<=[.;:])\s+", text):
        m = SUPERLATIVE.search(sent)
        if not m:
            continue
        word = m.group(1).lower()
        if word in backed_text:
            continue
        out.append((word, sent.strip()))
    return out


def scan(page_path, corpora, backed_texts):
    html = open(page_path, encoding="utf-8").read()
    ch = chapter_of(html)
    if ch is None:
        return None
    backed, backed_pairs = corpora.get(ch, (set(), set()))
    hits, bare = [], 0
    for raw, val, ctx, kind, unit in numerals(strip_tags(html, prose_only=True)):
        if val in backed and (not unit or (val, unit) in backed_pairs):
            continue
        if kind == "A":
            hits.append((raw, val, ctx))
        else:
            bare += 1
    sup = superlatives(html, backed_texts.get(ch, ""))
    return ch, hits, bare, sup


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--page")
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()

    by_chapter = blocks_by_chapter()
    corpora = {ch: corpus_numerals(chunks) for ch, chunks in by_chapter.items()}
    backed_texts = {ch: " ".join(chunks).lower() for ch, chunks in by_chapter.items()}

    pages = [args.page] if args.page else sorted(glob.glob(os.path.join(polity_book(), "*.html")))
    rows = []
    for page in pages:
        if os.path.basename(page) in ("index.html", "read.html"):
            continue
        res = scan(page, corpora, backed_texts)
        if res is None:
            continue
        ch, hits, bare, sup = res
        rows.append((len(hits), ch, os.path.basename(page), hits, bare, sup))

    rows.sort(reverse=True)
    if not args.report:
        for n, ch, name, hits, bare, sup in rows:
            print(f"{n:4d}  ch{ch:<3} {name}   (+{bare} bare, {len(sup)} superlatives)")
            for raw, val, ctx in hits:
                print(f"        {raw:>12}   ...{ctx.strip()[:150]}")
        return

    total = sum(r[0] for r in rows)
    bare_total = sum(r[4] for r in rows)
    print(f"# Numbers on the pages that no block pays for\n")
    print(f"**Run.** on `{os.path.basename(ROOT)}`, by `polity/research/page_numerals.py`.\n")
    print(f"**Total.** {total} quantified claims across {len(rows)} pages, and {bare_total} bare integers beside them, which are counted and not reported.\n")
    print("| Page | Chapter | Numerals with no block |")
    print("|---|---|---:|")
    for n, ch, name, _, bare, sup in rows:
        print(f"| `{name}` | {ch} | **{n}** |")
    print("\n## The worst pages, numeral by numeral\n")
    for n, ch, name, hits, bare, sup in rows[:8]:
        print(f"### `{name}`, chapter {ch}, {n} unbacked\n")
        for raw, val, ctx in hits[:40]:
            print(f"- `{raw}`: ...{ctx.strip()[:220]}...")
        if sup:
            print(f"\n**Superlatives the research never makes ({len(sup)}).**\n")
            for word, sent in sup[:20]:
                print(f"- *{word}*: {sent[:240]}")
        print()
    missing = [r for r in rows if not r[3]]
    print(f"\n**Clean pages.** {len(missing)} of {len(rows)} carry no unbacked numeral.\n")


def polity_book():
    return BOOK


if __name__ == "__main__":
    main()
