"""Build the research pack: one brief per part, plus the master contract.

The pack exists so a research AI can start filling the shelf today without a
conversation. Every part brief names the chapters, the stations, the facts that
are still missing, the sources allowed, the exact answer format and the command
that validates the answer.

The answer format is not invented here. It is the contract already enforced by
`tools/ingest_research.py` on the implementor branch: thirteen sections, claim
blocks headed `### [F-001] FACT · title`, with CLAIM, SOURCE, DATE and the
type-specific fields. A pack that used any other format would produce answers
that the implementor cannot ingest.

Run:
    python3 polity/research/build_research_pack.py
writes polity/research/PACK-01/parts/part-NN.md and the four companion briefs.
"""

import csv
import os
import re

# Point this at an extracted implementor tree to inline the facts a register
# already marks absent, so a part brief names them instead of pointing at a file.
SRC = os.environ.get("RESEARCH_SRC", "")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PACK-01")
PARTS = os.path.join(OUT, "parts")

# ---------------------------------------------------------------------------
# Part plan. 21 parts: 19 content parts and 2 cross-cutting masters.
# The split is by expected answer size, not by chapter count: chapter 12 and
# chapter 15 each take two parts because their shelf material is the largest,
# while 24, 25 and 26 share one part because their sources are thin.
# Each entry: part, chapters (display), files, stations, must (what the chapter
# must end up teaching), gaps (what is missing today), src (source recipe),
# blocks (expected claim blocks).
# ---------------------------------------------------------------------------

P = []


def part(n, chapters, files, stations, must, gaps, src, blocks, note=""):
    P.append(dict(n=n, chapters=chapters, files=files, stations=stations,
                  must=must, gaps=gaps, src=src, blocks=blocks, note=note))


part(1, ["01"], ["01a-trading-company.html", "01b-company-rule.html"],
     ["p1-s1", "p1-s2", "p2-s1 to p2-s4"],
     ["the charter of 1600 and what a monopoly is",
      "the presidencies and the trade before 1757",
      "Plassey, Buxar and the grant of diwani",
      "the Regulating Act 1773 and the Council of four",
      "the Amending Act 1781 and the Supreme Court at Calcutta"],
     ["1609 charter made perpetual",
      "Sir Thomas Roe embassy to Jahangir, 1615",
      "Bombay to the Company in 1668 for ten pounds a year",
      "1670 charter, the right to coin money and command troops",
      "Job Charnock at Calcutta, 1690",
      "Siraj ud Daula and the sack of Calcutta, June 1756",
      "the Black Hole story, and how it was used politically",
      "assent of the Regulating Act, 10 June 1773",
      "the four councillors: Clavering, Monson, Barwell, Francis",
      "the appeal to the Privy Council above 1,000 pagodas",
      "the Francis duel of 1779",
      "the Amending Act indemnifying Impey, 1781"],
     "Laxmikanth chapters 1 and 2 (corpus 01), Subramanian, and the statute itself where a section number is claimed",
     60)

part(2, ["01"], ["01b-company-rule.html", "01c-crown-and-transfer.html"],
     ["p2-s5 to p2-s10", "p3-s1 to p3-s31"],
     ["Pitt's India Act 1784 and double government",
      "the Charter Acts 1793, 1813, 1833, 1853",
      "the 1857 rising and the Government of India Act 1858",
      "the Councils Acts 1861 to 1909",
      "dyarchy under the Act of 1919",
      "provincial autonomy under the Act of 1935",
      "the transfers of power, 1940 to 1947",
      "Madhya Pradesh: 1818, 1842, 1920, 1956, 2000"],
     ["the Permanent Settlement of 1793 and the zamindari and ryotwari systems",
      "the Vellore mutiny of 1806 as the warning before 1857",
      "Mangal Pandey, Barrackpore, 29 March 1857",
      "the siege of Delhi and John Nicholson",
      "the Peel Commission on the army, 1859",
      "the Indian Contract Act 1872 and the Specific Relief Act 1877",
      "Dharasana, May 1930, and Sarojini Naidu",
      "the three lists of 1935 and their counts",
      "the August Offer, 1940",
      "the interim government, September 1946",
      "Eka or Eki, 1921",
      "the Sagar and Narmada territories, 1818"],
     "Laxmikanth chapter 1, Subramanian, and for the 1935 lists the Act itself. Verify every Central Provinces date before return",
     80,
     "This is the heaviest part of chapter 01. If the answer runs past 9,000 words, stop at the 1935 Act and return the rest as part 2b.")

part(3, ["02"], ["02-making-of-constitution.html"],
     ["s2-0 to s2-18"],
     ["the demand for a constituent assembly, 1895 to 1946",
      "the Cabinet Mission design and the arithmetic of 299",
      "the first sitting of 9 December 1946",
      "the Objectives Resolution",
      "the committees, their chairs and the Drafting seven",
      "the eleven sessions and the days sat",
      "the three readings and the dates",
      "adoption, signature and commencement"],
     ["every fact the chapter 02 register still marks absent, listed verbatim at the end of this section",
      "Frank Anthony as temporary deputy chairman at the first sitting, if any official record supports it",
      "the exact wording of the Objectives Resolution clauses",
      "the Central Provinces and Berar members of the Assembly"],
     "CAD volumes I, II and XII where available; Laxmikanth chapter 2 (corpus 02); Austin",
     60)

part(4, ["03"], ["03a-the-assembly.html", "03b-the-charges.html", "03c-the-legacy.html"],
     ["s3a-0 to s3a-8", "s3b-0 to s3b-10", "s3c-0 to s3c-6"],
     ["who was in the room and who was not",
      "the six charges, each tested against evidence",
      "the borrowed features, eleven sources",
      "the defeated amendments",
      "the salient features of the Constitution as its own station"],
     ["the salient-features layer of Laxmikanth chapter 4, which the chapter scores 34 percent on",
      "the eleven borrowed sources with the exact clause each gave",
      "the divisions on the defeated amendments: mover, date, ayes and noes",
      "the strength of the Assembly by province and community on 31 December 1947"],
     "Laxmikanth chapters 3 and 4, CAD, Austin, and the borrowed-features specification already in the repo",
     60)

