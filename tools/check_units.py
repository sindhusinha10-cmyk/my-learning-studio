#!/usr/bin/env python3
"""Two gates from the publisher's instruction of 29 October 2026.

THE UNIT CHECK. A numeral on a page is only true with the noun it is counted
against: 53 judges, 38 judges and 15 vacancies are three numbers and one fact,
and a page that prints the vacancy count alone can be wrong by eighteen judges
and still look right. This gate takes every numeral on a page, reads the noun
after it, and lists the numerals whose noun is in the class of nouns the page
treats as countable (judges, seats, entries, seats, articles, days, years of
service). It then reports every such numeral beside the other numerals carrying
the same noun in the same station, so that a count and its base are read
together, and it reports a numeral whose count noun appears nowhere near a
total: a vacancy without a sanctioned strength.

THE REWORD CHECK. A number can be fixed in digits and left standing in words.
"Twenty vacancies" is the same defect as "20 vacancies" and only one of them is
visible to a numeral scan. This gate takes the old values a fix retired, in
digits and in words, and greps the page for both.

    python3 tools/check_units.py                       both gates, every page
    python3 tools/check_units.py 17-high-courts.html    one page
    python3 tools/check_units.py --reword              the reword check alone

The retired values live in RETIRED below, one line per fix, so that the gate
grows with the audit rather than being remembered.
"""
import argparse
import glob
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'polity', 'book', 'src')

# ---------------------------------------------------------------- the unit check
# The nouns that make a numeral a count of something, and the noun that supplies
# the base against which the count has to be read.
COUNTABLE = {
    'judge': 'strength', 'judges': 'strength',
    'vacanc': 'strength', 'vacant': 'strength', 'posts': 'strength',
    'seat': 'house', 'seats': 'house', 'members': 'house',
    'entry': 'list', 'entries': 'list',
    'articles': 'part', 'states': 'union', 'provinces': 'crown',
}
BASE_WORDS = ('sanctioned', 'sanction', 'strength', 'total', 'in all', 'of the',
              'house', 'list', 'court')

ONES = ('', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine',
        'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen',
        'seventeen', 'eighteen', 'nineteen')
TENS = ('', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty',
        'ninety')


def words(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + (' ' + ONES[n % 10] if n % 10 else '')
    return str(n)


def strip_tags(t):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))).strip()


def stations(src, strict=False):
    """Every station heading, whatever order its attributes come in.

    This used to require id and data-num to be adjacent, so a heading written
    `<h2 id="map" data-station="s22-0" data-num="22.0">` was skipped in silence
    and two pages reported no stations at all. A gate that skips a page is worse
    than one that fails on it, so the parse is now attribute by attribute and a
    heading that cannot be read is a problem and not a blank.
    """
    out, bad = [], []
    for m in re.finditer(r'<h2\b([^>]*)>', src):
        attrs = m.group(1)
        hid = re.search(r'id="([^"]*)"', attrs)
        num = re.search(r'data-num="([\dA-Za-z.]+)"', attrs)
        if not num:
            bad.append((hid.group(1) if hid else '(no id)', 'no data-num'))
            continue
        if not hid:
            bad.append(('(no id)', num.group(1)))
            continue
        start = m.start()
        nxt = src.find('<h2', m.end())
        out.append((hid.group(1), num.group(1), src[start:nxt if nxt > 0 else len(src)]))
    return (out, bad) if strict else out


def unit_check(path, verbose=True):
    src = open(path).read()
    rows = []
    st, bad = stations(src, strict=True)
    for hid, why in bad:
        rows.append((hid, '-', '-', '-', 'the heading has %s, so no station was read there' % why))
    for sid, num, chunk in st:
        text = strip_tags(re.sub(r'<svg\b.*?</svg>', ' ', chunk, flags=re.S))
        found = {}
        for m in re.finditer(r'\b(\d{1,4})\b\s+([a-z]{3,})', text):
            noun = m.group(2).lower()
            for key, base in COUNTABLE.items():
                if noun.startswith(key):
                    found.setdefault(base, []).append((int(m.group(1)), noun, text))
                    break
        for base, hits in found.items():
            vals = sorted({v for v, _n, _t in hits})
            # a count class with one value and no base word near it is the defect
            if len(vals) == 1:
                v, noun, t = hits[0]
                i = t.find(str(v))
                window = t[max(0, i - 160):i + 160].lower()
                if not any(b in window for b in BASE_WORDS):
                    rows.append((sid, num, v, noun,
                                 'the only count of its class in this station, and no base word '
                                 'within a sentence of it'))
            elif len(vals) >= 2:
                rows.append((sid, num, ' / '.join(str(v) for v in vals), hits[0][1],
                             'read together, these are the count and its base'))
    if verbose:
        print('\nTHE UNIT CHECK · %s' % os.path.basename(path))
        if not rows:
            print('  every count on the page carries the base it is counted against.')
        for sid, num, val, noun, why in rows:
            print('  %-8s %-10s %-12s %-14s %s' % (sid, num, val, noun, why))
    return rows


