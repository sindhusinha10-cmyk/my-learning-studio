# Chapter 12 · Parliament

**Display number.** 12  
**Files.** `13-union-legislature.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 13 stations, 5198 words, 9 figures. Counted from the served HTML by `polity/blueprints/build_chapter_blueprints.py`; `h2` with an id is the station unit.

## 1. The promise

Two Houses, three functions, and the machinery that turns a bill into a law.

## 2. What exists today

13 stations, s12-0 to s12-12, 5,198 words, coverage 25% against a 34,707 word source. The largest measured gap in the book.

## 3. Stations measured, and what happens to each

### `13-union-legislature.html` · 13 stations, 5198 words, 9 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s12-0` | Three parts | 309 | 1 | keep |
| 2 | `s12-1` | Composition | 352 | 0 | keep |
| 3 | `s12-2` | Duration | 190 | 0 | keep |
| 4 | `s12-3` | Membership | 438 | 1 | keep |
| 5 | `s12-4` | Presiding officers | 240 | 0 | keep |
| 6 | `s12-5` | Sessions | 525 | 2 | keep |
| 7 | `s12-6` | Four majorities | 318 | 1 | keep |
| 8 | `s12-7` | A bill | 676 | 2 | keep |
| 9 | `s12-8` | The budget | 513 | 1 | keep |
| 10 | `s12-9` | Privileges | 181 | 0 | keep |
| 11 | `s12-10` | Madhya Pradesh | 499 | 0 | keep |
| 12 | `s12-11` | Current affairs | 558 | 1 | keep |
| 13 | `s12-12` | The card | 399 | 0 | keep |

## 4. What is missing

Committees are named, not shown. The budget route, the devices in each House and the passage of a bill are told, not drawn. This chapter should be twice its size.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s12-13` | new | The committees matrix | Matrix | each committee, its members, its mandate, and one case where it changed a law |
| `s12-14` | new | The legislative flow of a bill | Flow | first House, second House, the two disagreement routes, assent, and where the money bill differs |
| `s12-15` | new | The devices in each House | Tile | question hour, zero hour, adjournment, no confidence, censure, calling attention, each with what it can and cannot do |
| `s12-16` | new | The budget as a whole | Flow | the charge on the Consolidated Fund, the vote on account, cut motions, the grants, and Article 112 to 114 in order |

## 6. Madhya Pradesh

The state legislature is Chapter 14; keep this station to the state's members and their record, and cross-link.

## 7. Current affairs, two windows

Two windows; privileges, suspension of members and the productivity numbers are the examinable ones.

## 8. Examination feed

Prelims on Articles 79 to 122. Mains on Parliament as an institution under stress, modelled in Chapter 28.

## 9. Fact register and acceptance

New, about 80 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The bill flow and the committees Matrix.
- **Phase.** 1.
- **Blocked.** None.

## 11. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**12 topics planned, 11 present, 1 absent.**

| topic | home | probe | status |
|---|---|---|---|
| Articles 79 to 122: the frame | `s12-0` | `Article 79` | covered |
| Composition of the two Houses | `s12-1` | `Rajya Sabha` | covered |
| Duration and dissolution | `s12-2` | `dissol` | covered |
| Membership, qualifications and disqualification | `s12-3` | `Article 102` | covered |
| Presiding officers | `s12-4` | `Speaker` | covered |
| Sessions, prorogation and the gap between them | `s12-5` | `prorog\|session` | covered |
| The four majorities | `s12-6` | `special majority\|majority` | covered |
| A bill into an Act, and the money bill | `s12-7` | `money bill\|Money Bill` | covered |
| The budget and Article 112 | `s12-8` | `Consolidated Fund` | ABSENT |
| Committees and what they change | `s12-9` | `committee` | covered |
| Privileges and their limits | `s12-9` | `privilege` | covered |
| Madhya Pradesh members and the state's record | `s12-10` | `Madhya Pradesh` | covered |

## 12. Text plan

Institutional style: the House, the rule, the number, the practice. The largest gap in the book, so the prose has room to teach the machinery.

Teaching stations should run **200 to 380 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 12 | 1 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 13. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s12-1` | Matrix | the two Houses compared: composition, election, tenure, powers | matrix |
| `s12-7` | Flow | a bill into an Act, with the money bill branch and the joint sitting | flow through both Houses, drawn as a corridor between two rooms |
| `s12-8` | Flow | the budget: Consolidated Fund, demands, cut motions, appropriation | flow with the Article numbers on the arrows |
| `s12-9` | Matrix | the committees: members, mandate, and one law each changed | matrix, one row per committee |
| `s12-0` | Scene | the two Houses as rooms: the green and the red, the table between them | parliament, one cutaway of the building with the two chambers labelled |
| `s12-6` | Ladder | the four majorities, each with the situation that needs it | ladder |

## 14. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 2 | 8 |
| Matrix | 2 | 0 |
| Ladder | 1 | 0 |
| Tile | 0 | 1 |
| Scene | 1 | 0 |

**Planned but not present anywhere in the chapter: Matrix, Scene, Ladder.** These are the drawings the chapter is still owed.

**Figures repeating a subject: 1.** Each pair below is about the same thing. A two or three frame scene sequence is legitimate only when the station declares it as a sequence and the frames carry different content; otherwise it is one drawing built twice.

- `union-legislature-fig-6` and `union-legislature-fig-9`, both about "a bill in five stages"

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 13-union-legislature.html | `union-legislature-fig-1` | Flow | 2 | Fig 1 Three parts, one institution . Parliament as the Constitution defines it: the Presid |
| 2 | 13-union-legislature.html | `union-legislature-fig-2` | Flow | 2 | Fig 2 The decision that is reviewable . Kihoto Hollohan, 1992: the Speaker decides defecti |
| 3 | 13-union-legislature.html | `union-legislature-fig-3` | Flow | 1 | Fig 3 Three ways a sitting ends . Adjournment, prorogation and dissolution, separated by w |
| 4 | 13-union-legislature.html | `union-legislature-fig-4` | Flow | 1 | Fig 4 What a dissolution kills . Five situations, three of which survive a dissolution of  |
| 5 | 13-union-legislature.html | `union-legislature-fig-5` | Tile | 1 | Fig 5 Four majorities . The four majorities of parliamentary practice, from the ordinary v |
| 6 | 13-union-legislature.html | `union-legislature-fig-6` | Flow | 4 | Fig 6 A bill, in five stages . The passage of an ordinary bill through the readings, the s |
| 7 | 13-union-legislature.html | `union-legislature-fig-7` | Flow | 1 | Fig 7 The five rules of a money bill . What makes a money bill different: one House, one c |
| 8 | 13-union-legislature.html | `union-legislature-fig-8` | Flow | 3 | Fig 8 Three committees of the purse . The three financial committees, their size, and the  |
| 9 | 13-union-legislature.html | `union-legislature-fig-9` | Flow | 3 | Fig 9 One bill, five stages . The complete passage of a bill in five beats, using a law of |

## 15. Coverage verdict for this chapter

- Topics: 11 of 12 (92%).
- Carriers planned: 6. Carriers present: 1. Planned but absent: Matrix, Scene, Ladder.
- Figures in the chapter: 9, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 16. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.

