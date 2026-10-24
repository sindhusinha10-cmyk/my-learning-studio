# Chapter 11 · The Union Executive

Blueprint written before prose, as the standing method requires. The chapter file is
`polity/book/src/12-union-executive.html` and it replaces the 1,541 word legacy page of the same
name, which stays in `polity/src/` as superseded material.

## 1. What the chapter has to settle

1. Who the Union executive is (Articles 52 to 78) and how many offices the phrase covers.
2. How the President is elected, how a vote is valued, and why the 1971 census still decides it.
3. What the President can do, sorted by the kind of power rather than as a list of seven heads.
4. The veto, the ordinance and the mercy power: the three places where the office looks larger
   than it is.
5. The Vice-President, including the two ways in which the office is weaker than the American one.
6. The Prime Minister and the Council of Ministers, and where authority actually sits.
7. The Attorney General, which the shelf treats as an appendix and prelims treats as a question.

## 2. Source

- `polity/corpus/12-laxmikanth.txt` (19,002 words): chapters 18 and 19 of Laxmikanth, President and
  Vice-President, including the 2022 value of votes table and the election results to 2022.
- The same corpus for the ordinance, the veto and the mercy cases (Cooper 1970, Wadhwa 1986,
  Kehar Singh 1988, Maru Ram 1980).
- Outside the shelf, marked with the double dagger: Krishna Kumar Singh (2017), Epuru Sudhakar
  (2006), Bilkis Bano (8 January 2024), the Tamil Nadu Governor judgment (8 April 2025), the
  presidential reference of May 2025, and the vice-presidential vacancy and election of 2025.

## 3. Sections

| # | Section | Figures |
|---|---|---|
| 11.0 | The five offices | none |
| 11.1 | Electing the President: the college | `ch12-college` (tree) |
| 11.2 | The value of a vote | `ch12-value` (bars) |
| 11.3 | Qualifications, term, impeachment, vacancy | none, table |
| 11.4 | The powers, sorted | `ch12-veto` (flow) |
| 11.5 | The ordinance, and the clock | `ch12-story` (plate) |
| 11.6 | The mercy power | `ch12-mercy` (stack) |
| 11.7 | The Vice-President | `ch12-vp` (tree) |
| 11.8 | The Prime Minister, the Council, the Attorney General | none, table |
| 11.9 | Five moments | `ch12-timeline` (timeline) |
| 11.10 | Madhya Pradesh | none |
| 11.11 | Current affairs, two windows | none |
| 11.12 | The card, and what the chapter admits | none |

## 4. The Madhya Pradesh angle

The state's weight in the electoral college is the local question: 230 MLAs at 131 votes each,
30,130 in all, against 208 for an Uttar Pradesh MLA and 7 for a Sikkim MLA. The chapter uses the
figure rather than a table, per the standing rule that composition data becomes a figure.

## 5. Traps to state explicitly

1. The electoral college for the President is not Parliament.
2. Nominated members vote in the impeachment but not in the election.
3. A money bill cannot be returned; a constitutional amendment bill cannot be refused.
4. The President has no qualified veto; the American President does.
5. The Vice-President is removed by a Rajya Sabha resolution, not by impeachment.
6. The Attorney General is not a member of the Cabinet and has no vote.

## 6. Checks before commit

`check_chapter` clean on all ten counts, `figcheck` clean for the seven new figures, `check_polity`
clean, no dash anywhere in the built page, every number either sourced in the corpus or marked.
