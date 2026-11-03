# Chapter 26 · Administration and Governance

**Display number.** 26  
**Files.** `27-administration-governance.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 14 stations, 7619 words, 3 figures, counted from the implementor tree at `fee670f7-mp@0511aed` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` carrying `data-nav` is the station unit.

## 1. The promise

The civil service, the reforms and the machinery of delivery, which is the half of GS-II that is not law.

## 2. What exists today

5 stations with semantic ids, 1,288 words, coverage 10%, the thinnest chapter in the book.

## 3. Stations measured, and what happens to each

### `27-administration-governance.html` · 14 stations, 7619 words, 3 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s26-0` | The frame | 586 | 0 | keep |
| 2 | `s26-1` | The All India Services | 1129 | 1 | keep |
| 3 | `s26-2` | The commissions | 1092 | 1 | keep |
| 4 | `s26-3` | Pleasure and protection | 712 | 0 | keep |
| 5 | `s26-4` | Delivery and e-governance | 1094 | 1 | keep |
| 6 | `s26-5` | Madhya Pradesh | 580 | 0 | keep |
| 7 | `s26-20` | The official language, Part XVII | 351 | 0 | keep |
| 8 | `s26-21` | Sindhi and the 21st Amendment | 242 | 0 | keep |
| 9 | `s26-22` | Bodo, Dogri, Maithili and Santhali | 270 | 0 | keep |
| 10 | `s26-23` | National integration | 280 | 0 | keep |
| 11 | `s26-24` | Pressure groups | 317 | 0 | keep |
| 12 | `s26-25` | The National Commission to Review the Working of the Constitution | 330 | 0 | keep |
| 13 | `s26-26` | Contracts and suits, Articles 299 and 300 | 500 | 0 | keep |
| 14 | `s26-27` | Current affairs | 136 | 0 | keep |

### What each semantic id becomes in `27-administration-governance.html`

| old id | becomes | note |
|---|---|---|
| `frame` | `s26-0` | kept |
| `structure` | `s26-1` | kept, becomes the All India Services Matrix |
| `reforms` | `s26-2` | kept, becomes the commissions Ruler |
| `debates` | `s26-3` | kept, becomes the civil service framework |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

Almost everything. All India Services, the civil service Acts and rules, the reform commissions, e-governance, and the state's administrative record.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s26-0` | extend | The frame | Tile | constitutional, statutory and executive administration on one board |
| `s26-1` | extend | The All India Services | Matrix | Article 312, the three services, the cadres, and the deputation rules |
| `s26-2` | extend | The reform commissions | Ruler | each commission, its year, and the one recommendation that was implemented |
| `s26-3` | extend | The civil service framework | Matrix | the Acts, the conduct rules, the tribunals, and the transfer question |
| `s26-4` | extend | E-governance and delivery | Flow | the citizen at the counter, the digital layer, and the accountability that changes |
| `s26-5` | extend | The state's administration | Ledger | the state's cadres, its district administration and its good governance record |

## 6. Madhya Pradesh

The last station is the MP home; MPPSC Mains asks administration more than law.

## 7. Current affairs, two windows

Two windows; governance news is the source.

## 8. Examination feed

Mains heavy, Prelims light.

## 9. Fact register and acceptance

New, about 70 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The All India Services Matrix.
- **Phase.** 2.
- **Blocked.** One Madhya Pradesh reference book.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**6 topics planned, 6 present, 0 absent.**

| topic | home | probe | status |
|---|---|---|---|
| The All India Services and Article 312 | `s26-1` | `312\|All India Services` | covered |
| The civil service framework and conduct rules | `s26-3` | `conduct\|rules` | covered |
| The reform commissions | `s26-2` | `commission` | covered |
| E-governance and delivery | `s26-4` | `e-governance\|digital` | covered |
| Accountability: tribunals, RTI and the citizen | `s26-3` | `accountab` | covered |
| Madhya Pradesh administration | `s26-5` | `Madhya Pradesh` | covered |

## 13. Text plan

Machinery and accountability. The GS-II half that is not law.

Teaching stations should run **200 to 360 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 8 | 6 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s26-1` | Matrix | Article 312, the three services, the cadres and deputation | matrix |
| `s26-2` | Ruler | the reform commissions and the one recommendation implemented from each | timeline |
| `s26-4` | Flow | the citizen at the counter, the digital layer, the accountability that changes | flow, drawn as a queue that shortens |
| `s26-5` | Scene | the district collector's office: the register, the petition, the officer | police room and collectorate, one frame each |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Flow | 1 | 1 |
| Matrix | 1 | 0 |
| Ruler | 1 | 2 |
| Scene | 1 | 0 |

**Planned but not present anywhere in the chapter: Matrix, Scene.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 27-administration-governance.html | `administration-governance-fig-1` | Ruler | 6 | Fig 1 Article 312 and the three services . The text of Article 312 against what it put in  |
| 2 | 27-administration-governance.html | `administration-governance-fig-2` | Ruler | 10 | Fig 2 The commissions and what became law . Seven rows from 1966 to 2020, each naming the  |
| 3 | 27-administration-governance.html | `administration-governance-fig-3` | Flow | 5 | Fig 3 The counter and the three layers under it . The citizen at a counter, the middle lay |

## 16. Coverage verdict for this chapter

- Topics: 6 of 6 (100%).
- Carriers planned: 4. Carriers present: 2. Planned but absent: Matrix, Scene.
- Figures in the chapter: 3, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.

