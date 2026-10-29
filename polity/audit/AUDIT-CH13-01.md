# Audit of chapter 13, Parliament, against its blocks

**Audited.** 29 October 2026.
**Page audited.** `arena/fee670f7-mp` at **`e0a2635`**, `polity/book/13-union-legislature.html`: 16 stations, 6,106 words, 12 figures.
**Research audited against.** `polity/research/PACK-01/parts/part-12.md`, and the station map's chapter 12 rows.
**Verdict.** **close, and it fails on repetition rather than on facts.** I checked about thirty five facts and **every one held**, including four counts most books get wrong. What fails is that the chapter teaches the same subject twice in two places, and its station ids are in an order no tool can follow.

---

## 1. What held

| Fact | Where |
|---|---|
| Article 79: Parliament is the President and the two Houses, and the President is part of it though a member of neither | 12.0 |
| Rajya Sabha: **250** maximum, **238** elected, 12 nominated, present **245** as 225 plus 8 plus 12, the Fourth Schedule, **UP 31** and **Tripura 1** | 12.1 |
| Union territory seats only for **Delhi, Puducherry and Jammu and Kashmir** | 12.1 |
| Lok Sabha: **550** maximum as 530 plus 20, present **543** as 524 plus 19 | 12.1 |
| **61st Amendment 1988**, the vote at eighteen; the **1965** Union Territories (Direct Election) Act; the **104th Amendment** ending the nominated Anglo-Indian seats on **25 January 2020** | 12.1 |
| The Rajya Sabha never dissolves, one third retiring every second year; the term of **six years** fixed by the Representation of the People Act 1951 and not by the Constitution | 12.2 |
| The emergency extension, one year at a time, not beyond six months after the Proclamation ceases; **the 1976 extension of the fifth Lok Sabha, the only use** | 12.2 |
| Age **30** and **25**; Article 102's five grounds; the **52nd Amendment 1985**; **Kihoto Hollohan 1992** on limited review; the **91st Amendment 2003** ending the one-third split exception | 12.3 |
| The Speaker's casting vote as his only vote; removal by a majority of all the then members after **fourteen days**; the Speaker continuing after dissolution | 12.4 |
| The Chairman of the Rajya Sabha is the Vice-President **ex officio** and not a member; removal under **Article 67(b)** | 12.4 |
| Six months as the maximum gap between sessions | 12.5 |
| Joint sittings used three times: **Dowry Prohibition 1960**, **Banking Service Commission (Repeal) 1977**, **Prevention of Terrorism 2002**, and the Speaker presiding rather than the Chairman | 12.7 |
| The four majorities, with the three forms of special majority and the article for each, and the observation that **absolute majority is not required on its own anywhere** | 12.6 |
| The three cut motions with Re 1, a stated amount and 100 rupees, and the rule that none may increase a demand | 12.8 and 12.9 |
| Article 266 for the Consolidated Fund and the Public Account, **Article 267** for the Contingency Fund as an imprest, and **Article 265** as the one sentence over all of it | 12.9 |
| The financial committees: **PAC 22 as 15 plus 7**, chairman from the opposition since **1967**, **Estimates 30** from the House of the People alone, **Public Undertakings 22**, and **24** departmentally related standing committees | 12.10 |
| The devices and their rules: **Rule 32**, **Rule 56 with 50 members**, **Rule 184**, **Rule 197**, **Rule 198**, the half an hour discussion under **Rule 55** and the short duration discussion under **Rule 193**, neither producing a vote | 12.11 |
| Article 105 and the asymmetry of privilege, and the refusal of British parliamentary sovereignty | 12.12 |
| Madhya Pradesh: **29** in the Lok Sabha and **11** in the Rajya Sabha, elected by 230 members of the Assembly | 12.13 |
| The 18th Lok Sabha: **BJP 240, Congress 99**; Birla elected on **26 June 2024** against Kodikunnil Suresh by voice vote, **the fourth contested election for the office and the first since 1976**; Rahul Gandhi Leader of the Opposition from 9 June under the **1977** Act | 12.14 |
| The Waqf Bill: introduced **8 August 2024**, referred on **9 August** to a Joint Committee of **21 plus 10** under Jagdambika Pal, report on **31 January 2025**, laid **13 February 2025**, passed by the Lok Sabha **288 to 232 on 3 April 2025** | 12.14 |

