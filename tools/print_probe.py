#!/usr/bin/env python3
"""Probe what a printed page carries, from the built page itself.

A closed <details> prints its summary and nothing else. An open one prints its
content. This walks the built HTML and reports, per page, the words on screen,
the words on paper, and the words that a paper copy would lose.

It is a markup and stylesheet probe, not a browser: it does not lay out type.
Its job is to catch the state the auditor returned in R52, where 61 disclosures
were shut and the paper copy held no answers at all.

    python3 tools/print_probe.py --book polity/book --page 29c-mains-models.html
    python3 tools/print_probe.py --book polity/book            exit 1 if any page
                                                              loses text to a
                                                              closed disclosure

Exit 0 when no closed disclosure holds text, 1 when one does, 2 when the page
cannot be read.
"""
import argparse
import os
import re
import sys

DETAILS = re.compile(r"<details\b([^>]*)>", re.I)
WITHHELD = re.compile(r'data-print\s*=\s*"?\s*withheld', re.I)
COMMENT = re.compile(r"<!--.*?-->", re.S)
SCRIPT = re.compile(r"<script\b.*?</script>", re.S | re.I)
STYLE = re.compile(r"<style\b.*?</style>", re.S | re.I)
TAG = re.compile(r"<[^>]+>")
PRINT_HIDE = re.compile(r"@media\s+print\s*\{(?:[^{}]|\{[^{}]*\})*?"
                        r"(?:details|\.fm-body|\.note)[^{}]*\{[^}]*display\s*:\s*none",
                        re.I | re.S)


def words(text):
    return len(TAG.sub(" ", text).split())


def split_blocks(html):
    """Yield (tag, inner) for each top level element, keeping nesting intact."""
    depth = 0
    start = None
    tag = None
    for m in re.finditer(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>", html):
        closing, name, selfclose = m.group(1), m.group(2).lower(), m.group(3)
        if name in ("br", "img", "meta", "link", "input", "hr") or selfclose:
            continue
        if not closing:
            if depth == 0:
                start, tag = m.end(), name
            depth += 1
        elif depth:
            depth -= 1
            if depth == 0 and start is not None:
                yield tag, html[start:m.start()]
                start = None


def paper_words(html, withheld_out=None):
    """Words that survive a print, walking each details block at this level."""
    total = 0
    pos = 0
    for m in DETAILS.finditer(html):
        if m.start() < pos:
            continue
        total += words(html[pos:m.start()])
        depth = 1
        end = None
        for t in re.finditer(r"<(/?)details\b[^>]*>", html[m.end():], re.I):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                end = m.end() + t.start()
                break
        if end is None:
            end = len(html)
        inner = html[m.end():end]
        summary = re.search(r"<summary\b.*?</summary>", inner, re.S | re.I)
        shown = summary.group(0) if summary else ""
        body = inner[:summary.start()] + inner[summary.end():] if summary else inner
        opened = re.search(r"\bopen\b", m.group(1))
        withheld = WITHHELD.search(m.group(1))
        total += words(shown)
        pos = end + len("</details>")
        if withheld:
            if withheld_out is not None:
                withheld_out[0] += words(body)
            continue
        if opened:
            total += paper_words(body)
    total += words(html[pos:])
    return total


def probe(path):
    with open(path, encoding="utf-8") as handle:
        html = handle.read()
    html = SCRIPT.sub(" ", STYLE.sub(" ", COMMENT.sub(" ", html)))
    on_screen = words(html)
    held = [0]
    on_paper = paper_words(html, held)
    return on_screen, on_paper, held[0], on_screen - on_paper - held[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--book", required=True)
    ap.add_argument("--page")
    args = ap.parse_args()
    if args.page:
        files = [args.page]
    else:
        files = sorted(f for f in os.listdir(args.book) if f.endswith(".html"))
    fails = 0
    print("%-40s %9s %9s %9s %9s" % ("page", "on screen", "on paper", "withheld", "lost"))
    for name in files:
        path = os.path.join(args.book, name)
        if not os.path.exists(path):
            print("print_probe: cannot read %s" % path)
            return 2
        screen, paper, held, lost = probe(path)
        flag = ""
        if lost > 0:
            fails += 1
            flag = "  closed disclosure holds %d words" % lost
        print("%-40s %9d %9d %9d %9d%s" % (name, screen, paper, held, lost, flag))
    if fails:
        print("print_probe: %d page(s) lose text to a closed disclosure" % fails)
        return 1
    print("print_probe: every page carries its text to paper, but for what a page declares withheld")
    return 0


if __name__ == "__main__":
    sys.exit(main())
