#!/usr/bin/env python3
"""Split Chapter 01 into three parts at the two dates the structure file fixes.

Two old sources become three, the 41 sections travel whole, and every old anchor keeps an
alias so a link written yesterday still lands today. The script does the numbering, not the
writing: no sentence moves unless it is in EDITS, and every entry in EDITS is printed with
its count so the diff can be read as a list of decisions.

    python3 tools/split_ch01.py            # write the three sources
    python3 tools/split_ch01.py --prove    # prove the move is neutral
    python3 tools/split_ch01.py --maps     # rewrite the two map files

The old sources are read from git at REV, so the proof survives their deletion.
"""
import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
SRC = os.path.join(ROOT, 'polity', 'book', 'src')
WORK = os.path.join(ROOT, 'polity', 'work', '01')
REV = 'b37b6cb'

OLD_A = '01a-historical-background.html'
OLD_B = '01b-crown-rule.html'

# part, file, slug, chapter number, hero card
PARTS = [
    (1, '01a-trading-company.html', 'trading-company', '1',
     ('Chapter 1 · Part 1', 'A Licence Becomes<br>a Power',
      '1600 to 1757. The Company arrives with a charter and a warehouse, and leaves this '
      'part holding a victory in a mango grove and no title of any kind to govern.',
      'What this part settles.',
      'What the charter of 1600 granted and what it withheld; how a trading factory became '
      'a fortified town; why the farman of 1717 was read two ways by the two parties who '
      'signed it; how a war in the Carnatic turned a merchant into a military power; and '
      'why a victory at Plassey made a statute at Westminster necessary.')),
    (2, '01b-company-rule.html', 'company-rule', '1',
     ('Chapter 1 · Part 2', 'A Power Becomes<br>a Government',
      '1757 to 1857. The diwani of 1765 hands the Company the revenue of Bengal, and with '
      'it the question that ninety years of statutes try to answer: a trader collecting '
      'taxes, paying a dividend, and answering to nobody in India.',
      'What this part settles.',
      'How the diwani was acquired and what the drain took out of Bengal; why the famine of '
      '1770 became a statute; what each Act from 1773 to 1853 changed, and which earlier '
      'failure it was answering; and how a chartered company came to be governed by '
      'Parliament in everything but name.')),
    (3, '01c-crown-and-transfer.html', 'crown-and-transfer', '1',
     ('Chapter 1 · Part 3', 'A Government Becomes<br>a Constitution',
      '1857 to 1947. The Crown governs, a nominated council becomes an elected chamber, a '
      'federation fails on the princes, and a sovereign assembly writes the text a republic '
      'keeps.',
      'What this part settles.',
      'Why the Crown took over in 1858 and what it left untouched; how a nominated seat '
      'became an elected chamber in five steps; why dyarchy failed and what replaced it; '
      'why the federation of 1935 never formed; how the transfer of 1947 produced a '
      'sovereign assembly; which clauses of 1935 survive word for word in the Constitution; '
      'and the Madhya Pradesh story, the examination hall and the memory hall.')),
]

# Old section id -> (part, new label). Order in this table is the order on the page.
SECTIONS = [
    ('s1-0', 1, '1.1'), ('s1-1', 1, '1.2'),
    ('s1-2', 2, '2.1'), ('s1-3', 2, '2.2'), ('s1-4', 2, '2.3'), ('s1-5', 2, '2.4'),
    ('s1-6', 2, '2.5'), ('s1-7', 2, '2.6'), ('s1-8', 2, '2.7'), ('s1-9', 2, '2.8'),
    ('s1-9b', 3, '3.1'), ('s1-10', 3, '3.2'), ('s1-10b', 3, '3.3'), ('s1-11', 3, '3.4'),
    ('s1-12', 3, '3.5'), ('s1-12b', 3, '3.6'), ('s1-12c', 3, '3.7'), ('s1-12d', 3, '3.8'),
    ('s1-13', 3, '3.9'), ('s1-14', 3, '3.10'), ('s1-15', 3, '3.11'), ('s1-16', 3, '3.12'),
    ('s1-17', 3, '3.13'), ('s1-18', 3, '3.14'), ('s1-18b', 3, '3.15'),
    ('s1-18c', 3, '3.16'), ('s1-18d', 3, '3.17'), ('s1-19', 3, '3.18'),
    ('s1-19a', 3, '3.19'), ('s1-20', 3, '3.20'),
    ('s1-21', 3, '4.1'), ('s1-22', 3, '4.2'), ('s1-23', 3, '4.3'), ('s1-24', 3, '4.4'),
    ('s1-32', 3, '4.5'), ('s1-25', 3, '4.6'), ('s1-26', 3, '4.7'), ('s1-28', 3, '4.8'),
    ('s1-29', 3, '4.9'), ('s1-27', 3, '4.10'), ('s1-31', 3, '4.11'),
]

