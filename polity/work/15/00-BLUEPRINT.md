# Chapter 13 · The State Legislature

Blueprint written before prose, as the standing method requires. The chapter file is
`polity/book/src/15-state-legislature.html`. It has no legacy predecessor: the earlier tree never
carried a separate state legislature chapter, so this is new material and there is nothing to archive.

## 1. What the chapter has to settle

1. Why there is no single pattern: six states with two Houses, the rest with one, and the article
   that lets a state change its mind.
2. The Assembly, its ceiling and floor, its reservation of seats and the end of the Anglo-Indian
   nomination in 2020.
3. The Council, its five electorates, its six year members and the reason its composition is
   described in the Constitution as tentative.
4. The four month machine: how an ordinary bill survives a hostile Council, and why there is no
   joint sitting in a state.
5. The money bill, where the Council has fourteen days and no veto at all.
6. The Assembly against the Council on confidence, on the budget and on the Council's own existence.
7. The presiding officers, the sessions, the privileges and the anti-defection floor.
8. Madhya Pradesh: one House, 230 seats, and the Council the 7th Amendment allowed and no
   notification ever created.

## 2. Source

- `polity/corpus/15-laxmikanth.txt` (10,350 words): chapter 33 of the shelf, State Legislature,
  including Tables 33.1 (procedure compared) and 33.2 (strength of the Houses) and the Sarkaria
  classification of reserved bills.
- Chapter 13's own corpus for the money bill procedure, and chapter 12's for Article 200 and the
  judgments of 2023 and 2025, so that the two chapters do not contradict each other.
- Outside the shelf, marked with the double dagger: the 2023 Madhya Pradesh result, the Tamil Nadu
  and Punjab judgments, the removal of the Anglo-Indian nomination by the 104th Amendment, and the
  Telangana Council figures.

## 3. Sections

| # | Section | Figures |
|---|---|---|
| 13.0 | One state, one House or two | `ch15-twochambers` (tree) |
| 13.1 | The Assembly: size, seats, reservation | `ch15-mp` (seats) is held back for 13.8 |
| 13.2 | The Council: five electorates | `ch15-council` (bars) |
| 13.3 | Duration: five years against six | none |
| 13.4 | Membership, disqualification, defection | none, table |
| 13.5 | Presiding officers and sessions | none |
| 13.6 | The four month machine | `ch15-delay` (cascade) |
| 13.7 | The money bill and the budget | none |
| 13.8 | The Council weighed | `ch15-position` (stack) |
| 13.9 | A chamber that comes and goes | `ch15-story` (plate) |
| 13.10 | Five dates | `ch15-timeline` (timeline) |
| 13.11 | Madhya Pradesh: the House of 230 | `ch15-mp` (seats) |
| 13.12 | Current affairs, two windows | none |
| 13.13 | The card, and what the chapter admits | none |

## 4. The Madhya Pradesh angle

The state is the cleanest illustration of Article 169 in the country: the 7th Amendment of 1956
provided for a Council in Madhya Pradesh and left it to a presidential notification, and no
notification has issued in seventy years. The chapter states that as the fact it is, and then shows
the Assembly of 230 as a grid, because the composition data is a figure and not a table.

## 5. Traps to state explicitly

1. There is no joint sitting in a state legislature, and no provision for one.
2. A bill that begins in the Council and is rejected by the Assembly is dead.
3. The Council cannot amend or reject a money bill, and the Speaker decides what a money bill is.
4. The Council has no vote on the demands for grants and cannot pass a no-confidence motion.
5. The Council does not take part in the election of the President or in the election of the
   state's Rajya Sabha members.
6. The Council can be abolished on a resolution of the Assembly, passed by a special majority.
7. A Council member's term is six years and a third retire every second year, unlike the Assembly.
8. The Anglo-Indian nomination lapsed on 25 January 2020 and has not been revived.

## 6. Checks before commit

`check_chapter` clean on all ten counts, `figcheck` clean for the seven new figures, `check_polity`
clean, no dash anywhere in the built page, every number either sourced in the corpus or marked, and
every figure rendered and read as an image before the chapter is committed.
