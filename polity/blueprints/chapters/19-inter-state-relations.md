# Chapter 19 · Inter-State Relations

**Display number.** 19  
**Files.** `20-inter-state-relations.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 5 stations, 1375 words, 2 figures, counted from the implementor tree at `arena/fee670f7-mp at 9ec1943` by `polity/blueprints/build_chapter_blueprints.py`; an `h2` with an id is the station unit.

## 1. The promise

What states owe each other: water, boundaries, coordination and the councils that exist for it.

## 2. What exists today

5 stations with semantic ids only, 1,375 words, coverage 46% against a small source. No station sequence, no data-num.

## 3. Stations measured, and what happens to each

### `20-inter-state-relations.html` · 5 stations, 1375 words, 2 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `water` | (no data-nav) | 330 | 1 | rebuild: semantic id, no sequence |
| 2 | `jurisdiction` | (no data-nav) | 208 | 0 | rebuild: semantic id, no sequence |
| 3 | `coordination` | (no data-nav) | 245 | 1 | rebuild: semantic id, no sequence |
| 4 | `river` | (no data-nav) | 386 | 0 | rebuild: semantic id, no sequence |
| 5 | `quiz` | (no data-nav) | 206 | 0 | rebuild: semantic id, no sequence |

### What each semantic id becomes in `20-inter-state-relations.html`

| old id | becomes | note |
|---|---|---|
| `water` | `s19-1` | content kept, becomes the water disputes Ladder |
| `jurisdiction` | `s19-4` | content kept, becomes the full faith and credit Flow |
| `coordination` | `s19-2 and s19-3` | split: the council to s19-2, the zonal councils to s19-3 |
| `river` | `s19-1` | merged into the water ladder, not deleted |
| `quiz` | retired | items move to Chapter 27 with their official source |

## 4. What is missing

The chapter has no sequence at all. Its ids are words, not numbers, so there is nothing to extend. This is a rebuild, not a conversion.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s19-0` | new | The map | Tile | five relations on one board, each with the Article that carries it |
| `s19-1` | new | Water disputes | Ladder | the Article 262 route, the tribunals, and each major dispute with its year |
| `s19-2` | new | The Inter-State Council | Tile | the Article 263 body, its meetings counted, and the commission that recommended it |
| `s19-3` | new | Coordination and the zonal councils | Matrix | each body, its creation, its members and what it has actually done |
| `s19-4` | new | Full faith and credit | Flow | Articles 261 and 262 and what a state must accept from another |
| `s19-5` | new | Madhya Pradesh and its neighbours | Ledger | the state's water sharing and boundary matters, named and dated, or a written exemption |

## 6. Madhya Pradesh

The state's water disputes and its zonal council are the home; the Narmada line links back to Chapter 06.

## 7. Current affairs, two windows

One window is enough; inter-state disputes are slow news.

## 8. Examination feed

Prelims on Articles 261 to 263; MPPSC Mains on water disputes.

## 9. Fact register and acceptance

New, about 40 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The map and the water ladder.
- **Phase.** 2.
- **Blocked.** None.

## 12. Topic coverage plan, and what the page actually carries

Probe run against the served text of this chapter on the tree named at the top. A topic counts as covered only when the page prints the words a reader would need.

**6 topics planned, 4 present, 2 absent.**

| topic | home | probe | status |
|---|---|---|---|
| Article 262 and water disputes | `s19-1` | `262` | covered |
| The inter-state tribunals in fact | `s19-1` | `tribunal` | covered |
| The Inter-State Council, Article 263 | `s19-2` | `263` | covered |
| Zonal councils and coordination | `s19-3` | `zonal` | covered |
| Full faith and credit, Article 261 | `s19-4` | `261` | ABSENT |
| Madhya Pradesh and its neighbours | `s19-5` | `Madhya Pradesh` | ABSENT |

## 13. Text plan

Short, article-led stations. This chapter's prose quota is the smallest in Part D.

Teaching stations should run **200 to 340 words** of prose. Measured today against that band:

| stations in band | over | under |
|---:|---:|---:|
| 5 | 0 | 0 |

Over means the station is carrying more prose than the band allows and should be split or turned into a carrier. Under means the station is a stub or a pointer. The band is a guide for teaching stations, not for apparatus stations such as a ledger or a card.

## 14. Representation plan

Twelve carriers are allowed: Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile, Sheet, Chart, Map, Scene. Every row below names the station, the carrier, the content it must hold and the medium it is drawn in. A row that says Scene names the room, so no scene is ever a stock photograph and no image is offered as evidence.

| station | carrier | what it must carry | medium |
|---|---|---|---|
| `s19-0` | Tile | five relations on one board, each with its Article | tiles |
| `s19-1` | Ladder | each water dispute with its tribunal and award year | ladder |
| `s19-2` | Ledger | the Inter-State Council meetings counted | ledger |
| `s19-3` | Map | the zonal councils on the map, with their members | map |

## 15. Coverage check on the carriers

The classifier is coarse and its limits are stated: it reads arrows, embedded images, year counts, rectangles and text runs. A carrier reported as absent means this rule could not see it, so confirm by eye before commissioning it. A Map drawn as paths, for example, will usually be counted as a Section Cut.

Every `<figure>` in the chapter, classified from the drawing itself by `build_chapter_blueprints.py` (instrument: arrows, years, rectangle and text counts). The rule is coarse on purpose and printed in the script.

| carrier | planned | measured |
|---|---:|---:|
| Ladder | 1 | 0 |
| Ruler | 0 | 2 |
| Ledger | 1 | 0 |
| Tile | 1 | 0 |
| Map | 1 | 0 |

**Planned but not present anywhere in the chapter: Tile, Ladder, Ledger, Map.** These are the drawings the chapter is still owed.

| # | file | figure | class | years in it | caption |
|---:|---|---|---|---:|---|
| 1 | 20-inter-state-relations.html | `inter-state-relations-fig-20-1` | Ruler | 7 | Fig 20.1 Figure 20.1. The machinery of adjudication created by the Inter-State River Water |
| 2 | 20-inter-state-relations.html | `inter-state-relations-fig-20-2` | Ruler | 4 | Fig 20.2 Figure 20.2. The consultative and adjudicatory bodies of the federation. No such  |

## 16. Coverage verdict for this chapter

- Topics: 4 of 6 (67%).
- Carriers planned: 4. Carriers present: 0. Planned but absent: Tile, Ladder, Ledger, Map.
- Figures in the chapter: 2, of which 0 are scenes.
- **Verdict: gaps remain.** The absences above are the work list, in the order they appear.

## 17. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.