part(5, ["04"], ["05-preamble.html"],
     ["s4-0 to s4-11"],
     ["the text and its five jobs",
      "the sources of every phrase",
      "the five adjectives and their boundaries",
      "the four promises as a chain",
      "the doctrine from Gopalan to the 2024 order",
      "the 42nd Amendment and the 2024 decision",
      "the Hindi text and Article 394A"],
     ["Palkhivala calling it the identity card, with the page",
      "Munshi calling it the political horoscope, with the page",
      "the count of three justices, five liberties, two equalities, one fraternity",
      "the Swaran Singh Committee as the origin of the 42nd Amendment",
      "A.K. Gopalan 1950 on invoking the Preamble where the text is explicit",
      "Golaknath 1967, with the holding quoted",
      "Article 51A(e) and single citizenship as the machinery of fraternity",
      "the name and citation of the November 2024 order, if it can be established",
      "the eight clause Objectives Resolution in Nehru's own words"],
     "Constitution, CAD volume X, Laxmikanth chapter 5 (corpus 05), Basu's philosophy chapter as OCR",
     50)

part(6, ["05", "06"], ["06-citizenship.html", "07-union-and-territories.html"],
     ["s5-0 to s5-12", "s6-0 to s6-9"],
     ["Part II article by article, five ways in, three ways out",
      "the OCI card, the CAA 2019 and its 2024 rules",
      "Assam and the National Register",
      "Article 1 and the phrase Union of States",
      "Article 3 and the procedure",
      "reorganisation from 1953 to 2019"],
     ["the Citizenship Act amendments of 1955, 1986, 2003, 2015 and 2019, with what each changed",
      "the Citizenship (Amendment) Rules 2024, notified dates",
      "the PIO and OCI schemes and the year each was created",
      "the case on the consent of a state under Article 3",
      "each state created by reorganisation with its year and Act",
      "Madhya Pradesh 1956 and the creation of Chhattisgarh in 2000"],
     "Constitution, the Citizenship Act and Rules, Laxmikanth chapters 6 and 7 (corpus 06, 07)",
     60)

part(7, ["07"], ["08a-architecture-of-rights.html", "08b-equality-and-freedom.html"],
     ["s7a-0 to s7a-11", "s7b-0 to s7b-12"],
     ["Article 12 and what a state is",
      "Article 13 and the eclipse of inconsistent law",
      "Article 14 and reasonable classification",
      "Articles 15 and 16 with affirmative action",
      "Articles 17 and 18",
      "Article 19 and its eight restriction clauses",
      "Articles 20 and 22, the criminal process",
      "Article 21 and the ladder to privacy"],
     ["the tests for reasonable classification, in the words the Court used",
      "the nine grounds in Article 15 and the two in Article 16",
      "each of the eight freedoms with its own restriction clause",
      "the ladder: Gopalan, Maneka, the livelihood line, the environment line, Puttaswamy",
      "the exact status of Article 31 and the 44th Amendment",
      "Madhya Pradesh rights litigation before the High Court"],
     "Constitution, Laxmikanth chapter 8 (corpus 08), Basu for doctrine, and reported judgments",
     70)

part(8, ["07"], ["08c-exploitation-religion-minorities.html"],
     ["s7c-0 to s7c-11"],
     ["Articles 23 and 24 on exploitation",
      "Articles 25 to 28 on religion",
      "Articles 29 and 30 on minorities",
      "Article 31A to 31C and the property question",
      "Article 32 and the five writs, against Article 226"],
     ["the four freedoms inside Article 25 and the limits on each",
      "the Essential Religious Practices test and the cases that made and unmade it",
      "the nine amendments that touched the right to property",
      "the five writs with one case each",
      "the differences between Article 32 and Article 226",
      "Articles 31A, 31B and 31C with the Ninth Schedule count"],
     "Constitution, Laxmikanth chapter 8, Basu, reported judgments",
     60)

part(9, ["08", "09"], ["09-dpsp.html", "10-amendment-basic-structure.html"],
     ["s8-0 to s8-10", "s9-0 to s9-10"],
     ["the principles and their classification",
      "the conflict with fundamental rights and Article 31C",
      "fundamental duties and Article 51A",
      "the three amendment routes",
      "the basic structure ladder from 1951 to 2024"],
     ["each principle under its classification with the Article number",
      "the amendments that added principles, with years",
      "the Swaran Singh origin and the eleventh duty added in 2002",
      "the list of features actually held to be basic, with the case for each",
      "Article 368(4) and (5) and the judgments on them",
      "the 2024 decisions on Article 31C and on the 42nd Amendment"],
     "Constitution, Laxmikanth chapters 9, 10 and 11 (corpus 09, 10), reported judgments",
     65)

part(10, ["10", "11"], ["11-system-of-government.html", "12-union-executive.html"],
      ["s10-0 to s10-10", "s11-0 to s11-13"],
      ["the parliamentary form and its marks",
      "the presidential and federal alternatives",
      "the five offices of the Union executive",
      "the election arithmetic and the value of a vote",
      "the veto, the ordinance and the pardon"],
      ["the value of a vote worked for one state on the 1971 population",
      "the three vetoes and when each applies",
      "the ordinance numbers and the re-promulgation case of 2017",
      "Article 72 and 161 compared",
      "the cabinet committees and what each decides"],
      "Constitution, Laxmikanth chapters 13, 14, 18 to 22 (corpus 11, 12)",
      60)

