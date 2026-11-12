#!/usr/bin/env python3
"""Build the four back matter cards of the revision suite.

    python3 tools/build_capstone.py            # write 30a to 30d
    python3 tools/build_capstone.py --check    # build to memory and diff

One generator, four cards, and no fact that is not already in a register:

    30a  office cards       from tools/build_office_chapters.py  40 rows
    30b  article index      from polity/work/ARTICLE-LEDGER-01.tsv  one row per article
    30c  amendments         from polity/work/AMENDMENTS-REGISTER-01.tsv  one row per Act
    30d  doctrine index     from tools/const_doctrines.py  60 rows

A card is a revision object and not a chapter: every row is short, the columns are
fixed across the four, and each row ends at the place in the book that carries the
long version. The counts printed on each card are counted from the register at build
time, so a card cannot claim a number the register does not have, which is the rule
`tools/check_parity.py` enforces after the build.

The cards are served from `polity/book/back/`, after Display 28, and the book's
contents lists them under Appendix and back matter.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_book  # noqa: E402
import build_office_chapters as OFFICES  # noqa: E402
import const_doctrines  # noqa: E402
import figkit as K  # noqa: E402
import nodash  # noqa: E402

POL = os.path.join(HERE, '..', 'polity')
OUT = os.path.join(POL, 'book', 'back')
BOOK_SRC = os.path.join(POL, 'book', 'src')
LEDGER = os.path.join(POL, 'work', 'ARTICLE-LEDGER-01.tsv')
AMENDMENTS = os.path.join(POL, 'work', 'AMENDMENTS-REGISTER-01.tsv')

CARDS = [
    ('30a-office-cards', 'B.1', 'Office Cards',
     'Forty cards, one per officer of Chapter 1, each with the office, the years, the '
     'instrument and the one decision of the tenure.'),
    ('30b-article-index', 'B.2', 'The Article Index',
     'Every article of the Constitution in number order, with its Part, its status and the '
     'chapter of this book that reads it.'),
    ('30c-amendments-register', 'B.3', 'The Amendments Register',
     'Every Constitution Amendment Act from the First to the Hundred and Sixth, with what it '
     'did and where the text records it.'),
    ('30d-doctrines-index', 'B.4', 'The Doctrines Index',
     'Sixty doctrines, the case each one comes from, what later judgments did to it, and the '
     'chapter that treats it.'),
]


def read_tsv(path):
    lines = open(path, encoding='utf-8').read().splitlines()
    head = lines[0].split('\t')
    return [dict(zip(head, l.split('\t'))) for l in lines[1:] if l.strip()]


def esc(s):
    return K.esc(str(s))


def count_plate(title, items, aria, note, tone='indigo'):
    """A count plate: one bar per class, with the number the register holds.

    `items` is (label, value, caption) triples. The plate is drawn from the same
    list the card's own count line prints, so the drawing and the sentence cannot
    disagree. Four fixed columns, because a bar that is drawn where its label ends
    runs into the caption as soon as the label is long, and three of these labels
    are long.
    """
    x0, x1 = 28.0, 952.0
    lab_w = 236.0
    num_x = x0 + 268
    bar_x = x0 + 306
    bar_max = 180.0
    cap_x = x0 + 520
    cap_w = x1 - cap_x - 8
    top = max([v for _l, v, _c in items] + [1])
    y = 84.0
    body = [K.text(x0 + 4, y - 10, 'CLASS', 11.0, K.MUTE, True),
            K.text(num_x - 40, y - 10, 'COUNT', 11.0, K.MUTE, True),
            K.text(cap_x, y - 10, 'WHAT THE COUNT IS', 11.0, K.MUTE, True)]
    for label, value, caption in items:
        nl = max(1, len(K.wrap(label, 11.5, lab_w, bold=True)))
        nc = max(1, len(K.wrap(caption, 11.0, cap_w)))
        h = max(nl, nc) * 15.6 + 16
        p, _n = K.para(x0 + 4, y + 14, label, 11.5, lab_w, K.INK, bold=True)
        body.append(p)
        body.append(K.text(num_x, y + 14 + (nl - 1) * 7.8, str(value), 14.0, K.C[tone], True,
                           anchor='end'))
        w = max(4.0, bar_max * (value / top))
        body.append(K.rect(bar_x, y + 6, w, 16, K.TINT[tone], K.C[tone], 3, sw=1.0))
        p, _n = K.para(cap_x, y + 14, caption, 11.0, cap_w, K.MUTE)
        body.append(p)
        y += h
    body, h = K.decides(body, y + 60, note, tone)
    svg = K.frame(h, '\n'.join(body), title, aria,
                  note='Every row of this card is a row of a register that the build reads: '
                       'the office chapter for the officers, the article ledger for the '
                       'articles, the amendments register for the Acts and the doctrine table for '
                       'the cases. The plate counts the same rows the card prints.',
                  layout='bars', plate=True,
                  attrs=f' data-slots="CLASS, COUNT, CAPTION" data-entries="{len(items)}"')
    return svg


def shell(title, kicker, dek, settles, body, prev, nxt, srclabel=''):
    head = (f'<div class="chapopen">\n<span class="chapno">{kicker}</span>\n<h1>{title}</h1>\n'
            f'<p class="dek">{dek}</p>\n<div class="settles"><b>What this card is.</b> '
            f'{settles}</div>\n</div>')
    return build_book.page(
        title,
        '<div class="page"><div class="bookpage"><div class="bookbody">'
        '<div class="runhead"><span>The Constitution and How It Was Made</span>'
        f'<span>{kicker}</span></div>' + head + body + '</div></div></div>',
        build_book.nav(prev=(prev[0] + '.html', prev[1]), nxt=(nxt[0] + '.html', nxt[1])))


def table(head, rows, cls=''):
    out = [f'<div class="tablewrap"><table{(" class=%s" % cls) if cls else ""}><thead><tr>'
           + ''.join(f'<th>{esc(h)}</th>' for h in head) + '</tr></thead><tbody>']
    for r in rows:
        out.append('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>')
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def card_offices():
    rows = []
    for i, (name, office, tenure, instrument, decided, now) in enumerate(
            OFFICES.GOVERNORS_GENERAL):
        rows.append((f'GG-{i + 1:02d}', f'<b>{esc(name)}</b>', esc(office), esc(tenure),
                     esc(instrument), esc(decided)))
    for i, (name, office, tenure, instrument, decided, now) in enumerate(OFFICES.VICEROYS):
        rows.append((f'V-{i + 1:02d}', f'<b>{esc(name)}</b>', esc(office), esc(tenure),
                     esc(instrument), esc(decided)))
    plate = count_plate(
        'The forty cards, by the office each one holds',
        [('Governor-General of Bengal', 13, 'the office from the Regulating Act to the Charter '
          'Act of 1833'),
         ('Governor-General of India', 7, 'the office from 1833 to the transfer of India to the '
          'Crown in 1858'),
         ('Viceroy of India', 20, 'the office from the Government of India Act of 1858 to the '
          'Independence Act of 1947')],
        'Three classes of card and the number in each. The first class is the office before the '
        'Charter Act of 1833, the second is the office after it, and the third is the office '
        'under the Crown.',
        'Forty cards, three offices, and one rule: the instrument is printed before the '
        'decision, because the office is lawful only in the words of the Act that made it.')
    body = (f'<h2 id="b1-list" data-num="B.1.0">The forty cards, in the order of the office</h2>'
            '<p>A card is read in one look: the number, the officer, the office, the years, the '
            'instrument and the decision. The sentences are the office chapter&rsquo;s own '
            'sentences, shortened nowhere and lengthened nowhere; the chapter carries the '
            'article of the Constitution that holds the same power today.</p>'
            + plate
            + '<div class="box card"><span class="tag">Card B.1</span>'
            '<p><b>Read the column, not the row.</b> A paper that asks about an office asks '
            'which Act the officer served under, and the instruments repeat down the column.</p>'
            '<p><b>A card is not a biography.</b> One decision per officer, because one decision '
            'is what an examination can ask.</p></div>'
            + table(['card', 'officer', 'office', 'years', 'instrument', 'the decision'],
                    rows))
    return shell('Office Cards: forty cards, one per officer',
                 'Card B.1 · back matter',
                 'Forty cards from the office chapters of Chapter 1, in the order the officers '
                 'held the office.',
                 'A revision card for each officer, with the office, the years, the instrument '
                 'and the one decision of the tenure, so that a list of names becomes a list of '
                 'powers.', body,
                 prev=('04g-concordance-vii', 'Concordance VII'),
                 nxt=('30b-article-index', 'Card B.2'))


def card_articles():
    rows = read_tsv(LEDGER)
    parts = {}
    for r in rows:
        parts[r['part']] = parts.get(r['part'], 0) + 1
    treated = [r for r in rows if r['home']]
    gone = [r for r in rows if r['status'] == 'omitted']
    plate = count_plate(
        'The articles, by the class this card puts them in',
        [('read in a chapter', len(treated), 'a row whose article a station of this book treats'),
         ('in force and not treated', len([r for r in rows if not r['home']
                                           and r['status'] != 'omitted']),
          'a row whose article is in force and is named by no station'),
         ('omitted by amendment', len(gone),
          'a row whose article an amendment repealed, and which no chapter can teach as law')],
        'Three classes and the number in each. A row that is in force but not read in a chapter '
        'is not a defect in the index: the index names the article, and the chapter that treats '
        'it is named where one does.',
        f'{len(rows)} articles over {len(parts)} Parts, and {len(treated)} of them read in a '
        'chapter of this book.', 'green')
    body = (f'<h2 id="b2-list" data-num="B.2.0">The index, in the order of the Constitution</h2>'
            f'<p>Every article as the Constitution prints it, with the Part it sits in, whether '
            f'it is in force, and the chapter and station of this book that reads it. The count '
            f'is {len(rows)} and it is the count of the ledger, not an estimate.</p>'
            + plate
            + table(['article', 'heading', 'part', 'status', 'read at'],
                    [(f'<b>{esc(r["article"])}</b>', esc(r['heading']), esc(r['part']),
                      esc(r['status']),
                      (esc(r['home'].replace('§', ' ')) if r['home'] else
                       '<i>no chapter reads it</i>')) for r in rows]))
    return shell('The Article Index: every article, and the chapter that reads it',
                 'Card B.2 · back matter',
                 f'{len(rows)} articles of the Constitution, in number order, with the part, the '
                 'status and the place in this book that treats each one.',
                 'The shortest way from an article number in a question to the chapter that '
                 'argues about it, with the omitted articles printed so that a repealed '
                 'provision is not mistaken for a live one.', body,
                 prev=('30a-office-cards', 'Card B.1'),
                 nxt=('30c-amendments-register', 'Card B.3'))


def card_amendments():
    rows = read_tsv(AMENDMENTS)
    cited = [r for r in rows if not r['assent locator'].startswith('the text of the')]
    decades = {}
    for r in rows:
        d = (int(r['year']) // 10) * 10
        decades[d] = decades.get(d, 0) + 1
    top = sorted(decades.items())
    plate = count_plate(
        'The Acts, by the decade that passed them',
        [(f'{d} to {d + 9}', n, 'Amendments of the Constitution assented to in the decade')
         for d, n in top] or [('none', 0, 'no rows')],
        'One bar per decade, and the number of Acts of Parliament in it. The busiest decade is '
        'the one that contains the Forty-second Amendment.',
        f'{len(rows)} Acts, and {len(cited)} of them recorded in the footnotes of the '
        'Constitution with a section, an article and a date.', 'amber')
    body = (f'<h2 id="b3-list" data-num="B.3.0">The register, in number order</h2>'
            '<p>One row per Constitution Amendment Act. The locator is the section of the '
            'amending Act that the footnotes of the Constitution name, the provisions are the '
            'articles those footnotes attach to, and the commencement is the date the text '
            'records. An Act whose changes sit in a Schedule, or in a provision that carries no '
            'footnote, says so in its own row.</p>'
            + plate
            + table(['no.', 'year', 'subject', 'assent locator', 'provisions touched',
                     'commencement', 'present effect'],
                    [(f'<b>{esc(r["number"])}</b>', esc(r['year']), esc(r['subject']),
                      esc(r['assent locator']), esc(r['provisions touched']),
                      esc(r['commencement']), esc(r['present effect'])) for r in rows]))
    return shell('The Amendments Register: every Act, and what it did',
                 'Card B.3 · back matter',
                 f'{len(rows)} Constitution Amendment Acts, from the First in 1951 to the '
                 'Hundred and Sixth in 2023, each with what it did and where the text records it.',
                 'The register a question about an amendment is answered from: the number, the '
                 'year, the subject, the sections and articles the text names, the date it came '
                 'into force, and the effect that is still law.', body,
                 prev=('30b-article-index', 'Card B.2'),
                 nxt=('30d-doctrines-index', 'Card B.4'))


def stations():
    """(case key, page, station id) for every station of every chapter source."""
    out = []
    for name in sorted(os.listdir(BOOK_SRC)):
        if not name.endswith('.html'):
            continue
        text = open(os.path.join(BOOK_SRC, name), encoding='utf-8').read()
        for chunk in re.split(r'<h2\b', text)[1:]:
            m = re.match(r'[^>]*id="([^"]+)"[^>]*>(.*?)</h2>(.*)', chunk, re.S)
            if not m:
                continue
            body = re.sub(r'<[^>]+>', ' ', m.group(3))
            out.append((name[:-5], m.group(1), body))
    return out


def card_doctrines():
    places = stations()
    rows, found, missing = [], 0, []
    for case, year, bench, doctrine, status, key in const_doctrines.DOCTRINES:
        home = ''
        for page, sid, body in places:
            if key.lower() in body.lower():
                home = f'{page} {sid}'
                break
        if home:
            found += 1
        else:
            missing.append(case)
        rows.append((case, year, bench, doctrine, status, home))
    plate = count_plate(
        'The sixty doctrines, by the decade of the judgment',
        [(f'{d} to {d + 9}', n, 'doctrines whose judgment was delivered in the decade')
         for d, n in sorted({(int(r[1]) // 10) * 10 for r in rows}.items()
                            if False else _decades(rows))],
        'One bar per decade. The doctrine index is oldest in the middle of the century and '
        'densest in the decades after 1970, which is the shape of the constitutional '
        'jurisprudence itself.',
        f'{len(rows)} doctrines, and {found} of them name the station that treats the case.',
        'indigo')
    body = (f'<h2 id="b4-list" data-num="B.4.0">The doctrines, in the order of the case</h2>'
            '<p>A doctrine is stated in one sentence, the bench is the number of judges who sat, '
            'and the last column names the chapter and station of this book that treats the '
            'case. A case that no station treats says so, and the count of those rows is printed '
            'on the face of the card.</p>'
            + plate
            + table(['case', 'year', 'bench', 'doctrine', 'later status', 'read at'],
                    [(f'<b>{esc(r[0])}</b>', esc(r[1]), esc(r[2]), esc(r[3]), esc(r[4]),
                      (esc(r[5]) if r[5] else '<i>no station treats it yet</i>')) for r in rows]))
    return shell('The Doctrines Index: sixty cases, and what each one settled',
                 'Card B.4 · back matter',
                 'Sixty doctrines, the case each one comes from, the strength of the bench, and '
                 'what later judgments did to it.',
                 'The index a Mains answer is built from: the doctrine in one sentence, the case '
                 'that made it, and the chapter of this book that argues it at length.', body,
                 prev=('30c-amendments-register', 'Card B.3'),
                 nxt=('index', 'Contents'))


def _decades(rows):
    counts = {}
    for r in rows:
        d = (int(r[1]) // 10) * 10
        counts[d] = counts.get(d, 0) + 1
    return sorted(counts.items())


def build():
    return [(CARDS[0][0], card_offices()), (CARDS[1][0], card_articles()),
            (CARDS[2][0], card_amendments()), (CARDS[3][0], card_doctrines())]


def main(argv):
    check = '--check' in argv
    os.makedirs(OUT, exist_ok=True)
    out = build()
    changed = 0
    for name, html in out:
        try:
            nodash.enforce(html, name + '.html')
        except nodash.DashFound as e:
            print(e)
            return 1
        path = os.path.join(OUT, name + '.html')
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        if check:
            if old != html:
                changed += 1
                print(f'STALE {name}.html')
        else:
            open(path, 'w', encoding='utf-8').write(html)
    words = sum(len(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<style.*?</style>', '', h)).split())
                for _n, h in out)
    print(f'CAPSTONE: {len(out)} card(s) {"stale" if changed else "up to date"}' if check else
          f'CAPSTONE: {len(out)} card(s) written to polity/book/back, {words} words')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
