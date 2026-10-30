# Station map for every chapter that has research

The research files were written against a station plan, and the served pages carry a slightly different set. Nothing is missing on either side; the ids simply do not line up one to one. This file is the translation, so the implementor never has to guess where a block goes. Where the plan and the page disagree, the file says so and the page order wins, because the builder places a block by section and never by rank in a plan.

Read it with the research files open. Each row is one station: the id on the served page today, the id the research uses, the title the station should carry, and the number of blocks that land in it. **The block counts are the test.** If a station ends up with fewer blocks than its row says, a block was dropped, and the build must not be committed.

**The count column is generated, not typed.** `python3 polity/research/station_counts.py --check` reads the `HOME:` line of every block in the answered parts, sums a station across the parts that feed it, and refuses a map row that disagrees. It was written after a typed count put five blocks at the courts-outside-courts station and none at the card; the HOME lines said four and one, and the total was right while both rows were wrong. Run the check before quoting a number from this file.

---

## Chapter 12, Parliament, `polity/book/src/13-union-legislature.html`

Research: `parts/part-11.md` (65 blocks) and `parts/part-12.md` (54 blocks), 119 in all. Served page today: 13 stations, 4,160 words.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 12.0 | `s12-0` | `s12-0` | Parliament is three parts, not two Houses | 2 |
| 12.1 | `s12-1` | `s12-1` | The two Houses, and how each is filled | 8 |
| 12.2 | `s12-2` | `s12-2` | Duration: a permanent House and a House with a life | 4 |
| 12.3 | `s12-3` | `s12-3` | Membership, disqualification and the Tenth Schedule | 12 |
| 12.4 | `s12-4` | `s12-4` | The Speaker, the Chairman and the vote that decides a tie | 8 |
| 12.5 | `s12-5` | `s12-5` | Sessions, and the four ways of stopping | 6 |
| 12.6 | `s12-6` | `s12-6` | The four majorities, and the article that uses each | 4 |
| 12.7 | `s12-7` | `s12-7` | A bill, and the three kinds of bill | 11 |
| 12.8 | `s12-8` | `s12-8` | The budget, and what the annual statement must show | 10 |
| 12.9 | new | `s12-16` | From grant to appropriation: cut motions, the guillotine and three funds | 12 |
| 12.10 | new | `s12-13` | The committees of the purse, and the twenty four that sit all year | 12 |
| 12.11 | `s12-9` | `s12-9` | Privileges, and the question of sovereignty | 10 |
| 12.12 | new | `s12-15` | The devices a member has: motions, hours and what each can do | 4 |
| 12.13 | `s12-10` | `s12-10` | Madhya Pradesh in Parliament | 9 |
| 12.14 | `s12-11` | `s12-11` | Current affairs: two windows | 15 |
| 12.15 | `s12-12` | none | The card, and what this chapter admits | 0 |

Three stations are new, and they are the three the blueprint called absent: the money after the budget, the committees, and the devices. Five served stations keep their content and change only their id, if ids are kept contiguous: what is `s12-9` today becomes `s12-11`, `s12-10` becomes `s12-13`, `s12-11` becomes `s12-14`, `s12-12` becomes `s12-15`. **If renumbering is more risk than it is worth, keep every served id as it is and give the three new stations the ids `s12-16`, `s12-13` and `s12-15`, placing them in the reading order above.** The reading order matters, the ids do not.

The card carries no research, by design: it is a synthesis of the chapter, written from the chapter itself.

## Chapter 15, the Supreme Court, `polity/book/src/16-supreme-court.html`

Research: `parts/part-14.md` (73 blocks). Served page today: 13 stations, 4,726 words.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 15.0 | `s15-0` | `s15-0` | One court, one Constitution, and a remark that is quoted | 2 |
| 15.1 | `s15-1` | `s15-1` | **Thirty eight** judges, seven statutes and no constitutional number | 7 |
| 15.2 | `s15-2` | `s15-2` | Consultation: four cases and one word | 4 |
| 15.3 | `s15-3` | `s15-3` | Who can be a judge, what a judge is paid, and how a judge is removed | 8 |
| 15.4 | `s15-4` | `s15-4` | Three temporary judges, three different articles | 1 |
| 15.5 | `s15-5` | `s15-5` | Delhi, a court of record, and the contempt power | 2 |
| 15.6 | `s15-6` | `s15-6` | The jurisdictions, sorted by who else may act | 10 |
| 15.7 | `s15-7` | `s15-7` | Review, activism and PIL are three things, not one | 1 |
| 15.8 | `s15-8` | `s15-8` | The five locks, and the one that does not hold | 2 |
| 15.9 | `s15-9` | `s15-9` | The amendment that lasted a year | 3 |
| 15.10 | new | `s15-13` | Judicial review, from Golaknath to the ninth schedule | 7 |
| 15.11 | new | `s15-14` | PIL: the four cases that built it | 4 |
| 15.12 | new | `s15-15` | Six doctrines a reader is expected to name | 6 |
| 15.13 | `s15-10` | `s15-10` | Madhya Pradesh in the Supreme Court | 11 |
| 15.14 | `s15-11` | `s15-11` | Current affairs: two windows | 9 |
| 15.15 | `s15-12` | none | The card, and what this chapter admits | 0 |

**Ruling on the strength correction, 28 October 2026, ready to build.** The Act is the Supreme Court (Number of Judges) Amendment Act, 2026, Act 14 of 2026, assented on 11 August 2026 and published the same day, deemed to have come into force on 16 May 2026 when the ordinance was promulgated. The sequence to print is eight strengths and seven increases: 8 in 1950, 11 in 1956, 14 in 1960, 18 in **1978**, 26 in 1986, 31 in **2009**, 34 in 2019 and 38 in 2026. The served figure prints 1977 and 2008, so it is a year out twice, and correction block X-004 in `part-14.md` now says so. Working strength is a moving number: print sanctioned 38 as the fact, and mark any working figure to verify against the Department of Justice statement, because the PIB figure of 32 was of 5 May 2026 and press reports give 35 in position in August.

**One headline must change before anything else in this chapter.** The station at `s15-1` is headed "Thirty four". The sanctioned strength of the Supreme Court has been 38 since August 2026, and three correction blocks in the research say so by naming that heading. The heading, the `data-nav` label, the number in the prose, and the card all have to move together, or the chapter prints a number that is no longer true in four places.

## Chapter 16, the High Courts, `polity/book/src/17-high-courts.html`

