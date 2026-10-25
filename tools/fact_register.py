#!/usr/bin/env python3
"""Build the chapter 01 fact register, mechanically, from the served pages.

The register exists so that nothing can be lost quietly. Every dated or numbered claim in
the two chapter pages becomes one row, with the section it lives in, the year it carries,
the actor it names, the instrument it belongs to and the article that carries it today.
Rows are never typed by hand: a hand written register records what the author remembered,
which is exactly the failure it is meant to prevent.

    python3 tools/fact_register.py                    # writes 20-fact-register.csv
    python3 tools/fact_register.py --stats            # counts only
    python3 tools/fact_register.py --check            # verify every row against the pages

The source column is the page and the anchor, so a row can be followed back to the
sentence it came from with one click. That is deliberate: the register does not claim to
know where Laxmikanth says it, only where this chapter says it, and the chapter's own
source line covers the rest.
"""
import argparse
import csv
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'polity', 'work', '01', '20-fact-register.csv')

PAGES = [('1', 'polity/01a-trading-company.html'),
         ('2', 'polity/01b-company-rule.html'),
         ('3', 'polity/01c-crown-and-transfer.html')]

# A statute is named, not guessed: the register carries only instruments that exist in the
# chapter text, spelled as the chapter spells them.
INSTRUMENTS = [
    'Regulating Act', 'Amending Act', 'Pitt', 'Charter Act', 'Government of India Act',
    'Indian Councils Act', 'Indian Independence Act', 'Morley Minto', 'Montagu Chelmsford',
    'Rowlatt Act', 'Ilbert Bill', 'Indian High Courts Act', 'Government of India Act 1919',
    'Indian Universities Act', 'Press Act', 'Defence of India Act', 'Government of Burma Act',
    'Indian Arms Act', 'Vernacular Press Act', 'Indian Penal Code', 'Factory Act',
    'Santhal', 'Permanent Settlement', 'Ryotwari', 'Mahalwari', 'Indian Evidence Act',
    'Indian Contract Act', 'Specific Relief Act', 'Indian Companies Act',
    'Constitution of India', 'Constitution', 'Letters Patent', 'diwani', 'farman',
    'charter of 1600', 'Charter of 1600',
]

# Names that are organisations, not people, so the actor column stays about people.
ORG_WORDS = set('''act acts commission committee court council assembly government company
congress league empire crown parliament house lords commons india indian british english
bengal bombay madras calcutta delhi london punjab bihar orissa assam ceylon burma scotland
ireland england europe asia africa america china japan russia france portugal dutch
moghul mughal maratha sikh rajput presidency presidencies board treasury chancery bench
supreme high chief governor general viceroy secretary state directors proprietors royal
east west india house commons cabinet ministry party sabha samiti parishad journal times
january february march april may june july august september october november december
the and but for nor or so yet because when while after before during since until
article section schedule part chapter act rule clause list entry'''.split())

SENT = re.compile(r'(?<=[.!?])[\s]+(?=[A-Z0-9\u201c"(])')
TAG = re.compile(r'<[^>]+>')
CAPS = re.compile(r'\b([A-Z][a-z]+(?:\s+(?:of|de|ud|and)?\s*[A-Z][a-z]+)*)\b')
YEAR = re.compile(r'\b(1[5-9]\d\d)\b')


def sections(page_html):
    """Yield (anchor, number, nav title, block text) in document order."""
    pos = [(m.start(), m.group(1), m.group(2), m.group(3))
           for m in re.finditer(
               r'<h2[^>]*id="([^"]+)"[^>]*data-num="([^"]*)"[^>]*data-nav="([^"]*)"', page_html)]
    if not pos:
        pos = [(m.start(), m.group(1), '', m.group(1))
               for m in re.finditer(r'<h2[^>]*id="([^"]+)"', page_html)]
    pos.append((len(page_html), '__end__', '', ''))
    for i in range(len(pos) - 1):
        start, anchor, num, nav = pos[i]
        end = pos[i + 1][0]
        yield anchor, num, nav, page_html[start:end]


def blocks(chunk):
    """The text-bearing blocks of one section, in order: paragraphs, list items, cells."""
    out = []
    for m in re.finditer(r'<(p|li|td|dd|figcaption|blockquote)\b[^>]*>(.*?)</\1>',
                         chunk, re.S):
        text = html.unescape(TAG.sub(' ', m.group(2)))
        text = re.sub(r'\s+', ' ', text).strip()
        if text:
            out.append(text)
    return out