# ---------------------------------------------------------------- the reword check
# One line per correction, and the noun that makes the number a fact. A bare 20
# is a page number; "twenty vacancies" and "20 vacancies" are the defect, and the
# noun is what tells them apart, so the gate greps the value with its noun and
# never the value alone. A fifth field, where it is given, is the year the fact
# belongs to: without it "10 November" fires on the Simon Commission's 8 November
# 1927 two hundred words away, and a gate that cries on a different century is a
# gate a reader learns to scroll past.
RETIRED = [
    ('17-high-courts.html', 33, r'(judges|judge|serving|in position)',
     'the serving strength of the High Court of Madhya Pradesh', '2025'),
    ('17-high-courts.html', 20, r'(vacanc\w*|vacant|posts? (?:empty|vacant))',
     'the vacancy count of the same court', '2025'),
    ('01b-company-rule.html', 18, r'(december)',
     "the day Fox's India Bill was defeated in the Lords", '1783'),
    ('01c-crown-and-transfer.html', 10, r'(november)',
     'the day the wagon left Tirur', '1921'),
    # a retired phrase, as well as a retired number: the seven heads were listed
    # with Article 227 twice, and these are the two heads that came out
    ('17-high-courts.html', 'the power of review', '',
     'the old list of seven heads, which counted Article 227 twice', ''),
    ('17-high-courts.html', 'the power over the subordinate judiciary', '',
     'the same old list', ''),
    ('01b-company-rule.html', 'chapter 2', '',
     'the old chapter pointer on the page that is part 2 of chapter 1', ''),
    ('01c-crown-and-transfer.html', 'chapter 3', '',
     'the same pointer on the page that is part 3 of chapter 1', ''),
    ('01a-trading-company.html', '2.1', '',
     'the old section label of the page that is now section 1.3 onward', ''),
    ('11-system-of-government.html', 'floor test was held on 19 March 2020', '',
     'the claim that the 2020 floor test took place, when the order was for the next day and a '
     'resignation overtook it', '2020'),
    ('15-state-legislature.html', 'largest any party', '',
     'the false 2023 superlative, 163 seats against 165 in 2013', '2023'),
    ('15-state-legislature.html', 'narrowed to nothing', '',
     'the claim that the 2025 opinion made a Governor remediable by deadline', '2025'),
    ('15-state-legislature.html', 'the eleven', '',
     'the count of matters on which the Council is subordinate', ''),
    ('12-union-executive.html', 'three of the fourteen questions', '',
     'the count of questions the 2025 opinion left unanswered', '2025'),
]


def reword_check(page=None, verbose=True):
    hits = []
    pages = ([page] if page else sorted({p for p, _v, _n, _w, _y in RETIRED}))
    for name in pages:
        path = os.path.join(SRC, name)
        if not os.path.exists(path):
            continue
        text = strip_tags(re.sub(r'<svg\b.*?</svg>', ' ', open(path).read(), flags=re.S))
        for p, value, noun, what, year in RETIRED:
            if p != name:
                continue
            if isinstance(value, str):
                forms = {value}
            else:
                forms = {str(value), f'{value:,}', words(value)}
            for form in forms:
                if isinstance(value, str):
                    pat = r'%s' % re.escape(form)
                else:
                    pat = (r'\b%s\b[^.;]{0,30}?\b(?:%s)\b'
                           % (re.escape(form), noun))
                for m in re.finditer(pat, text, re.I):
                    window = text[max(0, m.start() - 120):m.end() + 120]
                    # the year field is there to keep a fact out of another century,
                    # not to demand a citation: a year in the window that is not this
                    # one means a different event, and a window with no year at all is
                    # still the event being tested
                    if year and year not in window:
                        years = re.findall(r'\b(?:1[0-9]{3}|20[0-9]{2})\b', window)
                        if years:
                            continue
                    ctx = text[max(0, m.start() - 60):m.end() + 40].replace('\n', ' ')
                    hits.append((name, value, m.group(0), what, ctx))
    if verbose:
        print('\nTHE REWORD CHECK · retired values, searched in digits and in words, '
              'each against the noun that makes it a fact')
        if not hits:
            print('  no retired value survives beside its noun on any page.')
        for name, value, found, what, ctx in hits:
            print('  %s: "%s" (%s)' % (name, found, what))
            print('      ...%s...' % ctx)
    return hits


