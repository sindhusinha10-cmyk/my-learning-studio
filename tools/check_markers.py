#!/usr/bin/env python3
"""Fail if a figure marker survives into a built page.

A page in `polity/book/` is built, not authored. Its source in
`polity/book/src/` carries markers of three kinds, and the build resolves each
of them into a figure:

    <!--FIG:name-->     a diagram from tools/figures_all.py
    <!--SCENE:name-->   a generated picture
    <!--PLATE:name-->   a scene plate from tools/plates.py

A marker that is still in the built page is a picture the reader does not get.
Until this tool existed, nothing looked for one: `build_book.py` resolved FIG
and SCENE, copied PLATE through untouched, and its own leftover test asked only
about SCENE and FIG. Eight PLATE markers sat in three built pages for two days,
each one a picture missing from the book and no gate saying so.

    python3 tools/check_markers.py             # every built page, exit 1 on a marker
    python3 tools/check_markers.py --selftest  # prove the rule on a page built to trip it

The tool reads only `polity/book/*.html`, the pages a reader can open. It does
not read the sources, because a marker in a source is correct: it is the thing
the build is meant to resolve.
"""

import argparse
import glob
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(HERE, '..', 'polity', 'book')

# The three markers the build knows. STORY is not one of them: no source in the
# book carries it, so a rule about it would be a rule about nothing.
KINDS = ('FIG', 'SCENE', 'PLATE')
PAT = re.compile(r'<!--(' + '|'.join(KINDS) + r'):([^>]{0,80})-->')


def scan(book=BOOK):
    """Every surviving marker, as (page, line, kind, marker).

    The line number is the line in the built page, so the report points a
    reader at the file they can open rather than at the source that fed it.
    """
    findings = []
    for path in sorted(glob.glob(os.path.join(book, '*.html'))):
        page = os.path.basename(path)
        with open(path, encoding='utf-8') as fh:
            for n, line in enumerate(fh, 1):
                for m in PAT.finditer(line):
                    findings.append((page, n, m.group(1), m.group(0)))
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--book', default=BOOK)
    ap.add_argument('--selftest', action='store_true',
                    help='prove the rule on a page built to trip it')
    ap.add_argument('--quiet', action='store_true')
    a = ap.parse_args()

    if a.selftest:
        with tempfile.TemporaryDirectory() as td:
            open(os.path.join(td, 'clean.html'), 'w').write(
                '<figure class="fig"><svg></svg></figure>\n'
                '<!-- a note that names FIG: and PLATE: in prose is not a marker -->\n')
            open(os.path.join(td, 'dirty.html'), 'w').write(
                '<p>one</p>\n'
                '<p>two</p>\n<!--FIG:ch01-machine-->\n'
                '<!--SCENE:01-p04-buxar-->\n<!--PLATE:Plassey-->\n')
            found = scan(td)
            for page, line, kind, marker in found:
                print(f'SELFTEST {page}:{line} {marker}')
            ok = (len(found) == 3 and {k for _, _, k, _ in found} == set(KINDS)
                  and all(p == 'dirty.html' for p, _, _, _ in found))
            print(f'SELFTEST: three markers caught on three lines, a clean page '
                  f'and a prose mention passed over            exit {0 if ok else 1}')
            return 0 if ok else 1

    found = scan(a.book)
    pages = len(glob.glob(os.path.join(a.book, '*.html')))
    if not a.quiet:
        if found:
            print(f'{"page":38s} {"line":>5s}  marker')
        for page, line, kind, marker in found:
            print(f'{page:38s} {line:5d}  {marker}')
    for kind in KINDS:
        n = sum(1 for _, _, k, _ in found if k == kind)
        print(f'  {kind}: {n}')
    if found:
        print(f'MARKERS: {len(found)} unresolved marker(s) in {pages} built page(s), '
              f'each one a picture the reader does not get')
        print('MARKERS: the build left a marker in a page it wrote')
    else:
        print(f'MARKERS: no marker survived into the {pages} built page(s)')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main())
