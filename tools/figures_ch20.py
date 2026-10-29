"""Drawings for chapter 20, local government.

Every number inside a drawing is carried by a block in part-17, part-20 or
part-21, and the block ids are written into the drawing as a <desc> element so
that the trace from picture to research survives the build. An XML comment
cannot hold a double hyphen, which is why the trace is a desc and not a comment.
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


def ch20_tiers():
    """The three tiers, and the body that is not a tier."""
    svg, _n = K.tree(
        ('Part IX\nof the Constitution', 'indigo'),
        [('Article 243B: three levels in every State',
          ['Village level: the gram panchayat',
           'Intermediate level: the panchayat samiti',
           'District level: the zila panchayat'], 'green'),
         ('The proviso: a State under 20 lakh may skip the middle',
          ['Article 243B proviso',
           'Goa and Sikkim run two tiers',
           'A Union territory may do the same'], 'amber'),
         ('Article 243A: the gram sabha, which is not a tier',
          ['All voters registered in the village',
           'No election of its own',
           'Powers that the State legislature confers'], 'crimson')],
        'Three tiers and one body that is not a tier',
        'A tree of Part IX: Article 243B requires panchayats at the village, intermediate '
        'and district levels, the proviso lets a State with a population not exceeding 20 '
        'lakh skip the intermediate level, and Article 243A creates the gram sabha, which '
        'consists of all registered voters and is therefore not one of the three tiers.',
        note='The commonest error on this page is a drawing of four tiers. The gram sabha '
             'sits beside the three, not under them.')
    return ('Three tiers, and the body that is not one',
            _wrap(svg, 'F-003 F-004 V-001 X-002',
                  'The structure of Part IX: three tiers, the 20 lakh proviso, and the gram sabha.'),
            'Part IX in one drawing: three elected tiers, a proviso that removes the middle '
            'one in a small State, and a village assembly that is not a tier at all.')


def ch20_clocks():
    """The five clocks that Part IX starts."""
    svg, _n = K.flow(
        [('Term: 5 years from the first meeting', 'indigo'),
         ('Election before the term ends', 'green'),
         ('Dissolution: new body in 6 months', 'amber'),
         ('Commission: a Finance Commission each 5 years', 'gold'),
         ('Roll and poll: the State Election Commission', 'crimson')],
        'Five clocks that a State cannot stop',
        'A flow of the five clocks in Part IX: a panchayat holds office for five years from '
        'its first meeting under Article 243E, the election must be held before the term '
        'ends, a dissolved panchayat must be replaced within six months, Article 243I '
        'requires a Finance Commission every five years, and Article 243K hands the roll '
        'and the poll to a State Election Commission.',
        note='Bhanumati v. State of Uttar Pradesh held that Article 243E is mandatory, so '
             'none of these clocks can be paused by an ordinance.')
    return ('Five clocks, and none of them may be paused',
            _wrap(svg, 'F-006 V-002 J-001 F-008 F-009',
                  'The five clocks of Part IX: term, election, dissolution, finance and poll.'),
            'Every clock in Part IX in one line: five years, an election before the end, six '
            'months after a dissolution, a Finance Commission every five years, and a '
            'commissioner who conducts the poll.')


def ch20_schedules():
    """The two schedules, by size."""
    svg, _n = K.bars(
        'Two schedules, and the difference of eleven entries',
        'subjects entrusted, Eleventh Schedule against Twelfth Schedule',
        [('Eleventh: panchayats, Article 243G', 29, 'green'),
         ('Twelfth: municipalities, Article 243W', 18, 'indigo')],
        'A village is entrusted with 29 subjects and a town with 18',
        'A bar chart of the two schedules: the Eleventh Schedule lists 29 subjects for '
        'panchayats under Article 243G, and the Twelfth Schedule lists 18 subjects for '
        'municipalities under Article 243W.',
        note='Agriculture, land improvement and drinking water are village subjects. Fire '
             'services, urban forestry and slum improvement are town subjects.')
    return ('Twenty nine against eighteen',
            _wrap(svg, 'F-007 F-014',
                  'The Eleventh Schedule at 29 subjects and the Twelfth at 18.'),
            'The two lists of subjects side by side, 29 for the panchayat and 18 for the '
            'municipality, which is the arithmetic of what a village does that a town does not.')


def ch20_mp():
    """Madhya Pradesh, in five dated beats."""
    svg, _n = K.timeline(
        [('1993', 'The State Act gives effect to Part IX', 'indigo'),
         ('26 January 2001', 'Gram Swaraj: powers to the gram sabha', 'green'),
         ('2022', 'Three phase poll: 52 zila, 313 janpad', 'amber'),
         ('8 November 2024', 'The national count, with the State inside it', 'gold'),
         ('September 2026', 'The dashboard moves, so the date is printed', 'crimson')],
        'Madhya Pradesh in five beats, and one number that moves',
        'A timeline of local government in Madhya Pradesh: the 1993 State Act, the Gram '
        'Swaraj provisions in force on 26 January 2001, the three phase election of 2022 '
        'for 52 zila panchayats, 313 janpad panchayats, 22,921 sarpanch posts and 3,63,726 '
        'panch posts, the national count of 8 November 2024, and the September 2026 '
        'dashboard that changes three of its figures.',
        note='The janpad count of 313 has been stable for more than a decade; the gram '
             'panchayat count is quoted as 22,824, 22,931 and 23,012 in different documents.')
    return ('The State in five beats',
            _wrap(svg, 'M-001 M-002 M-003 F-016 F-017',
                  'Local government in Madhya Pradesh from the 1993 Act to September 2026.'),
            'Madhya Pradesh from its 1993 Act through Gram Swaraj to the 2022 poll, with the '
            'two national counts and the reason the gram panchayat figure is never printed '
            'without a date.')





def ch20_counts():
    """The country's local bodies, with the date printed beside them."""
    svg, _n = K.stat(
        [('2,62,574', 'panchayats', 'Gram, block and district, as on 8 November 2024', 'green'),
         ('31.88 lakh', 'elected members', 'Of whom 13.79 lakh, about 43 per cent, are women', 'amber'),
         ('4,979', 'urban local bodies', 'Of which 253 are municipal corporations', 'indigo'),
         ('313', 'janpad panchayats', 'Madhya Pradesh, stable for more than a decade', 'crimson')],
        'Four numbers, and every one of them carries a date',
        'A panel of four numbers: 2,62,574 panchayats as on 8 November 2024, 31.88 lakh elected members of '
        'whom 13.79 lakh are women, 4,979 urban local bodies of which 253 are municipal corporations, and '
        'the 313 janpad panchayats of Madhya Pradesh.',
        note='The national numbers move with a notification; the State janpad count has not moved in more '
             'than a decade. That difference is the reason the page prints one with a date and one plainly.')
    return ('Four numbers, four dates',
            _wrap(svg, 'F-016 F-017 C-002 M-001',
                  'The national and State counts of local bodies.'),
            'The counts a reader should quote, each with the date that makes it true.')


