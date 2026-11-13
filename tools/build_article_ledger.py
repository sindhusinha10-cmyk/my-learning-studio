#!/usr/bin/env python3
"""Write the article ledger: one row per article of the Constitution.

    COI=path/to/constitution.js python3 tools/build_article_ledger.py
    python3 tools/build_article_ledger.py --print 20

The ledger is the register Appendix A and the back matter card B.2 are built
from, so it is generated and not typed. Ten fields of the bare text are read
(`num`, `heading`, `part`, `partTitle`, `omitted`, `chapter`, `group`, `n`,
the paragraph list and the amendment note list) and six are kept for the reader:

    article   the number as the Constitution prints it
    heading   the marginal heading
    part      the Part it sits in
    status    in force, in force and amended, or omitted
    reading   what it provides, inside the tier's word ceiling
    home      the station of this book that treats it, where one does

Three columns follow the six and are measurement, not reading: the tier, the
word ceiling of that tier and the words this row actually spends.

**Where the words come from.** Tier A is an article this book treats, and its
reading is the book's own sentences, taken from the station named in `home`; the
ceiling is 75 words because the reader already holds the station. Tier B is an
article in force that no station treats, and its reading is the article's own
operative words; the ceiling is 140. Tier C is an omitted article, whose reading
is the repeal note; the ceiling is 35. Nothing is paraphrased into a budget: a
reading stops at the last sentence that fits and the words that follow are in
the Constitution, not deleted from it. The count of rows is the count of
articles, and the planner's 503 is an estimate this file replaces with a
measurement.

The source is the bare text of the Constitution as on 1 May 2024, published by
the Legislative Department and updated to the 106th Amendment. Dashes in the
official text are set as a colon or a comma by the house rule that refuses them.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POL = os.path.join(HERE, '..', 'polity')
BOOK_SRC = os.path.join(POL, 'book', 'src')
OUT = os.path.join(POL, 'work', 'ARTICLE-LEDGER-01.tsv')
PARTS_OUT = os.path.join(POL, 'work', 'CONSTITUTION-PARTS-01.tsv')

# The ten fields read, the six kept, and the three that measure the six.
SRC_FIELDS = ('num', 'heading', 'part', 'partTitle', 'omitted', 'chapter', 'group',
              'n', 'paras', 'notes')
READER = ('article', 'heading', 'part', 'status', 'reading', 'home')
MEASURE = ('tier', 'ceiling', 'words')
# The word ceiling of each tier, as the checklist states it: A 75, B 140, C 35.
CEILING = {'A': 75, 'B': 140, 'C': 35}

MARKER = re.compile(r'\u27e8\d+\u27e9|\u27e6\d+\u27e7|\*+')
DASH = re.compile(r'\s*\u2014\s*')


def load(path):
    """The bare text, from the file the site ships as `window.COI = {...};`."""
    raw = open(path, encoding='utf-8').read()
    start = raw.find('{')
    if start < 0:
        raise SystemExit(f'{path}: no JSON object in the file')
    return json.loads(raw[start:].rstrip().rstrip(';'))


def clean(s):
    """The official text without footnote markers, with its dashes set as ours."""
    s = MARKER.sub('', s or '')
    # the bare text marks every substituted word in square brackets; the words
    # are the article's and the brackets are the edition's
    s = s.replace('[', '').replace(']', '')
    s = DASH.sub(': ', s)
    s = s.replace('\u2013', ', ')
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def sentences(text):
    """Sentences, so a reading can stop without cutting one in half."""
    parts = re.split(r'(?<=[.;:?])\s+', text)
    return [p.strip() for p in parts if p.strip()]


def clip(text, ceiling):
    """The longest run of whole sentences that fits, and the words it spends."""
    out, n = [], 0
    for s in sentences(text):
        k = len(s.split())
        if n + k > ceiling and out:
            break
        if n + k > ceiling and not out:
            # one sentence longer than the ceiling: it is kept whole, because a
            # reading is not allowed to stop in the middle of one, and the count
            # column says what it cost
            out.append(s)
            n += k
            break
        out.append(s)
        n += k
    return ' '.join(out), n


def stations():
    """{article: (page, station id, station heading, body)} from the book sources.

    A station is an `h2` with an id. A concordance is read in book order, so the
    station that keeps an article is chosen in three steps: a station whose own
    heading names the article wins, because that station is about it; failing
    that, the first station in reading order that names it; and failing both,
    nothing, and the row is a tier B row with no home.
    """
    order = {name[:-5]: i for i, name in enumerate(sorted(os.listdir(BOOK_SRC)))
             if name.endswith('.html')}
    found = {}
    for name in sorted(os.listdir(BOOK_SRC)):
        if not name.endswith('.html') or name[:3] in ('01d', '01e'):
            continue
        text = open(os.path.join(BOOK_SRC, name), encoding='utf-8').read()
        for chunk in re.split(r'<h2\b', text)[1:]:
            m = re.match(r'[^>]*id="([^"]+)"[^>]*>(.*?)</h2>(.*)', chunk, re.S)
            if not m:
                continue
            sid = m.group(1)
            head = clean(re.sub(r'<[^>]+>', ' ', m.group(2)))
            body = re.sub(r'<svg\b.*?</svg>', ' ', m.group(3), flags=re.S)
            named = set(re.findall(r'\bArticles?\s+(\d{1,3}[A-Z]{0,3})\b',
                                   m.group(2) + body))
            for art in named:
                found.setdefault(art, []).append(
                    (order[name[:-5]], name[:-5], sid, head, clean(re.sub(r'<[^>]+>', ' ', body))))
    out = {}
    for art, hits in found.items():
        hits.sort(key=lambda h: (0 if re.search(r'\bArticles?\s+%s\b' % re.escape(art), h[3])
                                 else 1, h[0]))
        out[art] = hits[0][1:]
    return out


def reading_for(art, rec, home):
    """The reading of one row, inside its tier's ceiling. Returns (tier, text, words)."""
    num = rec['num']
    if rec['omitted']:
        note = ''
        for n in rec.get('notes') or []:
            t = clean(n.get('text', ''))
            if t and ('omitted' in t.lower() or 'repealed' in t.lower()):
                note = t
                break
        if not note:
            note = ('Omitted by an amendment of the Constitution; the article no longer '
                    'forms part of the text a reader is examined on.')
        said, n = clip(note, CEILING['C'])
        return 'C', said, n
    if home:
        # The reading of a treated article is still the article's own operative
        # words, and the station pointer beside it is the book's reading of them.
        # Quoting the station instead lost the article: the sentence a station
        # writes that happens to name Article 3 is usually about something else,
        # and a concordance whose Article 3 row is about Article 3 is the whole
        # point of the concordance.
        said = ' '.join(clean(p.get('t', '')) for p in rec.get('paras') or [])
        said, n = clip(said, CEILING['A'])
        return 'A', said, n
    said = ' '.join(clean(p.get('t', '')) for p in rec.get('paras') or [])
    said, n = clip(said, CEILING['B'])
    return 'B', said, n


