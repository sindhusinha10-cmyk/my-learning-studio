#!/usr/bin/env python3
"""station_census.py, the chapter's bill of materials, regenerated not retyped.

Counts the stations in the three chapter 01 files, splits them into the stations that
need converting and the apparatus that does not, and allocates pages at the rate the two
worked pages proved.

    python3 station_census.py <tree-or-root>

Prints the totals used by CONVERSION-MANIFEST-01.md. If the chapter grows, this prints new
totals and the manifest is regenerated from them, so no count in an audit is ever typed by
hand again.
"""
import html
import os
import re
import sys

FILES = ['01a-trading-company.html', '01b-company-rule.html', '01c-crown-and-transfer.html']
FACT_CAPACITY = 60  # distinct numbers a proved page carries, from p3-s13
# apparatus: reference stations, tabular by design, not read in a Z
APPARATUS = {'p3-s1', 'p3-s15', 'p3-s16', 'p3-s17', 'p3-s18', 'p3-s20', 'p3-s21',
             'p3-s22', 'p3-s24', 'p3-s25', 'p3-s26', 'p3-s27', 'p3-s28', 'p3-s29',
             'p3-s30', 'p3-s31'}
WORDS_PER_PAGE = 900


def census(root):
    out = []
    for name in FILES:
        path = os.path.join(root, name)
        if not os.path.exists(path):
            path = os.path.join(root, 'polity', name)
        if not os.path.exists(path):
            raise SystemExit(f'missing {name} under {root}')
        raw = open(path, encoding='utf-8').read()
        for part in re.split(r'(?=<h2 id="p\d-s\d+")', raw):
            m = re.match(r'<h2 id="(p\d-s\d+)"[^>]*>(.*?)</h2>', part, re.S)
            if not m:
                continue
            head = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(2))).strip()
            body = re.sub(r'<svg.*?</svg>', ' ', part, flags=re.S)
            words = len(html.unescape(re.sub(r'<[^>]+>', ' ', body)).split())
            body_text = html.unescape(re.sub(r'<[^>]+>', ' ', body))
            nums = set(re.findall(r'(?<![\w.])\d{2,4}(?![\w.])', body_text))
            out.append({'id': m.group(1), 'head': head, 'words': words,
                        'svg': part.count('<svg'), 'facts': len(nums)})
    return out


def main(argv):
    args = [a for a in argv[1:] if not a.startswith('--')]
    if len(args) != 1:
        raise SystemExit(__doc__)
    root = args[0]
    st = census(root)
    if '--by-facts' in argv:
        nar = [s for s in st if s['id'] not in APPARATUS]
        total = 0
        for s in sorted(nar, key=lambda x: -x['facts']):
            pages = max(1, -(-s['facts'] // FACT_CAPACITY))
            total += pages
            print(f'{s["id"]:8} {s["facts"]:4} numbers -> {pages}p  {s["head"][:52]}')
        print(f'narrative {len(nar)}  numbers {sum(s["facts"] for s in nar)}  '
              f'pages at {FACT_CAPACITY} per page {total}')
        return 0
    nar = [s for s in st if s['id'] not in APPARATUS]
    app = [s for s in st if s['id'] in APPARATUS]
    pages = sum(max(1, round(s['words'] / WORDS_PER_PAGE)) for s in nar)
    print(f'stations {len(st)}  words {sum(s["words"] for s in st)}')
    print(f'narrative {len(nar)}  words {sum(s["words"] for s in nar)}  '
          f'pages at {WORDS_PER_PAGE} {pages}')
    print(f'apparatus {len(app)}  words {sum(s["words"] for s in app)}  pages 0')
    print()
    for s in nar:
        p = max(1, round(s['words'] / WORDS_PER_PAGE))
        print(f'{s["id"]:8} {s["words"]:5}w {s["svg"]:2}svg -> {p}p  {s["head"][:56]}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
