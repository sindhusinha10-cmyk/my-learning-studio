# Verification of the implementor's round on four pages, `814ec12`

**Verified.** 29 October 2026.
**Commit.** `arena/fee670f7-mp` at **`814ec12`**, "four pages, nineteen corrections and one new station". The previous read was `e0a2635`.
**Result.** **19 of 19 fixes landed and all 19 are correct.** Nothing regressed, no station was lost, and two of the four chapters are better than the fix list asked for. **One new defect was introduced by the numbering work, and it is the only reason this round is not closed.**

---

## 1. The nineteen

| # | Station | Was | Now | Verdict |
|---:|---|---|---|---|
| 1 | `s7b-1` | "three of the judges resting on manifest arbitrariness" | "void by a majority of three to two", with **Nariman J. with Lalit J.** on arbitrariness and the Shariat Act, **Kurian Joseph J.** on the Quranic sanction, **Khehar C.J.I. with Nazeer J.** dissenting on Article 25 with six months for Parliament, and the sentence "the arbitrariness ground carries two judges and not three" | correct, and better than asked |
| 2 | `s7a-4` | Article 32(3) "used ... in the Code of Civil Procedure and later in the Acts constituting the tribunals"; "a district court can issue some writs today" | heading now "the door that was never opened"; the clause called an **unused power**; section 9 CPC named and dismissed as general civil jurisdiction; **Ujjam Bai 1962** quoted for the proposition; **L. Chandra Kumar 1997** given as the reason the tribunals do not get it | correct |
| 3 | `s7a-9` | assumed such a law exists | now "whether Parliament could in fact use Article 32(3), which it has never used" | correct |
| 4 | `s7b-12` | untouched, as instructed | untouched | correct |
| 5 | `12.8` | three cut motions stated in full | one clause pointing to 12.9; heading now "The budget, and the word that is not in the Constitution" | correct |
| 6 | `12.9` | second full statement | sole statement; "policy cut" and "token cut" now occur **once each in the whole file** | correct |
| 7 | chapter 13 ids | `s12-16` between `s12-8` and `s12-13` | **`s12-0` to `s12-15` in reading order** | correct |
| 8 | `s4-7`, Fig 8 | "authoritative only from 1987", "translated in 1987", 1993 absent | **three dates**: the Amendment of 1987, Article 394A in force **9 December 1987**, the President's text published **1988**; 1993 gone | correct, and the "three dates and not one" sentence is the improvement |
| 9 | `s4-6` | Ambedkar's second reason only | **both** reasons, the mechanism argument first and "purely superfluous" second | correct |
| 10 | `s4-2` | "Two words were moved and lost" | "**Three** words", "secular, federal, socialist", all three refused on **15 November 1948** | correct |
| 11 | `s4-5` table | "Neither" | "No power, and no free-standing prohibition; but the values it states are the values the basic structure doctrine uses to limit Article 368" | correct |
| 12 | `s4-6` | "challenged for forty four years" | **forty four from the amendment to the filing in 2020, forty eight to the judgment** | correct |
| 13 | `s11-12` | Dhankhar as sitting Vice President | **C. P. Radhakrishnan, elected 9 September 2025, sworn in 12 September 2025, after Dhankhar's resignation of 21 July 2025** | correct |
| 14 | `s11-8` | "no fourteen days notice"; "simple majority of its total membership" | fourteen days restored; "a majority of all the then members"; the contrast now on **four points and not five**, and the sentence says so | correct |
| 15 | `s11-0` | CAG put in office "by a statute and not the President" | **appointed by the President by warrant under Article 148(1)**, with the 1971 Act governing tenure and duties and not appointment | correct |
| 16 | `s11-0`, Fig 1, card | "five offices and thirteen articles" | number gone; the map is "the articles behind them" | correct |
| 17 | `s11-0`, card | Council "under Articles 72 to 78" | **74 and 75, with 78** for the Prime Minister's duties, and "**Article 72 is not the Council's**" stated in the same paragraph | correct |
| 18 | `s11-2` | 2,824 votes against a value of 10,86,431 | **2,824 votes carrying 6,76,803 of the college's 10,86,431** | correct |
| 19 | new station | none | **`s11-13`, the election of September 2025**: 452 of 752 valid votes against 300, the both-Houses college as the Article 66 contrast with Article 54, the resignation as the vacancy | correct, and the station count is 15 as predicted |

The pack corrections were made in the same round, which is what the fix list required: `part-07` lines 449 and 273, `part-05` Q6 and Q10, `part-10` lines 340, 347 and 558.

## 2. The defect this round introduced

### F-01 · HIGH · the numbering was fixed in the metadata and not in the label, so every page now prints two numbers for one station

