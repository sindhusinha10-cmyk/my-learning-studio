#!/usr/bin/env python3
"""Pull text out of the reference PDFs in polity/resource/ so a contributor
can quote a source exactly instead of paraphrasing from memory.

Usage
-----
    python3 tools/pull_source.py --list
    python3 tools/pull_source.py laxmikanth --pages 30-45
    python3 tools/pull_source.py laxmikanth --find "Basic Structure"
    python3 tools/pull_source.py laxmikanth --find "Basic Structure" --show 4
    python3 tools/pull_source.py pt365 --find "Panchayats (Extension"

`--pages` prints a page range; `--find` prints every page on which a phrase
occurs (case-insensitive), with the page's index so it can be fed back into
`--pages`. `--show N` prints N pages of context after each hit.

Requires pypdf:  python3 -m venv /tmp/v && /tmp/v/bin/pip install pypdf
"""
import argparse
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                    'polity', 'resource')

# short name → filename. Short names are what the docs refer to.
ALIASES = {
    'laxmikanth': 'Laxmikant 8th edition*.pdf',
    'laxmikanth-alt': 'Indian Polity  8e*.pdf',
    'vision2021': 'Vision Polity 2021*.pdf',
    'vision-pt365': 'VISION IAS PT-365*.pdf',
    'pmf': 'UPSC Prelims 2026 Magnum*.pdf',
    'onlyias1': 'SAMPOORNA INDIAN POLITY AND CONSTITUTION 1*.pdf',
    'onlyias2': 'SAMPOORNA INDIAN POLITY AND CONSTITUTION 2*.pdf',
    'basu': 'Introduction to the Constitution of India by D D Basu*.pdf',
    'jnpandey': 'JN Pandey*.pdf',
    'manuj': 'Polity Notes Manuj Jindal*.pdf',
    'aks': 'Indian Polity Quick Revision*.pdf',
    'iasnetwork': 'INDIAN POLITY SHORT NOTES*.pdf',
}


def resolve(short):
    if short in ALIASES:
        hits = glob.glob(os.path.join(ROOT, ALIASES[short]))
        if not hits:
            sys.exit(f'no file matches {ALIASES[short]!r} in {ROOT}')
        return hits[0]
    direct = os.path.join(ROOT, short)
    if os.path.exists(direct):
        return direct
    sys.exit(f'unknown source {short!r}; try --list')


def reader(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit('pypdf missing: python3 -m venv /tmp/v && '
                 '/tmp/v/bin/pip install pypdf')
    return PdfReader(path)


def page_text(rdr, index):
    """Extracted text of a 0-based page, or '' for an image-only page."""
    try:
        return rdr.pages[index].extract_text() or ''
    except Exception:
        return ''


def parse_range(spec):
    out = []
    for part in spec.split(','):
        part = part.strip()
        if '-' in part:
            a, b = part.split('-', 1)
            out.extend(range(int(a), int(b) + 1))
        elif part:
            out.append(int(part))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source', nargs='?')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--pages')
    ap.add_argument('--find')
    ap.add_argument('--show', type=int, default=0)
    ap.add_argument('--max', type=int, default=4000,
                    help='characters printed per page (0 = no limit)')
    args = ap.parse_args()

    if args.list or not args.source:
        for short, pattern in sorted(ALIASES.items()):
            hits = glob.glob(os.path.join(ROOT, pattern))
            name = os.path.basename(hits[0]) if hits else ' -  missing  - '
            print(f'{short:16s} {name}')
        return

    path = resolve(args.source)
    rdr = reader(path)
    n = len(rdr.pages)

    def dump(index):
        text = page_text(rdr, index)
        if args.max:
            text = text[:args.max]
        print(f'\n===== page {index} of {n} =====\n{text.rstrip()}')

    if args.find:
        needle = re.compile(args.find, re.I)
        hits = [i for i in range(n) if needle.search(page_text(rdr, i))]
        print(f'{len(hits)} hit(s) in {os.path.basename(path)} ({n} pages):',
              ', '.join(map(str, hits[:40])) or ' - ')
        for i in hits[:args.show]:
            dump(i)
        return

    if args.pages:
        for i in parse_range(args.pages):
            if 0 <= i < n:
                dump(i)
        return

    sys.exit('give --pages or --find')


if __name__ == '__main__':
    main()