Research: `parts/part-15.md` (86 blocks). Served page today: 15 stations, 4,297 words.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 16.0 | `s16-0` | `s16-0` | The court most litigants reach | 7 |
| 16.1 | `s16-1` | `s16-1` | Twenty five courts, and the three that serve more than one State | 6 |
| 16.2 | `s16-2` | `s16-2` | Composition and appointment, from the text to the collegium | 6 |
| 16.3 | `s16-3` | `s16-3` | Qualification, oath, salary, and a pension paid by the Union | 7 |
| 16.4 | `s16-4` | `s16-4` | Sixty two, removal, and the transfer without a hearing | 4 |
| 16.5 | `s16-5` | `s16-5` | Acting, additional and retired judges | 4 |
| 16.6 | `s16-6` | `s16-6` | The safeguards, and the two that are particular to a High Court | 2 |
| 16.7 | `s16-7` | `s16-7` | Seven heads of jurisdiction, and the writ that is wider than Article 32 | 12 |
| 16.8 | `s16-8` | `s16-8` | What the Constitution added to a court that already existed | 3 |
| 16.9 | `s16-9` | `s16-9` | The subordinate judiciary, and the officer with two names | 7 |
| 16.10 | `s16-10` | `s16-10` | Five courts that Parliament invented | 5 |
| 16.11 | `s16-11` | `s16-11` | The court that moved, and then divided | 2 |
| 16.12 | `s16-12` | `s16-12` | Madhya Pradesh: Jabalpur, Indore, Gwalior | 9 |
| 16.13 | new | `s16-15` | The All India Judicial Service: the power, the limit, the case | 3 |
| 16.14 | new | `s16-16` | The courts outside the courts: Lok Adalat, Gram Nyayalaya, mediation | 4 |
| 16.15 | `s16-13` | `s16-13` | Current affairs: two windows | 9 |
| 16.16 | `s16-14` | `s16-14` | The card, and what this chapter admits, carrying the ten numbers as a rail inside it (block F-036) | 1 |
Chapter 16 is the odd one out: every served station has research before the build starts, and only two stations are new.

**Ruling on the one blocked question, 28 October 2026.** The implementor found the total right and two rows wrong, and stopped rather than adjusting a count. That was correct and the fault was mine: the count column was typed by hand and put five blocks at the courts-outside-courts station and none at the card. The HOME lines say four and one. So: **the ten numbers are printed as a rail inside the card station, and the card station carries exactly one block, F-036.** Nothing is dropped, no station is added, and the chapter closes at 86 blocks over 17 stations. The count column in this file is now generated by `polity/research/station_counts.py --check`, which reads the HOME lines and refuses a row that disagrees, so this cannot recur.

**The five `HOME: ---` records were a parser artefact, not a defect.** All 86 blocks in `part-15.md` carry a HOME line of the form `HOME: ch16 s16-9`; a parser that splits the file on the `---` separators will read the separator as the value of a missing field. Use `station_counts.py` for the count and do not hand-count.

---

## The test that must pass before a commit

| Chapter | Blocks in research | Blocks placed | Stations served today | Stations after | Words today |
|---|---:|---:|---:|---:|---:|
| 12 | 119 | 119 | 13 | 16 | 4,160 |
| 15 | 73 | 73 | 13 | 16 | 4,726 |
| 16 | 86 | 86 | 15 | 17 | 4,297 |

Two mechanical checks, both already in the repository, both run after every station rather than at the end: `python3 tools/check_chapter.py polity/book/src/<file>.html` and `python3 tools/nodash.py`. Then `python3 tools/build_book.py --check`. A station that loses a block does not pass the first; a paragraph that carries a dash does not pass the second.

## What the research does not give you, and what to do about it

- **No prose.** Every block is a claim with a source, a date and a home station. The sentences are yours to write, and they must be written to the chapter's own voice, not pasted as a list.
- **No figure ids.** The diagrams are specified in words, in section 11 of each part, with the station they belong to and the numbers they must carry. Give them figkit ids yourself and add them to the figure register.
- **No word ceiling.** The chapter's rule is no repetition and no exaggeration; where a claim in the research repeats a sentence already on the page, the research block wins and the older sentence goes.
- **Four blocks are marked medium confidence, and three are marked to verify.** They are named in `polity/audit/AUDIT-11-research-02-chapter-12.md`. Print them as facts only if you can close them; otherwise print them as reported and say so in the sentence.

## Chapter 17, Emergency, `polity/book/src/18-emergency.html`

Research: `parts/part-16.md`, 41 of its 81 blocks. Served page today: 14 stations, 4,308 words, and every station id already matches the research, so nothing has to be renumbered. This is the first chapter where the mapping is the identity.

| Order | Served id | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 17.0 | `s17-0` | `s17-0` | A chapter written for the worst case, and the fear it produces | 3 |
| 17.1 | `s17-1` | none | Three proclamations, and only one of them called an emergency | 0 |
| 17.2 | `s17-2` | `s17-2` | The grounds, the Cabinet, and the word that was removed | 6 |
| 17.3 | `s17-3` | `s17-3` | One month, six months at a time, and a way out | 4 |
| 17.4 | `s17-4` | `s17-4` | What changes, and what does not | 3 |
| 17.5 | `s17-5` | `s17-5` | The right and the remedy: Articles 358 and 359 | 2 |
| 17.6 | `s17-6` | `s17-6` | Article 356, Article 365, and the three year ceiling | 8 |
| 17.7 | `s17-7` | `s17-7` | Bommai, and the propositions that now bind the Centre | 6 |
| 17.8 | `s17-8` | `s17-8` | The financial emergency that has never been declared | 3 |
| 17.9 | `s17-9` | `s17-9` | Three emergencies, one amendment, and the count | 5 |
| 17.10 | `s17-10` | `s17-10` | Nineteen months, and the repair | 6 |
| 17.11 | `s17-11` | `s17-11` | Madhya Pradesh, December 1992 | 6 |
| 17.12 | `s17-12` | `s17-12` | Current affairs: two windows | 3 |
| 17.13 | `s17-13` | none | The card, and what this chapter admits | 0 |

Two warnings for whoever builds this page. The station at `s17-6` must not print a single figure for the number of Article 356 proclamations, because the public record gives 132, 134 and 135; block F-018 explains why and the station should print the range with the reason. The heading at `s17-6` also says "three year ceiling", which was the pre-1978 rule; the ceiling is one year under the Forty-fourth Amendment unless a national emergency is in force and the Election Commission certifies that elections cannot be held.

## Chapter 19, Inter-State Relations, `polity/20-inter-state-relations.html`

Research: `parts/part-16.md`, the other 40 blocks. This page has no station ids at all, because it is an older notes page and not a book source yet. The research proposes `s19-0` to `s19-4`; the implementor may renumber them, provided the water blocks stay in one station and the three Madhya Pradesh and current blocks stay together.

## Chapter 20, Local Government, `polity/21-local-government.html`

Research: `parts/part-17.md`, 34 of its 59 blocks. This page is an older notes page with no station ids and no book source yet, so the build creates the book source and these ids are the order to build in. The blueprint's plan and the research do not agree on the order, so the order below is the research order and it wins: the blueprint had the 74th grid at `s20-2`, and the research puts the term, the reservation and the clock there, with the urban tier at `s20-6`.

| Order | Served id | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 20.0 | new | `s20-0` | Why the third tier had to be written into the Constitution | 3 |
| 20.1 | new | `s20-1` | The Gram Sabha, the three tiers, and the smaller State | 4 |
| 20.2 | new | `s20-2` | The five year term, the six month rule and the reservation floor | 5 |
| 20.3 | new | `s20-3` | The 29 subjects, the funds and the State Finance Commission | 5 |
| 20.4 | new | `s20-4` | The State Election Commission, and the bar on the courts | 3 |
| 20.5 | new | `s20-5` | The exemption in Article 243M, and PESA 1996 | 3 |
| 20.6 | new | `s20-6` | Towns, the 18 subjects, and Madhya Pradesh in fact | 11 |
## Chapter 21, Union Territories, Scheduled and Tribal Areas, `polity/22-uts-scheduled-tribal-areas.html`

