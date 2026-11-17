#!/usr/bin/env python3
"""Stage 0.b: the cut at 1757, with a receipt for every block that crosses.

Stage 0.a produced three pages by moving whole sections. This is the surgery that was left
out of it on purpose: part 1 is called 1600 to 1757 and still ended in 1772, because the
section titled "the starting point, 1600 to 1772" carried both the charter age and the diwani
in one body.

Nothing is rewritten and nothing is reordered inside a block. Blocks are selected by index,
each must match a signature, and anything that does not match stops the run rather than moving
the wrong paragraph. The moved blocks become two new sections at the head of part 2, which is
what makes part 2 open on the diwani and the drain as the structure file requires.

    python3 tools/cut_1757.py --report    # print the plan and the word counts
    python3 tools/cut_1757.py             # write the three sources
"""
import argparse
import re
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
SRC = os.path.join(ROOT, 'polity', 'book', 'src')

P1 = '01a-trading-company.html'
P2 = '01b-company-rule.html'
P3 = '01c-crown-and-transfer.html'

# --- the cut, block by block --------------------------------------------------------------
# (section, index, action, signature). KEEP stays in part 1; D1 goes to the new 2.1 (the
# diwani); D2 goes to the new 2.2 (the starting point of 1772).
PLAN = [
    ('s1-0', 1, 'keep', 'Before there is a statute there is a charter'),
    ('s1-0', 2, 'keep', 'What it acquired first was a set of ports'),
    ('s1-0', 3, 'D1', 'By 1765 the Company held the revenue of Bengal'),
    ('s1-0', 4, 'keep', '<!--FIG:ch01-arrival-->'),
    ('s1-0', 5, 'keep', '<!--FIG:ch01-story-survival-->'),

    ('s1-1', 1, 'D2', 'In 1772 the directors of the East India Company'),
    ('s1-1', 2, 'D2', 'Parliament'),
    ('s1-1', 3, 'keep', 'A machine cannot be understood'),
    ('s1-1', 4, 'keep', 'The charter: what 1600 granted'),
    ('s1-1', 5, 'keep', 'first ships reached the Indian coast'),
    ('s1-1', 6, 'keep', 'Queen Elizabeth I granted the Company its charter'),
    ('s1-1', 7, 'keep', '<!--FIG:ch01-charter1600-->'),
    ('s1-1', 8, 'keep', 'London: twenty-four men'),
    ('s1-1', 9, 'keep', 'a democracy of shareholders'),
    ('s1-1', 10, 'keep', '<ul>'),
    ('s1-1', 11, 'keep', '<!--FIG:ch01-london-->'),
    ('s1-1', 12, 'keep', 'The middle item matters'),
    ('s1-1', 13, 'keep', '<!--FIG:ch01-patronage-->'),
    ('s1-1', 14, 'keep', 'India: three governments'),
    ('s1-1', 15, 'keep', 'three separate governments'),
    ('s1-1', 16, 'keep', 'And the distance was not a detail'),
    ('s1-1', 17, 'D1', '<!--PLATE:Buxar 1764-->'),
    ('s1-1', 18, 'D1', '<!--SCENE:01-i9-->'),
    ('s1-1', 19, 'D1', 'Before the statutes there is the transaction'),
    ('s1-1', 20, 'D1', 'He obtained two documents, four days apart'),
    ('s1-1', 21, 'D1', '<!--FIG:ch01-allahabad-->'),
    ('s1-1', 22, 'D1', 'The settlement is remembered for what it took'),
    ('s1-1', 23, 'D1', 'Revenue: four streams'),
    ('s1-1', 24, 'D1', 'income came from four places'),
    ('s1-1', 25, 'D1', '<table class="pillar">'),
    ('s1-1', 26, 'D1', 'Two words make the arrangement of 1765 precise'),
    ('s1-1', 27, 'D1', 'the cost of the split was measured in 1770'),
    ('s1-1', 28, 'D1', 'Micro-story'),
    ('s1-1', 29, 'D1', '<!--FIG:ch01-money1765-->'),
    ('s1-1', 30, 'keep', '<!--PLATE:Plassey-->'),
    ('s1-1', 31, 'D2', 'The six aspects of power'),
    ('s1-1', 32, 'D2', 'Every Act in this chapter is a change'),
    ('s1-1', 33, 'D2', '<!--FIG:ch01-ipo-->'),
    ('s1-1', 34, 'D2', '<table class="pillar">'),
    ('s1-1', 35, 'D2', '<!--FIG:ch01-diwanigraft-->'),
    ('s1-1', 36, 'D2', '<!--PLATE:Commons 1772-->'),
    ('s1-1', 37, 'D2', 'Why 1772, and not 1765'),
    ('s1-1', 38, 'D2', '<!--FIG:ch01-famine1770-->'),
    ('s1-1', 39, 'D2', 'Four pressures met in the same year'),
    ('s1-1', 40, 'D2', '<ol class="demands">'),
    ('s1-1', 41, 'D2', 'Add one demand and the picture is complete'),
    ('s1-1', 42, 'D2', '<!--FIG:ch01-tea1773-->'),
]