The station headings carry a `data-num` attribute, and the navigation panel and the anchors now read **the true chapter number**: chapter 13's stations are `data-num="13.0"` to `"13.15"`. The **visible heading text of the same stations still reads 12.0 to 12.15.** A reader on chapter 13 sees a page whose table of contents says 13.4 and whose body says "12.4".

This is book wide and it is not a chapter 13 problem. Measuring every heading that carries both a `data-num` and a visible number:

| File | `data-num` chapter | Visible label chapter | Stations |
|---|---:|---:|---:|
| `01a-trading-company` | 1 | 1 | 2 |
| `01b-company-rule` | 1 | **2** | 11 |
| `01c-crown-and-transfer` | 1 | **3** | 29 |
| `02-making-of-constitution` | 2 | 2 | 19 |
| `05-preamble` | 5 | **4** | 12 |
| `06-citizenship` | 6 | **5** | 13 |
| `07-union-and-territories` | 7 | **6** | 10 |
| `09-dpsp` | 9 | **8** | 11 |
| `10-amendment-basic-structure` | 10 | **9** | 11 |
| `11-system-of-government` | 11 | **10** | 11 |
| `12-union-executive` | 12 | **11** | 15 |
| `13-union-legislature` | 13 | **12** | 16 |
| `14-state-executive` | 14 | **13** | 11 |
| `15-state-legislature` | 15 | **14** | 13 |
| `16-supreme-court` | 16 | **15** | 16 |
| `17-high-courts` | 17 | **16** | 17 |
| `18-emergency` | 18 | **17** | 14 |
| `19-centre-state-relations` | 19 | **18** | 20 |
| `20-inter-state-relations` | 20 | **19** | 6 |
| `21-local-government` | 21 | **20** | 10 |
| `22-uts-scheduled-tribal-areas` | 22 | **21** | 9 |
| `23-constitutional-bodies` | 23 | **22** | 8 |
| `24-non-constitutional-bodies` | 24 | **23** | 17 |

**Twenty two pages, 280 station labels.** Every page from 05 onwards is exactly one behind, which is the ghost of the chapter 04 mains answer page that the schedule no longer counts. The three 01 pages are the opposite case: `data-num` was set to 1 for all three, while `01b` and `01c` are chapters 2 and 3 by their own content.

**Why this is worse than the state before.** Previously the labels were internally consistent and merely out of step with a chapter count nobody printed. Now the same station is numbered twice on the same screen, and **33 in-text cross references** use the visible numbering: 19 in `19-centre-state-relations`, 4 each in `21-local-government` and `24-non-constitutional-bodies`, 3 each in `13`, `16` and `17`, and one each in `01c`, `12`, `14` and `18`. Renumbering the labels without those references breaks every one of them.

**A second, smaller half of the same defect.** The **running heads and the "hindi mein" line, and the chapter titles printed in the page, were not renumbered either, so `13-union-legislature.html` still says "Ch. 12" in its own title block. The fix is one pass over one set of numbers, and it must be done as one pass.

## 3. What the implementor is asked to do

1. **One numbering pass, in one commit, across all 29 pages.** For each page, take the chapter number from its filename, which is the number the book uses elsewhere: `07` is chapter 7, `13` is chapter 13, and `01a`, `01b`, `01c` are 1, 2 and 3 by their own content. Then set, to that number:
   - the `data-num` of every station;
   - the visible number in the station heading;
   - the number in the table of contents panel at the top;
   - the number in the title block and running head;
   - every in-text cross reference of the form "at 12.9", of which there are 33.
2. **Then run this check and paste the output**, which is the whole test:

```
for each page: every heading's data-num chapter == the number in its visible text
                == the page's own chapter number == the TOC number for that anchor
```

Zero mismatches required. The count of headings carrying a `data-num` is **368** today, of which **301** also carry a visible number and **67** carry none, and **280** of the 301 disagree with their own page. The count of cross references is **33**. Report all four numbers.
3. **Do not renumber the anchors.** `s12-*`, `s11-*`, `s4-*`, `s5-*`, `s8-*` are internal ids, a chapter 05 station may keep `s4-7` forever, and changing them breaks every link and every block that names a station. **Only the printed numbers change.**
4. **Nothing else in this round.** The nineteen fixes are accepted as they stand and must not be touched again.

## 4. Where this leaves the record

**Their record over nine rounds: 49 of 52 fixes landed and verified**, and the three that have not are all in the chapter 09 and chapter 06 round, which is not yet due.

**And no sweep has still ever been attempted.** The numbering defect is the clearest case for one, because it cannot be fixed station by station without producing exactly the split this round produced. It is one rule, applied once, over 29 files, with a mechanical test, and the test is the deliverable.