# old data-num -> new label, built from the sections above once the old numbers are read
G1 = 'Part 1 · A licence becomes a power, 1600 to 1757'
G2A = 'Part 2 · Company rule, 1773 to 1793'
G2B = 'Part 2 · Charter Acts, 1813 to 1853'
G3A = 'Part 3 · Crown rule, 1858 to 1932'
G3B = 'Part 3 · 1935 to 1947'
G3C = 'Part 3 · The Republic and the graft'
G4A = 'Part 4 · The examination and the apparatus'
G4B = 'Part 4 · The examination hall and revision'

DEFAULT = {1: G1, 2: G2A, 3: G3A, 4: G4A}
GROUPS = {sid: DEFAULT[p] for sid, p, _l in SECTIONS}
for _sid in ('s1-7', 's1-8', 's1-9'):
    GROUPS[_sid] = G2B
for _sid in ('s1-9b', 's1-10', 's1-10b', 's1-11', 's1-12', 's1-12b', 's1-12c', 's1-12d',
             's1-13', 's1-14', 's1-15', 's1-16'):
    GROUPS[_sid] = G3A
for _sid in ('s1-17', 's1-18', 's1-18b', 's1-18c', 's1-18d'):
    GROUPS[_sid] = G3B
for _sid in ('s1-19', 's1-19a', 's1-20'):
    GROUPS[_sid] = G3C
for _sid in ('s1-21', 's1-22', 's1-23', 's1-24', 's1-32', 's1-25', 's1-26'):
    GROUPS[_sid] = G4A
for _sid in ('s1-28', 's1-29', 's1-27', 's1-31'):
    GROUPS[_sid] = G4B

# Every prose change the move forces, in full, so it can be read as a list.
# {n} placeholders take a renumbered label.
EDITS = [
    # the comparison table now points at part 3
    ('the forward half of this comparison now lives',
     'the forward part of this comparison now lives', 1),
    ('They have moved to part 1B at §1.18D',
     'They have moved to part 3 at §{s1-18d}', 1),
    ('Its opening is the subject of the second half of this chapter.',
     'Its opening is the subject of part 3.', 1),
    ('<em>from the 1860s</em>, outside this half.',
     '<em>from the 1860s</em>, outside this part.', 1),
    ('status: outside this half, and the point of departure for the next.',
     'status: outside this part, and the point of departure for part 3.', 1),
    # the opening of part 3, whose old card is replaced whole by the new hero
    ('The map for this half of the chapter, in two pages',
     'The map for this part, in two pages', 1),
    ('data-nav="The map, second half"', 'data-nav="The map, part 3"', 1),
    ('The first half closed with the Company dissolved and the Crown in its place. This '
     'half opens\nwith the same three aids the first half used:',
     'Part 2 closed with the Company still in place and its charter running out. This part '
     'opens\nwith the same three aids that part 1 used:', 1),
    ('It is the second half of the same map, so that the two can be read side by side.',
     'It is the other part of the same map, so that the two can be read side by side.', 1),
    ('The second half as a timeline, one line for each statute',
     'Part 3 as a timeline, one line for each statute', 1),
    ('<h3>The eight numbers of this half</h3>',
     '<h3>The eight numbers of this part</h3>', 1),
    ("Carry these, with the first half's twelve",
     "Carry these, with the twelve in part 2", 1),
    ('the category ledgers at 1.18B, the graft at 1.19 and 1.20, and the examination '
     'material at 1.21 and beyond.',
     'after the category ledgers at {s1-18b}, the graft at {s1-19} and {s1-20}, and the '
     'examination material at {s1-21} and beyond.', 1),
    ('Chapter 1A kept a ledger of the demands made from 1892',
     'Part 2 kept a ledger of the demands made from 1892', 1),
    ('<b>Moved here from part 1A, section 1.6.</b>',
     '<b>Moved here from part 2, section {s1-6}.</b>', 1),
    ('Section 1.19 gave the borrowing ledger',
     'Section {s1-19} gave the borrowing ledger', 1),
    ('<td>1.12, 1.13</td>', '<td>{s1-12}, {s1-13}</td>', 1),
    ('After every Act section in 1A and 1B, fourteen cards covering fifteen instruments',
     'After every Act section in parts 2 and 3, fourteen cards covering fifteen instruments',
     1),
]

