# Chapter 02 · Making of the Constitution, 1946 to 1950

**Display number.** 02  
**Files.** `02-making-of-constitution.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 19 stations, 7519 words, 10 figures. Counted from the served HTML by `polity/blueprints/build_chapter_blueprints.py`; `h2` with an id is the station unit.

## 1. The promise

Enter the room and check the record: demand, design, election, objectives, committees, readings, enactment.

## 2. What exists today

19 stations, s2-0 to s2-18. Round 01 audit complete, master implementor prompt delivered, rebuild running. Four defects stay live until Tranche 0 closes: P-02 to P-05.

## 3. Stations measured, and what happens to each

### `02-making-of-constitution.html` · 19 stations, 7519 words, 10 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s2-0` | Three dates and one question | 551 | 1 | keep |
| 2 | `s2-1` | The demand, 1934 to 1946 | 337 | 0 | keep |
| 3 | `s2-2` | The design: 389 seats | 572 | 2 | keep |
| 4 | `s2-3` | The election of 1946 | 265 | 0 | keep |
| 5 | `s2-4` | The first sitting | 249 | 0 | keep |
| 6 | `s2-5` | The Objectives Resolution | 494 | 1 | keep |
| 7 | `s2-6` | 1947: the room changes | 1031 | 2 | keep |
| 8 | `s2-7` | The committees | 522 | 1 | keep |
| 9 | `s2-8` | The draft and the country's reply | 450 | 1 | keep |
| 10 | `s2-9` | Three readings | 421 | 1 | keep |
| 11 | `s2-10` | The other Parliament | 282 | 0 | keep |
| 12 | `s2-11` | The signature and the commencement | 350 | 1 | keep |
| 13 | `s2-12` | What the Assembly thought a constitution was | 314 | 0 | keep |
| 14 | `s2-13` | The Hindi text | 171 | 0 | keep |
| 15 | `s2-14` | Who did what | 289 | 0 | keep |
| 16 | `s2-15` | The exam lens | 252 | 0 | keep |
| 17 | `s2-16` | Madhya Pradesh | 367 | 0 | keep |
| 18 | `s2-17` | Current affairs | 249 | 0 | keep |
| 19 | `s2-18` | The card | 353 | 0 | keep |

## 4. What is missing

Tranche 0 is still ahead of the panel work, and the accuracy fixes are what the chapter needs first. The committees station now carries the source count honestly; the room station carries corrected officer dates.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s2-4` | extend | The first sitting and the temporary chair | Tile | 9 December 1946, 207 members present, the oldest member in the chair, and the League's absence as a fact rather than a footnote |
| `s2-1` | extend | The demand, 1895 to 1946 | Ruler | each constitutional demand in its year, from the Swaraj Bill to the Cabinet Mission, with the instrument it produced |
| `s2-2` | extend | The design of the Assembly | Matrix | elected, nominated and co-opted seats by province and community, with the arithmetic that made 299 |
| `s2-12` | extend | The three readings as a Flow | Flow | first reading, general discussion, clause by clause, third reading, with the days each took |

## 6. Madhya Pradesh

The Sinha station stays as the Madhya Pradesh home. Add the Central Provinces and Berar members and their committee seats after verification, never before.

## 7. Current affairs, two windows

Two windows: the Constitution's day, and the reading of the Assembly in current politics. Keep each item to the Article it touches.

## 8. Examination feed

Forms-of-question station becomes pointers into Chapters 27 and 28. The one model answer moves to Chapter 28.

## 9. Fact register and acceptance

Shared with Chapter 03, 196 probes. Acceptance: Absent 0, Thin at 19 or fewer, Worked 187 or more.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** The committees Matrix at s2-7 and the room at s2-4, both already delivered.
- **Phase.** 0. Round 02 audit on the next return.
- **Blocked.** Constituent Assembly Debates for the paragraph-level locators; Granville Austin.

## 11. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.

