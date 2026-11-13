#!/usr/bin/env python3
"""Find the events in a chapter's source text : battles, gatherings, movements.

A polity chapter is not only Articles. It is also Plassey, the diwani, the
Sepoy Mutiny, the Partition of Bengal, Jallianwala Bagh, the Round Table
Conferences. Those are the things a reader remembers and the things a question
is set on, and : unlike a clause : each one can be *shown*: a battle is a
scene, not a table.

This module does not decide what is important. It lifts every event-shaped
sentence out of the corpus with its page and its year, so the blueprint can
decide, on the record, which ones the chapter carries and how each is drawn.

    python3 tools/events.py 01
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'polity')

# keyword -> (kind, how it should be visualised)
KINDS = [
    (r'\bbattle of\b|\bsiege\b|\bwar\b|\bdefeated\b', 'battle', 'scene'),
    (r'\bmutiny\b|\brevolt\b|\brebellion\b|\buprising\b|\binsurrection\b', 'revolt', 'scene'),
    (r'\bmassacre\b|\bfiring\b|\bkill(ed|ing)\b', 'violence', 'scene'),
    (r'\bmovement\b|\bsatyagraha\b|\bagitation\b|\bhartal\b|\bboycott\b|\bcampaign\b',
     'movement', 'scene'),
    (r'\bmarch\b|\byatra\b|\bprocession\b|\bdemonstration\b|\bprotest\b', 'procession', 'scene'),
    (r'\bsession\b|\bconference\b|\bround table\b|\bconvention\b|\bcongress session\b',
     'gathering', 'scene'),
    (r'\bassembly\b|\bcouncil\b|\bcommittee\b|\bcommission\b', 'institution', 'diagram'),
    (r'\bpartition\b|\bdivision of bengal\b', 'partition', 'map'),
    (r'\bpact\b|\baccord\b|\btreaty\b|\bagreement\b|\bconvention\b', 'settlement', 'diagram'),
    (r'\bact of\b|\bcharter act\b|\bregulating act\b', 'statute', 'timeline'),
]
YEAR = re.compile(r'\b(1[6-9]\d\d|20[0-4]\d)\b')
PAGE = re.compile(r'\[\[page (\d+)\]\]')


def classify(sent):
    low = sent.lower()
    for pat, kind, vis in KINDS:
        if re.search(pat, low):
            return kind, vis
    return None, None


def events(text, limit=40):
    """[(year, page, kind, visual, sentence)] newest first, deduplicated."""
    out, seen = [], set()
    for m in PAGE.finditer(text):
        page = m.group(1)
        nxt = text.find('[[page', m.end())
        body = text[m.end():nxt if nxt > 0 else len(text)]
        body = re.sub(r'\s+', ' ', body).strip()
        for sent in re.split(r'(?<=[.;])\s+(?=[A-Z(])', body):
            sent = sent.strip()
            if not (35 < len(sent) < 260):
                continue
            kind, vis = classify(sent)
            if not kind:
                continue
            key = re.sub(r'\W+', '', sent.lower())[:70]
            if key in seen:
                continue
            seen.add(key)
            ys = YEAR.findall(sent)
            out.append((ys[0] if ys else '', page, kind, vis, sent))
    out.sort(key=lambda r: (r[0] or '9999'))
    return out[:limit]


def summarise(rows):
    counts = {}
    for r in rows:
        counts[r[2]] = counts.get(r[2], 0) + 1
    return counts


def main(argv):
    key = argv[0] if argv else '01'
    src = key if not key.startswith('08') else '08'
    p = os.path.join(ROOT, 'corpus', f'{src}-laxmikanth.txt')
    text = open(p, encoding='utf-8').read()
    rows = events(text)
    print(f'{len(rows)} event(s) · ' + ', '.join(f'{k} {v}' for k, v in summarise(rows).items()))
    for y, pg, kind, vis, sent in rows[:30]:
        print(f'  {y or "----"}  p.{pg:<4} {kind:<11} {vis:<8} {sent[:96]}')


if __name__ == '__main__':
    main(sys.argv[1:])
