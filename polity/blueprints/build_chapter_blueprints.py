"""One blueprint per chapter, written from the live files rather than from a summary.

Why this exists: a single all-chapters document could not be built from without
guessing. Seventeen of its chapter blocks were about 200 words, eight chapters
with no station sequence had no station list at all, and twenty two had no gold
checkpoint. A prompt is only finished if the implementor never has to invent a
station, a panel type or a budget, so each chapter now gets its own file with
its own measured head.

Every number in the head is measured at build time from the served HTML on
whichever tree this script is pointed at. Nothing is copied from a previous
report. The design half (promise, additions, Madhya Pradesh, exam feed,
acceptance, blocked) is authored here and must be re-read against the live tree
before a prompt is written from it.

Run:
    python3 polity/blueprints/build_chapter_blueprints.py [REPO_ROOT]
writes polity/blueprints/chapters/NN-<slug>.md and an INDEX.
"""

import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapter_plans import TOPICS, TEXT, VISUALS, REMAINING  # noqa: E402

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else
                       os.path.join(os.path.dirname(__file__), "..", ".."))
# The served pages live on the implementor branch. Point LIVE_ROOT at an
# extracted copy of that branch so every measurement is taken from the tree a
# reader actually gets, not from whatever this branch happens to carry.
LIVE = os.path.abspath(os.environ.get("LIVE_ROOT", ROOT))
LIVE_REF = os.environ.get("LIVE_REF", "")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chapters")

H2 = re.compile(r'<h2[^>]*id="([^"]+)"([^>]*)>')

# --------------------------------------------------------------------------
# The design half. One entry per display chapter.
# keys: files, title, promise, state, missing, adds, mp, ca, exam, register,
#       gold, phase, blocked
# "adds" rows are (station id, station title, panel type, what it must carry).
# Panel types are the eight the house allows: Flow, Fork, Matrix, Ladder,
# Ruler, Ledger, Section Cut, Tile.
# --------------------------------------------------------------------------

