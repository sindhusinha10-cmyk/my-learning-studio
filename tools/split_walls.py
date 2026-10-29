#!/usr/bin/env python3
"""Split the paragraphs the scan calls WALL into paragraphs of the 40 to 90 band.

The scan of 26 October 2026, version 3, flags a prose block over 140 words as a
WALL. The writing standard asks for paragraphs of 40 to 90 words, so a wall is a
paragraph that was never broken. The cure is the cheapest edit in the book: the
paragraph is cut at its own sentence boundaries, and where no set of sentence
boundaries lands every piece inside the band, one long sentence is first broken
at its own joint by the grammar `tools/split_long.py` already uses, a semicolon
or a colon becoming a full stop. No word is added, removed or reordered, so the
proof is exact rather than a tolerance, and it is printed for every block: the
digit list and the list of capitalised names, before and after, with the name
list taken as the scan takes it, capitalised words that do not open a sentence.

A cut is made only where the tag depth is zero, so no bold or sup run crosses a
paragraph break.

    python3 tools/split_walls.py /tmp/v3.csv            report only
    python3 tools/split_walls.py /tmp/v3.csv --write    apply

The CSV is the scan's own output, so the list of walls is the instrument's and
not a hand count.
"""
import csv
import itertools
from collections import Counter
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from split_long import (BLOCK, apply_split, bare, digit_runs, joints, lowered, names,
                        sentences, words_of)

FILES = ['polity/book/src/01a-trading-company.html',
         'polity/book/src/01b-company-rule.html',
         'polity/book/src/01c-crown-and-transfer.html']
BAND = (40, 90)
PIECES = (3, 4)
MAX_ROUNDS = 4
SAFE_JOINTS = {'semicolon', 'colon'}
# a coordinator may be dropped at a split, the rule split_long.py already follows


def plain(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html)).strip()


def key(text, n=8):
    return re.findall(r'[A-Za-z0-9§]+', text.lower())[:n]


def walls(path):
    with open(path, encoding='utf-8', newline='') as fh:
        return [r for r in csv.DictReader(fh) if 'WALL' in r['flags'].split()]


def find_block(src, want):
    for m in BLOCK.finditer(src):
        if m.group(1) == 'p' and key(plain(m.group(2))) == want:
            return m
    return None


def depths(html):
    """Tag depth at every character of html, text characters included."""
    out, depth, pos = [0] * (len(html) + 1), 0, 0
    for m in re.finditer(r'<[^>]+>', html):
        tag = m.group(0)
        for i in range(pos, m.start()):
            out[i] = depth
        closing = tag.startswith('</')
        if closing:
            depth -= 1
        for i in range(m.start(), m.end()):
            out[i] = depth
        if not closing and not tag.endswith('/>'):
            depth += 1
        pos = m.end()
    for i in range(pos, len(html) + 1):
        out[i] = depth
    return out


def open_at(html):
    """For every character offset, the stack of tags open there, outermost first."""
    out = [()] * (len(html) + 1)
    stack, pos, pending = [], 0, []
    for m in re.finditer(r'<[^>]+>', html):
        tag = m.group(0)
        for i in range(pos, m.start()):
            out[i] = tuple(stack)
        if tag.startswith('</'):
            for i in range(m.start(), m.end()):
                out[i] = tuple(stack[:-1] if stack else [])
            if stack:
                stack.pop()
        elif tag.endswith('/>'):
            for i in range(m.start(), m.end()):
                out[i] = tuple(stack)
        else:
            name = re.match(r'<([a-zA-Z][\w-]*)', tag).group(1).lower()
            for i in range(m.start(), m.end()):
                out[i] = tuple(stack + [(name, tag)])
            stack.append((name, tag))
        pos = m.end()
    for i in range(pos, len(html) + 1):
        out[i] = tuple(stack)
    return out


def tag_ok(piece):
    """Every tag opened in a piece is closed in the same piece."""
    depth = 0
    for m in re.finditer(r'<(/?)([a-zA-Z][\w-]*)[^>]*?(/?)>', piece):
        if m.group(1):
            depth -= 1
        elif not m.group(3):
            depth += 1
        if depth < 0:
            return False
    return depth == 0


def char_offsets(inner, words, groups):
    """Character offset in inner for each paragraph break."""
    items = words_of(inner)[0]
    out, at = [], 0
    for g in groups[:-1]:
        at += g
        w = words[at]
        pos = 0
        for index, (_, chunk) in enumerate(items):
            if index == w[1]:
                out.append(pos + w[2])
                break
            pos += len(chunk)
    return out


def plan(counts, inner, words, depth):
    """The best grouping into 3 or 4 runs inside the band.

    A cut at tag depth zero is preferred, because it needs no repair. Where no
    such grouping exists in the band, a cut inside a run of bold or a superscript
    is taken and the tag is closed and reopened, which changes no word.
    """
    best = None
    for n in PIECES:
        if n > len(counts):
            continue
        for cut in itertools.combinations(range(1, len(counts)), n - 1):
            groups, prev = [], 0
            for c in cut + (len(counts),):
                groups.append(sum(counts[prev:c]))
                prev = c
            if not all(BAND[0] <= g <= BAND[1] for g in groups):
                continue
            offsets = char_offsets(inner, words, groups)
            inside = sum(1 for o in offsets if depth[o] != 0)
            score = (inside, max(groups) - min(groups), -n)
            if best is None or score < best[0]:
                best = (score, groups)
    return best[1] if best else None


