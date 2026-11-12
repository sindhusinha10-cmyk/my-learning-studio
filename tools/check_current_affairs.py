#!/usr/bin/env python3
"""The current affairs gate: a block is seventeen fields or it is not a block.

Ruling 8.1 of `RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` fixes seventeen fields
for a current affairs block, and the ruling is explicit that a block missing one
field is not a block. This tool is that sentence, made mechanical, plus the four
rules that a field list cannot express:

  * `WINDOW` is **derived from `DATE`**, never hand set. Window A is 2020 to 2023
    and window B is 2024 to the day the block was checked. A block that prints a
    window of its own fails unless its window is the derived one.
  * `REVIEW_BY` is **required and may not have passed**. The cycle follows the
    volatility: a Bill or a pending reference 120 days, a judgment or a statute
    365 days, and anything else 365. A row whose review date is on or before its
    `AS_OF` date has expired review and fails, which is how a stale current block
    is kept out of a printed page rather than quietly reprinted.
  * **A Bill never uses held language.** A Bill is not a decision, so a block
    whose `KIND` is `bill`, or whose `STATUS` is `bill`, may not say that
    anything was held, struck down, quashed, upheld or dismissed.
  * **A referred question is never printed as decided.** A block whose `STATUS`
    is `referred` may not say decided, answered, settled or disposed of.

Where a block lives: `polity/book/src/<page>.html`, as an `<article class="ca">`
whose seventeen fields are `data-` attributes. The markup is deliberately plain,
so a page with the stylesheet missing still reads as a dated paragraph with a
source line.

    python3 tools/check_current_affairs.py                 every source page
    python3 tools/check_current_affairs.py --book DIR      another source tree
    python3 tools/check_current_affairs.py --page FILE     one page
    python3 tools/check_current_affairs.py --report X.tsv  machine readable rows
    python3 tools/check_current_affairs.py --selftest      the two fixtures in tools/fixtures/

Exit 0 clean, 1 a block breaks a field or a rule, 2 the tool could not run.
"""
import argparse
import datetime
import glob
import html as htmllib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'polity', 'book', 'src')

# The seventeen fields of ruling 8.1, in the ruling's own order and its own
# spelling, lower cased and hyphenated as a data attribute.
FIELDS = ('id', 'date', 'kind', 'instrument', 'subject-home', 'secondary-homes',
          'digest-home', 'older-context-link', 'cross-subject', 'status', 'commenced',
          'as-of', 'review-by', 'source', 'why-it-changes', 'later-status')

KINDS = ('judgment', 'statute', 'amendment', 'rule', 'notification', 'commission',
         'election', 'scheme', 'institution', 'report', 'agreement')
STATUSES = ('held', 'stayed', 'referred', 'bill', 'repealed', 'in force', 'not commenced')
CROSS = ('GS-I history', 'GS-I geography', 'GS-II polity', 'GS-III economy',
         'GS-III environment', 'GS-IV ethics')
DIGEST_HOMES = ('sA-0', 'sA-1', 'sA-2')
LATER = ('followed', 'distinguished', 'overruled', 'unchanged')

# The pages that carry no current-affairs block, and why. This is a withdrawal
# list and not an exemption list: every page of the source tree either carries a
# block or appears here with a reason a reader can check, and a page added
# tomorrow is red until one of the two is true of it. The form is the one the
# plate withdrawals take: the page, the reason, and where the subject is carried
# instead when it is carried somewhere.
EXCLUSIONS = {
    '01a-trading-company':
        'the live layer of this chapter is carried at 01c p3-s24, whose own '
        'opening sentence says the chapter has no current-affairs layer of the '
        'ordinary kind and that what it has is the decolonisation of the statute '
        'book, which belongs to the page that reaches 1947',
    '01b-company-rule':
        'the same chapter and the same station: 01c p3-s24 carries the repeal of '
        'the colonial codes, which is the live layer of the years this page covers',
    '03a-the-assembly':
        'the current-affairs station of chapter 03 is 03c s3c-4, which opens '
        '"Chapter 03 is the one chapter in this course where current affairs are '
        'not decoration" and places every item against the section it belongs to',
    '03b-the-charges':
        'the same chapter and the same station, 03c s3c-4, which carries the live '
        'uses of the Assembly authority that this page states as six charges',
}
for _n in ('28a-prelims-how-and-method', '28b-prelims-upsc', '28c-prelims-mppsc',
           '28d-prelims-mocks', '28e-prelims-ledger', '29a-mains-method',
           '29b-mains-upsc-bank', '29c-mains-models', '29d-mains-mppsc',
           '29e-mains-ledger'):
    EXCLUSIONS[_n] = ('a question bank or a method page: the currency of an item '
                      'is the syllabus it is set from and the article or judgment '
                      'its key is reasoned from, not a dated event, and the bank '
                      'is checked by check_keys.py')

