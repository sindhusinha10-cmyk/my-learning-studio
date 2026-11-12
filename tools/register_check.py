#!/usr/bin/env python3
"""Measure how far a page's prose sits from the house register.

The register is defined in polity/work/REGISTER.md. This script does not judge
style in the abstract; it counts the specific constructions that make a page read
as dictated rather than written: the second person, the rhetorical hook, the
metaphor, the dash used as punctuation, the coaching vocabulary, the fragment
written for effect.

Each hit has a weight, and the score is reported per thousand words of prose, so
a short page with three hooks is not mistaken for a long page with three.

    python3 tools/register_check.py                 # every source page
    python3 tools/register_check.py polity/src/01-historical-background.html
    python3 tools/register_check.py --strict        # exit 1 above the ceiling
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'polity', 'src')
# The site page for most chapters is only a shell: build_polity.py takes the
# body from polity/book/src. Both trees are therefore scored.
BOOK = os.path.join(HERE, '..', 'polity', 'book', 'src')
CEILING = 3.0

# (label, weight, regular expression)
MARKERS = [
    ('em dash', 2.0, r'[\u2014\u2013]'),
    ('second person', 3.0, r'\b(?:you|your|yours|yourself|we|our|ours|us|let us)\b'),
    ('instruction to reader', 3.0,
     r'\b(?:remember that|note that|notice (?:that|how|what)|look at|think about|ask yourself|'
     r'start with|hold on to|keep in mind|picture this|'
     r'read (?:the|this) (?:page|chapter|table|figure|paragraph|list|section|rule|column|diagram))\b'),
    ('coaching vocabulary', 3.0,
     r'\b(?:exam lens|trap|traps|trick|earns? (?:a )?marks?|cost marks?|memorise|memorize|'
     r'revise|revision|in \d+ seconds|self-test|test yourself|mnemonic)\b'),
    ('metaphor', 2.0,
     r'\b(?:seesaw|hinge|toothless|leash|high-water|paradox|warning label|envelope|'
     r'arithmetic of|quietly|neat illustration|blunt|stark|sheer)\b'),
    ('rhetorical link', 1.5,
     r'\b(?:which is why|this is why|that is the whole|the whole point|the point is|'
     r'it is worth|worth quoting|worth noting|the reason .{0,30} is)\b'),
    ('contrast turn', 1.0, r'\bnot\b[^.;]{2,60}\bbut\b'),
    ('question in prose', 1.5, r'\?'),
    ('filler', 0.5, r'\b(?:arguably|of course|in fact|precisely|actually|really)\b'),
    ('exclamation', 2.0, r'!'),
]

TAG = re.compile(r'<[^>]+>')

# Question papers and model answers are reproduced and not written: an
# examination question keeps its question mark. These are masked before scoring.
REPRODUCED = [
    re.compile(r'<ol class="drill".*?</ol>', re.S),
    re.compile(r'<div class="q">.*?</div>', re.S),
    re.compile(r'<table\b(?:(?!</table>).)*?Question(?:(?!</table>).)*?</table>', re.S),
    re.compile(r'<p\b(?:(?!</p>).)*?Answer:(?:(?!</p>).)*?</p>', re.S),
]


def mask_reproduced(html):
    for pat in REPRODUCED:
        html = pat.sub(' QUOTED ', html)
    return html


SVG = re.compile(r'<svg\b.*?</svg>', re.S)


def overridden_site_pages():
    """Site pages whose body build_polity.py takes from polity/book/src.

    The site file for those chapters is a shell only; its text never reaches a
    built page, so scoring it would report a defect the reader cannot see.
    """
    src = open(os.path.join(HERE, 'build_polity.py'), encoding='utf-8').read()
    m = re.search(r'BOOK_SRC = \{(.*?)\}\s*\.get\(', src, re.S)
    if not m:
        return set()
    pairs = re.findall(r"'([\w-]+)':\s*'([\w.-]+)'", m.group(1))
    return {slug for slug, book in pairs if os.path.exists(os.path.join(BOOK, book))}


def prose_of(path):
    """The readable text of a page: no SVG labels, no markup, no attributes.

    Three things are removed before scoring, because they are not the author's
    own prose: the question bank and the retrieval check, which are questions by
    design; the six field chain, which is a table of fields; the prev/next
    navigation, which prints the next chapter's title; and text inside quotation
    marks, which is a quotation and is reproduced as it stands.
    """
    h = open(path, encoding='utf-8', errors='ignore').read()
    h = re.sub(r'<div class="prevnext".*?</div>', ' ', h, flags=re.S)
    # The pedagogical apparatus is not prose either. The six field chain is a
    # table of fields, and the retrieval check is six questions by design, so
    # scoring them would report the apparatus as a fault in the chapter's voice.
    h = re.sub(r'<section class="chain".*?</section>', ' ', h, flags=re.S)
    h = re.sub(r'<section class="recall".*?</section>', ' ', h, flags=re.S)
    h = re.sub(r'<blockquote\b.*?</blockquote>', ' QUOTED ', h, flags=re.S)
    h = mask_reproduced(h)
    h = re.sub(r'<blockquote\b.*?</blockquote>', ' QUOTED ', h, flags=re.S)
    h = re.sub(r'\u201c[^\u201d]{0,400}\u201d', ' QUOTED ', h)
    h = re.sub(r'"[^"]{0,400}"', ' QUOTED ', h)
    # The question bank is questions by design, so it is not scored as prose.
    h = re.sub(r'<details\b.*?</details>', ' ', h, flags=re.S)
    h = SVG.sub(' ', h)
    h = TAG.sub(' ', h)
    h = re.sub(r'&[a-z]+;', ' ', h)
    return re.sub(r'\s+', ' ', h)


def score(text):
    words = max(len(text.split()), 1)
    hits, total = {}, 0.0
    for label, weight, pattern in MARKERS:
        n = len(re.findall(pattern, text, re.I))
        if n:
            hits[label] = n
            total += n * weight
    return total / words * 1000, hits, words


def main(argv):
    args = [a for a in argv[1:] if not a.startswith('-')]
    if args:
        files = args
    else:
        dead = overridden_site_pages()
        files = sorted(glob.glob(os.path.join(BOOK, '*.html')))
        for f in sorted(glob.glob(os.path.join(SRC, '*.html'))):
            slug = re.sub(r'^\d+[a-z]?-', '', os.path.basename(f)[:-5])
            if slug not in dead:
                files.append(f)
    rows, worst = [], []
    for f in files:
        text = prose_of(f)
        rate, hits, words = score(text)
        name = os.path.basename(f)
        if os.path.dirname(os.path.abspath(f)) == os.path.abspath(BOOK):
            name = 'book/' + name
        rows.append((name, words, rate, hits))
        if args:
            worst.append((os.path.basename(f), words, rate, hits))
            rows[-1] = (os.path.basename(f), words, rate, hits)
    if args:
        for name, words, rate, hits in worst:
            print(f'{name}  {words} words  {rate:.1f} per 1000')
            for label, n in sorted(hits.items(), key=lambda kv: -kv[1]):
                print(f'   {label:26} {n}')
        return 0
    rows.sort(key=lambda r: -r[2])
    print(f'{"page":44}{"words":>7}{"rate":>8}  main offenders')
    for name, words, rate, hits in rows:
        top = ', '.join(f'{k} {v}' for k, v in sorted(hits.items(), key=lambda kv: -kv[1])[:3])
        flag = '  ' if rate <= CEILING else '!!'
        print(f'{flag}{name:42}{words:>7}{rate:>8.1f}  {top}')
    mean = sum(r[2] for r in rows) / len(rows)
    over = [r for r in rows if r[2] > CEILING]
    print(f'\n{len(rows)} pages, mean {mean:.1f} per 1000, {len(over)} above the ceiling of '
          f'{CEILING}')
    if '--strict' in argv and over:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
