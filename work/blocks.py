#!/usr/bin/env python3
"""List and rewrite the prose blocks of a polity source page.

A prose block is the inner text of h1 to h5, p, li, figcaption, summary or
table cell. Markup inside the block (b, i, a, span) is kept as part of the text
that is handed back, so a replacement may contain the same markup.

    python3 work/blocks.py polity/src/20-inter-state-relations.html
    python3 work/blocks.py --apply polity/src/20-inter-state-relations.html rw.json
    python3 work/blocks.py --apply --check polity/src/20.html rw.json

The JSON file maps a block number, as printed by the listing, to the new inner
text. Blocks are replaced from the end of the file backwards, so the offsets of
earlier blocks remain valid while the file is being edited.
"""
import json
import re
import sys

BLOCK = re.compile(r'<(h[1-5]|p|li|figcaption|summary|td|th)\b[^>]*>(.*?)</\1>', re.S)
SVG = re.compile(r'<svg\b.*?</svg>', re.S)


def scan(src):
    keep = []
    out, last = [], 0
    for m in SVG.finditer(src):
        out.append(src[last:m.start()])
        keep.append(' ' * (m.end() - m.start()))
        out.append(keep[-1])
        last = m.end()
    out.append(src[last:])
    return ''.join(out)


def main(argv):
    apply = '--apply' in argv
    args = [a for a in argv[1:] if not a.startswith('--')]
    path = args[0]
    src = open(path, encoding='utf-8').read()
    masked = scan(src)
    blocks = list(BLOCK.finditer(masked))
    if not apply:
        for i, m in enumerate(blocks):
            text = re.sub(r'\s+', ' ', m.group(2)).strip()
            print(f'{i:3} {m.group(1):10} {text}')
        print(f'\n{len(blocks)} blocks', file=sys.stderr)
        return 0
    edits = json.load(open(args[1], encoding='utf-8'))
    bad = [k for k in edits if not k.isdigit() or int(k) >= len(blocks)]
    if bad:
        sys.exit(f'bad block number(s): {bad}')
    for k in sorted(edits, key=lambda x: -int(x)):
        m = blocks[int(k)]
        tag = m.group(1)
        new = f'<{tag}{m.group(0)[len(tag) + 1:m.group(0).index(">")]}>{edits[k]}</{tag}>'
        src = src[:m.start()] + new + src[m.end():]
    open(path, 'w', encoding='utf-8').write(src)
    print(f'rewrote {len(edits)} block(s) of {path}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