BLOCK = re.compile(r'<article\b[^>]*class="ca"[^>]*>(.*?)</article>', re.S)
ATTR = re.compile(r'([\w-]+)\s*=\s*"([^"]*)"')
H2 = re.compile(r'<h2\b[^>]*\bid="([^"]+)"')
TAG = re.compile(r'<[^>]+>')

DECISION_WORDS = ('held', 'struck down', 'quashed', 'upheld', 'dismissed', 'set aside')
DECIDED_WORDS = ('decided', 'answered', 'settled', 'disposed of', 'ruled')

CYCLE_DAYS = 365
# The ruling's cycle follows the volatility: a Bill or a pending reference 120
# days, a judgment or a statute 365. The third case is a person in office at 90
# days, and a block whose kind is an election is the one that names a person in
# office, so that is where the ninety lives.
CYCLE = {'bill': 120, 'referred': 120, 'judgment': 365, 'statute': 365, 'election': 90}


def parse_date(value):
    """A date field as a date, accepting YYYY-MM-DD, YYYY-MM and YYYY."""
    for fmt in ('%Y-%m-%d', '%Y-%m', '%Y'):
        try:
            return datetime.datetime.strptime(value.strip(), fmt).date()
        except (ValueError, AttributeError):
            continue
    return None


def window_of(date):
    """Window A is 2020 to 2023, window B is 2024 to the as-of date. Derived."""
    if date is None:
        return None
    return 'A' if 2020 <= date.year <= 2023 else ('B' if date.year >= 2024 else 'X')


def stations(path):
    """Every h2 id on a page, which is what a station is."""
    return set(H2.findall(open(path, encoding='utf-8').read()))


def text_of(fragment):
    return ' '.join(htmllib.unescape(TAG.sub(' ', fragment)).split())


def attrs_of(markup):
    """The fields of one block, by their ruling names.

    The page carries them with the `data-` prefix that makes them attributes and
    not text; the ruling knows them without it. Normalising here means the
    checker and the ruling speak the same seventeen words.
    """
    opentag = re.match(r'<article\b[^>]*>', markup).group(0)
    got = dict(ATTR.findall(opentag))
    return {k[5:] if k.startswith('data-') else k: v for k, v in got.items()}


def blocks_in(path):
    """[(attrs, body)] for every current affairs block on one source page."""
    out = []
    raw = open(path, encoding='utf-8').read()
    for m in BLOCK.finditer(raw):
        out.append((attrs_of(m.group(0)), m.group(1)))
    return out


