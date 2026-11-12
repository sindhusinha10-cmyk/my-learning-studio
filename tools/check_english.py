#!/usr/bin/env python3
"""The General English gate: dashes, the word budget, the sentence and the register.

The module `language/english/book/src` is held to seven mechanical rules, and the rules
are the publisher's own invariants written as instructions a machine can keep:

 1. DASHES. No em dash (U+2014) and no en dash (U+2013), anywhere in the file,
    counted in the bytes and not in the rendered text.
 2. STATIONS. Every station is a `<section class="station">` with an id, a
    `data-station` of the form `Gnn` and a `data-num`, and no two stations in
    the book share an id.
 3. WORDS. A station runs to 650 words or fewer. Headings inside the station
    are counted, SVG label text and the style block are not, because a reader
    reads the station and not its stylesheet.
 4. SENTENCES. No sentence runs past 45 words. The renderer counts a sentence
    by its full stop, which is the only rule a machine can keep honestly; a
    sentence that runs long is printed with its first words so it can be found.
 5. PARTS. Every station carries the three parts in order: a rule, a trap, an
    application. The classes are `data-part="rule"`, `"trap"` and
    `"application"`, and their order in the file is the order checked.
 6. REGISTER. A blacklist of coaching vocabulary is refused by name. A
    blacklist cannot prove that the register is that of a senior civil servant;
    it can only catch the words that mark the other register, and the tool says
    so rather than implying a guarantee it cannot give.
 7. DRAWINGS. Every `<text>` inside an inline SVG declares `font-size` of 11 or
    more, because a label under 11px is a label the printer eats.

A table is required in every station: tenses, voice, concord and narration are
tabulated rather than described, and a station without one has described a
mechanism that the examination asks to be shown.

    python3 tools/check_english.py                  every page in language/english/book/src
    python3 tools/check_english.py --book DIR
    python3 tools/check_english.py --page FILE
    python3 tools/check_english.py --report X.tsv
    python3 tools/check_english.py --selftest       one control and nine seeds

Exit 0 clean, 1 a rule broke, 2 the tool could not run.
"""
import argparse
import glob
import html as htmllib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, 'language', 'english', 'book', 'src')

WORD_CEILING = 650
SENTENCE_CEILING = 45
MIN_SVG_FONT = 11.0

PARTS = ('rule', 'trap', 'application')

# The words that mark the other register. This is a blacklist and not a proof:
# it catches "shortcut" and it cannot catch a condescending sentence written
# without one. The list grows when a review finds a word it should have had.
REGISTER = (
    'trick', 'tricks', 'shortcut', 'shortcuts', 'hack', 'hacks', 'hacky',
    'super easy', 'too easy', 'easy way', 'just remember', 'remember this',
    'mug up', 'cram', 'cramming', 'rote', 'secret', 'secrets', 'magic',
    'guaranteed', 'sure shot', 'sureshot', 'quick fix', 'life saver',
    'must watch', 'no brainer', 'game changer', 'cheat', 'cheats',
)

SECTION_OPEN = re.compile(r'<section\b([^>]*)>', re.S)
ATTR = re.compile(r'([\w-]+)\s*=\s*"([^"]*)"')
TAG = re.compile(r'<(/?)([a-zA-Z][\w:-]*)((?:"[^"]*"|\'[^\']*\'|[^>"\'])*?)(/?)>', re.S)
TEXT = re.compile(r'<text\b([^>]*)>', re.S)
FONT = re.compile(r'font-size\s*=\s*"([\d.]+)"')

STYLE = re.compile(r'<style\b.*?</style>', re.S | re.I)
SCRIPT = re.compile(r'<script\b.*?</script>', re.S | re.I)
SVG = re.compile(r'<svg\b.*?</svg>', re.S | re.I)
SR_ONLY = re.compile(r'<div\b[^>]*class="[^"]*(?:sr-only|visual-twin)[^"]*"[^>]*>.*?</div>', re.S | re.I)
COMMENT = re.compile(r'<!--.*?-->', re.S)

VOID = {'br', 'hr', 'img', 'input', 'meta', 'link', 'source', 'path', 'rect',
        'circle', 'line', 'polygon', 'polyline', 'stop', 'use', 'ellipse', 'marker'}
BALANCED = {'html', 'head', 'body', 'main', 'header', 'nav', 'section', 'article',
            'aside', 'footer', 'div', 'p', 'ul', 'ol', 'li', 'h1', 'h2', 'h3', 'h4',
            'table', 'thead', 'tbody', 'tfoot', 'tr', 'th', 'td', 'caption',
            'figure', 'figcaption', 'svg', 'g', 'text', 'tspan', 'defs', 'style',
            'strong', 'em', 'b', 'i', 'span', 'sup', 'sub', 'blockquote'}


