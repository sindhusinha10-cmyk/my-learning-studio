#!/usr/bin/env python3
"""Reshape the three drill pages: four drawings, five, then all twelve.

Audit 07 decided the shape. A drill page is practice at speed, so a part prints
only the drawings that part is responsible for; the full rehearsal of all twelve
belongs once, at the end of the chapter. Every drawing a page does not print is
listed beside it as a named recipe with the station that teaches it, so the
candidate can still draw it from the chapter.

    36 figure instances before, 21 after: 4 + 5 + 12.

    python3 tools/drill_reshape.py            report
    python3 tools/drill_reshape.py --write    rewrite the three sections
"""
import re
import sys

PARTS = {
    'a': ('polity/book/src/01a-trading-company.html',
          'part 1', 'the four that carry the Company from charter to settlement'),
    'b': ('polity/book/src/01b-company-rule.html',
          'part 2', 'the five that carry the state from the rising to the graft'),
    'c': ('polity/book/src/01c-crown-and-transfer.html',
          'part 3', 'all twelve, in sequence, because this is the rehearsal'),
}

# key, name, what it answers, the order it is drawn in, station, figure marker
BANK = [
    ('spine', 'The spine, one vertical line', 'the sequence, 1600 to 1950',
     'one line, four eras, four statutes', '1.1', 'ch01-bh-spine'),
    ('1765', 'The purse, four streams into one pipe',
     'the Company\u2019s income, and the Consolidated Fund',
     'four lines into one pipe', '2.1', 'ch01-bh-1765'),
    ('pyramid', 'The pyramid of courts', 'jurisdiction, 1774 to 1950',
     'three lines, widest at the bottom', '2.4', 'ch01-bh-pyramid'),
    ('1793', 'Two masters, two arrows, one servant', 'double government, 1784',
     'two boxes above, one below, two arrows', '2.5', 'ch01-bh-1793'),
    ('1858', 'Cause, battle, act, article, in four boxes',
     'why a battle becomes a statute', 'four boxes, arrows left to right',
     '3.2', 'ch01-bh-1858'),
    ('ladder', 'The ladder, eight rungs', 'how power was gained, 1861 to 1950',
     'one line up, eight ticks, arrow at the top', '3.1', 'ch01-bh-ladder'),
    ('1919', 'The dyarchy fork, purse on the reserved side', 'why 1919 failed',
     'a fork, the purse drawn on the left branch', '3.10', 'ch01-bh-1919'),
    ('1935', 'The three lists as three columns', 'the federal division',
     'three columns, one box under them', '3.13', 'ch01-bh-1935'),
    ('graft', 'The graft rail, kept and cut', 'why 1950 is not a copy',
     'one rail, a kept branch and a cut branch', '3.18', 'ch01-bh-graft'),
    ('356', 'The emergency switch, three arms', 'Articles 352, 356 and 360',
     'one switch, three arms, one tick each', '3.19', 'ch01-bh-356'),
    ('mp', 'Two arrows into one box', 'the province\u2019s own line',
     'two roads, 1948 and 1956, into one box', '4.3', 'ch01-bh-mp'),
    ('ledger', 'The demand ledger, demand against answer', '1885 to 1947',
     'two columns, one arrow per demand', '3.16', 'ch01-bh-ledger'),
]

SHOWN = {'a': ['spine', '1765', 'pyramid', '1793'],
         'b': ['1858', 'ladder', '1919', '1935', 'graft'],
         'c': [k for k, *_ in BANK]}

TIME = '45 s'


def by_key(key):
    for row in BANK:
        if row[0] == key:
            return row
    raise KeyError(key)


def drill_section(part):
    shown = SHOWN[part]
    items = []
    for key in shown:
        _, name, answers, order, station, fig = by_key(key)
        items.append(
            f'<li><!--FIG:{fig}-->\n<b>{name}.</b> <i>Answers</i> {answers}. '
            f'<span class="mk">{TIME} · station {station} · the order: {order}'
            f'</span></li>')
    rest = [k for k, *_ in BANK if k not in shown]
    recipes = ''
    if rest:
        rows = []
        for key in rest:
            _, name, answers, order, station, _ = by_key(key)
            rows.append(f'<li><b>{name}.</b> {answers}. '
                        f'<span class="mk">station {station} · {order}</span></li>')
        recipes = ('<h4>The other drawings, as recipes</h4>\n'
                   '<p>These are not practised on this page. Each is drawn from '
                   'the station named beside it, which prints the recipe in '
                   'full.</p>\n<ul class="recipes">\n' + '\n'.join(rows)
                   + '\n</ul>\n')
    stage, note = PARTS[part][1], PARTS[part][2]
    total = len(shown) * 45
    run = (f'{total // 60} minutes {total % 60} seconds' if total >= 60
           else f'{total} seconds')
    return (f'<section class="drillpage" id="drill-{stage.replace(" ", "-")}">\n'
            f'<h3>The drill, {stage}: {note}</h3>\n'
            f'<p>{len(shown)} drawings, {run} with no notes, then the recipes '
            f'beside them for the rest of the bank. Every sketch is eight words '
            f'of label and two numbers, and every one is drawn with a pen.</p>\n'
            f'<ol class="drill">\n' + '\n'.join(items) + '\n</ol>\n'
            + recipes + '</section>\n\n')


SECTION = re.compile(r'<section class="drillpage"[^>]*>.*?</section>\n*', re.S)


def main(argv):
    write = '--write' in argv
    total_figs = 0
    for part, (path, stage, note) in PARTS.items():
        src = open(path, encoding='utf-8').read()
        new = drill_section(part)
        figs = new.count('<!--FIG:')
        total_figs += figs
        found = SECTION.findall(src)
        if len(found) > 1:
            print(f'{stage}: {len(found)} drill sections in the source, refusing')
            return 1
        old_figs = found[0].count('<!--FIG:') if found else 0
        print(f'{stage}: {old_figs} figure instances -> {figs} '
              f'({len(SHOWN[part])} printed, '
              f'{len(BANK) - len(SHOWN[part])} recipes)')
        if write:
            if found:
                src = SECTION.sub(new, src, count=1)
            else:
                src = src + new
            open(path, 'w', encoding='utf-8').write(src)
    print(f'\n{total_figs} drill figure instances in the three pages'
          f'{" (written)" if write else ""}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