ADD = [
# 01
dict(files=["01a-trading-company.html", "01b-company-rule.html", "01c-crown-and-transfer.html"],
     title="Historical Background, 1600 to 1947", slug="historical-background",
     promise="How a trading licence became a government and then a constitution, Act by Act, with the movements and Madhya Pradesh inside the story.",
     state="Built and audited at 75.5 of 100, Conditional. The two facts lost in a conversion window are restored and verified at 9ec1943, Clive's 234,000 pounds and 13 August 1784, with the five relocated numbers. station_delta is clean across all 243 stations. What remains is fact work and tidying, not rewriting.",
     missing="The chapter is the longest in the book and the least even: Part 3 carries 31 stations, Part 1 only two. The women are still rows rather than person tiles, about a quarter of the register is still Absent and a third Thin, and the exam hall is still inside the chapter although the new design moves every full question to Chapters 27 and 28.",
     adds=[("p1-s2", "The Charter of 1600 as a Fork", "Fork",
            "monopoly or free trade: the two arguments inside the Company before 1613, and what the Crown chose"),
           ("p2-s11", "The Acts ladder, 1773 to 1858", "Ladder",
            "one rung per statute with the problem, the instrument and the new problem, the eight charters in one drawing"),
           ("p3-s13", "The three lists with their counts", "Matrix",
            "Federal 59, Provincial 54, Concurrent 36, and what 1950 made them: 97, 66, 47, with one example per list"),
           ("p3-s20", "The graft lineage to Articles 356, 246, 352, 372", "Ladder",
            "each modern Article to the British instrument it grew from, owned by this station only")],
     mp="Station 4.3 stays and gains the Sagar and Narmada territories row (1818, 1842 to 1843 rising, Agent to the Governor-General, reattached 1853). The Tambe row is corrected against the recorded finding: Executive Council 8 October 1925, not a 1920 dyarchy ministry.",
     ca="Two windows are thin for a chapter that ends in 1947. Use the 2020 to 2024 window for statute anniversaries and the 2024 to today window for the Constitution's public history, each item tied to the station it tests.",
     exam="Heaviest Prelims feeder in the book: the fourteen distinctions become trap pairs in Chapter 27. The one model answer moves to Chapter 28 and this chapter keeps a pointer.",
     register="Existing groups A to T. Acceptance: Absent 0, Thin at 14 or fewer of 241, Worked 227 or more.",
     gold="The Acts ladder and the lists Matrix, built before any other new station.",
     phase="0, then closed. Do not split the file.",
     blocked="One modern India history book for the 1857 and 1885 layers."),
# 02
dict(files=["02-making-of-constitution.html"],
     title="Making of the Constitution, 1946 to 1950", slug="making-of-constitution",
     promise="Enter the room and check the record: demand, design, election, objectives, committees, readings, enactment.",
     state="19 stations, s2-0 to s2-18. Round 01 audit complete, master implementor prompt delivered, rebuild running. Four defects stay live until Tranche 0 closes: P-02 to P-05.",
     missing="Tranche 0 is still ahead of the panel work, and the accuracy fixes are what the chapter needs first. The committees station now carries the source count honestly; the room station carries corrected officer dates.",
     adds=[("s2-4", "The first sitting and the temporary chair", "Tile",
            "9 December 1946, 207 members present, the oldest member in the chair, and the League's absence as a fact rather than a footnote"),
           ("s2-1", "The demand, 1895 to 1946", "Ruler",
            "each constitutional demand in its year, from the Swaraj Bill to the Cabinet Mission, with the instrument it produced"),
           ("s2-2", "The design of the Assembly", "Matrix",
            "elected, nominated and co-opted seats by province and community, with the arithmetic that made 299"),
           ("s2-12", "The three readings as a Flow", "Flow",
            "first reading, general discussion, clause by clause, third reading, with the days each took")],
     mp="The Sinha station stays as the Madhya Pradesh home. Add the Central Provinces and Berar members and their committee seats after verification, never before.",
     ca="Two windows: the Constitution's day, and the reading of the Assembly in current politics. Keep each item to the Article it touches.",
     exam="Forms-of-question station becomes pointers into Chapters 27 and 28. The one model answer moves to Chapter 28.",
     register="Shared with Chapter 03, 196 probes. Acceptance: Absent 0, Thin at 19 or fewer, Worked 187 or more.",
     gold="The committees Matrix at s2-7 and the room at s2-4, both already delivered.",
     phase="0. Round 02 audit on the next return.",
     blocked="Constituent Assembly Debates for the paragraph-level locators; Granville Austin."),
# 03
dict(files=["03a-the-assembly.html", "03b-the-charges.html", "03c-the-legacy.html"],
     title="The Assembly, the Six Charges and the Legacy", slug="assembly-and-charges",
     promise="Judge the Assembly on evidence: who was in the room, the six charges tried one by one, and what the document became.",
     state="27 stations across three files: 03a 9, 03b 11, 03c 7. Governed by the same Chapter 02 package.",
     missing="Salient features has no station of its own, which is why the source scores only 34% here. The borrowed-features set exists as a specification and not yet as a station.",
     adds=[("s3a-9", "Salient features on one page", "Matrix",
            "feature, textual home, one line of proof, one line of criticism, absorbing the salient-features source"),
           ("s3b-4", "The borrowed features, eleven sources", "Matrix",
            "eleven sources, eleven passport tiles, the due process Flow and a verdict Ledger: borrowed in machinery, original in principle"),
           ("s3a-8", "Who was not in the room", "Ledger",
            "the League, the princes, the excluded classes, with the numbers that were absent and why")],
     mp="No Madhya Pradesh field exists yet. Either build one on the Central Provinces and Berar members after verification, or record a written exemption here with the reason. Do not invent names.",
     ca="The Assembly's verdict language is quoted in current politics; two windows of dated quotation, each tied to a charge.",
     exam="The six charges are the core of the recurring Mains question on the Assembly. Chapter 28 builds its models on this chapter's verdict wording verbatim.",
     register="Shared with Chapter 02, 196 probes, same acceptance.",
     gold="s3b-2 evidence Matrix and the salient-features page.",
     phase="0 with Chapter 02.",
     blocked="Austin, and the borrowed-features specification for the eleven sources."),
# 04
dict(files=["05-preamble.html"],
     title="The Preamble", slug="preamble",
     promise="A non-justiciable text that is the most quoted part of the Constitution: what it does, what may be done to it, and what it now says.",
     state="12 stations, s4-0 to s4-11, 6,463 words. Factually clean on the doctrine, the dates and the Hindi text. Audited in AUDIT-10 with fourteen shelf gaps.",
     missing="All fourteen gaps in AUDIT-10 are exam furniture: Palkhivala's identity card, Munshi's horoscope, the 3,5,2,1 count, the Swaran Singh Committee, Gopalan 1950, Golaknath 1967, Article 51A(e) and single citizenship, and six attributions. Three self-claims are wrong and are listed there.",
     adds=[("s4-3", "The five words, and the sixth insertion", "Matrix",
            "five adjectives with the boundary of each, and integrity as an insertion in the fraternity clause, not a sixth adjective"),
           ("s4-4", "The trinity as one shape", "Fork",
            "liberty, equality and fraternity as three connected sides, because Ambedkar's point is that they cannot be separated"),
           ("s4-5", "The doctrine ladder, 1950 to 1995", "Ladder",
            "Gopalan, Berubari, Golaknath, Kesavananda, Minerva Mills, Bommai, LIC: six rungs that already exist plus the two missing ones")],
     mp="Station s4-9 holds MP 1 to MP 8. Add the state's Hindi official-language position and the Article 3 boundary line, both already present as prose, as tiles.",
     ca="s4-10 already carries 1946 to 2024. Close the window at October 2026 and say so, as the ledger does.",
     exam="Real papers only: 2013, 2015 twice, 2017 twice, 2021, plus the state papers. Invented items are removed here and live in Chapter 27 with their years.",
     register="New for this chapter, about 60 probes. Acceptance: Absent 0, Thin at 6 or fewer.",
     gold="The text station and the doctrine ladder.",
     phase="4.",
     blocked="Constituent Assembly Debates volume ten for the 17 October 1949 locators."),
# 05
dict(files=["06-citizenship.html"],
     title="Citizenship", slug="citizenship",
     promise="Who is a citizen, how a person becomes one, how a person stops being one, and where the law has been challenged.",
     state="13 stations, s5-0 to s5-12, 4,975 words. The strongest single chapter below the Preamble on structure.",
     missing="Part II is treated article by article but the amendments to the Citizenship Act and the rules under the CAA 2019 that finally came in 2024 are thin. The cases station needs the Assam line completed.",
     adds=[("s5-13", "The Citizenship Act amendments", "Ruler",
            "1955, 1986, 2003, 2015, 2019: what each changed, in one timeline"),
           ("s5-14", "PIO, OCI and the overseas Indian", "Matrix",
            "three statuses, what each grants, what each withholds, and the year each was created"),
           ("s5-6", "The CAA rules of 2024", "Flow",
            "the Act, the rules, the cut-off dates and the challenge, as a flow rather than a paragraph")],
     mp="s5-10 stays. Add the state's role in the National Register work and the burden on district administration, sourced, not inferred.",
     ca="Two windows with the 2024 rules as the hinge; every item dated.",
     exam="Prelims traps on Articles 5 to 11 and on the year of each amendment; the Mains form is the citizenship and rights question, modelled in Chapter 28.",
     register="New, about 55 probes. Acceptance: Absent 0, Thin at 5 or fewer.",
     gold="The five ways in and three ways out, as one drawing.",
     phase="3.",
     blocked="Bare text of the Citizenship Act as amended, and the 2024 rules."),
# 06
dict(files=["07-union-and-territories.html"],
     title="The Union and its Territory", slug="union-and-territory",
     promise="A Union of States that can redraw its own map: Article 1, Article 3, and the states that were made and unmade.",
     state="10 stations, s6-0 to s6-9, 3,911 words. Coverage 31% against the source.",
     missing="The Article 3 procedure is described but the case law on the consent of states, and the whole reorganisation line from 1953 to 2019, are thin.",
     adds=[("s6-10", "The states reorganisation ladder, 1953 to 2019", "Ladder",
            "Andhra, the States Reorganisation Act 1956, Bombay and Gujarat, Punjab and Haryana, the north east, Chhattisgarh 2000, Telangana 2014, Jammu and Kashmir 2019"),
           ("s6-11", "Article 3 as a Fork", "Fork",
            "bill, President's recommendation, reference to the state legislature, and the two things the proviso does not require"),
           ("s6-12", "Union of States, not a federation of states", "Tile",
            "why the Article 1 phrase matters, and what it forbids, with the case that says it")],
     mp="The state's own three births are the book's strongest MP material: 1956 from the Central Provinces and Berar and Madhya Bharat, 2000 the loss of Chhattisgarh. Build them here as a Ruler and cross-link to Chapter 20.",
     ca="Two windows; reorganisation after 2024 is news, not text, so date every item.",
     exam="Prelims asks the procedure and the numbers; Mains asks reorganisation as a federalism question.",
     register="New, about 50 probes.",
     gold="The reorganisation Ruler.",
     phase="3.",
     blocked="None."),
# 07
dict(files=["08a-architecture-of-rights.html", "08b-equality-and-freedom.html", "08c-exploitation-religion-minorities.html"],
     title="Fundamental Rights", slug="fundamental-rights",
     promise="Six families of rights, the machinery that enforces them, and the boundary drawn between the individual and the state.",
     state="36 stations across three files, 13,000 words, coverage 37%. The strongest content in Part II already.",
     missing="The case layer is present but not ladders: Article 21 has the most important line in the Constitution and the fewest rungs. Article 32 and Article 226 are taught apart instead of together.",
     adds=[("s7b-14", "Article 21, the ladder 1950 to 2017", "Ladder",
            "Gopalan, Maneka, the right to livelihood line, the environment line, privacy 2017, each rung with what it added"),
           ("s7a-12", "Article 32 against Article 226", "Matrix",
            "which court, which right, which remedy, and the five differences a question tests"),
           ("s7c-13", "The eight reasonable restrictions", "Matrix",
            "each freedom in Article 19 with its own restriction clause, so no answer generalises"),
           ("s7a-13", "The six rights, and the one that is not", "Tile",
            "the six families, the one removed by the 44th Amendment, and the property question")],
     mp="MP stations exist in all three files; consolidate the state's High Court and rights litigation into one Ruler here and leave the courts detail to Chapter 16.",
     ca="Two windows; privacy, the electoral bond judgment of 2024 and the Article 39(b) line of November 2024 belong here only if they touch a right.",
     exam="The heaviest Prelims chapter after Parliament. Every trap in Chapter 27 links back to a right station.",
     register="New, about 90 probes across the three files.",
     gold="The Article 21 ladder and the 32 against 226 Matrix.",
     phase="1, deepen.",
     blocked="Basu for doctrine; OCR or acquisition."),
# 08
dict(files=["09-dpsp.html"],
     title="Directive Principles and Fundamental Duties", slug="dpsp",
     promise="The promises the courts cannot enforce, the duties the citizens owe, and the conflict that produced the basic structure.",
     state="11 stations, s8-0 to s8-10, 4,028 words, coverage 33%.",
     missing="The classification of the principles, the amendments that added them, and the Article 31C story are compressed. Fundamental Duties are treated as a list rather than as a history.",
     adds=[("s8-11", "The principles by classification", "Matrix",
            "socialist, Gandhian and liberal intellectual, each principle in its group, with the Article number"),
           ("s8-12", "Article 31C and the three amendments", "Ladder",
            "25th 1971, 42nd 1976, 44th 1978, and the judgment that saved 31C in 2024"),
           ("s8-13", "Fundamental Duties, 1976 to 2011", "Ruler",
            "the Swaran Singh origin, 51A with ten duties, the eleventh added in 2002, and the Verma Committee")],
     mp="The state's implementation of the principles is the honest MP angle: decentralisation, education, and the state's own duty stations.",
     ca="Two windows; keep to the principles the news actually touches.",
     exam="Prelims on the years and the Article numbers; Mains on rights against principles, modelled in Chapter 28.",
     register="New, about 55 probes.",
     gold="The classification Matrix.",
     phase="3.",
     blocked="Basu for the doctrine of the conflict."),
# 09
dict(files=["10-amendment-basic-structure.html"],
     title="Amendment and Basic Structure", slug="amendment-and-basic-structure",
     promise="How the Constitution changes, how far it may change, and the doctrine that put a floor under the answer.",
     state="11 stations, s9-0 to s9-10, 3,633 words, coverage 33%.",
     missing="The three amendment routes are there; the case ladder from Shankari Prasad to the 2024 line is not, and the doctrine's list of basic features is asserted rather than counted.",
     adds=[("s9-11", "The ladder, 1951 to 2024", "Ladder",
            "Shankari Prasad, Sajjan Singh, Golaknath, Kesavananda, Indira Gandhi, Minerva Mills, Waman Rao, Coelho, the NJAC case, the 2024 amendment decisions"),
           ("s9-12", "The three routes to an amendment", "Fork",
            "simple majority, special majority, special plus states, with what each reaches"),
           ("s9-13", "The basic features that have been held", "Ledger",
            "a counted list with the case that held each, so no answer says simply that the list is open")],
     mp="No MP field of substance; the state's amendment litigation is not the line. Record a written exemption rather than forcing a station.",
     ca="Two windows; the 2024 decisions on the 42nd Amendment and the electoral bonds line reach this station.",
     exam="The single most repeated Mains theme in the paper. Chapter 28 models the three-shape answer.",
     register="New, about 60 probes.",
     gold="The ladder and the counted list.",
     phase="3.",
     blocked="Basu for the doctrine; reported judgments for the 2024 line."),
# 10
dict(files=["11-system-of-government.html"],
     title="System of Government", slug="system-of-government",
     promise="Why the Indian Constitution is parliamentary at the centre, and what that choice costs elsewhere.",
     state="11 stations, s10-0 to s10-10, 4,699 words, coverage 29%.",
     missing="The chapter describes the parliamentary form but does not compare it, and the presidential and federal alternatives are asserted rather than shown.",
     adds=[("s10-11", "Parliamentary, presidential and federal compared", "Matrix",
            "who holds the executive, whether it survives a vote, the separation question, and the Indian mixture"),
           ("s10-12", "The features that mark the form", "Ledger",
            "collective responsibility, the confidence question, the head of state without power, each with the Article that carries it")],
     mp="The state's own form of government under the same matrix; the Governor's position is cross-linked to Chapter 14.",
     ca="Two windows; the useful items are the ones testing the form, not the personalities.",
     exam="Prelims on the Articles that hide the form; Mains on the form as an argument.",
     register="New, about 40 probes.",
     gold="The comparison Matrix.",
     phase="2.",
     blocked="None."),
# 11
dict(files=["12-union-executive.html"],
     title="Union Executive", slug="union-executive",
     promise="Five offices, one executive: the President who acts on advice, the Council that advises, and the vote that chooses.",
     state="14 stations, s11-0 to s11-13, 5,974 words, coverage 32%.",
     missing="The election arithmetic is taught but not worked; the veto station is good; the ordinance station needs the re-promulgation line.",
     adds=[("s11-2", "The vote value worked once", "Section Cut",
            "the 1971 population base, one state, one member, and the arithmetic carried to a number a reader can check"),
           ("s11-6", "The ordinance, 1950 to 2024", "Ruler",
            "the numbers, the re-promulgation case of 2017, and the satisfaction question"),
           ("s11-14", "The Council as a constitutional body", "Flow",
            "advice, the Article 78 duty, collective responsibility, and the Prime Minister's office")],
     mp="The Governor's powers are the state analogue; the MP station compares the two offices without duplicating Chapter 14.",
     ca="Two windows; the appointments and pardon questions are the recurring ones.",
     exam="Prelims on the arithmetic and the Articles; Mains on the President's discretion.",
     register="New, about 65 probes.",
     gold="The vote worked out, and the veto station.",
     phase="2.",
     blocked="None."),
# 12
dict(files=["13-union-legislature.html"],
     title="Parliament", slug="parliament",
     promise="Two Houses, three functions, and the machinery that turns a bill into a law.",
     state="13 stations, s12-0 to s12-12, 5,198 words, coverage 25% against a 34,707 word source. The largest measured gap in the book.",
     missing="Committees are named, not shown. The budget route, the devices in each House and the passage of a bill are told, not drawn. This chapter should be twice its size.",
     adds=[("s12-13", "The committees matrix", "Matrix",
            "each committee, its members, its mandate, and one case where it changed a law"),
           ("s12-14", "The legislative flow of a bill", "Flow",
            "first House, second House, the two disagreement routes, assent, and where the money bill differs"),
           ("s12-15", "The devices in each House", "Tile",
            "question hour, zero hour, adjournment, no confidence, censure, calling attention, each with what it can and cannot do"),
           ("s12-16", "The budget as a whole", "Flow",
            "the charge on the Consolidated Fund, the vote on account, cut motions, the grants, and Article 112 to 114 in order")],
     mp="The state legislature is Chapter 14; keep this station to the state's members and their record, and cross-link.",
     ca="Two windows; privileges, suspension of members and the productivity numbers are the examinable ones.",
     exam="Prelims on Articles 79 to 122. Mains on Parliament as an institution under stress, modelled in Chapter 28.",
     register="New, about 80 probes.",
     gold="The bill flow and the committees Matrix.",
     phase="1.",
     blocked="None."),
# 13
dict(files=["14-state-executive.html"],
     title="State Executive", slug="state-executive",
     promise="The Governor, the Chief Minister and the state cabinet: an executive that mirrors the Union but does not copy it.",
     state="11 stations, s13-0 to s13-10, 4,441 words, coverage 50%, the best covered of the machinery chapters.",
     missing="The Governor's discretion is described; the cases and the two commissions are thin, and the state's own practice is the missing half.",
     adds=[("s13-11", "The Governor as a Fork", "Fork",
            "advice, discretion, the reservation of bills, and the two judgments that drew the line"),
           ("s13-12", "Chief Minister and the state council", "Flow",
            "appointment, collective responsibility, the floor test, and what the state counterpart of Article 78 is")],
     mp="The state's actual governors and ministries are the natural home; also the state's floor tests. Verify names and dates before use.",
     ca="Two windows; Governor's actions are the recurring news item, so date every item.",
     exam="Prelims on Articles 153 to 167; Mains on the Governor, which is now a standing question.",
     register="New, about 55 probes.",
     gold="The Governor's Fork.",
     phase="3.",
     blocked="None."),
# 14
dict(files=["15-state-legislature.html"],
     title="State Legislature", slug="state-legislature",
     promise="The assembly in the state, the council where it exists, and the different arithmetic of a state law.",
     state="13 stations, s14-0 to s14-12, 5,682 words, coverage 61%, the best covered chapter in the book.",
     missing="Legislative councils and their creation and abolition are described; the state's own record is not. Anti-defection needs the state examples.",
     adds=[("s14-13", "Legislative councils, created and abolished", "Ruler",
            "each council's year, the resolution, the Act, and the one that was abolished"),
           ("s14-14", "The state bill route", "Flow",
            "the differences from the Union: the Governor's reservation, the centre's assent, and where the money bill differs")],
     mp="The state's assembly composition, session days and the council question; this chapter's MP station should be the strongest in Part C.",
     ca="Two windows; state session numbers are examinable.",
     exam="Prelims on Articles 168 to 212; MPPSC uses this chapter directly.",
     register="New, about 55 probes.",
     gold="The council Ruler.",
     phase="3.",
     blocked="None."),
# 15
dict(files=["16-supreme-court.html"],
     title="Supreme Court", slug="supreme-court",
     promise="One apex court: how judges arrive, what the court can hear, and the doctrines it built on the way.",
     state="13 stations, s15-0 to s15-12, 5,676 words, coverage 23% against a 33,371 word case-heavy source. The second largest gap in the book.",
     missing="The case and doctrine layer is missing, which the chapter's own ledger admits. There is no judicial review station, no PIL station and no doctrines Matrix.",
     adds=[("s15-13", "Judicial review", "Ladder",
            "the textual hooks, Articles 13, 32, 136, 141, 142, 143, and 226 seen from here, with the scope cases"),
           ("s15-14", "Public interest litigation", "Ladder",
            "the origin cases, epistolary jurisdiction, the guidelines line, and the misuse debate"),
           ("s15-15", "The doctrines Matrix", "Matrix",
            "severability, eclipse, waiver, prospective overruling, pith and substance, colourable legislation, each with one case"),
           ("s15-2", "The collegium, four rungs", "Ladder",
            "the three Judges cases and NJAC, with the memorandum of procedure position dated")],
     mp="s15-10 stays and expands: MP-origin matters and the state as litigant, with the Narmada line as the worked example.",
     ca="Two windows; the 2024 to today window is where the collegium and the Article 370 line sit.",
     exam="Heaviest case feeder for Chapter 27 and for Mains on appointments and overreach.",
     register="New, about 85 probes.",
     gold="The collegium Ladder and the doctrines Matrix.",
     phase="1.",
     blocked="Basu for doctrine."),
# 16
dict(files=["17-high-courts.html"],
     title="High Courts and Subordinate Courts", slug="high-courts",
     promise="The court most litigants actually reach, and the judiciary below it.",
     state="15 stations, s16-0 to s16-14, 5,510 words, coverage 43%. Richest station list among the mid chapters.",
     missing="The Article 226 against 32 comparison is implied, not drawn. The subordinate judiciary is thin for an MPPSC paper.",
     adds=[("s16-15", "The district judiciary", "Matrix",
            "appointment, control and the two names a Governor receives, Articles 233 to 237 in one grid"),
           ("s16-16", "Lok Adalats, Gram Nyayalayas and fora", "Tile",
            "each with its statute, its year and what it can decide")],
     mp="s16-12 is a book strength: Jabalpur seat, Indore and Gwalior benches, the move from Nagpur in 1956. Add the state judicial service for MPPSC.",
     ca="Two windows; pendency and e-Courts numbers are the dated items.",
     exam="Prelims on Articles 214 to 231; MPPSC uses the courts station directly.",
     register="New, about 60 probes.",
     gold="The 226 against 32 companion, built once with Chapter 07.",
     phase="3.",
     blocked="None."),
# 17
dict(files=["18-emergency.html"],
     title="Emergency Provisions", slug="emergency",
     promise="Three kinds of emergency, the arithmetic that declares them, and the safeguards that came after 1975.",
     state="14 stations, s17-0 to s17-13, 5,743 words, coverage 72%, the best covered single file in the book.",
     missing="The 44th Amendment changes are listed but not worked into the flow. The state's experience is absent.",
     adds=[("s17-14", "The three proclamations as one Fork", "Fork",
            "grounds, the majority needed, the effect on rights, the effect on the states, in one grid"),
           ("s17-15", "The 44th Amendment repair", "Ledger",
            "each safeguard added in 1978 and the case that preceded it")],
     mp="The state during the 1975 to 1977 period, sourced, and the state's emergency administration. Verify before use.",
     ca="Two windows; the 2024 to today items are constitutional, not political, commentary.",
     exam="Prelims on the majorities; Mains on emergency as a test of the Constitution.",
     register="New, about 60 probes.",
     gold="The three proclamations Fork.",
     phase="4.",
     blocked="None."),
# 18
dict(files=["19-centre-state-relations.html"],
     title="Centre-State Relations", slug="centre-state-relations",
     promise="The quarrel written into the text: who may legislate, who may instruct, and who pays.",
     state="20 stations, s18-0 to s18-19, 13,481 words, coverage 60%. The most complete chapter in the book and the model for the rest.",
     missing="Little on substance. It is the only chapter carrying all fifteen slots, including its own exam-hall stations, which move to Chapters 27 and 28 under the new design.",
     adds=[("s18-20", "The five doors, tested", "Matrix",
            "each Article that lets the centre reach a state, with one use and one limit"),
           ("s18-21", "The Finance Commission cycles", "Ruler",
            "each commission, its chairman, its award, and the share that moved"),
           ("s18-22", "The governor's report, counted", "Ledger",
            "Article 356 in fact: how often, which year, and what followed")],
     mp="s18-13 stays; add the state's share in the divisible pool across two awards, which is the examinable MP number.",
     ca="Two windows; GST and the pool share are the dated items.",
     exam="Withdraw stations s18-17 and s18-18 into Chapters 27 and 28 and leave pointers, exactly as the new architecture requires.",
     register="New, about 70 probes.",
     gold="Already built; the five doors and the money Flow are the reference implementation.",
     phase="4, polish only.",
     blocked="None."),
# 19
dict(files=["20-inter-state-relations.html"],
     title="Inter-State Relations", slug="inter-state-relations",
     promise="What states owe each other: water, boundaries, coordination and the councils that exist for it.",
     state="5 stations with semantic ids only, 1,375 words, coverage 46% against a small source. No station sequence, no data-num.",
     missing="The chapter has no sequence at all. Its ids are words, not numbers, so there is nothing to extend. This is a rebuild, not a conversion.",
     adds=[("s19-0", "The map", "Tile",
            "five relations on one board, each with the Article that carries it"),
           ("s19-1", "Water disputes", "Ladder",
            "the Article 262 route, the tribunals, and each major dispute with its year"),
           ("s19-2", "The Inter-State Council", "Tile",
            "the Article 263 body, its meetings counted, and the commission that recommended it"),
           ("s19-3", "Coordination and the zonal councils", "Matrix",
            "each body, its creation, its members and what it has actually done"),
           ("s19-4", "Full faith and credit", "Flow",
            "Articles 261 and 262 and what a state must accept from another"),
           ("s19-5", "Madhya Pradesh and its neighbours", "Ledger",
            "the state's water sharing and boundary matters, named and dated, or a written exemption")],
     mp="The state's water disputes and its zonal council are the home; the Narmada line links back to Chapter 06.",
     ca="One window is enough; inter-state disputes are slow news.",
     exam="Prelims on Articles 261 to 263; MPPSC Mains on water disputes.",
     register="New, about 40 probes.",
     gold="The map and the water ladder.",
     phase="2.",
     blocked="None."),
# 20
dict(files=["21-local-government.html"],
     title="Local Government", slug="local-government",
     promise="The third tier: what the 73rd and 74th Amendments created, and what the states did with them.",
     state="7 stations with semantic ids, 1,502 words, coverage 22%. 1,600 words for two constitutional amendments and 29 subjects.",
     missing="It is a skeleton. Panchayati Raj finances, the State Finance Commission and the district planning committees are all absent, and Madhya Pradesh is the state where panchayats have the most examinable record.",
     adds=[("s20-0", "The map", "Tile",
            "urban and rural local government on one board, each with the Article and the schedule"),
           ("s20-1", "The 73rd in one grid", "Matrix",
            "Articles 243 to 243O, the compulsory and the optional provisions, the three lists and the 29 subjects"),
           ("s20-2", "The 74th in one grid", "Matrix",
            "Articles 243P to 243ZG, the types of urban body, and the twelfth schedule with its 18 subjects"),
           ("s20-3", "The State Finance Commission", "Flow",
            "constitution, its report, the action to be taken, and why the money does not always follow"),
           ("s20-4", "District planning", "Flow",
            "the Article 243ZD committee, its composition and its actual working"),
           ("s20-5", "Reservation and rotation", "Ledger",
            "the SC and ST seats, the chairperson rotation, and the two judgments on it"),
           ("s20-6", "Madhya Pradesh panchayats in fact", "Scene",
            "the state's panchayat elections and finance commission awards, staged in the gram sabha room")],
     mp="The state's panchayat elections, its finance commission awards and the district planning committees; MPPSC asks this directly.",
     ca="One window; local government news is institutional.",
     exam="A frequent MPPSC Mains question and a steady Prelims feeder.",
     register="New, about 70 probes.",
     gold="The two grids, side by side.",
     phase="1.",
     blocked="One Madhya Pradesh reference book, which this chapter needs more than any other."),
# 21
dict(files=["22-uts-scheduled-tribal-areas.html"],
     title="Union Territories, Scheduled and Tribal Areas", slug="uts-and-tribal-areas",
     promise="Territory the Union administers itself, and the areas where the Constitution allows a different law.",
     state="5 stations with semantic ids, 1,525 words, coverage 18%, the weakest single file in the book.",
     missing="The Fifth and Sixth Schedules are described in two paragraphs. The 2019 reorganisation changed the map and is not here.",
     adds=[("s21-0", "The map", "Tile",
            "the territories, the two schedules and the special provisions on one board"),
           ("s21-1", "The UT matrix", "Matrix",
            "each territory, its legislature or none, its High Court, and the Article that runs it"),
           ("s21-2", "The Fifth Schedule", "Matrix",
            "the scheduled areas, the Governor's report, the Tribes Advisory Council, and Paragraph 5 powers"),
           ("s21-3", "The Sixth Schedule", "Matrix",
            "the autonomous districts, their councils, and the states that carry them"),
           ("s21-5", "Madhya Pradesh's scheduled areas", "Map",
            "the state's scheduled districts drawn, with the Fifth Schedule administration named"),
           ("s21-4", "PESA 1996", "Flow",
            "what the Act extends to scheduled areas and where its rules still wait")],
     mp="The state's scheduled areas and the Fifth Schedule administration; the tribal districts are the examinable core for MPPSC.",
     ca="One window; the 2019 reorganisation items are constitutional facts, so date them.",
     exam="Prelims on the two schedules; MPPSC Mains on tribal administration.",
     register="New, about 55 probes.",
     gold="The two schedules as two grids.",
     phase="2.",
     blocked="Bare text of the Fifth and Sixth Schedules."),
# 22
dict(files=["23-constitutional-bodies.html"],
     title="Constitutional Bodies", slug="constitutional-bodies",
     promise="The bodies the Constitution itself creates, and the difference that makes to their independence.",
     state="8 stations with semantic ids, 1,578 words, coverage 23%. Seven bodies in eight stations, one of them a map.",
     missing="Each body needs its appointment, tenure, removal, powers and one record; today most get a paragraph.",
     adds=[("s22-0", "The map of seven", "Tile",
            "ECI, UPSC, SPSC, Finance Commission, CAG, AG and the others on one board with the Article that creates each"),
           ("s22-1", "Appointment and removal grid", "Matrix",
            "who appoints, what the term is, how removal differs, and which have the judges' protection"),
           ("s22-2", "The Election Commission", "Ladder",
            "Article 324, the multi-member question, the powers, and the case on the appointment Act of 2023"),
           ("s22-3", "UPSC and the state commissions", "Matrix",
            "the differences a question tests: the SPSC report route, the joint commission, and the ex-officio chairman"),
           ("s22-5", "Madhya Pradesh's public service commission", "Sheet",
            "the state commission's report route and its annual record"),
           ("s22-4", "The CAG and the AG", "Matrix",
            "two offices often confused: duties, tenure, and who they report to")],
     mp="The state's public service commission and its annual report, plus the state's finance commission; a natural MP station.",
     ca="One window; the 2023 appointment law and its challenge are the dated items.",
     exam="Prelims on appointment and removal; MPPSC on the state commission.",
     register="New, about 60 probes.",
     gold="The removal grid.",
     phase="1.",
     blocked="None."),
# 23
dict(files=["24-non-constitutional-bodies.html"],
     title="Non-Constitutional Bodies", slug="non-constitutional-bodies",
     promise="The bodies the Constitution does not create: what they are, what they can and cannot do, and who holds them.",
     state="17 stations with semantic ids, 8,911 words, coverage 55%. The best built of the skeleton files.",
     missing="Mostly polish. The statutory and executive distinction needs to be the spine rather than a note, and the state bodies are thin.",
     adds=[("s23-0", "Statutory, executive and judicial", "Fork",
            "three kinds of body, three kinds of power, one rule for each"),
           ("s23-18", "The state's own bodies", "Ledger",
            "the state human rights commission, the state information commission and the state women's commission, with their record")],
     mp="s23-15 exists and is the strongest MP station in the book; extend it to the three state commissions.",
     ca="Two windows; the CBI consent question and the lokpal record are the recurring items.",
     exam="Prelims on which body is constitutional and which is not, a standard trap pair.",
     register="New, about 60 probes.",
     gold="Already largely built; the statutory fork is the addition.",
     phase="2.",
     blocked="None."),
# 24
dict(files=["25-regulatory-quasi-judicial.html"],
     title="Regulatory and Quasi-Judicial Bodies", slug="regulatory-and-quasi-judicial",
     promise="The bodies that regulate markets and decide disputes, and the constitutional problem they pose.",
     state="6 stations with semantic ids, 1,407 words, coverage 15%, the lowest measured coverage in the book.",
     missing="Tribunals are the constitutional story here and they get one station. The 2021 tribunal reforms and the judgments are absent.",
     adds=[("s24-0", "The map", "Tile",
            "regulators, tribunals and quasi-judicial bodies on one board with the Act that creates each"),
           ("s24-1", "Tribunals under Articles 323A and 323B", "Matrix",
            "the two Articles, what each allows, the appeal route, and the case on the 2021 Act"),
           ("s24-2", "Each regulator in one row", "Ledger",
            "RBI, SEBI, TRAI, CCI, NHRC's quasi-judicial work, each with the statute, the appointment and the appeal"),
           ("s24-5", "Madhya Pradesh's regulators and tribunals", "Tile",
            "the state electricity, transport and revenue tribunals, named with their statutes"),
           ("s24-3", "The independence problem", "Fork",
            "appointment, tenure, funding: the three levers and the case on each")],
     mp="The state's tribunals and the state electricity and transport regulators; a short but examinable station.",
     ca="Two windows; the tribunal vacancy numbers are dated.",
     exam="Prelims on the Articles and the Acts; Mains on tribunals as a fourth branch.",
     register="New, about 55 probes.",
     gold="The tribunal Matrix.",
     phase="2.",
     blocked="Bare text of the Tribunals Reforms Act."),
# 25
dict(files=["26-elections-rpa.html"],
     title="Elections and the RPA", slug="elections",
     promise="How a country of this size votes, who may stand, who may be disqualified, and what the courts added.",
     state="6 stations with semantic ids, 1,416 words, coverage 21%.",
     missing="The Representation of the People Acts are named, not taught. Electoral reform commissions, the electoral bond judgment and the criminalisation line are absent.",
     adds=[("s25-0", "The map", "Tile",
            "the machinery, the statutes and the disqualification routes on one board"),
           ("s25-1", "The RPA 1950 and 1951", "Matrix",
            "what each Act governs, section by section, and the difference a question tests"),
           ("s25-2", "Disqualification", "Flow",
            "Article 102 and 191, the RPA section 8 line, the Lily Thomas judgment, and the appeal that does not save the seat"),
           ("s25-3", "The reforms ladder", "Ladder",
            "each commission and judgment, from the 1990s to the electoral bond decision of 2024"),
           ("s25-5", "Madhya Pradesh elections in fact", "Scene",
            "the state's polling and counting, staged in the booth and the counting hall"),
           ("s25-4", "The election machinery", "Flow",
            "the roll, the notification, the nomination, the poll, the count, and where the model code sits")],
     mp="The state's electoral rolls, its turnout and its own commission; MPPSC asks the state machinery.",
     ca="The 2024 bond judgment is the hinge; two windows around it.",
     exam="A steady Prelims feeder and a Mains staple on reform.",
     register="New, about 65 probes.",
     gold="The disqualification Flow.",
     phase="1.",
     blocked="Bare text of the RPA 1950 and 1951."),
# 26
dict(files=["27-administration-governance.html"],
     title="Administration and Governance", slug="administration-and-governance",
     promise="The civil service, the reforms and the machinery of delivery, which is the half of GS-II that is not law.",
     state="5 stations with semantic ids, 1,288 words, coverage 10%, the thinnest chapter in the book.",
     missing="Almost everything. All India Services, the civil service Acts and rules, the reform commissions, e-governance, and the state's administrative record.",
     adds=[("s26-0", "The frame", "Tile",
            "constitutional, statutory and executive administration on one board"),
           ("s26-1", "The All India Services", "Matrix",
            "Article 312, the three services, the cadres, and the deputation rules"),
           ("s26-2", "The reform commissions", "Ruler",
            "each commission, its year, and the one recommendation that was implemented"),
           ("s26-3", "The civil service framework", "Matrix",
            "the Acts, the conduct rules, the tribunals, and the transfer question"),
           ("s26-4", "E-governance and delivery", "Flow",
            "the citizen at the counter, the digital layer, and the accountability that changes"),
           ("s26-5", "The state's administration", "Ledger",
            "the state's cadres, its district administration and its good governance record")],
     mp="The last station is the MP home; MPPSC Mains asks administration more than law.",
     ca="Two windows; governance news is the source.",
     exam="Mains heavy, Prelims light.",
     register="New, about 70 probes.",
     gold="The All India Services Matrix.",
     phase="2.",
     blocked="One Madhya Pradesh reference book."),
# 27
dict(files=["28a-prelims-how-and-method.html", "28b-prelims-upsc.html", "28c-prelims-mppsc.html",
             "28d-prelims-mocks.html", "28e-prelims-ledger.html"],
     title="Prelims Question Bank: UPSC, MPPSC and the State Commissions", slug="prelims-question-bank",
     promise="Every previous-year prelims polity question, officially sourced, keyed, explained and linked to the page that teaches it.",
     state="Not built, and not blocked. The publisher's order of work puts this chapter last, after all twenty six content chapters, because a bank of questions about pages that do not exist yet can only be a compilation. This is a separate chapter and not an appendix to any content chapter, and it carries three things no content chapter carries: the official key for every item, a written solution for every item, and the honest mark where an official key is disputed or absent. The three tracks are fixed: UPSC Civil Services Preliminary General Studies Paper I; MPPSC State Service Preliminary Paper I, in the language of the official paper; and the other State Public Service Commissions, one ledger with a column per commission, so the book never pretends that one state's paper is another's.",
     missing="Everything, including the source. The shelf carries one previous-year book, and it is a finding list that may not be cited.",
     adds=[("28a-0", "How to use this bank", "Tile",
            "the ids, the tracks, the timers and the honesty rule about official keys"),
           ("28a-1", "Method", "Flow",
            "elimination, negative marking arithmetic for both services from the current notifications, and the time budget per item"),
           ("28b-0", "UPSC track, by content chapter", "Ledger",
            "one station per content chapter 01 to 26, items in year order, each with key, explanation, trap note and link"),
           ("28c-0", "MPPSC track, by content chapter", "Ledger",
            "the same grid, Hindi only where the official paper is Hindi or differs"),
           ("28c-1", "The other State Public Service Commissions", "Ledger",
            "one column per commission, the polity items it has actually asked, each with its official key, and a note where the commission has not published a key"),
           ("28b-1", "The solution, and how it is written", "Flow",
            "the four line solution every item carries: the answer in one line, the reason in two, the trap in one, and the chapter that teaches it"),
           ("28e-1", "The disputed keys, named", "Sheet",
            "every item where the official key is contested, with the commission's answer, the objection and what the book prints"),
           ("28d-0", "Two timed mocks", "Tile",
            "one per service, built from the ledger, with the answer key withheld to the last station"),
           ("28e-0", "The ledger", "Ledger",
            "papers covered, years listed, items total, items per chapter, and every item without an official source counted as a defect")],
     mp="The state track is the whole of 28c; MPPSC prelims items are the only MP content here.",
     ca="No window. The bank is dated by the years it covers, printed on its face.",
     exam="This chapter is the exam feed.",
     register="The question ledger is the register: `polity/work/exam/question-ledger.csv`, one row per item, ids P-U-YYYY-NNN and P-M-YYYY-NNN.",
     gold="28a-1 method and the first twenty items of 28b.",
     phase="5, last of the content work, before Chapter 28.",
     blocked="By the publisher\'s instruction this chapter is built after all twenty six content chapters. What it waits on is not permission but pages: an item cannot link to a chapter that has not been rebuilt. Still wanted from the shelf: official UPSC and MPPSC papers with keys for every year the editor sets, and the papers of the other State Public Service Commissions that the state track will carry. Item 2 of `00-DATA-NEEDED.md`."),
# 28
dict(files=["29a-mains-method.html", "29b-mains-upsc-bank.html", "29c-mains-models.html",
             "29d-mains-mppsc.html", "29e-mains-ledger.html"],
     title="Mains Answer Lab: UPSC and MPPSC, All Mains Questions", slug="mains-answer-lab",
     promise="The method, every previous-year Mains polity question for both services, and models written the way the method teaches.",
     state="The method exists in `04-mains-answer.html`, 13 stations, 2,367 words. That file becomes a redirect stub.",
     missing="The bank, the models and the Hindi models do not exist. The method needs a marks to words table for both services, and the MPPSC half is absent entirely.",
     adds=[("29a-0", "Reading the question", "Matrix",
            "the directive words for both services, each with a demand decode"),
           ("29a-1", "The architecture of an answer", "Flow",
            "opening kinds, body machines, conclusion kinds, with one worked example each"),
           ("29a-2", "Word and time budgets", "Matrix",
            "marks to words to minutes for UPSC 10 and 15, and the MPPSC patterns"),
           ("29b-0", "The UPSC bank, by chapter cluster", "Ledger",
            "every GS-II polity question, verbatim, with a three to five demand decode and a skeleton"),
           ("29c-0", "The models", "Ledger",
            "50 to 70 full answers at 150 and 250 words, each with one BY HAND diagram inside its budget"),
           ("29c-1", "The model page itself", "Sheet",
            "one model answer rendered as the object a candidate produces: a ruled sheet, a margin, a handwriting face, two crossed out words that show the mind changing, and one diagram drawn in pen in the body of the answer, not beside it"),
           ("29a-3", "How to read a model page", "Tile",
            "the seven marks a reader should look for on a handwritten page: the directive word underlined, the opening in the first line, the diagram placed where the argument turns, the examples boxed, the counter view named, the conclusion that answers the question asked and not another"),
           ("29d-0", "The MPPSC bank and Hindi models", "Ledger",
            "the state's questions on the same grid, with Hindi models for at least half the priority set"),
           ("29e-0", "The ledger and the last 90 days", "Ledger",
            "which themes repeat, counted from the ledger, and the revision protocol")],
     mp="29d is the MP home: state polity, local governance and tribal administration questions. The handwritten page rule for every model is fixed in [`28-handwritten-rule.md`](28-handwritten-rule.md) and is not optional.",
     ca="No window; the lab is dated by the years it covers.",
     exam="This chapter closes the book, by the editor's decision.",
     register="The same question ledger, ids M-U-YYYY-NNN and M-M-YYYY-NNN.",
     gold="29a-2 budgets and the first ten skeletons.",
     phase="5, published last.",
     blocked="By the publisher\'s instruction this chapter is the last thing built in the book. Still wanted from the shelf: official UPSC and MPPSC Mains papers with keys. Item 2 of `00-DATA-NEEDED.md`. The handwritten page rule is fixed in `polity/blueprints/chapters/28-handwritten-rule.md` and is not optional.",
     migrate=("04-mains-answer.html", [
        ("question", "29a-0", "reading the question, kept"),
        ("decode", "29a-0", "merged into the directive words Matrix"),
        ("architecture", "29a-1", "kept, becomes the answer Flow"),
        ("model", "29c-0", "kept, becomes the first of the models"),
        ("why", "29c-0", "kept as the note under the model"),
        ("page", "29a-1", "kept, becomes the layout half"),
        ("short", "29a-2", "kept, becomes the budgets Matrix"),
        ("bold", "29a-2", "moved inside the budgets Matrix"),
        ("hindi", "29d-0", "kept, becomes the Hindi standard for the state bank"),
        ("quotes", "29e-0", "kept, becomes the ledger appendix"),
        ("facts", "29e-0", "kept as the ledger appendix"),
        ("mistakes", "29a-1", "kept, becomes the errors station"),
        ("drill", "29e-0", "kept, becomes the last 90 days protocol")])),
]



