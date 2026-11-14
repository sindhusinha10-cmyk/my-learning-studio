#!/usr/bin/env python3
"""Score every chapter against the course contract.

The audit of 24 October 2026 found that "finished" meant "the author stopped":
29 pages had no Hindi gloss, 33 no Madhya Pradesh block, 30 no current affairs,
and 143 of 207 figures broke the drawing contract. This turns the contract into
a scorecard so the same audit does not have to be done by hand again.

    python3 tools/check_chapter.py             # scorecard, exit 0
    python3 tools/check_chapter.py --strict    # exit 1 if any chapter fails
    python3 tools/check_chapter.py 05          # one chapter

Rules marked advisory do not fail the build yet; they are the ones whose
threshold is still being argued (word band, figure density).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POL = os.path.join(HERE, '..', 'polity')
BOOK_SRC = os.path.join(POL, 'book', 'src')

# pages that are not chapters, and the band each is held to
EXEMPT = {'index', 'figures', 'scenes', 'ARCHITECTURE-BLUEPRINT'}
# No upper bound: the word caps were withdrawn on 24 October 2026.
# A chapter runs as long as its subject needs, and the floor is only a sanity check.
BAND = {'04-mains-answer': (1800, None), '03c-the-legacy': (2500, None)}


def manifest():
    src = open(os.path.join(HERE, 'build_polity.py'), encoding='utf-8').read()
    return {f'{n}-{s}' for n, s in
            re.findall(r"\('(\d+[a-z]?)',\s*'([\w-]+)'", src)}


def words(s):
    body = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    return len(re.sub(r'<[^>]+>', ' ', body).split())


def score(name, s):
    w = words(s)
    figs = len(re.findall(r'<figure', s))
    plates = len(re.findall(r'data-kind="plate"', s))
    kinds = set(re.findall(r'data-layout="([\w-]+)"', s))
    cards = len(re.findall(r'data-card=', s))
    hi = len(re.findall(r'class="hi"', s))
    mp = bool(re.search(r'\bMP[ -]?1\b', s))
    ca = bool(re.search(r'\b202[0-4]\b', s)) and bool(re.search(r'\b202[4-6]\b', s))
    src = bool(re.search(r'‡|Source|CAD |INSC', s))
    # CSS custom properties in story figures look like '--step:1', and the
    # terminator of every HTML comment is two hyphens and a bracket; the rule is
    # about prose, so both are taken out before it is applied. A comment is not
    # served to a reader, and the dash gate that reads the served surface
    # (tools/nodash.py) does not look inside one either.
    prose = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    prose = re.sub(r'style="[^"]*"', '', prose)
    dash = re.search(r' - |\s-\s|(?<!-)--(?!-)', prose)
    lo, hi_w = BAND.get(name, (2500, None))
    rows = [
        ('words', w >= lo and (hi_w is None or w <= hi_w), f'{w}',
         'advisory' if w < lo else ''),
        ('figures', figs >= (6 if w > 2500 else 3), f'{figs}', 'advisory'),
        ('figure kinds', len(kinds) >= 3, f'{len(kinds)}', ''),
        ('story plate', plates >= 1, f'{plates}', ''),
        ('card', cards >= 1, f'{cards}', ''),
        ('hindi', hi >= 2, f'{hi}', ''),
        ('Madhya Pradesh', mp, 'yes' if mp else 'no', ''),
        ('current affairs', ca, 'yes' if ca else 'no', ''),
        ('sourcing', src, 'yes' if src else 'no', ''),
        ('no dash', not bool(dash), 'clean' if not dash else 'found', ''),
    ]
    return w, rows


def main(argv):
    strict = '--strict' in argv
    want = [a for a in argv if not a.startswith('-')]
    man = manifest()
    groups = {}
    for f in sorted(os.listdir(POL)):
        if not f.endswith('.html') or f[:-5] in EXEMPT:
            continue
        # The scorecard is about chapters, and a chapter is a page the manifest
        # serves. Four pages under polity/ are neither: 01-historical-background,
        # 01b-crown-rule, 03-elite-document and 04-mains-answer are earlier or
        # supplementary pages the manifest does not carry, and scoring them
        # against a chapter contract the manifest does not give them was the
        # false FAIL D-13 recorded. They were named in the report as unserved and
        # are not scored here, which is what "every chapter" means (D-47).
        if f[:-5] not in man:
            continue
        if want and not any(f.startswith(p) for p in want):
            continue
        html = open(os.path.join(POL, f), encoding='utf-8').read()
        m = re.search(r'data-chapter="([^"]+)"', html)
        key = f'chapter {m.group(1)}' if m else f[:-5]
        groups.setdefault(key, []).append((f, html))

    print(f'{"chapter":28} ' + ' '.join(f'{k:>13}' for k in
          ['words', 'figures', 'kinds', 'plate', 'card', 'hindi', 'MP', 'CA', 'src', 'dash']))
    fails = {}
    for key, pages in groups.items():
        html = '\n'.join(h for _f, h in pages)
        w, rows = score(pages[0][0][:-5], html)
        cells, bad = [], []
        for label, ok, detail, mode in rows:
            # a grouped chapter gets the benefit of the band on its total
            mark = 'ok' if ok else ('!' if mode == 'advisory' else 'FAIL')
            cells.append(f'{detail} {mark}'[:13].rjust(13))
            if not ok and mode != 'advisory':
                bad.append(label)
        print(f'{key:28} ' + ' '.join(cells))
        for f, _h in pages:
            if f[:-5] not in man:
                bad.append(f'{f} not in manifest')
            stub = os.path.join(POL, 'src', f)
            if not os.path.exists(stub):
                bad.append(f'{f} has no site stub')
        fails[key] = bad

    # A page in polity/ that no manifest entry carries is a page no reader is
    # meant to reach and no gate grades. Three of them were served for a month
    # while this tool printed 29 of 29, because it only ever looked at the pages
    # it had been told about. The four surfaces that are not chapters are named
    # here, and every other page has to be in the manifest or be reported.
    surfaces = {'index', 'figures', 'scenes', 'read', 'ARCHITECTURE-BLUEPRINT'}
    outside = [f for f in sorted(os.listdir(POL))
               if f.endswith('.html') and f[:-5] not in man
               and f[:-5] not in surfaces]
    for f in outside:
        fails.setdefault('orphan', []).append(f'{f} is served and not in the manifest')
    if outside:
        print('ORPHANS: ' + ', '.join(f[:-5] for f in outside)
              + ' are pages of polity/ that the manifest does not carry')

    print()
    bad = {k: v for k, v in fails.items() if v}
    print(f'{len(groups)} chapters checked, {len(groups) - len(bad)} pass, {len(bad)} fail')
    for k, v in bad.items():
        print(f'  {k}: ' + ', '.join(v[:6]))
    if strict and bad:
        raise SystemExit(1)


if __name__ == '__main__':
    main(sys.argv[1:])