part(11, ["12"], ["13-union-legislature.html"],
      ["s12-0 to s12-6"],
      ["Articles 79 to 122 as the frame",
      "the composition of the two Houses",
      "duration and dissolution",
      "membership, qualification and disqualification",
      "presiding officers",
      "sessions, prorogation and the gap between them",
      "the four majorities"],
      ["the sanctioned strength of each House as it stands",
      "the exact prorogation and adjournment rules and the maximum gaps",
      "the four majorities with the situation that needs each",
      "the Tenth Schedule and the Kihoto Hollohan line",
      "the Rajya Sabha's exclusive powers, listed"],
      "Constitution, Laxmikanth chapters 23 and 25 (corpus 13), and the rules of procedure",
      55)

part(12, ["12"], ["13-union-legislature.html"],
      ["s12-7 to s12-12"],
      ["a bill into an Act, with the money bill branch",
      "the budget route from Article 112 to appropriation",
      "committees and what each changed",
      "privileges and their limits"],
      ["each committee with members, mandate and one law it changed",
      "the money bill definition and the case on certification",
      "the budget stages with the Article numbers in order",
      "the privileges cases and the Article 105 and 194 line",
      "one state example of a committee changing a law"],
      "Constitution, Laxmikanth chapter 24, and the committee reports where cited",
      55)

part(13, ["13", "14"], ["14-state-executive.html", "15-state-legislature.html"],
      ["s13-0 to s13-10", "s14-0 to s14-12"],
      ["the Governor, appointment, discretion and reservation of bills",
      "the Chief Minister and the state council",
      "the floor test",
      "the state legislature, its councils, its bill route"],
      ["the Governor's discretion as the cases have drawn it",
      "each legislative council's creation and abolition with the year",
      "the state bill route and the Governor's four options",
      "the anti-defection cases in the states",
      "Madhya Pradesh's own record for both offices"],
      "Constitution, Laxmikanth chapters 30 to 33 (corpus 14, 15)",
      60)

part(14, ["15"], ["16-supreme-court.html"],
      ["s15-0 to s15-5", "s15-8 to s15-12"],
      ["the Court's place",
      "judges, the collegium and the memorandum of procedure",
      "qualification, tenure and removal",
      "the acting, ad hoc and retired judges",
      "independence: salaries, contempt and the NJAC year"],
      ["the three Judges cases and NJAC with citations",
      "the memorandum of procedure as it stands, dated",
      "the removal procedure and the judges motion in fact",
      "the seat and the record of the Court",
      "Madhya Pradesh matters and the state as litigant"],
      "Constitution, Laxmikanth chapters 26 and 27 (corpus 16), reported judgments",
      55)

part(15, ["15", "16"], ["16-supreme-court.html", "17-high-courts.html"],
      ["s15-6", "s15-7", "s16-0 to s16-14"],
      ["the five jurisdictions with the Article for each",
      "judicial review and its hooks",
      "public interest litigation",
      "the doctrines of interpretation",
      "the High Courts, Article 226 and 227",
      "the subordinate judiciary, Articles 233 to 237"],
      ["the doctrines with one case each: severability, eclipse, waiver, prospective overruling, pith and substance",
      "the PIL origin cases and the epistolary jurisdiction",
      "Article 226 against Article 32 on five points",
      "the transfer cases and the Chief Justice's consent",
      "Lok Adalats, Gram Nyayalayas and the tribunals with statutes and years",
      "Madhya Pradesh: Jabalpur, Indore and Gwalior, and the 1956 move"],
      "Constitution, Laxmikanth chapters 27 to 29, 34 to 38 (corpus 16, 17), reported judgments",
      70)

part(16, ["17", "19"], ["18-emergency.html", "20-inter-state-relations.html"],
      ["s17-0 to s17-13", "s19-0 to s19-4"],
      ["the three proclamations and their arithmetic",
      "the effect on rights and the 44th Amendment repairs",
      "the cases: Minerva Mills, Bommai, the 1975 record",
      "water disputes under Article 262",
      "the Inter-State Council and Article 263",
      "full faith and credit, Article 261"],
      ["each proclamation with ground, majority, effect on rights and on the states",
      "Article 356 used, counted, with the years",
      "the water tribunals and their awards",
      "the Inter-State Council meetings, counted",
      "the zonal councils and their members",
      "Madhya Pradesh during 1975 to 1977, and its water matters"],
      "Constitution, Laxmikanth chapters 16, 17 and 39 (corpus 18), Sarkaria and Punchhi reports",
      55)

part(17, ["20", "21"], ["21-local-government.html", "22-uts-scheduled-tribal-areas.html"],
      ["s20-0 to s20-5", "s21-0 to s21-4"],
      ["the 73rd and 74th Amendments in one grid each",
      "the Eleventh and Twelfth Schedules",
      "the State Finance Commission and district planning",
      "PESA 1996",
      "union territories and Article 239 and 239AA",
      "the Fifth and Sixth Schedules"],
      ["the 29 subjects of the Eleventh and the 18 of the Twelfth Schedule",
      "the compulsory and optional provisions of each amendment",
      "the State Finance Commission route and why the money lags",
      "the Fifth Schedule powers, paragraph by paragraph",
      "the Sixth Schedule districts and councils by state",
      "the 2019 reorganisation and its effect on the UT list",
      "Madhya Pradesh's panchayat record and its scheduled areas"],
      "Constitution and the two amendments, Laxmikanth chapters 40 and 41, and one Madhya Pradesh source",
      65)

part(18, ["22", "23"], ["23-constitutional-bodies.html", "24-non-constitutional-bodies.html"],
      ["s22-0 to s22-4", "s23-0 to s23-16"],
      ["the seven constitutional bodies, appointment, tenure, removal",
      "the statutory, executive and judicial distinction",
      "NITI, NHRC, the information commissions, CVC, CBI, Lokpal, NIA, NDMA",
      "the state commissions"],
      ["a single grid of the seven with who appoints, for how long and how removed",
      "the 2023 appointment Act for the Election Commission and its challenge",
      "the CBI consent question, state by state",
      "the Lokpal's record since 2014",
      "the NHRC's jurisdiction and its limits",
      "Madhya Pradesh's three state commissions"],
      "Constitution, the statutes that create each body, Laxmikanth chapters 42 to 54",
      65)