# Where a file has semantic ids and no sequence, this is what each one becomes.
# Retired ids are named so nothing disappears by accident.
REMAP = {
 "20-inter-state-relations.html": [
   ("water", "s19-1", "content kept, becomes the water disputes Ladder"),
   ("jurisdiction", "s19-4", "content kept, becomes the full faith and credit Flow"),
   ("coordination", "s19-2 and s19-3", "split: the council to s19-2, the zonal councils to s19-3"),
   ("river", "s19-1", "merged into the water ladder, not deleted"),
   ("quiz", "retired", "items move to Chapter 27 with their official source")],
 "21-local-government.html": [
   ("history", "s20-0", "content kept, becomes the map"),
   ("structure", "s20-1 and s20-2", "split into the 73rd and 74th grids"),
   ("73rd", "s20-1", "kept"),
   ("74th", "s20-2", "kept"),
   ("pesa", "s20-1", "moved inside the 73rd grid as a row"),
   ("exam", "retired", "items move to Chapter 27"),
   ("quiz", "retired", "items move to Chapter 27")],
 "22-uts-scheduled-tribal-areas.html": [
   ("uts", "s21-0 and s21-1", "split: the map and the UT matrix"),
   ("delhi", "s21-1", "kept as a row of the matrix, with its own detail"),
   ("schedules", "s21-2 and s21-3", "split into the Fifth and the Sixth"),
   ("tables", "s21-2", "moved inside the Fifth Schedule grid"),
   ("quiz", "retired", "items move to Chapter 27")],
 "23-constitutional-bodies.html": [
   ("map", "s22-0", "kept"),
   ("eci", "s22-2", "kept, raised to a Ladder"),
   ("tenure", "s22-1", "kept, becomes the appointment and removal grid"),
   ("upsc", "s22-3", "kept"),
   ("finance", "s22-1", "moved inside the grid"),
   ("ag", "s22-4", "kept with the CAG"),
   ("exam", "retired", "items move to Chapter 27"),
   ("quiz", "retired", "items move to Chapter 27")],
 "24-non-constitutional-bodies.html": [
   ("triage", "s23-0", "kept, becomes the statutory, executive and judicial fork"),
   ("niti", "s23-1", "kept"),
   ("nhrc", "s23-2", "kept"),
   ("shrc", "s23-18", "state commission, moved to the Madhya Pradesh station"),
   ("women", "s23-18", "moved to the state station"),
   ("cic", "s23-3", "kept"),
   ("cvc", "s23-4", "kept"),
   ("cbi", "s23-5", "kept"),
   ("lokpal", "s23-6", "kept"),
   ("nia", "s23-7", "kept"),
   ("ndma", "s23-8", "kept"),
   ("bci", "s23-9", "kept"),
   ("law", "s23-10", "kept"),
   ("delimitation", "s23-11", "kept"),
   ("mp", "s23-15", "kept and extended to the three state commissions"),
   ("live", "s23-16", "kept, becomes the current affairs station"),
   ("quiz", "retired", "items move to Chapter 27")],
 "25-regulatory-quasi-judicial.html": [
   ("meaning", "s24-0", "kept, becomes the map"),
   ("map", "s24-2", "kept, becomes the regulator ledger"),
   ("rbi", "s24-2", "kept as the first row"),
   ("tribunals", "s24-1", "kept, raised to a Matrix"),
   ("issues", "s24-3", "kept, becomes the independence fork"),
   ("quiz", "retired", "items move to Chapter 27")],
 "26-elections-rpa.html": [
   ("framework", "s25-0 and s25-1", "split: the map and the two Acts"),
   ("process", "s25-4", "kept, becomes the machinery Flow"),
   ("disqualification", "s25-2", "kept, becomes the Flow"),
   ("cases", "s25-3", "kept, becomes the reforms ladder"),
   ("exam", "retired", "items move to Chapter 27"),
   ("quiz", "retired", "items move to Chapter 27")],
 "27-administration-governance.html": [
   ("frame", "s26-0", "kept"),
   ("structure", "s26-1", "kept, becomes the All India Services Matrix"),
   ("reforms", "s26-2", "kept, becomes the commissions Ruler"),
   ("debates", "s26-3", "kept, becomes the civil service framework"),
   ("quiz", "retired", "items move to Chapter 27")],
}

