#!/usr/bin/env python3
"""The self-containment gate: the reader never has to leave the page.

Per SELF-CONTAINMENT-STANDARD-01.md section 4, four rules, each mechanical:

  1. every abbreviation of three to six capitals is expanded in brackets within
     140 characters of its first use on that page, so a reader who meets NHRC is
     told what NHRC is where they meet it;
  2. no bare `Article N` or `section N` standing as a whole sentence;
  3. every SVG figure carries a caption of fifteen words or more and a text key
     or a data twin inside the same figure, so the picture carries its own words;
  4. a cross reference sits in a paragraph that also says the thing: measured as
     the paragraph carrying the pointer having at least 25 words of its own, so
     "see 12.3" is never a whole sentence.

The starting number the planner measured is 120 abbreviations across 32 pages,
12 expanded, ten per cent. This tool prints used, expanded and the share per
chapter, and fails only when asked with --strict, because the expansion is prose
work and not a build break.

    python3 tools/check_selfcontained.py
    python3 tools/check_selfcontained.py --strict
    python3 tools/check_selfcontained.py --selftest
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, 'polity', 'book')
WINDOW = 140
MIN_CAPTION_WORDS = 15
MIN_PARA_WORDS = 25
STOP = {'THE', 'AND', 'FOR', 'NOT', 'ALL', 'ONE', 'TWO', 'TEN', 'NEW', 'LAW', 'ACT', 'YES',
        'BUT', 'WHO', 'WHY', 'HOW', 'ITS', 'HIS', 'HER', 'ARE', 'WAS', 'HAS', 'HAD', 'YOU'}
KNOWN_EXPANDED = re.compile(r'\(([A-Z][^)]{2,})\)')


def text_of(html):
    body = re.sub(r'<(script|style)\b.*?</\1>', ' ', html, flags=re.S)
    body = re.sub(r'<svg\b.*?</svg>', ' ', body, flags=re.S)
    return re.sub(r'<[^>]+>', ' ', body)


def abbreviations(text):
    """[(abbr, position, expanded)] for every 3 to 6 capital token, first use only."""
    out, seen = [], set()
    for m in re.finditer(r'\b([A-Z]{3,6})\b', text):
        a = m.group(1)
        if a in seen or a in STOP:
            continue
        seen.add(a)
        after = text[m.start():m.start() + WINDOW]
        before = text[max(0, m.start() - WINDOW):m.start()]
        # either order counts: "NHRC (National Human Rights Commission)" or
        # "National Human Rights Commission (NHRC)"
        expanded = bool(KNOWN_EXPANDED.search(after)) or bool(
            re.search(r'\(%s\)' % re.escape(a), after)) or bool(
            re.search(r'\([^)]{2,}\)\s*$', before))
        out.append((a, m.start(), expanded))
    return out


def bare_article(text):
    bad = []
    for s in re.split(r'(?<=[.!?])\s+', text):
        t = s.strip()
        if re.fullmatch(r'(Article|article|Section|section|Art\.)\s+\d+[A-Za-z]?\.?', t):
            bad.append(t)
    return bad


def figures_without_words(html):
    bad = []
    for m in re.finditer(r'<figure\b.*?</figure>', html, re.S):
        block = m.group(0)
        if '<svg' not in block:
            continue
        cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', block, re.S)
        words = len(re.sub(r'<[^>]+>', ' ', cap.group(1)).split()) if cap else 0
        # A text key is what a plate prints: eight labels or more inside the same
        # frame, or a declared slot list, or a key of pins, or a data table.
        keyed = ('WHAT THIS SHOWS' in block or 'data-slots=' in block
                 or 'pinlegend' in block or '<table' in block
                 or len(re.findall(r'<text\b', block)) >= 8)
        if words < MIN_CAPTION_WORDS or not keyed:
            fid = re.search(r'data-fig="([^"]+)"', block)
            bad.append((fid.group(1) if fid else '?', words, keyed))
    return bad


def thin_references(html):
    bad = []
    for m in re.finditer(r'<p\b[^>]*>(.*?)</p>', html, re.S):
        para = m.group(1)
        if not re.search(r'\b(?:see|at|in|from|read)\s+\d+\.\d+\b', para, re.I):
            continue
        if len(re.sub(r'<[^>]+>', ' ', para).split()) < MIN_PARA_WORDS:
            bad.append(re.sub(r'<[^>]+>', ' ', para).strip()[:70])
    return bad


def scan_page(path):
    html = open(path, encoding='utf-8').read()
    text = text_of(html)
    abbr = abbreviations(text)
    return {
        'page': os.path.basename(path),
        'used': len(abbr),
        'expanded': sum(1 for _a, _p, e in abbr if e),
        'unexpanded': [a for a, _p, e in abbr if not e],
        'bare': bare_article(text),
        'figures': figures_without_words(html),
        'thin': thin_references(html),
    }


def scan(verbose=True):
    rows = []
    for path in sorted(glob.glob(os.path.join(BOOK, '*.html'))):
        if os.path.basename(path) in ('read.html', 'index.html'):
            continue
        rows.append(scan_page(path))
    if verbose:
        print('SELF CONTAINMENT · abbreviations of three to six capitals, first use on the page')
        print('  %-40s %5s %9s %7s' % ('page', 'used', 'expanded', 'share'))
        for r in rows:
            share = (100.0 * r['expanded'] / r['used']) if r['used'] else 100.0
            print('  %-40s %5d %9d %6.0f%%' % (r['page'], r['used'], r['expanded'], share))
        used = sum(r['used'] for r in rows)
        exp = sum(r['expanded'] for r in rows)
        print('ABBREVIATIONS: %d used across %d pages, %d expanded, %.0f per cent'
              % (used, len(rows), exp, (100.0 * exp / used) if used else 100.0))
        bare = [(r['page'], b) for r in rows for b in r['bare']]
        figs = [(r['page'], f) for r in rows for f in r['figures']]
        thin = [(r['page'], t) for r in rows for t in r['thin']]
        print('BARE ARTICLE: %d sentence(s) that are only a number' % len(bare))
        for page, b in bare[:6]:
            print('   %s: %s' % (page, b))
        print('FIGURE WORDS: %d figure(s) with a caption under %d words or no text key'
              % (len(figs), MIN_CAPTION_WORDS))
        for page, f in figs[:6]:
            print('   %s: %s, %d caption words, keyed %s' % (page, f[0], f[1], f[2]))
        print('THIN REFERENCES: %d paragraph(s) carrying a pointer and fewer than %d words'
              % (len(thin), MIN_PARA_WORDS))
        for page, t in thin[:6]:
            print('   %s: %s' % (page, t[:60]))
    return rows


def selftest():
    """A page with each of the four faults, and the same page repaired."""
    broken = ('<p>NHRC reported 12 cases in 1998 and nothing followed.</p>'
              '<p>Article 21.</p>'
              '<figure data-fig="x"><svg viewBox="0 0 10 10"></svg>'
              '<figcaption>A short caption.</figcaption></figure>'
              '<p>See 4.2.</p>')
    fixed = ('<p>NHRC (National Human Rights Commission) reported 12 cases in 1998.</p>'
             '<p>Article 21 gives the right to life, and the Court has read dignity into it '
             'since 1978, in Maneka Gandhi against the Union.</p>'
             '<figure data-fig="x"><svg viewBox="0 0 10 10"></svg>'
             '<figcaption>' + 'word ' * 16 + '</figcaption>'
             '<div class="pinlegend">key</div></figure>'
             '<p>See 4.2, where the station sets out the three routes an amendment may take, '
             'the two thirds in each House and the ratification by the states.</p>')
    tmp = os.path.join(ROOT, '.selfcontained-selftest')
    os.makedirs(tmp, exist_ok=True)
    paths = []
    for name, body in (('broken.html', broken), ('fixed.html', fixed)):
        p = os.path.join(tmp, name)
        open(p, 'w', encoding='utf-8').write(body)
        paths.append(p)
    b, f = scan_page(paths[0]), scan_page(paths[1])
    caught = (b['used'] == 1 and b['expanded'] == 0 and b['bare'] and b['figures'] and b['thin'])
    clean = (f['expanded'] == 1 and not f['bare'] and not f['figures'] and not f['thin'])
    print('SELFTEST broken page: %d abbreviation(s), %d expanded, %d bare, %d figure(s), %d thin'
          % (b['used'], b['expanded'], len(b['bare']), len(b['figures']), len(b['thin'])))
    print('SELFTEST repaired page: %d abbreviation(s), %d expanded, %d bare, %d figure(s), %d thin'
          % (f['used'], f['expanded'], len(f['bare']), len(f['figures']), len(f['thin'])))
    print('SELFTEST:', 'all four rules fire on the broken page and none on the repaired one'
          if caught and clean else 'THE GATE DOES NOT DISCRIMINATE')
    for p in paths:
        os.remove(p)
    os.rmdir(tmp)
    return 0 if caught and clean else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--strict', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    rows = scan()
    if not a.strict:
        print('\nSELF CONTAINMENT: reported, not failed; the expansions are prose work')
        return 0
    bad = [r for r in rows if r['bare'] or r['figures'] or r['thin']
           or r['used'] != r['expanded']]
    print('\nSELF CONTAINMENT: %d page(s) fall short' % len(bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