def map_counts():
    """The served station count the research station map gives for each page."""
    path = os.path.join(ROOT, 'polity', 'research', 'PACK-01', '00-STATION-MAP-ANSWERED.md')
    out = {}
    if not os.path.exists(path):
        return out
    txt = open(path, encoding='utf-8').read()
    for sec in re.split(r'\n## ', txt):
        m = re.search(r'`polity/book/src/([\w-]+)\.html`', sec)
        if not m:
            continue
        rows = re.findall(r'^\|\s*[\d.]+\s*\|\s*`?(s[0-9a-zA-Z]+-\d+|new)`?\s*\|', sec, re.M)
        out[m.group(1)] = len([r for r in rows if r != 'new'])
    return out


def station_table(page=None):
    """Prove that every page's headings can be resolved as stations, by id.

    This is the answer to a gate that reported nothing for two pages and looked
    clean: the count by id, the count by data-station and the count the research
    map gives, side by side, with a mismatch printed rather than skipped.
    """
    pages = ([os.path.join(SRC, page)] if page else
             sorted(glob.glob(os.path.join(SRC, '*.html'))))
    mc = map_counts()
    print('\nTHE STATION TABLE · headings, ids, data-station attributes and the map')
    print('  %-38s %5s %7s %9s %5s  %s' % ('page', 'heads', 'sN-M', 'data-st', 'map', 'state'))
    bad = 0
    for p in pages:
        slug = os.path.basename(p)[:-5]
        src = open(p).read()
        st, unreadable = stations(src, strict=True)
        heads = len(re.findall(r'<h2\b', src))
        by_id = len(re.findall(r'<h2 id="s[0-9a-zA-Z]+-\d+"', src))
        other = heads - by_id
        ds = len(re.findall(r'data-station="', src))
        m = mc.get(slug)
        state = []
        if unreadable:
            state.append('%d HEADING(S) UNREADABLE' % len(unreadable))
        if len(st) != heads:
            state.append('%d of %d read' % (len(st), heads))
        if m is not None and m != len(st):
            state.append('map says %d' % m)
        if state:
            bad += 1
        print('  %-38s %5d %7d %9d %5s  %s' % (slug, heads, by_id, ds,
                                               '-' if m is None else m,
                                               '; '.join(state) if state else 'ok'))
    print('\nSTATIONS: %d page(s) with a heading that could not be read or a count that '
          'disagrees with the map.' % bad)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('page', nargs='?')
    ap.add_argument('--reword', action='store_true')
    ap.add_argument('--stations', action='store_true',
                    help='one row per page: headings, ids in sN-M form, data-station, map count')
    ap.add_argument('--quiet', action='store_true')
    a = ap.parse_args(argv)
    if a.stations:
        station_table(a.page)
        return 0
    if a.reword:
        hits = reword_check(a.page, verbose=not a.quiet)
        print('\nREWORD: %d hit(s) for %d retired value(s).' % (len(hits), len(RETIRED)))
        return 0
    pages = ([os.path.join(SRC, a.page)] if a.page else
             sorted(glob.glob(os.path.join(SRC, '*.html'))))
    total = 0
    for p in pages:
        rows = unit_check(p, verbose=not a.quiet)
        total += sum(1 for r in rows if 'no base word' in r[4])
    print('\nUNIT CHECK: %d count(s) without a base on %d page(s).' % (total, len(pages)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
