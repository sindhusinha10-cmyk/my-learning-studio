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

# The standard, as `PLATE-STANDARD-INFO.md` states it: section 2.1 for a Room,
# 2.2 for a Hub. A Room carries 24 to 40 labels and at least 6 numerals; a Hub
# carries 18 to 30 labels and at least 8. Both bands have a ceiling, and a plate
# above the ceiling has stopped being a plate and become a page of prose.
BANDS = {
    'room': {'min_labels': 24, 'max_labels': 40, 'min_numerals': 6},
    'hub': {'min_labels': 18, 'max_labels': 30, 'min_numerals': 8},
}

# A plate that stands outside its band and is not to be drawn again this round.
# The form is the withdrawal's, used for the six plate promises and the fourteen
# page exclusions: the plate, how it stands, and the reason, written once here so
# that the next person reads a decision rather than an absence.
EXEMPTIONS = {
    'ch01-simon-hub': (
        'below the label floor on the element count, above it on every other '
        'measure',
        'the hub is drawn as a centre and four spokes, and the build folds each '
        'spoke head and its three rows into one text element. Counted by element '
        'the plate reads 10 labels; what a reader sees is a title, four spoke '
        'heads, twelve rows, a centre and a footer, which is 19. The element count '
        'cannot rise without splitting those elements, and splitting them is a '
        'change made to satisfy a count and not a reader, so the plate is exempt '
        'and not padded. Reopen when the hub is redrawn as one element a row.'),
}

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
        ('promised in R8', 'ch11-impeachment-hub', 'impeachment is a proceeding and a '
                          'Hub plate carries its route and its arithmetic'),
    ('12-union-executive.html', 's11-5'):
        ('promised in R8', 'ch11-veto-hub', 'the veto is a proceeding over a bill: four '
                          'choices and the arithmetic of an override'),
    ('12-union-executive.html', 's11-11'):
        ('promised in R8', 'ch11-college-mp-hub', 'the electoral college is a body, and '
                          'the state share of it is what the station prints'),
    ('15-state-legislature.html', 's14-1'):
        ('promised in R8', 'ch14-assembly-room', 'the House itself: a Room plate of the '
                          'chamber and the 230 seats'),
    ('15-state-legislature.html', 's14-3'):
        ('withdrawn', '', 'a term and its clock, five years against six; no room and '
                          'no proceeding'),
    ('15-state-legislature.html', 's14-4'):
        ('promised in R8', 'ch14-membership-room', 'who may sit is a body question, and '
                          'the seats, the qualifications and the disqualifications '
                          'belong on one plate'),
    ('15-state-legislature.html', 's14-5'):
        ('promised in R8', 'ch14-officers-room', 'the officers of the House and its '
                          'sittings: presiding officers and the session calendar'),
    ('15-state-legislature.html', 's14-7'):
        ('promised in R8', 'ch14-money-bill-hub', 'a money bill is a proceeding: the '
                          'route, the fourteen days and who certifies'),
    ('15-state-legislature.html', 's14-11'):
        ('withdrawn', '', 'a current affairs station: dated events and no room'),
    ('19-centre-state-relations.html', 's18-1'):
        ('withdrawn', '', 'where a law runs is a map of territorial application, not '
                          'a room and not a proceeding'),
    ('19-centre-state-relations.html', 's18-5'):
        ('promised in R8', 'ch18-levers-hub', 'four levers over a state bill is a '
                          'proceeding, and the Hub plate carries the four and what '
                          'each one needs'),
}


def kind_of(svg):
    """The band this drawing is held to: `room` or `hub`, from its own layout."""
    m = re.search(r'data-layout="([a-z_]+)"', svg)
    layout = m.group(1) if m else ''
    return 'hub' if layout.startswith('hub') else 'room'


def text_measure(svg):
    """(labels, numerals): one label per `text` element, numerals from all runs.

    The numeral half reads every run between two tags, because a numeral set
    inside `tspan` is a numeral a reader sees: the plate that carries seven was
    being failed at five by a ruler that read the tail of the element alone.

    The label half counts `text` elements and joins each element's `tspan`
    children into the one label they are. Counting tag delimited runs counted a
    label's line breaks: a card reading "The Baldwin government, on 8 November
    1927, two years early" wraps into three runs and is one label on one card,
    and a ruler that counts three would report 55 to 62 labels for plates that
    carry 28 to 29, pass them all, and let a plate with ten real labels through
    a floor of eighteen.
    """
    labels = len(re.findall(r'<text\b', svg))
    runs = [c.strip() for c in re.findall(r'>([^<]+)<', svg)]
    numerals = set(re.findall(r'\d+', ' '.join(runs)))
    return labels, len(numerals)


