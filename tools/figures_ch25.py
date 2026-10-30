"""Drawings for chapter 25, Elections and the Representation of the People Acts.

One drawing, because the plan allows three and the round only claims one: the six
statutory steps from the roll to the result, with the model code of conduct drawn
outside the chain. Every number and every section number is carried by a block of
part 19, and the block ids travel inside the drawing as a <desc> element, because
an XML comment cannot hold a double hyphen.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import figkit as K

FIGS = {}


def _wrap(svg, blocks, aria):
    desc = '<desc>blocks %s. %s</desc>' % (blocks, K.esc(aria))
    i = svg.find('>', svg.find('<svg')) + 1
    return svg[:i] + desc + svg[i:]


def ch25_steps():
    """Six statutory steps, and the one instrument that is not a step.

    The whole point of the drawing is the bracket: the model code of conduct
    covers the campaign from the notification to the poll and it is not a seventh
    box, because it has no section number and no statute. A page that lists it as
    a step teaches that a breach of the code is an offence, which is not what the
    law says.
    """
    steps = [
        ('1', 'The roll', '1950 Act, ss 13A to 23', 'indigo'),
        ('2', 'Notification', '1951 Act, s 14', 'indigo'),
        ('3', 'Nomination', 's 33, one proposer', 'green'),
        ('4', 'Scrutiny, then withdrawal', 'ss 36 and 37', 'green'),
        ('5', 'The poll', 'Rules, 1961', 'amber'),
        ('6', 'Count and result', 'ss 64 and 66', 'amber'),
    ]
    n = len(steps)
    gap = 15.0
    left = 44.0
    bw = (K.W - 2 * left - gap * (n - 1)) / n
    y0 = 96.0
    # A box has to hold its own caption, so the height is measured from the two
    # wrapped strings before anything is drawn: the name above, the citation below.
    bh = 0.0
    for _num, name, cite, _tone in steps:
        nl = len(K.wrap(name, 12.0, bw - 22))
        cl = len(K.wrap(cite, 11.0, bw - 22))
        bh = max(bh, 30 + nl * 16.0 + 8 + cl * 15.0 + 12)
    body = []
    for i, (num, name, cite, tone) in enumerate(steps):
        x = left + i * (bw + gap)
        body.append(K.rect(x, y0, bw, bh, K.TINT[tone], K.C[tone], 8, sw=1.2))
        body.append(K.text(x + 11, y0 + 21, num, 11.5, K.C[tone], True))
        p, nl = K.para(x + 11, y0 + 41, name, 12.0, bw - 22)
        body.append(p)
        p, _cl = K.para(x + 11, y0 + 41 + nl * 16.0 + 12, cite, 11.0, bw - 22, K.MUTE)
        body.append(p)
        if i < n - 1:
            body.append(K.line(x + bw, y0 + bh / 2, x + bw + gap - 3, y0 + bh / 2,
                               K.MUTE, 1.5, arrow=True))

    # The bracket, under boxes two to five and under nothing else, because the
    # code covers the campaign and not the roll, the scrutiny or the count.
    yb = y0 + bh + 26
    x1 = left + 1 * (bw + gap) + 6
    x2 = left + 4 * (bw + gap) + bw - 6
    body.append(K.path(f'M {x1:.1f} {yb - 8:.1f} L {x1:.1f} {yb:.1f} '
                       f'L {x2:.1f} {yb:.1f} L {x2:.1f} {yb - 8:.1f}',
                       K.C['crimson'], 1.6))
    body.append(K.text((x1 + x2) / 2, yb + 20,
                       'The model code of conduct covers this stretch, and it is not a step',
                       11.5, K.C['crimson'], True, anchor='middle'))
    body.append(K.text((x1 + x2) / 2, yb + 38,
                       'no section number, no statute, no penalty of its own',
                       11.0, K.MUTE, anchor='middle'))

    h = yb + 96
    svg = K.frame(h, '\n'.join(body),
                  'Six steps from the roll to the result, and the code that is not one of them',
                  'Six boxes run left to right from the electoral roll to the declaration of the '
                  'result, each carrying its section number, and a bracket beneath the middle four '
                  'boxes marks the campaign, where the model code of conduct applies without being '
                  'a step in the statute.',
                  note='The chain is statutory: the roll under the 1950 Act, then sections 14, 33, '
                       '36, 37, 64 and 66 of the 1951 Act and the Conduct of Elections Rules, 1961. '
                       'The model code has no section number because it is an instruction of the '
                       'Commission under Article 324, accepted by the parties, so a breach of it is '
                       'met through the Commission and through the ordinary law and not through the '
                       'code itself. The 45 day clock for an election petition runs from the '
                       'declaration in the last box.',
                  layout='flow')
    return ('Six steps and one bracket', svg,
            'The model code of conduct is not a seventh step. It covers the campaign from the '
            'notification to the poll, it rests on Article 324 and on the consent of the parties, '
            'and the page that lists it as a step has taught that a breach of it is an offence.')


FIGS.update({'ch25-steps': ch25_steps})
