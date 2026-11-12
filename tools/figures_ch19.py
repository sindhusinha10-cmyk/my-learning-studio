"""Drawings for chapter 19, inter state relations.

Every plate follows the specification in section 11 of part-16 or part-20 of the
research pack, and every number inside it is carried by a block. The block ids are
written into the drawing as a <desc> element, because an XML comment may not carry
a double hyphen.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import figkit as K

FIGS = {}


def _wrap(svg, blocks, aria):
    """Put the block trace and the description inside the drawing."""
    desc = '<desc>blocks %s. %s</desc>' % (blocks, K.esc(aria))
    i = svg.find('>', svg.find('<svg')) + 1
    return svg[:i] + desc + svg[i:]


def ch19_water():
    svg, _n = K.timeline([
        ('1956', 'The Act: a tribunal within one year of a State request', 'indigo'),
        ('1969', 'Krishna, Godavari and Narmada tribunals in one year', 'amber'),
        ('1990', 'The Cauvery tribunal, 2 June', 'green'),
        ('2007', 'The final award of 5 February', 'gold'),
        ('2013', 'Notified on 19 February, six years later', 'crimson'),
        ('2018', 'The Court rewrites the shares on 16 February', 'slate'),
    ], 'Six dates, and the six years the award waited for a Gazette',
        'A timeline of the inter state river water disputes: the Act of 1956, the three '
        'tribunals of 1969, the Cauvery tribunal of 2 June 1990, its final award of 5 '
        'February 2007, the notification of that award on 19 February 2013, and the '
        'modification of the shares by the Supreme Court on 16 February 2018.',
        note='The gap between the award and its notification is the point of the plate: a '
             'tribunal decides, and the award does nothing until it is published.')
    return ('Six dates in the water line', _wrap(svg, 'F-037 F-039 F-040 F-041 C-005',
            'Timeline of the water disputes tribunals and the Cauvery award.'),
            'The water dispute line from the Act of 1956 to the award of 2018, with the six '
            'year gap between the award and its notification.')


def ch19_shares():
    svg, _n = K.bars('One award, four shares, and the figure the Court changed',
                     'thousand million cubic feet, 2007 award, with the 2018 figure beside it',
                     [('Tamil Nadu, 2007', 419, 'indigo'),
                      ('Tamil Nadu, 2018', 404, 'slate'),
                      ('Karnataka, 2007', 270, 'amber'),
                      ('Karnataka, 2018', 285, 'green'),
                      ('Kerala', 30, 'gold'),
                      ('Puducherry', 7, 'crimson')],
                     'The dependable yield is 740, and the four shares add to 726 with 14 '
                     'left for the environment and inevitable losses',
                     'A bar chart of the Cauvery shares: the dependable yield of the basin in a '
                     'normal year is 740 thousand million cubic feet, allocated in the award of '
                     '5 February 2007 as 419 to Tamil Nadu, 270 to Karnataka, 30 to Kerala and 7 '
                     'to Puducherry, with 14 left for the environment, and modified by the '
                     'Supreme Court on 16 February 2018 to 404.25 for Tamil Nadu and 284.75 for '
                     'Karnataka, with Kerala and Puducherry unchanged.',
                     note='Print the 2007 figure and the 2018 figure together. A page that '
                          'gives only one of them is a page that has not read the second case.')
    return ('The shares, before and after the Court', _wrap(svg, 'F-040 F-041 J-006',
            'The Cauvery allocation of 2007 and the modification of 2018.'),
            'The Cauvery shares of 2007 and the modified shares of 2018, with the yield and '
            'the environmental reserve.')


def ch19_councils():
    svg, _n = K.tree(('Two institutions, and the statute behind each', 'indigo'), [
        ('Article 263, a Council by order', ['the Inter State Council, by Presidential order '
                                             'of 28 May 1990',
                                             'chaired by the Prime Minister, all Chief '
                                             'Ministers and 6 Union Ministers',
                                             'eleven plenaries since 1990, the eleventh on 16 '
                                             'July 2016',
                                             'a standing committee of 1996 that meets instead'],
         'green'),
        ('Statute, five Councils by Act', ['the Zonal Councils, sections 15 to 22 of the '
                                           'States Reorganisation Act 1956',
                                           'Northern, Central, Eastern, Western and Southern',
                                           'chaired by a Union Minister, the Home Minister '
                                           'nominated for all five',
                                           'the North Eastern Council, a 1971 Act, is not one '
                                           'of the five'],
         'amber'),
    ], 'One body by article, five by statute, and one that is neither',
        'A tree of the coordination bodies: on one side the Inter State Council under Article '
        '263, established by Presidential order on 28 May 1990, chaired by the Prime Minister '
        'with all Chief Ministers and six Union Ministers, which has held eleven plenary '
        'meetings, the eleventh on 16 July 2016, with a standing committee set up in 1996. On '
        'the other side the five Zonal Councils created by sections 15 to 22 of the States '
        'Reorganisation Act 1956, each chaired by a Union Minister, and the North Eastern '
        'Council which is a 1971 statute and not one of the five.',
        note='A question that calls a Zonal Council a constitutional body is a trap: five '
             'are statutory, one is by article, and the North Eastern Council belongs to '
             'neither group.')
    return ('One by article, five by statute', _wrap(svg, 'F-043 F-044 F-045 F-046 F-048 F-050 C-004',
            'The Inter State Council and the Zonal Councils side by side.'),
            'The Article 263 Council against the five statutory Zonal Councils, with the North '
            'Eastern Council placed outside both.')


def ch19_mp():
    svg, _n = K.stack([
        ('the river', 'the Narmada tribunal of 1969, four States as parties, an award in '
         'December 1979', 'indigo'),
        ('the boundary', 'settled by the Acts of 1956 and 2000, and neither is a live dispute',
         'green'),
        ('the Council', 'the twenty fifth Central Zonal Council, Varanasi, 24 June 2025',
         'amber'),
    ], 'Three questions, three forums, and one State in the middle',
        'The Madhya Pradesh station drawn in three layers: the Narmada tribunal of 1969, with '
        'Madhya Pradesh, Gujarat, Maharashtra and Rajasthan as parties and an award in December '
        '1979; the two boundary settlements by the Acts of 1956 and 2000, neither of them a '
        'live dispute; and the twenty fifth Central Zonal Council at Varanasi on 24 June 2025.',
        note='The State has a tribunal, two settled boundaries and a Council seat. It does not '
             'have a boundary litigation, and the page says so.')
    return ('The State, in three forums', _wrap(svg, 'M-003 F-019 C-006',
            'The Narmada tribunal, the two boundary Acts and the Zonal Council.'),
            'Madhya Pradesh in three institutions: the Narmada tribunal, the boundary '
            'settlements of 1956 and 2000, and the Central Zonal Council.')


FIGS.update({
    'ch19-water': ch19_water,
    'ch19-shares': ch19_shares,
    'ch19-councils': ch19_councils,
    'ch19-mp': ch19_mp,
})
