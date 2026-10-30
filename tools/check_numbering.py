#!/usr/bin/env python3
"""Check the book's numbering: labels, pages and cross references.

Four counts, the same four the fix list measured:

  numbered    headings carrying a data-num
  plain       of those, headings whose visible number starts with digits
              (a lettered label such as 3A.0 or 7C.9 is not a plain number)
  lettered    headings whose visible number carries a letter in its chapter
              part, which the sweep removes
  disagree    plain headings whose visible chapter differs from the chapter
              in their own data-num, their page's data-chapter, or the
              contents entry (the rail prints the data-num)

and one rule that the four counts cannot express: the chapter number a page
prints must equal the display number its blueprint states, read from
polity/blueprints/chapters/*.md by file name, that directory being a pinned
copy of the planner's specification (see polity/blueprints/SPEC-PIN.md).
Comparing the page with itself is why a book whose numbers are all one too high
went green, and a missing directory exits 2 rather than passing quietly.

and then the cross references: the number of in-text tokens of the form N.M
introduced by a reading keyword, how many of them name a station that exists
in the book, and how many do not (decimal magnitudes such as "at 6.03 per
cent" are not references and are counted separately).

Exit code is non-zero if any heading disagrees or if a reference still prints
a number that only the old numbering used.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SRC = os.path.join(HERE, '..', 'polity', 'book', 'src')
DEFAULT_BLUEPRINTS = os.path.join(HERE, '..', 'polity', 'blueprints', 'chapters')

KEYWORDS = (r'(?<![A-Za-z])(?:stations?|sections?|[Ss]ee|at|in|Read|read|from'
            r'|card at|ledger at|fork at|§)')
REF = re.compile(KEYWORDS + r'\s*(?:<[^>]+>\s*)*(\d{1,2}[A-C]?\.\d{1,2})(?![\d])')
HEAD = re.compile(r'<h2 id="([^"]+)"([^>]*)>(.*?)</h2>', re.S)
PLAIN = re.compile(r'^\d+\.')
LETTERED = re.compile(r'^\d+[A-C]\.')
MAGNITUDE = re.compile(r'^\s*(?:per cent|percent|lakh|crore|km|hectares|million|percentage'
                       r'|to\s+(?:<[^>]+>\s*)*\d{1,4})')


def slug_chapter(s):
    m = re.search(r'data-chapter="([^"]+)"', s)
    return m.group(1) if m else '?'


DISPLAY = re.compile(r'\*\*Display number\.\*\*\s*(\d+)')
FILES = re.compile(r'\*\*Files\.\*\*\s*(.+)')
BACKTICK = re.compile(r'`([^`]+\.html)`')


def load_blueprints(path):
    """Map a page file name to the display number its blueprint states.

    The blueprint is the specification, so this is the only comparison in the
    tool that a self-consistent book cannot pass by accident. A blueprint that
    states no display number, such as the method file, names no number and is
    skipped; a blueprint that names three page files, such as chapter 01,
    gives all three the one number.
    """
    if not os.path.isdir(path):
        return None, 0
    display = {}
    chapters = 0
    for bp in sorted(glob.glob(os.path.join(path, '*.md'))):
        s = open(bp, encoding='utf-8').read()
        d = DISPLAY.search(s)
        f = FILES.search(s)
        if not d or not f:
            continue
        chapters += 1
        for page in BACKTICK.findall(f.group(1)):
            display[page] = (int(d.group(1)), os.path.basename(bp))
    return display, chapters


def planned_problems():
    """Planned rows that hold a display number something else already owns.

    The book carried one at display 28 for a chapter that had no page while the
    chapter's content printed at 3B, so the number was owned by nothing and
    promised to nobody. The rule, across every table that assigns a display
    number: a planned row may not hold a number another chapter owns in any
    table, nor share one with another planned row.
    """
    planned = []
    try:
        sys.path.insert(0, HERE)
        import build_book
        import build_polity
        owners = {}
        for slug, num, title, state, _blurb in build_book.BOOK:
            if state != 'planned':
                owners.setdefault(str(num), slug)
        for row in build_polity.CHAPTERS:
            num, slug = str(row[0]), row[1]
            owners.setdefault(num, slug)
        seen = {}
        for slug, num, title, state, _blurb in build_book.BOOK:
            if state != 'planned':
                continue
            if str(num) in owners and owners[str(num)] != slug:
                planned.append('%s plans display %s, which %s already owns'
                               % (slug, num, owners[str(num)]))
            if str(num) in seen:
                planned.append('%s and %s both claim display %s'
                               % (seen[str(num)], slug, num))
            seen.setdefault(str(num), slug)
    except Exception as e:  # the check may not skip silently
        planned.append('the planned row rule did not run: %s' % e)
    return planned


def selftest():
    """Prove the gate discriminates: put the deleted row back and break a label.

    Leg one restores the planned row for 28-elite-document in memory, the exact
    row build_book.BOOK carried until R3, and expects the planned rule to name
    it, then expects silence once it is gone. Leg two copies one source page to
    a temporary directory, moves one heading's data-num to another chapter, and
    expects the sweep to exit 1 on that one page.
    """
    import contextlib
    import io
    import shutil
    import tempfile
    sys.path.insert(0, HERE)
    import build_book
    row = ('28-elite-document', 28, 'The elite document', 'planned', '')
    before = list(build_book.BOOK)
    build_book.BOOK.append(row)
    caught = planned_problems()
    build_book.BOOK[:] = before
    clean = planned_problems()
    print('SELFTEST planned: with the deleted row restored %d finding(s); without it %d'
          % (len(caught), len(clean)))
    for c in caught:
        print('  CAUGHT ' + c)
    ok1 = bool(caught) and not clean

    pages = sorted(glob.glob(os.path.join(DEFAULT_SRC, '*.html')))
    if not pages:
        print('check_numbering.py: no source page under %s' % DEFAULT_SRC)
        return 2
    page = pages[0]
    tmp = tempfile.mkdtemp(prefix='numbering-selftest-')
    text = open(page, encoding='utf-8').read()
    m = re.search(r'data-num="(\d+)\.', text)
    broken = (text.replace(m.group(0), 'data-num="%d.' % (int(m.group(1)) + 10), 1)
              if m else text)
    shutil.copy(page, tmp)
    open(os.path.join(tmp, os.path.basename(page)), 'w', encoding='utf-8').write(broken)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = main(['--src', tmp, '--blueprints', DEFAULT_BLUEPRINTS, '--quiet'])
    shutil.rmtree(tmp, ignore_errors=True)
    head = [l for l in buf.getvalue().splitlines() if l.startswith('  HEADING ')]
    print('SELFTEST heading: one data-num moved to another chapter gives exit %d and %d '
          'heading finding(s)' % (code, len(head)))
    for h in head[:2]:
        print('  CAUGHT' + h)
    ok2 = code == 1 and len(head) >= 1
    ok = ok1 and ok2
    print('SELFTEST:', 'the deleted row is caught, the clean table is quiet, and a moved '
          'label exits 1' if ok else 'THE GATE DOES NOT DISCRIMINATE')
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=DEFAULT_SRC)
    ap.add_argument('--blueprints', default=DEFAULT_BLUEPRINTS,
                    help='directory of chapter blueprints, one per chapter; the '
                         'page must print the display number its blueprint states')
    ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--strict', action='store_true',
                    help='also fail on a reference that points at no station at all')
    ap.add_argument('--selftest', action='store_true',
                    help='prove the gate catches a restored planned row and a moved label')
    ap.add_argument('--book', default='', help='accepted for the house rule; the source '
                    'directory is --src')
    a = ap.parse_args(argv)

    if a.selftest:
        return selftest()

    spec, chapters = load_blueprints(a.blueprints)
    if spec is None:
        # A rule that skips when its input is absent is the rule that let twenty
        # pages print a number one too high for four rounds. The specification is
        # pinned in polity/blueprints/SPEC-PIN.md; if the directory is gone, the
        # check has not run and the exit code has to say so.
        print(f'BLUEPRINTS: MISSING. There is no directory at {a.blueprints}, so the blueprint '
              'rule cannot run and the pages have not been checked against the specification. '
              'See polity/blueprints/SPEC-PIN.md for the pinned commit.')
        print('SWEEP: the blueprint rule did not run, so nothing is certified')
        return 2
    print(f'BLUEPRINTS: {len(spec)} page file(s) named by {chapters} chapter blueprint(s) '
          f'in {a.blueprints}')

    pages = {}
    for path in sorted(glob.glob(os.path.join(a.src, '*.html'))):
        s = open(path, encoding='utf-8').read()
        rows = []
        for hid, attrs, inner in HEAD.findall(s):
            dn = re.search(r'data-num="([^"]*)"', attrs)
            if not dn:
                continue
            vn = re.search(r'<span class="n">([^<]*)</span>', inner)
            rows.append((hid, dn.group(1), vn.group(1) if vn else None))
        pages[os.path.basename(path)[:-5]] = (slug_chapter(s), s, rows)

    bp_bad = []
    if True:
        for slug, (chap, s, rows) in pages.items():
            want = spec.get(slug + '.html')
            if want is None:
                bp_bad.append(f'{slug}: no blueprint in {a.blueprints} names this page')
            elif want[0] != int(chap):
                bp_bad.append(f'{slug}: prints chapter {chap}, blueprint {want[1]} states {want[0]:02d}')
        gone = sorted(f for f in spec if f[:-5] not in pages)
        print(f'BLUEPRINT RULE: {len(pages) - len(bp_bad)} of {len(pages)} page(s) print the display '
              f'number their blueprint states; {len(gone)} named page file(s) do not exist yet and are '
              f'absent from the check, not failed: ' + (', '.join(gone) if gone else 'none'))

    stations = {n for _, _, rows in pages.values() for _, n, _ in rows}
    oldlabels = {v for _, _, rows in pages.values() for _, _, v in rows if v}

    tot = dict(heads=0, plain=0, lettered=0, disagree=0, refs=0, ok=0, mag=0, stale=0, nowhere=0)
    bad = []
    stale_refs = []
    if not a.quiet:
        print('  page                             ch  heads  plain  lettered  disagree   refs  to a station  not a station')
    for slug, (chap, s, rows) in pages.items():
        p = dict(heads=len(rows), plain=0, lettered=0, disagree=0, refs=0, ok=0, mag=0,
                 stale=0, nowhere=0)
        for hid, num, vis in rows:
            if vis is None:
                bad.append(f'{slug} #{hid}: data-num {num} but no visible number')
                continue
            if LETTERED.match(vis):
                p['lettered'] += 1
            elif PLAIN.match(vis):
                p['plain'] += 1
                if vis.split('.')[0] != num.split('.')[0] or num.split('.')[0] != chap:
                    p['disagree'] += 1
                    bad.append(f'{slug} #{hid}: data-num {num}, visible {vis}, page {chap}')
            else:
                bad.append(f'{slug} #{hid}: visible number {vis!r} is neither plain nor lettered')
        body = re.sub(r'<svg\b.*?</svg>', '', s, flags=re.S)
        body = re.sub(r'<h2\b.*?</h2>', '', body, flags=re.S)
        body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
        for m in REF.finditer(body):
            num = m.group(1)
            p['refs'] += 1
            if MAGNITUDE.match(body[m.end():m.end() + 20]):
                p['mag'] += 1
            elif num in stations:
                p['ok'] += 1
            elif num in oldlabels:
                p['stale'] += 1
                stale_refs.append(f'{slug}: {num} is only an old label')
            else:
                p['nowhere'] += 1
        for k in p:
            tot[k] += p[k]
        if not a.quiet:
            print(f'  {slug:32s} {chap:>2s} {p["heads"]:6d} {p["plain"]:6d} {p["lettered"]:9d} '
                  f'{p["disagree"]:9d} {p["refs"]:6d} {p["ok"]:13d} {p["nowhere"] + p["stale"]:15d}')

    print(f'TOTALS: headings {tot["heads"]}, plain visible number {tot["plain"]}, lettered {tot["lettered"]}, '
          f'disagreeing {tot["disagree"]}')
    print(f'REFERENCES: {tot["refs"]} tokens, {tot["ok"]} point at a station, {tot["mag"]} are decimal '
          f'magnitudes and not references, {tot["stale"]} carry an old label only, {tot["nowhere"]} point nowhere')
    for b in bp_bad:
        print('  BLUEPRINT ' + b)
    for b in bad:
        print('  HEADING ' + b)
    for b in stale_refs:
        print('  REFERENCE ' + b)
    if tot['nowhere']:
        print(f'WARNING: {tot["nowhere"]} reference(s) point at no station in the book and are listed above; '
              'they are pointers to a working file and not to a page, see the report')
    # A planned row is a promise with a number on it. The book carried one at
    # display 28 for a chapter that had no page while the chapter's content
    # printed at 3B, so the number was owned by nothing and promised to nobody.
    # The rule: a planned row may not hold a display number another chapter owns,
    # nor share one with another planned row.
    # A planned row is a promise with a number on it. The book carried one at
    # display 28 for a chapter that had no page while the chapter's content
    # printed at 3B, so the number was owned by nothing and promised to nobody.
    # The rule, across every table that assigns a display number: a planned row
    # may not hold a number another chapter owns in any table, nor share one with
    # another planned row.
    planned = planned_problems()
    if planned:
        print('\nPLANNED ROWS')
        for p_ in planned:
            print('  PLANNED ' + p_)
    print('PLANNED: %d row(s) promised a number the book does not have' % len(planned))
    ok = (not bad and not stale_refs and not bp_bad and not planned
          and not (a.strict and tot['nowhere']))
    print('SWEEP: ' + ('labels, blueprints and references agree' if ok
                       else f'{len(bad)} heading(s), {len(bp_bad)} blueprint(s) and '
                            f'{len(stale_refs)} reference(s) still on the old numbering'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
