#!/usr/bin/env python3
"""Build Appendix A: the master article concordance, in seven parts.

    python3 tools/build_appendix_a.py            # write the seven pages
    python3 tools/build_appendix_a.py --check    # build to memory and diff

The input is `polity/work/ARTICLE-LEDGER-01.tsv`, written by
`tools/build_article_ledger.py`. One row of that file is one article of the
Constitution and carries six reader fields and three measurements. This tool
turns the rows into pages and adds nothing to them: the reading of an article is
the ledger's text, and the article it points at is the station the ledger names.

**Why the pages live here and not in `polity/book/src/`.** The chapter sources in
that directory are checked by `tools/check_numbering.py` against the chapter
blueprints pinned at `polity/blueprints/chapters/` (SPEC-PIN, commit `6abada8`),
and that file set names 42 page files. Appendix A is not one of them, and the
pinned copy is read only, so a page put there would either fail the numbering
gate or require the specification to be edited to match a page, which is the one
repair the pin forbids. The appendix is therefore built into `polity/book/back/`
as back matter, is linked from the book's contents, and is checked by
`tools/check_parity.py`, which reads this generator's output against the ledger.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_book  # noqa: E402  (the book's shell, so a page here looks like a page there)
import figkit as K  # noqa: E402
import nodash  # noqa: E402

POL = os.path.join(HERE, '..', 'polity')
OUT = os.path.join(POL, 'book', 'back')
LEDGER = os.path.join(POL, 'work', 'ARTICLE-LEDGER-01.tsv')
PARTS = os.path.join(POL, 'work', 'CONSTITUTION-PARTS-01.tsv')
PARTS_ON_PAGE = 7


def read_tsv(path):
    lines = open(path, encoding='utf-8').read().splitlines()
    head = lines[0].split('\t')
    return [dict(zip(head, l.split('\t'))) for l in lines[1:] if l.strip()]


def roman(n):
    out = ''
    for value, sym in ((10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= value:
            out += sym
            n -= value
    return out


def part_title(parts, code):
    for p in parts:
        if p['part'] == code:
            return p['title'].title()
    return 'Part ' + code


def home_link(home):
    """`17-emergency §s17-5` becomes a link into the chapter that holds it."""
    if not home or '§' not in home:
        return ''
    page, sid = home.split('§', 1)
    num = page.split('-')[0]
    return (f'<a href="../{page}.html#{sid}">{num}, §{sid}</a>')


def entry(row):
    """One article as a heading, a line of facts and its reading."""
    art = row['article']
    home = home_link(row['home'])
    bits = [f'<b>Part {row["part"]}</b>', row['status'],
            f'tier {row["tier"]}, {row["words"]} words']
    if home:
        bits.append('read at ' + home)
    return (f'<h3 id="a-{art}">Article {art} · {K.esc(row["heading"])}</h3>\n'
            f'<p class="hi">{" · ".join(bits)}</p>\n'
            f'<p>{K.esc(row["reading"])}</p>')


def parts_plate(rows, parts, index):
    """The Parts in this stretch of the concordance, with their arithmetic.

    A reader arrives at a range of articles and the first question is which
    Parts the range crosses and how much of it is live law. The drawing answers
    it in one glance: one row per Part, the articles it holds here, how many of
    them a chapter of this book reads, and how many were omitted by amendment.
    """
    order = []
    for r in rows:
        if not order or order[-1] != r['part']:
            order.append(r['part'])
    x0, x1 = 28.0, 952.0
    chip, y = 34.0, 86.0
    body = [K.text(x0 + 4, y - 8, 'PART', 11.0, K.MUTE, True),
            K.text(x0 + 74, y - 8, 'THE ARTICLES HERE · HOW MANY A CHAPTER READS · HOW MANY WERE '
                   'OMITTED', 11.0, K.MUTE, True)]
    first_art, last_art = rows[0]['article'], rows[-1]['article']
    for code in order:
        mine = [r for r in rows if r['part'] == code]
        treated = sum(1 for r in mine if r['tier'] == 'A')
        gone = sum(1 for r in mine if r['tier'] == 'C')
        title = part_title(parts, code)
        if len(mine) == 1:
            line = (f'article {mine[0]["article"]}, read in a chapter, no article of this Part '
                    'omitted')
        else:
            span = f'{mine[0]["article"]} to {mine[-1]["article"]}'
            line = (f'articles {span}, {len(mine)} in all, {treated} read in a chapter, '
                    f'{gone} omitted')
        if gone:
            tone = 'crimson'
        elif treated * 2 >= len(mine):
            tone = 'indigo'
        else:
            tone = 'green'
        w = x1 - x0 - 74 - 16
        h = 26 + 16 * len(K.wrap(title + ' ' + line, 11.5, w))
        body.append(K.rect(x0, y, x1 - x0, h, K.TINT[tone], K.C[tone], 8, sw=1.2))
        body.append(f'<circle cx="{x0 + chip/2:.1f}" cy="{y + 21:.1f}" r="13" fill="{K.C[tone]}"/>')
        body.append(K.text(x0 + chip / 2, y + 24, code, 10.5 if len(code) < 4 else 9.0,
                           '#fdfcf8', True, anchor='middle'))
        p, n = K.para(x0 + 74, y + 19, title, 11.5, w, K.INK, bold=True)
        body.append(p)
        p, _n = K.para(x0 + 74, y + 19 + n * 15.6, line, 11.0, w, K.MUTE)
        body.append(p)
        y += h + 9
    body, h = K.decides(
        body, y + 74,
        f'Articles {first_art} to {last_art} cross {len(order)} Part'
        f'{"s" if len(order) != 1 else ""}, and every row of the range says whether it is '
        f'law a candidate can be asked about.', 'indigo')
    svg = K.frame(h, '\n'.join(body),
                  f'The Parts of the Constitution between Article {first_art} and '
                  f'Article {last_art}',
                  f'{len(order)} rows, one per Part, giving the Part number, its name, the '
                  f'articles of the range that fall in it, how many of them a chapter of this '
                  f'book reads and how many an amendment omitted. A Part with an omitted '
                  f'article is drawn in crimson because an omitted article is the one a '
                  f'candidate answers from memory.',
                  note='The counts are of articles and not of Parts: Part IX and Part IXA carry '
                       'the lettered articles 243A to 243ZG and 243ZH to 243ZT, and each lettered '
                       'article is one row of the concordance. The omitted article is printed in '
                       'the Constitution with the word Omitted in place of its text, and the row '
                       'that carries it says so rather than leaving a gap.',
                  layout='bars', plate=True,
                  attrs=f' data-slots="PART, NAME, ARTICLES, READ, OMITTED" '
                        f'data-entries="{len(order)}"')
    return svg


def page_of(rows, parts, index, total):
    first, last = rows[0]['article'], rows[-1]['article']
    roman_n = roman(index + 1)
    if index == 0:
        head = (f'<div class="chapopen">\n<span class="chapno">Appendix A · part 1 of {total}</span>\n'
                '<h1>The Master Article Concordance:<br>every article, and where this book reads it</h1>\n'
                '<p class="dek">Five hundred and six articles of the Constitution as on 1 May 2024, '
                'arranged in the order the Constitution arranges them. Each row gives the number, '
                'the marginal heading, the Part, whether the article is in force, amended or '
                'omitted, what it provides in its own words, and the chapter that reads it.</p>\n'
                '<div class="settles"><b>What this appendix is for.</b> A question names an '
                'article; a candidate has ninety seconds and needs the article, the Part and the '
                'chapter that argues about it. The concordance answers in one line, and it '
                'prints the omitted articles too, because an article repealed in 1956 is still '
                'the trap in a 2024 paper.</div>\n</div>')
    else:
        head = (f'<div class="chapopen">\n<span class="chapno">Appendix A · part {index + 1} of '
                f'{total}</span>\n<h1>Concordance {roman_n}:<br>Article {first} to Article '
                f'{last}</h1>\n<p class="dek">{len(rows)} articles from Article {first} to '
                f'Article {last}, with the Part each one sits in and the chapter that reads '
                'it.</p>\n</div>')
    plate = parts_plate(rows, parts, index)
    cards = ''
    if index == 0:
        cards = ('<div class="box card"><span class="tag">Three tiers</span>'
                 '<p><b>Tier A</b> is an article a chapter of this book reads, and the pointer '
                 'in the row is the chapter and station that reads it.</p>'
                 '<p><b>Tier B</b> is an article in force that no chapter treats; the row '
                 'carries the article&rsquo;s own words up to a hundred and forty of them.</p>'
                 '<p><b>Tier C</b> is an article an amendment omitted, and the row carries the '
                 'note that omitted it.</p></div>')
    body = [head, plate, cards] + [entry(r) for r in rows]
    nxt = ('05.docx', '') if False else None
    prev = ('index.html', 'Contents') if index == 0 else (
        back_name(index - 1) + '.html', f'Concordance {roman(index)}')
    following = (back_name(index + 1) + '.html', f'Concordance {roman(index + 2)}') \
        if index + 1 < total else ('index.html', 'Contents')
    return build_book.page(
        f'Appendix A part {index + 1}: Article {first} to Article {last}',
        '<div class="page"><div class="bookpage"><div class="bookbody">'
        '<div class="runhead"><span>The Constitution and How It Was Made</span>'
        '<span>Appendix A · part ' + str(index + 1) + ' of ' + str(total) + '</span></div>'
        + '\n'.join(body) + '</div></div></div>',
        build_book.nav(prev=prev, nxt=following))


NAMES = ['04a-concordance-i', '04b-concordance-ii', '04c-concordance-iii',
         '04d-concordance-iv', '04e-concordance-v', '04f-concordance-vi',
         '04g-concordance-vii']


def back_name(index):
    return NAMES[index]


def build():
    rows = read_tsv(LEDGER)
    parts = read_tsv(PARTS)
    total = PARTS_ON_PAGE
    step = (len(rows) + total - 1) // total
    pages = []
    for i in range(total):
        chunk = rows[i * step:(i + 1) * step]
        if not chunk:
            break
        pages.append((back_name(i), page_of(chunk, parts, i, total)))
    return pages


def main(argv):
    check = '--check' in argv
    pages = build()
    os.makedirs(OUT, exist_ok=True)
    changed = 0
    for name, html in pages:
        path = os.path.join(OUT, name + '.html')
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        fresh = html
        # a dash is refused before a page is written, not after
        try:
            nodash.enforce(fresh, name + '.html')
        except nodash.DashFound as e:
            print(e)
            return 1
        if check:
            if old != fresh:
                changed += 1
                print(f'STALE {name}.html')
        else:
            open(path, 'w', encoding='utf-8').write(fresh)
    words = sum(len(__import__('re').sub(r'<[^>]+>', ' ', h).split()) for _n, h in pages)
    print(f'APPENDIX A: {len(pages)} page(s), {words} words, '
          f'{"stale" if changed else "up to date"}' if check else
          f'APPENDIX A: {len(pages)} page(s) written to polity/book/back, {words} words')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