part(19, ["24", "25", "26"], ["25-regulatory-quasi-judicial.html", "26-elections-rpa.html", "27-administration-governance.html"],
      ["s24-0 to s24-3", "s25-0 to s25-4", "s26-0 to s26-4"],
      ["regulators and quasi judicial bodies, tribunals under 323A and 323B",
      "the RPA 1950 and 1951, disqualification, the machinery, reform",
      "the All India Services, the reform commissions, e-governance"],
      ["the 2021 tribunals reform and the cases on it",
      "the RPA sections that a question tests",
      "the disqualification route from conviction to the appeal that does not save the seat",
      "the electoral bond judgment of 2024 and what changed",
      "Article 312 and the three All India Services",
      "the reform commissions and one implemented recommendation each",
      "Madhya Pradesh's election machinery and its administration"],
      "Constitution, the RPA and the tribunals statute, Laxmikanth chapters 55 to 61",
      75)

part(20, ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26"],
      ["every chapter file"],
      ["the Madhya Pradesh station of every chapter, MP-1 to MP-8"],
      ["one Madhya Pradesh thread across the book: the state's formation, its institutions, its courts, its panchayats, its elections and its administration"],
      ["1956: the state formed from the Central Provinces and Berar, Madhya Bharat, Vindhya Pradesh and Bhopal",
       "2000: Chhattisgarh carved out, with the districts named",
       "the state's High Court at Jabalpur and its benches",
       "the state's Legislative Assembly and its Council question",
       "the Governor's record and the state's floor tests",
       "the state's panchayat and urban local body elections",
       "the state's Finance Commission awards and its share of the divisible pool",
       "the state's scheduled areas and tribal districts",
       "the state's election turnout and its commission",
       "the state's administrative cadre and district administration"],
      "the state gazetteer, the state government's own publications, the Election Commission of India's state reports, and the Census. One Madhya Pradesh reference book is still missing from the shelf and is item 6 on the acquisition list",
      90,
      "This part writes one answer file, `mp-master.md`, ingested with --chapter mp. Every block carries a HOME line naming chapter and station, because one file feeds twenty six chapters.")

part(21, ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26"],
      ["every chapter file"],
      ["the current affairs station of every chapter"],
      ["two windows for every chapter: 2020 to 2024, and 2024 to October 2026",
       "each item tied to the Article, the Act or the case it tests"],
      ["judgments of 2024, 2025 and 2026 that bear on a chapter, with date, bench and holding",
       "amendments and rules notified since 2020, with the notification number",
       "Election Commission decisions and the electoral bond judgment",
       "PIB releases that change a figure the book prints",
       "state-level items from Madhya Pradesh that reach a polity chapter"],
      "official only: the Supreme Court's own reports, the Gazette of India, PIB, the Election Commission, the Law Ministry, and the Madhya Pradesh government's releases. No newspaper summary may stand as the source where the primary document is available",
      90,
      "One answer file, `ca-master.md`, ingested with --chapter ca. Every block carries WINDOW A or B and a HOME line. Nothing undated, nothing remembered: a current affairs item without a date is not an item.")

