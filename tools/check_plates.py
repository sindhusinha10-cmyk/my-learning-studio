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


# The 14 stations the four audits named, and what this round decided about each.
# The rule of 30 October: every one is resolved one of three ways and the choice
# is recorded per station. Two ways are used here: the plate is drawn in R8, with
# a slug, or the promise is withdrawn with a reason because the station depicts
# no room and no proceeding. Deferred by name is not used: it is allowed only for
# a station on the chapter 01 surgery list, and none of these is.
#
# A withdrawn promise is withdrawn in the chapter blueprint in the same commit:
# a promise nobody intends to keep is a false gate, and a gate that cannot go
# green is a gate somebody disables.
RESOLVED = {
    ('11-system-of-government.html', 's10-0'):
        ('withdrawn', '', 'the station is an argument about two models, one '
                          'westminster and one presidential; no room is shown and no '
                          'body meets'),
    ('11-system-of-government.html', 's10-7'):
        ('withdrawn', '', 'an exam station: it prints the shape of a question and '
                          'the answer to it, and depicts nothing'),
    ('11-system-of-government.html', 's10-8'):
        ('withdrawn', '', 'a state block of names, dates and one figure; there is no '
                          'room and no proceeding in it'),
    ('12-union-executive.html', 's11-3'):
        ('drawn in R8', 'ch11-impeachment-hub', 'impeachment is a proceeding and a '
                          'Hub plate carries its route and its arithmetic'),
    ('12-union-executive.html', 's11-5'):
        ('drawn in R8', 'ch11-veto-hub', 'the veto is a proceeding over a bill: four '
                          'choices and the arithmetic of an override'),
    ('12-union-executive.html', 's11-11'):
        ('drawn in R8', 'ch11-college-mp-hub', 'the electoral college is a body, and '
                          'the state share of it is what the station prints'),
    ('15-state-legislature.html', 's14-1'):
        ('drawn in R8', 'ch14-assembly-room', 'the House itself: a Room plate of the '
                          'chamber and the 230 seats'),
    ('15-state-legislature.html', 's14-3'):
        ('withdrawn', '', 'a term and its clock, five years against six; no room and '
                          'no proceeding'),
    ('15-state-legislature.html', 's14-4'):
        ('drawn in R8', 'ch14-membership-room', 'who may sit is a body question, and '
                          'the seats, the qualifications and the disqualifications '
                          'belong on one plate'),
    ('15-state-legislature.html', 's14-5'):
        ('drawn in R8', 'ch14-officers-room', 'the officers of the House and its '
                          'sittings: presiding officers and the session calendar'),
    ('15-state-legislature.html', 's14-7'):
        ('drawn in R8', 'ch14-money-bill-hub', 'a money bill is a proceeding: the '
                          'route, the fourteen days and who certifies'),
    ('15-state-legislature.html', 's14-11'):
        ('withdrawn', '', 'a current affairs station: dated events and no room'),
    ('19-centre-state-relations.html', 's18-1'):
        ('withdrawn', '', 'where a law runs is a map of territorial application, not '
                          'a room and not a proceeding'),
    ('19-centre-state-relations.html', 's18-5'):
        ('drawn in R8', 'ch18-levers-hub', 'four levers over a state bill is a '
                          'proceeding, and the Hub plate carries the four and what '
                          'each one needs'),
}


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
        drawn = withdrawn = unrecorded = 0
        for page, sid, what, why in missing:
            how, slug, reason = RESOLVED.get((page, sid), ('', '', ''))
            if how.startswith('drawn'):
                drawn += 1
            elif how == 'withdrawn':
                withdrawn += 1
            else:
                unrecorded += 1
            tag = ('%s as %s' % (how, slug)) if slug else (how or 'NO RESOLUTION RECORDED')
            print('   %s %s  %s  (%s)' % (page, sid, what, why))
            print('       %s: %s' % (tag, reason))
        print('   %d drawn in R8 by name, %d promise(s) withdrawn with a reason, '
              '%d with no resolution recorded.' % (drawn, withdrawn, unrecorded))
        if unrecorded:
            print('   FAIL: every promised station is resolved one of the three ways, '
                  'and %d is not' % unrecorded)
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