Research: `parts/part-17.md`, the other 25 blocks. Also an older notes page with no station ids.

| Order | Served id | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 21.0 | new | `s21-0` | Eight Union territories, and the three with a legislature | 2 |
| 21.1 | new | `s21-1` | Delhi: the 69th Amendment, three excluded subjects, and 2023 | 7 |
| 21.2 | new | `s21-2` | Ordinances, regulations, and a High Court for a territory | 2 |
| 21.3 | new | `s21-3` | The Fifth Schedule, the Tribes Advisory Council and paragraph 5 | 7 |
| 21.4 | new | `s21-4` | The Sixth Schedule, ten councils, and Madhya Pradesh has none | 11 |
**Two counts the implementor must not merge.** Ten States have Scheduled Areas under the Fifth Schedule and four States have Sixth Schedule areas. A page that prints fourteen, or that draws the two schedules as one list, is wrong in the way the examiner is testing for.

## Chapter 22, Constitutional Bodies, `polity/23-constitutional-bodies.html`

Research: `parts/part-18.md`, 43 of its 85 blocks. The page exists and its 8 sections are `map`, `eci`, `tenure`, `upsc`, `finance`, `ag`, `exam`, `quiz`; the last two carry no research. The blueprint's own table needed one repair and this file records it: the blueprint had the Finance Commission folded into the grid at `s22-1` and gave `s22-5` to the State Public Service Commission, but the page keeps a section called `finance`, so the Finance Commission takes `s22-5` and the State commission stays inside `s22-3`, where block M-001 already sits.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 22.0 | `map` | `s22-0` | The board of bodies, and the one test that sorts them | 2 |
| 22.1 | `tenure` | none, the grid is fed by every other station | Appointment, term and removal, in one grid | 0 |
| 22.2 | `eci` | `s22-2` | The Election Commission, its two removal tests and the 2023 Act | 21 |
| 22.3 | `upsc` | `s22-3` | The Public Service Commissions, Union and State, and Article 317 | 11 |
| 22.4 | `ag` | `s22-4` | The CAG and the Attorney General, two offices often confused | 8 |
| 22.5 | `finance` | `s22-5` | The Finance Commission, fifteen of them on one ruler | 7 |
Three stations carry no block of their own and are plates built from the others: `s22-1`, the removal grid, and `s23-0`, the fork, are both drawn from every block on their page, and `s23-15` is the composite timeline. The CURRENT blocks stay at the station whose subject they belong to, so a reader who rebuilds one section still has its current affairs beside it; the timeline at `s23-15` reuses them and prints each item with its month. `exam` and `quiz` take no research block. The PYQ blocks that belong to this chapter are homed at the station whose subject they test, and the chapter 27 drill owns the paper itself.

## Chapter 23, Non Constitutional Bodies, `polity/24-non-constitutional-bodies.html`

Research: `parts/part-18.md`, the other 42 blocks. The page exists and its 17 sections are `triage`, `niti`, `nhrc`, `shrc`, `women`, `cic`, `cvc`, `cbi`, `lokpal`, `nia`, `ndma`, `bci`, `law`, `delimitation`, `mp`, `live`, `quiz`. The station ids now run one to one with that order, which is a change from the blueprint's first draft: it had moved the State commissions to `s23-18` and pushed the State station to `s23-15`, leaving a gap at `s23-12` to `s23-14`. The blueprint table has been corrected to the numbering below, and both files agree.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 23.0 | `triage` | none, the fork is fed by every other station | Three kinds of body, three kinds of power | 0 |
| 23.1 | `niti` | `s23-1` | NITI Aayog, the Law Commission and the bodies made by resolution | 2 |
| 23.2 | `nhrc` | `s23-2` | The National Human Rights Commission, and what it may not do | 4 |
| 23.3 | `shrc` | `s23-3` | The State commission, and the one year clock | 3 |
| 23.4 | `women` | `s23-4` | The National Commission for Women, and the 2018 correction | 3 |
| 23.5 | `cic` | `s23-5` | The Right to Information, four numbers and one chain | 5 |
| 23.6 | `cvc` | `s23-6` | The Central Vigilance Commission, and the 2003 Act | 2 |
| 23.7 | `cbi` | `s23-7` | The CBI, the 1946 Act and the consent door | 4 |
| 23.8 | `lokpal` | `s23-8` | The Lokpal, its five clocks and its exception | 6 |
| 23.9 | `nia` | `s23-9` | The National Investigation Agency, and the door it does not need | 3 |
| 23.10 | `ndma` | `s23-10` | The disaster authorities, three levels and one force | 2 |
| 23.11 | `bci` | `s23-11` | The professional councils, the only bodies here that can disqualify a person | 2 |
| 23.12 | `law` | `s23-12` | The Law Commission, twenty two of them by resolution | 2 |
| 23.13 | `delimitation` | `s23-13` | Delimitation, and why 2026 is not 2002 | 3 |
| 23.14 | `mp` | `s23-14` | Madhya Pradesh's own five bodies, as a ledger | 4 |
| 23.15 | `live` | none, the windows collect the CURRENT blocks that sit at their subject stations | Two windows over the same page | 0 |
| 23.16 | `quiz` | none | The quiz, which withdraws to chapter 27 | 0 |

**Two rules for this page.** The Lokpal, the information commission and the human rights commission all recommend, and none of them punishes; a station that prints "orders the government to pay" is wrong for all three. And the CBI and the NIA are the pair a question sets against each other, so the consent door must appear on both, once as a door and once as an open road.

## Chapter 24, Regulatory and Quasi-Judicial Bodies, `polity/25-regulatory-quasi-judicial.html`

Research: `parts/part-19.md`, 36 of its 105 blocks. The page exists with 6 sections, `meaning`, `map`, `rbi`, `tribunals`, `issues`, `quiz`. The blueprint's numbering skips `s24-4`; it is left unused here too, and the State station keeps the blueprint's `s24-5` and is delivered inside the `map` section.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 24.0 | `meaning` | `s24-0` | What a regulator is, and the 8 statutes that create the 8 of them | 3 |
| 24.1 | `tribunals` | `s24-1` | Articles 323A and 323B, and the line from 1985 to 2021 | 17 |
| 24.2 | `map` and `rbi` | `s24-2` | Each regulator in one row, with the appeal forum | 8 |
| 24.3 | `issues` | `s24-3` | The independence problem, in 3 levers | 4 |
| 24.5 | inside `map` | `s24-5` | Madhya Pradesh's own tribunals and regulators | 8 |
> **Correction, 30 October, planner.** **The block column below is indicative and the chapter total governs.** The chapter 25 rows sum to 49 against the 34 the same file states, and the chapter 26 rows to 38 against 35, so the per station figures double count something. Measured against the blocks actually placed, `s25-5` carries **6**, not 21, and the implementor is right. Read this column as a share of attention, never as a count of blocks.

## Chapter 25, Elections and the Representation of the People Acts, `polity/26-elections-rpa.html`