def text_of(fragment):
    """The words a reader reads: style, script, sr-only twin, and svg label text taken out."""
    fragment = STYLE.sub(' ', fragment)
    fragment = SCRIPT.sub(' ', fragment)
    fragment = SVG.sub(' ', fragment)
    fragment = SR_ONLY.sub(' ', fragment)
    fragment = COMMENT.sub(' ', fragment)
    fragment = TAG.sub(' ', fragment)
    fragment = htmllib.unescape(fragment)
    return ' '.join(fragment.split())


PROSE = re.compile(r'<(p|li|figcaption|h3|h4)\b[^>]*>(.*?)</\1>', re.S)


def prose_blocks(inner):
    """The prose of a station, one block at a time.

    A sentence runs inside a paragraph, a list item or a caption. It does not
    run across a table, because a table is a grid of labels and reading it as
    one sentence measured the cells end to end and called a nine row table a
    seventy word sentence.
    """
    inner = SR_ONLY.sub(' ', inner)
    return [text_of(m.group(2)) for m in PROSE.finditer(inner)]


def sentences_of(text):
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]


def longest_sentence(inner):
    """(words, first words) of the longest sentence in the station's prose."""
    best = (0, '')
    for block in prose_blocks(inner):
        for sentence in sentences_of(block):
            n = len(sentence.split())
            if n > best[0]:
                best = (n, sentence)
    return best


def stations_of(html):
    """[(attrs dict, inner html)] for every station, in page order."""
    out = []
    for m in SECTION_OPEN.finditer(html):
        attrs = dict(ATTR.findall(m.group(1)))
        if 'station' not in attrs.get('class', '').split():
            continue
        end = html.find('</section>', m.end())
        inner = html[m.end():end if end > 0 else len(html)]
        out.append((attrs, inner))
    return out


def check_dashes(raw, name):
    out = []
    for ch, label in (('\u2014', 'em dash'), ('\u2013', 'en dash')):
        n = raw.count(ch)
        if n:
            line = raw[:raw.index(ch)].count('\n') + 1
            out.append((name, 'DASH', '%d %s(es), the first on line %d' % (n, label, line)))
    return out


def check_structure(raw, name):
    """Tags open and close in order, for the elements this module uses."""
    out = []
    stack = []
    body = COMMENT.sub(' ', raw)
    for m in TAG.finditer(body):
        closing, tag, _attrs, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if tag not in BALANCED:
            continue
        if selfclose or tag in VOID:
            continue
        if closing:
            if not stack:
                out.append((name, 'STRUCTURE', 'a closing </%s> with nothing open' % tag))
                continue
            if stack[-1][0] != tag:
                out.append((name, 'STRUCTURE',
                            '</%s> closes a <%s> opened on line %d'
                            % (tag, stack[-1][0], stack[-1][1])))
                stack.pop()
            else:
                stack.pop()
        else:
            line = body[:m.start()].count('\n') + 1
            stack.append((tag, line))
    for tag, line in stack:
        out.append((name, 'STRUCTURE', '<%s> opened on line %d is never closed' % (tag, line)))
    return out


def check_svg_fonts(raw, name):
    out = []
    for svg in SVG.findall(raw):
        if 'data-kind="plate"' in svg:
            continue
        for m in TEXT.finditer(svg):
            size = FONT.search(m.group(1))
            if size is None:
                out.append((name, 'SVG FONT', 'a text element declares no font-size, and the '
                            'floor is %d' % MIN_SVG_FONT))
            elif float(size.group(1)) < MIN_SVG_FONT:
                out.append((name, 'SVG FONT', 'a label is set at %s, below the floor of %d'
                            % (size.group(1), MIN_SVG_FONT)))
    return out


def check_station(name, tid, inner):
    """The five rules that belong to one station."""
    out = []
    words = text_of(inner)
    count = len(words.split())
    if count > WORD_CEILING:
        out.append((tid, 'WORDS', '%d words against a ceiling of %d' % (count, WORD_CEILING)))

    n_long, long_sentence = longest_sentence(inner)
    if n_long > SENTENCE_CEILING:
        out.append((tid, 'SENTENCE', '%d words: %s ...'
                    % (n_long, ' '.join(long_sentence.split()[:8]))))

    seen = re.findall(r'data-part="([a-z]+)"', inner)
    for part in PARTS:
        if part not in seen:
            out.append((tid, 'PART', 'no data-part="%s"' % part))
    order = [p for p in seen if p in PARTS]
    if order and order != [p for p in PARTS if p in order]:
        out.append((tid, 'PART ORDER', 'the parts run %s and the order is rule, trap, '
                    'application' % ', '.join(order)))

    lowered = ' ' + re.sub(r'\s+', ' ', words.lower()) + ' '
    for word in REGISTER:
        if re.search(r'\b%s\b' % re.escape(word), lowered):
            out.append((tid, 'REGISTER', 'the word %r belongs to the other register' % word))

    if '<table' not in inner:
        out.append((tid, 'TABLE', 'no table: a mechanism the examination shows is described here'))
    return out


