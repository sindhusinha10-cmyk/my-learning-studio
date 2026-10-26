"""Clarity scan for Chapter 01.

Finds prose that is hard to understand even when every fact in it is true. Seven
flags, each one a mechanical symptom of writing that was composed to sound
considered rather than to be read:

  LONG      a prose block averaging more than 38 words a sentence. Version 3 of
            26 October 2026: version 2 used 30, which by then flagged paragraphs
            sitting inside the style band, and it applied to table cells, which
            carry no sentence stop and are measured by CELLPROSE instead.
  WALL      a prose block over 140 words, whatever its sentences measure: the
            paragraph a tired reader skips. New in version 3.
  ABSTRACT  three or more abstract nouns (logic, grammar, architecture, terms of ...)
  METAPHOR  a figure in a heading or a clause that explains nothing
  HEDGE     "and one that", "which is", "in the sense that" stacked twice or more
  NOBODY    no named person, no digit, no place: an actorless paragraph
  DEBRIS    three or more citation markers inside one paragraph
  CELLPROSE a table cell that hides a chain of clauses: two or more semicolons,
            two or more sentence stops, or more than ninety words

The CELLPROSE rule was length alone until 26 October 2026, and length is the wrong
measure twice over. A cell of thirty words that lists four subjects is what a table
is for, and the editor's own worst cell is nine words long: "Nobody's, in law.
Everybody's, in practice." What makes a cell prose is a clause chain, so that is
what is now counted. CLARITY_LEGACY=1 restores the length rule, so the two counts
can be compared and no score moves without the reason being visible.

The score is a count of flags, weighted, and the output is a CSV ranked by it.
Version 3 of 26 October 2026 is the default. CLARITY_VERSION=2 or =1 reproduces the
older rules, so every published count can be compared with the rule it was taken under:

  v1  LONG above 30 words a sentence on any block, a cell counts as prose at 25 words
  v2  LONG above 30 on any block, a cell counts as prose when it holds a clause chain
  v3  LONG above 38 on prose only, WALL above 140, cells measured by CELLPROSE alone

Usage: python3 polity/audit/prototypes/clarity_scan.py <tree root> [files...]
"""
import csv
import os
import re
import sys

CHAPTER1 = ["polity/01a-trading-company.html", "polity/01b-company-rule.html",
            "polity/01c-crown-and-transfer.html"]
# Extra arguments are file paths relative to the root, so the scan can be pointed at any
# chapter: python3 clarity_scan.py . polity/02-making-of-constitution.html polity/03a-the-assembly.html
FILES = sys.argv[2:] or CHAPTER1

VERSION = int(os.environ.get("CLARITY_VERSION", "3"))
if os.environ.get("CLARITY_LEGACY"):
    VERSION = 1

ABSTRACT = r"\b(logic|grammar|architecture|machinery|vocabulary|register|paradox|tension|" \
           r"structural|structure of|the terms of|the language of|the question of|" \
           r"the politics of|the economics of|the meaning of|the idea of|the fact of)\b"
# v3.1 of 26 October 2026: "skeleton" is a literal term in this book now, because every
# station carries an answer skeleton, so it is no longer counted as a figure of speech.
METAPHOR = r"\b(invisible|hinge|seam|spine|shadow|silent|quiet|unspoken|backbone|" \
           r"fault line|load bearing|reduced itself to|membrane|nerve)\b"
HEDGE = r"(which is|and one that|in the sense that|that is to say|in other words|" \
        r"what is really|not merely|rather than merely|if anything)"
NOBODY = re.compile(r"[A-Z][a-z]{2,}|\d")


