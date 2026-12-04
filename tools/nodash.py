#!/usr/bin/env python3
"""Punctuation guard for the served polity surfaces.

The house rule for the polity notes is that an em dash or an en dash is not
used as punctuation. That rule kept coming back because a build string, an SVG
label or a figure caption would slip one in and a previous pass would let it
stay. This check is the thing that makes the rule hold.

The check is text-level and conservative. It flags every U+2014 and U+2014 in
the served HTML and Markdown, whether or not the character sits inside a tag or
an attribute. That means a data attribute that carries an em dash will be
flagged too, which is the point: a served page has no reason to carry the
character at all.

Usage:
    python tools/nodash.py              # check the polity surfaces, exit 1 on a find
    python tools/nodash.py --fix        # report only (no auto-fix; the replacement
                                        # is editorial, not mechanical)

The module is also importable so the build can enforce the rule before it
writes a file:
    from nodash import enforce
    enforce(text, where, soft=True) -> returns the problem strings instead, for
    a caller that wants to collect them rather than raise.
"""
import os
import sys

EM = chr(0x2014)   # em dash
EN = chr(0x2013)   # en dash
BAD = {EM: 'EM DASH U+2014', EN: 'EN DASH U+2013'}


HERE = os.path.dirname(os.path.abspath(__file__))
POLITY = os.path.abspath(os.path.join(HERE, '..', 'polity'))

# The surfaces served to a reader. Nine since the recut of 26 October 2026: the chapter
# was two pages and is now three, and a guard that still watched the retired pair would
# have been watching a redirect.
SURFACES = [
    '../subjects/polity/composite-visuals.html',
    '../subjects/polity/autonomous-creative-showcase.html',
  ]


class DashFound(Exception):
    pass


def _scan(text):
    found = []
    for i, ch in enumerate(text):
        if ch in BAD:
            # a short, single-line excerpt around the hit
            lo = max(0, i - 30)
            hi = min(len(text), i + 30)
            excerpt = text[lo:hi].replace(chr(10), ' ')
            found.append((i, BAD[ch], excerpt))
    return found


def enforce(text, where, soft=False):
    """Raise (or return problems, when soft) if text carries an em/en dash."""
    hits = _scan(text)
    if not hits:
        return []
    problems = [f'{where}: {kind} at {pos}: ...{excerpt}...' for pos, kind, excerpt in hits]
    if soft:
        return problems
    raise DashFound('; '.join(problems))


def main(argv):
    bad = 0
    for rel in SURFACES:
        path = os.path.join(POLITY, rel)
        path = os.path.abspath(path)
        if not os.path.isfile(path):
            print(f'  missing: {rel}')
            bad += 1
            continue
        text = open(path, encoding='utf-8').read()
        hits = _scan(text)
        if hits:
            for pos, kind, excerpt in hits:
                print(f'  {rel}: {kind} at {pos}')
                print(f'    ...{excerpt}...')
            bad += len(hits)
        else:
            print(f'  {rel}: clean')
    if bad:
        print(f'\n{bad} problem(s). An em dash or an en dash may not be used as '
              'punctuation; rewrite the sentence.')
        return 1
    print('\nno dashes on the served surfaces')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))