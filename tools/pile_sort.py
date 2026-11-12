#!/usr/bin/env python3
"""Sort the chapter 01 figures into the four piles, mechanically.

Before a single figure is redrawn, every figure in the chapter has to be put in a pile,
and the pile has to be decided by a rule rather than by taste. This script reads the
figure tokens from the two chapter sources in reading order, reads each figure's own SVG,
measures it, and writes the sort to `polity/work/01/19-figure-piles.md`.

    A  keep       a drawing that carries a relation: an arrow, an axis, a fork, a ladder
    B  merge      a member of a duplicate cluster, to be absorbed by its neighbour
    C  redraw     a panel of bullet text wearing a rectangle: no arrow, no axis, no map
    D  delete     a figure that carries almost nothing, or repeats one that precedes it

The rules are deliberately crude and checkable. They are meant to be argued with: a figure
that the rule puts in C and the author wants in A is moved by hand, in the table, with a
note. What the rule prevents is 139 figures being redrawn on instinct.

    python3 tools/pile_sort.py            # writes the markdown
    python3 tools/pile_sort.py --print    # prints the counts only
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))

import figures_all as FA      # noqa: E402
import plates                 # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..'))
SOURCES = [('1', os.path.join(ROOT, 'polity', 'book', 'src', '01a-trading-company.html')),
           ('2', os.path.join(ROOT, 'polity', 'book', 'src', '01b-company-rule.html')),
           ('3', os.path.join(ROOT, 'polity', 'book', 'src', '01c-crown-and-transfer.html'))]
OUT = os.path.join(ROOT, 'polity', 'work', '01', '19-figure-piles.md')

# The nine duplicate clusters named in the revision brief. Each is matched on its own
# subject words, never on a bare year: "1600 to 1765" in a title is not the Treaty of
# Allahabad, and a keyword list that says so would merge two figures that share a century.
CLUSTERS = {
    'Allahabad, 1765': lambda t: 'allahabad' in t,
    'Cossijurah, 1779': lambda t: 'cossijurah' in t,
    'Simla, 1906': lambda t: 'simla' in t,
    'Jallianwala, 1919': lambda t: 'jallianwala' in t,
    'Poona Pact, 1932': lambda t: 'poona' in t,
    'Flag Satyagraha, 1923': lambda t: ('flag satyagraha' in t or 'jabalpur flag' in t
                                        or t.startswith('the flag')),
    '1857, the general figure': lambda t: ((t.startswith('1857') or 'revolt' in t
                                            or 'mutiny' in t) and 'region' not in t
                                           and 'shankar' not in t),
    'Which category finished when': lambda t: 'finished' in t,
    'The ladder and the line': lambda t: ('ladder' in t or 'rung' in t),
}

TOKEN = re.compile(r'<!--(FIG|PLATE|SCENE):([\w][\w -]*?)(?:#[\w.]+)?-->')


def stats(svg):
    """What kind of thing is this, measured rather than guessed.

    The label length is the signal that matters. Every diagram in this chapter uses
    arrows and carries more than ten labels, so arrows separate nothing. What separates
    a drawing from prose in a box is how long the average label is: a particular is a
    name, a date or a number, and a 90 character label is a sentence that has been put
    inside a rectangle instead of in the paragraph where it belongs.
    """
    texts = [re.sub('<[^>]+>', '', t).strip()
             for t in re.findall(r'<text\b[^>]*>(.*?)</text>', svg, re.S)]
    texts = [t for t in texts if t]
    return {
        'text': len(texts),
        'avg': round(sum(len(t) for t in texts) / max(1, len(texts)), 1),
        'long': sum(1 for t in texts if len(t) > 60),
        'arrow': len(re.findall(r'marker-end="url|<polygon\b', svg)),
        'line': len(re.findall(r'<line\b|<path\b', svg)),
        'rect': len(re.findall(r'<rect\b', svg)),
        'img': len(re.findall(r'<img\b', svg)),
    }


def load(kind, name):
    """(title, svg, caption) for one token, from whichever registry owns it."""
    if kind == 'FIG':
        fn = FA.FIGS.get(name)
        if not fn:
            return None
        got = fn()
        title, svg = got[0], got[1]
        cap = got[2] if len(got) > 2 and isinstance(got[2], str) else ''
        return title, svg, cap
    if kind == 'PLATE':
        e = plates.PLATES.get(name)
        if not e:
            return None
        return e[2], f'<img src="{e[0]}" alt="{e[1]}">', ' '.join(e[4])
    if kind == 'SCENE':
        html = FA.scene_html(name, '')
        title = re.search(r'<b>(.*?)</b>', html)
        return (title.group(1) if title else name), html, ''
    return None


def cluster_of(text):
    t = text.lower()
    for cname, test in CLUSTERS.items():
        if test(t):
            return cname
    return ''


PROSE_IN_A_BOX = 60.0     # average label length, in characters, that means sentences


def pile_of(kind, st, cluster, title):
    picture = kind in ('PLATE', 'SCENE') or st['img']
    prose = (not picture) and st['avg'] > PROSE_IN_A_BOX
    if cluster and prose:
        return 'D', 'prose in a box that also duplicates another figure'
    if cluster:
        return 'B', 'shares its subject with another figure'
    if prose:
        return 'C', ('sentences inside the frame: the average label is %.0f characters'
                     % st['avg'])
    if picture:
        return 'A', 'a picture with a caption band; it carries no fact itself'
    return 'A', 'a drawn relation: arrows, and particulars short enough to be read'


def main(argv):
    rows = []
    for part, path in SOURCES:
        if not os.path.exists(path):
            sys.exit(f'missing {path}')
        src = open(path, encoding='utf-8').read()
        seen = 0
        for m in TOKEN.finditer(src):
            kind, name = m.group(1), m.group(2)
            got = load(kind, name)
            if not got:
                rows.append({'part': part, 'n': seen + 1, 'kind': kind, 'name': name,
                             'title': '(not in the registry)', 'st': None,
                             'cluster': '', 'pile': 'X', 'why': 'unresolved token'})
                seen += 1
                continue
            title, svg, _cap = got
            st = stats(svg)
            cluster = cluster_of(title + ' ' + name)
            pile, why = pile_of(kind, st, cluster, title)
            seen += 1
            rows.append({'part': part, 'n': seen, 'kind': kind, 'name': name, 'title': title,
                         'st': st, 'cluster': cluster, 'pile': pile, 'why': why})

    counts = {p: sum(1 for r in rows if r['pile'] == p) for p in 'ABCDX'}
    if '--print' in argv:
        for p in 'ABCDX':
            print(f'  pile {p}: {counts[p]}')
        print(f'  total: {len(rows)}')
        return 0

    out = ['# Figure piles: chapter 01, before any redrawing', '',
           'Produced by `python3 tools/pile_sort.py`. Rule based and deliberately crude:',
           'argue with a row and move it by hand, with a note. What the rule prevents is',
           '139 figures being redrawn on instinct.', '',
           '| pile | meaning | figures |', '|---|---|---:|']
    meaning = {'A': 'keep: it carries a relation or a scene',
               'B': 'merge: a duplicate cluster, to be absorbed',
               'C': 'redraw: bullet text in a rectangle, no arrow or axis',
               'D': 'delete: too little to earn the space',
               'X': 'unresolved: the token names nothing'}
    for p in 'ABCDX':
        out.append(f'| {p} | {meaning[p]} | {counts[p]} |')
    out.append(f'| | **total** | **{len(rows)}** |')

    # the duplicate clusters as the brief names them
    out += ['', '## The duplicate clusters', '',
            'A cluster is a subject drawn more than once. One member survives and absorbs the',
            'other: nothing is lost, because the survivor carries both sets of particulars.', '']
    cl = {}
    for r in rows:
        if r['cluster']:
            cl.setdefault(r['cluster'], []).append(r)
    if not cl:
        out.append('No cluster keywords matched. That is itself a finding: check the keyword',
                   'list before trusting it.')
    for cname, members in sorted(cl.items(), key=lambda kv: -len(kv[1])):
        out.append(f'### {cname} ({len(members)} figures)')
        out.append('')
        for r in members:
            out.append(f'- `{r["part"]} {r["n"]:02d}` **{r["name"]}** ({r["kind"]}) {r["title"]}')
        out.append('')

    for p in 'ABCDX':
        sel = [r for r in rows if r['pile'] == p]
        if not sel:
            continue
        out += ['', f'## Pile {p}: {meaning[p]} ({len(sel)})', '']
        if p in 'AD':
            out.append('| # | token | kind | title | text | arrow | lines |')
            out.append('|---|---|---|---|---:|---:|---:|')
            for r in sel:
                st = r['st'] or {'text': '', 'arrow': '', 'line': ''}
                out.append(f'| {r["part"]} {r["n"]:02d} | `{r["name"]}` | {r["kind"]} | '
                           f'{r["title"][:70]} | {st["text"]} | {st["arrow"]} | {st["line"]} |')
        else:
            out.append('| # | token | kind | title | what the rule measured |')
            out.append('|---|---|---|---|---|')
            for r in sel:
                st = r['st'] or {'text': '-', 'arrow': '-', 'line': '-'}
                out.append(f'| {r["part"]} {r["n"]:02d} | `{r["name"]}` | {r["kind"]} | '
                           f'{r["title"][:70]} | {r["why"]} '
                           f'({st["text"]} labels, {st["arrow"]} arrows, {st["line"]} lines) |')

    out += ['', '## What happens to each pile', '',
            '- **A** stays, but goes on the plate grid: measured labels, four bands, twelve',
            '  particulars, and the prose it duplicates is deleted.',
            '- **B** is merged: the survivor is named in `21-merge-receipts.md` and every fact of',
            '  the absorbed figure must appear in it, or the merge is refused.',
            '- **C** is redrawn as a plate. This is the largest pile and the reason the chapter',
            '  reads as a list rather than an argument.',
            '- **D** is deleted, and its facts, if it had any, move up into the prose or into a',
            '  plate that already exists.',
            '']
    open(OUT, 'w', encoding='utf-8').write('\n'.join(out))
    print(f'wrote {os.path.relpath(OUT, ROOT)}')
    for p in 'ABCDX':
        print(f'  pile {p}: {counts[p]}')
    print(f'  total: {len(rows)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