def sentences(text):
    for s in SENT.split(text):
        s = s.strip(' .;')
        if 25 <= len(s) <= 400:
            yield s


def is_fact(s):
    """A claim qualifies if it carries a year, an article, a percentage or a count."""
    if YEAR.search(s):
        return True
    if re.search(r'\bArticle\s+\d', s):
        return True
    if re.search(r'\b\d+\s?(?:per cent|percent|%)\b', s):
        return True
    if re.search(r'\b(?:Rs\.?|£|₹)\s?[\d,.]+', s):
        return True
    return False


def actor_of(s):
    best = ''
    for m in CAPS.finditer(s):
        cand = m.group(1).strip()
        words = [w for w in re.split(r'\s+', cand) if w]
        if len(words) < 2:
            continue
        if all(w.lower() in ORG_WORDS for w in words):
            continue
        if words[0].lower() in ('the', 'and', 'of'):
            continue
        if len(cand) > len(best):
            best = cand
    return best


def instrument_of(s):
    for name in INSTRUMENTS:
        if re.search(r'\b' + re.escape(name), s):
            return name
    return ''


def article_of(s):
    m = re.search(r'Articles?\s+(\d+[A-Z]?(?:\(\d+\))?(?:\(\w\))?)', s)
    return m.group(1) if m else ''


def date_of(s):
    years = YEAR.findall(s)
    if not years:
        return ''
    if len(years) >= 2 and len(set(years)) > 1:
        return years[0] + ' to ' + years[-1]
    return years[0]


def build():
    rows = []
    for part, rel in PAGES:
        path = os.path.join(ROOT, rel)
        page = open(path, encoding='utf-8').read()
        for anchor, num, nav, chunk in sections(page):
            if anchor == '__end__':
                continue
            for text in blocks(chunk):
                for s in sentences(text):
                    if not is_fact(s):
                        continue
                    rows.append({
                        'part': part,
                        'section': f'{num} {nav}'.strip() if num else nav,
                        'quote': s,
                        'date': date_of(s),
                        'actor': actor_of(s),
                        'instrument': instrument_of(s),
                        'article': article_of(s),
                        'source': f'{rel.split("/")[-1].replace(".html", "")}#{anchor}',
                        'status': 'retained',
                    })
    for i, r in enumerate(rows, 1):
        r['id'] = f'F{i:04d}'
    order = ['id', 'part', 'section', 'quote', 'date', 'actor', 'instrument', 'article',
             'source', 'status']
    return rows, order


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--stats', action='store_true')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args(argv[1:])
    rows, order = build()
    if not rows:
        sys.exit('no rows: the pages did not parse')
    if a.check:
        # every row must still be findable, word for word, in the page it names
        def flat(rel):
            raw = open(os.path.join(ROOT, rel), encoding='utf-8').read()
            # tags out, entities resolved, whitespace gone: what is compared is the
            # running text, not the markup that carries it
            return re.sub(r'\s+', '', html.unescape(TAG.sub(' ', raw)))

        pages = {rel.split('/')[-1].replace('.html', ''): flat(rel) for _p, rel in PAGES}
        missing = 0
        for r in rows:
            stem = r['source'].split('#')[0]
            probe = html.unescape(r['quote'])[:60]
            probe = re.sub(r'\s+', ' ', probe)
            if probe.replace(' ', '') not in re.sub(r'\s+', '', pages[stem]):
                missing += 1
                if missing <= 10:
                    print('  not found:', r['id'], r['part'], probe)
        print(f'{len(rows)} rows, {missing} not found on their page')
        return 1 if missing else 0
    if a.stats:
        from collections import Counter
        print(f'rows: {len(rows)}')
        print('by part:', Counter(r['part'] for r in rows))
        print('with a date:', sum(1 for r in rows if r['date']))
        print('with an instrument:', sum(1 for r in rows if r['instrument']))
        print('with an article:', sum(1 for r in rows if r['article']))
        print('with an actor:', sum(1 for r in rows if r['actor']))
        return 0
    with open(OUT, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=order)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f'wrote {os.path.relpath(OUT, ROOT)}: {len(rows)} rows')
    from collections import Counter
    print('by part:', dict(Counter(r['part'] for r in rows)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
