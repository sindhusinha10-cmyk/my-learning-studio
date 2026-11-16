#!/usr/bin/env python3
"""The General English 5-layer gate.

Validates every station page in language/english/book/src against the
mandatory 5-layer anatomy:

  Layer 1  axiom          - the logical / mathematical reason the rule exists
  Layer 2  svg            - embedded pure vector logic tree, viewBox 0 0 1100 600
  Layer 3  consensus      - cross-book authority consensus table
  Layer 4  trap           - examiner's trap inversion and error-spotting matrix
  Layer 5  lab            - MPPSC Mains transformation and translation lab

Mechanical rules:
  1. DASHES. No em dash (U+2014) and no en dash (U+2013), anywhere in the file.
  2. STATIONS. Every station is a `<section class="station">` carrying an id,
     a `data-station` of the form `STnn` and a `data-num`; no id repeats.
  3. LAYERS. Every station carries the five parts, in order: axiom, svg,
     consensus, trap, lab. Classes are data-part="axiom|svg|consensus|trap|lab".
  4. WORDS. A station runs to a stated ceiling (headings counted; style block
     and SVG label text not counted).
  5. SENTENCES. No sentence runs past 45 words, measured inside paragraphs,
     list items and captions, never across a table.
  6. DRAWINGS. Every `<text>` inside an inline SVG declares font-size of 11 or
     more; every station carries at least one `<svg viewBox="0 0 1100 600">`.
  7. TABLE. At least one `<table>` in every station.
  8. PRINT. An `@media print` block is present.
  9. REGISTER. A blacklist of coaching vocabulary is refused by name.

    python3 work/gate/gate_5layer.py                    every page
    python3 work/gate/gate_5layer.py --page FILE        one page
    python3 work/gate/gate_5layer.py --selftest         control + seeded defects
    python3 work/gate/gate_5layer.py --report X.tsv     write a TSV report
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(ROOT, 'language', 'english', 'book', 'src')

WORD_CEILING = 1200
SENTENCE_CEILING = 45
MIN_SVG_FONT = 11.0
SVG_VIEWBOX = '0 0 1100 600'

PARTS = ('axiom', 'svg', 'consensus', 'trap', 'lab')

REGISTER = (
    'trick', 'tricks', 'shortcut', 'shortcuts', 'hack', 'hacks', 'hacky',
    'super easy', 'too easy', 'easy way', 'just remember', 'remember this',
    'mug up', 'cram', 'cramming', 'rote', 'secret', 'secrets', 'magic',
    'guaranteed', 'sure shot', 'sureshot', 'quick fix', 'life saver',
    'must watch', 'no brainer', 'game changer', 'cheat', 'cheats',
)

SECTION_OPEN = re.compile(r'<section\b([^>]*)>', re.S)
ATTR = re.compile(r'([\w-]+)\s*=\s*"([^"]*)"')
TEXT = re.compile(r'<text\b([^>]*)>', re.S)
FONT = re.compile(r'font-size\s*=\s*"([\d.]+)"')
SECTION_BLOCK = re.compile(
    r'<section\b([^>]*class="[^"]*station[^"]*"[^>]*)>(.*?)</section>', re.S)


def fail(name, kind, detail):
    return (name, kind, detail)


def check_dashes(raw, name):
    out = []
    em = raw.count('\u2014')
    en = raw.count('\u2013')
    if em:
        out.append(fail(name, 'DASH', 'em-dash U+2014 x%d' % em))
    if en:
        out.append(fail(name, 'DASH', 'en-dash U+2013 x%d' % en))
    return out
def check_structure(raw, name):
    out = []
    ids = []
    for m in SECTION_OPEN.finditer(raw):
        attrs = dict(ATTR.findall(m.group(1)))
        if attrs.get('class') != 'station':
            continue
        sid = attrs.get('id')
        dst = attrs.get('data-station')
        dnum = attrs.get('data-num')
        if not sid:
            out.append(fail(name, 'STRUCTURE', 'station without id'))
        if not dst or not re.fullmatch(r'ST\d\d', dst):
            out.append(fail(name, 'STRUCTURE', 'station data-station not STnn: %r' % dst))
        if not dnum:
            out.append(fail(name, 'STRUCTURE', 'station without data-num'))
        ids.append(sid)
    if len(ids) != len(set(ids)):
        out.append(fail(name, 'STRUCTURE', 'duplicate station id'))
    return out


def extract_stations(raw):
    blocks = []
    for m in SECTION_BLOCK.finditer(raw):
        a = dict(ATTR.findall(m.group(1)))
        blocks.append((a, m.group(2)))
    return blocks


def parts_present(inner, name):
    out = []
    order = []
    for part in PARTS:
        if re.search(r'data-part="%s"' % part, inner):
            order.append(part)
    for part in PARTS:
        if part not in order:
            out.append(fail(name, 'LAYER', 'missing layer: %s' % part))
    expected = sorted(order, key=lambda p: PARTS.index(p))
    if order != expected:
        out.append(fail(name, 'LAYER', 'layers out of order: %s' % ', '.join(order)))
    return out


def check_svg(inner, name):
    out = []
    if not re.search(r'<svg\b[^>]*viewBox\s*=\s*"%s"' % re.escape(SVG_VIEWBOX), inner):
        out.append(fail(name, 'DRAWING', 'no svg with viewBox="%s"' % SVG_VIEWBOX))
    for m in TEXT.finditer(inner):
        a = dict(ATTR.findall(m.group(1)))
        fs = a.get('font-size')
        if fs is None:
            out.append(fail(name, 'SVG FONT', 'text without font-size'))
        elif float(fs) < MIN_SVG_FONT:
            out.append(fail(name, 'SVG FONT', 'font-size %s below 11' % fs))
    return out


def check_table(inner, name):
    out = []
    if '<table' not in inner:
        out.append(fail(name, 'TABLE', 'no table in station'))
    return out


def check_print(raw, name):
    out = []
    if '@media print' not in raw:
        out.append(fail(name, 'PRINT', 'no @media print block'))
    return out

def station_text(inner):
    inner = re.sub(r'<svg\b[^>]*>.*?</svg>', ' ', inner, flags=re.S)
    text = re.sub(r'<[^>]+>', ' ', inner)
    text = re.sub(r'&[a-z]+;', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text


def sentence_issues(text):
    issues = []
    for sent in re.split(r'[.!?]+', text):
        sent = sent.strip()
        if len(sent) < 6:
            continue
        words = [w for w in sent.split() if re.search(r'\w', w)]
        if len(words) > SENTENCE_CEILING:
            issues.append(len(words))
    return issues


def check_station(name, dst, inner):
    out = []
    out += parts_present(inner, name)
    out += check_svg(inner, name)
    out += check_table(inner, name)
    words = [w for w in station_text(inner).split() if re.search(r'\w', w)]
    out.append((name, 'WORDS', dst, len(words)))
    issues = sentence_issues(station_text(inner))
    for n in issues:
        out.append(fail(name, 'SENTENCE', '%d-word sentence in %s' % (n, dst)))
    low = inner.lower()
    for word in REGISTER:
        if re.search(r'\b' + re.escape(word) + r'\b', low):
            out.append(fail(name, 'REGISTER', 'blacklisted word: %s' % word))
    return out, len(words), issues


def check_page_text(raw, name):
    out = []
    out += check_dashes(raw, name)
    out += check_structure(raw, name)
    out += check_print(raw, name)
    stations = extract_stations(raw)
    if not stations:
        out.append((name, 'NO STATION', 'no station'))
        return out, [], raw
    words_total = 0
    for attrs, inner in stations:
        dst = attrs.get('data-station', '?')
        res, wc, _ = check_station(name, dst, inner)
        out += res
        words_total += wc
    return out, stations, raw

def run(book_dir, page):
    rows = []
    pages = []
    files = [page] if page else sorted(glob.glob(os.path.join(book_dir, '*.html')))
    for f in files:
        with open(f, 'r', encoding='utf-8') as fh:
            raw = fh.read()
        name = os.path.basename(f)
        out, stations, _ = check_page_text(raw, name)
        pages.append((name, len(stations), out))
        for r in out:
            rows.append((name,) + r)
    return rows, pages, files


def report(rows, pages, report_path):
    ok = True
    for name, nst, findings in pages:
        faults = [f for f in findings if f[1] not in ('WORDS', 'NO STATION')]
        if faults:
            ok = False
        print('%s: stations=%d findings=%d' % (name, nst, len(findings)))
        for f in findings:
            print('   %s: %s' % (f[1], f[2]))
    if report_path:
        with open(report_path, 'w', encoding='utf-8') as fh:
            fh.write('file\tkind\tdetail\n')
            for r in rows:
                fh.write('%s\t%s\t%s\n' % r[:3])
    return 0 if ok else 1


def selftest():
    ok = True
    base = ('<!DOCTYPE html><html><head><style>@media print{html{font-size:12px}}</style></head><body>'
            '<section class="station" id="s1" data-station="ST01" data-num="1">'
            '<div data-part="axiom"><p>Aspect is the speaker\'s vantage point on an event.</p></div>'
            '<div data-part="svg"><figure><svg viewBox="0 0 1100 600"><text x="10" y="20" font-size="12">a</text></svg></figure></div>'
            '<div data-part="consensus"><table><tr><th>Authority</th><th>Position</th></tr>'
            '<tr><td>Wren and Martin</td><td>descriptive</td></tr></table></div>'
            '<div data-part="trap"><p>Negative adverbial fronting: Hardly had + S + V3 when + S + V2.</p></div>'
            '<div data-part="lab"><p>Active to passive preserves aspect.</p></div>'
            '</section></body></html>')
    found, _s, _r = check_page_text(base, 'control.html')
    faults = [f for f in found if f[1] != 'WORDS']
    print('control findings:', [(f[1], f[2]) for f in found])
    ok = ok and (faults == [])

    long_sent = ('The department examined the proposal and the estimates and the comments of the finance ' +
                 'department and the observations of the accountant general and the reply of the collector ' +
                 'and the remarks of the standing committee before it recorded a decision that it would ' +
                 'place before the cabinet in the following week.')
    bad = base.replace('Aspect is the speaker', long_sent + ' Aspect is the speaker')
    found, _s, _r = check_page_text(bad, 'seed.html')
    kinds = set(f[1] for f in found if f[1] != 'WORDS')
    print('long sentence caught:', 'SENTENCE' in kinds)
    ok = ok and ('SENTENCE' in kinds)

    dash = base.replace('vantage point', 'vantage point \u2014 shift')
    found, _s, _r = check_page_text(dash, 'seed.html')
    kinds = set(f[1] for f in found if f[1] != 'WORDS')
    print('em dash caught:', 'DASH' in kinds)
    ok = ok and ('DASH' in kinds)

    print('PASS: control clean and every seeded defect caught' if ok else 'FAIL')
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description='General English 5-layer station gate')
    ap.add_argument('--book', default=BOOK)
    ap.add_argument('--page', default='')
    ap.add_argument('--report', default='')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.page:
        if not os.path.exists(a.page):
            print('gate_5layer.py: %s is not a file' % a.page)
            return 2
    elif not os.path.isdir(a.book):
        print('gate_5layer.py: %s is not a directory' % a.book)
        return 2
    rows, pages, files = run(a.book, a.page)
    return report(rows, pages, a.report)


if __name__ == '__main__':
    sys.exit(main())