def status_of(rec):
    if rec['omitted']:
        return 'omitted'
    return 'in force and amended' if (rec.get('notes') or []) else 'in force'


def rows(source):
    home = stations()
    out = []
    for rec in source['articles']:
        num = rec['num']
        h = home.get(num)
        tier, said, n = reading_for(num, rec, h)
        head = clean(rec['heading'])
        head = re.sub(r'\s*[.,]?\s*(Omitted|Repealed)\s*$', '', head).strip()
        head = re.sub(r'\s*[.,]?\s*[-.:]\s*$', '', head).strip()
        out.append((num, head or '(no marginal heading)',
                    rec['part'], status_of(rec), said,
                    ('%s §%s' % (h[0], h[1])) if h else '',
                    tier, str(CEILING[tier]), str(n)))
    return out


def write_parts(source, path=PARTS_OUT):
    """The Parts, with the articles each one holds, as a register of its own.

    A concordance page is read Part by Part, so the name of a Part has to travel
    beside its number, and the bare text is the only place it is spelled out.
    """
    rows, seen = [], []
    for rec in source['articles']:
        if not seen or seen[-1][0] != rec['part']:
            seen.append([rec['part'], 0, rec['num'], rec['num']])
        seen[-1][1] += 1
        seen[-1][3] = rec['num']
    titles = {p['num']: p['title'] for p in source.get('parts') or []}
    for part, n, first, last in seen:
        rows.append((part, titles.get(part, ''), first, last, str(n)))
    lines = ['\t'.join(('part', 'title', 'first', 'last', 'articles'))]
    for r in rows:
        lines.append('\t'.join(str(x).replace('\t', ' ') for x in r))
    open(path, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(f'CONSTITUTION PARTS: {len(rows)} part(s) written to {os.path.relpath(path)}')
    return rows


def write(data, path=OUT):
    head = list(READER) + list(MEASURE)
    lines = ['\t'.join(head)]
    for r in data:
        lines.append('\t'.join(str(x).replace('\t', ' ') for x in r))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    tiers = {}
    for r in data:
        tiers[r[6]] = tiers.get(r[6], 0) + 1
    words = sum(int(r[8]) for r in data)
    treated = sum(1 for r in data if r[5])
    print(f'ARTICLE LEDGER: {len(data)} row(s) written to {os.path.relpath(path)}')
    print('ARTICLE LEDGER: ' + ', '.join('tier %s %d' % (k, tiers[k]) for k in sorted(tiers))
          + f'; {treated} row(s) point at a station; {words} words in all')
    over = [r[0] for r in data if int(r[8]) > int(r[7])]
    if over:
        print('ARTICLE LEDGER: %d row(s) spend more than their ceiling, each one sentence '
              'that cannot be cut: %s' % (len(over), ', '.join(over[:12])))
    return data


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', default=os.environ.get('COI', ''))
    ap.add_argument('--print', dest='show', type=int, default=0)
    ap.add_argument('--out', default=OUT)
    a = ap.parse_args(argv)
    if not a.source or not os.path.exists(a.source):
        print('ARTICLE LEDGER: no source. Set COI to the bare text file, which the '
              'repository does not carry: the Legislative Department edition of 1 May 2024, '
              'updated to the 106th Amendment.')
        return 2
    source = load(a.source)
    write_parts(source)
    data = write(rows(source), a.out)
    for r in data[:a.show]:
        print('\t'.join(str(x) for x in r))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
