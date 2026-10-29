#!/usr/bin/env python3
"""facts out equal facts in, read from the CSV and the page.

Every row of a station's fact list carries a numeral or a proper noun, and a fact that
has been placed carries both on the page. This checks the tokens, not the prose, so it
can be run in a turn:

    python3 tools/fact_out.py polity/work/01/42-facts-p2-s3.csv polity/pages/page-1773.svg

Exit 0 when every numeral and every proper noun in the CSV is on the page.
"""
import csv
import html
import re
import sys

STOP = set("""The This That These Those His Her Its Their A An In On At By For With And Or
But Not Nor So Then Than As If When Where Which Who Whom Whose From Into Over Under
Every Each All Any No None Nothing One Two Three Four Five Six Seven Eight Nine Ten
Governor General Council Council's Court Company Crown Parliament Board Directors
Act Section Article Part Chapter Rule Clause Schedule Fig Figure Page Spread""".split())


def page_words(path):
    svg = open(path, encoding='utf-8').read()
    out = []
    for t in re.findall(r'<text[^>]*>(.*?)</text>', svg, re.S):
        out.append(html.unescape(re.sub(r'<[^>]+>', '', t)))
    return ' '.join(out)


def tokens(fact):
    nums = [n.strip('.,') for n in re.findall(r'\d[\d.,]*', fact)]
    names = [w for w in re.findall(r"[A-Z][a-z'’]{2,}", fact)
             if w not in STOP and w not in fact.split()[:1]]
    return nums, names


def main():
    csv_path, svg_path = sys.argv[1], sys.argv[2]
    text = page_words(svg_path)
    rows = list(csv.DictReader(open(csv_path, encoding='utf-8')))
    missing = []
    for r in rows:
        nums, names = tokens(r['fact'])
        lose = [t for t in nums if t not in text]
        lose += [t for t in names if t not in text]
        if lose:
            missing.append((r['id'], lose, r['fact']))
    print(f'{len(rows)} rows, {len(missing)} with a token missing from the page')
    for i, lose, fact in missing:
        print(f'  {i} {lose} :: {fact}')
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
