# R2 · chapters 24, 25 and 26: three drafts that exist and are not served

**Read also.** `00-INDEX.md` sections 2, 3 and 4.
**Depends on.** R1, because these pages take display numbers 24, 25 and 26, and on the blueprint pin in `00-INDEX.md` section 8.

**Opens on chapter 25, Elections.** It is the one a polity book cannot ship without, it is the heaviest of the three in research (34 blocks plus a 21 block State station), and it is the one whose fixture the examination tests every year. Chapters 24 and 26 follow in the same round, in that order, and each is reported separately.

---

## 1. What exists, measured at `e624b49`

| Draft in `polity/` | Words | Stations | Figures | Dashes | Research |
|---|---:|---:|---:|---:|---|
| `25-regulatory-quasi-judicial.html` | 1,785 | 6 | 3 | 0 | part-19, 36 of 105 blocks |
| `26-elections-rpa.html` | 1,805 | 6 | 3 | 0 | part-19, 34 blocks |
| `27-administration-governance.html` | 1,643 | 5 | 3 | 0 | part-19, 35 blocks |

**These are not missing chapters.** They are drafts with figures, no dashes, and their research attached. What they lack is the house station pattern, the anchors the blueprints name, a contents link, and an audit.

## 2. What to change

**Files.** They are served from `polity/book/src/` under the blueprint's names: `25-regulatory-quasi-judicial.html`, `26-elections-rpa.html`, `27-administration-governance.html`. **Display numbers 24, 25 and 26.**

**Anchors, exactly these, from the blueprints.** `s24-0` to `s24-5` where `s24-4` is unused by the blueprint and stays unused; `s25-0` to `s25-5`; `s26-0` to `s26-5`. The drafts' word ids (`meaning`, `map`, `rbi`, `tribunals`, `issues`, `framework`, `process`, `disqualification`, `cases`, `exam`, `frame`, `structure`, `reforms`, `debates`) are the **old** convention. **Rename the ids and keep the sections**: the station map's table gives the mapping, and every content word in the draft must survive the rename.

**The house pattern on every station**, from `polity/blueprints/STATION-PATTERN.md`: the answer in twenty seconds, the body, the arithmetic or the comparison, the trap pair, the exam relevance, the State's own case, the sources. The drafts have sections, not stations, which is why they read as notes and not as a chapter.

**Length.** Each draft is **1,600 to 1,800 words** against the 3,000 to 5,000 of a built chapter. The research is there: 36, 34 and 35 blocks. **Expect each page to roughly double**, and do not pad: the growth is the station pattern and the blocks the drafts left out.

**Three warnings from the station map, which are acceptance items.**
1. Chapter 24's tribunal station must not be cut to a paragraph, because the 1997 holding that the High Court's door stays open is the answer to the only tribunal question asked.
2. Chapter 25 must print the **model code outside the six steps**, because it is not a statute and a page that lists it as a step teaches the wrong thing.
3. Chapter 26 must keep the **all India judicial service** row with the words "does not exist", because a question on it is asked every year.

## 3. Research needed

**Nothing new blocks these three pages.** The gaps are in what the drafts already assert; where the station pattern asks for a number the pack does not hold, print `to verify` with the date. **Chapter 25's Madhya Pradesh station is the heaviest in the three (21 blocks) and the least likely to be complete**: the 2023 result, 230 seats, and the State's own election facts must each be sourced or marked.

## 4. Implementation

1. Copy each draft into `polity/book/src/` under its blueprint name, then **rewrite it into stations**, one `h2 id="s2x-n"` per station, keeping every sentence that is a fact and every figure.
2. Add each page to `read.html` **after** the page builds, never before.
3. Add the pages to `tools/chapter_data_*.py` and the build so the figures are injected from `figures_all.py` and not hand-embedded.

## 5. SVG and images

**Nine figures exist across the three drafts, three each.** They are hand-embedded SVG in the draft, which means they are outside the build and outside `figcheck`. **The rule for this round: every one of the nine is either re-implemented as a `figkit` layout call in `figures_all.py` or retired, and none is pasted through.**

Target, and it is a ceiling: **three figures per page, nine in all, and the ledger ends at 93 or lower.** If a re-implemented figure trips a check that cannot be fixed, retire the figure rather than adding a line. The three pages' priority figures, in order:
1. **ch24: the eight regulators in one row**, `matrix` or `demand`, each with its statute and its appeal forum.
2. **ch24: Articles 323A and 323B, the line from 1985 to 2021**, `timeline`.
3. **ch25: the six steps from roll to result**, `flow`, with the model code drawn outside the chain.
4. **ch26: the three layers and one test**, `stack` or `tree`.
5. The remaining four are the drafts' own figures, converted or dropped.

## 6. Acceptance

1. Three pages served, **18 stations** in all (6, 6 and 6, with `s24-4` unused), and the ids exactly as the blueprints name them.
2. Every content sentence of the three drafts survives, shown by an old id to new id table and a word count per section, old against new. **A retired section is not a licence to drop its sentences:** where a section such as `examquiz` is retired, its sentences are placed in the stations they belong to, and chapter 25 has already set that precedent. **State the command beside every word count** (see `RULINGS-R2-01.md` section 2.1).
2a. **Words per station between 350 and 700**, with the reason stated for any chapter above 700. The band was 200 to 380, which the served book itself misses: the median is **442** words per station across 30 pages at `2609ff2`. **Chapter 25 is at 698 and is to come down to about 550**, by moving facts into its plate under `PLATE-CONTEXT-STANDARD-01.md` and cutting prose that restates a table. Not by deleting a block.
2b. **Every figure carries the five slots** of `PLATE-CONTEXT-STANDARD-01.md`: what it was, who is named, what it produced, the number, and why it matters here.
3. The three station map warnings are visible on the page, quoted in the report.
4. Each page is indexed in `read.html` and opens from the contents rail.
5. Checkers: `check_units.py` exit 0 or every remaining problem on a live line; `check_numbering.py` exit 0 with the blueprint rule.
6. Ledger **93 or lower**, and no figure outside `figures_all.py`.
7. No dash anywhere.

## 7. Report

The eight lines, plus the id mapping per page, the word counts old against new, and the nine figures as converted or retired, one line each.

## 8. Do not

- Do not write a new chapter. The drafts are the text; you are converting them.
- Do not delete a fact to make a station fit.
- Do not keep a hand-embedded SVG because it is easier than a layout.
- Do not claim the 2023 Madhya Pradesh figures without a source; `to verify` is the answer.
