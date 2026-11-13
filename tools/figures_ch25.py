"""Drawings for chapter 25, Elections and the Representation of the People Acts.

Two plates, both built to polity/blueprints/PLATE-CONTEXT-STANDARD-01.md: every
entry carries WHAT it was, WHO is named, WHAT IT PRODUCED, THE NUMBER and WHY it
matters here. Rows grow to hold the words and the canvas grows with them; the
type floor of 11px does not move.

  ch25-steps   the six statutory steps, with the model code drawn outside the
               chain in its own panel, because it is not a statute and not a step
  ch25-state   the State's counts, with the arithmetic line each one needs

Every fact on both plates is in part 19 and the block ids travel inside the
drawing as a <desc> element, because an XML comment cannot hold a double hyphen.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import figkit as K

FIGS = {}

# The two left margins used by both plates: the number chip, then the name.
CHIP = 34.0
NAME = 152.0
LABEL = 96.0
PAD = 12.0


def _wrap(svg, blocks, aria):
    desc = '<desc>blocks %s. %s</desc>' % (blocks, K.esc(aria))
    i = svg.find('>', svg.find('<svg')) + 1
    return svg[:i] + desc + svg[i:]


def _field(x, y, label, value, w, size=11.5):
    """One labelled slot, label and value in the same block. Returns (markup, height).

    The label is inline rather than a separate column because every text node
    counts against the figure contract's node ceiling, and a plate that spends
    half its nodes on repeated labels has spent them badly.
    """
    lines = K.wrap(label + '  ' + value, size, w)
    p, _n = K.para(x, y + 11, label + '  ' + value, size, w)
    return p, max(1, len(lines)) * size * 1.35


def _row_height(fields, w, size=11.5, gap=3.0):
    h = 0.0
    for label, value in fields:
        lines = K.wrap(label + '  ' + value, size, w)
        h += max(1, len(lines)) * size * 1.35 + gap
    return h


def ch25_steps():
    """Six statutory steps as rows of five slots, and the code outside the chain.

    The campaign panel is a tall separate column and not a seventh row, because
    the model code has no section number and no statute: a page that lists it as
    a step has taught that a breach of it is an offence.
    """
    steps = [
        ('1', 'The roll', 'Preparing and revising the electoral roll for every constituency',
         'The electoral registration officer, with an appeal to the district magistrate and then '
         'to the chief electoral officer',
         'A published roll, one general roll per constituency and no separate electorate',
         'The qualification of a voter',
         'Act of 1950, ss 13A to 23', 'indigo'),
        ('2', 'Notification', 'The President or the Governor calls the election by notification',
         'The President for the House of the People, the Governor for a State Assembly',
         'The election is under way and the Commission must complete it',
         'It is the step that makes the rest compulsory',
         'Act of 1951, ss 14 and 15', 'indigo'),
        ('3', 'Nomination', 'A candidate files a nomination paper with one proposer who is an elector',
         'The candidate, and the returning officer who receives it',
         'A nomination on the list, and the deposit lodged: 25,000 rupees for the House of the '
         'People and 10,000 for an Assembly, half for a recognised party',
         'The deposit is what the forfeiture rule acts on',
         'Act of 1951, ss 33 and 34', 'green'),
        ('4', 'Scrutiny and withdrawal', 'The returning officer examines the papers and then allows '
         'withdrawal', 'The returning officer, and the candidate who may still withdraw',
         'The final list of contesting candidates, with the symbols allotted',
         'It is where a paper is rejected or a name comes off',
         'Act of 1951, ss 36 and 37', 'green'),
        ('5', 'The poll', 'Voters record a vote at a polling station on an electronic voting machine, '
         'with a paper audit trail', 'The presiding officer and the polling staff, watched by the '
         'observers appointed under s 20B', 'A sealed vote, and the audit trail a recount can read',
         'It is the only step where the voter acts', 'Rules of 1961, and s 20B', 'amber'),
        ('6', 'Count and declaration', 'Ballots are counted and the returning officer declares the '
         'result', 'The returning officer, with the counting supervisor and the observer present',
         'A returned candidate and a result that starts the 45 day clock for a petition',
         'The clock that ends the chapter is started here', 'Act of 1951, ss 64 and 66', 'amber'),
    ]
    x0, x1 = 28.0, 786.0
    fields_w = x1 - x0 - CHIP - NAME - 18
    y = 82.0
    body = []
    # header
    body.append(K.text(x0 + 4, y - 6, 'STEP  WHAT IT DOES, WHO ACTS, WHAT CAME OUT, AND WHY IT IS '
                       'ON THIS PAGE', 11.0, K.MUTE, True))
    rows = []
    for num, name, what, who, produced, why, cite, tone in steps:
        fields = [('WHAT', what), ('WHO ACTS', who), ('PRODUCED', produced), ('WHY HERE', why)]
        left = 18 + len(K.wrap(name, 12.5, NAME - 8)) * 16.9 + 6 \
            + len(K.wrap(cite, 11.0, NAME - 12)) * 14.9
        h = max(_row_height(fields, fields_w), left) + 2 * PAD
        rows.append((num, name, fields, cite, tone, y, h))
        y += h + 8
    chain_bottom = y - 8
    # the spine, drawn first so the boxes sit over it, with an arrow into each step
    body.append(K.line(x0 + CHIP / 2, rows[0][5] + 34, x0 + CHIP / 2, chain_bottom - 12, K.MUTE, 1.4,
                       arrow=True))
    for _num, _name, _f, _c, _t, ry, _h in rows[1:]:
        body.append(K.line(x0 + CHIP / 2 + 12, ry - 4, x0 + CHIP + 4, ry - 4, K.MUTE, 1.2,
                           arrow=True))
    for num, name, fields, cite, tone, ry, h in rows:
        body.append(K.rect(x0, ry, x1 - x0, h, K.TINT[tone], K.C[tone], 8, sw=1.2))
        cx = x0 + CHIP / 2
        body.append(f'<circle cx="{cx:.1f}" cy="{ry + 18:.1f}" r="11" fill="{K.C[tone]}"/>')
        body.append(K.text(cx, ry + 22, num, 11.5, '#fdfcf8', True, anchor='middle'))
        p, nl = K.para(x0 + CHIP + 10, ry + 18, name, 12.5, NAME - 8)
        body.append(p)
        p, _n = K.para(x0 + CHIP + 10, ry + 18 + nl * 16.9 + 6, cite, 11.0, NAME - 12, K.MUTE)
        body.append(p)
        fy = ry + PAD
        for label, value in fields:
            out, fh = _field(x0 + CHIP + NAME + 4, fy, label, value, fields_w)
            body.append(out)
            fy += fh + 3

    # the campaign panel, outside the chain, spanning rows two to five
    px0, px1 = 802.0, 952.0
    top = rows[1][5]
    bottom = rows[4][5] + rows[4][6]
    body.append(K.rect(px0, top, px1 - px0, bottom - top, K.TINT['crimson'], K.C['crimson'], 8,
                       dash='5 4', sw=1.4))
    body.append(K.text(px0 + 10, top + 20, 'OUTSIDE', 11.0, K.C['crimson'], True))
    body.append(K.text(px0 + 10, top + 34, 'THE CHAIN', 11.0, K.C['crimson'], True))
    panel = [
        ('WHAT', 'the model code of conduct, issued by the Commission and accepted by the parties'),
        ('WHO', 'the Election Commission, by Article 324 and consent; no statute names it'),
        ('PRODUCED', 'a campaign from the notification to the poll, observed and not enacted'),
        ('NUMBER', 'no section number and no penalty of its own'),
        ('WHY HERE', 'it covers rows 2 to 5 and it is not a step'),
    ]
    py = top + 42
    for label, value in panel:
        lines = K.wrap(label + '  ' + value, 11.0, px1 - px0 - 18)
        p, _n = K.para(px0 + 9, py + 10, label + '  ' + value, 11.0, px1 - px0 - 18, K.INK)
        body.append(p)
        py += max(1, len(lines)) * 15.0 + 7

    h = chain_bottom + 26
    svg = K.frame(h, '\n'.join(body),
                  'Six steps from the roll to the result, and the code that is not one of them',
                  'Six rows run from the electoral roll to the declaration of the result. Each row '
                  'names what the step does, who acts, what came out of it, why it is on this page '
                  'and the section that provides it. A dashed panel outside the chain carries the '
                  'model code of conduct, which covers rows two to five and is not a step.',
                  note='The chain is statutory. The roll is under the 1950 Act; then sections 14, 33, '
                       '34, 36, 37, 64 and 66 of the 1951 Act and the Conduct of Elections Rules, '
                       '1961. The model code has no section number because it is an instruction of '
                       'the Commission under Article 324, so a breach is met by the Commission and '
                       'by the ordinary law and not by the code. The 45 day clock for an election '
                       'petition starts at the last row.',
                  layout='flow',
                  attrs=' data-slots="WHAT, WHO, PRODUCED, WHY HERE" data-entries="6"')
    return ('Six steps and the panel outside them', svg,
            'Each step names the officer who acts and the thing that exists after it. The model '
            'code of conduct is not a seventh step: it covers the campaign and it has no section '
            'number.')


def ch25_state():
    """The State's counts, each with its instrument and its arithmetic.

    A count plate under the plate standard: THE NUMBER, WHAT IT COUNTS and THE
    ARITHMETIC LINE are mandatory, and the two commissions get a row each
    because the difference between them is the question the State paper asks.
    """
    rows = [
        ('230', 'seats in the Legislative Assembly', 'Fixed by the Delimitation Order of 2008',
         '35 plus 47 reserved is 82, so 148 seats are general', 'indigo'),
        ('35 and 47', 'reserved for the Scheduled Castes and the Scheduled Tribes',
         'Article 332, read with the same order', '47 of 230 is 20.4 per cent of the House',
         'green'),
        ('29', 'members sent to the House of the People', 'The same order, read with Article 81',
         '29 of 543 seats in the House', 'amber'),
        ('11', 'members sent to the Council of States', 'Article 80 and the Fourth Schedule',
         '11 of 233, and elected by the Assembly and not by the people', 'amber'),
        ('0', 'Legislative Councils in the State', 'Article 169, which the Assembly has never used',
         'A Council needs an Act of Parliament after an Assembly resolution', 'crimson'),
        ('2', 'commissions that run elections here',
         'The Election Commission under Article 324, the State Election Commission under 243K',
         'The second runs the panchayat and municipal polls and no other poll', 'crimson'),
    ]
    x0, x1 = 28.0, 952.0
    y = 84.0
    body = [K.text(x0 + 4, y - 8, 'NUMBER', 11.0, K.MUTE, True),
            K.text(x0 + 170, y - 8, 'WHAT IT COUNTS · THE INSTRUMENT · THE ARITHMETIC',
                   11.0, K.MUTE, True)]
    for num, what, inst, arith, tone in rows:
        inner = x1 - x0 - 200
        la = len(K.wrap('WHAT  ' + what, 11.5, inner))
        lb = len(K.wrap('INSTRUMENT  ' + inst, 11.0, inner))
        lc = len(K.wrap('ARITHMETIC  ' + arith, 11.0, inner))
        h = 12 + (la + lb + lc) * 15.6 + 12
        body.append(K.rect(x0, y, x1 - x0, h, K.TINT[tone], K.C[tone], 8, sw=1.2))
        body.append(K.text(x0 + 12, y + 22, num, 15.0, K.C[tone], True))
        ty = y + 22
        p, _n = K.para(x0 + 170, ty, 'WHAT  ' + what, 11.5, inner)
        body.append(p)
        ty += la * 15.6
        p, _n = K.para(x0 + 170, ty, 'INSTRUMENT  ' + inst, 11.0, inner, K.MUTE)
        body.append(p)
        ty += lb * 15.6
        p, _n = K.para(x0 + 170, ty, 'ARITHMETIC  ' + arith, 11.0, inner, K.INK)
        body.append(p)
        y += h + 8

    # the 2023 poll, marked because the pack could not open the results page
    y += 6
    p2023 = ('163 seats, 66 seats and a turnout of about 77 per cent are to verify as on 30 October '
             '2026: the pack records them and this tree cannot open the Commission results page '
             'they come from.')
    lines = len(K.wrap(p2023, 11.0, x1 - x0 - 24))
    ph = 52 + lines * 15.6 + 12
    body.append(K.rect(x0, y, x1 - x0, ph, K.TINT['slate'], K.C['slate'], 8, dash='5 4', sw=1.4))
    body.append(K.text(x0 + 12, y + 24, '17 NOVEMBER 2023, one phase for all 230 seats', 11.5,
                       K.C['slate'], True))
    p, _n = K.para(x0 + 12, y + 44, p2023, 11.0, x1 - x0 - 24, K.INK)
    body.append(p)
    y += ph

    # the plate ends on the conclusion, with the arrow that makes it one
    body, h = K.decides(body, y + 62,
                        'Two commissions run elections in this State, and the panchayat poll is not '
                        'the Election Commission of India\'s.', 'crimson')
    svg = K.frame(h, '\n'.join(body),
                  "Madhya Pradesh's counts, each with the instrument that gives it",
                  'Six counts of the State, each row giving the number, what it counts, the article '
                  'or order that provides it and the arithmetic that follows, then the poll of 17 '
                  'November 2023 marked to verify, and a closing line that separates the two '
                  'commissions.',
                  note='Three instruments give the three seat counts: the Delimitation Order of 2008 '
                       'gives 230, the same order with Article 81 gives 29, and the Fourth Schedule '
                       'gives 11. The State has no Legislative Council because Article 169 has never '
                       'been used here, and the panchayat polls belong to the State Election '
                       'Commission under Article 243K and not to the Election Commission.',
                  layout='bars', plate=True,
                  attrs=' data-slots="NUMBER, WHAT, INSTRUMENT, ARITHMETIC" data-entries="6"')
    return ("Madhya Pradesh's counts and the arithmetic", svg,
            'Six numbers, each with the instrument that provides it and the sum it implies, the '
            '2023 poll marked with the date on which the book last held its figures, and the '
            'difference between the two commissions closed with a line.')


def ch25_acts():
    """The two Acts, and the instrument drawn between them.

    The Act of 1950 builds the roll and the Act of 1951 builds the contest, and a
    reader who keeps one date for both loses the division the chapter rests on.
    The drawing is a before and after with the second Act in the gap, because
    that is the relation the two statutes carry.
    """
    before = ('THE ACT OF 1950: THE ROLL', [
        ('the roll is prepared and revised for every constituency, and the '
         'qualification of a voter is fixed by the Act', 'indigo'),
        ('the electoral registration officer, the district magistrate and the '
         'chief electoral officer are named', 'indigo'),
        ('no ground on which a candidate is disqualified, and no offence at '
         'the poll', 'crimson')])
    after = ('THE ACT OF 1951: THE CONTEST', [
        ('notification, nomination, scrutiny, withdrawal, the poll and the '
         'return of the election', 'green'),
        ('the corrupt practices in section 123, and the election petition in '
         'section 80 with its forty five day clock', 'green'),
        ('the disqualification in section 8, and the deposit that is forfeited '
         'when a candidate loses it', 'green')])
    act = ('The Representation of the People Act', '1951', 'gold')
    svg, h = K.delta(before, after, act,
                     'The two Acts of 1950 and 1951, and what each one built',
                     'The Act of 1950 builds the electoral roll and names the officers who keep it, '
                     'and it carries no ground of disqualification and no offence at the poll. The '
                     'Act of 1951 is drawn between the panels because it builds the contest: '
                     'notification, nomination, scrutiny, withdrawal, the poll and the return of the '
                     'election, the corrupt practices in section 123 with the election petition in '
                     'section 80, and the disqualification in section 8 with the forfeiture of the '
                     'deposit.',
                     note='The division of labour is the answer to a question that asks which Act '
                          'does what: a question about the roll is a question about 1950, and a '
                          'question about a candidate is a question about 1951.')
    return ('The two Acts of 1950 and 1951', svg,
            'The roll on the left, the contest on the right, and the Act of 1951 in the gap '
            'between them, with the corrupt practices and the disqualification it added.')


FIGS.update({"ch25-steps": ch25_steps, "ch25-state": ch25_state,
            "ch25-acts": ch25_acts})