Research: `parts/part-19.md`, 34 of its 105 blocks. The page exists with 6 sections, `framework`, `process`, `disqualification`, `cases`, `exam`, `quiz`. `exam` and `quiz` take no block.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 25.0 | `framework` | `s25-0` | The six articles that make the election frame | 1 |
| 25.1 | `framework` | `s25-1` | The 1950 Act and the 1951 Act, section by section | 6 |
| 25.2 | `disqualification` | `s25-2` | Section 8, Lily Thomas, and the seat that falls the same day | 7 |
| 25.3 | `cases` | `s25-3` | Corrupt practice, the petition, and the bond judgment | 9 |
| 25.4 | `process` | `s25-4` | The machinery, six steps from roll to result | 5 |
| 25.5 | inside `process` | `s25-5` | Madhya Pradesh in fact: 230 seats, 17 November 2023 | 21 |
## Chapter 26, Administration and Governance, `polity/27-administration-governance.html`

Research: `parts/part-19.md`, the other 35 blocks. The page exists with 5 sections, `frame`, `structure`, `reforms`, `debates`, `quiz`.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 26.0 | `frame` | `s26-0` | The frame: 3 layers and one test | 3 |
| 26.1 | `structure` | `s26-1` | The All India Services, and the one that does not exist | 5 |
| 26.2 | `reforms` | `s26-2` | The reform commissions, and the 4 recommendations that became statutes | 8 |
| 26.3 | `debates` | `s26-3` | Article 311, the conduct rules and the tribunal | 9 |
| 26.4 | inside `frame` | `s26-4` | E-governance and the queue that shortens | 5 |
| 26.5 | inside `structure` | `s26-5` | The State's administration: the collectorate and the 2010 Act | 8 |
**Three warnings for whoever builds these pages.** The tribunal station is the heaviest in the chapter and must not be cut to a paragraph, because the 1997 holding that the High Court's door stays open is the answer to the only tribunal question the examination asks. The election chapter must print the model code outside the six steps, because it is not a statute and a page that lists it as a step teaches the wrong thing. And the administration chapter must keep the all India judicial service row in the matrix with the words "does not exist", because a question on it is asked every year and a matrix that omits the row invites a guess.

## Chapter 13, State Executive, `polity/14-state-executive.html`

Research: `parts/part-13.md`, 51 of its 84 blocks. This page is already cut into stations and the research follows the page, so the served id and the research id are the same and the translation column is a formality here.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 13.0 | `s13-0` | `s13-0` | The four offices, and the one that has no counterpart | 5 |
| 13.1 | `s13-1` | `s13-1` | Appointment, and why the Assembly refused to elect him | 4 |
| 13.2 | `s13-2` | `s13-2` | Qualifications, oath, and a term that is not a term | 4 |
| 13.3 | `s13-3` | `s13-3` | Article 200: the four courses and the proviso that closes one | 5 |
| 13.4 | `s13-4` | `s13-4` | From Punjab in 2023 to Tamil Nadu in 2025 | 4 |
| 13.5 | `s13-5` | `s13-5` | The two kinds of discretion, and the special responsibilities | 5 |
| 13.6 | `s13-6` | `s13-6` | Pardon, ordinance and the limits that mirror the Union | 8 |
| 13.7 | `s13-7` | `s13-7` | Examination relevance: five errors and a table | 7 |
| 13.8 | `s13-8` | `s13-8` | Madhya Pradesh: Raj Bhavan, Bhopal | 11 |
| 13.9 | `s13-9` | `s13-9` | Current affairs: two windows | 7 |
| 13.10 | `s13-10` | none, the card gathers what the stations say | The card, and what this chapter admits | 0 |

## Chapter 14, State Legislature, `polity/15-state-legislature.html`

Research: `parts/part-13.md`, the other 33 blocks. Same rule: the page is already cut into stations and the ids run one to one.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 14.0 | `s14-0` | `s14-0` | One House or two, and the article that lets a State change its mind | 4 |
| 14.1 | `s14-1` | `s14-1` | The Assembly: between sixty and five hundred | 1 |
| 14.2 | `s14-2` | `s14-2` | The Council: five electorates and one sixth nominated | 3 |
| 14.3 | `s14-3` | `s14-3` | Five years against six, and what has to be re-elected | 2 |
| 14.4 | `s14-4` | `s14-4` | Membership: the qualifications, the disqualifications and the seat | 1 |
| 14.5 | `s14-5` | `s14-5` | The presiding officers, the sessions and the six month rule | 2 |
| 14.6 | `s14-6` | `s14-6` | The four month machine: how the Assembly always wins | 4 |
| 14.7 | `s14-7` | `s14-7` | The money bill: fourteen days, and no power to amend or reject | 3 |
| 14.8 | `s14-8` | `s14-8` | The Council weighed: five where it is equal, three where it is not | 4 |
| 14.9 | `s14-9` | `s14-9` | Seventy years of the same argument | 1 |
| 14.10 | `s14-10` | `s14-10` | Madhya Pradesh: the Assembly of 230 | 12 |
| 14.11 | `s14-11` | `s14-11` | Current affairs: two windows | 5 |
| 14.12 | `s14-12` | none, the card gathers what the stations say | The card, and what this chapter admits | 0 |

**Three stations on these pages carry one block and that is the design, not a shortfall.** `s14-1` is a floor and a ceiling, `s14-4` is the membership route and `s14-9` is a list of 5 dates; each is a single idea with a plate, and padding them would break the rule against repetition. If the builder finds a card short, the plate is where the detail goes and not the prose.

**Two corrections that must reach the pages.** Withholding assent is not a veto, and a bill returned and passed again must be assented to; and a Legislative Council cannot pass a no confidence motion, because the ministry is responsible to the Assembly alone. Both are in the research as X-001 and X-003, and both are errors the served pages currently make.

## Chapter 10, System of Government, `polity/11-system-of-government.html`

Research: `parts/part-10.md`, 33 of its 86 blocks. The page is already cut into stations, so the served id and the research id are the same.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 10.0 | `s10-0` | `s10-0` | The choice a constitution makes first | 2 |
| 10.1 | `s10-1` | `s10-1` | Two models, and the traffic between the organs | 2 |
| 10.2 | `s10-2` | `s10-2` | Why the Assembly chose it, and which reason is a principle | 2 |
| 10.3 | `s10-3` | `s10-3` | The five clauses that carry the system | 7 |
| 10.4 | `s10-4` | `s10-4` | Six points at which India is not Britain | 4 |
| 10.5 | `s10-5` | `s10-5` | The cost of the model, with the Indian evidence | 2 |
| 10.6 | `s10-6` | `s10-6` | Six tests, and the question of where power lies | 3 |
| 10.7 | `s10-7` | `s10-7` | Examination relevance: four questions and their errors | 1 |
| 10.8 | `s10-8` | `s10-8` | Madhya Pradesh: a floor test in Bhopal | 10 |
| 10.9 | `s10-9` | `s10-9` | Current affairs: two windows | 2 |
| 10.10 | `s10-10` | none, the card gathers what the stations say | The card, and what this chapter admits | 0 |

## Chapter 11, Union Executive, `polity/12-union-executive.html`

