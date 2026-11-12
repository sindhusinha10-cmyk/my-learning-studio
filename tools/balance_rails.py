#!/usr/bin/env python3
"""Close and reopen an inline tag that a rail item cut in two.

A table cell may hold a bold phrase that runs across the clause break:
`governed <b>by and in the name of Her Majesty</b>`. Splitting the cell at its
clauses therefore leaves `<b>` open at the end of one item and `</b>` at the
start of the next, which is well-formed text and not well-formed markup. This
closes the tag at the end of the item that opened it and reopens it at the start
of the item that needs it, so every item is self-contained and no word moves.

    python3 tools/balance_rails.py            report
    python3 tools/balance_rails.py --write    apply
"""
import os
import re
import sys

FILES = ['polity/book/src/01a-trading-company.html',
         'polity/book/src/01b-company-rule.html',
         'polity/book/src/01c-crown-and-transfer.html']
RAIL = re.compile(r'<ul class="rail">(.*?)</ul>', re.S)
ITEM = re.compile(r'<li>(.*?)</li>', re.S)
TAG = re.compile(r'<(/?)(b|i|em|strong|sup|span|sub)\b([^>]*)>')


def repair(items):
    """Return items with every inline tag closed inside the item that opened it."""
    out, carry = [], []          # carry: (tagname, rest of the open tag)
    for item in items:
        prefix = ''.join(f'<{name}{attrs}>' for name, attrs in carry)
        body = prefix + item
        stack = []
        for m in TAG.finditer(body):
            if m.group(1):
                for i in range(len(stack) - 1, -1, -1):
                    if stack[i][0] == m.group(2):
                        del stack[i:]
                        break
            else:
                stack.append((m.group(2), m.group(3)))
        # close what is still open, and carry it to the next item
        closing = ''.join(f'</{name}>' for name, _ in reversed(stack))
        carry = stack
        out.append(body + closing)
    return out


def main(argv):
    write = '--write' in argv
    fixed = 0
    problems = []
    for path in FILES:
        src = open(path, encoding='utf-8').read()
        out, cursor, touched = [], 0, 0
        for m in RAIL.finditer(src):
            items = ITEM.findall(m.group(1))
            if not items:
                continue
            if all(it.count('<b>') == it.count('</b>') and it.count('<sup') == it.count('</sup>')
                   for it in items):
                continue
            new_items = repair(items)
            body = '\n    ' + ''.join('<li>' + it + '</li>\n    ' for it in new_items).rstrip() + '\n  '
            out.append(src[cursor:m.start(1)])
            out.append(body)
            cursor = m.end(1)
            touched += 1
            for it in new_items:
                if it.count('<b>') != it.count('</b>'):
                    problems.append(f'{path}: still unbalanced {it[:60]}')
        out.append(src[cursor:])
        if write and touched:
            open(path, 'w', encoding='utf-8').write(''.join(out))
        fixed += touched
    print(f'{fixed} rail(s) with a tag crossing an item'
          f'{" balanced" if write else " to balance"}')
    for bad in problems[:8]:
        print('  ' + bad)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
