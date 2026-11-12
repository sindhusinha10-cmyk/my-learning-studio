#!/usr/bin/env python3
"""Cut a rail item that runs past twenty words, at a joint inside the item.

Only three joints are used, and each of them leaves two clauses that stand on
their own: a colon, a semicolon, and a comma with at least six words on either
side. A full stop is never touched here, and neither is the middot that
separates the entries of a timeline, because cutting there breaks a date from
the statement it belongs to.

The words are not changed, so the proof is a comparison: the list of letters and
digits in the rail is the same before and after, once the three separators are
discounted.

    python3 tools/cut_rails.py            report
    python3 tools/cut_rails.py --write    apply
"""
import os
import re
import sys

FILES = ['polity/book/src/01a-trading-company.html',
         'polity/book/src/01b-company-rule.html',
         'polity/book/src/01c-crown-and-transfer.html']
RAIL = re.compile(r'<ul class="rail">(.*?)</ul>', re.S)
ITEM = re.compile(r'<li>(.*?)</li>', re.S)
CEILING = 20
MIN = 6


def words(html):
    return len(re.sub(r'<[^>]+>', ' ', html).split())


def tokens(html):
    return re.findall(r"[A-Za-z0-9₹%’'\-]+", re.sub(r'<[^>]+>', ' ', html))


def joints(html):
    """(index, kind) for every joint a cut may use, outside the tags."""
    out, i = [], 0
    while i < len(html):
        if html[i] == '<':
            close = html.find('>', i)
            i = close + 1 if close != -1 else len(html)
            continue
        ch = html[i]
        if ch in ':;' and i + 1 < len(html) and html[i + 1] == ' ':
            out.append((i, ch))
        elif ch == ',' and i + 1 < len(html) and html[i + 1] == ' ':
            out.append((i, ch))
        i += 1
    return out


def cut(item):
    """One item, cut as many times as the ceiling requires."""
    pieces = [item]
    for _ in range(4):
        out = []
        for piece in pieces:
            if words(piece) <= CEILING:
                out.append(piece)
                continue
            best = None
            for index, kind in joints(piece):
                left, right = piece[:index], piece[index + 1:]
                if words(left) < MIN or words(right) < MIN:
                    continue
                cost = abs(words(left) - words(right)) + (0 if kind == ':' else 3)
                if best is None or cost < best[0]:
                    best = (cost, index, kind)
            if not best:
                out.append(piece)
                continue
            _, index, kind = best
            out.append(piece[:index].strip() + (kind if kind != ',' else ','))
            out.append(piece[index + 1:].strip())
        pieces = out
    return pieces


def main(argv):
    write = '--write' in argv
    touched = before_over = after_over = 0
    problems = []
    for path in FILES:
        src = open(path, encoding='utf-8').read()
        out, cursor = [], 0
        for m in RAIL.finditer(src):
            items = ITEM.findall(m.group(1))
            if not items or max(words(i) for i in items) <= CEILING:
                continue
            new_items = []
            for it in items:
                new_items.extend(cut(it))
            if tokens(m.group(1)) != tokens(' '.join(new_items)):
                problems.append(f'{path}: a cut changed words')
                continue
            touched += 1
            before_over += sum(1 for i in items if words(i) > CEILING)
            after_over += sum(1 for i in new_items if words(i) > CEILING)
            out.append(src[cursor:m.start(1)])
            out.append('\n    ' + ''.join('<li>' + it + '</li>\n    ' for it in new_items).rstrip() + '\n  ')
            cursor = m.end(1)
        out.append(src[cursor:])
        if write and touched:
            open(path, 'w', encoding='utf-8').write(''.join(out))
    print(f'{touched} rail(s) cut, {before_over} item(s) over {CEILING} words, '
          f'{after_over} left')
    for bad in problems:
        print('  ' + bad)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
