#!/usr/bin/env python3
"""Punctuation guard for the served polity surfaces.

The house rule for the polity notes is that an em dash or an en dash is not
used as punctuation. That rule kept coming back because a build string, an SVG
label or a figure title could reintroduce one after the prose had been cleaned.
So the check now lives in the renderers themselves: every page, gallery page and
reader page passes through `enforce()` immediately before it is written, and the
build refuses to write a page that still carries one.

Two modes, deliberately:

    enforce(text, where)            -> raises DashFound, with the offending
                                       snippets quoted, so the author fixes the
                                       sentence rather than the symptom
    enforce(text, where, soft=True) -> returns the problem strings instead, for
                                       --check runs and for the pre-commit hook

There is no silent replacement. A mechanical substitution would change meaning
(for example it turns an appositive into a list), so the only correct repair is
a human one, made once, at the source.

    python3 tools/nodash.py            # scan the seven served surfaces
"""
import os
import re
import sys

BAD = {'\u2014': 'em dash', '\u2013': 'en dash'}
PAT = re.compile('[\u2014\u2013]')

HERE = os.path.dirname(os.path.abspath(__file__))
POLITY = os.path.abspath(os.path.join(HERE, '..', 'polity'))

# The surfaces served to a reader. Nine since the recut of 26 October 2026: the chapter
# was two pages and is now three, and a guard that still watched the retired pair would
# have been watching a redirect.
SURFACES = [
    '01a-trading-company.html', '01b-company-rule.html', '01c-crown-and-transfer.html',
    'figures.html', 'scenes.html',
    'book/01a-trading-company.html', 'book/01b-company-rule.html',
    'book/01c-crown-and-transfer.html', 'book/02-making-of-constitution.html',
    'book/05-union-and-territory.html', 'book/06-citizenship.html',
    'book/07-fundamental-rights.html', 'book/12-union-executive.html',
    'book/13-union-legislature.html', 'book/14-state-executive.html',
    'book/15-state-legislature.html', 'book/16-supreme-court.html',
    'book/17-high-courts.html', 'book/18-emergency-provisions.html',
    'book/19-centre-state-relations.html', 'book/21-local-government.html',
    'book/23-constitutional-bodies.html', 'book/24-non-constitutional-bodies.html',
    'book/26-elections-reforms.html', 'book/28-exam-laboratories.html',
    'book/read.html',
    '../subjects/polity/composite-visuals.html',
    '../subjects/polity/autonomous-creative-showcase.html',
]


class DashFound(Exception):
    pass


def scan(text, where='', window=60):
    """Every dash in `text`, as (where, char-name, quoted context) triples."""
    out = []
    for m in PAT.finditer(text):
        a, b = max(0, m.start() - window), min(len(text), m.end() + 40)
        ctx = re.sub(r'\s+', ' ', text[a:b]).strip()
        out.append((where, BAD[m.group(0)], ctx))
    return out


def enforce(text, where, soft=False, cap=12):
    """Refuse a page that carries a dash. Returns [] when clean."""
    hits = scan(text, where)
    if not hits:
        return []
    lines = [f'{w}: {kind} near "{ctx}"' for w, kind, ctx in hits[:cap]]
    if len(hits) > cap:
        lines.append(f'{where}: and {len(hits) - cap} more')
    if soft:
        return lines
    raise DashFound('punctuation guard: ' + str(len(hits)) + ' dash(es) in '
                    + where + '\n  ' + '\n  '.join(lines))


def main(argv):
    root = POLITY
    bad = 0
    for rel in (argv[1:] or SURFACES):
        path = rel if os.path.isabs(rel) else os.path.join(root, rel)
        if not os.path.exists(path):
            print(f'  missing: {rel}')
            bad += 1
            continue
        text = open(path, encoding='utf-8').read()
        hits = scan(text, rel)
        if hits:
            bad += len(hits)
            print(f'  {rel}: {len(hits)} dash(es)')
            for w, kind, ctx in hits[:6]:
                print(f'      {kind} near "{ctx}"')
        else:
            print(f'  {rel}: clean')
    if bad:
        print(f'\n{bad} problem(s). An em dash or en dash may not be used as '
              'punctuation; rewrite the sentence.')
        return 1
    print('\nno dashes on the served surfaces')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