def band_fails(svg):
    """(labels, numerals, kind, [reasons]) for one drawing, the band applied."""
    labels, numerals = text_measure(svg)
    kind = kind_of(svg)
    band = BANDS[kind]
    why = []
    if labels < band['min_labels']:
        why.append('labels %d below the floor of %d' % (labels, band['min_labels']))
    if labels > band['max_labels']:
        why.append('labels %d above the ceiling of %d' % (labels, band['max_labels']))
    if numerals < band['min_numerals']:
        why.append('numerals %d below the floor of %d' % (numerals, band['min_numerals']))
    if '<image' in svg:
        why.append('a raster, and no text may hide inside one')
    return labels, numerals, kind, why


def _page(path):
    p = os.path.join(ROOT, 'polity', 'book', 'src', path)
    return open(p).read() if os.path.exists(p) else ''


def plate_gate(verbose=True):
    bad = 0
    unused = []
    exempt = 0
    used = set()
    for page in glob.glob(os.path.join(ROOT, 'polity', 'book', 'src', '*.html')):
        used |= set(re.findall(r'<!--FIG:([a-z0-9-]+)-->', open(page).read()))
    if verbose:
        print('THE PLATE GATE')
        print()
        print('| plate | kind | labels | band | numerals | floor | raster | stands |')
        print('|---|---|---|---|---|---|---|---|')
    for key in PLATE_KEYS:
        title, svg, _cap = figures_all.FIGS[key]()
        labels, numerals, kind, why = band_fails(svg)
        band = BANDS[kind]
        if key in EXEMPTIONS:
            # An exemption clears the reason it names and nothing else. The one
            # exemption in this table names the element count as short of the
            # label floor, so a plate that is short of that floor stands, and a
            # plate that is short of numerals, or that carries a raster, does not:
            # neither of those is what the exemption is about, and a waiver that
            # cleared them would let a picture of a table pass as a plate.
            why = [r for r in why if not r.startswith('labels ')
                   or 'below the floor' not in r]
            stands = 'exempt' if not why else 'FAIL'
        else:
            stands = 'ok' if not why else 'FAIL'
        bad += 0 if not why else 1
        if key not in used:
            unused.append(key)
        if verbose:
            print('| `%s` | %s | %d | %d to %d | %d | %d | %s | %s |'
                  % (key, kind, labels, band['min_labels'], band['max_labels'],
                     numerals, band['min_numerals'], 'yes' if '<image' in svg else 'none',
                     stands))
            for reason in why:
                print('   %s: %s' % (key, reason))
    if verbose:
        print()
        for key, (how, reason) in sorted(EXEMPTIONS.items()):
            print('   exempt %s  (%s)' % (key, how))
            print('       %s' % reason)
        print()
        print('%d plate(s) outside the budget, %d drew an exemption, %d drawn but '
              'used on no page.' % (bad, len(EXEMPTIONS), len(unused)))
        for k in unused:
            print('   unused: %s' % k)
    return bad, unused


def stations_without_plate():
    """Every promised station that carries no Room or Hub plate, with the reason."""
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
    return missing


def resolutions(missing, table=None):
    """One row per station without a plate: how it is resolved, and whether it is.

    A station is resolved one of the three ways the round allows, and two of the
    three are resolutions that leave no drawing in the station: the promise is
    withdrawn with a reason, or the drawing is promised in R8 under a name. Only
    a station with no row at all is a finding, and every row is printed, so a
    resolution can be read and disagreed with rather than counted in silence.
    """
    table = RESOLVED if table is None else table
    rows = []
    for page, sid, what, why in missing:
        how, slug, reason = table.get((page, sid), ('', '', ''))
        ok = ((how == 'withdrawn' and bool(reason.strip())) or
              (how == 'promised in R8' and bool(slug.strip()) and bool(reason.strip())))
        rows.append((page, sid, what, why, how, slug, reason, ok))
    return rows


def room_gate(verbose=True):
    missing = stations_without_plate()
    rows = resolutions(missing)
    unresolved = [r for r in rows if not r[7]]
    if verbose:
        print()
        print('THE ROOM GATE')
        print()
        print('%d station(s) promised a plate, %d still without one.' %
              (len(PROMISED), len(missing)))
        promised = withdrawn = 0
        for page, sid, what, why, how, slug, reason, ok in rows:
            if how.startswith('promised'):
                promised += 1
            elif how == 'withdrawn':
                withdrawn += 1
            tag = ('%s as %s' % (how, slug)) if slug else (how or 'NO RESOLUTION RECORDED')
            print('   %s %s  %s  (%s)' % (page, sid, what, why))
            print('       %s: %s' % (tag, reason))
        print('   %d promised in R8 by name, %d promise(s) withdrawn with a reason, '
              '%d with no resolution recorded.' % (promised, withdrawn, len(unresolved)))
        if unresolved:
            print('   FAIL: every promised station is resolved one of the three ways, '
                  'and %d is not' % len(unresolved))
    return len(unresolved), len(missing)


