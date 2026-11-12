#!/usr/bin/env python3
"""The self-containment gate: the reader never has to leave the page.

Per SELF-CONTAINMENT-STANDARD-01.md, four checks, each with the false-positive
rule that keeps it honest, because a gate that cries wolf is turned off.

  1. ABBREVIATION. Every token matching \\b[A-Z]{3,6}\\b is taken at its first
     use on the page, and it passes when a bracket within 140 characters after
     it holds a word of four letters or more starting with the same letter, or
     the same letters spaced (U P S C). Roman numerals and the tokens inside
     figure labels are skipped. A token that appears only inside an svg's text
     is skipped and counted apart, because a plate prints its own words.
  2. BARE REFERENCE. A sentence that is only `Article 21.`, `Section 12.`,
     `Article 21(2).` or `the Article` fails. A cell used as a heading is
     skipped.
  3. FIGURE WORDS. A figure holding an svg needs a caption of 15 words or more
     and a text key, a data twin or a `<desc>` of 20 words or more inside the
     same figure. A caption that is a quotation is skipped and counted.
  4. CROSS REFERENCE. A `see chapter N` or `see station X` must sit in a
     paragraph that also names the thing: the paragraph keeps 25 words of its
     own beyond the pointer.

    python3 tools/check_selfcontained.py                 per page: used, expanded, share
    python3 tools/check_selfcontained.py --strict        exit 1 when a rule is broken
    python3 tools/check_selfcontained.py --book DIR
    python3 tools/check_selfcontained.py --report X.tsv
    python3 tools/check_selfcontained.py --selftest      the fixture with four faults

Exit 0 clean, 1 a failure was found, 2 the tool could not run. The starting
share the planner measured is 120 distinct abbreviations across 32 pages and 12
expanded, ten per cent; this tool prints the number it finds and the command.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, 'polity', 'book')
FIXTURES = os.path.join(HERE, 'fixtures')
WINDOW = 140
MIN_CAPTION_WORDS = 15
MIN_KEY_WORDS = 20
MIN_PARA_WORDS = 25
ROMAN = re.compile(r'^(?:[IVXLC]+)$')
STOP = {'THE', 'AND', 'FOR', 'NOT', 'ALL', 'ONE', 'TWO', 'TEN', 'NEW', 'LAW', 'ACT', 'YES',
        'BUT', 'WHO', 'WHY', 'HOW', 'ITS', 'HIS', 'HER', 'ARE', 'WAS', 'HAS', 'HAD', 'YOU'}


def text_of(html):
    body = re.sub(r'<(script|style)\b.*?</\1>', ' ', html, flags=re.S)
    body = re.sub(r'<svg\b.*?</svg>', ' ', body, flags=re.S)
    return re.sub(r'<[^>]+>', ' ', body)


def svg_text_of(html):
    return ' '.join(re.sub(r'<[^>]+>', ' ', ' '.join(
        re.findall(r'<svg\b.*?</svg>', html, re.S))).split())


def _expanded_in(window, abbr):
    """A bracket within the window that explains the token."""
    for m in re.finditer(r'\(([^)]{3,})\)', window):
        inner = m.group(1)
        if re.search(r'\b[A-Za-z]{4,}', inner):
            words = re.findall(r'\b[A-Za-z]{2,}', inner)
            # the same letters spaced: U P S C, or U.P.S.C
            spaced = re.sub(r'[^A-Za-z]', '', inner).upper()
            if spaced.startswith(abbr):
                return True
            first = abbr[0].lower()
            if any(w[0].lower() == first and len(w) >= 4 for w in words):
                return True
        if re.search(r'\b%s\b' % re.escape(abbr), inner):
            return True
    return False


def abbreviations(text, svg_only=''):
    """[(abbr, expanded)] for first uses on the page, and the svg-only ones."""
    out, skip = [], []
    seen = set()
    for m in re.finditer(r'\b([A-Z]{3,6})\b', text):
        a = m.group(1)
        if a in seen or a in STOP or ROMAN.match(a):
            continue
        seen.add(a)
        window = text[m.start():m.start() + WINDOW]
        out.append((a, _expanded_in(window, a)))
    for m in re.finditer(r'\b([A-Z]{3,6})\b', svg_only):
        a = m.group(1)
        if a in seen or a in STOP or ROMAN.match(a):
            continue
        seen.add(a)
        skip.append(a)
    return out, skip


def bare_article(text):
    bad = []
    for s in re.split(r'(?<=[.!?])\s+', text):
        t = s.strip()
        if re.fullmatch(r'(Article|article|Section|section|Art\.)\s+\d+[A-Za-z]?(?:\(\d+\))?\.?', t):
            bad.append(t)
        elif re.fullmatch(r'[Tt]he Article\.?', t):
            bad.append(t)
    return bad


def figure_words(html):
    """[(slug, words, keyed)] for every figure with an svg that falls short."""
    bad, quoted = [], 0
    for m in re.finditer(r'<figure\b[^>]*>.*?</figure>', html, re.S):
        block = m.group(0)
        if '<svg' not in block:
            continue
        slug = re.search(r'data-slug="([^"]+)"', block)
        cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', block, re.S)
        cap_text = re.sub(r'<[^>]+>', ' ', cap.group(1)) if cap else ''
        words = len(cap_text.split())
        if cap_text.strip().startswith(('\u201c', '"', "'")):
            quoted += 1
            continue
        key = ('data-slots=' in block or 'pinlegend' in block or '<table' in block
               or 'WHAT THIS SHOWS' in block)
        desc = re.search(r'<desc[^>]*>(.*?)</desc>', block, re.S)
        desc_words = len(re.sub(r'<[^>]+>', ' ', desc.group(1)).split()) if desc else 0
        if words < MIN_CAPTION_WORDS or not (key or desc_words >= MIN_KEY_WORDS):
            bad.append((slug.group(1) if slug else '?', words, key or desc_words >= MIN_KEY_WORDS))
    return bad, quoted


def thin_references(html):
    bad = []
    for m in re.finditer(r'<p\b[^>]*>(.*?)</p>', html, re.S):
        para = m.group(1)
        if not re.search(r'\b(?:see|at|in|from|read)\s+(?:chapter\s+)?\d+\.\d+\b', para, re.I):
            continue
        if len(re.sub(r'<[^>]+>', ' ', para).split()) < MIN_PARA_WORDS:
            bad.append(re.sub(r'<[^>]+>', ' ', para).strip()[:70])
    return bad


def scan_page(path):
    html = open(path, encoding='utf-8').read()
    text = text_of(html)
    abbr, svg_skip = abbreviations(text, svg_text_of(html))
    figs, quoted = figure_words(html)
    return {
        'page': os.path.basename(path),
        'used': len(abbr),
        'expanded': sum(1 for _a, e in abbr if e),
        'unexpanded': [a for a, e in abbr if not e],
        'svg_only': len(svg_skip),
        'bare': bare_article(text),
        'figures': figs,
        'quoted': quoted,
        'thin': thin_references(html),
    }


def failures(row):
    """Every failure line for one page, in the four classes."""
    out = []
    for a in row['unexpanded']:
        out.append(('ABBREVIATION', '%s: %s is not expanded within %d characters of its '
                                    'first use' % (row['page'], a, WINDOW)))
    for b in row['bare']:
        out.append(('BARE REFERENCE', '%s: "%s" stands as a whole sentence' % (row['page'], b)))
    for slug, words, keyed in row['figures']:
        out.append(('FIGURE WORDS', '%s: figure %s, %d caption words, text key %s'
                                    % (row['page'], slug, words, 'yes' if keyed else 'no')))
    for t in row['thin']:
        out.append(('CROSS REFERENCE', '%s: "%s" carries a pointer and fewer than %d words'
                                      % (row['page'], t[:50], MIN_PARA_WORDS)))
    return out


def scan(book=BOOK, verbose=True):
    pages = sorted(glob.glob(os.path.join(book, '*.html')))
    if not pages:
        print('check_selfcontained.py: no page under %s' % book)
        return None
    # A redirect stub is a page that sends the reader somewhere else, not a
    # chapter, and counting one inflated this share from 32 pages to 34.
    def is_content_page(path):
        if os.path.basename(path) in ('read.html', 'index.html'):
            return False
        return 'http-equiv="refresh"' not in open(path, encoding='utf-8').read()

    rows = [scan_page(p) for p in pages if is_content_page(p)]
    if verbose:
        print('SELF CONTAINMENT · abbreviations of three to six capitals, first use on the page')
        print('  %-40s %5s %9s %7s %8s' % ('page', 'used', 'expanded', 'share', 'svg only'))
        for r in rows:
            share = (100.0 * r['expanded'] / r['used']) if r['used'] else 100.0
            print('  %-40s %5d %9d %6.0f%% %8d'
                  % (r['page'], r['used'], r['expanded'], share, r['svg_only']))
        used = sum(r['used'] for r in rows)
        exp = sum(r['expanded'] for r in rows)
        print('ABBREVIATIONS: %d used across %d pages, %d expanded, %.0f per cent'
              % (used, len(rows), exp, (100.0 * exp / used) if used else 100.0))
        fails = [f for r in rows for f in failures(r)]
        counts = {}
        for kind, _line in fails:
            counts[kind] = counts.get(kind, 0) + 1
        print('FAILURES: %d  (%s)' % (len(fails), ', '.join(
            '%s %d' % (k, v) for k, v in sorted(counts.items())) or 'none'))
        for kind, line in fails[:20]:
            print('  %s  %s' % (kind, line))
        if len(fails) > 20:
            print('  ... and %d more, counted not listed' % (len(fails) - 20))
    return rows, [f for r in rows for f in failures(r)]


def selftest():
    """The fixture with exactly four faults, and a repaired copy with none."""
    fixture = os.path.join(FIXTURES, 'selfcontain-unexpanded.html')
    if not os.path.exists(fixture):
        print('check_selfcontained.py: the fixture is missing at %s' % fixture)
        return 2
    row = scan_page(fixture)
    fails = failures(row)
    for kind, line in fails:
        print('SELFTEST caught  %s  %s' % (kind, line))
    ok = len(fails) == 4
    print('SELFTEST: %d failure line(s), %d expected: %s'
          % (len(fails), 4, 'the fixture trips exactly four' if ok
             else 'THE FIXTURE AND THE RULE DISAGREE'))
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--book', default=BOOK)
    ap.add_argument('--strict', action='store_true')
    ap.add_argument('--report', default='')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not os.path.isdir(a.book):
        print('check_selfcontained.py: %s is not a directory' % a.book)
        return 2
    got = scan(a.book)
    if got is None:
        return 2
    rows, fails = got
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as fh:
            fh.write('class\tline\n')
            for kind, line in fails:
                fh.write('%s\t%s\n' % (kind, line))
        print('REPORT: %s, %d row(s)' % (a.report, len(fails)))
    if a.strict:
        return 1 if fails else 0
    print('\nSELF CONTAINMENT: reported, not failed. --strict is the gate for the round that '
          'does the expansion work')
    return 0


if __name__ == '__main__':
    sys.exit(main())