# the two headings that stop being true when the material leaves
RETITLE = {
    'p1-s1': ('1.1', '1.1', 'How the British arrived', 'How the British arrived, 1600 to 1757',
              '<span class="n">1.1</span>How the British arrived, 1600 to 1757'),
    'p1-s2': ('1.2', '1.2', 'The machine in 1757',
              'The machine of 1757: a charter, a factory and three governments',
              '<span class="n">1.2</span>The machine of 1757: a charter, a factory and '
              'three governments'),
}

NEW_21 = ('p2-s1', '2.1', 'The diwani, 1765',
          'The diwani, 1765: how a victory became a revenue')
NEW_22 = ('p2-s2', '2.2', 'The starting point, 1772',
          'The starting point, 1772: a revenue without a duty')
GROUP_NEW = 'Part 2 · The diwani and the starting point, 1765 to 1773'


def blocks_of(text):
    """Split a section body on blank lines, keeping every block's own whitespace."""
    return re.split(r'\n[ \t]*\n', text)


def h2_new_id_2(sid, label, nav, title, group):
    return (f'<h2 id="{sid}" data-num="{label}" data-nav="{nav}" data-group="{group}">'
            f'<span class="n">{label}</span>{title}</h2>')


def words(b):
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b)).split())


def main(argv):
    report = '--report' in argv
    p1 = open(os.path.join(SRC, P1), encoding='utf-8').read()
    p2 = open(os.path.join(SRC, P2), encoding='utf-8').read()
    p3 = open(os.path.join(SRC, P3), encoding='utf-8').read()

    # split part 1 into hero, section 1.1, section 1.2
    hero_end = p1.index('<a id="s1-0">')
    hero = p1[:hero_end]
    i0 = p1.index('<a id="s1-0">')
    i1 = p1.index('<a id="s1-1">')
    s0_raw, s1_raw = p1[i0:i1], p1[i1:]
    s0 = [b for b in blocks_of(s0_raw) if b.strip()]
    s1 = [b for b in blocks_of(s1_raw) if b.strip()]
    got = {('s1-0', k): s0[k] for k in range(len(s0))}
    got.update({('s1-1', k): s1[k] for k in range(len(s1))})

    keep0, keep1, d1, d2 = [], [], [], []
    for sec, idx, act, sig in PLAN:
        b = got[(sec, idx)]
        if sig not in b:
            sys.exit(f'REFUSED: {sec} block {idx} does not contain {sig!r}\n'
                     f'  it starts: {b.strip()[:80]!r}')
        {'keep': (keep0 if sec == 's1-0' else keep1), 'D1': d1, 'D2': d2}[act].append(b)

    moved_words = sum(words(b) for b in d1 + d2)
    left_words = sum(words(b) for b in keep0 + keep1)
    print(f'part 1 keeps {len(keep0) + len(keep1)} blocks, {left_words} words')
    print(f'2.1 takes {len(d1)} blocks, {sum(words(b) for b in d1)} words')
    print(f'2.2 takes {len(d2)} blocks, {sum(words(b) for b in d2)} words')
    print(f'moved in all: {moved_words} words and '
          f'{sum(1 for b in d1 + d2 if "<figure" in b or "FIG:" in b or "PLATE:" in b or "SCENE:" in b)} '
          f'pictures')

    # --- rebuild part 1 ------------------------------------------------------------------
    def retitle(block, key):
        _id, lab, nav, title, inner = RETITLE[key]
        h2 = re.search(r'<h2\b.*?</h2>', block, re.S).group(0)
        grp = re.search(r'data-group="([^"]*)"', h2).group(1)
        new = (f'<h2 id="{key}" data-num="{lab}" data-nav="{nav}" '
               f'data-group="{grp}">{inner}</h2>')
        return block.replace(h2, new)

    body0 = retitle(s0[0], 'p1-s1') + '\n\n' + '\n\n'.join(keep0)
    body1 = retitle(s1[0], 'p1-s2') + '\n\n' + '\n\n'.join(keep1)
    new_p1 = hero + body0.rstrip() + '\n\n' + body1.rstrip() + '\n'

    # --- the two new sections at the head of part 2 ---------------------------------------
    head21 = (f'<h2 id="{NEW_21[0]}" data-num="{NEW_21[1]}" data-nav="{NEW_21[2]}" '
              f'data-group="{GROUP_NEW}"><span class="n">{NEW_21[1]}</span>{NEW_21[3]}</h2>')
    head22 = (f'<h2 id="{NEW_22[0]}" data-num="{NEW_22[1]}" data-nav="{NEW_22[2]}" '
              f'data-group="{GROUP_NEW}"><span class="n">{NEW_22[1]}</span>{NEW_22[3]}</h2>')
    new_sections = (head21 + '\n\n' + '\n\n'.join(d1).strip() + '\n\n'
                    + head22 + '\n\n' + '\n\n'.join(d2).strip() + '\n\n')

    # --- renumber the eight sections that follow, 2.1 to 2.8 becomes 2.3 to 2.10 ----------
    anchor = p2.index('<a id="s1-2">')
    p2_head, p2_rest = p2[:anchor], p2[anchor:]
    for old in range(1, 9):
        new = old + 2
        p2_rest = p2_rest.replace(f'id="p2-s{old}"', f'id="p2-s@@{new}@@@"')
        p2_rest = p2_rest.replace(f'data-num="2.{old}"', f'data-num="2.@@{new}@@@"')
        p2_rest = p2_rest.replace(f'<span class="n">2.{old}</span>',
                                  f'<span class="n">2.@@{new}@@@</span>')
    p2_rest = re.sub(r'@@@?', '', p2_rest).replace('@@', '')

    # --- section references follow: §2.1 becomes §2.3, and so on ---------------------------
    def shift(text):
        def one(m):
            n = int(m.group(1))
            return '§2.' + str(n + 2) if n <= 8 else m.group(0)
        return re.sub(r'§2\.(\d+)\b', one, text)

    new_p2 = p2_head + shift(new_sections) + shift(p2_rest)
    new_p3 = shift(p3)

    if report:
        print('\nnew part 1 sections:')
        for m in re.finditer(r'<h2 id="([^"]+)" data-num="([^"]+)"', new_p1):
            print('  ', m.group(1), m.group(2))
        print('new part 2 sections:')
        for m in re.finditer(r'<h2 id="([^"]+)" data-num="([^"]+)"', new_p2):
            print('  ', m.group(1), m.group(2))
        print('part 3: no section changes, §2 refs shifted by 2')
        return 0

    open(os.path.join(SRC, P1), 'w', encoding='utf-8').write(new_p1)
    open(os.path.join(SRC, P2), 'w', encoding='utf-8').write(new_p2)
    open(os.path.join(SRC, P3), 'w', encoding='utf-8').write(new_p3)
    print('\nwrote the three sources')
    section_map()
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))