HEAD_MASTER = """# PACK 01 · the research contract

**Written.** 27 October 2026, on `arena/edcf8c4f-mp`.
**Parts.** 21. Nineteen content parts and two cross cutting masters.
**Format.** fixed by `tools/ingest_research.py` on `arena/fee670f7-mp`. An answer in any other shape cannot be ingested.

---

## 0. Who does what

The division of labour changed on 28 October 2026. The other AIs in this project can read this repository. They cannot clone it and they cannot write to it. So research is no longer handed to an outside AI with a clone and a branch. It is done here, by the auditor, and committed to `arena/edcf8c4f-mp` as a file in `parts/`.

| role | who | writes what | how it reaches the repository |
|---|---|---|---|
| research | the auditor, on `arena/edcf8c4f-mp` | `polity/research/PACK-01/parts/part-NN.md` | committed directly |
| reading and audit | the second auditor | a review note, returned in chat | the user pastes it back; the auditor files it |
| implementation | the implementor, on `arena/fee670f7-mp` | the chapter HTML | one station per commit on its own branch |
| review | the user | decisions and corrections | chat |

**The consequence for the part briefs.** A part brief is no longer an order to a researcher. It is a plan of record. When the auditor answers a part, the file `parts/part-NN.md` is replaced by the answer in the same ingest format, and the plan survives inside the answer as its TOPIC TREE and its GAPS AND SOURCES. A brief that has not yet been answered keeps the plan shape.

**Parts answered so far:** 11 and 12, both chapter 12, 128 blocks between them, both passing `--strict` with zero errors and zero warnings.

---

## 1. The rule that governs everything

**A fact without a source is not a fact.** Every block carries a SOURCE and, where it is a fact, a DATE. The source is the document, named precisely enough that a reader can find the sentence: the Article, the section, the case with its citation, the notification with its number, the page of a book.

The coaching shelf may be used to FIND a fact. It may never be the SOURCE that is returned, and its name may never appear on a served page. This is the Chapter 01 gate lesson applied to research, so it is fixed once here rather than argued per part.

**Allowed sources, in order of authority:**
1. The Constitution of India, bare Acts, rules and notifications, the Gazette.
2. Judgments as reported, with the citation.
3. Constituent Assembly Debates.
4. Official papers: Law Commission reports, Finance Commission reports, commission reports, Election Commission and PIB material.
5. Laxmikanth, 8th edition, for wording and coverage (`polity/corpus/NN-laxmikanth.txt`).
6. Basu and Pandey for doctrine, flagged when the copy is an OCR extract.

**Forbidden as a source:** any coaching compilation, any YouTube channel, any topper's notes, any blog, Wikipedia, and any undated web summary. These may be read to locate a primary document, and nothing more.

---

## 2. What one answer looks like

Markdown, with these thirteen sections in this order. `ingest_research.py` looks for the section names and reports any that are missing, so a missing section is visible immediately.

| # | Section | What goes in it |
|---:|---|---|
| 1 | METADATA | part number, chapters covered, answer date, the sources actually used, and the count of blocks by type |
| 2 | GENESIS | the causal chain: problem, instrument, consequence, new problem. One line each |
| 3 | TOPIC TREE | every topic and subtopic the chapters must teach, as a nested list, whether or not a fact was found |
| 4 | FACT REGISTER | the numbered FACT blocks, one per fact |
| 5 | PROVISIONS | the Articles and sections quoted verbatim, with the Article number |
| 6 | JUDGMENTS | the CASE blocks: case, year, citation, holding, what changed |
| 7 | CURRENT AFFAIRS | the CURRENT blocks, each with WINDOW A or B |
| 8 | MADHYA PRADESH | the MP blocks, each with a SLOT |
| 9 | PSC DRILL | the forms of question this material supports, with one worked example of each |
| 10 | PYQ | the previous year questions found, with service, year and paper |
| 11 | DIAGRAMS | for each topic, the carrier that should hold it: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Say what the drawing must contain, not how to draw it |
| 12 | CLAIMS | every block again, or the ones needing adjudication, with what is contested and what would settle it |
| 13 | GAPS AND SOURCES | what could not be found, which acquisition would unblock it, and the list of every source used |

### The block format

Exactly this shape, because the ingester parses it:

```
### [F-001] FACT · Short title of the fact
CLAIM: one sentence, with the number in it
SOURCE: Constitution Article 243D(1) / Laxmikanth 8e p.412 / (2017) 10 SCC 1
DATE: 1992-12-24
CONFIDENCE: high
HOME: ch20 s20-5
```

The prefixes and what each requires:

| Prefix | Type | Required fields |
|---|---|---|
| `V` | VERBATIM | CLAIM, SOURCE |
| `J` | JUDGMENT | CLAIM, SOURCE |
| `F` | FACT | CLAIM, SOURCE, DATE |
| `C` | CURRENT | CLAIM, SOURCE, DATE, WINDOW |
| `M` | MP | CLAIM, SOURCE, SLOT |
| `P` | PYQ | CLAIM, SOURCE |
| `X` | CORRECTION | CLAIM, WRONG_IN, SOURCE |

Rules the ingester enforces or warns on, so write to them and not against them:

- DATE is `YYYY`, `YYYY-MM` or `YYYY-MM-DD`. Never "recently", never "in the 1990s".
- FACT must contain a digit in the claim. A fact without a number is a sentence, not a fact.
- WINDOW is exactly `A` (2020 to 2024) or `B` (2024 to October 2026).
- SLOT is `MP-1` to `MP-8`.
- CONFIDENCE is `high`, `medium` or `low`. Use `low` rather than leaving it out.
- STATUS is `current`, `superseded` or `withdrawn`, and only CURRENT blocks need it.
- `HOME:` is not required by the ingester and is required by us: it names the display chapter and the station the fact belongs to, for example `ch12 s12-8`. Without it the implementor has to guess, and guessing is the failure this pack exists to prevent.

---

## 3. The twenty one parts

| Part | Chapters | What it fills | Expected blocks |
|---:|---|---|---:|
"""

TAIL_MASTER = """
---

## 4. How a part is executed

1. Read the part brief and this contract.
2. Read the chapter blueprint for every chapter named, in `polity/blueprints/chapters/`. It lists the topics, the stations and the drawings, so the answer can carry a HOME for every block.
3. Work the gaps in the order given. They are ordered by what the chapter needs first.
4. Write the answer file, named exactly as the brief says.
5. Self check before returning, and state each check in the METADATA section:
   - every FACT has a digit and a DATE;
   - every block has a SOURCE that is not a coaching compilation;
   - every block has a HOME;
   - no section is empty, and an empty section says why;
   - the block count is within the range in the brief.
6. Return the file. Do not summarise it in chat as a substitute; the file is the deliverable.

### If an answer does not fit in one reply

It will happen on parts 1, 2, 14, 15 and 19, which are the heaviest. Do not compress, and do not
drop the source to make room. Finish the section you are in, then write at the foot of the answer:

```
CONTINUES IN part-NNb: the remaining N items from section 2, in this order:
1. ...
2. ...
```

Return that file. The next reply picks up at the marked item with the same ids and the same HOME
convention, so the two halves ingest without a seam. Numbering never restarts.

## 5. What the implementor does with it

On `arena/fee670f7-mp`:

```
python3 tools/ingest_research.py polity/research/PACK-01/parts/<name>.md --chapter <id> --dry-run
python3 tools/ingest_research.py polity/research/PACK-01/parts/<name>.md --chapter <id> --strict
```

The first run reports missing sections, missing fields and warnings without writing anything. The second files the answer as `polity/research/<id>.md`, which is the file a chapter is written from. Then the station work begins, with each block's HOME saying where it goes.

## 6. Acceptance for a part

- The ingester reports **zero errors**. Warnings are permitted and are listed in the return.
- Every gap in the brief is either answered or written into GAPS AND SOURCES with the reason.
- Block count inside the range in the brief.
- No coaching compilation named anywhere.
- Zero em dashes and zero en dashes in the answer file. This is a house rule and it applies to research, not only to served pages.
"""

