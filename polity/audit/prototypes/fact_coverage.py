#!/usr/bin/env python3
"""fact_coverage.py, the mechanical half of the no fact lost rule.

Takes a chapter station and a converted page and reports every number that is
in the station's prose or tables and not in the page. A number is a fact for
this purpose: a seat count, a year, a death toll, a clause number. Names are
not checked here, because a name check cannot tell a noun from a sentence, and
a tool that reports noise gets ignored.

    python3 fact_coverage.py <chapter.html> <station-id> <page.svg>

Exit code 0 when nothing is missing, 1 when numbers are missing, so it can gate
a turn. Numerals that are figure references ("Fig 44") are excluded, because a
figure number is a cross reference and not a fact.

Run it against the tree BEFORE the station was converted, never against the
converted tree. Once the prose is deleted the station is a stub, and comparing a
stub to its own page passes every time. This loophole was found on 27 October
2026, the first time a real page was audited: the converted station showed 22
numbers against the page's 67 and reported a clean pass, while the station it
replaced had 56. The command is
    fact_coverage.py <baseline-tree>/polity/<chapter>.html <station> <page.svg>
"""
import re
import sys
import html

NUM = re.compile(r'(?<![\w.])\d{1,4}(?![\w.])')
FIGREF = re.compile(r'(?:Fig|Figure|fig)\.?\s*$')


def plain(fragment: str, drop_svg: bool = True) -> str:
    if drop_svg:
        fragment = re.sub(r'<svg.*?</svg>', ' ', fragment, flags=re.S)
    fragment = re.sub(r'<[^>]+>', ' ', fragment)
    return re.sub(r'\s+', ' ', html.unescape(fragment))


def numbers(text: str) -> dict:
    """number -> first context, with figure references dropped."""
    out = {}
    for m in NUM.finditer(text):
        if FIGREF.search(text[max(0, m.start() - 12):m.start()]):
            continue
        out.setdefault(m.group(0), text[max(0, m.start() - 70):m.start() + 45].strip())
    return out


def station(chapter_path: str, station_id: str) -> str:
    raw = open(chapter_path, encoding='utf-8').read()
    parts = re.split(r'(?=<h2 id="p\d-s\d+")', raw)
    for p in parts:
        if p.startswith(f'<h2 id="{station_id}"'):
            return plain(p)
    raise SystemExit(f'station {station_id} not found in {chapter_path}')


def page(page_path: str) -> str:
    return plain(open(page_path, encoding='utf-8').read(), drop_svg=False)


def main(argv) -> int:
    if len(argv) != 4:
        raise SystemExit(__doc__)
    chapter, sid, pagefile = argv[1:]
    st_nums = numbers(station(chapter, sid))
    pg_text = page(pagefile)
    pg_nums = set(NUM.findall(pg_text))
    missing = sorted((n for n in st_nums if n not in pg_nums),
                     key=lambda n: (len(n), n))
    print(f'station {sid}: {len(st_nums)} distinct numbers in prose and tables')
    print(f'page {pagefile}: {len(pg_nums)} distinct numbers')
    if not missing:
        print('0 missing. every number in the station is on the page.')
        return 0
    print(f'{len(missing)} numbers in the station and not on the page:')
    for n in missing:
        print(f'  {n:>5}  ...{st_nums[n]}...')
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
