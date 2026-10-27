# Chapter 21 · Union Territories, Scheduled and Tribal Areas

**Display number.** 21  
**Files.** `22-uts-scheduled-tribal-areas.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 5 stations, 1525 words, 2 figures. Counted from the served HTML by `polity/blueprints/build_chapter_blueprints.py`; `h2` with an id is the station unit.

## 1. The promise

Territory the Union administers itself, and the areas where the Constitution allows a different law.

## 2. What exists today

5 stations with semantic ids, 1,525 words, coverage 18%, the weakest single file in the book.

## 3. Stations measured, and what happens to each

### `22-uts-scheduled-tribal-areas.html` · 5 stations, 1525 words, 2 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `uts` | (no data-nav) | 340 | 1 | rebuild: semantic id, no sequence |
| 2 | `delhi` | (no data-nav) | 300 | 0 | rebuild: semantic id, no sequence |
| 3 | `schedules` | (no data-nav) | 350 | 1 | rebuild: semantic id, no sequence |
| 4 | `tables` | (no data-nav) | 383 | 0 | rebuild: semantic id, no sequence |
| 5 | `quiz` | (no data-nav) | 152 | 0 | rebuild: semantic id, no sequence |

### What each semantic id becomes in `22-uts-scheduled-tribal-areas.html`

| old id | becomes | note |
|---|---|---|
| `uts` | `s21-0 and s21-1` | split: the map and the UT matrix |
| `delhi` | `s21-1` | kept as a row of the matrix, with its own detail |
| `schedules` | `s21-2 and s21-3` | split into the Fifth and the Sixth |
| `tables` | `s21-2` | moved inside the Fifth Schedule grid |
| `quiz` | retired | items move to Chapter 27 |

## 4. What is missing

The Fifth and Sixth Schedules are described in two paragraphs. The 2019 reorganisation changed the map and is not here.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s21-0` | new | The map | Tile | the territories, the two schedules and the special provisions on one board |
| `s21-1` | new | The UT matrix | Matrix | each territory, its legislature or none, its High Court, and the Article that runs it |
| `s21-2` | new | The Fifth Schedule | Matrix | the scheduled areas, the Governor's report, the Tribes Advisory Council, and Paragraph 5 powers |
| `s21-3` | new | The Sixth Schedule | Matrix | the autonomous districts, their councils, and the states that carry them |
| `s21-4` | new | PESA 1996 | Flow | what the Act extends to scheduled areas and where its rules still wait |

## 6. Madhya Pradesh

The state's scheduled areas and the Fifth Schedule administration; the tribal districts are the examinable core for MPPSC.

## 7. Current affairs, two windows

One window; the 2019 reorganisation items are constitutional facts, so date them.

## 8. Examination feed

Prelims on the two schedules; MPPSC Mains on tribal administration.

## 9. Fact register and acceptance

New, about 55 probes.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The two schedules as two grids.
- **Phase.** 2.
- **Blocked.** Bare text of the Fifth and Sixth Schedules.

## 11. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.