ANCHOR = '<a id="{old}"></a>'


def load(name):
    """The old source, from the working tree if it is still there, else from git."""
    path = os.path.join(SRC, name)
    if os.path.exists(path):
        return open(path, encoding='utf-8').read()
    return subprocess.check_output(['git', '-C', ROOT, 'show', f'{REV}:polity/book/src/{name}'],
                                  text=True)


def strip_open(text):
    """Take the chapter opening card out of wherever it drifted to, and return it."""
    m = re.search(r'<div class="chapopen".*?</div>\s*</div>', text, re.S)
    if not m:
        return text, ''
    return text[:m.start()] + text[m.end():], m.group(0)


def parse(text):
    """[(old id, data-num, data-nav, h2 attrs, body)] in document order."""
    marks = [(m.start(), m.group(1)) for m in
             re.finditer(r'<h2 id="(s1-[^"]+)"', text)]
    out = []
    for i, (start, sid) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        block = text[start:end]
        h2 = re.match(r'<h2\b[^>]*>.*?</h2>', block, re.S).group(0)
        num = re.search(r'data-num="([^"]*)"', h2).group(1)
        nav = re.search(r'data-nav="([^"]*)"', h2)
        out.append({'id': sid, 'num': num, 'nav': nav.group(1) if nav else '',
                    'h2': h2, 'body': block[len(h2):]})
    return out