Research: `parts/part-10.md`, the other 53 blocks. Same rule: the page's ids are used unchanged.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 11.0 | `s11-0` | `s11-0` | The five offices, and the article map | 3 |
| 11.1 | `s11-1` | `s11-1` | Electing the President: the college, and who is left out | 5 |
| 11.2 | `s11-2` | `s11-2` | The value of a vote, and the census that will not move | 4 |
| 11.3 | `s11-3` | `s11-3` | Qualifications, term, impeachment and the six month vacancy | 5 |
| 11.4 | `s11-4` | `s11-4` | The powers, sorted by kind rather than recited | 8 |
| 11.5 | `s11-5` | `s11-5` | The veto: three of the four, and the one India does not have | 4 |
| 11.6 | `s11-6` | `s11-6` | The ordinance, and the clock that makes it constitutional | 5 |
| 11.7 | `s11-7` | `s11-7` | Mercy: Article 72, and the limits of a judicial review | 4 |
| 11.8 | `s11-8` | `s11-8` | The Vice President, and the two ways the office is smaller | 2 |
| 11.9 | `s11-9` | `s11-9` | The Prime Minister, the Council, and the Attorney General | 4 |
| 11.10 | `s11-10` | `s11-10` | Five moments in which the text was tested | 3 |
| 11.11 | `s11-11` | `s11-11` | Madhya Pradesh in the electoral college | 5 |
| 11.12 | `s11-12` | `s11-12` | Current affairs: two windows | 2 |
| 11.13 | `s11-13` | none, the card gathers what the stations say | The card, and what this chapter admits | 0 |

**Two corrections the builder must carry into these pages.** The Council of Ministers is responsible to the House of the People and not to Parliament, which is the mistake the served page repeats in its collective responsibility paragraph. And India has no qualified veto: a bill returned and passed again must be assented to, so the American override vote must not appear in the veto station, which is `s11-5`.

## Chapter 8, Directive Principles, `polity/09-dpsp.html`

Research: `parts/part-09.md`, 47 of its 82 blocks. The page is already cut into stations, so the served id and the research id are the same.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 8.0 | `s8-0` | `s8-0` | The choice of 1949: a promise without a remedy | 3 |
| 8.1 | `s8-1` | `s8-1` | The sixteen articles, in three families | 6 |
| 8.2 | `s8-2` | `s8-2` | What non justiciability does and does not mean | 6 |
| 8.3 | `s8-3` | `s8-3` | The conflict with Part III, and the balance | 7 |
| 8.4 | `s8-4` | `s8-4` | Five cases in which a directive decided something | 5 |
| 8.5 | `s8-5` | `s8-5` | Part IVA: the eleven duties | 4 |
| 8.6 | `s8-6` | `s8-6` | Four amendments, and what each one changed | 2 |
| 8.7 | `s8-7` | `s8-7` | Examination relevance: article numbers and three errors | 2 |
| 8.8 | `s8-8` | `s8-8` | Madhya Pradesh: panchayats, forests and schools | 11 |
| 8.9 | `s8-9` | `s8-9` | Current affairs: two windows | 5 |
| 8.10 | `s8-10` | none, the card gathers what the stations say | The card | 0 |

## Chapter 9, Amendment and Basic Structure, `polity/10-amendment-basic-structure.html`

Research: `parts/part-09.md`, the other 35 blocks. Same rule: the page's ids are used unchanged.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 9.0 | `s9-0` | `s9-0` | Two questions, and the one the text answers | 2 |
| 9.1 | `s9-1` | `s9-1` | Three routes, three depths | 3 |
| 9.2 | `s9-2` | `s9-2` | The procedure, and the two details that are always asked | 4 |
| 9.3 | `s9-3` | `s9-3` | The contest that produced the doctrine | 6 |
| 9.4 | `s9-4` | `s9-4` | The basic structure, and what it has done | 8 |
| 9.5 | `s9-5` | `s9-5` | The judgment of 2024 on the Preamble | 1 |
| 9.6 | `s9-6` | `s9-6` | Amendment as an instrument of government | 2 |
| 9.7 | `s9-7` | `s9-7` | Examination relevance: three lists and one doctrine | 1 |
| 9.8 | `s9-8` | `s9-8` | Madhya Pradesh and the amending power | 7 |
| 9.9 | `s9-9` | `s9-9` | Current affairs: two windows | 4 |
| 9.10 | `s9-10` | none, the card gathers what the stations say | The card | 0 |

**Three stations on these pages carry one block and that is the design.** `s9-5` is one judgment, `s9-7` is one table of three lists, and `s8-6` is one line of amendment history per amendment; each is a single idea with a plate, and the detail belongs in the plate and not in a padded paragraph.

**Two corrections that must reach the pages.** The forty-second Amendment did not make the directive principles enforceable, and Article 31C has protected only Articles 39(b) and 39(c) since 1980, not every directive. Both errors are common and both are in the research as X-001 and X-002.
## Chapter 7, Fundamental Rights, `08a-architecture-of-rights.html`, `08b-equality-and-freedom.html`, `08c-exploitation-religion-minorities.html`

Research: `parts/part-07.md` (91 blocks, files 08a and 08b) and `parts/part-08.md` (71 blocks, file 08c). This chapter is served as 3 pages, so a station id carries the page letter: `s7a-1` is station 1 of the first file. `station_counts.py` reads that form as well as the plain form.

Two things the implementor must know before placing a single block.

1. **`s7c-4` carries two subjects.** The blueprint calls that station "Articles 27 and 28", and its own topic probe sends the property question, Articles 31A, 31B, 31C and 300A, to the same station, because the page has never had a property station of its own. The research follows the topic probe: 26 blocks land there, most of them about property. Do not split them to a new id without adding that id to this map first.
2. **The property question is not a Part III right after 1979.** The blocks at `s7c-4` say so in the first line of every one of them, and the plate carries a red bar across 1976. A page that prints property among the six rights contradicts its own research.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 7.1 | `s7a-0` | `s7a-0` | The four moving parts | 1 |
| 7.2 | `s7a-1` | `s7a-1` | Article 12 | 8 |
| 7.3 | `s7a-2` | `s7a-2` | Article 13 | 8 |
| 7.4 | `s7a-3` | `s7a-3` | Article 13 against Article 368 | 2 |
| 7.5 | `s7a-4` | `s7a-4` | Article 32 | 4 |
| 7.6 | `s7a-5` | `s7a-5` | Article 226 | 3 |
| 7.7 | `s7a-6` | `s7a-6` | Articles 33, 34 and 35 | 4 |
| 7.8 | `s7a-7` | none, the station is written from the blocks beside it | The exam lens | 0 |
| 7.9 | `s7a-8` | `s7a-8` | Madhya Pradesh | 3 |
| 7.10 | `s7a-9` | none, the station is written from the blocks beside it | Current affairs | 0 |
| 7.11 | `s7a-10` | none, the station is written from the blocks beside it | The card | 0 |
| 7.12 | `s7a-12` | none, the station is written from the blocks beside it | Article 32 against Article 226, new | 0 |
| 7.13 | `s7a-13` | `s7a-13` | The six rights, and the one that is not, new | 1 |
| 7.14 | `s7b-0` | `s7b-0` | The shape of the guarantee | 3 |
| 7.15 | `s7b-1` | `s7b-1` | Article 14 | 7 |
| 7.16 | `s7b-2` | `s7b-2` | Article 15 | 4 |
| 7.17 | `s7b-3` | `s7b-3` | Article 16 and reservation | 6 |
| 7.18 | `s7b-4` | `s7b-4` | Articles 17 and 18 | 4 |
| 7.19 | `s7b-5` | `s7b-5` | Article 19 | 10 |
| 7.20 | `s7b-6` | `s7b-6` | Article 20 | 3 |
| 7.21 | `s7b-7` | `s7b-7` | Article 21 | 12 |
| 7.22 | `s7b-8` | `s7b-8` | Article 22 | 5 |
| 7.23 | `s7b-9` | `s7b-9` | The exam lens | 1 |
| 7.24 | `s7b-10` | none, the station is written from the blocks beside it | Madhya Pradesh | 0 |
| 7.25 | `s7b-11` | `s7b-11` | Current affairs | 8 |
| 7.26 | `s7b-12` | none, the station is written from the blocks beside it | The card | 0 |
| 7.27 | `s7b-14` | `s7b-14` | Article 21, the ladder 1950 to 2017, new | 2 |
| 7.28 | `s7c-0` | `s7c-0` | The design | 1 |
| 7.29 | `s7c-1` | `s7c-1` | Articles 23 and 24 | 10 |
| 7.30 | `s7c-2` | `s7c-2` | Article 25 | 3 |
| 7.31 | `s7c-3` | `s7c-3` | Article 26 | 2 |
| 7.32 | `s7c-4` | `s7c-4` | Articles 27 and 28, and the property question | 27 |
| 7.33 | `s7c-5` | `s7c-5` | Articles 29 and 30 | 13 |
| 7.34 | `s7c-6` | `s7c-6` | The essential practices test | 6 |
| 7.35 | `s7c-7` | `s7c-7` | Secularism | 1 |
| 7.36 | `s7c-8` | none, the station is written from the blocks beside it | The exam lens | 0 |
| 7.37 | `s7c-9` | `s7c-9` | Madhya Pradesh | 7 |
| 7.38 | `s7c-10` | `s7c-10` | Current affairs | 4 |
| 7.39 | `s7c-11` | none, the station is written from the blocks beside it | The card | 0 |
| 7.40 | `s7c-13` | none, the station is written from the blocks beside it | The eight freedoms and the clause that cuts each one, new | 0 |

