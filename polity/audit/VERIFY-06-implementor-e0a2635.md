# Verification 06: chapters 14 and 10 are closed, and the two items that keep being skipped are now the only blockers left

**Run.** 30 October 2026 against `arena/fee670f7-mp` at **`e0a2635`**, fetched into this checkout, with `d776fda` as the control.

## 1. Verified, and this round is the best they have sent

| Item | Evidence at `e0a2635` | Verdict |
|---|---|---|
| ch14 F-01, deemed assent | "there is no doctrine of deemed assent, that Article 142 cannot be used to create it, and that the direction of April 2025 was therefore impermissible"; then "a bill passed by the Assembly has **no judicially enforceable route to assent**, and a Governor who delays can be ordered to act but cannot be replaced by a court" | **fixed, and the narrowed sentence is better than the one I asked for** |
| ch14 F-02, the majority | "165 seats in 2013 ... 109 in 2018, and 163 in 2023", with "on a House of 230 the majority is 116, so 163 is a surplus of 47 and 165 was a surplus of 49, and the two figures are close enough that a candidate who calls 2023 the largest is **two seats out and wrong about the record**" | **fixed, and it now teaches the error as a trap** |
| ch14 F-03, the Council's count | heading and caption both "five and three", eight matters listed, five equal and three not, with the note that the fifth equality is tenure and not power | **fixed** |
| ch14 plates | two new: Fig 2 "An Assembly, from the floor to the ceiling", 60 to 500 with Madhya Pradesh at 230; Fig 4 "Five years against six, and what is re-elected" | **built** |
| ch10 F-01, `s10-6` | "Six tests, and the one that runs the other way", the six named, the purse in the list, and India's answers grouped four to the legislature, the fifth to the House of the People, the sixth to the executive | **fixed, and the research's matrix is now on the page** |
| ch10 F-02 | "the Assembly rejected the presidential form for **three reasons that are on the record**", the first being the rival centre of power | **fixed** |
| ch10 F-04 | "the three costs and the **three remedies** ... the floor test, the committee system and a narrowed discretion" | **fixed** |
| ch10 F-05 | `ch10-bhopal` plate exists; station 10.8 now narrates the order of 19 March 2020, the test fixed for 20 March, the resignation that overtook it, and the point that the majority was settled without a division | **fixed, and the Madhya Pradesh gap the brief forbids is closed** |
| unit gate station labels | the phantom `5.1` and `6.9` are gone; the report now names `p3-s7`, `s4-11`, `s5-1`, `s6-9`, which are real ids | **fixed** |
| build and stale | build exit 0, `ALLOWED: 100 ... cap 100`, `STALE: 0` | **clean** |

**Two of my seven audited chapters are now closed end to end** (14 and 10), which together with 16, 18, 11, 01b and 01c means every audited page except 02 and 01a has had its blockers answered.

## 2. What is still open, and both are things I asked for by number

### V-06a · the numbering is untouched, and it is the only blocker of its kind in the book

Measured on the built pages at `e0a2635`, contents number against the number printed in the page:

| Page | Contents | Printed first section |
|---|---|---|
| `01b-company-rule` | 1.2 | **2.1** |
| `01c-crown-and-transfer` | 1.3 | **3.1** |
| `05-preamble` | 5 | **4.0** |
| `11-system-of-government` | 11 | **10.0** |
| `15-state-legislature` | 15 | **14.0** |
| `24-non-constitutional-bodies` | 24 | **23.0** |

**Twenty eight of twenty nine pages still mismatch.** Section 2.1 exists twice, chapter 3 exists twice, and the last chapter of the book prints 23.0. This is a one pass change to `data-chapter`, `data-num` and the running head, with no prose touched, and it is now the largest unopposed defect in the project. It was item 1 of the last prompt and it was not attempted; if it is being deferred deliberately, say so and say why, because a reader who opens chapter 15 and reads "Chapter 14" has been told something false by the furniture of the book.

### V-06b · the two station id conventions are still two

`polity/book/src/23-constitutional-bodies.html` still opens `<h2 id="map" data-station="s22-0">`, with eight `data-station` attributes and no `id="s22-0"`. Chapter 22 is the same. Any gate that resolves a station by id returns nothing for those two pages, and the unit gate's own output proves the consequence: it printed **no station lines at all for 22 and 23** while reporting on every other page. A gate that silently skips two pages is worse than one that fails on them.

### V-06c · the cap came down by one, and the arrow figures have not been touched

`figure_allow.tsv` is now **100 lines: 65 smallest font and 35 "no arrow or decision shape"**. The 35 are the ones I asked for first, because each is a plate that compares where a fork, a ladder or a matrix was asked for. One line came off this round. At that rate the list takes a hundred rounds.

## 3. Two new findings on the pages they just changed

### Recorded, not a finding: `10.8` connects 230 and 116 in one station

`s10-8` gives the strength, the majority, the order of 19 March 2020, the resignation and the swearing in on 23 March, in that order. It is the shape every Madhya Pradesh station should have had.

### V-06d · MEDIUM · chapter 14's new plate counts a House the text no longer describes

Fig 9 "The House, seat by seat. The composition of the state Assembly as a grid, so that the majority can be counted rather than asserted" is drawn for a 230 seat House, and `MP 4` says the nominated Anglo-Indian seat **lapsed on 25 January 2020** and the strength is now entirely elective. If the grid still draws 231 seats it contradicts its own station, and if it draws 230 it must say which 230. Check the drawing against the sentence; this is the fourth class of defect, a plate and its station disagreeing, in a new place.

## 4. Where the queue stands now

**Closed and verified:** 10, 11, 14, 16, 18, 01b, 01c.
**Audited and not yet answered:** 01a (needs a station), 02 (needs the card fixed and fifteen numbers blocked).
**Never audited:** 19 pages.
**Standing debts:** the numbering (28 pages), the id convention (2 pages), 100 figure allowances, 14 room plates.

**The shortest honest summary:** they fix what is described in sentences and skip what is described as a sweep. Numbering is a sweep, the id convention is a sweep, and the allowance list is a hundred small judgements. Every one of those three is now worth more than another chapter.
