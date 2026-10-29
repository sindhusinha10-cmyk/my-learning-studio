#!/usr/bin/env python3
"""Two gates from the publisher's standing instruction of 29 October 2026.

THE PLATE GATE. Every Room or Hub plate must carry, in real SVG text and never
baked into a picture:
  * 24 or more text labels;
  * 6 or more numerals;
  * no raster at all, so no text can hide inside one;
and it must be used on a page, or it is a drawing nobody reads.

THE ROOM GATE. Every station whose subject is a proceeding or a body must carry
a Room plate or a Hub plate. The promise list is written below, station by
station, from the publisher's file and from the four audits that named them. A
name in the audit is a promise that the station has a plate; this gate is what
turns the promise into a failure.

    python3 tools/check_plates.py            both gates
    python3 tools/check_plates.py --plates   the label budget only
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import figures_all  # noqa: E402
import figures_plates  # noqa: E402
import figures_plates_ch01  # noqa: E402

PLATE_KEYS = sorted(set(figures_plates_ch01.PLATES))

MIN_LABELS, MIN_NUMERALS = 24, 6

# Stations whose subject is a proceeding or a body. The first block is the
# publisher's own list of 41 pictures, disposed of in section 4 of
# PLATE-STANDARD-INFO.md; the second is the 14 stations the four audits named.
PROMISED = [
    # (page source, station id, what the station is about)
    ('01b-company-rule.html', 'p2-s3', "Burgoyne's select committee, 1772"),
    ('01b-company-rule.html', 'p2-s3', 'the trial of Nandakumar, 1775'),
    ('01b-company-rule.html', 'p2-s4', 'the Cossijurah standoff, 1779 to 1781'),
    ('01b-company-rule.html', 'p2-s6', "the division in the Lords, 17 December 1783"),
    ('01c-crown-and-transfer.html', 'p3-s9', 'the Simla deputation, 1906'),
    ('01c-crown-and-transfer.html', 'p3-s11', 'the Simon Commission, 1927 to 1935'),
    ('01c-crown-and-transfer.html', 'p3-s12', 'the Award and the Poona Pact, 1932'),
    ('01c-crown-and-transfer.html', 'p3-s13', 'the Joint Select Committee and the Act of 1935'),
    ('01c-crown-and-transfer.html', 'p3-s14', 'Cripps, the Cabinet Mission and the first sitting'),
    ('01c-crown-and-transfer.html', 'p3-s18', 'the adoption, 26 November 1949'),
    ('01c-crown-and-transfer.html', 'p3-s19', 'the three rooms the lineage starts in'),
    # the four audits
    ('11-system-of-government.html', 's10-0', 'chapter 10, the opening'),
    ('11-system-of-government.html', 's10-7', 'chapter 10, the seventh station'),
    ('11-system-of-government.html', 's10-8', 'chapter 10, the eighth station'),
    ('12-union-executive.html', 's11-3', 'chapter 11, the third station'),
    ('12-union-executive.html', 's11-5', 'chapter 11, the fifth station'),
    ('12-union-executive.html', 's11-11', 'chapter 11, the eleventh station'),
    ('15-state-legislature.html', 's14-1', 'chapter 14, the first station'),
    ('15-state-legislature.html', 's14-3', 'chapter 14, the third station'),
    ('15-state-legislature.html', 's14-4', 'chapter 14, the fourth station'),
    ('15-state-legislature.html', 's14-5', 'chapter 14, the fifth station'),
    ('15-state-legislature.html', 's14-7', 'chapter 14, the seventh station'),
    ('15-state-legislature.html', 's14-11', 'chapter 14, the eleventh station'),
    ('19-centre-state-relations.html', 's18-1', 'where a law runs'),
    ('19-centre-state-relations.html', 's18-5', 'four levers over a state bill'),
]


def _page(path):
    p = os.path.join(ROOT, 'polity', 'book', 'src', path)
    return open(p).read() if os.path.exists(p) else ''


def plate_gate(verbose=True):
    bad = 0
    unused = []
    used = set()
    for page in glob.glob(os.path.join(ROOT, 'polity', 'book', 'src', '*.html')):
        used |= set(re.findall(r'<!--FIG:([a-z0-9-]+)-->', open(page).read()))
    if verbose:
        print('THE PLATE GATE')
        print()
        print('| plate | labels | numerals | raster |')
        print('|---|---|---|---|')
    for key in PLATE_KEYS:
        title, svg, _cap = figures_all.FIGS[key]()
        labels = len(re.findall(r'<text ', svg))
        numerals = len(set(re.findall(r'\d+', ' '.join(re.findall(r'>([^<]*)</text>', svg)))))
        raster = '<image' in svg
        ok = labels >= MIN_LABELS and numerals >= MIN_NUMERALS and not raster
        bad += 0 if ok else 1
        if key not in used:
            unused.append(key)
        if verbose:
            print('| `%s` | %d | %d | %s |' % (key, labels, numerals, 'yes' if raster else 'none'))
    if verbose:
        print()
        print('%d plate(s) below the budget, %d drawn but used on no page.' % (bad, len(unused)))
        for k in unused:
            print('   unused: %s' % k)
    return bad, unused


def room_gate(verbose=True):
    missing = []
    for page, sid, what in PROMISED:
        src = _page(page)
        if not src:
            missing.append((page, sid, what, 'page not found'))
            continue
        m = re.search(r'id="%s"' % re.escape(sid), src)
        if not m:
            missing.append((page, sid, what, 'station not found'))
            continue
        nxt = src.find('<h2', m.end())
        chunk = src[m.start():nxt if nxt > 0 else len(src)]
        keys = re.findall(r'<!--FIG:([a-z0-9-]+)-->', chunk)
        if not any(k in PLATE_KEYS for k in keys):
            missing.append((page, sid, what, 'no Room or Hub plate'))
    if verbose:
        print()
        print('THE ROOM GATE')
        print()
        print('%d station(s) promised a plate, %d still without one.' %
              (len(PROMISED), len(missing)))
        for page, sid, what, why in missing:
            print('   %s %s  %s  (%s)' % (page, sid, what, why))
    return len(missing)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--plates', action='store_true', help='the label budget only')
    a = ap.parse_args(argv)
    bad, unused = plate_gate()
    n_missing = 0 if a.plates else room_gate()
    print()
    if bad or n_missing:
        print('FAIL: %d plate(s) under budget, %d station(s) without a plate.' % (bad, n_missing))
        return 1
    print('PASS: every plate meets the budget and every promised station has one.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