def check_page(path):
    raw = open(path, encoding='utf-8').read()
    name = os.path.basename(path)
    out = check_dashes(raw, name)
    out += check_structure(raw, name)
    out += check_svg_fonts(raw, name)
    stations = stations_of(raw)
    if not stations:
        out.append((name, 'NO STATION', 'the page carries no section class="station"'))
        return out, stations, raw
    for attrs, inner in stations:
        tid = attrs.get('data-station', '')
        if not re.fullmatch(r'G\d{2}', tid):
            out.append((name, 'STATION ID', '%r is not Gnn' % tid))
        if not attrs.get('id'):
            out.append((name, 'STATION ID', 'the station %s carries no id' % (tid or '?')))
        if not attrs.get('data-num'):
            out.append((name, 'STATION ID', 'the station %s carries no data-num' % (tid or '?')))
        out += check_station(name, tid or '?', inner)
    ids = [a.get('id', '') for a, _i in stations]
    for ident in set(ids):
        if ids.count(ident) > 1 and ident:
            out.append((name, 'STATION ID', 'the id %r is used %d times' % (ident, ids.count(ident))))
    return out, stations, raw


def run(book=BOOK, one=''):
    """[(file, station, rule, detail)], the station table, and the page count."""
    pages = [one] if one else sorted(glob.glob(os.path.join(book, '*.html')))
    rows, table = [], []
    seen = {}
    for path in pages:
        found, stations, _raw = check_page(path)
        for f in found:
            rows.append((os.path.basename(path),) + f if len(f) == 3 else f)
        for attrs, inner in stations:
            tid = attrs.get('data-station', '?')
            seen.setdefault(tid, []).append(os.path.basename(path))
            words = text_of(inner)
            table.append((os.path.basename(path), attrs.get('data-num', '-'), tid,
                          len(words.split()), longest_sentence(inner)[0]))
    for tid, where in seen.items():
        if len(where) > 1:
            rows.append((where[0], tid, 'STATION ID',
                         'the station id appears on %d pages' % len(where)))
    return rows, table, len(pages)


def report(rows, table, pages, write='', show_table=True):
    if show_table:
        print('| page | number | station | words | longest sentence |')
        print('|---|---|---|---:|---:|')
        for page, num, tid, words, longest in table:
            flag = '' if words <= WORD_CEILING and longest <= SENTENCE_CEILING else '  OVER'
            print('| %s | %s | %s | %d | %d%s |' % (page, num, tid, words, longest, flag))
        print()
    by_kind = {}
    for page, ident, finding, detail in rows:
        by_kind[finding] = by_kind.get(finding, 0) + 1
        print('FAIL  page=%s  station=%s  %s  %s' % (page, ident, finding, detail))
    n_stations = len(table)
    print()
    print('check_english.py: %d page(s), %d station(s), %d finding(s), exit %d'
          % (pages, n_stations, len(rows), 1 if rows else 0))
    if by_kind:
        print('  by finding: ' + ', '.join('%s %d' % (k, v) for k, v in sorted(by_kind.items())))
    if write:
        with open(write, 'w', encoding='utf-8') as fh:
            fh.write('page\tstation\tfinding\tdetail\n')
            for r in rows:
                fh.write('\t'.join(str(x) for x in r) + '\n')
        print('REPORT: %s' % write)
    if rows:
        print('ENGLISH: %d rule failure(s)' % len(rows))
        return 1
    if not n_stations:
        print('ENGLISH: no station in the book, so nothing was checked, and a gate that '
              'checked nothing has not passed: exit 1')
        return 1
    print('ENGLISH: every station is inside the word budget, under the sentence ceiling, '
          'carries its three parts and its table, and names no coaching word')
    return 0