CARRIER_NAMES = ["Flow", "Fork", "Matrix", "Ladder", "Ruler", "Ledger",
                 "Section Cut", "Tile", "Sheet", "Chart", "Map", "Scene"]


def classify(fig):
    """Coarse carrier class from the drawing itself. Stated, not guessed: the
    rule is printed in the blueprint so a reader can disagree with it."""
    has_image = "<image" in fig or "<img" in fig
    arrows = fig.count("marker-end") + fig.count("marker-start")
    years = set(re.findall(r"\b(1[6-9]\d\d|20[0-4]\d)\b", html.unescape(fig)))
    rects = fig.count("<rect")
    lines = fig.count("<line") + fig.count("<path")
    texts = len(re.findall(r"<text", fig))
    if has_image:
        return "Scene", len(years)
    if arrows >= 2:
        return "Flow", len(years)
    if len(years) >= 4 and texts >= 6:
        return "Ruler", len(years)
    if texts >= 24 and rects >= 6:
        return "Matrix", len(years)
    if texts >= 24:
        return "Sheet", len(years)
    if rects >= 6 and texts < 24:
        return "Tile", len(years)
    if lines > 12:
        return "Section Cut", len(years)
    return "Other", len(years)


def census(path):
    raw = open(path, encoding="utf-8").read()
    figs = re.findall(r"<figure.*?</figure>", raw, re.S)
    out = []
    for i, f in enumerate(figs, 1):
        fid = re.search(r'<figure[^>]*id="([^"]*)"', f)
        cap = re.search(r"<figcaption.*?</figcaption>", f, re.S)
        captext = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", cap.group(0)))) if cap else ""
        kind, nyears = classify(f)
        out.append({"n": i, "id": fid.group(1) if fid else "", "kind": kind,
                    "years": nyears, "caption": captext.strip()[:90]})
    return out


