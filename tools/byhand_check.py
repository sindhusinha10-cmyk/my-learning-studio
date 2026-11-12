#!/usr/bin/env python3
"""Measure the three rules of a BY HAND block on the built chapter.

The writing standard sets three tests and the plan repeats them as acceptance:
six bullets and sixty words, a sketch with eight words of label and two numbers,
and a table of marks that adds up to the marks of the question. A rule that is
only in a document is a wish, so this reads the served page and counts.

    python3 tools/byhand_check.py            # report, exit 1 if any block fails
"""
import re
import sys

PAGES = ['polity/01a-trading-company.html',
         'polity/01b-company-rule.html',
         'polity/01c-crown-and-transfer.html']
LIMIT_WORDS = 60
LIMIT_LABEL = 8
LIMIT_NUMBERS = 2
BULLETS = 6


def text_of(html):
    html = re.sub(r'<[^>]+>', ' ', html)
    return ' '.join(html.split())


def check(section):
    sid = (re.search(r'id="byhand-([\w-]+)"', section) or [None, '?'])[1]
    bad = []

    lis = [text_of(x) for x in re.findall(r'<li>(.*?)</li>', section, re.S)]
    if len(lis) != BULLETS:
        bad.append(f'{len(lis)} bullets')
    words = sum(len(x.split()) for x in lis)
    if words > LIMIT_WORDS:
        bad.append(f'card {words} words')

    svg = re.search(r'<svg\b.*?</svg>', section, re.S)
    labels = numbers = 0
    if not svg:
        bad.append('no sketch')
    else:
        texts = re.findall(r'<text\b[^>]*>(.*?)</text>', svg.group(0), re.S)
        flat = ' '.join(text_of(t) for t in texts)
        numbers = len(re.findall(r'\d+(?:\.\d+)?', flat))
        labels = len(re.findall(r'[A-Za-z][A-Za-z.]+', re.sub(r'\d', ' ', flat)))
        if labels > LIMIT_LABEL:
            bad.append(f'sketch {labels} words of label')
        if numbers > LIMIT_NUMBERS:
            bad.append(f'sketch {numbers} numbers')

    marks = None
    m = re.search(r'carries 2 of the (\d+) marks', section)
    if m:
        marks = int(m.group(1))
    got_marks = got_words = None
    tallies = []
    for row in re.findall(r'<tr>(.*?)</tr>', section, re.S):
        cells = [text_of(c) for c in re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)]
        if len(cells) == 4:
            tallies.append((cells[2], cells[3]))
    if tallies:
        got_marks = sum(int(m) for _, m in tallies if m.isdigit()) or None
        got_words = sum(int(w) for w, _ in tallies if w.isdigit()) or None
    if marks is None:
        bad.append('no marks stated')
    elif got_marks != marks:
        bad.append(f'marks add to {got_marks}, question is {marks}')
    stated = re.search(r'(\d+) words, one diagram', section)
    if stated and got_words not in (None, int(stated.group(1))):
        bad.append(f'words add to {got_words}, stated {stated.group(1)}')

    return sid, words, labels, numbers, got_words, got_marks, bad


def check_page(path):
    """Return (rows, problems) for every BY HAND block on one page.

    check_polity.py calls this, so a round cannot report green with a block whose
    card has five bullets or whose marks add to nine.
    """
    s = open(path, encoding='utf-8').read()
    rows, problems = [], []
    for sec in re.findall(r'<section class="byhand".*?</section>', s, re.S):
        sid, words, labels, numbers, got_words, got_marks, bad = check(sec)
        rows.append((sid, words, labels, numbers, got_words, got_marks, bad))
        problems.extend(f'BY HAND {sid}: {p}' for p in bad)
    return rows, problems


def all_pages():
    """Rows and problems across the three parts, in part order."""
    rows, problems = [], []
    for path in PAGES:
        try:
            found, bad = check_page(path)
        except FileNotFoundError:
            problems.append(f'{path}: missing')
            continue
        part = path.split('/')[-1][:3]
        rows.extend((part,) + row for row in found)
        problems.extend(bad)
    return rows, problems


def main():
    rows, problems = all_pages()
    print(f'{len(rows)} BY HAND blocks in the three parts\n')
    print(f'{"block":12} {"card":>5} {"label":>6} {"nums":>5} {"words":>6} '
          f'{"marks":>6}  verdict')
    for part, sid, words, labels, numbers, got_words, got_marks, bad in rows:
        print(f'{part + " " + sid:12} {words:5} {labels:6} {numbers:5} '
              f'{str(got_words):>6} {str(got_marks):>6}  '
              f'{"ok" if not bad else "; ".join(bad)}')
    print()
    print('all three rules hold' if not problems else f'{len(problems)} rule(s) broken')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
