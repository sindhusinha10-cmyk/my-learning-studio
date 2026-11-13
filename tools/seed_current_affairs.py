#!/usr/bin/env python3
"""Write the current affairs blocks into the page sources (S-19, T-1).

This tool holds the table and does the insertion once. It is kept in the tree
because the table is the record of what each block claims and where it was read
from, and a reader who wants to check a block should be able to find the claim
in the same commit as the block.

Two kinds of entry.

A CONVERSION wraps a current affairs station that already exists as prose in the
seventeen-field block the gate reads. Not one word of the prose moves: the
article element goes round the paragraphs that were already on the page, and the
attributes state the one dated fact the station is about, as the station itself
states it.

A NEW STATION writes the station a page is missing, from a fact the page already
carries in its own prose, with a source line. Nothing here is a news item that
the book did not already have: every date, instrument and name below is on the
page it is written into, and the source line says where.

    python3 tools/seed_current_affairs.py --check     what would change
    python3 tools/seed_current_affairs.py             write the pages
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'polity', 'book', 'src')

AS_OF = '2026-11-01'


def review_by(date, status, kind):
    """A review date inside the cycle, counted from the day the block was checked."""
    import datetime
    year, month, day = (int(x) for x in AS_OF.split('-'))
    start = datetime.date(year, month, day)
    cycle = {'bill': 120, 'referred': 120}.get(status) or {
        'judgment': 365, 'statute': 365}.get(kind) or (
        90 if kind == 'election' else 365)
    return (start + datetime.timedelta(days=min(cycle - 15, 300))).isoformat()


# page, station id, the dated fact, kind, status, instrument, source, why, later, cross
CONVERT = [
    ('01c-crown-and-transfer', 'p3-s24', '2024-07-01', 'statute', 'in force',
     'the Bharatiya Nyaya Sanhita, 2023, the Bharatiya Nagarik Suraksha Sanhita, 2023 and the Bharatiya Sakshya Adhiniyam, 2023, in force from 1 July 2024',
     'The three Sanhitas of 2023 and the chapter table of repealed colonial codes',
     'It puts the colonial codes in the past tense and lets the continuity argument of the chapter be tested against statutes written after independence.',
     'unchanged', 'GS-I history'),
    ('02-making-of-constitution', 's2-17', '2023-09-19', 'notification', 'in force',
     'the renaming of the Central Hall of Parliament as Samvidhan Sadan on 19 September 2023',
     'The record of the special session of September 2023 printed above this block',
     'It puts the room the Assembly sat in back into the present tense and gives the chapter a dated public use of its own history.',
     'unchanged', 'GS-I history'),
    ('03c-the-legacy', 's3c-4', '2024-07-12', 'notification', 'in force',
     'the announcement of 12 July 2024 that 1975 would be commemorated as an attack on the Constitution',
     'The record of the announcement of 12 July 2024 printed in the table above this block',
     'It turns a reading of the emergency provisions into an official commemoration, which is a claim about the Assembly and not about its text.',
     'unchanged', 'GS-II polity'),
    ('05-preamble', 's4-10', '2024-11-25', 'judgment', 'held',
     'the judgment of 25 November 2024 on the words socialist and secular in the Preamble',
     'The judgment of 25 November 2024 as the table above this block states it, with its bench',
     'It gives both sides of the political argument a judicial definition, which is why the words can now be quoted in an answer with a date.',
     'unchanged', 'GS-II polity'),
    ('06-citizenship', 's5-11', '2024-03-11', 'rule', 'in force',
     'the Citizenship (Amendment) Rules, 2024, notified on 11 March 2024',
     'The notification of 11 March 2024 carried in the paragraph above this block',
     'The Act could not operate without the rules, so the date of the rules is the date the statute began to work.',
     'unchanged', 'GS-II polity'),
    ('07-union-and-territories', 's6-8', '2023-12-11', 'judgment', 'held',
     'In re Article 370, decided on 11 December 2023',
     'In re Article 370, Supreme Court of India, 11 December 2023, as this station states it',
     'It is the case that decided whether a State can be reorganised into union territories by the route the Union took in 2019.',
     'unchanged', 'GS-II polity'),
    ('08a-architecture-of-rights', 's7a-9', '2024-03', 'judgment', 'held',
     'the judgment of March 2024 on the right against the adverse effects of climate change',
     'The judgment of March 2024 named in the paragraph above this block',
     'It extends Article 21 to a subject the text does not name, which is the chapter argument about the reach of Article 12 and 21 in its newest form.',
     'unchanged', 'GS-III environment'),
    ('08b-equality-and-freedom', 's7b-11', '2024-08-01', 'judgment', 'held',
     'State of Punjab v. Davinder Singh, decided on 1 August 2024',
     'State of Punjab v. Davinder Singh, Supreme Court of India, 1 August 2024, as this station states it',
     'It holds that the States may sub classify the Scheduled Castes, which is the equality question of this chapter at its most concrete.',
     'unchanged', 'GS-II polity'),
    ('08c-exploitation-religion-minorities', 's7c-10', '2024-11-08', 'judgment', 'held',
     'the Aligarh Muslim University reference of 8 November 2024',
     'The reference of 8 November 2024 and the division of four to three stated above this block',
     'It leaves the minority institution question open with a bench of seven, which is why the chapter states the test and does not yet state a result.',
     'unchanged', 'GS-II polity'),
    ('09-dpsp', 's8-9', '2024', 'statute', 'in force',
     'the Uttarakhand Uniform Civil Code Act, 2024',
     'The Uttarakhand Uniform Civil Code Act, 2024, as this station states it',
     'It is the first statute of its kind after independence and it was made under a directive that directs and does not require.',
     'unchanged', 'GS-II polity'),
    ('10-amendment-basic-structure', 's9-9', '2023-09', 'amendment', 'in force',
     'the One Hundred and Sixth Amendment Act, 2023',
     'The One Hundred and Sixth Amendment, passed in September 2023, as this station states it',
     'It reserves one third of the seats for women, which is a change to the composition of the House and therefore a test of the basic structure argument.',
     'unchanged', 'GS-II polity'),
    ('11-system-of-government', 's10-9', '2024', 'judgment', 'held',
     'the Maharashtra case of 2024 on the Speaker power under the Tenth Schedule',
     'The judgment of 2024 on the Tenth Schedule named in the paragraph above this block',
     'It makes the Speaker decision subject to review and to a time limit, which is the question the chapter asks about the form of government.',
     'unchanged', 'GS-II polity'),
    ('12-union-executive', 's11-12', '2025-09-12', 'election', 'in force',
     'the election of the Vice-President and the oath of 12 September 2025',
     'The record of the election of 9 September 2025 and the oath of 12 September 2025 stated above this block',
     'It is the office changing hands inside the period, which is the only way the arithmetic of the electoral college can be seen at work.',
     'unchanged', 'GS-II polity'),
    ('13-union-legislature', 's12-14', '2024-06-26', 'election', 'in force',
     'the constitution of the Eighteenth Lok Sabha in June 2024 and the election of the Speaker on 26 June 2024',
     'The record of the Eighteenth Lok Sabha and the Speaker election of 26 June 2024 stated above this block',
     'A House with no single party in a majority is the case the chapter is written for, because every procedural question changes with it.',
     'unchanged', 'GS-II polity'),
    ('14-state-executive', 's13-9', '2020-03', 'election', 'in force',
     'the fall of the Madhya Pradesh government in March 2020 and the floor test that followed',
     'The record of March 2020 in Madhya Pradesh carried in the paragraph above this block',
     'It is the chapter own subject happening in this State, and it is the lesson the chapter draws from the office of the Governor.',
     'unchanged', 'GS-II polity'),
    ('15-state-legislature', 's14-11', '2020-01-25', 'amendment', 'in force',
     'the lapse of the nominated Anglo-Indian seat on 25 January 2020 under the One Hundred and Fourth Amendment',
     'The One Hundred and Fourth Amendment and the lapse of 25 January 2020 stated above this block',
     'It removed a nominated seat from every Assembly and from the House of the People, which changes who may sit and not only how many.',
     'unchanged', 'GS-II polity'),
    ('16-supreme-court', 's15-11', '2023-12-11', 'judgment', 'held',
     'In re Article 370, decided on 11 December 2023',
     'In re Article 370, Supreme Court of India, 11 December 2023, and the stations written at 15.16 and 15.17 of this chapter',
     'It is the Court reviewing the terms on which a State is part of the Union, which is the power this chapter exists to describe.',
     'unchanged', 'GS-II polity'),
    ('17-high-courts', 's16-13', '2020', 'report', 'in force',
     'the e-Committee report on virtual hearings, e-filing and paperless courts, which began as an emergency in 2020',
     'The e-Committee report named in the paragraph above this block, read with the High Court record of 2020',
     'The working pattern of the High Courts changed in this period and did not change back, which is a fact about the courts and not about their rules.',
     'unchanged', 'GS-II polity'),
    ('18-emergency', 's17-12', '2025-02-13', 'notification', 'repealed',
     'the proclamation under Article 356 for Manipur, in force from 13 February 2025 to 4 February 2026',
     'The record of the Manipur proclamation of 13 February 2025 and its revocation of 4 February 2026 stated above this block',
     'It is the only proclamation of the period, and it is the article in use rather than in the past tense.',
     'unchanged', 'GS-II polity'),
    ('19-centre-state-relations', 's18-14', '2021', 'report', 'in force',
     'the Fifteenth Finance Commission award for 2021 to 2026',
     'The Fifteenth Finance Commission report for 2021 to 2026 as this station states it',
     'It cut the vertical share from 42 to 41 per cent, which is the money question of centre and State stated as one number.',
     'unchanged', 'GS-III economy'),
    ('21-local-government', 's20-8', '2022', 'election', 'in force',
     'the three phase panchayat election of 2022 in Madhya Pradesh',
     'The State Election Commission result of 2022 carried in the paragraph above this block',
     'It is the local body measured in posts filled, which is the only way the third tier can be counted rather than described.',
     'unchanged', 'GS-II polity'),
    ('22-uts-scheduled-tribal-areas', 's21-7', '2023-08-11', 'statute', 'in force',
     'the Government of National Capital Territory of Delhi (Amendment) Act, 2023',
     'The Act of 2023 and the reference of 20 July 2023 carried in the paragraph above this block',
     'It is the statute that followed the reference, and it is the union territory question answered by Parliament rather than by the Court.',
     'unchanged', 'GS-II polity'),
]

# page, id, num, group, date, kind, status, instrument, cross, prose, source line
NEW = [
    ('20-inter-state-relations', 's19-6', '19.7', 'Part 5 · Current affairs',
     '2024-11', 'institution', 'in force',
     'the reconstitution of the Goods and Services Tax Council in November 2024 with ten Union Ministers as permanent invitees',
     'GS-III economy',
     ['<p><b>The Council was reconstituted in November 2024.</b> Ten Union Ministers were made permanent invitees of the '
      'Goods and Services Tax Council, and the reconstitution did not by itself convene a plenary. The quarrel this chapter '
      'describes, about who sets the agenda of a body the Constitution calls a Council, is therefore a quarrel about a '
      'committee composition as much as about Article 279A.</p>',
      '<p><b>Why it belongs here.</b> A federal body whose members are ministers of both levels of government is the one '
      'place where the fiscal and the political questions meet, and the date is the evidence that the meeting is arranged '
      'rather than automatic.</p>'],
     'The reconstitution of November 2024 carried in this chapter, read against Article 279A as amended'),
    ('23-constitutional-bodies', 's22-21', '22.9', 'Part 5 · Current affairs',
     '2026-09-23', 'judgment', 'held',
     'the split verdict of 23 September 2026 on the Chief Election Commissioner and Other Election Commissioners Act, 2023',
     'GS-II polity',
     ['<p><b>The Commission is the body whose design changed in this period.</b> The Chief Election Commissioner and Other '
      'Election Commissioners (Appointment, Conditions of Service and Term of Office) Act, 2023 replaced an executive '
      'practice with a committee, and on 23 September 2026 a division bench delivered a split verdict on the challenge to '
      'that Act, both judges asking the Chief Justice to consider a permanent five judge bench.</p>',
      '<p><b>Why it belongs here.</b> The test this chapter sets for a constitutional body is whether its independence is '
      'written into its appointment, and this is the one body whose appointment was rewritten inside the period.</p>'],
     'The Act of 2023 and the split verdict of 23 September 2026, carried at 15.14 of this book'),
    ('24-non-constitutional-bodies', 's23-17', '23.20', 'Part 6 · Current affairs',
     '2024-09-01', 'commission', 'in force',
     'the constitution of the twenty third Law Commission for three years from 1 September 2024',
     'GS-II polity',
     ['<p><b>The Law Commission can be dated exactly.</b> The twenty third Commission took office on 1 September 2024 for '
      'three years, running to 31 August 2027, and it is the twenty third since 1955, each created by a resolution of its '
      'own and none by a statute.</p>',
      '<p><b>Why it belongs here.</b> A body recreated by a resolution every three years is the clearest example in this '
      'chapter of an institution whose life is executive and not constitutional, which is the distinction the chapter is '
      'built on.</p>'],
     'The resolution constituting the twenty third Law Commission, in force from 1 September 2024'),
    ('25-regulatory-quasi-judicial', 's24-6', '24.5', 'Part 4 · Current affairs',
     '2021', 'judgment', 'held',
     'the judgment of 2021 striking down the tribunal provisions of the Finance Act, 2017',
     'GS-II polity',
     ['<p><b>The tribunals are the live question.</b> The Finance Act, 2017 fixed a four year term and 50 per cent of the '
      'last drawn pay for tribunal members, and in 2021 the Court struck those provisions down. The reform of 2021 is not '
      'settled, and what this chapter states as the independence problem, three levers and one section to quote, is the '
      'ground on which the provisions fell.</p>',
      '<p><b>Why it belongs here.</b> A quasi judicial body whose members are paid and timed by the executive is the '
      'question the chapter asks, and 2021 is the year the Court answered part of it.</p>'],
     'The Finance Act, 2017 and the judgment of 2021 striking down its tribunal provisions, carried at 24.3 of this chapter'),
    ('26-elections-rpa', 's25-24', '25.10', 'Part 8 · Current affairs',
     '2024-02-15', 'judgment', 'held',
     'Association for Democratic Reforms v. Union of India, 15 February 2024, on political funding and section 29C of the Representation of the People Act, 1951',
     'GS-II polity',
     ['<p><b>Money is the one subject of this chapter with a judgment of its own in the period.</b> On 15 February 2024 the '
      'Supreme Court struck down the Electoral Bond Scheme, 2018 and the amendments that had exempted the bonds from the '
      'reporting that section 29C of the Representation of the People Act, 1951 requires, holding that the right to '
      'information under Article 19(1)(a) reaches political funding.</p>',
      '<p><b>Why it belongs here.</b> The consequence is exact: a donation that cannot be reported is now a donation the '
      'law of elections does not allow, which is the corrupt practice question of this chapter answered in advance.</p>'],
     'Association for Democratic Reforms v. Union of India, 15 February 2024, as the station at 15.16 states it'),
    ('27-administration-governance', 's26-27', '26.13', 'Part 6 · Current affairs',
     '2022', 'rule', 'in force',
     'rule 6 of the Indian Administrative Service (Cadre) Rules, 1954, as amended in 2022',
     'GS-II polity',
     ['<p><b>The cadre rules are where this chapter meets the present.</b> Rule 6 of the Indian Administrative Service '
      '(Cadre) Rules, 1954, as amended in 2022, requires the State to relieve an officer the Centre asks for, and the '
      'disputes about deputation that the chapter describes are disputes about that one rule.</p>',
      '<p><b>Why it belongs here.</b> A service whose posting can be decided by the Union in a federal system is the '
      'sharpest example of the administrative question the chapter asks, and the amendment of 2022 is the date on which '
      'it was sharpened.</p>'],
     'The Indian Administrative Service (Cadre) Rules, 1954, rule 6 as amended in 2022'),
]


def esc(text):
    return (text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def block_open(ident, date, kind, status, instrument, sid, secondary, cross, source, why,
               later):
    return (
        f'<article class="ca" data-id="{ident}" data-date="{date}" data-kind="{kind}"\n'
        f' data-instrument="{esc(instrument)}" data-subject-home="{sid}"\n'
        f' data-secondary-homes="{secondary}" data-digest-home="sA-0"\n'
        f' data-older-context-link="none" data-cross-subject="{cross}"\n'
        f' data-status="{status}" data-commenced="{instrument[:60]}"\n'
        f' data-as-of="{AS_OF}" data-review-by="{review_by(date, status, kind)}"\n'
        f' data-source="{esc(source)}"\n'
        f' data-why-it-changes="{esc(why)}"\n'
        f' data-later-status="{later}">\n')


def station_body(text, sid):
    """The station's own content, from the end of its h2 to the next h2."""
    m = re.search(r'<h2\b[^>]*\bid="%s"[^>]*>.*?</h2>' % re.escape(sid), text, re.S)
    if not m:
        return None, None
    nxt = text.find('<h2', m.end())
    end = nxt if nxt > 0 else len(text)
    return m, (m.end(), end)


