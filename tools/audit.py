#!/usr/bin/env python3
"""Production dashboard for the polity course.

Answers three questions in one run:

  1. BLOCK COVERAGE — which of the twelve required blocks does each chapter
     actually have? (A chapter is not 'written' because it has words.)
  2. SOURCE COVERAGE — how much of Laxmikanth's 1,186 pages is claimed by a
     chapter, and which page ranges are still orphaned?
  3. SCALE — words, figures, animated story figures, current-affairs items
     and MP items per chapter, against the v2 targets.

Exit code 0 always: this is a dashboard, not a gate. check_polity.py gates.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'polity')
SRC = os.path.join(ROOT, 'src')
INDEX = os.path.join(ROOT, 'resource', 'laxmikanth-index.md')

# block key, human label, ids that satisfy it
BLOCKS = [
    ('hook',     'Hook',        ['hook', 'problem', 'opening', 'why']),
    ('verbatim', 'Verbatim',    ['verbatim', 'text', 'exact-words', 'words']),
    ('decode',   'Decode',      ['decode', 'decoding']),
    ('mechanism','Mechanism',   ['mechanism', 'machine', 'map', 'how-it-works']),
    ('ladder',   'Ladder',      ['ladder', 'doctrine', 'cases', 'timeline']),
    ('argument', 'Argument',    ['argument', 'debate', 'contest']),
    ('exam',     'Exam',        ['exam', 'mains', 'exam-lens']),
    ('lexicon',  'Lexicon',     ['lexicon', 'keywords', 'key-words']),
    ('recall',   'Recall',      ['recall', 'quiz', 'self-test']),
    ('current',  'Current',     ['current', 'current-affairs', 'ca']),
    ('mp',       'MP',          ['mp', 'madhya-pradesh', 'mp-focus']),
    ('sources',  'Sources',     ['sources', 'references', 'source-ledger']),
]

TARGET_WORDS = {'08a': 4700}
CLAIMED_PAGES = set()


def blocks_of(html):
    ids = set(re.findall(r'\sid="([^"]+)"', html))
    marked = set(re.findall(r'data-block="([^"]+)"', html))
    have = set()
    for key, _, aliases in BLOCKS:
        if key in marked or (ids & set(aliases)):
            have.add(key)
    return have


def census(html):
    body = re.sub(r'<svg\b.*?</svg>', '', html, flags=re.S)
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    figs = len(re.findall(r'<figure\b', html))
    story = len(re.findall(r'<figure[^>]*class="[^"]*\bstory\b', html))
    if not story:
        story = len(re.findall(r'data-story', html))
    tables = len(re.findall(r'<table\b', html))
    cur = re.search(r'<section[^>]*id="(?:current|current-affairs|ca)".*?</section>',
                    html, re.S)
    cur_items = len(re.findall(r'<li\b', cur.group(0))) if cur else 0
    if not cur_items:
        cur = re.search(r'<h2[^>]*id="(?:current|current-affairs|ca)".*?(?=<h2\b|\Z)',
                        html, re.S)
        cur_items = len(re.findall(r'<li\b', cur.group(0))) if cur else 0
    mp = re.search(r'<h2[^>]*id="(?:mp|madhya-pradesh|mp-focus)".*?(?=<h2\b|\Z)',
                   html, re.S)
    mp_items = len(re.findall(r'<li\b', mp.group(0))) if mp else 0
    return words, figs, story, tables, cur_items, mp_items


def lax_coverage():
    """Our chapter -> Laxmikanth page ranges, parsed from the index table."""
    if not os.path.exists(INDEX):
        return {}, 0, 0
    md = open(INDEX, encoding='utf-8').read()
    ranges, total = {}, 0
    for m in re.finditer(r'^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(\d+)–(\d+)\s*\|$',
                         md, re.M):
        a, b = int(m.group(3)), int(m.group(4))
        ranges[int(m.group(1))] = (a, b)
        total += b - a + 1
    start2chap = {a: c for c, (a, b) in ranges.items()}
    claimed = {}
    for m in re.finditer(r'^\|\s*`([^`]+)`\s*\|(.*?)\|\s*`--pages ([\d, ]+)`\s*\|$',
                         md, re.M):
        chap, nums = m.group(1), [int(x) for x in re.findall(r'\d+', m.group(3))]
        pages, seen = 0, set()
        for n in nums:                      # n is a chapter's START page
            c = start2chap.get(n)
            if c and c not in seen:
                seen.add(c)
                a, b = ranges[c]
                pages += b - a + 1
                for pg in range(a, b + 1):
                    CLAIMED_PAGES.add(pg)
        claimed[chap.split()[0]] = pages
    return claimed, total, len(ranges)


def research_coverage():
    """How much verified research has been ingested per chapter."""
    d = os.path.join(ROOT, 'research')
    out = {}
    if not os.path.isdir(d):
        return out
    for name in sorted(os.listdir(d)):
        if not name.endswith('.md') or name.startswith('_') or name == 'README.md':
            continue
        text = open(os.path.join(d, name), encoding='utf-8').read()
        blocks = len(re.findall(r'^### \[', text, re.M))
        errors = len(re.findall(r'\*\*ERROR\*\*', text))
        gaps = '## GAPS' in text
        out[name[:-3]] = (blocks, errors, gaps)
    return out


def main():
    if not os.path.isdir(SRC):
        sys.exit('missing ' + SRC)
    rows = []
    for name in sorted(os.listdir(SRC)):
        if not name.endswith('.html') or name == 'index.html':
            continue
        html = open(os.path.join(SRC, name), encoding='utf-8').read()
        key = name.split('-')[0]
        have = blocks_of(html)
        words, figs, story, tables, cur, mp = census(html)
        rows.append((key, name[:-5], have, words, figs, story, tables, cur, mp))

    print(f'{"ch":<5}{"blk":>5}{"words":>7}{"fig":>5}{"story":>6}{"tbl":>5}{"ca":>4}{"mp":>4}  chapter')
    print('-' * 74)
    tot_w = tot_f = tot_s = tot_ca = tot_mp = 0
    for key, slug, have, w, f, s, t, ca, mp in rows:
        tot_w += w; tot_f += f; tot_s += s; tot_ca += ca; tot_mp += mp
        print(f'{key:<5}{len(have):>3}/12{w:>7}{f:>5}{s:>6}{t:>5}{ca:>4}{mp:>4}  {slug}')
    print('-' * 74)
    print(f'{"":<5}{"":>5}{tot_w:>7}{tot_f:>5}{tot_s:>6}{"":>5}{tot_ca:>4}{tot_mp:>4}  TOTAL')

    print('\nBLOCK GAPS (what each chapter is still missing)')
    for key, slug, have, *_ in rows:
        missing = [lbl for k, lbl, _ in BLOCKS if k not in have]
        if missing:
            print(f'  {key:<5} {" · ".join(missing)}')

    res = research_coverage()
    if res:
        print('\nRESEARCH INGESTED')
        for k, (n, e, g) in res.items():
            print(f'  {k:<6} {n:>4} claims · {e} error(s) · gaps {"reported" if g else "not reported"}')
    else:
        print('\nRESEARCH INGESTED: none yet — run a prompt from polity/prompts/ '
              'and ingest the answer.')

    claimed, total, nchap = lax_coverage()
    if total:
        uniq = len(CLAIMED_PAGES)
        print(f'\nLAXMIKANTH COVERAGE: {uniq:,} of {total:,} chapter pages '
              f'reach a chapter ({100*uniq/total:.0f}%); {nchap} chapters mapped, '
              f'{sum(claimed.values()):,} page-reads assigned in total')
    return 0


if __name__ == '__main__':
    sys.exit(main())