def section_map():
    """Rewrite 36-section-map.csv against the three parts as they now stand.

    The map is the single place a reader can find out what happened to an old section number.
    After 0.b there are 43 sections and two of them are new, so the map has two rows whose
    old id is a dash and a note saying where their text came from.
    """
    import csv
    import split_ch01 as S
    old_num = {s['id']: s['num'] for s in
               S.parse(S.load(S.OLD_A)) + S.parse(S.load(S.OLD_B))}
    rows = []
    for part, fname, slug, _chno, _card in S.PARTS:
        text = open(os.path.join(SRC, fname), encoding='utf-8').read()
        for m in re.finditer(r'(?:<a id="(s1-[^"]+)"></a>\s*)?'
                             r'<h2 id="([^"]+)" data-num="([^"]+)"[^>]*'
                             r'data-group="([^"]*)"', text):
            old, new, num, grp = m.groups()
            body = text[m.end():]
            nxt = re.search(r'<h2\b', body)
            chunk = body[:nxt.start()] if nxt else body
            w = len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', chunk)).split())
            rows.append([new, num, part, old or '-', old_num.get(old, '-') if old else '-',
                         grp, w])
    path = os.path.join(ROOT, 'polity', 'work', '01', '36-section-map.csv')
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['new_id', 'new_number', 'part', 'old_id', 'old_number', 'new_group',
                    'words'])
        w.writerows(rows)
    print(f'wrote {path}  ({len(rows)} sections)')