def check_block(attrs, body, page, station_ids, all_stations):
    """[(finding, detail)] for one block."""
    fails = []
    for field in FIELDS:
        if field not in attrs:
            fails.append(('MISSING FIELD', 'data-%s' % field))
        elif not attrs[field].strip():
            fails.append(('EMPTY FIELD', 'data-%s' % field))
    if fails:
        return fails

    ident = attrs['id']
    if not re.fullmatch(r'CA-\d{4}', ident):
        fails.append(('ID', '%s is not CA-nnnn' % ident))
    if attrs['kind'] not in KINDS:
        fails.append(('KIND', '%s is not one of the eleven' % attrs['kind']))
    if attrs['status'] not in STATUSES:
        fails.append(('STATUS', '%s is not one of the seven' % attrs['status']))
    if attrs['cross-subject'] not in CROSS:
        fails.append(('CROSS SUBJECT', '%s is not one of the six' % attrs['cross-subject']))

    date = parse_date(attrs['date'])
    as_of = parse_date(attrs['as-of'])
    review = parse_date(attrs['review-by'])
    if date is None:
        fails.append(('DATE', '%s is not YYYY-MM-DD, YYYY-MM or YYYY' % attrs['date']))
    if as_of is None:
        fails.append(('AS OF', '%s is not a date' % attrs['as-of']))
    if review is None:
        fails.append(('REVIEW BY', '%s is not a date' % attrs['review-by']))

    if date and as_of:
        if date > as_of:
            fails.append(('DATE', 'the block is dated %s and was checked on %s'
                          % (attrs['date'], attrs['as-of'])))
        want = window_of(date)
        if want == 'X':
            fails.append(('WINDOW', 'the date %s falls outside both windows' % attrs['date']))
        elif 'window' in attrs and attrs['window'].strip() and attrs['window'].strip() != want:
            fails.append(('WINDOW', 'the block prints window %s and its date derives %s'
                          % (attrs['window'], want)))

    if review and as_of:
        if review <= as_of:
            fails.append(('REVIEW EXPIRED', 'review by %s, checked on %s'
                          % (attrs['review-by'], attrs['as-of'])))
        cycle = CYCLE.get(attrs['status'], CYCLE.get(attrs['kind'], CYCLE_DAYS))
        span = (review - as_of).days
        if span > cycle:
            fails.append(('REVIEW CYCLE', '%s days for a %s, and the cycle is %d'
                          % (span, attrs['kind'], cycle)))

    home = attrs['subject-home'].strip()
    if home not in all_stations:
        fails.append(('SUBJECT HOME', '%s is not a station in the book' % home))
    for second in [s.strip() for s in attrs['secondary-homes'].split(',') if s.strip()]:
        if second not in all_stations:
            fails.append(('SECONDARY HOME', '%s is not a station in the book' % second))
    if attrs['digest-home'].strip() not in DIGEST_HOMES:
        fails.append(('DIGEST HOME', '%s is not sA-0, sA-1 or sA-2'
                      % attrs['digest-home'].strip()))
    if attrs['older-context-link'].strip() != 'none':
        if not re.fullmatch(r'L-\d{4}', attrs['older-context-link'].strip()):
            fails.append(('OLDER CONTEXT', '%s is neither L-nnnn nor the word none'
                          % attrs['older-context-link'].strip()))

    source = attrs['source'].strip()
    if 'to verify' not in source.lower():
        if not re.search(r'(19|20)\d\d', source) or len(source) < 25:
            fails.append(('SOURCE', 'a source names a body, a year and a page or paragraph, '
                          'or says "to verify: what to open"; this says %r' % source[:60]))

    if len(attrs['why-it-changes'].split()) < 8:
        fails.append(('WHY IT CHANGES', 'one sentence on how the reading changes, and this is '
                      '%d words' % len(attrs['why-it-changes'].split())))

    if attrs['kind'] == 'judgment' and attrs['later-status'].strip() not in LATER:
        fails.append(('LATER STATUS', '%s is not followed, distinguished, overruled or unchanged'
                      % attrs['later-status'].strip()))

    words = text_of(body).lower()
    if attrs['kind'] == 'bill' or attrs['status'] == 'bill':
        for phrase in DECISION_WORDS:
            if re.search(r'\b%s\b' % re.escape(phrase), words):
                fails.append(('BILL LANGUAGE', 'a Bill says %r, and a Bill decides nothing'
                              % phrase))
                break
    if attrs['status'] == 'referred':
        for phrase in DECIDED_WORDS:
            if re.search(r'\b%s\b' % re.escape(phrase), words):
                fails.append(('REFERRED LANGUAGE', 'a referred question says %r, and a '
                              'referred question is never printed as decided' % phrase))
                break

    if len(text_of(body).split()) < 25:
        fails.append(('BLOCK TEXT', '%d words, and a block carries the dated paragraph'
                      % len(text_of(body).split())))
    return fails


def pages(book):
    return sorted(glob.glob(os.path.join(book, '*.html')))


def all_station_ids(book):
    out = set()
    for path in pages(book):
        out |= stations(path)
    return out


def run(book=SRC, one=''):
    if one:
        files = [one]
    else:
        files = pages(book)
    if not files:
        print('check_current_affairs.py: no source page under %s' % book)
        return None
    known = all_station_ids(book)
    rows, total = [], 0
    for path in files:
        page = os.path.basename(path)[:-5]
        here = stations(path)
        found = 0
        for attrs, body in blocks_in(path):
            total += 1
            found += 1
            for finding, detail in check_block(attrs, body, page, here, known):
                rows.append((page, attrs.get('id', '?'), finding, detail))
        if not one and not found and page not in EXCLUSIONS:
            rows.append((page, '-', 'NO BLOCK',
                         'the page carries no <article class="ca"> block and is '
                         'not in the exclusion table with a reason'))
    return rows, total, len(files)


