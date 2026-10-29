#!/usr/bin/env python3
"""Break a table cell that chains clauses into one row per clause.

The scan of 26 October 2026, version 3, calls a cell a CELLPROSE when it holds
two or more semicolons, two or more sentence stops, or more than ninety words.
After the rail rebuild most of what is left is a cell holding a list: the words
are short and the reading is easy, and the cell is still a chain, because a list
inside one cell is a list the eye cannot count. The cure is the same as
everywhere else in this chapter: one clause, one line. The cell becomes as many
rows as it has clauses, the label is printed on the first row and the remaining
rows carry an empty label, and not one word moves.

    python3 tools/split_cells.py           report only
    python3 tools/split_cells.py --write   apply

Proof, printed for every cell: the words of the row are the same multiset
before and after, and no cell in the rebuilt row holds two sentence stops.
"""
import os
import re
import sys
from collections import Counter

FILES = {'01a': 'polity/book/src/01a-trading-company.html',
         '01b': 'polity/book/src/01b-company-rule.html',
         '01c': 'polity/book/src/01c-crown-and-transfer.html'}

# file key, the words that open the cell, and how its items are marked
CELLS = [
    ('01b', 'The Company may raise its dividend to ten per cent', 'rail'),
    ('01c', 'the raid, the siege and the first firing at Tirurangadi', 'br'),
    ('01c', 'the crop fails', 'rail'),
    ('01c', 'Khilafat Day, observed with fasts', 'rail'),
    ('01c', 'the enhancement notified at about twenty two per cent', 'br'),
    ('01c', 'the picket, the beating and the burning of the thana', 'br'),
    ('01c', 'he reaches Motihari and begins recording statements', 'rail'),
    ('01c', 'Tinkathia bound every tenant to plant three kathas', 'rail'),
    ('01c', 'Seats reserved for the Depressed Classes', 'rail'),
    ('01c', 'The office is abolished and its functions transferred', 'rail'),
    ('01b', 'Title becomes Governor-General of India', 'rail'),
    ('01c', 'The enhancement fell from about twenty two per cent', 'rail'),
    ('01c', 'The Act carried no bill of rights', 'rail'),
    ('01c', 'reports of the Excluded and Partially Excluded Areas', 'br'),
    ('01c', 'The executive had five members in 1861', 'rail'),
]

ROW = re.compile(r'<tr\b[^>]*>.*?</tr>', re.S)
CELL = re.compile(r'<(t[dh])\b([^>]*)>(.*?)</\1>', re.S)
LI = re.compile(r'<li\b[^>]*>(.*?)</li>', re.S)


def plain(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html)).strip()


def key(text):
    return re.findall(r'[A-Za-z0-9§]+', plain(text).lower())


def stops(text):
    return len(re.findall(r'[.!?](?=\s|$)', plain(text)))


def visible(src):
    """Plain text of src with a map from plain offset to src offset."""
    out, idx, pos = [], [], 0
    for m in re.finditer(r'<[^>]+>', src):
        for i in range(pos, m.start()):
            out.append(src[i])
            idx.append(i)
        pos = m.end()
    for i in range(pos, len(src)):
        out.append(src[i])
        idx.append(i)
    return ''.join(out), idx


def find_row(src, words):
    vis, idx = visible(src)
    flat = re.sub(r'\s+', ' ', vis)
    pat = re.compile(r'[^A-Za-z0-9§]+'.join(re.escape(w) for w in key(words)[:6]))
    m = pat.search(flat.lower())
    if not m:
        return None
    # map the plain offset back to the source
    count, at = 0, None
    j = 0
    for i, ch in enumerate(vis):
        if ch.isspace():
            if i and vis[i - 1].isspace():
                continue
            ch = ' '
        if count == m.start():
            at = idx[i]
            break
        count += 1
    if at is None:
        return None
    row = None
    for r in ROW.finditer(src):
        if r.start() <= at < r.end():
            row = r
            break
    return row


def items_of(cell, mode):
    if mode == 'rail':
        m = re.search(r'<ul class="rail">(.*?)</ul>', cell, re.S)
        if m:
            return [x.strip() for x in LI.findall(m.group(1))]
        return [x.strip() for x in LI.findall(cell)] or [plain(cell)]
    parts = re.split(r'<br\s*/?>', cell, flags=re.I)
    return [p.strip() for p in parts if plain(p)]


