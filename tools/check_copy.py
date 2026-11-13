#!/usr/bin/env python3
"""Copy gate: no line in a served page may talk about the page.

The page that carried "1773, a man and a room" said, under the title,

    The pair a station uses when the statute is decided by people: the
    character card, then the scene. Sixty seconds to read, forty five to
    redraw.

That sentence gives the reader a production device, a time budget and an
instruction, and no person, no place, no Act and no consequence. A reader who
meets the book there learns nothing about 1773. The same failure has a second
shape: a plate that names a man and then draws an emblem in place of a face,
labelled "a seal, not a face", which tells the reader that something is missing
instead of showing him what is not.

So the rule is mechanical where it can be, and it is checked here. Visible text
of a page, and the alt and aria-label of every figure, may not carry:

    a second count           "sixty seconds", "forty five to redraw"
    a component name         "character card", "the scene", "the pair"
    a place in the works     "a station", "this page", "out of this page"
    an address to the reader "you will", "the reader", "turn to"
    an apology for a picture "a seal, not a face", "no portrait is drawn"

Every hit prints with its file, the line number and the sentence, because the
repair is a new sentence written by a person, never a deletion.

Two modes:

    python3 tools/check_copy.py                    # the book surfaces
    python3 tools/check_copy.py --json             # the same as a report
    python3 tools/check_copy.py /tmp/i40/polity    # any tree, for a fixture

Exit 0 when nothing is found, 1 when anything is, 2 when there was nothing to
scan. Comments are not scanned: an instruction to the build inside a comment is
not a line the reader reads.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))

# What the reader sees, as opposed to what the build reads.
SKIP_DIRS = {'assets', 'img', 'fonts', 'preview', 'lab', 'archive', 'resource', 'node_modules', '.git'}

TOKENS = [
    (r'\b\d+\s*seconds?\b', 'a second count'),
    (r'to redraw', 'an instruction to redraw'),
    (r'\bminutes? to read\b', 'a reading time'),
    (r'character card', 'a component name'),
    (r'the pair a station', 'a component name'),
    (r'\ba station\b', 'a place in the works'),
    (r'out of this page', 'a place in the works'),
    (r'\bthis page\b', 'a place in the works'),
    (r'\byou will\b', 'an address to the reader'),
    (r'\bthe reader\b', 'an address to the reader'),
    (r'\bturn to\b', 'an address to the reader'),
    (r'a seal, not a face', 'an apology for a picture'),
    (r'no portrait is drawn', 'an apology for a picture'),
    (r'details indicative', 'an apology for a picture, which is allowed only for a reconstruction and is checked by hand'),
]
PATTERNS = [(re.compile(p, re.I), why) for p, why in TOKENS]

TAG = re.compile(r'<[^>]+>')
DROP = re.compile(r'<(script|style)\b.*?</\1>', re.S | re.I)
ATTR = re.compile(r'\b(?:alt|aria-label)="([^"]*)"', re.I)
COMMENT = re.compile(r'<!--.*?-->', re.S)


def visible(text):
    """The text a reader sees, in order, one line per source line."""
    text = DROP.sub(' ', text)
    text = COMMENT.sub(' ', text)
    out = []
    for raw in text.splitlines():
        line = TAG.sub(' ', raw)
        if line.strip():
            out.append(line)
    return out


def scan_text(path, label, text):
    hits = []
    lines = visible(text)
    for n, line in enumerate(lines, 1):
        for pat, why in PATTERNS:
            m = pat.search(line)
            if m and why.startswith('an apology for a picture, which is allowed'):
                continue
            if m:
                hits.append({'file': label, 'line': n, 'why': why,
                             'found': m.group(0), 'text': ' '.join(line.split())[:240]})
    for m in ATTR.finditer(text):
        for pat, why in PATTERNS:
            g = pat.search(m.group(1))
            if g:
                hits.append({'file': label, 'line': 0, 'why': why + ' (alt or aria label)',
                             'found': g.group(0), 'text': ' '.join(m.group(1).split())[:240]})
    return hits


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith('.')]
        for fn in sorted(filenames):
            if fn.endswith(('.html', '.svg')):
                yield os.path.join(dirpath, fn)


def main(argv):
    as_json = '--json' in argv
    roots = [a for a in argv[1:] if not a.startswith('-')]
    if not roots:
        page_dir = os.path.join(ROOT, 'polity', 'book', 'src')
        roots = [page_dir if os.path.isdir(page_dir) else os.path.join(ROOT, 'polity')]
    hits, scanned = [], 0
    for r in roots:
        r = os.path.abspath(r)
        for path in walk(r):
            with open(path, encoding='utf-8', errors='replace') as fh:
                text = fh.read()
            scanned += 1
            hits.extend(scan_text(path, os.path.relpath(path, r), text))
    if as_json:
        print(json.dumps({'scanned': scanned, 'hits': hits}, ensure_ascii=False, indent=1))
    else:
        for h in hits:
            print('%s:%s  %s  [%s]  %s' % (h['file'], h['line'], h['why'], h['found'], h['text']))
        print('\n%d file(s) scanned, %d line(s) that talk about the page.' % (scanned, len(hits)))
    if scanned == 0:
        print('nothing to scan', file=sys.stderr)
        return 2
    return 1 if hits else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
