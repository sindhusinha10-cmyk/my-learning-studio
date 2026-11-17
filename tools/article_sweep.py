#!/usr/bin/env python3
"""Index every sentence in the book that cites an Article, for the R-25 sweep.

The book's four worst defects were each a sentence that named a provision and
got it wrong, so the check is mechanical: extract the sentence, the article it
names, and the page it sits on, and let a reader compare it against the text of
the article. This writes the index and nothing else; it makes no judgement.

Usage:  python3 tools/article_sweep.py            -> polity/audit/article-sweep.csv
        python3 tools/article_sweep.py --top 40   -> the same rows, printed
"""
import csv
import glob
import os
import re
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'polity', 'book', 'src')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'polity', 'audit', 'article-sweep.csv')

ART = re.compile(r'Article\s+(\d+[A-Z]?(?:\(\d+[A-Za-z]?\))?(?:\([a-z]\))?)')
# words that make a sentence a claim about what the article does, rather than a
# passing mention, so the sweep can be read risk first
RULE = re.compile(r'\b(shall|must|cannot|can not|no |only|within|days|months|years|'
                  r'members|majority|appointed|removed|term|strength|quorum|'
                  r'consists|comprises|requires|entitled)\b', re.I)


def sentences(s):
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'\s+', ' ', s)
    return re.split(r'(?<=[.;:])\s+', s)


def main():
    global SRC, OUT
    top = 0
    if '--top' in sys.argv:
        top = int(sys.argv[sys.argv.index('--top') + 1])
    if '--src' in sys.argv:
        SRC = sys.argv[sys.argv.index('--src') + 1]
    if '--out' in sys.argv:
        OUT = sys.argv[sys.argv.index('--out') + 1]
    rows, seen = [], set()
    for path in sorted(glob.glob(os.path.join(SRC, '*.html'))):
        page = os.path.basename(path)
        s = open(path, encoding='utf-8').read()
        for sent in sentences(s):
            sent = sent.strip()
            if not (40 <= len(sent) <= 420):
                continue
            arts = ART.findall(sent)
            if not arts:
                continue
            bare = ART.sub('', sent)
            has_num = bool(re.search(r'\d', bare))
            has_rule = bool(RULE.search(sent))
            if not (has_num or has_rule):
                continue
            for a in arts:
                key = (page, a, sent[:60])
                if key in seen:
                    continue
                seen.add(key)
                rows.append({'page': page, 'article': a,
                             'base': re.sub(r'\(.*', '', a),
                             'number_bearing': 'yes' if has_num else '',
                             'rule_bearing': 'yes' if has_rule else '',
                             'sentence': sent})
    rows.sort(key=lambda r: (r['page'], r['article']))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['page', 'article', 'base',
                                          'number_bearing', 'rule_bearing', 'sentence'])
        w.writeheader()
        w.writerows(rows)
    nums = sum(1 for r in rows if r['number_bearing'])
    print(f'{len(rows)} sentences, {len(set(r["base"] for r in rows))} distinct articles, '
          f'{nums} of them carry a number besides the article number, '
          f'{len(set(r["page"] for r in rows))} pages')
    print(f'written to {os.path.relpath(OUT)}')
    if top:
        for r in rows[:top]:
            print(f'\n{r["page"]}  Art {r["article"]}\n  {r["sentence"][:280]}')


if __name__ == '__main__':
    main()
