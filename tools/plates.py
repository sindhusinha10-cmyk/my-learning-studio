#!/usr/bin/env python3
"""Scene plates: a generated picture, the people marked on it, and three facts.

A plate is not an illustration with a caption. It is a claim in four parts:

    the picture      what the place and the action looked like
    the pins         who was there, and in what office
    the caption      what the plate is of, in one line
    the fact strip   what happened, why it happened, what followed

Pins are placed as percentages of the picture, so the same plate works at any
width. A pin that names a person names the office in the same line, because a
name alone teaches nothing and an office alone is a category.

The pictures are reconstructions. Nothing inside a picture carries a date, a
number or a name: those live in the pins and the strip, where they can be
corrected without redrawing the scene.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
IMGDIR = os.path.join(HERE, '..', 'polity', 'assets', 'img')


def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


# key: (file stem, alt text, caption, pins, facts)
# pins: (x %, y %, 'Name · office')
PLATES = {
    'Plassey': (
        '01-s01-plassey.webp',
        'Company sepoys advancing behind an earthwork at Plassey, Mughal cavalry in the middle '
        'distance, smoke and a low sky',
        'Plassey, 23 June 1757: a battle won before it was fought, because the commander of the '
        'opposing army had already changed sides',
        [(30, 66, 'Company sepoys · two battalions of the Madras and Bombay line, behind the '
                  'earthwork'),
         (61, 50, 'Robert Clive · Colonel, East India Company, commanding'),
         (80, 51, 'Mughal cavalry · the army of Siraj ud Daula, much of it standing off')],
        ('Clive’s 3,000 men met a force of about 50,000 and won in a few hours.',
         'Mir Jafar, the Nawab’s commander, had agreed not to fight; the battle ratified a '
         'bargain rather than deciding a contest.',
         'The Company became the revenue power of Bengal, and the diwani followed in 1765.')),
    'Commons 1772': (
        '01-s02-commons-1772.webp',
        'The House of Commons in committee in 1772, members in Georgian dress around a table of '
        'papers and ledgers',
        'Westminster, 1772: the House in committee on the Company’s affairs, the first time '
        'Parliament examined the accounts of a government it did not appoint',
        [(49, 45, 'The committee table · the ledgers of the Company, laid before the House'),
         (63, 31, 'A member speaking · the debate that produced the Regulating Act'),
         (86, 20, 'The gallery · proprietors and Company agents watching their charter')],
        ('The Commons examined the Company’s revenue, debts and patronage over two sessions.',
         'A dividend had been promised on a treasury that a famine and a war had emptied.',
         'The Regulating Act of 1773: a loan, a Governor-General in council, and a Supreme Court.')),
    'Buxar 1764': (
        '01-s03-buxar-1764.webp',
        'Company infantry in two lines behind an earthwork with a field gun, Mughal cavalry and an '
        'elephant with a howdah in the distance',
        'Buxar, 22 October 1764: the battle that made the Company the power in the north, and the '
        'diwani of Bengal a year later',
        [(22, 62, 'Company infantry · the Bengal brigade, in line behind the earthwork'),
         (40, 58, 'Artillery · six field guns, the advantage the Company never lost'),
         (68, 44, 'Mughal cavalry and the elephant · the army of Shuja ud Daula, Nawab of Awadh')],
        ('Major Hector Munro defeated the combined armies of Mir Qasim, Shuja ud Daula and the '
         'emperor Shah Alam II.',
         'The three allies wanted Bengal back; the Company wanted the revenue of Bengal legalised.',
         'The treaty of Allahabad, 1765: the diwani to the Company, and the emperor a pensioner.')),
    'Nandakumar 1775': (
        '01-s04-nandakumar-1775.webp',
        'A colonial courtroom in Calcutta: four judges on a raised bench, an Indian nobleman in the '
        'dock, clerks and a crowded room',
        'Calcutta, 1775: the Supreme Court tries a zamindar, and two governments discover that both '
        'of them claim to be sovereign',
        [(51, 34, 'The bench · Chief Justice Elijah Impey and three judges of the Supreme Court'),
         (28, 52, 'Raja Nandakumar · the accused, charged with forgery'),
         (74, 44, 'Counsel and clerks · the Court’s officers, and the Governor-General’s '
                  'watching friends')],
        ('Nandakumar was convicted and hanged, in a trial the council could neither stop nor '
         'review.',
         'The Court held a charter jurisdiction over the inhabitants of Calcutta; the council held '
         'that government was its own.',
         'The Amending Act of 1781 cut the Court back and gave the council an appeal.')),
    'Hastings 1788': (
        '01-s05-hastings-1788.webp',
        'Westminster Hall during the impeachment: peers in tiers, managers at a table, the accused '
        'standing alone in the centre, galleries above',
        'Westminster Hall, 1788: the Commons impeaches a Governor-General for the government of a '
        'country Parliament had not governed',
        [(50, 52, 'Warren Hastings · the accused, at the bar of the House of Lords'),
         (28, 44, 'The managers · Burke, Fox and Sheridan, prosecuting for the Commons'),
         (72, 40, 'The peers · the court, and the constituency that would not convict')],
        ('The trial ran from 1788 to 1795 and ended in acquittal on every charge.',
         'The Commons argued that power over another people is answerable at home; the Lords would '
         'not try policy.',
         'The doctrine outlived the verdict: a Secretary of State answerable to Parliament, in 1858.')),
    'Meerut 1857': (
        '01-s06-meerut-1857.webp',
        'A cantonment parade ground at dusk: sepoys breaking formation, a mounted officer, a burning '
        'bungalow with smoke, camp followers in the distance',
        'Meerut, 10 May 1857: eighty five men are shackled, the regiment rises, and a revolt without '
        'a commander begins',
        [(44, 56, 'The 3rd Bengal Light Cavalry · the regiment that rose first'),
         (63, 52, 'A mounted British officer · trying to hold a line that had already gone'),
         (78, 30, 'The cantonment · bungalows burning, and the road to Delhi open')],
        ('The sepoys rose, freed their comrades, marched to Delhi and proclaimed Bahadur Shah '
         'Zafar emperor.',
         'The cartridge, the annexation of Awadh and the loss of allowances met in one regiment at '
         'one parade.',
         'The Company’s army could not be trusted again, and the Company itself was abolished in '
         '1858.')),
    'Jallianwala 1919': (
        '01-s07-jallianwala-1919.webp',
        'A walled open ground in Amritsar dense with seated and standing men in turbans, narrow '
        'lanes between buildings, dust in the light',
        'Jallianwala Bagh, 13 April 1919: a meeting in a walled ground with one usable exit, and '
        'firing that continued until the ammunition ran low',
        [(46, 66, 'The crowd · several thousand, many from the surrounding districts, some from '
                  'outside the Punjab'),
         (16, 44, 'The wall · the only side of the ground not built over'),
         (74, 26, 'The entry lane · the approach the firing was directed at')],
        ('Firing began without a warning to disperse and continued for about ten minutes; the '
         'official figure was 379 dead.',
         'The Rowlatt Act had been passed against Indian opposition, and the meeting was called to '
         'protest the arrests of local leaders.',
         'The Hunter Committee divided, the Punjab was placed under martial law, and the '
         'national movement turned from petition to non-cooperation.')),
    'Assembly 1946': (
        '01-s08-assembly-1946.webp',
        'A semicircular chamber: members in achkan and caps with some in suits, a raised president’s '
        'chair, a long table, high windows',
        'Constitution Hall, 9 December 1946: the Assembly meets with the League absent, and begins '
        'the work it will finish in two years and eleven months',
        [(52, 30, 'The president’s chair · Sachchidananda Sinha, interim president, oldest member'),
         (30, 56, 'Members from the provinces · 296 seats, of which the League’s 73 were empty'),
         (70, 58, 'Members from the states · 93 seats, filled later and unevenly')],
        ('The Assembly sat for the first time, adopted its rules, and heard the Objectives '
         'Resolution moved on 13 December.',
         'The Cabinet Mission plan had created the body; the League had resolved not to enter it.',
         'A constitution written without the largest minority party, and an Assembly that became '
         'sovereign in 1947.')),
    'August 1947': (
        '01-s09-august-1947.webp',
        'A vast crowd on a maidan before the Red Fort ramparts, bunting on poles, figures on a '
        'distant platform, morning haze',
        'Delhi, 15 August 1947: the transfer takes effect at midnight, and the crowd gathers in '
        'front of a fort built by the empire that has just ended',
        [(30, 70, 'The crowd · the maidan before the fort, from early morning'),
         (55, 44, 'The platform · the ceremony, and the two flags that had to be raised and lowered '
                  'in order'),
         (78, 30, 'The ramparts · the fort, and the troops who now took an oath to a new dominion')],
        ('The Indian Independence Act came into force, two dominions were created, and power passed '
         'to the Constituent Assembly.',
         'The 3 June plan had partitioned the two provinces and set the boundary commissions '
         'working.',
         'A Constitution written under the Act it was about to repeal, adopted on 26 November 1949.')),
    'Dandi 1930': (
        '01-s10-dandi-1930.webp',
        'A column of marchers in white khadi on a coastal road, palms and a salt flat, a figure with '
        'a staff at the head',
        'Dandi, April 1930: twenty four days, 385 kilometres, and a handful of salt made at the '
        'seashore',
        [(38, 60, 'The marchers · 78 volunteers at the start, thousands along the route'),
         (46, 52, 'The head of the column · Gandhi, and the staff he walked with'),
         (74, 44, 'The salt flats · the destination, and the tax that made it a target')],
        ('Gandhi broke the salt law at Dandi on 6 April 1930, and the civil disobedience movement '
         'spread across India.',
         'The salt tax fell on everyone, and the Viceroy had refused eleven demands including its '
         'removal.',
         'About 60,000 arrests, the Round Table Conference, and the first negotiation in which '
         'Congress spoke for India.')),
}



CLAUSE = {
    'drawn': 'Drawn by this course from public domain geodata.',
    'photograph': 'Photograph: {archive}, {licence}.',
    'generated': 'Reconstruction: an illustration, not a photograph; details indicative.',
}
PLATE_KIND = {}    # key to 'drawn', 'photograph' or 'generated'


def _attrs(stem, prefix):
    """The img attributes every picture carries: real dimensions, so the page does not jump,
    and lazy loading, so a long chapter does not cost the reader a minute of waiting."""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import imgdim
    dim = imgdim.size(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'polity',
                                   'assets', 'img', stem))
    dims = f' width="{dim[0]}" height="{dim[1]}"' if dim else ''
    return f'src="{prefix}img/{stem}"{dims} loading="lazy"'


def plate_html(key, number='', prefix='assets/'):
    """One scene plate: picture, pins, caption, and the three-cell fact strip."""
    entry = PLATES.get(key)
    if not entry:
        return f'<!-- missing plate {key} -->'
    stem, alt, caption, pins, facts = entry
    num = f'<span class="fignum">{number}</span>' if number else ''
    legends, marks = [], []
    for i, (x, y, label) in enumerate(pins, 1):
        marks.append(f'<span class="pin" style="left:{x}%;top:{y}%">{i}</span>')
        legends.append(f'<li>{label}</li>')
    strip = ''.join(
        f'<div class="fc"><span class="fh">{h}</span><p>{esc(t)}</p></div>'
        for h, t in zip(('What happened', 'Why it happened', 'What followed'), facts))
    kind = PLATE_KIND.get(key, 'generated')
    return ('<figure class="fig sceneplate">'
            f'<div class="plate-img"><img {_attrs(stem, prefix)} alt="{esc(alt)}">'
            f'{"".join(marks)}</div>'
            f'<figcaption>{num}<b>{esc(caption)}</b>'
            f'<span class="kind">{CLAUSE[kind]}</span>'
            f'<ol class="pinlegend">{"".join(legends)}</ol></figcaption>'
            f'<div class="factstrip">{strip}</div></figure>')