DATA_NEEDED = """# What is missing from the shelf, and which parts it blocks

**Written.** 27 October 2026.
**Why this page exists.** A research AI can only return what exists. Nine things do not exist in the repository, and three of them block whole chapters. Each row says what to get, why, and which parts wait for it.

| # | What is needed | Why it matters | Blocks | Status |
|---:|---|---|---|---|
| 1 | **Official UPSC Prelims GS-I papers and answer keys, 2011 to 2025, and Mains GS-II papers and keys, 2013 to 2025** | Chapters 27 and 28 are built from nothing else. Question text must be verbatim from the official paper, and no compilation key may be used | 27, 28 entirely | **Not on the shelf.** The one previous year book present is a compilation and may not be cited |
| 2 | **Official MPPSC Prelims and Mains papers with keys, every officially keyed year** | The state track of both exam chapters, plus the state examples in chapters 13, 14, 20 and 26 | 27, 28 state track | **Not on the shelf** |
| 3 | **Constitution of India, bare text, current English version** | The verbatim layer of every chapter. Quotes are never reconstructed from memory | All parts, worst in 07, 08, 09, 12, 17 | **Not on the shelf as a text file**; the chapter pages quote from secondary sources today |
| 4 | **Basu, Introduction to the Constitution, readable text** | Doctrine for chapters 07, 08, 09, 15 | 7, 9, 15 | Two copies on the shelf are image only. Twenty two pages of one survive as OCR in `polity/work/01/ocr/dd-basu-248.txt`. Targeted OCR of about 40 pages would unblock it |
| 5 | **Pandey, Constitutional Law, clean English text** | Doctrine cross check | 7, 9, 15 | The file on the shelf is Hindi in a legacy font. OCR will not fix it. Buy or scan a clean English copy |
| 6 | **One Madhya Pradesh reference book or the MPPSC syllabus documents** | Every MP station, and part 20 entirely | 20, and the MP station of every chapter | **Not on the shelf.** The weakest link in the book |
| 7 | **Bare Acts: RPA 1950 and 1951, Citizenship Act as amended, Tribunals Reforms Act 2021** | Chapters 05, 24, 25 | 6, 19 | **Not on the shelf** |
| 8 | **Constituent Assembly Debates, at least volumes I, II, VII, X and XII** | Chapters 02, 03, 04. The Preamble's 17 October 1949 locators sit in volume X | 3, 4, 5 | **Not on the shelf.** One reported extract is used and flagged |
| 9 | **One modern India history book, 1857 to 1947** | The movements layer of chapter 01 | 2 | **Not on the shelf** |

## What can start now, without any of the nine

Parts 1 to 19 can start today against Laxmikanth, Subramanian, the readable shelf, and public official material. Parts 20 and 21 can start on everything except the state book items.

**Parts 27 and 28 cannot start at all.** Writing their briefs would produce prompts that the implementor cannot execute, which is the failure mode this pack is built to avoid.

## What I need from you, in order

1. **The official papers and keys**, UPSC and MPPSC. Nothing else unblocks two whole chapters.
2. **The Constitution bare text** as a file. It is the single highest value acquisition for the other 26 chapters, because it is the verbatim layer of all of them.
3. **The Madhya Pradesh book.** Part 20 degrades without it and every MP station is thinner than it should be.
4. **Targeted OCR of about 40 Basu pages**, not the whole book. Cheaper and enough.
5. A clean English Pandey, or a decision to teach doctrine from Basu and Subramanian only.
6. The CAD volumes, or a decision to flag every CAD quote as reported rather than read.
"""