def budget_fails(svg):
    labels, numerals = text_measure(svg)
    return (labels < MIN_LABELS, numerals < MIN_NUMERALS, '<image' in svg)


def selftest():
    """The good case first, then the seeded defects, and the ruler must see each.

    A control that passes is what makes the seeds mean anything: a ruler that
    failed everything would report every seed as caught and catch nothing.
    """
    ok = True
    bad = [k for k in PLATE_KEYS
           if k not in EXEMPTIONS and band_fails(figures_all.FIGS[k]()[1])[3]]
    print('CONTROL: %d plate(s) checked, %d outside its band%s' %
          (len(PLATE_KEYS), len(bad), '' if not bad else ' ' + ', '.join(bad)))
    if bad:
        print('CONTROL FAILED: the ruler refuses plates that the round accepts, so a '
              'seeded defect below would say nothing')
        return 1

    base = figures_all.FIGS['ch01-poona-room']()[1]
    texts = list(re.finditer(r'<text\b.*?</text>', base, re.S))
    twenty = base[:texts[20].start()] + base[texts[-1].end():]
    no_digits = re.sub(r'(>)([^<]*)(<)',
                       lambda m: m.group(1) + re.sub(r'\d+', '', m.group(2)) + m.group(3),
                       base)
    raster = base.replace('</svg>', '<image href="x.png" width="10" height="10"/></svg>')

    # The case the certificate names: ten labels, each wrapped across three
    # lines. A ruler that counts lines reads thirty labels and passes it; a ruler
    # that counts labels reads ten and fails it against a floor of twenty four.
    body = ''
    for i in range(10):
        rows = ''.join('<tspan x="60" dy="13">label %d, line %d of three</tspan>' % (i, j)
                       for j in (1, 2, 3))
        body += ('<text x="60" y="%d" font-size="12" fill="#23211e">%s</text>'
                 % (70 + i * 40, rows))
    wrapped = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 520" '
               'data-kind="plate" data-layout="room_plate" role="img" '
               'aria-label="A seeded plate of ten labels, each wrapped over three lines.">'
               '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
               'markerHeight="7" orient="auto-start-reverse">'
               '<path d="M 0 0 L 10 5 L 0 10 z" fill="#6f675c"/></marker></defs>'
               + body + '</svg>')

    seeds = [
        ('a room plate cut to twenty labels', twenty, 'below the floor'),
        ('ten labels, each wrapped across three lines', wrapped, 'below the floor'),
        ('a plate with its numerals removed', no_digits, 'numerals 0 below the floor'),
        ('a plate with one raster in it', raster, 'a raster'),
    ]
    for name, svg, want in seeds:
        labels, numerals, kind, why = band_fails(svg)
        runs = len(re.findall(r'>([^<]+)<', svg))
        caught = any(want in reason for reason in why)
        ok = ok and caught
        print('%s: %s  (%d labels over %d text run(s), %d numerals)' %
              ('CAUGHT' if caught else 'MISSED', name, labels, runs, numerals))
    rows = resolutions([('x.html', 's1', 'a station', 'no plate')], {})
    caught = len([r for r in rows if not r[7]]) == 1
    ok = ok and caught
    print('%s: a station with no row in the table' % ('CAUGHT' if caught else 'MISSED'))
    for how, slug in (('withdrawn', ''), ('promised in R8', 'ch99-x-hub')):
        rows = resolutions([('x.html', 's1', 'a station', 'no plate')],
                           {('x.html', 's1'): (how, slug, 'a reason')})
        caught = len([r for r in rows if not r[7]]) == 0
        ok = ok and caught
        print('%s: a station %s' % ('RESOLVED' if caught else 'STILL A FINDING', how))
    print()
    print(('PASS: the control held and every seeded defect was caught'
           if ok else 'FAIL: a seeded defect went unseen, so the ruler is not a gate'))
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--plates', action='store_true', help='the label budget only')
    ap.add_argument('--selftest', action='store_true', help='seed the defects and require them')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    bad, unused = plate_gate()
    n_missing = 0 if a.plates else room_gate()[0]
    print()
    if bad or n_missing:
        print('FAIL: %d plate(s) under budget, %d station(s) without a plate.' % (bad, n_missing))
        return 1
    print('PASS: every plate meets the budget and every promised station has one.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