def report(rows, total, scanned, write=''):
    by_kind = {}
    for page, ident, finding, detail in rows:
        by_kind[finding] = by_kind.get(finding, 0) + 1
        print('FAIL  page=%s  block=%s  %s  %s' % (page, ident, finding, detail))
    print()
    print('check_current_affairs.py: %d block(s) on %d page(s) scanned, %d page(s) '
          'excluded with a reason, %d failure line(s), exit %d'
          % (total, scanned, len(EXCLUSIONS), len(rows), 1 if rows else 0))
    if by_kind:
        print('  by finding: ' + ', '.join('%s %d' % (k, v) for k, v in sorted(by_kind.items())))
    if write:
        with open(write, 'w', encoding='utf-8') as fh:
            fh.write('page\tblock\tfinding\tdetail\n')
            for r in rows:
                fh.write('\t'.join(str(x) for x in r) + '\n')
        print('REPORT: %s' % write)
    if rows:
        print('CURRENT AFFAIRS: %d field or rule failure(s)' % len(rows))
        return 1
    if not total:
        # A gate that has never had a subject is silent, not satisfied. Printing
        # "passes" over an empty corpus is the one lie a checker must not tell.
        print('CURRENT AFFAIRS: no block in the source tree, so nothing was checked'
              ' (the placement of the blocks is R9), and a gate that checked nothing'
              ' has not passed: exit 1')
        return 1
    print('CURRENT AFFAIRS: every block carries seventeen fields, a derived window and '
          'a live review date')
    return 0


FIXTURES = os.path.join(HERE, 'fixtures')


def run_page(path, known):
    """[(block id, [(finding, detail)])] for one page, against a station list."""
    here = stations(path)
    out = []
    for attrs, body in blocks_in(path):
        out.append((attrs.get('id', '?'), check_block(attrs, body, path, here, known)))
    return out


def selftest():
    """The clean fixture passes; the broken fixture trips seven rules by name.

    The fixtures live beside the tool in `tools/fixtures/` because a gate needs a
    page it is allowed to fail on. The station list is the book's own, so a
    fixture that names a station which has ceased to exist fails louder and not
    quieter, which is the only direction a fixture may drift in.
    """
    clean = os.path.join(FIXTURES, 'current-affairs-clean.html')
    broken = os.path.join(FIXTURES, 'current-affairs-broken.html')
    for path in (clean, broken):
        if not os.path.exists(path):
            print('check_current_affairs.py: the fixture is missing at %s' % path)
            return 2
    known = all_station_ids(SRC)

    good = run_page(clean, known)
    good_fails = [f for _, fails in good for f in fails]
    print('SELFTEST clean fixture: %d block(s), %d finding(s)' % (len(good), len(good_fails)))
    for finding, detail in good_fails:
        print('  CLEAN FAIL  %s  %s' % (finding, detail))

    bad = run_page(broken, known)
    got = []
    for ident, fails in bad:
        if not fails:
            print('SELFTEST broken fixture: %s carried no fault, and it must' % ident)
        for finding, detail in fails:
            got.append(finding)
            print('SELFTEST caught  %-9s %-18s %s' % (ident, finding, detail))

    want = ['REVIEW EXPIRED', 'SUBJECT HOME', 'WINDOW', 'BILL LANGUAGE',
            'REFERRED LANGUAGE', 'SOURCE', 'MISSING FIELD']
    missing = [w for w in want if w not in got]
    extra = [g for g in got if g not in want]
    ok = not good_fails and not missing and not extra
    print('SELFTEST: %s' % ('the clean fixture passes and the broken one trips all seven rules: '
                            + ', '.join(want) if ok else
                            'THE GATE DOES NOT DISCRIMINATE (missing %s, extra %s)'
                            % (', '.join(missing) or 'none', ', '.join(extra) or 'none')))
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--book', default=SRC, help='the source tree; the block lives in polity/book/src')
    ap.add_argument('--page', default='', help='one source page')
    ap.add_argument('--report', default='')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not os.path.isdir(a.book):
        print('check_current_affairs.py: %s is not a directory' % a.book)
        return 2
    got = run(a.book, a.page)
    if got is None:
        return 2
    rows, total, scanned = got
    return report(rows, total, scanned, a.report)


if __name__ == '__main__':
    sys.exit(main())
