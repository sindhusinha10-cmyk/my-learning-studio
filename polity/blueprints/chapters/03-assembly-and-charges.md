# Chapter 03 · The Assembly, the Six Charges and the Legacy

**Display number.** 03  
**Files.** `03a-the-assembly.html`, `03b-the-charges.html`, `03c-the-legacy.html`  
**Branch.** built on `arena/fee670f7-mp`; specification on `arena/861081c9-mp`

**Measured today.** 27 stations, 12506 words, 15 figures. Counted from the served HTML by `polity/blueprints/build_chapter_blueprints.py`; `h2` with an id is the station unit.

## 1. The promise

Judge the Assembly on evidence: who was in the room, the six charges tried one by one, and what the document became.

## 2. What exists today

27 stations across three files: 03a 9, 03b 11, 03c 7. Governed by the same Chapter 02 package.

## 3. Stations measured, and what happens to each

### `03a-the-assembly.html` · 9 stations, 3721 words, 8 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s3a-0` | The map | 412 | 1 | keep |
| 2 | `s3a-1` | The mandate and the arithmetic | 498 | 1 | keep |
| 3 | `s3a-2` | Who voted, and how a member was chosen | 447 | 1 | keep |
| 4 | `s3a-3` | Who sat in the room | 427 | 1 | keep |
| 5 | `s3a-4` | The committees | 383 | 1 | keep |
| 6 | `s3a-5` | Eleven sessions, 165 days | 439 | 1 | keep |
| 7 | `s3a-6` | How a clause was made | 400 | 1 | keep |
| 8 | `s3a-7` | Who was not in the room | 439 | 1 | keep |
| 9 | `s3a-8` | The card | 276 | 0 | keep |

### `03b-the-charges.html` · 11 stations, 5601 words, 6 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s3b-0` | The six charges | 343 | 1 | keep |
| 2 | `s3b-1` | Charge 1: not elected | 471 | 0 | keep |
| 3 | `s3b-2` | Charge 2: one party | 736 | 1 | keep |
| 4 | `s3b-3` | Charge 3: a lawyers' document | 367 | 0 | keep |
| 5 | `s3b-4` | Charge 4: fast and borrowed | 316 | 0 | keep |
| 6 | `s3b-5` | Charge 5: the League absent | 327 | 0 | keep |
| 7 | `s3b-6` | Charge 6: no social revolution | 400 | 0 | keep |
| 8 | `s3b-7` | The defeated amendments | 1003 | 3 | keep |
| 9 | `s3b-8` | The social revolution, tested | 789 | 1 | keep |
| 10 | `s3b-9` | What the Assembly got wrong | 251 | 0 | keep |
| 11 | `s3b-10` | The verdict | 598 | 0 | keep |

### `03c-the-legacy.html` · 7 stations, 3184 words, 1 figures

| # | id | heading | words | figures | action |
|---:|---|---|---:|---:|---|
| 1 | `s3c-0` | What it became | 536 | 1 | keep |
| 2 | `s3c-1` | Mains model answer | 432 | 0 | keep |
| 3 | `s3c-2` | Exam items and traps | 405 | 0 | keep |
| 4 | `s3c-3` | Madhya Pradesh | 493 | 0 | keep |
| 5 | `s3c-4` | Current affairs | 719 | 0 | keep |
| 6 | `s3c-5` | The memory hall | 180 | 0 | keep |
| 7 | `s3c-6` | The ledger | 419 | 0 | keep |

## 4. What is missing

Salient features has no station of its own, which is why the source scores only 34% here. The borrowed-features set exists as a specification and not yet as a station.

## 5. Stations to add or extend

| id | operation | station | panel type | what it must carry |
|---|---|---|---|---|
| `s3a-9` | new | Salient features on one page | Matrix | feature, textual home, one line of proof, one line of criticism, absorbing the salient-features source |
| `s3b-4` | extend | The borrowed features, eleven sources | Matrix | eleven sources, eleven passport tiles, the due process Flow and a verdict Ledger: borrowed in machinery, original in principle |
| `s3a-8` | extend | Who was not in the room | Ledger | the League, the princes, the excluded classes, with the numbers that were absent and why |

## 6. Madhya Pradesh

No Madhya Pradesh field exists yet. Either build one on the Central Provinces and Berar members after verification, or record a written exemption here with the reason. Do not invent names.

## 7. Current affairs, two windows

The Assembly's verdict language is quoted in current politics; two windows of dated quotation, each tied to a charge.

## 8. Examination feed

The six charges are the core of the recurring Mains question on the Assembly. Chapter 28 builds its models on this chapter's verdict wording verbatim.

## 9. Fact register and acceptance

Shared with Chapter 02, 196 probes, same acceptance.

## 10. Gold checkpoint, phase, blocked

- **Gold checkpoint.** s3b-2 evidence Matrix and the salient-features page.
- **Phase.** 0 with Chapter 02.
- **Blocked.** Austin, and the borrowed-features specification for the eleven sources.

## 11. Standing rules restated for this chapter

Zero em and en dashes. Canonical sources only on a served page; no compilation named. Sentences at most 45 words. Every term glossed in brackets at first use. No fact deleted for brevity; a station rewrite passes `station_delta.py` with zero numbers missing. One station per commit, message starting with the chapter number and name. The only permitted claim is ready for audit. Station ids are never renumbered; new ids extend the existing prefix.

