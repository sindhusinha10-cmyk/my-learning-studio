"""Drawings for chapter 21, Union territories and the Scheduled and Tribal Areas.

Every number is carried by a block of part 17, part 20 or part 21, and the block ids
travel inside the drawing as a <desc> element. An XML comment cannot hold a double
hyphen, which is why the trace is a desc.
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


def ch21_territories():
    """Eight territories, and the three that have a House."""
    svg, _n = K.tree(
        ('Article 239\none office, eight territories', 'indigo'),
        [('The three with a legislature',
          ['Delhi: 70 seats, Articles 239AA and 239AB',
           'Puducherry: 30 seats',
           'Jammu and Kashmir: 90 seats, the Act of 2019'], 'green'),
         ('The five without one',
          ['Chandigarh, Ladakh, Dadra and Nagar Haveli',
           'Daman and Diu, Lakshadweep, Andaman and Nicobar',
           'Each governed by a regulation or an Act'], 'amber'),
         ('The one office they share',
          ['An Administrator designated by the President',
           'An agent of the President, not a head',
           'Article 239, first sentence'], 'crimson')],
        'One article, eight territories, three assemblies',
        'A tree of the Union territories: Article 239 makes every territory an '
        'administration of the President acting through an Administrator, eight territories '
        'exist, and only three of them have a legislature, Delhi with 70 seats, Puducherry '
        'with 30 and Jammu and Kashmir with 90 under the Act of 2019.',
        note='The office is the same in all eight. What differs is whether the territory has '
             'a House, and Delhi is the only one where the House has a Council of Ministers '
             'with a constitutional clause of its own.')
    return ('Eight territories, three Houses',
            _wrap(svg, 'F-018 F-019 F-020',
                  'The Union territories, their three legislatures and the single office of '
                  'Administrator.'),
            'Article 239 in one drawing: one office of Administrator across eight territories '
            'and three of them with an assembly of their own.')


def ch21_delhi():
    """The Delhi architecture, from the amendment to the statute of 2023."""
    svg, _n = K.flow(
        [('1991: Articles 239AA and 239AB', 'indigo'),
         ('70 seats, 7 ministers, 3 subjects withheld', 'green'),
         ('2018: the Lieutenant Governor must advise', 'amber'),
         ('20 July 2023: the services question referred', 'gold'),
         ('11 August 2023: the Authority for services', 'crimson')],
        'Delhi in five steps, and one question still under reference',
        'A flow of the Delhi settlement: the Sixty-ninth Amendment of 1991 inserted Articles '
        '239AA and 239AB, the Assembly has 70 seats and the Council of Ministers not more '
        'than 10 per cent of its strength, public order, police and land are withheld by '
        'Article 239AA(3)(a), the 2018 Constitution Bench held that the Lieutenant Governor '
        'must act on aid and advice, the services question was referred to a five judge bench '
        'on 20 July 2023, and the Amendment Act of 11 August 2023 created the National '
        'Capital Civil Service Authority.',
        note='A page that states the law on Delhi services as settled has stated something '
             'that was under reference when the statute was passed.')
    return ('Delhi, in five steps',
            _wrap(svg, 'F-020 F-021 V-004 J-004 J-005 C-003 X-003',
                  'The Delhi architecture from the amendment of 1991 to the statute of 2023.'),
            'The whole Delhi argument on one line: an assembly with three subjects withheld, a '
            'Lieutenant Governor read down in 2018, and a statute of 2023 that moved services '
            'to an authority chaired by the Chief Minister.')


def ch21_instruments():
    """Three instruments that can govern a territory."""
    svg, _n = K.stack(
        [('An Act of Parliament', 'the ordinary route, and the route for Jammu and Kashmir', 'indigo'),
         ('A regulation of the President', 'Article 240, for five territories and certain named areas', 'amber'),
         ('An ordinance of the Administrator', 'Article 239B, when the territory has a House and it is not sitting', 'crimson')],
        'Three instruments, and the one that needs a House',
        'A stack of the three instruments that can govern a Union territory: an Act of '
        'Parliament, a regulation of the President under Article 240 for five territories, '
        'and an ordinance of the Administrator under Article 239B when a territory with a '
        'legislature is not in session. Article 241 then allows Parliament to constitute a '
        'High Court for a territory.',
        note='Article 241 gives three territories their own High Courts, Delhi, Jammu and '
             'Kashmir and Ladakh, and leaves the Andaman and Nicobar Islands inside the '
             'Calcutta High Court.')
    return ('Three instruments, and a fourth article',
            _wrap(svg, 'F-022 F-023',
                  'The instruments of Union territory government and Article 241.'),
            'An Act, a regulation or an ordinance, with the High Court of Article 241 standing '
            'over all three.')


def ch21_sixth():
    """Ten councils in four States."""
    svg, _n = K.bars(
        'Ten councils, four States, and no fifth State yet',
        'autonomous district councils under the Sixth Schedule',
        [('Assam, including Bodoland', 3, 'green'),
         ('Meghalaya: Khasi, Garo and Jaintia', 3, 'amber'),
         ('Mizoram: Chakma, Lai and Mara', 3, 'indigo'),
         ('Tripura: the tribal areas council', 1, 'crimson')],
        'Ten in all, three to a State and one to Tripura',
        'A bar chart of the ten autonomous district councils under the Sixth Schedule: three '
        'in Assam, three in Meghalaya, three in Mizoram and one in Tripura, with a district '
        'council of not more than 30 members under paragraph 2 and a term of five years.',
        note='Ladakh has asked since 2019 and has had two rounds of talks. Until a '
             'notification comes, the schedule applies to four States and not five.')
    return ('Ten councils, and the State that is not in the list',
            _wrap(svg, 'F-027 F-028 F-029 C-004 M-006',
                  'The ten Sixth Schedule councils by State.'),
            'The Sixth Schedule counted: ten councils across four States, and Ladakh outside '
            'the table after two rounds of talks.')


def ch21_mp():
    """Madhya Pradesh, in four numbers."""
    svg, _n = K.stat(
        [('21.1', 'per cent', 'Scheduled Tribes of a population of 7,26,26,809 in 2011', 'green'),
         ('1,53,16,784', 'people', 'The largest tribal population of any State by number', 'amber'),
         ('3', 'tribes', 'Baiga, Bharia and Sahariya, the particularly vulnerable groups', 'indigo'),
         ('0', 'councils', 'No Sixth Schedule area and no autonomous district council', 'crimson')],
        'The State in four numbers, and the zero that matters',
        'A panel of four numbers for Madhya Pradesh: 21.1 per cent Scheduled Tribes of a '
        'population of 7,26,26,809 in the 2011 Census, 1,53,16,784 people, three particularly '
        'vulnerable tribal groups, the Baiga, the Bharia and the Sahariya, and zero Sixth '
        'Schedule councils, because the schedule runs only in four north eastern States.',
        note='The zero is the examinable figure. A question about an autonomous district '
             'council in Madhya Pradesh is a question about a body the State does not have.')
    return ('The State, and the zero that matters',
            _wrap(svg, 'M-004 M-005 M-006 F-021',
                  'Madhya Pradesh in the Fifth Schedule and outside the Sixth.'),
            'Madhya Pradesh under the Fifth Schedule, with three vulnerable tribes and not one '
            'council under the Sixth.')


FIGS.update({
    'ch21-territories': ch21_territories,
    'ch21-delhi': ch21_delhi,
    'ch21-instruments': ch21_instruments,
    'ch21-sixth': ch21_sixth,
    'ch21-mp': ch21_mp,
})