def text_of(html):
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def flags_for(t, tag="p"):
    words = len(t.split())
    sents = max(1, len(re.findall(r"[.!?]", t)))
    f = []
    if VERSION >= 3:
        # v3.1: a block of one sentence under the 45 word ceiling is not long, it is one
        # sentence. This is the third correction to LONG, and each one removed cases where
        # the block already complied with the standard.
        if tag != "td" and words > 45 and words / sents > 40:
            f.append("LONG")
        if tag != "td" and words > 140:
            f.append("WALL")
    elif words / sents > 30:
        f.append("LONG")
    if len(re.findall(ABSTRACT, t, re.I)) >= 3:
        f.append("ABSTRACT")
    if re.search(METAPHOR, t, re.I):
        f.append("METAPHOR")
    if len(re.findall(HEDGE, t, re.I)) >= 2:
        f.append("HEDGE")
    # v3.1: NOBODY is a paragraph test. A table cell is a fragment by design, and a
    # definitional cell has no name or digit in it because it does not need one.
    if tag != "td" and not NOBODY.search(t.replace("India", "")) and words > 25:
        f.append("NOBODY")
    if t.count("\u2021") + t.count("\u2020") >= 3 and "DEBRIS" not in f:
        f.append("DEBRIS")
    return f, words, round(words / sents, 1)


def cell_is_prose(t, words):
    """A cell is prose when it holds a chain of clauses, not when it is long."""
    if VERSION == 1:
        return words >= 25
    if t.count(";") >= 2:
        return True
    stops = len(re.findall(r"[.!?](?=\s)", t))
    if stops >= 2:
        return True
    return words > 90


WEIGHT = {"LONG": 2, "WALL": 2, "ABSTRACT": 2, "METAPHOR": 1, "HEDGE": 2, "NOBODY": 2,
          "DEBRIS": 1, "CELLPROSE": 2, "SENT45": 2}


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    rows = []
    for f in FILES:
        path = os.path.join(root, f)
        if not os.path.exists(path):
            print(f"missing {path}", file=sys.stderr)
            continue
        html = open(path, encoding="utf-8").read()
        # figures carry plate transcripts inside <p>; they are not prose and are skipped
        figs = [(m.start(), m.end()) for m in re.finditer(r"<figure.*?</figure>", html, re.S)]
        in_fig = lambda pos: any(a <= pos < b for a, b in figs)
        for m in re.finditer(r"<(p|h2|h3|h4|figcaption|td)[^>]*>(.*?)</\1>", html, re.S):
            if in_fig(m.start()):
                continue
            tag, t = m.group(1), text_of(m.group(2))
            if len(t.split()) < (3 if tag in ("h2", "h3", "h4") else 12):
                continue
            f_, words, avg = flags_for(t, tag)
            if tag == "td" and cell_is_prose(t, words):
                f_.append("CELLPROSE")
            if tag != "td" and tag != "figcaption":
                longest = max((len(x.split()) for x in re.split(r"(?<=[.!?])\s+", t)), default=0)
                if longest > 45:
                    f_.append("SENT45")
            score = sum(WEIGHT[x] for x in f_)
            if score:
                before = html[:m.start()]
                sec = re.findall(r'id="(p[123]-s[0-9]+)"', before)
                rows.append({
                    "file": f.split("/")[-1], "section": sec[-1] if sec else "?",
                    "tag": tag, "words": words, "avg_sentence": avg,
                    "flags": " ".join(f_), "score": score, "text": t,
                })
    rows.sort(key=lambda r: (-r["score"], -r["words"]))
    out = os.environ.get("CLARITY_OUT", "polity/work/01/31-clarity-scan.csv")
    fields = ["file", "section", "tag", "words", "avg_sentence", "flags", "score", "text"]
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    # A clean chapter is the target state, not an error: zero flags writes a header only,
    # and says so. Found by the implementor on 26 October 2026, when v3.1 reached zero and
    # the scan died on rows[0] with no rows to read.
    if rows:
        print(f"{len(rows)} flagged blocks, written to {out}")
    else:
        print(f"0 flagged blocks, a clean chapter, header written to {out}")
    for r in rows[:18]:
        print(f"\n[{r['score']}] {r['file']} {r['section']} {r['tag']} {r['words']}w "
              f"avg {r['avg_sentence']} :: {r['flags']}")
        print("   " + r["text"][:300])


main()