**Stations with no blocks, and why.** `s7a-7`, `s7b-9` and `s7c-8` are the exam lens stations and are written from the drill and the drill's answers in section 9 of each part. `s7a-10`, `s7b-12` and `s7c-11` are the card stations and gather what the other stations already say. `s7a-9`, `s7b-10` and `s7c-11` are empty because the current affairs of this chapter sit at the stations they belong to, and because the Madhya Pradesh entries are at `s7a-8` and `s7c-9`. `s7a-12`, `s7a-13`, `s7b-14` and `s7c-13` are the four stations the blueprint asks to be added; `s7a-12` and `s7c-13` are plates and carry no block of their own, and are drawn from `s7b-5`, `s7b-14` and the judgments in section 6 of part 07.

**What the research says that the pages do not.** Four corrections are attached to this chapter and each is a sentence a page must stop printing: Article 19 has 6 freedoms and not 7, Article 14 is for every person and not only for citizens, the 44th Amendment protected Articles 20 and 21 instead of abolishing emergency, and the 50 percent ceiling is a judgment and not a clause.

## Chapter 5, Citizenship, `06-citizenship.html`

Research: `parts/part-06.md`, 30 blocks of its 74. The page already carries station ids, so the served id and the research id are the same, with one exception below.

The exception matters. **`s5-5` is the OCI card station and carries no block of its own**, because the OCI card is a statutory creature of the Citizenship Act and every fact about it sits in `s5-3` (the five ways in), `s5-6` (the 2019 Act) and `s5-11` (the current affairs). The implementor must build `s5-5` from C-003 and F-009 to F-014 and must not wait for a block homed there. If a block is wanted at `s5-5` for tidiness, it must be added to this map in the same commit.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 5.0 | `s5-0` | none, written from the blocks beside it | The question the text refuses | 0 |
| 5.1 | `s5-1` | `s5-1` | Part II, article by article | 7 |
| 5.2 | `s5-2` | `s5-2` | Why one citizenship | 2 |
| 5.3 | `s5-3` | `s5-3` | Five ways in | 4 |
| 5.4 | `s5-4` | `s5-4` | Three ways out | 5 |
| 5.5 | `s5-5` | none, written from the blocks beside it | The OCI card | 0 |
| 5.6 | `s5-6` | `s5-6` | The CAA 2019 | 3 |
| 5.7 | `s5-7` | `s5-7` | Assam and the NRC | 2 |
| 5.8 | `s5-8` | `s5-8` | The cases | 5 |
| 5.9 | `s5-9` | `s5-9` | The exam lens | 4 |
| 5.10 | `s5-10` | `s5-10` | Madhya Pradesh | 5 |
| 5.11 | `s5-11` | `s5-11` | Current affairs | 5 |
| 5.12 | `s5-12` | none, written from the blocks beside it | The card | 0 |

**What the research says that the page has to stop getting wrong.** Citizenship is not a fundamental right and is not enforced under Article 32. India has one citizenship and not two. The consent of a State is not required for a change of boundary. A new State is made by an ordinary Act under Article 3 read with Article 4, and never by an amendment, the only exception being a territory that was not part of India at all.

## Chapter 6, The Union and its Territory, `07-union-and-territories.html`

Research: the other 44 blocks of `parts/part-06.md`. Same rule: the page's ids are used unchanged.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 6.0 | `s6-0` | `s6-0` | Union of States | 2 |
| 6.1 | `s6-1` | `s6-1` | Territory of India | 2 |
| 6.2 | `s6-2` | `s6-2` | Articles 2 and 3 | 12 |
| 6.3 | `s6-3` | `s6-3` | Cession, boundary, statute | 4 |
| 6.4 | `s6-4` | `s6-4` | The map, 1950 to 2019 | 6 |
| 6.5 | `s6-5` | `s6-5` | The 2023 judgment | 2 |
| 6.6 | `s6-6` | `s6-6` | The exam lens | 2 |
| 6.7 | `s6-7` | `s6-7` | Madhya Pradesh | 7 |
| 6.8 | `s6-8` | `s6-8` | Current affairs | 3 |
| 6.9 | `s6-9` | none, written from the blocks beside it | The card | 0 |

**`s6-2` carries twelve blocks because the whole of Articles 2, 3 and 4 sits there**, including the proviso, both Explanations and the Berali rule's neighbour Article 4. That is the heaviest station in the chapter and the place where a page most easily prints "with the consent of the State", which the Constitution does not say.

**Two stations are empty on purpose.** `s6-6` and `s5-9` are the exam lens stations and are written from the drill and its answers. `s5-12` and `s6-9` are the card stations and gather what the other stations already say.

## Chapter 1, Historical Background 1600 to 1947, `01a-trading-company.html`, `01b-company-rule.html`, `01c-crown-and-transfer.html`