SPLIT = re.compile(r'(?<=[.!?])((?:</(?:b|i|em|strong|sup)>)*)\s+')


def split_items(items):
    """An item that itself holds two stops becomes two items."""
    out = []
    for item in items:
        if stops(item) < 2:
            out.append(item)
            continue
        pieces, last = [], 0
        for m in SPLIT.finditer(item):
            cut = m.start(1)
            pieces.append(item[last:cut])
            last = m.end()
        pieces.append(item[last:])
        pieces = [p.strip() for p in pieces if plain(p)]
        out.extend(pieces if len(pieces) > 1 else [item])
    return balance(out)


TAGLESS = {'br', 'img', 'hr'}


def balance(items):
    """Close any tag left open at the end of an item, and reopen it on the next.

    An item may end inside a bold run or a superscript, because the split is made
    at a sentence stop. A cell cannot, so the tag is closed and reopened, which
    changes no word and keeps the two halves looking as one run.
    """
    out, carry = [], ''
    for item in items:
        body = carry + item
        stack = []
        for m in re.finditer(r'<(/?)([a-zA-Z][\w-]*)[^>]*?(/?)>', body):
            name, closing, selfclose = m.group(2).lower(), m.group(1), m.group(3)
            if name in TAGLESS or selfclose:
                continue
            if closing:
                if stack:
                    stack.pop()
            else:
                stack.append((name, m.group(0)))
        if stack:
            body += ''.join(f'</{name}>' for name, _ in reversed(stack))
            carry = ''.join(tag for _, tag in stack)
        else:
            carry = ''
        out.append(body)
    return out


def rebuild(row_html):
    cells = list(CELL.finditer(row_html))
    return cells


def do_cell(src, words, mode, write):
    row = find_row(src, words)
    if row is None:
        return None, 'row not found'
    row_html = row.group(0)
    cells = list(CELL.finditer(row_html))
    target = None
    for i, c in enumerate(cells):
        if key(words)[0] in key(c.group(3)):
            if all(w in key(c.group(3)) for w in key(words)[:6]):
                target = i
                break
    if target is None:
        return None, 'cell not found in the row'
    inner = cells[target].group(3)
    items = split_items(items_of(inner, mode))
    if len(items) < 2:
        return None, 'only one item'
    tag, attrs = cells[target].group(1), cells[target].group(2)
    head = ''.join(row_html[cells[0].start():cells[target].start()].split('<')[0:0])
    prefix = ''.join(c.group(0) for c in cells[:target])
    suffix = ''.join(c.group(0) for c in cells[target + 1:])
    empty_prefix = ''.join(f'<{c.group(1)}{c.group(2)}></{c.group(1)}>'
                           for c in cells[:target])
    empty_suffix = ''.join(f'<{c.group(1)}{c.group(2)}></{c.group(1)}>'
                           for c in cells[target + 1:])
    rows = [f'<tr>{prefix}<{tag}{attrs}>{items[0]}</{tag}>{suffix}</tr>']
    for item in items[1:]:
        rows.append(f'<tr>{empty_prefix}<{tag}{attrs}>{item}</{tag}>'
                    f'{empty_suffix}</tr>')
    new_html = '\n'.join(rows)
    before, after = Counter(key(row_html)), Counter(key(new_html))
    worst = max((stops(c.group(3)) for c in CELL.finditer(new_html)), default=0)
    ok = before == after and worst <= 1
    return (row.start(), row.end(), new_html, len(items), worst, ok), None


def main(argv):
    write = '--write' in argv
    done = failed = 0
    for file_key, words, mode in CELLS:
        path = FILES[file_key]
        src = open(path, encoding='utf-8').read()
        result, why = do_cell(src, words, mode, write)
        if result is None:
            print(f'  MISS {file_key} {words[:44]}: {why}')
            failed += 1
            continue
        start, end, new_html, n, worst, ok = result
        if not ok:
            print(f'  PROOF FAILED {file_key} {words[:44]}: {n} rows, worst {worst} stops')
            failed += 1
            continue
        print(f'  {file_key} {n} row(s), worst {worst} stop(s) in a cell: {words[:56]}')
        done += 1
        if write:
            src = src[:start] + new_html + src[end:]
            open(path, 'w', encoding='utf-8').write(src)
    print(f'\n{done} cell(s) split, {failed} refused'
          f'{" and written" if write else ""}')
    return 0 if not failed else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
