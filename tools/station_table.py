#!/usr/bin/env python3
"""Put a table into a station, at the end of the station and outside every div.

SV01 counts a station with no figure, table or image, and 64 stations in the book
have none. Most of them already enumerate something in prose: six articles, five
heads, four models. A table that sets out what the station already says is a
second reading of the page and not a new claim about it.

Where the table goes matters. A station's body often ends inside a
`<div class="tablewrap">` or a `<section>`, and a table dropped at the last `</p>`
lands inside that box, which is how a page stops being well formed. This walks
the body and takes the last position at which the div depth is zero.

    python3 tools/station_table.py --station s25-0 --file rows.tsv \
        polity/book/src/26-elections-rpa.html

The TSV is a header row, then one row per line. `rows.tsv` is reused per
station, so the same command shape works for each one.
"""
import argparse
import re
import sys

H2 = re.compile(r'<h2\b[^>]*>.*?</h2>', re.S)
DIVS = re.compile(r'<(/?)div\b[^>]*>')


def depth_zero_positions(body):
    """Positions at the end of a block-level close tag where div depth is zero."""
    out = []
    depth = 0
    for m in DIVS.finditer(body):
        depth += -1 if m.group(1) else 1
    # walk all block closes, tracking div depth properly
    tags = re.compile(r'</?(?:div|table|figure|section|p|ul|ol|blockquote)\b[^>]*>|</div>', re.I)
    depth = 0
    for m in tags.finditer(body):
        t = m.group(0).lower()
        if t.startswith('<div'):
            depth += 1
        elif t.startswith('</div'):
            depth = max(0, depth - 1)
            if depth == 0:
                out.append(m.end())
        elif t.startswith('</') and depth == 0:
            out.append(m.end())
    return out


def build_table(caption, header, rows, cls='tbl'):
    out = ['<div class="tablewrap"><table class="%s">' % cls,
           '<caption>%s</caption>' % caption,
           '<thead><tr>' + ''.join('<th>%s</th>' % c for c in header) + '</tr></thead>',
           '<tbody>']
    for r in rows:
        out.append('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>')
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('page')
    ap.add_argument('--station', required=True)
    ap.add_argument('--file', required=True)
    ap.add_argument('--cls', default='tbl')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)

    lines = [l.rstrip('\n') for l in open(a.file, encoding='utf-8') if l.strip()]
    caption, header, rows = lines[0], lines[1].split('\t'), [l.split('\t') for l in lines[2:]]

    s = open(a.page, encoding='utf-8').read()
    heads = list(H2.finditer(s))
    hit = None
    for i, m in enumerate(heads):
        if 'id="%s"' % a.station in m.group(0):
            hit = (m, heads[i + 1].start() if i + 1 < len(heads) else len(s))
            break
    if not hit:
        print('no station %s in %s' % (a.station, a.page))
        return 2
    m, end = hit
    body = s[m.end():end]
    pos = depth_zero_positions(body)
    if not pos:
        print('no safe insertion point in %s' % a.station)
        return 2
    cut = m.end() + pos[-1]
    table = build_table(caption, header, rows, a.cls)
    new = s[:cut] + '\n\n' + table + '\n' + s[cut:]
    if not a.dry_run:
        open(a.page, 'w', encoding='utf-8').write(new)
    print('%s %s: %d row(s) at offset %d' % (a.station, a.page.split('/')[-1], len(rows), cut))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