Research: `parts/part-01.md` (53 blocks, 1600 to 1781), `parts/part-02.md` (70 blocks, 1784 to 1947) and `parts/part-23.md` (62 blocks, 1876 to 1946, the movements, the organisations and the trials). **The third part was added on 29 October 2026** after a search of the first two found no block at all on Jallianwala Bagh, the Dandi march, the Muslim League, the Ghadar Party, the AITUC, Tilak's trial or the INA trial. Its weight sits at `p3-s6` with 20 blocks, the organisations and the campaigns, and at `p3-s23` with 22, the State's own record. **Chapter 01 is the one chapter whose station ids are not of the s-form**: the pages were built before the s-ids existed and carry `p1-s1`, `p2-s7`, `p3-s23`. `station_counts.py` reads that form as well as the other two, and a builder must not renumber them.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 1.s1 | `p1-s1` | `p1-s1` | How the British arrived | 10 |
| 1.s2 | `p1-s2` | `p1-s2` | The machine in 1757 | 10 |
| 1.s1 | `p2-s1` | `p2-s1` | The diwani, 1765 | 6 |
| 1.s2 | `p2-s2` | `p2-s2` | The starting point, 1772 | 3 |
| 1.s3 | `p2-s3` | `p2-s3` | Regulating Act 1773 | 9 |
| 1.s4 | `p2-s4` | `p2-s4` | Amending Act 1781 | 15 |
| 1.s5 | `p2-s5` | `p2-s5` | Pitt's India Act 1784 | 4 |
| 1.s6 | `p2-s6` | `p2-s6` | Charter Act 1793 | 2 |
| 1.s7 | `p2-s7` | `p2-s7` | The comparison table | 2 |
| 1.s8 | `p2-s8` | `p2-s8` | Charter Act 1813 | 3 |
| 1.s9 | `p2-s9` | `p2-s9` | Charter Act 1833 | 4 |
| 1.s10 | `p2-s10` | `p2-s10` | Charter Act 1853 | 3 |
| 1.s11 | `p2-s11` | none, written from the blocks beside it | The Acts ladder, new | 0 |
| 1.s1 | `p3-s1` | none, written from the blocks beside it | Part 3 station 1 | 0 |
| 1.s2 | `p3-s2` | `p3-s2` | Part 3 station 2 | 4 |
| 1.s3 | `p3-s3` | `p3-s3` | Part 3 station 3 | 1 |
| 1.s4 | `p3-s4` | `p3-s4` | Part 3 station 4 | 1 |
| 1.s5 | `p3-s5` | `p3-s5` | Part 3 station 5 | 1 |
| 1.s6 | `p3-s6` | `p3-s6` | Part 3 station 6 | 20 |
| 1.s7 | `p3-s7` | `p3-s7` | Part 3 station 7 | 15 |
| 1.s8 | `p3-s8` | `p3-s8` | Part 3 station 8 | 3 |
| 1.s9 | `p3-s9` | `p3-s9` | Part 3 station 9 | 2 |
| 1.s10 | `p3-s10` | `p3-s10` | Part 3 station 10 | 9 |
| 1.s11 | `p3-s11` | `p3-s11` | Part 3 station 11 | 5 |
| 1.s12 | `p3-s12` | `p3-s12` | Part 3 station 12 | 2 |
| 1.s13 | `p3-s13` | `p3-s13` | Part 3 station 13 | 5 |
| 1.s14 | `p3-s14` | `p3-s14` | Part 3 station 14 | 7 |
| 1.s15 | `p3-s15` | `p3-s15` | Part 3 station 15 | 2 |
| 1.s16 | `p3-s16` | `p3-s16` | Part 3 station 16 | 2 |
| 1.s17 | `p3-s17` | `p3-s17` | Part 3 station 17 | 1 |
| 1.s18 | `p3-s18` | `p3-s18` | Part 3 station 18 | 2 |
| 1.s19 | `p3-s19` | none, written from the blocks beside it | Part 3 station 19 | 0 |
| 1.s20 | `p3-s20` | `p3-s20` | Part 3 station 20 | 4 |
| 1.s21 | `p3-s21` | `p3-s21` | Part 3 station 21 | 8 |
| 1.s22 | `p3-s22` | none, written from the blocks beside it | Part 3 station 22 | 0 |
| 1.s23 | `p3-s23` | `p3-s23` | Part 3 station 23 | 22 |
| 1.s24 | `p3-s24` | `p3-s24` | Part 3 station 24 | 2 |
| 1.s25 | `p3-s25` | none, written from the blocks beside it | Part 3 station 25 | 0 |
| 1.s26 | `p3-s26` | none, written from the blocks beside it | Part 3 station 26 | 0 |
| 1.s27 | `p3-s27` | none, written from the blocks beside it | Part 3 station 27 | 0 |
| 1.s28 | `p3-s28` | `p3-s28` | Part 3 station 28 | 2 |
| 1.s29 | `p3-s29` | none, written from the blocks beside it | Part 3 station 29 | 0 |
| 1.s30 | `p3-s30` | none, written from the blocks beside it | Part 3 station 30 | 0 |
| 1.s31 | `p3-s31` | none, written from the blocks beside it | Part 3 station 31 | 0 |

## Chapter 2, Making of the Constitution, `02-making-of-constitution.html`

Research: `parts/part-03.md`, 42 blocks. The page carries its own ids and the research uses them unchanged.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 2.0 | `s2-0` | none, written from the blocks beside it | Three dates and one question | 0 |
| 2.1 | `s2-1` | `s2-1` | The demand, 1895 to 1946 | 2 |
| 2.2 | `s2-2` | `s2-2` | The design: 389 seats | 1 |
| 2.3 | `s2-3` | `s2-3` | The election of 1946 | 2 |
| 2.4 | `s2-4` | `s2-4` | The first sitting | 2 |
| 2.5 | `s2-5` | `s2-5` | The Objectives Resolution | 2 |
| 2.6 | `s2-6` | `s2-6` | 1947: the room changes | 2 |
| 2.7 | `s2-7` | `s2-7` | The committees | 1 |
| 2.8 | `s2-8` | `s2-8` | The draft and the country's reply | 2 |
| 2.9 | `s2-9` | `s2-9` | Three readings | 3 |
| 2.10 | `s2-10` | `s2-10` | The other Parliament | 4 |
| 2.11 | `s2-11` | `s2-11` | The signature and the commencement | 5 |
| 2.12 | `s2-12` | `s2-12` | What the Assembly thought a constitution was | 3 |
| 2.13 | `s2-13` | `s2-13` | The Hindi text | 1 |
| 2.14 | `s2-14` | `s2-14` | Who did what | 1 |
| 2.15 | `s2-15` | `s2-15` | The exam lens | 4 |
| 2.16 | `s2-16` | `s2-16` | Madhya Pradesh | 7 |
| 2.17 | `s2-17` | `s2-17` | Current affairs | 2 |
| 2.18 | `s2-18` | none, written from the blocks beside it | The card | 0 |

## Chapter 3, the Assembly and the Six Charges, `03a-the-assembly.html`, `03b-the-charges.html`, `03c-the-legacy.html`

