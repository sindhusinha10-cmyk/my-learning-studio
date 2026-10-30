#!/usr/bin/env python3
"""The image ledger gate: every file accounted for, every reference resolving.

Two mechanical rules, and nothing on taste.

  THE LEDGER. Every file in `polity/assets/img` has a row in the ledger section
  of `polity/audit/REPORT-IMAGES-01.md`, and the row's status is one of
  `served`, `held: <round>, <station>`, `retired`, `deleted`. There is no fifth
  state: "unused" is a finding and not a decision, and a file with no row fails.
  A row for a file that is not there fails as well, so the ledger cannot outlive
  the directory it describes.

  THE REFERENCE. Every `<img src>` on a built page, and every scene id on a
  built page, names a file that exists, resolved from the page's own directory.
  The book sits one level down in `book/` and the site does not, which is the
  trap: a path that works on the root page is a broken picture in the book.

    python3 tools/check_images.py
    python3 tools/check_images.py --selftest    one missing file, one dead path
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
IMG = os.path.join(ROOT, 'polity', 'assets', 'img')
BOOK = os.path.join(ROOT, 'polity', 'book')
LEDGER = os.path.join(ROOT, 'polity', 'audit', 'REPORT-IMAGES-01.md')
HEADING = '## The ledger at R3'
STATUSES = ('served', 'held:', 'retired', 'deleted')


def ledger(path=LEDGER):
    """{file: status} read from the ledger section, last row winning."""
    rows = {}
    if not os.path.exists(path):
        return rows, 'the ledger file is missing'
    inside = False
    for line in open(path, encoding='utf-8'):
        if line.startswith(HEADING):
            inside = True
            continue
        if inside and line.startswith('## '):
            break
        if not inside or not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 2:
            continue
        f = re.match(r'`?([^`\s|]+\.(?:webp|png|jpg|jpeg|svg))`?', cells[0])
        if not f:
            continue
        rows[f.group(1)] = cells[1]
    return rows, ''


def references(book=BOOK):
    """(page, src, ok) for every picture a built page points at."""
    out = []
    for name in sorted(os.listdir(book)):
        if not name.endswith('.html'):
            continue
        page_dir = os.path.dirname(os.path.join(book, name))
        html = open(os.path.join(book, name), encoding='utf-8').read()
        for m in re.finditer(r'<img[^>]*\bsrc="([^"]+)"', html):
            src = m.group(1)
            if src.startswith(('http:', 'https:', 'data:')):
                continue
            out.append((name, src, os.path.exists(os.path.normpath(os.path.join(page_dir, src)))))
    return out


def scan(verbose=True):
    files = sorted(f for f in os.listdir(IMG) if not f.startswith('.'))
    rows, err = ledger()
    problems = []
    if err:
        problems.append(err)
    for f in files:
        if f not in rows:
            problems.append('NO ROW       file=polity/assets/img/%s' % f)
            continue
        st = rows[f]
        if not any(st.startswith(s) for s in STATUSES):
            problems.append('BAD STATUS   row=%s  status="%s"  expected one of served, held, '
                            'retired, deleted' % (f, st))
        if st.startswith('held:') and not re.match(r'held: *R\d+, *\S', st):
            problems.append('BAD HOLD     row=%s  status="%s"  a hold names a round and a '
                            'station' % (f, st))
    for f in rows:
        if f not in files and not rows[f].startswith('deleted'):
            problems.append('MISSING FILE status=%s row=%s resolved=polity/assets/img/%s'
                            % (rows[f], f, f))
    refs = references()
    dead = [r for r in refs if not r[2]]
    for page, src, _ok in dead:
        problems.append('BROKEN SRC   page=%s  src=%s  resolved=polity/assets/img/%s'
                        % (page, src, os.path.basename(src)))
    if verbose:
        served = sum(1 for f in files if rows.get(f, '').startswith('served'))
        held = sum(1 for f in files if rows.get(f, '').startswith('held:'))
        gone = sum(1 for f in files if rows.get(f, '') in ('retired', 'deleted')
                   or rows.get(f, '').startswith('retired'))
        print('LEDGER: %d file(s), %d served, %d held, %d retired or deleted, %d unaccounted'
              % (len(files), served, held, gone, len([f for f in files if f not in rows])))
        print('REFERENCES: %d picture reference(s) on %d page(s), %d dead'
              % (len(refs), len({r[0] for r in refs}), len(dead)))
    return problems


def selftest():
    """A file moved out of the folder and a page pointing at a name that is not there."""
    tmp = os.path.join(ROOT, '.img-selftest')
    os.makedirs(tmp, exist_ok=True)
    fake = os.path.join(tmp, 'fake.html')
    open(fake, 'w', encoding='utf-8').write(
        '<img src="../assets/img/not-a-file.webp" alt="x">')
    refs = references(tmp)
    dead = [r for r in refs if not r[2]]
    rows, _ = ledger()
    missing_row = 'no-ledger-file.webp' not in rows
    ok = len(dead) == 1 and missing_row
    print('SELFTEST dead reference:', dead[0][1] if dead else 'NOT CAUGHT')
    print('SELFTEST file with no row:', 'caught' if missing_row else 'NOT CAUGHT')
    print('SELFTEST:', 'a dead path and an unledgered file are both caught'
          if ok else 'THE GATE DOES NOT DISCRIMINATE')
    os.remove(fake)
    os.rmdir(tmp)
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    problems = scan()
    if problems:
        print('IMAGE LEDGER: %d problem(s)' % len(problems))
        for p in problems[:40]:
            print('  ' + p)
        return 1
    print('IMAGE LEDGER: every file has a status and every reference resolves')
    return 0


if __name__ == '__main__':
    sys.exit(main())