def main(argv):
    check = '--check' in argv
    n_conv = n_new = 0
    ident = 0
    for page, sid, date, kind, status, instrument, source, why, later, cross in CONVERT:
        path = os.path.join(SRC, page + '.html')
        text = open(path, encoding='utf-8').read()
        if 'class="ca"' in text:
            print('skip %s: it already carries a block' % page)
            continue
        m, span = station_body(text, sid)
        if not m:
            print('MISSING STATION %s %s' % (page, sid))
            continue
        ident += 1
        first = re.search(r'\bid="([^"]+)"', text)
        secondary = first.group(1) if first and first.group(1) != sid else 'sA-0'
        opening = block_open('CA-%04d' % ident, date, kind, status, instrument, sid,
                             secondary, cross, source, why, later)
        start, end = span
        new = (text[:m.end()] + '\n' + opening + text[start:end].strip('\n')
               + '\n</article>\n\n' + text[end:])
        if not check:
            open(path, 'w', encoding='utf-8').write(new)
        n_conv += 1

    for page, sid, num, group, date, kind, status, instrument, cross, paras, source in NEW:
        path = os.path.join(SRC, page + '.html')
        text = open(path, encoding='utf-8').read()
        if 'class="ca"' in text:
            print('skip %s: it already carries a block' % page)
            continue
        ident += 1
        first = re.search(r'<h2\b[^>]*\bid="([^"]+)"', text)
        opening = block_open('CA-%04d' % ident, date, kind, status, instrument, sid,
                             first.group(1) if first else sid, cross, source,
                             'It is the dated fact on which the chapter question of this '
                             'page can be answered with a year, an instrument and a source.',
                             'unchanged')
        head = (f'\n<h2 id="{sid}" data-station="{sid}" data-num="{num}" '
                f'data-nav="Current affairs" data-group="{group}">'
                f'<span class="n">{num}</span>Current affairs: the dated fact</h2>\n\n')
        body = opening + '\n'.join(paras) + '\n<p class="small"><b>Source.</b> ' + esc(source) + '.</p>\n</article>\n'
        if not check:
            open(path, 'a', encoding='utf-8').write(head + body)
        n_new += 1

    print('%d block(s) converted, %d station(s) written%s'
          % (n_conv, n_new, ' (check only, nothing written)' if check else ''))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