def ch20_pesa():
    """Four consents, and the section that grants them."""
    svg, _n = K.flow(
        [('Land acquisition: consult first', 'indigo'),
         ('Rehabilitation of the displaced', 'green'),
         ('A mining lease for minor minerals', 'amber'),
         ('Alienation of land in a Scheduled Area', 'gold'),
         ('Minor water bodies: section 4(m)', 'crimson')],
        'Five powers that a State statute cannot take away',
        'A flow of the PESA powers: under section 4 of the 1996 Act the gram sabha of a Scheduled Area must '
        'be consulted before land acquisition, before the rehabilitation of displaced persons, before the '
        'grant of a mining lease for minor minerals and before the alienation of land, and section 4(m) '
        'makes it competent to manage minor water bodies.',
        note='Article 243M exempts the Fifth Schedule areas from Part IX, so these powers come from '
             'Parliament and not from the State legislature.')
    return ('The one gram sabha that can refuse',
            _wrap(svg, 'F-011 F-012 J-003',
                  'The PESA consents of section 4.'),
            'The four consents and the water body power that make a Scheduled Area gram sabha the strongest '
            'village assembly in India.')


FIGS.update({
    'ch20-tiers': ch20_tiers,
    'ch20-clocks': ch20_clocks,
    'ch20-schedules': ch20_schedules,
    'ch20-mp': ch20_mp,
    'ch20-counts': ch20_counts,
    'ch20-pesa': ch20_pesa,
})