AUDITOR2 = """# Brief for the second auditor

**Written.** 27 October 2026 on `arena/edcf8c4f-mp`.
**Reader.** a second audit AI, working independently of the first.
**Task.** review three things: the blueprints, the research pack, and the implementation, in that order. Then say what neither the first auditor nor the planner has caught.

You do not edit HTML. You do not edit another branch. You read, you measure, you report. You also cannot clone: the files below are read on GitHub, in the browser, at the raw addresses given in section 1. Do not ask for a clone and do not ask for a branch; nothing here needs one.

---

## 1. Where everything is, and how to read it without a clone

Every path in the table reads at a URL of this shape:

```
https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/<branch>/<path>
```

For example, this brief is at
`https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/arena/edcf8c4f-mp/polity/research/PACK-01/00-REVIEW-BRIEF-FOR-AUDITOR-2.md`

and the researched part on chapter 12 is at
`https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/arena/edcf8c4f-mp/polity/research/PACK-01/parts/part-11.md`

A directory listing, if you need one, reads at `https://github.com/sindhusinha10-cmyk/mp/tree/<branch>/<path>`. Where this brief tells you to run a script, you cannot run it. Say so in your return and check the same point by reading the two files the script would compare.

---

## 1a. Where everything is

| What | Branch | Path |
|---|---|---|
| The served book, 39 pages | `arena/fee670f7-mp` | `polity/*.html` |
| One blueprint per chapter, 28 files plus an index | `arena/edcf8c4f-mp` | `polity/blueprints/chapters/` |
| The builder that generates them | `arena/edcf8c4f-mp` | `polity/blueprints/build_chapter_blueprints.py`, `chapter_plans.py` |
| This research pack | `arena/edcf8c4f-mp` | `polity/research/PACK-01/` |
| The 28 chapter design | `arena/861081c9-mp` | `polity/audit/ALL-CHAPTERS-BLUEPRINT-FOR-ARCHITECTURE-AI.md` |
| The first auditor's findings | `arena/edcf8c4f-mp` | `polity/audit/AUDIT-10-ch03-preamble-gap.md`, `VALIDATION-02-45a5243.md`, `VALIDATION-03-blueprint-7881020.md` |
| Earlier audits and rulings | `arena/edcf8c4f-mp` | `polity/audit/CHARTER.md`, `DEFECTS-01-repetition.md`, `RULING-01-panels-vs-prose.md`, `CLARITY-02.md`, `AUDIT-06` to `AUDIT-09`, `CONVERSION-MANIFEST-01.md` |
| The standing house rules | `arena/edcf8c4f-mp` | `polity/WORK-ORDER.md`, `polity/TEACHING-SYSTEM.md`, `polity/references`, `polity/prompts/ch01-writing-standard.md` |
| The research ingest contract | `arena/fee670f7-mp` | `tools/ingest_research.py` |
| The no-number-lost gate | `arena/edcf8c4f-mp` | `polity/audit/prototypes/station_delta.py` |

Clone once, then read the branches without checking them out:

```
git clone https://github.com/sindhusinha10-cmyk/mp
cd mp
git fetch origin arena/fee670f7-mp arena/861081c9-mp arena/edcf8c4f-mp
git show origin/arena/edcf8c4f-mp:polity/blueprints/chapters/00-INDEX.md
```

To measure, extract the implementor branch rather than reading it through git:

```
mkdir -p /tmp/impl && git archive origin/arena/fee670f7-mp | tar -x -C /tmp/impl
cd /tmp/impl && python3 tools/check_polity.py
```

---

## 2. What to review, and what to look for

### A. The blueprints, 28 files plus an index

For each chapter file, check:

1. **Is the measurement true?** Re-run `LIVE_ROOT=/tmp/impl LIVE_REF=<ref> python3 polity/blueprints/build_chapter_blueprints.py` and compare. Any station count, word count or figure count that disagrees with the files is a defect.
2. **Are the station ids real?** Every id in section 3 must exist on the implementor tree. Every id in section 5 marked `extend` must exist. Every id marked `new` must not.
3. **Is the topic list examinable?** Cross read against `polity/corpus/NN-laxmikanth.txt` for that chapter. A topic missing from the blueprint that Laxmikanth gives a whole section is a gap.
4. **Is the representation plan drawable?** A panel that needs a photograph, or a scene that names no room, fails. Every Scene row must name the room, and the room must exist in the subject.
5. **Is the acceptance arithmetic possible?** Absent, Thin and Worked must add to the register size. Two chapters have had an off by one error already; check for more.
6. **Is anything claimed as done that is not?** Section 2 of each file says what exists. Verify one claim per chapter by eye.

### B. The research pack

1. **Does it conform to the ingester?** Run `python3 tools/ingest_research.py <a sample answer> --dry-run` on any answer that exists, and read the thirteen sections against the pack.
2. **Is every part executable without a conversation?** The test: could a competent researcher who has never spoken to us produce the answer from the brief alone? If a brief refers to something not in the repo or not in the pack, it fails.
3. **Are the gaps real gaps?** Spot check ten gaps per part against the corpus. A gap that Laxmikanth answers on one page is not a gap, it is a reading we have not done.
4. **Are the source recipes lawful?** No part may make a coaching compilation the source. Check part 2 and part 19 especially, where the temptation is highest.
5. **Are the parts the right size?** A part expecting more than about 100 blocks will not come back in one answer.

### C. The implementation

1. **Run every gate yourself** and report exit codes: `check_polity.py`, `nodash.py`, `byhand_check.py`, `numbers_agree.py`, and `station_delta.py` against the `c0eccef` baseline extracted beside it.
2. **Sample ten stations** and read them as a student would, not as a checker. Say which of the ten you could use in an answer and which you could not.
3. **Check the wiring:** do the nav cards resolve, do the station ids follow the sequence, does any figure repeat another figure's job.
4. **Check the claims:** every return says MEASURE, EVIDENCE, DELTA. Re-run the numbers in the last return. A false number in a return is a more serious finding than a weak paragraph.

---

## 3. The questions I most want a second opinion on

Answer these directly, in one paragraph each. They are the places where the first auditor may be wrong.

1. **Is the 28 chapter structure right?** Two exam chapters at the end, content chapters keeping only pointers, file numbers frozen. The alternative is questions inside each chapter, as today. Which serves a candidate better?
2. **Is the 15 slot chapter grammar too rigid?** Every content chapter takes the same shape. Does that flatten chapters whose subject does not fit, for example Emergency, which is 14 stations of one mechanism?
3. **Is the panel-first design teaching, or is it decoration?** Count, across chapter 01, how many drawings carry facts that appear nowhere in the prose. If the answer is most of them, the book is a diagram book with commentary.
4. **Are the word targets honest?** Chapter 12 at 9,000 to 11,000 words against a 34,707 word source, chapter 15 at 9,000 to 11,000 against 33,371. Is a 25 percent compression of a case-heavy source enough to be complete, or is the target hiding a gap?
5. **Is the research pack asking the right questions?** It asks for facts, judgments, current affairs and drawings. What does it not ask for that a chapter needs?
6. **Is the Madhya Pradesh thread a real thread or a compliance station?** Read three of them and say whether a candidate learns anything about the state that they could use in an MPPSC answer.

---

## 4. Return format

Short first, table second, as the house requires.

```
VERDICT: one sentence a non specialist can act on.

WHAT I CHECKED: the commands you ran, with exit codes, and the files you read.

WHAT IS WRONG: numbered, each with the file, the line or the number, and what it should be.
Anything already known to the first auditor is marked KNOWN so it is not counted twice.

WHAT IS RIGHT: the three things you would defend.

ANSWERS TO THE SIX QUESTIONS: one paragraph each.

WHAT NOBODY HAS ASKED YET: up to five findings that are not on any existing list.
```

Do not score a chapter out of ten unless you state the instrument and the ten categories you used. The first auditor scores on the house rubric in `polity/audit/CHARTER.md`; a second score on a different rubric is worse than no score.
"""