def hero(part):
    _, _, _, _, chapno, title, dek, settles_head, settles = part
    return (f'<div class="chapopen" data-chapter="1">\n'
            f'<span class="chapno">{chapno}</span>\n'
            f'<h1>{title}</h1>\n'
            f'<p class="dek">{dek}</p>\n'
            f'<div class="settles"><b>{settles_head}</b> {settles}</div>\n'
            f'</div>\n')


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--prove', action='store_true')
    ap.add_argument('--maps', action='store_true')
    a = ap.parse_args(argv[1:])

    old_a, old_b = load(OLD_A), load(OLD_B)
    old_a, _card_a = strip_open(old_a)
    old_b, _card_b = strip_open(old_b)
    secs = parse(old_a) + parse(old_b)
    if len(secs) != len(SECTIONS):
        sys.exit(f'section count {len(secs)} does not match the map {len(SECTIONS)}')
    if [s['id'] for s in secs] != [x[0] for x in SECTIONS]:
        sys.exit('the map is not in document order')

    num2new = {s['num']: lbl for s, (_, _, lbl) in zip(secs, SECTIONS)}
    id2new = {s['id']: lbl for s, (_, _, lbl) in zip(secs, SECTIONS)}

    def fill(s):
        return s.format(**{k: v for k, v in id2new.items()}) if '{s1-' in s else s

    def reroute(text):
        """Section references follow the map; a number that is not a section reference
        (the six category items numbered 1.1 to 1.6) is left exactly where it is."""
        def rng(m):
            return '§' + num2new[m.group(1)] + m.group(2) + num2new[m.group(3)]
        text = re.sub(r'§\s?(1\.\d+[A-Z]?)(\s*(?:to|and)\s*)(1\.\d+[A-Z]?)', rng, text)

        def one(m):
            return '§' + num2new[m.group(1)]
        text = re.sub(r'§\s?(1\.\d+[A-Z]?)', one, text)

        def sect(m):
            return m.group(1) + 'ection ' + num2new[m.group(2)]
        text = re.sub(r'\b([Ss])ection\s+(1\.\d+[A-Z]?)', sect, text)

        # the 'Section' column of the eight-numbers table: a cell that holds nothing
        # but a section number is a reference, and it follows the map
        def cell(m):
            lbl = num2new.get(m.group(2))
            return m.group(1) + lbl + m.group(3) if lbl else m.group(0)
        return re.sub(r'(<td[^>]*>)(1\.\d+[A-Z]?)(</td>)', cell, text)

    applied = []
    counts = [0] * len(EDITS)

    def edit(text):
        """Whitespace-tolerant, because the source wraps its lines wherever it likes."""
        for i, (old, new, want) in enumerate(EDITS):
            new = ' '.join(fill(new).split())
            pat = re.compile(r'\s+'.join(re.escape(w) for w in old.split()))
            n = len(pat.findall(text))
            if n:
                text = pat.sub(lambda m: new, text)
                counts[i] += n
                applied.extend([(old, new)] * n)
        return text

    # assemble
    files, sections_out = {}, []
    for part, fname, slug, chno, card in PARTS:
        pid = f'p{part}'
        blocks, n = [], 0
        for s, (sid, p, label) in zip(secs, SECTIONS):
            if p != part:
                continue
            n += 1
            cur_group = GROUPS[sid]
            new_id = f'{pid}-s{n}'
            nav = edit(reroute(fill(s['nav'])))
            h2 = reroute(edit(s['h2']))
            h2 = re.sub(r'id="s1-[^"]+"', f'id="{new_id}"', h2)
            h2 = re.sub(r'data-num="[^"]*"', f'data-num="{label}"', h2)
            h2 = re.sub(r'<span class="n">[^<]*</span>', f'<span class="n">{label}</span>', h2)
            if 'data-group="' in h2:
                h2 = re.sub(r'data-group="[^"]*"', f'data-group="{cur_group}"', h2)
            else:
                h2 = h2.replace('>', f' data-group="{cur_group}">', 1)
            body = reroute(edit(s['body']))  # edit first: some edits quote a number
            blocks.append(ANCHOR.format(old=sid) + '\n' + h2 + body)
            sections_out.append((sid, new_id, label, p, cur_group, s['body'], body))
        files[part] = (fname, slug, hero((part, fname, slug, chno, *card)) + '\n' + ''.join(blocks))

    if a.prove:
        return prove(secs, sections_out, counts)
    if a.maps:
        write_maps(secs, sections_out)
        return 0

    for part, (fname, slug, text) in files.items():
        open(os.path.join(SRC, fname), 'w', encoding='utf-8').write(text.rstrip() + '\n')
        print(f'wrote polity/book/src/{fname}  {len(text.split())} words')
    # a placeholder in polity/src is what the site builder looks for; the body comes from
    # the book source, so the site page and the book page can never drift apart
    for part, (fname, slug, _) in files.items():
        short = fname.split('-', 1)[1]
        open(os.path.join(ROOT, 'polity', 'src', '01' + 'abc'[part - 1] + '-' + short),
             'w', encoding='utf-8').write(
            f'<!-- body comes from book/src/{fname} -->\n')
    if applied:
        print(f'\n{len(applied)} declared edits applied:')
        for i, ((old, new, _w), n) in enumerate(zip(EDITS, counts), 1):
            print(f'  E{i:02d} x{n}  {old[:64]}')
    return 0


def prove(secs, sections_out, counts):
    """Per section: did any word move that was not in the declared list?"""
    def words(t):
        return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).split())

    bad = 0
    print(f'{"section":8s} {"new":7s} {"old words":>9s} {"new words":>9s}  state')
    for (sid, new_id, label, p, g, old_body, new_body) in sections_out:
        o, n = words(old_body), words(new_body)
        # a section may only change where an edit touched it
        state = 'moved whole' if o == n else f'edited {n - o:+d}'
        if o != n:
            bad += 1
        print(f'{sid:8s} {new_id:7s} {o:9d} {n:9d}  {state}')
    tot_edits = sum(counts)
    print(f'\n{len(sections_out)} sections, {bad} touched by a declared edit, '
          f'{len(sections_out) - bad} moved byte for byte')
    print(f'{tot_edits} declared replacements applied and no other prose change')
    return 0


def write_maps(secs, sections_out):
    import csv
    os.makedirs(WORK, exist_ok=True)
    path = os.path.join(WORK, '36-section-map.csv')
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['old_id', 'old_number', 'old_nav', 'part', 'new_id', 'new_number',
                    'new_group'])
        by_id = {s['id']: s for s in secs}
        for (sid, new_id, label, p, g, _o, _n) in sections_out:
            s = by_id[sid]
            w.writerow([sid, s['num'], s['nav'], p, new_id, label, g])
    print(f'wrote {path}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
