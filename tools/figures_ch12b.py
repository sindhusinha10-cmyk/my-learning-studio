"""Three plates for the money, the committees and the devices of Parliament.

The specifications are in section 11 of part-12 of the research pack: the budget as a
flow of six gates, the committee matrix, and the devices a member has. Every number
carries a block id in a <desc> element inside the drawing.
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


def ch12_budget():
    svg, _n = K.flow([
        ('Article 112(1): the annual statement', 'green'),
        ('Article 113: demands, House of the People only', 'amber'),
        ('the standing committee reports first', 'indigo'),
        ('the vote: cut or refuse, never increase', 'gold'),
        ('Rule 212: the guillotine', 'slate'),
        ('Article 114: the Appropriation Bill', 'crimson'),
    ], 'Six gates from the statement to the Fund, and each gate has an article',
        'The budget drawn as a corridor of six gates. Article 112(1) lays the annual financial '
        'statement before both Houses, with charged expenditure discussed and not voted. Article '
        '113 creates demands for grants in the House of the People alone. The departmentally '
        'related standing committee on that ministry reports before the demand is taken up. The '
        'demand may be refused or cut and never increased. Rule 212 guillotines the outstanding '
        'demands together. Article 114 carries the Appropriation Bill, assent and the lock on the '
        'Consolidated Fund.',
        note='Two side doors: Article 115 for a supplementary or excess grant, and Article '
             '116(1)(a) for a vote on account when the year begins before the grants are voted.')
    return ('Six gates, one corridor', _wrap(svg,
            'F-007 F-008 F-009 F-034 F-035 V-004 F-010 F-011 F-012',
            'The budget procedure from the annual statement to the Appropriation Act.'),
            'The money stage from Article 112 to Article 114, with the three cut motions, the '
            'guillotine, and the two side doors for a supplementary grant and a vote on account.')


def ch12_committees():
    svg, _n = K.bars('Nine committees, and the size a question asks for',
                     'members, with the House they come from',
                     [('Public Accounts, 22', 22, 'indigo'),
                      ('Estimates, 30', 30, 'amber'),
                      ('Public Undertakings, 22', 22, 'green'),
                      ('A standing committee, 31', 31, 'crimson'),
                      ('Business Advisory, 15', 15, 'gold'),
                      ('Rules, 15 in each House', 15, 'slate'),
                      ('Privileges, 15', 15, 'indigo'),
                      ('Absence of Members, 15', 15, 'amber')],
                     'The financial committees take 15 from the House and 7 from the Council of '
                     'States; a standing committee takes 21 and 10',
                     'A bar chart of nine committees by size: the Public Accounts Committee with 22 '
                     'members, 15 from the House of the People and 7 from the Council of States and '
                     'chaired by the opposition since 1967; the Estimates Committee with 30 members '
                     'all from the House of the People; the Committee on Public Undertakings with '
                     '22; a departmentally related standing committee with 31, of whom 21 are '
                     'nominated by the Speaker and 10 by the Chairman, for not more than one year; '
                     'and the Business Advisory, Rules, Privileges and Absence of Members '
                     'committees at 15 each.',
                     note='Twenty four standing committees, 16 serviced by the Lok Sabha '
                          'secretariat and 8 by the Rajya Sabha secretariat, and a Minister may '
                          'not sit on any of them.')
    return ('Nine committees, and their sizes', _wrap(svg,
            'F-014 F-015 F-016 F-017 F-018 F-019 F-020 F-021 F-036',
            'The committee sizes against the House each draws its members from.'),
            'Nine committees by membership, with the three financial committees, the twenty four '
            'standing committees and the four House committees.')


def ch12_devices():
    svg, _n = K.ladder([
        ('Rule 32', 'Question Hour', 'the first hour, information and not a decision', 'green'),
        ('no rule', 'Zero Hour', 'no rule, no guarantee, and no vote', 'slate'),
        ('Rule 56', 'adjournment motion', 'needs 50 members, and carries censure', 'amber'),
        ('Rule 184', 'censure motion', 'disapproves of a policy, removes nobody', 'gold'),
        ('Rule 197', 'calling attention', 'a Minister explains, and nothing is voted', 'indigo'),
        ('Rule 198', 'no confidence', 'needs 50 members, and removes a government', 'crimson'),
    ], 'Six devices, five rules, and the one that can end a government',
        'A ladder of six devices a member has. Question Hour under Rule 32 runs for the first '
        'hour and extracts information. Zero Hour has no rule and no guarantee. An adjournment '
        'motion under Rule 56 needs 50 members and carries censure. A censure motion under Rule '
        '184 disapproves of a policy and removes nobody. A calling attention motion under Rule '
        '197 asks a Minister to explain. Only the no confidence motion under Rule 198, with 50 '
        'members, carries the consequence of resignation.',
        note='Two more sit below the ladder and produce no vote at all: the half an hour '
             'discussion under Rule 55 after three days notice, and the short duration '
             'discussion under Rule 193, capped at two and a half hours.')
    return ('Six devices, one consequence', _wrap(svg,
            'F-044 F-045 F-054 J-002',
            'The devices a member has, from Question Hour to the no confidence motion.'),
            'Six parliamentary devices with the rule and the members each needs, and the one '
            'that can remove a government.')


FIGS.update({
    'ch12-budget': ch12_budget,
    'ch12-committees': ch12_committees,
    'ch12-devices': ch12_devices,
})