The contested Speaker election was the claim I expected to break, because three Indian outlets printed three different counts on the day. The page is right: **1952, 1967, 1976, 2024**, and it names 1976 as the previous one. That is the most precise current-affairs sentence I have read in this book.

## 2. The findings

### F-01 · HIGH · the same subject is taught twice, and both times in full

**The cut motions.** 12.8, "The budget, and the committees of the purse":

> "Three cut motions are examined. A policy cut seeks to reduce the demand to one rupee and expresses disapproval of the policy. An economy cut seeks a reduction by a specified amount ... A token cut seeks a reduction of one hundred rupees to air a grievance."

12.9, "From grant to appropriation":

> "A policy cut moves to reduce a demand to Re 1 and expresses disapproval of the policy behind it. An economy cut reduces the demand by a stated amount. A token cut reduces it by 100 rupees to ventilate a grievance."

Two full statements of the same three items, 800 words apart, in the same chapter, with nothing added the second time. The standing rule is no repetition.

**The committees of the purse.** 12.8 is titled "The budget, and **the committees of the purse**" and carries a figure of "three financial committees". 12.10 is titled "**The committees of the purse**, and the twenty four that sit all year" and describes the same three committees. So the chapter has two stations whose titles share the phrase and whose subjects overlap, and one of them, 12.10, is the only place the sizes are given.

**And the station ids say this was a late join.** The file runs `s12-0` to `s12-8`, then **`s12-16`**, then `s12-13`, `s12-15`, then `s12-9`, `s12-10`, `s12-11`, `s12-12`. The money corridor was inserted as a sixteenth station and displayed as 12.9, and the committees were split in two to make room for it. The duplication is the seam of that insertion.

### F-02 · MEDIUM · the station ids do not ascend, and this is now the third page with it

Sixteen stations, ids out of order in the file: `s12-16` sits between `s12-8` and `s12-13`, and the last four in reading order are `s12-9` to `s12-12` while displaying 12.12 to 12.15. Any tool that joins a station by its position, and every diff that assumes order, mis-joins this page. Chapter 16 has the same defect in a milder form (`s16-15` and `s16-16` before `s16-13` and `s16-14`), and chapters 22 and 23 use word ids instead of station ids.

**One convention, ids ascending in reading order, display numbers computed from position rather than typed.** That single change removes this class from four pages.

### F-03 · LOW · 12.10's arithmetic line is right and its title overstates

"Three financial committees and 24 departmentally related standing committees do the work the House cannot do on the floor." The three plus 24 is correct. The claim that they do what the House cannot is an argument, and 12.9 has just shown the House guillotining demands it has not read, which is the better way to make it. Not a defect, recorded because the two stations are the ones to merge.

## 3. What the implementor is being asked to do

1. **Merge the duplication.** Keep the cut motions once, in the money corridor where the corridor needs them, and cut them from 12.8; keep the committees once, in 12.10 with their sizes, and let 12.8 point to it in one clause. The chapter loses about 300 words and gains a spine.
2. **Renumber the station ids to ascend in reading order** on this page, on chapter 16, and on chapters 22 and 23, with display numbers computed from position. Print the id list before and after.
3. **Nothing else.** Every fact I checked on this page is correct, and that is worth saying in the report.

## 4. Where this leaves the record

**Sixteen pages audited.** Three of them, 08, 13 and most of 06, are accurate enough that their defects are structural rather than factual. The failure record now reads: numbers with no block (16, 02), tense (11), substituted lists (10, 03, 01a), a drawing drawn wrong (01b), an inverted key (01c), numbering (the whole book), a number sourced by accident (02, 03), the wrong station title over the right blocks (01a), the proudest claim on the weakest evidence (03), **the pack wrong and the page faithful (08)**, and now **a chapter that repeats itself where a station was inserted (13)**.

The pattern in that list is worth one sentence for the implementor: **nine of the twelve are join defects.** A block joined to the wrong station, a plate joined to the wrong sentence, a number joined to the wrong source, a page joined to the wrong chapter number, a station joined to the same subject twice. The book's facts are largely right, and its joins are where it breaks.