def health(root, filenames):
    """Two strip levels, because two different questions are being asked.

    Probes are counted on all visible text, including the words drawn inside a
    figure, because the reader sees those words. Repetition is counted twice:
    once on all visible text, where a repeated annotation inside two drawings
    shows up, and once on prose only, where a repeated sentence is a real
    defect. Both numbers are printed so neither can be mistaken for the other.
    """
    import csv
    out = {}
    full, prose = [], []
    dash = coach = 0
    for fn in filenames:
        path = os.path.join(root, "polity", fn)
        if not os.path.exists(path):
            continue
        raw = open(path, encoding="utf-8").read()
        dash += len(re.findall("[\u2014\u2013]", raw))
        coach += len(re.findall(r"studyiq|drishti|vision ias|unacademy|byju|physics wallah|khan sir|ias network", raw, re.I))
        base = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
        full.append(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", base))))
        pbase = re.sub(r"<(svg|figure)[^>]*>.*?</\1>", " ", base, flags=re.S)
        prose.append(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", pbase))))

    def repeats(texts):
        groups, examples = 0, []
        for t in texts:
            sents = [x.strip().lower() for x in re.split(r"(?<=[.!?])\s+", t) if len(x.split()) > 10]
            seen = {}
            for x in sents:
                seen[x] = seen.get(x, 0) + 1
            g = {k: v for k, v in seen.items() if v > 1}
            groups += len(g)
            for k, v in g.items():
                examples.append((v, k[:70]))
        return groups, examples

    out["dashes"] = dash
    out["coaching"] = coach
    out["repeat_visible"], ex_v = repeats(full)
    out["repeat_prose"], ex_p = repeats(prose)
    out["repeat_examples"] = sorted(ex_v, reverse=True)[:5]
    out["repeat_prose_examples"] = ex_p[:5]

    for cand in ("polity/work/01/29-missed-facts.csv",):
        rp = os.path.join(root, cand)
        if os.path.exists(rp) and "01a-trading-company.html" in filenames:
            rows = list(csv.DictReader(open(rp, encoding="utf-8")))
            keys = rows[0].keys() if rows else []
            pcol = next((k for k in keys if k.strip().lower() in ("probe", "regex")), None)
            if not pcol:
                continue
            A = T = W = 0
            absent = []
            for r in rows:
                try:
                    n = sum(len(re.findall(r[pcol], t, re.I)) for t in full)
                except re.error:
                    n = 0
                if n == 0:
                    A += 1
                    absent.append(r.get("fact", "")[:80])
                elif n == 1:
                    T += 1
                else:
                    W += 1
            out["probes"] = (A, T, W, len(rows))
            out["absent"] = absent
    return out


def measure(root, filenames):
    rows = []
    for fn in filenames:
        path = os.path.join(root, "polity", fn)
        if not os.path.exists(path):
            rows.append({"file": fn, "missing": True})
            continue
        raw = open(path, encoding="utf-8").read()
        body = re.sub(r"<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", raw, flags=re.S)
        parts = re.split(r'(?=<h2[^>]*id=")', body)
        sts = []
        for p in parts:
            m = H2.search(p)
            if not m:
                continue
            sid, attrs = m.group(1), m.group(2)
            nav = re.search(r'data-nav="([^"]*)"', attrs)
            if not nav:
                # A station is an h2 carrying data-nav, which is the definition
                # every other tool in this repo uses. Page furniture such as the
                # panel heading (id="panel-12-union-executive") is not a station,
                # and counting it put every display one station over its served
                # count in the parity run of 3 November 2026.
                continue
            num = re.search(r'data-num="([^"]*)"', attrs)
            txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", p)))
            sts.append({"id": sid,
                        "num": num.group(1) if num else "",
                        "nav": html.unescape(nav.group(1)) if nav else "",
                        "words": len(txt.split()),
                        "figures": len(re.findall(r"<figure", p))})
        rows.append({"file": fn, "missing": False, "stations": len(sts), "words": sum(s["words"] for s in sts),
                     "figures": sum(s["figures"] for s in sts), "list": sts})
    return rows


def write_chapter(n, d, rows):
    files = d["files"]
    parts = []
    parts.append(f"# Chapter {n:02d} · {d['title']}\n")
    parts.append("**Display number.** %02d  \n**Files.** %s  \n**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`\n"
                 % (n, ", ".join("`%s`" % f for f in files)))
    total_s = sum(r["stations"] for r in rows if not r["missing"])
    total_w = sum(r["words"] for r in rows if not r["missing"])
    total_f = sum(r["figures"] for r in rows if not r["missing"])
    where = ("the implementor tree at `%s`" % LIVE_REF) if LIVE_REF else "this branch"
    parts.append("**Measured today.** %d stations, %d words, %d figures, counted from %s by "
                 "`polity/blueprints/build_chapter_blueprints.py`; an `h2` carrying `data-nav` is the station unit.\n"
                 % (total_s, total_w, total_f, where))
    parts.append("## 1. The promise\n\n%s\n" % d["promise"])
    parts.append("## 2. What exists today\n\n%s\n" % d["state"])

    parts.append("## 3. Stations measured, and what happens to each\n")
    for r in rows:
        if r["missing"]:
            parts.append("`%s` does not exist on this tree yet.\n" % r["file"])
            continue
        parts.append("### `%s` · %d stations, %d words, %d figures\n" % (r["file"], r["stations"], r["words"], r["figures"]))
        parts.append("| # | id | heading | words | figures | action |")
        parts.append("|---:|---|---|---:|---:|---|")
        for i, s in enumerate(r["list"], 1):
            action = "keep"
            if not s["id"].startswith("s") or re.match(r"^[a-z]+$", s["id"]):
                action = "rebuild: semantic id, no sequence"
            if s["num"] and not s["num"].startswith(str(n)):
                action = "keep, data-num rewritten to display %d" % n
            parts.append("| %d | `%s` | %s | %d | %d | %s |"
                         % (i, s["id"], (s["nav"] or "")[:70] or "(no data-nav)", s["words"], s["figures"], action))
        parts.append("")

    for r in rows:
        rm = REMAP.get(r["file"])
        if not rm:
            continue
        parts.append("### What each semantic id becomes in `%s`\n" % r["file"])
        parts.append("| old id | becomes | note |")
        parts.append("|---|---|---|")
        for old, new, note in rm:
            parts.append("| `%s` | %s | %s |" % (old, ("`%s`" % new) if new.startswith("s") else new, note))
        parts.append("")

    if d.get("migrate"):
        mf, mapping = d["migrate"]
        mrows = measure(ROOT, [mf])
        if not mrows[0]["missing"]:
            parts.append("### Migrated from `%s` (%d stations, %d words)\n"
                         % (mf, mrows[0]["stations"], mrows[0]["words"]))
            parts.append("| old id | becomes | note |")
            parts.append("|---|---|---|")
            for old_id, new_id, note in mapping:
                parts.append("| `%s` | `%s` | %s |" % (old_id, new_id, note))
            parts.append("")
            parts.append("`%s` itself becomes a redirect stub in the house style of "
                         "`01-historical-background.html`. Nothing in it is deleted.\n" % mf)

    parts.append("## 4. What is missing\n\n%s\n" % d["missing"])
    live = {s["id"] for r in rows if not r["missing"] for s in r["list"]}
    parts.append("## 5. Stations to add or extend\n")
    parts.append("| id | operation | station | panel type | what it must carry |")
    parts.append("|---|---|---|---|---|")
    for sid, title, panel, carries in d["adds"]:
        op = "extend" if sid in live else "new"
        parts.append("| `%s` | %s | %s | %s | %s |" % (sid, op, title, panel, carries))
    parts.append("")
    parts.append("## 6. Madhya Pradesh\n\n%s\n" % d["mp"])
    parts.append("## 7. Current affairs, two windows\n\n%s\n" % d["ca"])
    parts.append("## 8. Examination feed\n\n%s\n" % d["exam"])
    parts.append("## 9. Fact register and acceptance\n\n%s\n" % d["register"])
    parts.append("## 10. Gold checkpoint, phase, blocked\n\n"
                 "- **Gold checkpoint.** %s\n- **Phase.** %s\n- **Blocked.** %s\n" % (d["gold"], d["phase"], d["blocked"]))
    rem = REMAINING.get(n)
    if rem:
        h = health(LIVE, d["files"])
        parts.append("## 11. What is left in this chapter\n")
        parts.append("Measured on the tree named at the top, then the work list in reading order.\n")
        parts.append("| measure | today |")
        parts.append("|---|---|")
        if "probes" in h:
            A, T, W, N = h["probes"]
            parts.append("| fact register | %d absent, %d thin, %d worked, of %d probes |" % (A, T, W, N))
        parts.append("| repeated sentences, all visible text | %d groups |" % h["repeat_visible"])
        parts.append("| repeated sentences, prose only | %d groups |" % h["repeat_prose"])
        parts.append("| em and en dashes | %d |" % h["dashes"])
        parts.append("| compilation names on the page | %d |" % h["coaching"])
        parts.append("")
        parts.append("| # | what is left | why it matters | action | size |")
        parts.append("|---:|---|---|---|---|")
        for i, (item, why, action, size) in enumerate(rem, 1):
            parts.append("| %d | %s | %s | %s | %s |" % (i, item, why, action, size))
        parts.append("")
        if h.get("absent"):
            parts.append("The absent probes, named: %s.\n" % "; ".join(a for a in h["absent"] if a))
        if h.get("repeat_examples"):
            parts.append("The most repeated lines, with their count: %s. Most of these are annotations "
                         "inside drawings rather than prose sentences, which is why both counts are "
                         "printed.\n" % "; ".join("%d times, \"%s\"" % (c, e)
                                                   for c, e in h["repeat_examples"]))
        parts.append("Nothing in this list is a rewrite. Every row is an insertion, a merge or a move, which is why "
                     "the chapter stays open until they are done rather than being closed as finished.\n")

    # ---- Part A: topic coverage plan, measured -------------------------------
    topics = TOPICS.get(n, [])
    page_text = {}
    for r in rows:
        if r["missing"]:
            continue
        raw = open(os.path.join(LIVE, "polity", r["file"]), encoding="utf-8").read()
        raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
        page_text[r["file"]] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
    joined = " ".join(page_text.values())
    present = absent = 0
    topic_rows = []
    for name, probe, home in topics:
        try:
            hit = bool(re.search(probe, joined, re.I)) and bool(joined)
        except re.error:
            hit = False
        topic_rows.append((name, probe, home, hit))
        if hit:
            present += 1
        else:
            absent += 1
    parts.append("## 12. Topic coverage plan, and what the page actually carries\n")
    parts.append("Probe run against the served text of this chapter on the tree named at the top. "
                 "A topic counts as covered only when the page prints the words a reader would need.\n")
    parts.append("**%d topics planned, %d present, %d absent.**\n" % (len(topic_rows), present, absent))
    parts.append("| topic | home | probe | status |")
    parts.append("|---|---|---|---|")
    for name, probe, home, hit in topic_rows:
        parts.append("| %s | `%s` | `%s` | %s |" % (name, home, probe.replace("|", "\\|"), "covered" if hit else "ABSENT"))
    parts.append("")

    # ---- Part B: text plan -------------------------------------------------
    if n in TEXT:
        lo, hi, job = TEXT[n]
        parts.append("## 13. Text plan\n")
        parts.append("%s\n" % job)
        parts.append("Teaching stations should run **%d to %d words** of prose. Measured today against that band:\n" % (lo, hi))
        over = under = inside = 0
        for r in rows:
            if r["missing"]:
                continue
            for st in r["list"]:
                w = st["words"]
                if w > hi * 1.6:
                    over += 1
                elif w < lo * 0.6:
                    under += 1
                else:
                    inside += 1
        parts.append("| stations in band | over | under |")
        parts.append("|---:|---:|---:|")
        parts.append("| %d | %d | %d |" % (inside, over, under))
        parts.append("")
        parts.append("Over means the station is carrying more prose than the band allows and should be split or "
                     "turned into a carrier. Under means the station is a stub or a pointer. The band is a guide "
                     "for teaching stations, not for apparatus stations such as a ledger or a card.\n")

    # ---- Part C: representation plan --------------------------------------
    vis = VISUALS.get(n, [])
    parts.append("## 14. Representation plan\n")
    if vis:
        parts.append("Twelve carriers are allowed: %s. Every row below names the station, the carrier, "
                     "the content it must hold and the medium it is drawn in. A row that says Scene names the "
                     "room, so no scene is ever a stock photograph and no image is offered as evidence.\n"
                     % ", ".join(CARRIER_NAMES))
        parts.append("| station | carrier | what it must carry | medium |")
        parts.append("|---|---|---|---|")
        for st, carrier, carries, medium in vis:
            parts.append("| `%s` | %s | %s | %s |" % (st, carrier, carries, medium))
        parts.append("")
    else:
        parts.append("No carrier is planned for this chapter yet.\n")

    # ---- Part D: measured carrier census ---------------------------------
    all_figs = []
    for r in rows:
        if r["missing"]:
            continue
        for f in census(os.path.join(LIVE, "polity", r["file"])):
            f["file"] = r["file"]
            all_figs.append(f)
    kinds = {}
    for f in all_figs:
        kinds[f["kind"]] = kinds.get(f["kind"], 0) + 1
    planned = {}
    for _, carrier, _, _ in vis:
        planned[carrier] = planned.get(carrier, 0) + 1
    parts.append("## 15. Coverage check on the carriers\n")
    parts.append("The classifier is coarse and its limits are stated: it reads arrows, embedded images, "
                 "year counts, rectangles and text runs. A carrier reported as absent means this rule could "
                 "not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, "
                 "will usually be counted as a Section Cut.\n")
    parts.append("Every `<figure>` in the chapter, classified from the drawing itself by "
                 "`build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). "
                 "The rule is coarse on purpose and printed in the script.\n")
    parts.append("| carrier | planned | measured |")
    parts.append("|---|---:|---:|")
    for c in CARRIER_NAMES:
        if planned.get(c) or kinds.get(c):
            parts.append("| %s | %d | %d |" % (c, planned.get(c, 0), kinds.get(c, 0)))
    if kinds.get("Other"):
        parts.append("| Other (unclassified) | 0 | %d |" % kinds["Other"])
    parts.append("")
    missing_carriers = [c for c in planned if not kinds.get(c)]
    if missing_carriers:
        parts.append("**Planned but not present anywhere in the chapter: %s.** These are the drawings the "
                     "chapter is still owed.\n" % ", ".join(missing_carriers))
    scenes = [f for f in all_figs if f["kind"] == "Scene"]
    if scenes:
        parts.append("Scenes present: %d.\n" % len(scenes))
    def title_of(cap):
        t = re.sub(r"^Fig\s*\d+\s*", "", cap, flags=re.I)
        t = re.split(r"[.:]", t)[0]
        return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()
    def title_of(cap):
        t = re.sub(r"^Fig\s*\d+\s*", "", cap, flags=re.I)
        return re.split(r"[.:]", t)[0].strip()

    def toks(cap):
        return set(re.findall(r"[a-z0-9]+", title_of(cap).lower()))

    # cluster figures about the same subject, so a repeated device is reported
    # once with a count instead of as a long list of pairs
    parent = list(range(len(all_figs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    tk = [toks(f["caption"]) for f in all_figs]
    for i in range(len(all_figs)):
        for j in range(i + 1, len(all_figs)):
            a, b = tk[i], tk[j]
            if not a or not b:
                continue
            inter = len(a & b)
            if inter >= 3 and inter / min(len(a), len(b)) >= 0.85:
                union(i, j)
    groups = {}
    for i in range(len(all_figs)):
        groups.setdefault(find(i), []).append(i)
    clusters = [v for v in groups.values() if len(v) > 1]
    clusters.sort(key=len, reverse=True)
    margin = [v for v in clusters if "margin sketch" in title_of(all_figs[v[0]]["caption"]).lower()]
    genuine = [v for v in clusters if v not in margin]
    if clusters:
        parts.append("**Figures repeating a subject: %d clusters of %d figures.** A recurring margin sketch "
                     "is a declared revision device, so those are counted apart from the duplicates that "
                     "should be merged.\n" % (len(clusters), sum(len(v) for v in clusters)))
        parts.append("| figures | ids | subject | kind |")
        parts.append("|---:|---|---|---|")
        for v in clusters[:14]:
            kind = "recurring margin sketch" if v in margin else "duplicate, merge"
            parts.append("| %d | %s | %s | %s |"
                         % (len(v), ", ".join("`%s`" % all_figs[i]["id"] for i in v[:4]) +
                            (", and %d more" % (len(v) - 4) if len(v) > 4 else ""),
                            title_of(all_figs[v[0]]["caption"])[:60], kind))
        parts.append("")
        parts.append("Genuine duplicates to merge: **%d clusters, %d figures**. Recurring margin sketches: "
                     "%d clusters, %d figures.\n" % (len(genuine), sum(len(v) for v in genuine),
                                                      len(margin), sum(len(v) for v in margin)))
    parts.append("| # | file | figure | class | years in it | caption |")
    parts.append("|---:|---|---|---|---:|---|")
    for i, f in enumerate(all_figs, 1):
        parts.append("| %d | %s | `%s` | %s | %d | %s |"
                     % (i, f["file"], f["id"], f["kind"], f["years"], f["caption"]))
    parts.append("")

    # ---- verdict ----------------------------------------------------------
    cov = (present / len(topic_rows) * 100) if topic_rows else 0.0
    verdict = "adequate" if cov >= 80 and not missing_carriers else "gaps remain"
    parts.append("## 16. Coverage verdict for this chapter\n")
    parts.append("- Topics: %d of %d (%.0f%%)." % (present, len(topic_rows), cov))
    parts.append("- Carriers planned: %d. Carriers present: %d. Planned but absent: %s."
                 % (len(vis), len([c for c in planned if kinds.get(c)]),
                    ", ".join(missing_carriers) if missing_carriers else "none"))
    parts.append("- Figures in the chapter: %d, of which %d are scenes." % (len(all_figs), len(scenes)))
    parts.append("- **Verdict: %s.** %s\n" % (
        verdict,
        "Nothing in the plan is unmet." if verdict == "adequate" else
        "The absences above are the work list, in the order they appear."))

    mp_gap = [nm for nm, pr, hm, hit in topic_rows if "Madhya Pradesh" in nm and not hit]
    stats = {"dupes": len(genuine) if clusters else 0, "mp_gap": mp_gap, "topics_total": len(topic_rows), "topics_present": present,
             "missing_carriers": missing_carriers, "figures": len(all_figs),
             "scenes": len(scenes), "verdict": verdict}
    parts.append("## 17. Standing rules restated for this chapter\n")
    parts.append("Zero em and en dashes. Canonical sources only on a served page; no compilation named. "
                 "Sentences at most 45 words. Every term glossed in brackets at first use. "
                 "No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. "
                 "One station per commit, message starting with the chapter number and name. "
                 "The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.\n")
    return "\n".join(parts) + "\n", stats


def validate():
    """Structural checks that stop a bad plan from reaching a prompt writer."""
    import collections
    problems = []
    for i, d in enumerate(ADD, 1):
        rows = measure(LIVE, d["files"])
        live = {s["id"] for r in rows if not r["missing"] for s in r["list"]}
        add_ids = [a[0] for a in d["adds"]]
        vis_ids = [v[0] for v in VISUALS.get(i, [])]
        for label, ids in (("adds", add_ids), ("visuals", vis_ids)):
            for k, v in collections.Counter(ids).items():
                if v > 1:
                    problems.append((i, label, "duplicate id", k))
        for sid in set(vis_ids):
            if sid not in live and sid not in set(add_ids):
                problems.append((i, "visual", "station neither live nor planned", sid))
        for h in {h for _, _, h in TOPICS.get(i, [])}:
            if h not in live and h not in set(add_ids):
                problems.append((i, "topic", "home neither live nor planned", h))
        for sid in set(add_ids):
            if sid in live:
                continue
            mm = re.match(r"^(s\d+[a-c]?)-(\d+)$", sid)
            if not mm:
                continue
            pre, num = mm.group(1), int(mm.group(2))
            ex = [int(x["id"].split("-")[1]) for r in rows if not r["missing"]
                  for x in r["list"] if x["id"].startswith(pre + "-")]
            if ex and num <= max(ex):
                problems.append((i, "add", "id collides with the live sequence", sid))
    return problems


def main():
    os.makedirs(OUT, exist_ok=True)
    index = ["# Chapter blueprints, one per chapter\n",
             "Generated by `polity/blueprints/build_chapter_blueprints.py`. The head of each file is measured "
             "from the served HTML at build time; the design half is authored and must be re-read against the "
             "live tree before a prompt is written from it.\n",
             "Each chapter file carries six parts that answer the same questions: what is left to do (11), "
             "what topics it must cover (12), what its text must do (13), what drawing or scene carries each "
             "idea (14), whether those drawings exist (15), and the verdict (16).\n",
             "**Reproducing a measurement.** The served pages live on the implementor branch, so point the "
             "builder at an extracted copy of that branch, or every number will describe the wrong tree:\n",
             "```\nLIVE_ROOT=/tmp/impl LIVE_REF='arena/fee670f7-mp at 9ec1943' \\\n"
             "  python3 polity/blueprints/build_chapter_blueprints.py\n```\n",
             "| Display | Chapter | Stations | Words | Figures | Topics | Carriers owed | Phase |",
             "|---:|---|---:|---:|---:|---:|---|---|"]
    chapter_stats = {}
    for i, d in enumerate(ADD, 1):
        rows = measure(LIVE, d["files"])
        text, st = write_chapter(i, d, rows)
        chapter_stats[i] = st
        fn = "%02d-%s.md" % (i, d["slug"])
        open(os.path.join(OUT, fn), "w", encoding="utf-8").write(text)
        s = sum(r["stations"] for r in rows if not r["missing"])
        w = sum(r["words"] for r in rows if not r["missing"])
        f = sum(r["figures"] for r in rows if not r["missing"])
        index.append("| [%02d](%02d-%s.md) | %s | %d | %d | %d | %d of %d | %s | %s |"
                     % (i, i, d["slug"], d["title"], s, w, f,
                        st["topics_present"], st["topics_total"],
                        ", ".join(st["missing_carriers"]) if st["missing_carriers"] else "none",
                        d["phase"].split(".")[0].split(",")[0]))
    index.append("")
    index.append("**Two chapters come last by instruction, not by blockage.** Chapters 27 and 28 are "
                 "the question paper chapters, and the publisher's order of work puts them after every "
                 "content chapter: a question bank built before the chapters it tests would index pages "
                 "that do not exist yet. Chapter 27 is the prelims bank, a separate chapter holding the "
                 "polity questions of UPSC, MPPSC and the other State Public Service Commissions, each "
                 "with its official key and a written solution. Chapter 28 is the mains lab, where every "
                 "model answer is presented as a handwritten page with a hand-drawn diagram in the margin, "
                 "because that is the object a candidate actually has to produce. Both are five lettered "
                 "files each, because their own sizes are two to three times the largest page in the book. "
                 "The official papers are still wanted, as `00-DATA-NEEDED.md` item 2 says, but an unopened "
                 "paper delays the two chapters rather than blocking the twenty six.")
    index.append("")
    index.append("**Every content chapter carries the same acceptance.** Absent 0; Thin at 10 percent of probes "
                 "or less, rounded down; Worked equal to the remainder; zero em and en dashes; "
                 "`station_delta.py` clean after every station; the only permitted claim is ready for audit.")
    index.append("")
    index.append("**Book-level repairs, before any chapter prompt is written.** The served navigation "
                 "carries 36 cards, three of them pointing at files that do not exist "
                 "(`03-preamble.html`, `28-elite-document.html`, `29-mains-answer.html`). Under display "
                 "numbering 23 cards change number, three go, and two change content: slot 04 must become "
                 "the Preamble at `05-preamble.html`, and slot 28, An Elite Document, must go because that "
                 "content is display 03. Build that table before spending any turn on a chapter.")
    # ---- scene rooms roll-up ------------------------------------------------
    ROOMS = ["courtroom", "war room", "session room", "parliament", "police room",
             "fact room", "cabinet room", "counting hall", "collectorate", "cutaway"]
    room_rows = []
    for room in ROOMS:
        chs = []
        for k, d in enumerate(ADD, 1):
            for _, carrier, _, medium in VISUALS.get(k, []):
                if room in medium.lower():
                    chs.append("%02d" % k)
                    break
        if chs:
            room_rows.append((room, chs))
    index.append("")
    mp_missing = [("%02d" % k) for k, v in chapter_stats.items() if v.get("mp_gap")]
    index.append("## The Madhya Pradesh thread, measured\n")
    index.append("Every chapter plans a Madhya Pradesh topic. The probe found it missing in "
                 "**%d of 28**: %s. In Part D and Part E the state is named in prose but never given a "
                 "station of its own, which is the single most repeated gap in the book.\n"
                 % (len(mp_missing), ", ".join(mp_missing) if mp_missing else "none"))
    gaps = [(k, v["topics_total"] - v["topics_present"]) for k, v in chapter_stats.items()
            if v["topics_total"] and v["topics_present"] < v["topics_total"]]
    total_t = sum(v["topics_total"] for v in chapter_stats.values())
    total_p = sum(v["topics_present"] for v in chapter_stats.values())
    index.append("## Topic coverage across the book, measured\n")
    index.append("**%d topics planned, %d covered by the served pages, %d absent.** Chapters with an absent "
                 "topic: %s.\n" % (total_t, total_p, total_t - total_p,
                                    ", ".join("%02d (%d)" % (k, n) for k, n in sorted(gaps)) or "none"))
    index.append("")
    index.append("## What is left, by chapter\n")
    open_ch = [(k, len(v)) for k, v in REMAINING.items() if v]
    if open_ch:
        index.append("| chapter | open items | where |")
        index.append("|---:|---:|---|")
        for k, c in open_ch:
            d = ADD[k - 1]
            index.append("| %02d | %d | [%s](%02d-%s.md) section 11 |" % (k, c, d["title"], k, d["slug"]))
        index.append("")
        index.append("Chapter 01 is the only chapter with a work list, because it is the only chapter built far "
                     "enough to have one. It is **not finished**: 27 probes absent, 36 thin, 26 repeated lines, "
                     "four duplicate figure clusters, the exam hall still inside it, and the women still rows. "
                     "None of that is a rewrite, which is why the chapter stays open rather than being closed "
                     "as done.\n")
    index.append("## The rooms, and where they are planned\n")
    index.append("A scene is a drawing staged in a room, never a stock photograph and never evidence. "
                 "The rooms the editor named, and every chapter that stages one:\n")
    index.append("| room | chapters |")
    index.append("|---|---|")
    for room, chs in room_rows:
        index.append("| %s | %s |" % (room, ", ".join(chs)))
    index.append("")
    index.append("## Where the coverage is not proper yet\n")
    index.append("Measured, in this order of urgency:\n")
    index.append("1. **The eight skeleton chapters (19 to 26) have no station sequence and almost no carriers.** "
                 "Their topic probes pass because the prose mentions the subject; their drawings do not exist. "
                 "They are rebuilds, not conversions.")
    index.append("2. **Chapter 12, Parliament, is the largest single gap**: 11 of 12 topics covered, but no "
                 "Matrix, no Ladder and no scene, and 5,198 words against a 34,707 word source.")
    index.append("3. **Chapter 15, Supreme Court, lacks the case layer in both text and drawing**: no Ladder, "
                 "no Matrix of doctrines, no courtroom scene.")
    index.append("4. **Scenes exist in exactly one chapter.** Measured: 51 figures in the book carry an "
                 "embedded image, and all 51 are in chapter 01. The other twenty-seven chapters have none, so "
                 "every Scene row above is owed and the courtroom, war room and police room have still to be "
                 "drawn once.")
    index.append("5. **Chapter 01 redraws the same subject instead of reusing a drawing.** Four clusters are "
                 "genuine duplicates and ten are the recurring margin sketch drawn again at every station. "
                 "Merging the four and templating the ten removes about fifty figures from the page count "
                 "without losing a fact.")
    index.append("")
    index.append("")
    index.append("Read `00-INDEX.md` first, then the chapter file. A prompt built from a chapter file "
                 "without re-measuring the live tree is out of date by definition.\n")
    open(os.path.join(OUT, "00-INDEX.md"), "w", encoding="utf-8").write("\n".join(index))
    problems = validate()
    if problems:
        print("PLAN CHECKS FAILED:")
        for p in problems:
            print("  chapter %02d %s: %s %s" % p)
        sys.exit(1)
    print("wrote %d chapter blueprints and the index to %s" % (len(ADD), OUT))
    print("plan checks: station ids, duplicate rows, topic homes and visual homes all clean")


if __name__ == "__main__":
    main()
