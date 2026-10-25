#!/usr/bin/env python3
"""Reading time for the chapter 01 pages, measured rather than guessed.

The badges on the index used to carry two numbers that came from nowhere: 48 minutes for a
page of 25,558 words and 40 minutes for a page of 54,419. A page cannot be read in 48
minutes at 500 words a minute; the badge was decoration, and decoration on a study plan is
a lie about the cost of the work.

This module counts the words on the built page, including the words inside the figures,
because a reader reads those too, and converts them at two stated rates:

    180 words a minute   a first read, taking notes, with the figures studied
    320 words a minute   a revision pass, over what is already known

Both rates are stated on the page, so the badge can be checked and argued with. The
examination and revision blocks are counted separately, because a candidate planning a
fortnight needs to know what the papers cost apart from the narrative.

    python3 tools/reading_time.py            # the table
    python3 tools/reading_time.py --json     # for the build
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))

STUDY_WPM = 180.0
REVISION_WPM = 320.0

PAGES = {'trading-company': 'polity/01a-trading-company.html',
         'company-rule': 'polity/01b-company-rule.html',
         'crown-and-transfer': 'polity/01c-crown-and-transfer.html'}

EXAM = re.compile(r'xamination|exam hall|Question bank|Practice', re.I)
REVISION = re.compile(r'\brevision|Recall|for revision|Lexicon', re.I)
TAG = re.compile(r'<[^>]+>')
WORD = re.compile(r"[A-Za-z\u0900-\u097F][A-Za-z\u0900-\u097F'’]*|\d{1,3}(?:,\d{3})+|\d+")


def flat(fragment):
    fragment = re.sub(r'<(script|style)\b.*?</\1>', ' ', fragment, flags=re.S)
    return TAG.sub(' ', fragment)


def words(text):
    return len(WORD.findall(text))


def sections(raw):
    """(nav title, word count) per h2 section, in order."""
    # most sections carry data-nav; where they do not, the heading text does the same work
    pat = re.compile(r'<h2([^>]*)>(.*?)</h2>', re.S)
    starts = []
    for m in pat.finditer(raw):
        attrs, inner = m.group(1), m.group(2)
        nav = re.search(r'data-nav="([^"]*)"', attrs)
        title = nav.group(1) if nav else re.sub(r'<[^>]+>', ' ', inner).strip()
        starts.append((m.start(), title))
    if not starts:
        return [('the page', words(flat(raw)))]
    out = []
    for i, (pos, nav) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(raw)
        out.append((nav, words(flat(raw[pos:end]))))
    return out


def measure(slug):
    path = os.path.join(ROOT, PAGES[slug])
    if not os.path.exists(path):
        return None
    raw = open(path, encoding='utf-8').read()
    secs = sections(raw)
    total = sum(n for _nav, n in secs)
    exam = sum(n for nav, n in secs if EXAM.search(nav))
    revision = sum(n for nav, n in secs if REVISION.search(nav))
    study = total - revision          # the first read includes the examination block
    def mins(n, wpm):
        return int(round(n / wpm))
    return {'slug': slug, 'words': total, 'study_words': study, 'exam_words': exam,
            'revision_words': revision, 'study_min': mins(study, STUDY_WPM),
            'exam_min': mins(exam, STUDY_WPM), 'revision_min': mins(revision, REVISION_WPM),
            'badge': (f'{mins(study, STUDY_WPM)} min first read and '
                      f'{mins(revision, REVISION_WPM)} min revision'
                      if revision else f'{mins(study, STUDY_WPM)} min first read')}


def badge(slug):
    """The index badge string, or None when the page has not been built yet."""
    got = measure(slug)
    return got['badge'] if got else None


def main(argv):
    rows = [m for m in (measure(s) for s in PAGES) if m]
    if '--json' in argv:
        print(json.dumps(rows, indent=1))
        return 0
    print(f'{"page":24s} {"words":>7s} {"study":>7s} {"exam":>6s} {"revision":>9s}  minutes')
    for m in rows:
        print(f'{m["slug"]:24s} {m["words"]:7d} {m["study_words"]:7d} {m["exam_words"]:6d} '
              f'{m["revision_words"]:9d}  {m["study_min"]} study, {m["revision_min"]} revision')
    print(f'\nat {STUDY_WPM:.0f} words a minute for a first read with notes, '
          f'{REVISION_WPM:.0f} for a revision pass.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
