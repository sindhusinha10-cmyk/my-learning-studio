#!/usr/bin/env python3
"""The Acts ladder: fifteen instruments, four columns, one row each.

The station the station map planned and the page never had (`p2-s11`), and the
plate the audit of chapter 01 part 2 said would have caught the 1765 arithmetic,
because a ladder forces one row to line up against the row above it.

Drawn as a table with a rule down each column, so it is a plate and not a
paragraph: fifteen instruments down the side, and across them the four things a
statute can change, revenue, sovereignty, court and legislature, each cell
carrying the change and the year it happened.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figkit as F  # noqa: E402

W = F.W

ROWS = [
    ('1765 · the diwani', 'gold',
     'Bengal revenue to the Company, 2.87 crore a year',
     'Mughal sovereignty, exercised by a Company',
     'the Nawab keeps the nizamat, and the courts',
     'none: the Company governs by farman'),
    ('1773 · Regulating Act', 'indigo',
     'a treasury, and a loan of 1.4 million pounds',
     'the Crown begins to supervise a company',
     'a Supreme Court at Calcutta, 1774',
     'a Governor-General in Council, by majority'),
    ('1781 · Amending Act', 'amber',
     'revenue cases removed from the Court',
     'the Council protected in its official acts',
     'the Court keeps the town and not the treasury',
     'the Council may frame regulations'),
    ('1784 · Pitt Act', 'green',
     'the Board of Control reaches the revenue',
     'a minister on top of the Directors',
     'unchanged: the Court is not touched',
     'a secret committee of three, 1784'),
    ('1786 · the override', 'crimson',
     'the Governor-General commands the army',
     'one man holds the civil and the military',
     'unchanged',
     'the Council cut to three, and he breaks ties'),
    ('1793 · Charter Act', 'indigo',
     'the Board charge moves onto Indian revenue',
     'the Crown claims territory taken by subjects',
     'unchanged',
     'the Board reduced to a President and two'),
    ('1813 · Charter Act', 'gold',
     'one lakh a year for education',
     'the monopoly ends, except tea and China',
     'unchanged',
     'no new legislative machinery'),
    ('1833 · Charter Act', 'green',
     'the Board charge is a charge on India',
     'the Company holds territory in trust for the Crown',
     'one law, one court system, codes promised',
     'all legislative power with the Governor-General'),
    ('1853 · Charter Act', 'amber',
     'no new revenue power',
     'the last renewal before the Crown takes over',
     'unchanged',
     'a separate legislature, and open competition'),
    ('1858 · Crown', 'crimson',
     'the Secretary of State in Council holds the purse',
     'sovereignty passes to the Crown',
     'the courts continue, and the Privy Council hears appeals',
     'the Council of India advises the Secretary of State'),
    ('1861 · Councils Act', 'indigo',
     'the income tax of 1860 and the licence tax',
     'the Crown governs through a Viceroy',
     'the High Courts, and codes of procedure',
     'nominated Indians in the legislative council'),
    ('1892 · Councils Act', 'gold',
     'the budget may be discussed, not voted',
     'unchanged',
     'unchanged',
     'indirect election, and the right to ask questions'),
    ('1909 · Morley-Minto', 'amber',
     'unchanged',
     'one Indian in the Viceroy executive council',
     'unchanged',
     'separate electorates, and a council of 60'),
    ('1919 · Montagu-Chelmsford', 'green',
     'provincial finance, and the transferred list',
     'dyarchy in the provinces',
     'a review after ten years, Section 41',
     'a bicameral centre: 145 and 60, 205 seats'),
    ('1935 · Government of India', 'crimson',
     'provincial autonomy, and a federal finance scheme',
     'a federation that never met, and the princes out',
     'a Federal Court, 1 October 1937',
     '375 and 260, and 1,585 provincial seats'),
]

COLS = ('REVENUE', 'SOVEREIGNTY', 'COURT', 'LEGISLATURE')


def acts_ladder():
    pad = 40.0
    name_w = 172.0
    gap = 10.0
    col_w = (W - pad - 32 - pad - name_w - gap * 4) / 4
    top = 96.0
    body = []
    # the head
    body.append(F.rect(pad, top - 22, name_w, 24, F.TINT['slate'], F.C['slate'], 4, sw=1.1))
    body.append(F.text(pad + 8, top - 6, 'THE INSTRUMENT', 11.0, F.C['slate'], True))
    for j, head in enumerate(COLS):
        x = pad + name_w + gap + j * (col_w + gap)
        body.append(F.rect(x, top - 22, col_w, 24, F.TINT['slate'], F.C['slate'], 4, sw=1.1))
        body.append(F.text(x + 8, top - 6, head, 11.0, F.C['slate'], True))
    y = top + 6
    for (name, tone, rev, sov, court, leg) in ROWS:
        cells = []
        for txt in (rev, sov, court, leg):
            cells.append(F.wrap(txt, 11.0, col_w - 16)[:3])
        nl = F.wrap(name, 11.4, name_w - 16, bold=True)[:2]
        hh = max([len(nl)] + [len(c) for c in cells]) * 14.6 + 16
        body.append(F.rect(pad, y, name_w, hh, F.TINT[tone], F.C[tone], 4, sw=1.2))
        for i, ln in enumerate(nl):
            body.append(F.text(pad + 8, y + 20 + i * 14.6, ln, 11.4, F.C[tone], True))
        for j, c in enumerate(cells):
            x = pad + name_w + gap + j * (col_w + gap)
            body.append(F.rect(x, y, col_w, hh, 'white', F.RULE, 4, sw=1.0))
            for i, ln in enumerate(c):
                body.append(F.text(x + 8, y + 20 + i * 14.6, ln, 11.0, F.INK))
        body.append(F.line(pad + name_w + 2, y + hh / 2, pad + name_w + gap - 3, y + hh / 2,
                           F.MUTE, 1.2, arrow=True))
        y += hh + 6
    h = y + 26
    svg = F.frame(h, '\n'.join(body),
                  'The Acts ladder: fifteen instruments, and the four powers each one moved',
                  'A ladder of fifteen statutes from the diwani of 1765 to the Act of 1935, each '
                  'with four cells: the change it made to revenue, to sovereignty, to the courts '
                  'and to the legislature, with the year in each cell.',
                  note='Read down a column and a statute is an answer to the row above it. Read '
                       'across a row and the four powers move together: 1773 gives a treasury a '
                       'court and a council in one Act, 1781 takes the revenue out of the court, '
                       '1784 puts a minister on top, and 1853 separates legislating from '
                       'administering. The row for 1765 is the one the plate of that year has to '
                       'agree with: 2.87 crore collected, 26 lakh out to the emperor and 53 lakh '
                       'out to the Nawab.', plate=True)
    return ('The Acts ladder: fifteen instruments and the four powers each one moved', svg,
            'Fifteen rows and four columns, from the diwani of 1765 to the Act of 1935, so that '
            'each statute can be read as the answer to the one above it.')


FIGS = {'ch01-acts-ladder': acts_ladder}
