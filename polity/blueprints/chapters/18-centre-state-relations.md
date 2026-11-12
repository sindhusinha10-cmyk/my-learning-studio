# Chapter 18 · Centre-State Relations

**Display number.** 18  
**Files.** `19-centre-state-relations.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 20 stations, 13481 words, 17 figures, counted from the implementor tree at `arena/fee670f7-mp at 9ec1943` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` with an id is the station unit.

## 1. The promise

The quarrel written into the text: who may legislate, who may instruct, and who pays.

## 2. What exists today

20 stations, s18-0 to s18-19, 13,481 words, coverage 60%. The most complete chapter in the book and the model for the rest.

## 3. Stations measured, and what happens to each

### `19-centre-state-relations.html` · 20 stations, 13481 words, 17 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s18-0` | The quarrel | 578 | 1 | keep |
| 2 | `s18-1` | Where a law runs | 528 | 0 | keep; no plate promised: the promise was withdrawn at R3, because the station depicts no room and no proceeding |
| 3 | `s18-2` | The lists | 669 | 1 | keep |
| 4 | `s18-3` | Supremacy and repugnancy | 679 | 1 | keep |
| 5 | `s18-4` | Five doors | 799 | 1 | keep |
| 6 | `s18-5` | Four levers | 378 | 0 | keep |
| 7 | `s18-6` | Administration | 899 | 1 | keep |
| 8 | `s18-7` | Money | 1079 | 1 | keep |
| 9 | `s18-8` | The Finance Commission | 991 | 2 | keep |
| 10 | `s18-9` | GST | 1484 | 3 | keep |
| 11 | `s18-10` | West Bengal, 1962 | 535 | 1 | keep |
| 12 | `s18-11` | The record | 950 | 2 | keep |
| 13 | `s18-12` | Why the gap survives | 714 | 1 | keep |
| 14 | `s18-13` | Madhya Pradesh | 572 | 1 | keep |
| 15 | `s18-14` | Current affairs | 518 | 1 | keep |
| 16 | `s18-15` | Lexicon | 263 | 0 | keep |
| 17 | `s18-16` | Recall | 325 | 0 | keep |
| 18 | `s18-17` | Prelims | 634 | 0 | keep |
| 19 | `s18-18` | Mains | 601 | 0 | keep |
| 20 | `s18-19` | Coverage | 285 | 0 | keep |

## 4. What is missing

Little on substance. It is the only chapter carrying all fifteen slots, including its own exam-hall stations, which move to Chapters 27 and 28 under the new design.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s18-20` | new | The five doors, tested | Matrix | each Article that lets the centre reach a state, with one use and one limit |
| `s18-21` | new | The Finance Commission cycles | Ruler | each commission, its chairman, its award, and the share that moved |
| `s18-22` | new | The governor's report, counted | Ledger | Article 356 in fact: how often, which year, and what followed |

## 6. Madhya Pradesh

s18-13 stays; add the state's share in the divisible pool across two awards, which is the examinable MP number.

## 7. Current affairs, two windows

Two windows; GST and the pool share are the dated items.

## 8. Examination feed

Withdraw stations s18-17 and s18-18 into Chapters 27 and 28 and leave pointers, exactly as the new architecture requires.

## 9. Fact register and acceptance

New, about 70 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** Already built; the five doors and the money Flow are the reference implementation.
- **Phase.** 4, polish only.
- **Blocked.** None.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**9 topics planned, 8 present, 1 absent.**

| topic | home | probe | status |
|---|---|---|---|
| Articles 245 to 255: where a law runs | `s18-1` | `Article 246` | covered |
| The three lists and their subjects | `s18-2` | `Union List\|State List\|Concurrent List` | covered |
| Repugnancy and Article 254 | `s18-3` | `254` | covered |
| The five doors: 249, 250, 252, 253, 356 | `s18-4` | `Article 249\|Article 252\|Article 253` | covered |
| Administrative relations and Article 355 to 357 | `s18-6` | `355` | ABSENT |
| The Finance Commission and the divisible pool | `s18-8` | `Finance Commission` | covered |
| GST and the 101st Amendment | `s18-9` | `GST\|101st` | covered |
| The record: commissions and their findings | `s18-11` | `Sarkaria\|Punchhi` | covered |
| Madhya Pradesh's share and its institutions | `s18-13` | `Madhya Pradesh` | covered |

## 13. Text plan

The most complete chapter: keep its register and add nothing that repeats it.

Teaching stations should run **200 to 380 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 10 | 10 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s18-4` | Matrix | the five doors: Article 249, 250, 252, 253, 356, with one use and one limit | matrix |
| `s18-8` | Chart | the divisible pool share across Finance Commissions, one line per award | line chart, no decoration |
| `s18-9` | Flow | GST: the Council, the Act, the sharing | flow |
| `s18-11` | Ledger | the commissions and their findings, counted | ledger |
| `s18-13` | Chart | Madhya Pradesh's share of the pool across two awards | bar chart, two bars per award |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 1 | 11 |
| Matrix | 1 | 0 |
| Ruler | 0 | 4 |
| Ledger | 1 | 0 |
| Tile | 0 | 2 |
| Chart | 2 | 0 |

