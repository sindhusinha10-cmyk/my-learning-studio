#!/usr/bin/env python3
"""Inventory every fact-shaped sentence in a chapter's source text.

This is the front end of the fact register: it does not decide what is true, it
makes sure nothing is missed. Every sentence in the corpus that carries a
number, a date, an Article, a case name or a membership is lifted out with the
printed page it came from, then grouped so the writer can turn each one into a
register row — or dismiss it, on the record.

    python3 tools/facts.py 08          # one chapter
    python3 tools/facts.py             # all chapters

Writes polity/facts/NN-candidates.md. Nothing here is published; it is the
bench the chapter is built on.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
POL = os.path.join(ROOT, 'polity')
CORP = os.path.join(POL, 'corpus')
OUT = os.path.join(POL, 'facts')

PAGE = re.compile(r'\[\[page (\d+)\]\]')
SENT = re.compile(r'(?<=[.;:])\s+(?=[A-Z(])')
SIGNAL = re.compile(
    r'\b(Art(?:icle)?\.?\s*\d+|\d+\s*(?:per cent|percent|years?|months?|days?|members?|'
    r'seats?|lakh|crore)|19\d\d|20\d\d|First|Second|Third|Fourth|Fifth|Sixth|Seventh|'
    r'Eighth|Ninth|Tenth|Eleventh|Twelfth|Schedule|Amendment|Commission|Committee|'
    r'Council|Tribunal|Board|Authority|Court|Act)\b')
CASEISH = re.compile(r'\b[A-Z][a-z]+\s+(?:case|judgement|judgment)\b')


def sentences(text):
    """Yield (printed_page, sentence) for the whole file."""
    parts = PAGE.split(text)           # [pre, page, body, page, body, ...]
    out = []
    for i in range(1, len(parts) - 1, 2):
        page, body = parts[i], parts[i + 1]
        body = re.sub(r'\s+', ' ', body).strip()
        for sent in SENT.split(body):
            sent = sent.strip()
            if 30 < len(sent) < 400:
                out.append((page, sent))
    return out


def score(sent):
    s = 0
    if SIGNAL.search(sent):
        s += 1
    if re.search(r'\b\d', sent):
        s += 1
    if CASEISH.search(sent):
        s += 1
    if re.search(r'\bArt(?:icle)?\.?\s*\d', sent):
        s += 1
    return s


def build(key):
    src = os.path.join(CORP, f'{key}-laxmikanth.txt')
    if not os.path.exists(src):
        return None
    text = open(src, encoding='utf-8').read()
    picks, seen = [], set()
    for page, sent in sentences(text):
        if score(sent) < 2:
            continue
        norm = re.sub(r'[^a-z0-9]', '', sent.lower())[:120]
        if norm in seen:
            continue
        seen.add(norm)
        picks.append((page, sent))
    return picks


def main(argv):
    only = [a for a in argv if not a.startswith('-')]
    os.makedirs(OUT, exist_ok=True)
    files = sorted(glob.glob(os.path.join(CORP, '*-laxmikanth.txt')))
    total = 0
    for f in files:
        key = os.path.basename(f).split('-')[0]
        if only and key not in only:
            continue
        picks = build(key) or []
        lines = [f'# Chapter {key} — fact candidates from the source', '',
                 f'{len(picks)} sentences carry a number, a date, an Article or a named body.',
                 'Each is a candidate register row. Turn it into one line with a value and',
                 'an `As of` year, or record why it is not being used.', '',
                 '| # | p. | Sentence |', '|---:|---:|---|']
        for i, (page, sent) in enumerate(picks, 1):
            sent = sent.replace('|', '/')
            lines.append(f'| {i} | {page} | {sent} |')
        open(os.path.join(OUT, f'{key}-candidates.md'), 'w', encoding='utf-8').write('\n'.join(lines))
        total += len(picks)
        print(f'{key:5s} {len(picks):>4} candidates')
    print(f'\n{total} candidates in polity/facts/')


if __name__ == '__main__':
    main(sys.argv[1:])
