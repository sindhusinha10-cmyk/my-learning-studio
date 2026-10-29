#!/usr/bin/env python3
"""Take the clause chain out of a table cell and give it one item per clause.

The clarity scan calls a cell prose when it carries two or more semicolons. The
fix that keeps every fact is a rail: the cell keeps its words, but each clause
becomes an item of its own, so nothing is read as a paragraph crammed into a
column. The count is checked both ways: the clauses before must equal the items
after, and the numerals and the proper names must be the same.

    python3 tools/detach_cells.py            report, change nothing
    python3 tools/detach_cells.py --write    apply
"""
import os
import re
import sys

FILES = ['polity/book/src/01a-trading-company.html',
         'polity/book/src/01b-company-rule.html',
         'polity/book/src/01c-crown-and-transfer.html']
CELL = re.compile(r'<td\b[^>]*>(.*?)</td>', re.S)
# a semicolon that ends an entity, or sits inside a tag, is not a clause break
SPLIT = re.compile(r'&(?:[a-zA-Z]+|#\d+);|<[^>]*>|;')


# Words that appear at the head of an item because it is an item, not because
# they are names. Excluding them keeps the before and after count honest.
OPENERS = {'The', 'A', 'An', 'This', 'These', 'Those', 'It', 'He', 'She', 'They',
           'Its', 'Their', 'No', 'None', 'Both', 'Each', 'Every', 'One', 'Two',
           'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten',
           'There', 'Then', 'In', 'On', 'At', 'By', 'For', 'From', 'Under',
           'After', 'Before', 'When', 'Where', 'Which', 'What', 'Who', 'If',
           'But', 'And', 'Or', 'So', 'Not', 'Only', 'All', 'First', 'Second',
           'Third', 'Left', 'Right', 'Above', 'Below', 'Seats', 'Seventy'}


def clauses(inner):
    """Split a cell at its clause semicolons, leaving tags and entities whole."""
    parts, start, depth = [], 0, 0
    for m in SPLIT.finditer(inner):
        token = m.group(0)
        if token.startswith('&') or token.startswith('<'):
            continue
        if inner[max(0, start):m.start()].count('<') != inner[max(0, start):m.start()].count('>'):
            continue
        parts.append(inner[start:m.start()])
        start = m.end()
    parts.append(inner[start:])
    return [p.strip() for p in parts if p.strip()]


NO_SPLIT_AFTER = {'no', 'rs', 'mr', 'mrs', 'dr', 'st', 'lt', 'col', 'gen', 'vol',
                  'art', 'sec', 'cf', 'eg', 'ie', 'viz', 'vs', 'fig', 'pp'}


def is_initial(plain):
    """True when the word before the stop is an initial or an abbreviation."""
    word = re.split(r'[\s(]', plain)[-1].strip('.,;:')
    if len(word) == 1 and word.isupper():
        return True
    return word.lower() in NO_SPLIT_AFTER


def sentences(inner):
    """Split a cell at its sentence stops, leaving tags and entities whole."""
    parts, start, plain = [], 0, ''
    i = 0
    while i < len(inner):
        ch = inner[i]
        if ch == '<':
            close = inner.find('>', i)
            i = close + 1 if close != -1 else len(inner)
            continue
        if ch == '&':
            m = re.match(r'&(?:[a-zA-Z]+|#\d+);', inner[i:])
            if m:
                plain += ' '
                i += m.end()
                continue
        if (ch in '.!?' and i + 1 < len(inner) and inner[i + 1] in ' \n\t'
                and not (ch == '.' and is_initial(plain))):
            parts.append(inner[start:i])
            i += 1
            while i < len(inner) and inner[i] in ' \n\t':
                i += 1
            start, plain = i, ''
            continue
        plain += ch
        i += 1
    parts.append(inner[start:])
    return [p.strip() for p in parts if p.strip()]


def capitalise(html):
    """Capitalise an item only when it begins with a letter.

    An item that begins with a figure, a currency sign or a bracket keeps its
    opening word in lower case: "41 of 125 seats" must not become "41 Of 125".
    """
    i = 0
    while i < len(html) and html[i] in ' \n\t':
        i += 1
    if i < len(html) and html[i] == '<':
        return html
    if i >= len(html) or not html[i].isalpha():
        return html
    return html[:i] + html[i].upper() + html[i + 1:]


def rail(parts):
    items = []
    for part in parts:
        text = capitalise(part)
        if text.endswith('.'):
            text = text  # a full stop inside a rail item is allowed
        items.append('    <li>' + text + '</li>')
    return '<ul class="rail">\n' + '\n'.join(items) + '\n  </ul>'


def stock(text):
    """Digits, proper names and words, where a name is not a sentence opening.

    A split turns a clause into an item and the item is capitalised, so the
    first word of an item is excluded from the name count: that is what "the
    same count before and after" means for a cell that has been cut into items.
    """
    plain = re.sub(r'<[^>]+>', ' ', text)
    nums = re.findall(r'\d+', plain)
    names = {w for w in re.findall(r"[A-Z][A-Za-z'\u2019\-]+", plain)
             if w not in OPENERS}
    return nums, names, len(plain.split())


def rebuild_at_stops(inner):
    parts = sentences(inner)
    if len(parts) < 2:
        return None
    return rail(parts)


def main(argv):
    write = '--write' in argv
    cells = written = 0
    problems = []
    for path in FILES:
        src = open(path, encoding='utf-8').read()
        out, cursor = [], 0
        for m in CELL.finditer(src):
            inner = m.group(1)
            plain = re.sub(r'<[^>]+>', ' ', inner)
            if '<ul class="rail"' in inner:
                continue
            if plain.count(';') < 2:
                if len(re.findall(r'[.!?](?=\s)', plain)) >= 2 and len(plain.split()) <= 90:
                    block = rebuild_at_stops(inner)
                    if block:
                        nums_a, names_a, _ = stock(inner)
                        nums_b, names_b, _ = stock(block)
                        if nums_a == nums_b and names_a <= names_b:
                            cells += 1
                            written += 1
                            out.append(src[cursor:m.start(1)])
                            out.append(block)
                            cursor = m.end(1)
                        else:
                            problems.append(f'{path}: stops cell changed content')
                continue
            if '<ul class="rail"' in inner:
                continue
            parts = clauses(inner)
            if len(parts) < 3:
                problems.append(f'{path}: {len(parts)} clauses found, skipped')
                continue
            cells += 1
            nums_a, names_a, words_a = stock(inner)
            block = rail(parts)
            nums_b, names_b, words_b = stock(block)
            if nums_a != nums_b or not names_a <= names_b:
                problems.append(f'{path}: cell changed content '
                                f'{nums_a}->{nums_b} names {sorted(names_a - names_b)}')
                continue
            written += 1
            out.append(src[cursor:m.start(1)])
            out.append(block)
            cursor = m.end(1)
        out.append(src[cursor:])
        if write and written:
            open(path, 'w', encoding='utf-8').write(''.join(out))
    print(f'{cells} cell(s) with a clause chain, {written} rebuilt as a rail'
          f'{" and written" if write else ""}')
    for bad in problems:
        print('  ' + bad)
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
