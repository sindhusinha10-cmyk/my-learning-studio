# Plate 1, the build brief: `s2-2`, "389 seats planned, 296 filled, 207 in the room"

**For.** the implementor on `arena/fee670f7-mp`, reading at **`027516f`**. Build this only after `PROMPT-07-FIXLIST-THIRD.md` lands.
**Why this station.** `s2-2` is the one place in the book where the plan, the election and the first sitting can be counted against each other, and the page counts only the first two. It is also one of the four stations that already carries a figure, so this is a **rewrite, not an addition**, and it **must delete two allowance lines**.
**Authority.** `PLAN-CH02-PLATES-01.md` row 1, on `arena/edcf8c4f-mp`.

---

## 1. The one sentence the plate has to carry

The House was **planned at 389**, **elected at 296**, and **207 men and women were in the room on 9 December 1946**, which means **89 of the elected members were absent, 73 of them the Muslim League**. No sentence on the page says that, and it is the whole answer to the charge that the Assembly spoke for India.

## 2. The fact inventory, and what happens to each fact

The figure at `s2-2` today is a bar chart of eight community segments. **Replacing it without this table loses eleven numbers**, and the book's rule is that no fact is lost.

| # | Fact in the figure today | Where it lives after the plate | Provenance |
|---:|---|---|---|
| 1 | Hindus **163**, **55 per cent** | community strip in the plate | **not in the pack**, see R-32 |
| 2 | Muslims **80**, **27 per cent** | community strip | not in the pack, R-32 |
| 3 | Scheduled Castes **31**, **10 per cent** | community strip | not in the pack, R-32 |
| 4 | Indian Christians **6**, **2 per cent** | community strip | not in the pack, R-32 |
| 5 | Backward Tribes **6**, **2 per cent** | community strip | not in the pack, R-32 |
| 6 | Sikhs **4**, **1.4 per cent** | community strip | not in the pack, R-32 |
| 7 | Anglo-Indians **3**, **1 per cent** | community strip | not in the pack, R-32 |
| 8 | Parsees **3**, **1 per cent** | community strip | not in the pack, R-32 |
| 9 | "Of the 292 provincial seats, **210 General and 78 Muslim** before a single vote", and **4 Sikh** | WHAT THIS SHOWS panel, unchanged wording | not in the pack, R-32 |
| 10 | "**296** is the number filled" | in the caption and the chips | sourced |
| 11 | the seven words "The five narrow segments of six members or fewer are named in the list below" | in the caption, unchanged | editorial, keep |

**The rule for the eleven unsourced numbers.** They stay, because they are already printed and the chapter is built on them, and each one is marked **to verify against the community-wise table of the Assembly results, 1946** until `R-32` returns. **A plate may not drop a number the page already prints, and it may not print an unsourced number as if it were sourced.**

## 3. The drawing, exactly

Reuse the working generator at `tools/figures_all.py`: the function **`ch02_seats()`** already draws this station's arithmetic as **389 cells in seating order**, with a legend and a footer. Convert it, do not write a new layout.

```
figures_all.ch02_seats()  becomes  figures_all.ch02_seats1946()
F.seats(groups, title, aria, note='', cols=44, cell=12, gap=9, footer='', arrow=False)
```

**The four groups, and they sum to 389:**

| Group | Count | Tone | What it means |
|---|---:|---|---|
| In the room on 9 December | **207** | `indigo`, solid | present, and nine of them women |
| Muslim League, elected and absent | **73** | `crimson`, solid | the party that stayed away |
| Other elected members, absent | **16** | `gold`, solid | the remainder: 296 - 207 - 73 |
| Princely states, never filled | **93** | `amber`, **hollow** (stroke only, no fill) | nominated under the 1946 scheme and not taken up |

**The arrow.** `seats()` currently draws an arrow on its axis, and an arrow costs an allowance line. Add a keyword **`arrow=False`** to `seats()` and pass it here, because this plate is a count and not a sequence. **Removing the arrow makes two existing allowance lines stale, and a stale line fails the build, so both must be deleted in the same commit.**

**The rest of the plate, top to bottom:**

1. `title`: "389 seats planned, 296 filled, 207 in the room". `desc` in the aria, one sentence, for a screen reader.
2. **Number chips, six**, each with a label and a count: 389 planned, 296 elected, 207 present, 73 League absent, 16 other absentees, 9 women present.
3. The **seat grid**, 389 cells, `cols=44`, so that the absent block and the empty block can be seen and not merely read.
4. The **community strip**: eight rows, `label` + `count` + `per cent`, at the legend size `seats()` already uses (**11.4**, not 10.4), headed "the 296, by the community each member was returned from".
5. **WHAT THIS SHOWS**: "Of the 292 provincial seats, 210 were General and 78 Muslim before a single vote was cast. The 93 nominated seats were never filled. On 9 December 1946, 207 members were present and nine of them were women."
6. **Footnote, mandatory in these words**: "Dot positions are count symbols and not the historic seating. The 16 is the remainder of the elected House after the 207 present and the 73 absent League members, and who those 16 were is to verify."
7. The figure caption and dek in the HTML, as the other four figures on the page have them.

## 4. The claim IDs, and which one blocks the plate

**Sourced and ready:** 389 planned; 296 elected; 292 provincial seats; 4 Chief Commissioners' Provinces; 93 nominated and not filled; 207 present; 73 League seats; 9 women present.

**Sourced only when `R-32` returns:** 163, 80, 31, 6, 6, 4, 3, 3, and their seven percentages; 210, 78, 4.

**Arithmetic, not a claim:** 16, and it is labelled as a remainder in the footnote. **89 absent** may be printed only as "207 + 73 + 16", never as a count of a named group.

## 5. The counts to report, and the gates

| What | Expected |
|---|---|
| Seat cells | **exactly 389** `rect` elements at `width="12"` |
| Number chips | 6 |
| Community rows | 8, each with a count and a percentage |
| Smallest font in the plate | **11 or above** |
| Arrow in the plate | **0** |
| `figure_allow.tsv` | **95 before, 93 after**, and the two deleted lines named |
| Chapter 02's allowance lines | **7 before, 5 after** |
| `tools/check_units.py` | exit 0, or the remaining problems named line by line |
| `tools/check_numbering.py` | exit 0, 369 headings, 0 mismatches, 162 references |
| Dashes in the file | 0 em, 0 en |
| Words added to prose | **0**: this plate replaces a drawing, and no sentence at `s2-2` changes |

## 6. The mechanical no-fact-lost test

Extract the page text after the plate lands, and check that **all eleven numbers of the old figure are still present**, in the plate or in the prose: 163, 80, 31, 6, 6, 4, 3, 3, 210, 78, 4, plus the seven percentages. Then check the five new numbers: 389, 296, 207, 73, 16. **A number in the old figure that is not on the new page is a failed plate**, and the fix is not to add a sentence beside it but to put it back in the plate.

## 7. What not to do

- **Do not touch `s2-1`, `s2-4` or `s2-7`.** Their rewrites are plates 2, 3 and 4 and they have their own arithmetic.
- **Do not add a figure beside this one.** The station ends with one plate.
- **Do not print the 210 and 78 as though they were the election result.** They are the schedule's split of the 292 provincial seats before a vote; the eight community counts are the result.
- **Do not use `seats()` with its arrow for this plate**, and do not leave a stale allowance line behind if you suppress it.
- **Do not build plate 2 in the same round.**
