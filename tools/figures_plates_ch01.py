#!/usr/bin/env python3
"""Chapter 01, drawn as rooms.

Thirteen plates for the pictures the publisher disposed of in section 4 of
`polity/blueprints/PLATE-STANDARD-INFO.md`: every one of them a room in which a
decision was taken, drawn to the grammar of section 2.1, carrying the dates, the
articles and the numbers the examination asks for.

Facts on these plates are the facts of the prose beside them, from the same
station; nothing here is new research. Where a date is not settled by the page it
is written as to verify on the plate and in the caption.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from figures_plates import (COURT, COMMITTEE, HOUSE, DESK, register)  # noqa: E402

SPECS = []


def room(spec):
    SPECS.append(('room', spec))


def hub(spec):
    SPECS.append(('hub', spec))


# ------------------------------------------------------------------ 1773 to 1784
room({
    'key': 'ch01-nandakumar-room',
    'title': 'The court the statute built: Calcutta, 1774 to 1781',
    'aria': 'Plan of the Supreme Court room at Calcutta, six actor cards, the question of '
            'jurisdiction, four dated outputs and the four boxes drawn by hand.',
    'room': COURT, 'room_h': 280.0,
    'room_caption': 'A court created by an Act of Parliament, sitting in a town governed by a '
                    'Council created by the same Act.',
    'actors': [
        ('ELIJAH IMPEY · Chief Justice', 'letters patent of 26 March 1774; he could hang a servant', 'crimson'),
        ('HYDE, CHAMBERS · puisne judges', 'the Act gave the Court a Chief Justice and 3 others', 'indigo'),
        ('MAHARAJA NANDAKUMAR · the accused', 'a charge of forgery of a bond, in 1775', 'amber'),
        ('WARREN HASTINGS · Governor-General', 'not a party, and the reason the case was political', 'green'),
        ('THE COUNCIL AT FORT WILLIAM', 'it claimed privilege over its own servants, and had it', 'slate'),
    ],
    'question': 'Did a court created by Parliament in 1773 have jurisdiction over the servants and '
                'the revenue of a Company that Parliament had also made a sovereign?',
    'output': [
        ('1775', 'Convicted of forgery and hanged at Calcutta; the exact day is to verify.', 'crimson'),
        ('1779', 'At Cossijurah the Court writ was answered with troops sent by the Council.', 'amber'),
        ('1781', 'The Act of Settlement: revenue out of the Court, officials exempt.', 'green'),
        ('1950', 'Articles 214 to 237 and the lists in Article 246 settle it.', 'indigo'),
    ],
    'footer': ['THE STATUTE', 'THE COURT', 'THE COLLISION', 'THE AMENDMENT'],
    'caption': 'A statute that builds two authorities in one territory must say which one wins. '
               'Everything after 1775 is a repair of that omission.',
    'note': 'The Regulating Act of 1773 created a government and a court in the same session and '
            'gave neither a rule for the other.',
})

room({
    'key': 'ch01-burgoyne-room',
    'title': "Burgoyne's select committee, 1772: the fortune that made a statute",
    'aria': 'Plan of a committee room, six cards for the members and the witnesses, the question '
            'of the servants fortunes, and four dated outputs from 1772 to 1773.',
    'room': COMMITTEE, 'room_h': 280.0,
    'room_caption': 'A committee of the House of Commons sitting in London, taking evidence about a '
                    'province it had never legislated for.',
    'actors': [
        ('GENERAL JOHN BURGOYNE · chairman', 'a Commons select committee, reported in 1772', 'crimson'),
        ('THE COMMITTEE · members of the Commons', 'it could examine papers and men, and report', 'indigo'),
        ('THE COMPANY · the Court of Directors', 'it asked for a loan it could not repay', 'green'),
        ('LORD NORTH · Prime Minister', 'he granted 1.4 million pounds with conditions', 'slate'),
        ('THE SERVANTS · witnesses at the bar', "Clive's 234,000 pounds, opened to public view", 'amber'),
    ],
    'question': "Had the Company's servants taken fortunes out of Bengal by gifts and private trade, "
                'and what was Parliament to do about it?',
    'output': [
        ('1772', 'The reports put the servants fortunes on the record, Clive among them.', 'amber'),
        ('1773', 'Clive defended the fortune in the Commons in May, and was not censured.', 'crimson'),
        ('1773', 'The bill passed the Commons on 18 May; the Regulating Act was law.', 'indigo'),
        ('1784', 'The Board of Control took the politics; the Directors kept the trade.', 'green'),
    ],
    'footer': ['THE COMMITTEE', 'THE EVIDENCE', 'THE REPORT', 'THE STATUTE'],
    'caption': 'A select committee is the cheapest instrument of constitutional change in this '
               'chapter: it turns a private fortune into a public report, and a report into a bill.',
    'note': 'The inquiry is why 1773 regulates a company and does not constitute a country. Every '
            'Act in the chapter begins with a failure inside the Company.',
})

room({
    'key': 'ch01-cossijurah-room',
    'title': 'Cossijurah, 1779 to 1781: the writ answered with troops',
    'aria': 'Plan of a court room, six actor cards, the question of which authority commands a '
            'Company servant, and four dated outputs from 1779 to 1950.',
    'room': COURT, 'room_h': 280.0,
    'room_caption': 'One district, two authorities created by the same Parliament, and no rule '
                    'saying which of them a collector must obey.',
    'actors': [
        ('THE SUPREME COURT · a writ out of Calcutta', 'it claimed every inhabitant of Bengal', 'crimson'),
        ('THE COUNCIL AT FORT WILLIAM', 'it claimed its servants answered to it alone', 'indigo'),
        ('THE COLLECTOR AT COSSIJURAH', 'sued, refusing to appear, and protected by the Council', 'amber'),
        ('WARREN HASTINGS · Governor-General', 'he backed the Council, and troops enforced it', 'green'),
        ('THE TOUCHET COMMITTEE · 1780', 'a Commons committee on justice in Bengal', 'slate'),
    ],
    'question': 'Which of two authorities created by one Parliament commands the obedience of a '
                'Company servant in a district of Bengal?',
    'output': [
        ('1779', 'The writs at Cossijurah and Patna were answered by troops, and both governed.', 'amber'),
        ('1780', 'The committee found two authorities each claiming supremacy over one province.', 'slate'),
        ('1781', 'The Act of Settlement: revenue cases out, official acts exempt, appeals allowed.', 'green'),
        ('1950', 'Articles 214 to 237 give one hierarchy; Article 246 fixes the subject.', 'indigo'),
    ],
    'footer': ['THE WRIT', 'THE TROOPS', 'THE COMMITTEE', 'THE ACT OF 1781'],
    'caption': 'Cossijurah is the collision the 1773 Act made inevitable and the 1781 Act repaired: '
               'the Court kept the town, and lost the treasury.',
    'note': 'Three petitions went to the Commons on 1 February 1781; the Court kept jurisdiction '
            'over the inhabitants of Calcutta and lost every revenue case.',
})

room({
    'key': 'ch01-fox-lords-room',
    'title': "Fox's India Bill in the Lords, 18 December 1783",
    'aria': 'Plan of a House of Lords sitting, six actor cards, the question of who names the '
            'commissioners, and four dated outputs from 1783 to 1786.',
    'room': HOUSE, 'room_h': 280.0,
    'room_caption': 'A bill that would have taken India out of the Company and given it to seven '
                    'commissioners named in the bill itself.',
    'actors': [
        ('CHARLES JAMES FOX · Secretary of State', 'he named the seven commissioners in the bill', 'crimson'),
        ('LORD NORTH · the coalition', 'the ministry that carried the bill through the Commons', 'indigo'),
        ('THE HOUSE OF LORDS', 'it could reject a money bill, and it did, on 18 December', 'slate'),
        ('GEORGE III · the King', 'he dismissed the ministry the next day', 'amber'),
        ('WILLIAM PITT · Prime Minister, 1784', 'he wrote the Act that separated policy from patronage', 'green'),
    ],
    'question': 'Should the Crown, through seven commissioners named in a statute, take the '
                'government of India out of the Company?',
    'output': [
        ('18 DEC 1783', 'The bill is defeated in the Lords, and the ministry falls with it.', 'crimson'),
        ('1783', 'The King dismisses the ministry; Pitt is Prime Minister.', 'amber'),
        ('1784', 'Pitt Act, assent 13 August: a Board of Control of six, the Directors obey.', 'green'),
        ('1786', 'Cornwallis is armed with an override, and the pattern is general by 1793.', 'indigo'),
    ],
    'footer': ['THE BILL', 'THE LORDS', 'THE DISSOLUTION', 'THE ACT OF 1784'],
    'caption': 'The Lords defeat is the hinge of Company rule: the same policy passes a year later '
               'with the patronage left where it was.',
    'note': 'Fox put the appointments in the bill and lost the bill. Pitt put the policy in a board '
            'and left the appointments with the Directors, and the Act lasted.',
})

# ------------------------------------------------------------------ 1906 to 1935
room({
    'key': 'ch01-simla-room',
    'title': 'The Simla deputation, 1906, and the Act of 1909',
    'aria': 'Plan of a Viceregal room, six cards, the question of community representation, and '
            'four dated outputs from 1905 to 1950.',
    'room': DESK, 'room_h': 280.0,
    'room_caption': 'A deputation received by a Viceroy, asking for recognition as a community and '
                    'not as individuals.',
    'actors': [
        ('LORD MINTO · Viceroy', 'he received the deputation and promised to consider it', 'crimson'),
        ('THE DEPUTATION · Muslim notables', 'separate representation, and a seat in the council', 'amber'),
        ('JOHN MORLEY · Secretary of State', 'the Act of 1909 is named for him and Minto', 'indigo'),
        ('CURZON · the partition of Bengal, 1905', 'a Muslim majority province, and Swadeshi in reply', 'slate'),
        ('S. P. SINHA · Law Member, 1909', 'the first Indian in the Viceroy executive council', 'green'),
    ],
    'question': 'Is a community to be represented as a community, with its own electorate, or only '
                'as individuals on a common roll?',
    'output': [
        ('1905', 'Curzon divides Bengal; the partition is annulled in 1911 and the idea is not.', 'slate'),
        ('1906', 'The deputation asks for separate representation, and a seat in the council.', 'amber'),
        ('1909', 'Morley-Minto: separate electorates for Muslims; Central Council 16 to 60.', 'crimson'),
        ('1950', 'Article 325: one general electoral roll, and no separate electorate at all.', 'green'),
    ],
    'footer': ['THE DEPUTATION', 'THE DEMAND', 'THE ACT OF 1909', 'THE ROLL OF 1950'],
    'caption': 'The Act of 1909 enacted communalism as a principle of the constitution rather than '
               'as a concession, and Article 325 undid it in one line.',
    'note': 'Sinha became Law Member in 1909, one man and a precedent that could not be reversed.',
})

room({
    'key': 'ch01-poona-room',
    'title': 'The Award and the Pact, 1932: the seat kept, the wall removed',
    'aria': 'Plan of the room at Poona with the table and the signatories, six cards, the question '
            'of how a minority is protected, and four dated outputs.',
    'room': COMMITTEE, 'room_h': 280.0,
    'room_caption': 'Twenty four days between an Award made by the Government and a Pact signed by '
                    'twenty three men, with one man fasting in a jail four miles away.',
    'actors': [
        ('M. K. GANDHI · fasting at Yerwada', 'he would not accept a separate political existence', 'crimson'),
        ('B. R. AMBEDKAR · the Depressed Classes', 'he would not give up a vote that could be outvoted', 'indigo'),
        ('MADAN MOHAN MALAVIYA · caste Hindus', 'he signed for the majority that conceded the seats', 'amber'),
        ('THE GOVERNMENT · maker of the Award', 'it made the Award, was not in the room, and legislated', 'slate'),
        ('THE SIGNATORIES · 23 in all', 'the pact bound them where the Award bound nobody', 'green'),
    ],
    'question': 'Is a minority protected better by a separate electorate of its own, or by reserved '
                'seats inside a joint electorate?',
    'output': [
        ('16 AUG 1932', 'The Communal Award: 71 seats, a separate electorate, and a double vote.', 'crimson'),
        ('24 SEP 1932', 'The Poona Pact: 148 seats, one joint electorate, 23 signatories.', 'green'),
        ('1935', 'The Act carries 151 reserved seats, and 1,585 provincial seats in all.', 'indigo'),
        ('1950', 'Articles 330, 332 and 334: reserved seats, and the joint roll of Article 325.', 'amber'),
    ],
    'footer': ['THE AWARD', 'THE FAST', 'THE PACT', 'THE SEATS'],
    'caption': 'The Depressed Classes got more than double the seats and lost the separate '
               'constituency; the majority kept the constituency and conceded the seats.',
    'note': 'A reserved seat in a joint electorate was not on the table when the fast began. It is '
            'the device the Constitution kept.',
})

room({
    'key': 'ch01-hoare-room',
    'title': 'The Joint Select Committee, 1933 to 1935: from White Paper to statute',
    'aria': 'Plan of a committee room, six cards for the committee and the parties, the question of '
            'what follows the Round Tables, and four dated outputs.',
    'room': COMMITTEE, 'room_h': 280.0,
    'room_caption': 'A joint committee of both Houses, sitting on a White Paper, with no Indian body '
                    'voting on the result.',
    'actors': [
        ('THE JOINT SELECT COMMITTEE · both Houses', 'it took the White Paper of 1933 and reported', 'crimson'),
        ('THE THREE ROUND TABLES · 1930 to 1932', 'they produced a White Paper, not a constitution', 'indigo'),
        ('THE PRINCELY STATES · the other half', 'half the federal seats needed their accession', 'amber'),
        ('CONGRESS · not in the room', 'it had demanded a constitution framed by Indians', 'slate'),
        ('THE INDIA OFFICE · the draughtsmen', '321 sections and 10 schedules were drafted here', 'green'),
    ],
    'question': 'What constitution is to follow the Simon report and three Round Table Conferences, '
                'and who is to consent to it?',
    'output': [
        ('1933', 'The White Paper sets out the scheme; the committee is asked to examine it.', 'indigo'),
        ('1934', 'The committee reports, and the bill is drawn on its recommendations.', 'slate'),
        ('1935', 'The Government of India Act: 321 sections, 10 schedules, the longest of its day.', 'green'),
        ('1937', 'Autonomy in eleven provinces; the federation never meets, and 1939 ends it.', 'amber'),
    ],
    'footer': ['THE WHITE PAPER', 'THE COMMITTEE', 'THE BILL', 'THE ACT'],
    'caption': 'The committee stage is where a dominion constitution was written by officials for a '
               'country that had refused to testify to it.',
    'note': 'The federation needed half the princely seats to accede; the princes weighed autonomy '
            'at home against the cost of joining, and did not join.',
})

room({
    'key': 'ch01-1935-bill-room',
    'title': 'The Government of India Bill, 1935: both Houses, the passage, the date',
    'aria': 'Plan of a parliamentary sitting, six cards, the question put by the bill, and four '
            'dated outputs from 1933 to 1950.',
    'room': HOUSE, 'room_h': 280.0,
    'room_caption': 'A bill of 321 sections going through both Houses in one session, with a '
                    'committee stage that heard everyone except the people it governed.',
    'actors': [
        ('THE COMMONS · the elected House', 'it carried the bill; the majority was never in doubt', 'indigo'),
        ('THE LORDS · the revising House', 'it took the committee stage and the detail', 'crimson'),
        ('THE GOVERNMENT · Baldwin, then the National', 'it promised the Act and delivered the text', 'slate'),
        ('THE PRINCES · the federation question', 'their accession was the condition of the scheme', 'amber'),
        ('THE GOVERNOR-GENERAL · assent', 'the Act is law on 2 August 1935', 'green'),
    ],
    'question': 'Does Parliament enact a federal constitution for India that the provinces will '
                'work and the princes may join?',
    'output': [
        ('1933', 'White Paper, and a Joint Select Committee to examine it.', 'indigo'),
        ('1934', 'The committee reports; the bill is introduced and carried through both Houses.', 'slate'),
        ('2 AUG 1935', 'Royal assent. 321 sections, 10 schedules, 11 provinces, 1,585 seats.', 'green'),
        ('1950', 'Article 395 repeals the Act of 1935 with everything else the Crown had made.', 'crimson'),
    ],
    'footer': ['THE COMMITTEE', 'THE COMMONS', 'THE LORDS', 'THE ASSENT'],
    'caption': 'The Act of 1935 is the constitution India nearly had: autonomy in the provinces, a '
               'federation nobody joined, and a repeal in Article 395 fifteen years later.',
    'note': 'The date that matters for the examination is 1935 for the Act and 1937 for the '
            'provinces, when the autonomy actually began.',
})

# ------------------------------------------------------------------ 1942 to 1949
room({
    'key': 'ch01-cripps-room',
    'title': 'The Cripps mission, 1942: an offer both sides refused',
    'aria': 'Plan of a Viceregal room, six cards, the question the mission put, and four dated '
            'outputs from 1942 to 1947.',
    'room': DESK, 'room_h': 280.0,
    'room_caption': 'An offer carried from London by a member of the War Cabinet, refused by the '
                    'Congress for what it postponed and by the League for what it did not concede.',
    'actors': [
        ('SIR STAFFORD CRIPPS · the envoy', 'he carried the offer, and could not alter it', 'crimson'),
        ('THE WAR CABINET · Churchill', 'dominion status after the war, and no sooner', 'indigo'),
        ('CONGRESS · the refusal', 'it postponed the transfer and it split the union', 'amber'),
        ('THE MUSLIM LEAGUE · the refusal', 'grouping was not Pakistan, so the offer was refused', 'slate'),
        ('GANDHI · the phrase', 'a post dated cheque on a failing bank', 'green'),
    ],
    'question': 'Will India be offered dominion status after the war, with a constituent assembly '
                'and a right for provinces to stay out of the union?',
    'output': [
        ('MARCH 1942', 'The mission arrives with an offer of dominion status after the war.', 'indigo'),
        ('1942', 'Congress refuses the postponement and the split; the League refuses the grouping.', 'amber'),
        ('1946', 'The Cabinet Mission tries again, with a centre of three subjects only.', 'slate'),
        ('1947', 'The Act of 1947, and two dominions, nine months after the deadline is set.', 'green'),
    ],
    'footer': ['THE OFFER', 'THE REFUSALS', 'THE FAILURE', 'THE NEXT MISSION'],
    'caption': 'The Cripps offer is the first document to concede that a province may stay out, '
               'which is the principle partition is later built on.',
    'note': 'A post dated cheque is the right metaphor: the offer was real, and payable after a war '
            'nobody could date.',
})

room({
    'key': 'ch01-cabinet-mission-room',
    'title': 'The Cabinet Mission, 1946: a union of three subjects and three sections',
    'aria': 'Plan of the room where the mission met the parties, six cards, the question of keeping '
            'India whole, and four dated outputs from 1946 to 1947.',
    'room': DESK, 'room_h': 280.0,
    'room_caption': 'Three members of the British Cabinet in one room with two parties that would '
                    'not sit at the same table for long.',
    'actors': [
        ('PETHICK-LAWRENCE · Secretary of State', 'he led the mission of three Cabinet ministers', 'crimson'),
        ('CRIPPS AND ALEXANDER · the mission', 'they proposed a centre of three subjects only', 'indigo'),
        ('CONGRESS · acceptance with reservations', 'it accepted, and read the grouping its own way', 'amber'),
        ('THE LEAGUE · 6 June, then 29 July', 'it accepted, withdrew, and called Direct Action', 'slate'),
        ('THE PRINCELY STATES · 93 seats', 'they were given seats in a house they had not asked for', 'green'),
    ],
    'question': 'Can India be kept whole with a centre holding only foreign affairs, defence and '
                'communications, and provinces grouped in three sections?',
    'output': [
        ('16 MAY 1946', 'The plan is published: 389 seats, 296 British India and 93 princely.', 'indigo'),
        ('1946', 'The League accepts on 6 June and withdraws on 29 July; Direct Action follows.', 'crimson'),
        ('DEC 1946', 'The Constituent Assembly meets without the League, and goes on.', 'amber'),
        ('3 JUN 1947', 'The plan of partition, and two dominions under the Act of 1947.', 'green'),
    ],
    'footer': ['THE PLAN', 'THE ACCEPTANCE', 'THE WITHDRAWAL', 'THE PARTITION'],
    'caption': 'The last attempt to keep India whole fixed the arithmetic the Assembly was to use: '
               '389 seats, 296 from British India, 93 from the states.',
    'note': 'The mission failed on grouping, which is the one word that decided whether Pakistan '
            'could be avoided.',
})

room({
    'key': 'ch01-assembly-first-sitting-room',
    'title': 'The Constituent Assembly, 9 December 1946: the first sitting',
    'aria': 'Plan of the Assembly chamber, six cards, the question of the Assembly authority, and '
            'four dated outputs from 1946 to 1950.',
    'room': HOUSE, 'room_h': 280.0,
    'room_caption': 'A chamber with 389 seats, a temporary chairman who was the oldest member, and '
                    'a large block of seats empty.',
    'actors': [
        ('SACHCHIDANANDA SINHA · temporary chairman', 'the oldest member presides until a chairman is elected', 'crimson'),
        ('RAJENDRA PRASAD · chairman, 11 December', 'he holds the House to its own procedure', 'indigo'),
        ('THE MEMBERS · 389 seats', '296 from British India and 93 from the princely states', 'amber'),
        ('THE LEAGUE · the empty block', 'it stayed away, and the assembly sat without it', 'slate'),
        ('JAWAHARLAL NEHRU · the motion, 13 December', 'the Objectives Resolution, moved four days later', 'green'),
    ],
    'question': 'By what authority does this Assembly sit, and what is it met to produce?',
    'output': [
        ('9 DEC 1946', 'First sitting, with Sinha in the chair and the League absent.', 'indigo'),
        ('13 DEC 1946', 'The Objectives Resolution is moved, and adopted on 22 January 1947.', 'amber'),
        ('1947', 'The Assembly becomes a legislature as well as a constitution-making body.', 'slate'),
        ('26 JAN 1950', 'The Constitution it made comes into force, and the Assembly becomes Parliament.', 'green'),
    ],
    'footer': ['THE SEATS', 'THE CHAIR', 'THE MOTION', 'THE DATE'],
    'caption': 'The first sitting is the moment sovereignty changes hands in a room: a body that '
               'London had not summoned, meeting to write a constitution nobody had authorised.',
    'note': 'The Objectives Resolution is the bridge from the first sitting to the Preamble: it is '
            'moved on 13 December 1946 and adopted on 22 January 1947.',
})

room({
    'key': 'ch01-assembly-adoption-room',
    'title': 'The Assembly adopts the Constitution, 26 November 1949',
    'aria': 'Plan of the Assembly chamber on the day of adoption, six cards, the question put, and '
            'four dated outputs from 1949 to 1950.',
    'room': HOUSE, 'room_h': 280.0,
    'room_caption': 'A House that has sat for two years, eleven months and eighteen days, taking '
                    'the last motion and then signing.',
    'actors': [
        ('RAJENDRA PRASAD · President of the Assembly', 'he puts the motion and declares it adopted', 'crimson'),
        ('B. R. AMBEDKAR · Drafting Committee', 'he defends the text article by article', 'indigo'),
        ('THE DRAFTING COMMITTEE · seven members', 'it settled the draft the House debated', 'amber'),
        ('THE MEMBERS · 284 who signed', 'they sign the copies on 24 January 1950', 'green'),
        ('THE HOUSE · 11 sessions', 'it sat from 9 December 1946 to 24 January 1950', 'slate'),
    ],
    'question': 'Does the House adopt the Constitution as settled by the Drafting Committee, and '
                'when does it come into force?',
    'output': [
        ('26 NOV 1949', 'The Constitution is adopted, and the House stands to sign it.', 'crimson'),
        ('24 JAN 1950', 'The last signatures, 284 members, and the House rises for the last time.', 'amber'),
        ('26 JAN 1950', 'Commencement: Articles 5 to 9 and 60 and the rest come into force.', 'green'),
        ('1950', 'Article 395 repeals the Act of 1935 and the Independence Act together.', 'indigo'),
    ],
    'footer': ['THE DRAFT', 'THE DEBATE', 'THE VOTE', 'THE COMMENCEMENT'],
    'caption': 'Adoption on 26 November 1949, commencement on 26 January 1950, and Article 395 as '
               'the single sentence that ends the Crown in India.',
    'note': 'Two years, eleven months and eighteen days of sitting, eleven sessions, and a text of '
            '395 articles and 8 schedules in the original.',
})


hub({
    'key': 'ch01-simon-hub',
    'title': 'The Indian Statutory Commission, 1927 to 1935: seven members, no Indian',
    'aria': 'A hub plate: the Simon Commission at the centre, with four spokes for composition, '
            'the clock, its powers, and what answered it.',
    'centre': ('THE INDIAN STATUTORY COMMISSION',
               'Section 41, Government of India Act 1919',
               ['Seven members of the British Parliament, chaired by Sir John Simon.'],
               'crimson'),
    'spokes': {
        'in': ('IN · COMPOSITION AND APPOINTMENT', [
            ('Who appointed it', 'The Baldwin government, on 8 November 1927, two years early'),
            ('Who sat on it', '7 members: 4 Conservative, 2 Labour, 1 Liberal, all British'),
            ('Who was absent', 'No Indian member, which is the insult the boycott answered'),
        ], 'indigo'),
        'clock': ('CLOCK · WHEN IT SAT AND REPORTED', [
            ('Appointed', '8 November 1927, under Section 41 of the Act of 1919'),
            ('Arrived in India', '3 February 1928, met with the slogan Simon, go back'),
            ('Reported', '1930, in 2 volumes, after 2 tours and a boycott'),
        ], 'slate'),
        'out': ('OUT · WHAT IT COULD AND COULD NOT DO', [
            ('Its power', 'To recommend, and nothing more: it was not an Act'),
            ('Its finding', 'Dyarchy had failed, and the provinces should be autonomous'),
            ('Its limit', 'It could not bind Parliament, or the princes, or the parties'),
        ], 'amber'),
        'after': ('AFTER · WHAT ANSWERED IT', [
            ('Round Tables', '3 conferences, 1930 to 1932, with Indians in the room'),
            ('White Paper', '1933, then a Joint Select Committee in 1934'),
            ('The statute', 'Government of India Act 1935, 321 sections, in force 1937'),
        ], 'green'),
    },
    'footer': 'A commission of inquiry that reported to Parliament, and was answered by a statute.',
    'caption': 'Seven members, none of them Indian, appointed two years early to report on a '
               'constitution the Indians had been promised a say in.',
    'note': 'Section 41 of the Act of 1919 promised a review after ten years, which is why 1929 was '
            'in every political calendar before the commission was appointed.',
})

PLATES = register(SPECS)