**Planned but not present anywhere in the chapter: Matrix, Chart, Ledger.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 19-centre-state-relations.html | `centre-state-relations-fig-1` | Flow | 1 | Fig 1 Three ledgers and an undivided judiciary . The three divided powers stacked against  |
| 2 | 19-centre-state-relations.html | `centre-state-relations-fig-2` | Tile | 3 | Fig 2 The three lists, by entries and by taxes . The lists by the number of entries, and t |
| 3 | 19-centre-state-relations.html | `centre-state-relations-fig-3` | Flow | 1 | Fig 3 Repugnancy, and the assent that only half saves a state law . The three outcomes of  |
| 4 | 19-centre-state-relations.html | `centre-state-relations-fig-4` | Flow | 1 | Fig 4 Five doors, four confusions . The five articles through which Parliament legislates  |
| 5 | 19-centre-state-relations.html | `centre-state-relations-fig-5` | Flow | 1 | Fig 5 The direction, and the door behind it . How a direction under Article 256 or 257 bec |
| 6 | 19-centre-state-relations.html | `centre-state-relations-fig-6` | Flow | 1 | Fig 6 The money, in two arrows . Union and state revenue sources, the divisible pool movin |
| 7 | 19-centre-state-relations.html | `centre-state-relations-fig-7` | Ruler | 7 | Fig 7 The vertical share, 32 to 41 per cent . The states’ collective share of the divisibl |
| 8 | 19-centre-state-relations.html | `centre-state-relations-fig-8` | Ruler | 5 | Fig 8 The formula changed, and the pool did not . The six criteria of the 15th Finance Com |
| 9 | 19-centre-state-relations.html | `centre-state-relations-fig-9` | Flow | 3 | Fig 9 The Council as a room: three quarters, a cess, and a recommendation . The 2016 GST b |
| 10 | 19-centre-state-relations.html | `centre-state-relations-fig-10` | Flow | 2 | Fig 10 The GST chain: council, legislature, notification, taxpayer . The four stages from  |
| 11 | 19-centre-state-relations.html | `centre-state-relations-fig-11` | Flow | 3 | Fig 11 Mohit Minerals, 2022: a council that advises . The 2022 bench, the question of whet |
| 12 | 19-centre-state-relations.html | `centre-state-relations-fig-12` | Flow | 2 | Fig 12 West Bengal against the Union, 1962 . The 1962 bench, the question whether Parliame |
| 13 | 19-centre-state-relations.html | `centre-state-relations-fig-13` | Flow | 5 | Fig 13 From maximum autonomy to a percentage . Four commissions from 1969 to 2023, and the |
| 14 | 19-centre-state-relations.html | `centre-state-relations-fig-14` | Ruler | 7 | Fig 14 Five dates, and two of them are thirty years late . The chapter in five dates, from |
| 15 | 19-centre-state-relations.html | `centre-state-relations-fig-15` | Flow | 1 | Fig 15 Five stages, and the gap at the end . The mechanism of the fiscal gap in five stage |
| 16 | 19-centre-state-relations.html | `centre-state-relations-fig-16` | Tile | 2 | Fig 16 Madhya Pradesh: 7.85 to 7.35 . The state’s devolution share under the last two Comm |
| 17 | 19-centre-state-relations.html | `centre-state-relations-fig-17` | Ruler | 6 | Fig 17 The last four years, in five beats . Five dated developments from 2022 to 2026 in t |

## 16. Coverage verdict for this chapter

- Topics: 8 of 9 (89%).
- Carriers planned: 5. Carriers present: 1. Planned but absent: Matrix, Chart, Ledger.
- Figures in the chapter: 17, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.