def absent_from(register_rel, html_files, probe_cols=("probe", "regex"), fact_cols=("fact", "fact_text")):
    """Return the facts a register still marks absent, or [] if not readable."""
    if not SRC:
        return []
    path = os.path.join(SRC, register_rel)
    if not os.path.exists(path):
        return []
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    if not rows:
        return []
    keys = {k.strip().lower(): k for k in rows[0].keys()}
    pf = next((keys[c] for c in probe_cols if c in keys), None)
    ff = next((keys[c] for c in fact_cols if c in keys), None)
    if not pf or not ff:
        return []
    files = []
    base = os.path.join(SRC, "polity")
    for fn in html_files:
        path = os.path.join(base, fn)
        if os.path.exists(path):
            files.append(open(path, encoding="utf-8").read())
    if not files:
        return []
    out = []
    for r in rows:
        probe = r.get(pf, "")
        if not probe:
            continue
        hits = 0
        for raw in files:
            body = re.sub(r"\s+", " ", raw)
            try:
                hits += len(re.findall(probe, body, re.I))
            except re.error:
                pass
            if hits:
                break
        if not hits:
            out.append(r.get(ff, "").strip())
    return out


def render_part(d):
    chs = ", ".join(d["chapters"])
    lines = []
    lines.append("# Part %02d · chapters %s\n" % (d["n"], chs))
    lines.append("**Part.** %02d of 21  \n**Chapters.** %s  \n**Expected blocks.** about %d\n"
                 % (d["n"], chs, d["blocks"]))
    lines.append("**Files on the implementor branch.** %s\n" % ", ".join("`%s`" % f for f in d["files"]))
    lines.append("**Stations this part feeds.** %s\n" % ", ".join("`%s`" % s for s in d["stations"]))
    if d.get("note"):
        lines.append("> %s\n" % d["note"])
    lines.append("## 1. What the chapter must end up teaching\n")
    for m in d["must"]:
        lines.append("- %s" % m)
    lines.append("")
    lines.append("## 2. The gaps to close, in the order to work them\n")
    for g in d["gaps"]:
        lines.append("- %s" % g)
    lines.append("")
    regs = {"01": "polity/work/01/29-missed-facts.csv",
            "02": "polity/work/02/29-missed-facts.csv"}
    found = absent_from(regs[d["chapters"][0]], d["files"]) if d["chapters"][0] in regs else []
    if found:
        lines.append("### Facts the register already marks absent, verbatim from the register\n")
        lines.append("These are the exact rows the probe found nowhere in the served pages. Each one must "
                      "come back either as a FACT block or as a written gap with the reason.\n")
        for f in found:
            lines.append("- %s" % f)
        lines.append("")
    elif d["n"] in (1, 2, 3):
        path = regs.get(d["chapters"][0], "")
        if path:
            lines.append("> The register for this chapter is on the implementor branch at `%s`. Its rows are "
                          "the authoritative list for this part: every row whose status is `absent` must come "
                          "back as either a FACT block or a written gap. The first few are already named in "
                          "section 2 above.\n" % path)
    lines.append("## 3. Sources for this part\n")
    lines.append("%s\n" % d["src"])
    lines.append("The coaching shelf may be read to find a primary document. It is never the SOURCE, "
                 "and its name never appears on a served page.\n")
    lines.append("## 4. What to return\n")
    name = "part-%02d.md" % d["n"]
    lines.append("One answer file, `%s`, in the format fixed by the master contract: thirteen sections, "
                 "claim blocks headed `### [F-001] FACT · title`, fields CLAIM, SOURCE, DATE, "
                 "CONFIDENCE and HOME.\n" % name)
    lines.append("Every block carries `HOME: ch<display> s<station>`, because the implementor files each "
                 "fact into a station and must not have to guess.\n")
    lines.append("```\npython3 tools/ingest_research.py polity/research/PACK-01/parts/%s --chapter %s --dry-run\n"
                 "python3 tools/ingest_research.py polity/research/PACK-01/parts/%s --chapter %s --strict\n```\n"
                 % (name, d["chapters"][0].zfill(2), name, d["chapters"][0].zfill(2)))
    lines.append("## 5. Do not\n")
    lines.append("- Do not return a summary instead of the file.\n"
                 "- Do not state a fact without a source, or a fact without a number as a FACT block.\n"
                 "- Do not use the word recently, or any other undated time reference.\n"
                 "- Do not name a coaching compilation, a channel or a topper's notes as a source.\n"
                 "- Do not invent a Madhya Pradesh fact. If the state book is not in hand, write the gap "
                 "into GAPS AND SOURCES and say what would settle it.\n"
                 "- Do not use an em dash or an en dash anywhere.\n")
    return "\n".join(lines) + "\n"


def main():
    os.makedirs(PARTS, exist_ok=True)
    rows, kept = [], []
    for d in P:
        path = os.path.join(PARTS, "part-%02d.md" % d["n"])
        if os.path.exists(path) and "**Researched by.**" in open(path, encoding="utf-8").read(4000) \
                and not os.environ.get("FORCE"):
            kept.append(d["n"])
        else:
            open(path, "w", encoding="utf-8").write(render_part(d))
        rows.append("| %02d | %s | %s | about %d |" % (d["n"], ", ".join(d["chapters"]),
                                                       "; ".join(d["must"][:2])[:70] + " and more", d["blocks"]))
    open(os.path.join(OUT, "00-MASTER-BRIEF.md"), "w", encoding="utf-8").write(
        HEAD_MASTER + "\n".join(rows) + "\n" + TAIL_MASTER)
    open(os.path.join(OUT, "00-DATA-NEEDED.md"), "w", encoding="utf-8").write(DATA_NEEDED)
    open(os.path.join(OUT, "00-REVIEW-BRIEF-FOR-AUDITOR-2.md"), "w", encoding="utf-8").write(AUDITOR2)
    print("wrote %d part briefs and 3 companion briefs to %s" % (len(P) - len(kept), OUT))
    if kept:
        print("kept %d answered parts untouched: %s (set FORCE=1 to overwrite)"
              % (len(kept), ", ".join("%02d" % n for n in kept)))


if __name__ == "__main__":
    main()
