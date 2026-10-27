# Chapter 18 · Centre-State Relations

**Display number.** 18  
**Files.** `19-centre-state-relations.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 20 stations, 13481 words, 17 figures. Counted from the served HTML by `polity/blueprints/build_chapter_blueprints.py`; `h2` with an id is the station unit.

## 1. The promise

The quarrel written into the text: who may legislate, who may instruct, and who pays.

## 2. What exists today

20 stations, s18-0 to s18-19, 13,481 words, coverage 60%. The most complete chapter in the book and the model for the rest.

## 3. Stations measured, and what happens to each

### `19-centre-state-relations.html` · 20 stations, 13481 words, 17 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s18-0` | The quarrel | 578 | 1 | keep |
| 2 | `s18-1` | Where a law runs | 528 | 0 | keep |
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

## 11. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.