CONTROL = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>control</title></head>
<body><main><section class="station" id="g01" data-station="G01" data-num="1.1">
<h2>1.1 A station that keeps every rule</h2>
<div data-part="rule"><h3>Rule</h3><p>The verb agrees with its subject. One sentence states it.</p>
<table><thead><tr><th>Form</th><th>Example</th></tr></thead>
<tbody><tr><td>singular</td><td>The order is issued.</td></tr></tbody></table></div>
<div data-part="trap"><h3>Trap</h3><p>A nearer noun draws the verb away from a distant subject.</p></div>
<div data-part="application"><h3>Application</h3><p>The office order was issued on Monday.</p></div>
</section></main></body></html>
"""


def _station(inner, num='1.2'):
    return ('<html><body><section class="station" id="g02" data-station="G02" '
            'data-num="%s">%s</section></body></html>' % (num, inner))


RULE = ('<div data-part="rule"><h3>Rule</h3><p>%s</p>'
        '<table><thead><tr><th>Form</th><th>Example</th></tr></thead>'
        '<tbody><tr><td>singular</td><td>The order is issued.</td></tr></tbody></table></div>')
TRAP = '<div data-part="trap"><h3>Trap</h3><p>%s</p></div>'
APP = '<div data-part="application"><h3>Application</h3><p>%s</p></div>'


def _base(rule_text='The verb agrees with its subject.', trap=True, app=True, tail=''):
    """One station that keeps every rule, so a seed can differ from it in one thing."""
    inner = RULE % rule_text
    inner += (TRAP % 'A nearer noun draws the verb away from a distant subject.') if trap else ''
    inner += (APP % 'The office order was issued on Monday.') if app else ''
    return _station(inner + tail)


def selftest():
    """The control first, then nine seeded defects, each differing from it in one thing.

    A control that passes is what makes a seed mean anything: a checker that
    failed everything would report every seed as caught and catch nothing. Each
    seed is the control with exactly one rule broken, so the finding it prints
    is the rule and not the eleven other ways the page could have been wrong.
    """
    ok = True
    good, _stations, _raw = check_page_text(CONTROL, 'control.html')
    print('CONTROL: a clean station, %d finding(s)' % len(good))
    for f in good:
        print('  CONTROL FAIL  %s  %s' % (f[1], f[2]))
    if good:
        print('CONTROL FAILED: the gate refuses a page that keeps every rule, so a seed '
              'below would say nothing')
        return 1

    # long but lawful sentences, so the budget is the only rule this seed breaks
    filler = ' '.join(['The department records its decision here.'] * 120)
    long_sentence = ('The department examined the proposal and the estimates and the '
                     'comments of the finance department and the observations of the '
                     'accountant general and the reply of the collector and the remarks '
                     'of the standing committee before it recorded a decision that it '
                     'would place before the cabinet in the following week of the month.')
    seeds = [
        ('an em dash in a paragraph',
         _base(rule_text='a rule \u2014 a trap'), 'DASH'),
        ('an en dash in a paragraph',
         _base(rule_text='a rule \u2013 a trap'), 'DASH'),
        ('a station of %d words' % len(filler.split()),
         _base(rule_text=filler), 'WORDS'),
        ('a sentence of %d words' % len(long_sentence.split()),
         _base(rule_text=long_sentence), 'SENTENCE'),
        ('a station with no trap', _base(trap=False), 'PART'),
        ('a station whose parts are out of order',
         _station(TRAP % 'x' + RULE % 'y' + APP % 'z'), 'PART ORDER'),
        ('a station that says shortcut', _base(rule_text='a shortcut to the answer'), 'REGISTER'),
        ('a station with no table',
         _station('<div data-part="rule"><p>x</p></div>'
                  + TRAP % 'y' + APP % 'z'), 'TABLE'),
        ('a drawing labelled at 9px',
         _base(tail='<svg viewBox="0 0 100 40" data-kind="strip">'
                     '<text x="4" y="20" font-size="9">a label</text></svg>'), 'SVG FONT'),
        ('a section that is never closed', _base().replace('</section>', ''), 'STRUCTURE'),
    ]
    for name, html, want in seeds:
        found, _s, _r = check_page_text(html, 'seed.html')
        kinds = sorted(set(f[1] for f in found))
        caught = kinds == [want]
        ok = ok and caught
        print('%s: %s  (finding(s): %s)' %
              ('CAUGHT' if caught else 'MISSED', name, ', '.join(kinds) or 'none'))
    print()
    print(('PASS: the control held and every seeded defect was caught, one rule at a time'
           if ok else 'FAIL: a seeded defect went unseen, so the ruler is not a gate'))
    return 0 if ok else 1


def check_page_text(raw, name):
    """check_page over a string, so the selftest needs no fixture on disk."""
    out = check_dashes(raw, name)
    out += check_structure(raw, name)
    out += check_svg_fonts(raw, name)
    stations = stations_of(raw)
    if not stations:
        out.append((name, 'NO STATION', 'no station'))
        return out, stations, raw
    for attrs, inner in stations:
        out += check_station(name, attrs.get('data-station', '?'), inner)
    return out, stations, raw


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--book', default=BOOK)
    ap.add_argument('--page', default='')
    ap.add_argument('--report', default='')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.page:
        if not os.path.exists(a.page):
            print('check_english.py: %s is not a file' % a.page)
            return 2
    elif not os.path.isdir(a.book):
        print('check_english.py: %s is not a directory' % a.book)
        return 2
    rows, table, pages = run(a.book, a.page)
    if not pages:
        print('check_english.py: no source page under %s' % a.book)
        return 2
    return report(rows, table, pages, a.report)


if __name__ == '__main__':
    sys.exit(main())