Research: `parts/part-04.md`, 46 blocks. The lettered form `s3a-1` is read by `station_counts.py` since 29 October.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 3.0 | `s3a-0` | none, written from the blocks beside it | The map | 0 |
| 3.1 | `s3a-1` | `s3a-1` | The mandate and the arithmetic | 3 |
| 3.2 | `s3a-2` | `s3a-2` | Who voted, and how a member was chosen | 2 |
| 3.3 | `s3a-3` | `s3a-3` | Who sat in the room | 1 |
| 3.4 | `s3a-4` | `s3a-4` | The committees | 2 |
| 3.5 | `s3a-5` | `s3a-5` | Eleven sessions, 165 days | 2 |
| 3.6 | `s3a-6` | `s3a-6` | How a clause was made | 2 |
| 3.7 | `s3a-7` | `s3a-7` | Who was not in the room | 1 |
| 3.8 | `s3a-8` | none, written from the blocks beside it | The card | 0 |
| 3.9 | `s3a-9` | `s3a-9` | Salient features on one page, new | 1 |
| 3.0 | `s3b-0` | none, written from the blocks beside it | The six charges | 0 |
| 3.1 | `s3b-1` | `s3b-1` | Charge 1: not elected | 2 |
| 3.2 | `s3b-2` | `s3b-2` | Charge 2: one party | 1 |
| 3.3 | `s3b-3` | `s3b-3` | Charge 3: a lawyers' document | 1 |
| 3.4 | `s3b-4` | `s3b-4` | Charge 4: fast and borrowed | 4 |
| 3.5 | `s3b-5` | `s3b-5` | Charge 5: the League absent | 2 |
| 3.6 | `s3b-6` | `s3b-6` | Charge 6: no social revolution | 2 |
| 3.7 | `s3b-7` | `s3b-7` | The defeated amendments | 2 |
| 3.8 | `s3b-8` | none, written from the blocks beside it | The social revolution, tested | 0 |
| 3.9 | `s3b-9` | `s3b-9` | What the Assembly got wrong | 1 |
| 3.10 | `s3b-10` | none, written from the blocks beside it | The verdict | 0 |
| 3.0 | `s3c-0` | `s3c-0` | What it became | 2 |
| 3.1 | `s3c-1` | `s3c-1` | Mains model answer | 3 |
| 3.2 | `s3c-2` | `s3c-2` | Exam items and traps | 4 |
| 3.3 | `s3c-3` | `s3c-3` | Madhya Pradesh | 7 |
| 3.4 | `s3c-4` | `s3c-4` | Current affairs | 3 |
| 3.5 | `s3c-5` | none, written from the blocks beside it | The memory hall | 0 |
| 3.6 | `s3c-6` | none, written from the blocks beside it | The ledger | 0 |

## Chapter 4, the Preamble, `05-preamble.html`

Research: `parts/part-05.md`, 45 blocks. `s4-5` carries 9 blocks and is the doctrine station: the Preamble is a part of the Constitution and is not enforceable, and both sentences live there.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 4.0 | `s4-0` | `s4-0` | The map | 1 |
| 4.1 | `s4-1` | `s4-1` | The text | 4 |
| 4.2 | `s4-2` | `s4-2` | Where the words came from | 2 |
| 4.3 | `s4-3` | `s4-3` | The six words | 4 |
| 4.4 | `s4-4` | `s4-4` | The four promises | 5 |
| 4.5 | `s4-5` | `s4-5` | Is it law? | 9 |
| 4.6 | `s4-6` | `s4-6` | The one amendment | 7 |
| 4.7 | `s4-7` | `s4-7` | The Hindi Preamble | 2 |
| 4.8 | `s4-8` | `s4-8` | The examination | 3 |
| 4.9 | `s4-9` | `s4-9` | Madhya Pradesh | 7 |
| 4.10 | `s4-10` | `s4-10` | Current affairs | 4 |
| 4.11 | `s4-11` | none, written from the blocks beside it | The ledger | 0 |

## Parts 20 and 21, the two master files

`parts/part-20.md` is the Madhya Pradesh master, 55 blocks, and `parts/part-21.md` is the current affairs master, 54 blocks. **Neither adds a station of its own.** A block in either file carries the HOME line of the chapter station it belongs to, so the two masters raise the count at stations this map already lists, and nothing else.

Two rules for the builder.

1. **The Madhya Pradesh master is the weakest file in the pack.** 47 of the 208 State slots are filled and the other 161 are named in its section 13 with the document that would settle each. A page that needs an unfilled slot prints "to verify" with the date of the search. It must not be filled from memory.
2. **The current affairs master is dated, not remembered.** Every block carries the day of the event, a window A or B, a review date and a status. A block whose review date has passed is a defect that `check_pack.py` refuses, and the file is rechecked rather than trusted.


## Chapter 18, Centre-State Relations, `19-centre-state-relations.html`

Research: `parts/part-22.md`, 60 blocks. **This part was added on 29 October 2026.** The pack had planned 21 parts and one of them, part 18, was written for chapters 22 and 23, so chapter 18 was left with no part of its own and only a Madhya Pradesh block and a current affairs block from the two masters. The gap was found by counting the HOME lines by chapter rather than by trusting the part count, and `part-22.md` closes it.

**`s18-4` carries 7 blocks and `s18-6` carries 9**, and they are the two stations a page gets wrong: the 5 doors into the State List at `s18-4`, and the 4 levers of administrative control together with Article 355 and the Inter State Council at `s18-6`. Article 263 is not a court, and the plate at that station must say so.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 18.0 | `s18-0` | none, written from the blocks beside it | The quarrel | 0 |
| 18.1 | `s18-1` | `s18-1` | Where a law runs | 2 |
| 18.2 | `s18-2` | `s18-2` | The lists | 5 |
| 18.3 | `s18-3` | `s18-3` | Supremacy and repugnancy | 5 |
| 18.4 | `s18-4` | `s18-4` | Five doors | 7 |
| 18.5 | `s18-5` | `s18-5` | Four levers | 1 |
| 18.6 | `s18-6` | `s18-6` | Administration | 9 |
| 18.7 | `s18-7` | `s18-7` | Money | 4 |
| 18.8 | `s18-8` | `s18-8` | The Finance Commission | 5 |
| 18.9 | `s18-9` | `s18-9` | GST | 5 |
| 18.10 | `s18-10` | `s18-10` | West Bengal, 1962 | 3 |
| 18.11 | `s18-11` | `s18-11` | The record | 3 |
| 18.12 | `s18-12` | `s18-12` | Why the gap survives | 2 |
| 18.13 | `s18-13` | `s18-13` | Madhya Pradesh | 6 |
| 18.14 | `s18-14` | `s18-14` | Current affairs | 4 |
| 18.15 | `s18-15` | none, written from the blocks beside it | Lexicon | 0 |
| 18.16 | `s18-16` | none, written from the blocks beside it | Recall | 0 |
| 18.17 | `s18-17` | `s18-17` | Prelims | 3 |
| 18.18 | `s18-18` | `s18-18` | Mains | 1 |
| 18.19 | `s18-19` | none, written from the blocks beside it | Coverage | 0 |
**The one correction a builder must carry.** Article 254 does not say the Union always wins: clause (2) lets the State law prevail inside the State if it was reserved and received the President's assent. The repugnancy station is built on that pair.

## Chapter 19, the station counts the page never had

Chapter 19's note above says the page carries no station ids and the research proposes `s19-0` to `s19-4`. The counts are set out here, because a proposed id without a count cannot be checked.

| Order | Served id today | Research HOME | Station | Blocks |
|---:|---|---|---|---:|
| 19.0 | none, the page has no ids | `s19-0` | The 3 kinds of inter State question | 2 |
| 19.1 | none | `s19-1` | Article 131, the suit between States | 9 |
| 19.2 | none | `s19-2` | Articles 261, 262 and the water tribunals | 10 |
| 19.3 | none | `s19-3` | Inter State trade and Article 301 to 307 | 4 |
| 19.4 | none | `s19-4` | Madhya Pradesh and current affairs | 3 |
**A note on chapter 19's method.** Because the page has no ids, the implementor creates them from this table and must report back the 5 ids it created, so the next run of `station_counts.py` checks the same 5 rather than a new set.
