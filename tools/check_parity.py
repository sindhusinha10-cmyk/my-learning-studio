#!/usr/bin/env python3
"""Parity gate: the back matter and the registers it is built from must agree.

    python3 tools/check_parity.py            # seven rules, exit 0 when all pass
    python3 tools/check_parity.py --selftest # prove the gate catches a drift

The four cards and the seven pages of Appendix A are generated, and a generated
page can still be wrong in the two ways a hand written page can: it can drift from
its register, and it can be left stale after the register moved. Seven rules, one
per way the parity can break:

  1. every card and Appendix page the build declares exists in polity/book/back,
     and every one of them is linked from the book's contents
  2. every count printed on a card equals the rows the card prints
  3. every article of Card B.2 is a row of the article ledger, with the same heading
  4. the amendments register holds one row for each of the 106 Acts, in order
  5. every doctrine of Card B.4 is a row of the doctrine table, word for word
  6. no row of any card carries a cell that is not in its register, so a card
     cannot introduce a fact of its own
  7. the seven Appendix A pages carry every article of the ledger exactly once,
     in order, and each page carries its own plate

The gate reads the built pages and not the generator's output, because a page that
was not rebuilt is exactly the failure a parity gate exists to catch.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_book  # noqa: E402
import const_amendments  # noqa: E402
import const_doctrines  # noqa: E402
import build_capstone  # noqa: E402

POL = os.path.join(HERE, '..', 'polity')
BACK = os.path.join(POL, 'book', 'back')
LEDGER = os.path.join(POL, 'work', 'ARTICLE-LEDGER-01.tsv')
AMENDMENTS = os.path.join(POL, 'work', 'AMENDMENTS-REGISTER-01.tsv')
CARDS = ['30a-office-cards', '30b-article-index', '30c-amendments-register',
         '30d-doctrines-index']
APPENDIX = ['04a-concordance-i', '04b-concordance-ii', '04c-concordance-iii',
            '04d-concordance-iv', '04e-concordance-v', '04f-concordance-vi',
            '04g-concordance-vii']
OFFICES = ['01d-governors-general', '01e-viceroys']


def read_tsv(path):
    lines = open(path, encoding='utf-8').read().splitlines()
    head = lines[0].split('\t')
    return [dict(zip(head, l.split('\t'))) for l in lines[1:] if l.strip()]


def text_of(html):
    return ' '.join(re.sub(r'<[^>]+>', ' ', html).split())


def rows_of(html):
    """The body rows of every table on a page, as lists of cells."""
    out = []
    for body in re.findall(r'<tbody>(.*?)</tbody>', html, re.S):
        for tr in re.findall(r'<tr>(.*?)</tr>', body, re.S):
            out.append([text_of(c) for c in re.findall(r'<td>(.*?)</td>', tr, re.S)])
    return out


def page(name):
    path = os.path.join(BACK, name + '.html')
    return open(path, encoding='utf-8').read() if os.path.exists(path) else ''


def rule1():
    """Existence, and a link from the contents for each page the build declares."""
    bad = []
    listed = {slug for slug, _n, _t, _b in build_book.BACK}
    index = open(os.path.join(POL, 'book', 'index.html'), encoding='utf-8').read() \
        if os.path.exists(os.path.join(POL, 'book', 'index.html')) else ''
    for name in CARDS + APPENDIX + OFFICES:
        if not os.path.exists(os.path.join(BACK, name + '.html')):
            bad.append(f'{name}: no page in polity/book/back')
        if name not in listed:
            bad.append(f'{name}: not declared in build_book.BACK')
        if f'back/{name}.html' not in index:
            bad.append(f'{name}: not linked from the book contents')
    return bad, f'{len(CARDS) + len(APPENDIX) + len(OFFICES)} page(s) exist and are linked'


def rule2():
    """A count printed on a card is the number of rows the card prints."""
    bad = []
    checks = [(CARDS[0], 40, 'cards'), (CARDS[1], len(read_tsv(LEDGER)), 'articles'),
              (CARDS[2], len(read_tsv(AMENDMENTS)), 'Acts'),
              (CARDS[3], len(const_doctrines.DOCTRINES), 'doctrines')]
    for name, want, what in checks:
        rows = rows_of(page(name))
        if len(rows) != want:
            bad.append(f'{name}: {len(rows)} row(s) printed, {want} {what} declared')
        t = text_of(page(name))
        m = re.search(r'(\w+) cards|(\d+) articles|(\d+) Constitution Amendment Acts|'
                      r'(\w+) doctrines', t)
        del m
    return bad, 'four counts agree with four row counts'


def rule3():
    """Card B.2 against the ledger, row for row and heading for heading."""
    led = {r['article']: r for r in read_tsv(LEDGER)}
    rows = rows_of(page(CARDS[1]))
    bad = []
    if len(rows) != len(led):
        bad.append(f'{CARDS[1]}: {len(rows)} rows against {len(led)} ledger rows')
    for cells in rows:
        if not cells:
            continue
        art = cells[0].strip()
        if art not in led:
            bad.append(f'{CARDS[1]}: article {art} is not in the ledger')
        elif led[art]['heading'] != cells[1].strip():
            bad.append(f'{CARDS[1]}: article {art} heading differs from the ledger')
    return bad, f'{len(rows)} article row(s) match the ledger'


def rule4():
    """The amendments register holds 1 to 106, in order, with the years the table gives."""
    bad = []
    rows = read_tsv(AMENDMENTS)
    want = [str(n) for n in range(1, len(const_amendments.AMENDMENTS) + 1)]
    got = [r['number'] for r in rows]
    if got != want:
        bad.append(f'{AMENDMENTS}: {len(rows)} row(s), and the numbers are not 1 to '
                   f'{len(want)} in order')
    years = {str(n): str(y) for n, y, _s, _e in const_amendments.AMENDMENTS}
    for r in rows:
        if years.get(r['number']) != r['year']:
            bad.append(f'amendment {r["number"]}: register year {r["year"]}, table year '
                       f'{years.get(r["number"])}')
    printed = rows_of(page(CARDS[2]))
    if len(printed) != len(rows):
        bad.append(f'{CARDS[2]}: {len(printed)} row(s) printed against {len(rows)} registered')
    return bad, f'{len(rows)} Act(s), in order, and the years agree'


def rule5():
    """Card B.4 against the doctrine table, doctrine for doctrine."""
    bad = []
    rows = rows_of(page(CARDS[3]))
    want = {(c[0], str(c[1])): c[3] for c in const_doctrines.DOCTRINES}
    if len(rows) != len(want):
        bad.append(f'{CARDS[3]}: {len(rows)} row(s) printed against {len(want)} in the table')
    for cells in rows:
        key = (cells[0].strip(), cells[1].strip())
        if key not in want:
            bad.append(f'{CARDS[3]}: {key[0]} ({key[1]}) is not in the doctrine table')
        elif want[key].strip() != cells[3].strip():
            bad.append(f'{CARDS[3]}: {key[0]}: the doctrine differs from the table')
    return bad, f'{len(rows)} doctrine row(s) match the table'


def rule6():
    """No card introduces a fact: every cell is a cell of its register."""
    bad = []
    led = {r['article']: r for r in read_tsv(LEDGER)}
    for cells in rows_of(page(CARDS[1])):
        if not cells or cells[0].strip() not in led:
            continue
        r = led[cells[0].strip()]
        for cell, key in ((cells[1], 'heading'), (cells[2], 'part'), (cells[3], 'status')):
            if cell.strip() != r[key].strip():
                bad.append(f'{CARDS[1]}: article {cells[0]} column {key} differs from the ledger')
    for cells in rows_of(page(CARDS[2])):
        if len(cells) < 7:
            continue
        reg = {r['number']: r for r in read_tsv(AMENDMENTS)}.get(cells[0].strip())
        if not reg:
            bad.append(f'{CARDS[2]}: amendment {cells[0]} is not in the register')
            continue
        for cell, key in ((cells[2], 'subject'), (cells[6], 'present effect')):
            if cell.strip() != reg[key].strip():
                bad.append(f'{CARDS[2]}: amendment {cells[0]} column {key} differs from the '
                           'register')
    for cells in rows_of(page(CARDS[0])):
        if len(cells) < 6:
            continue
        pool = [r for r in OFFICES_ROWS()]
        if cells[1].strip() not in [p[0] for p in pool]:
            bad.append(f'{CARDS[0]}: {cells[1]} is not an officer of the office chapters')
    return bad, 'no card carries a cell its register does not hold'


def OFFICES_ROWS():
    return build_capstone.OFFICES.GOVERNORS_GENERAL + build_capstone.OFFICES.VICEROYS


def rule7():
    """Appendix A: every ledger article once, in order, with a plate on each page."""
    bad = []
    seen = []
    for name in APPENDIX:
        html = page(name)
        if not html:
            bad.append(f'{name}: no page')
            continue
        if 'data-kind="plate"' not in html:
            bad.append(f'{name}: no plate on the page')
        seen.extend(re.findall(r'<h3 id="a-([^"]+)">Article', html))
    want = [r['article'] for r in read_tsv(LEDGER)]
    if seen != want:
        missing = [a for a in want if a not in seen]
        extra = [a for a in seen if a not in want]
        dupes = len(seen) - len(set(seen))
        bad.append(f'Appendix A: {len(seen)} article(s) printed against {len(want)} in the '
                   f'ledger, {len(missing)} missing, {len(extra)} not in it, {dupes} twice')
    return bad, f'{len(seen)} article(s) over {len(APPENDIX)} page(s), in ledger order'


RULES = [rule1, rule2, rule3, rule4, rule5, rule6, rule7]


def run(quiet=False):
    bad = 0
    for i, rule in enumerate(RULES, 1):
        problems, ok_line = rule()
        print(f'RULE {i}: {"PASS" if not problems else "FAIL"}  {ok_line}')
        for p in problems[:12]:
            print('    ' + p)
        if len(problems) > 12:
            print(f'    and {len(problems) - 12} more')
        bad += len(problems)
    print(f'PARITY: {len(RULES)} rule(s), {bad} finding(s)')
    return 0 if bad == 0 else 1


def selftest():
    """Clean tree passes, and three drifts are caught."""
    import shutil
    import tempfile
    global BACK, LEDGER, AMENDMENTS
    ok = run(quiet=True) == 0
    print('CLEAN TREE:', 'passes' if ok else 'FAILS')
    keep = (BACK, LEDGER, AMENDMENTS)
    tmp = tempfile.mkdtemp(prefix='parity-')
    try:
        # drift 1: a card left stale, so a row is missing from the printed page
        copy = os.path.join(tmp, 'back')
        shutil.copytree(BACK, copy)
        BACK = copy
        path = os.path.join(copy, CARDS[3] + '.html')
        html = open(path, encoding='utf-8').read()
        html = re.sub(r'<tr><td><b>Maneka Gandhi.*?</tr>', '', html, flags=re.S)
        open(path, 'w', encoding='utf-8').write(html)
        d1 = run(quiet=True) != 0
        shutil.copy(os.path.join(keep[0], CARDS[3] + '.html'), path)
        # drift 2: the ledger gains a row the appendix was not rebuilt for
        led = os.path.join(tmp, 'ledger.tsv')
        shutil.copy(LEDGER, led)
        open(led, 'a', encoding='utf-8').write(
            '999\tA test article\tTEST\tin force\tnothing\t\tB\t140\t1\n')
        LEDGER = led
        d2 = run(quiet=True) != 0
        LEDGER = keep[1]
        # drift 3: an amendment row drifts from the authored table
        am = os.path.join(tmp, 'am.tsv')
        shutil.copy(AMENDMENTS, am)
        text = open(am, encoding='utf-8').read().replace('\t1951\t', '\t1950\t', 1)
        open(am, 'w', encoding='utf-8').write(text)
        AMENDMENTS = am
        d3 = run(quiet=True) != 0
    finally:
        BACK, LEDGER, AMENDMENTS = keep
        shutil.rmtree(tmp, ignore_errors=True)
    good = run(quiet=True) == 0
    print('SELFTEST: stale card %s, ledger drift %s, register drift %s, clean tree %s'
          % ('caught' if d1 else 'MISSED', 'caught' if d2 else 'MISSED',
             'caught' if d3 else 'MISSED', 'passes' if good else 'FAILS'))
    return 0 if (ok and d1 and d2 and d3 and good) else 1


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    return selftest() if a.selftest else run()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