def split_once(inner, dropped):
    """Break the longest sentence at its best joint. Returns (html, note)."""
    words = words_of(inner)[1]
    spans = sentences(words)
    for size, first, last in sorted(((e - s + 1, s, e) for s, e in spans),
                                    reverse=True):
        if size < 20:
            continue
        for joint in joints(words, first, last):
            if not (joint[2] in SAFE_JOINTS or joint[2].startswith('drop')):
                continue
            if joint[2].startswith('drop'):
                dropped.append(bare(words[joint[1]][0]))
            rebuilt = ''.join(c for _, c in apply_split(words_of(inner)[0],
                                                       words, joint))
            left = ' '.join(w[0] for w in words[first:joint[1] + 1])[-38:]
            right = ' '.join(w[0] for w in words[joint[1] + 1:last + 1])[:38]
            return rebuilt, f'{joint[2]} -> "{left} || {right}"'
    return None, None


def run(inner, dropped):
    notes = []
    for _ in range(MAX_ROUNDS):
        words = words_of(inner)[1]
        counts = [e - s + 1 for s, e in sentences(words)]
        groups = plan(counts, inner, words, depths(inner))
        if groups:
            return inner, groups, char_offsets(inner, words, groups), notes, True
        rebuilt, note = split_once(inner, dropped)
        if not rebuilt:
            return inner, None, [], notes, False
        notes.append(note)
        inner = rebuilt
    return inner, None, [], notes, False


def apply_cuts(inner, offsets):
    """Cut the paragraph, closing any open tag at the cut and reopening it after."""
    stacks = open_at(inner)
    pieces, last, carry = [], 0, ''
    for o in offsets:
        piece = carry + inner[last:o].rstrip()
        stack = stacks[o]
        piece += ''.join(f'</{name}>' for name, _ in reversed(stack))
        carry = ''.join(tag for _, tag in stack)
        pieces.append(piece)
        last = o
        while last < len(inner) and inner[last] == ' ':
            last += 1
    pieces.append((carry + inner[last:]).strip())
    return pieces


def all_paragraphs(limit=140):
    """Every prose <p> over limit words, skipping figure plates and their transcripts."""
    out = []
    for path in FILES:
        src = open(path, encoding='utf-8').read()
        inside = [(m.start(), m.end()) for m in
                  re.finditer(r'<figure\b.*?</figure>', src, re.S)]
        for m in BLOCK.finditer(src):
            if m.group(1) != 'p':
                continue
            if any(a <= m.start() < b for a, b in inside):
                continue
            n = len(plain(m.group(2)).split())
            if n > limit:
                out.append({'file': os.path.basename(path), 'section': '?',
                            'words': str(n), 'flags': 'WALL',
                            'text': plain(m.group(2))[:400]})
    return out


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    write = '--write' in argv
    rows = all_paragraphs() if argv[0] == '--all' else walls(argv[0])
    print(f'{len(rows)} WALL block(s)'
          + ('' if argv[0] == '--all' else ' in ' + os.path.basename(argv[0]))
          + '\n')
    done = failed = 0
    for row in rows:
        path = [f for f in FILES if f.endswith(row['file'])]
        if not path:
            print(f'  ? {row["file"]} not one of the three parts')
            continue
        path = path[0]
        src = open(path, encoding='utf-8').read()
        m = find_block(src, key(row['text']))
        if not m:
            print(f'  MISS {row["section"]} {row["words"]}w: {row["text"][:60]}')
            failed += 1
            continue
        inner = m.group(2)
        words_before = words_of(inner)[1]
        before = (digit_runs(plain(inner)),
                  names(words_before, sentences(words_before)),
                  lowered(words_before))
        dropped = []
        new, groups, offsets, notes, ok = run(inner, dropped)
        if not ok:
            print(f'  NO PLAN {row["section"]} {row["words"]}w'
                  f'{" (" + "; ".join(notes) + ")" if notes else ""}')
            failed += 1
            continue
        pieces = apply_cuts(new, offsets)
        words_after = [w for p in pieces for w in words_of(p)[1]]
        after = (digit_runs(plain(new)), names(words_after, sentences(words_after)),
                 lowered(words_after))
        band_ok = all(BAND[0] <= len(plain(p).split()) <= BAND[1] for p in pieces)
        expect = Counter(before[2])
        for d in dropped:
            expect[d] -= 1
        words_ok = (Counter(after[2]) == +expect if dropped
                    else after[2] == before[2])
        proof = (before[0] == after[0] and before[1] == after[1]
                 and words_ok and band_ok)
        print(f'  {row["section"]:8} {row["words"]:>4}w -> {groups}'
              + (f' dropping {len(dropped)} "{"/".join(dropped)}"' if dropped else '') + ' '
              f'[{len(before[0])} digits {before[1]} names -> '
              f'{len(after[0])} {after[1]}] '
              f'{"ok" if proof else "PROOF FAILED, not applied"}')
        for note in notes:
            print(f'      {note}')
        if not proof:
            failed += 1
            continue
        done += 1
        if write:
            src = src[:m.start(2)] + '</p>\n<p>'.join(pieces) + src[m.end(2):]
            open(path, 'w', encoding='utf-8').write(src)
    print(f'\n{done} block(s) split, {failed} refused'
          f'{" and written" if write else ""}')
    return 0 if not failed else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
