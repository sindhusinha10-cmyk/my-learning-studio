# Verification 04: the stale book is fixed, and the gate found five chapters that were never published

**Run.** 29 October 2026 against `arena/fee670f7-mp` at **`b5df709`**, fetched into this checkout. Previous refs `88d3719` and `44ece9e` as controls. Short, because most of this round is a straight pass.

---

## 1. The stale book is now in sync, and that was the largest defect in the project

Built every page from their own `polity/book/src/` in a clean copy and compared with what they committed: **0 pages differ**. At `88d3719` twelve did, chapter 15 by 5,523 words. The `--stale` mode exists, it works, and its own summary line is honest: "every page in polity/book/ is the page its source builds."

**One residual on the same gate.** A full build still exits 1 on **101 figure problems across 10 pages**, 66 of them a smallest font between 8.4 and 10.6 pixels and 35 "no arrow or decision shape". They did not fix them; they made them reportable, with the right sentence: "the pages were still written, so a stale build cannot hide behind a red exit." **A gate that is always red is a gate nobody reads.** These 101 need either fixing or an explicit allowlist with a reason per figure, and the allowlist needs an entry limit so it cannot grow silently.

## 2. The new gate's first catch is five chapters that are written, built and never committed

`--stale` on the committed tree as it stands:

| Page | On disk | Built from src |
|---|---:|---:|
| `24-non-constitutional-bodies` | 0 | 13,351 |
| `23-constitutional-bodies` | 0 | 8,450 |
| `21-local-government` | 0 | 4,820 |
| `22-uts-scheduled-tribal-areas` | 0 | 4,407 |
| `20-inter-state-relations` | 0 | 3,628 |

`polity/book/src/` carries **29 chapter sources**; `polity/book/` carries **24 chapter pages plus five redirect stubs**. Chapters 20 to 24 exist as source, exist as output, appear in `read.html` (which is why that file grew by 66,613 words), and **have no page on the site**. This has been true since before `88d3719`: `git log --diff-filter=A` on `polity/book/20-inter-state-relations.html` returns nothing on their branch.

`index.html` links 26 pages and two of those links are already dead (`03-preamble.html`, `04-mains-answer.html`). Chapters 20 to 24 are not in the contents at all, so a reader cannot reach them and cannot see that they are missing. **Five chapters, roughly 34,000 words, invisible.** The fix is one rebuild and one commit; the reason it never happened is that nothing compared output with input until this round.

## 3. What they fixed, verified line by line

| Item | Verdict |
|---|---|
| ch16 seven heads | **fixed on the page.** "supervisory under Article 227, the withdrawal of a constitutional question under Article 228, control over the court's own staff under Article 229, and contempt, the power of a court of record under Article 215". The old list is gone from source and page, and the duplicate paragraph is gone: one occurrence, not two |
| ch11, the questions unanswered | **fixed, and better than I asked.** "Of the fourteen questions, two were returned unanswered, and a candidate should be able to name both: question 12, on whether the proviso to Article 145(3) compels a reference to a bench of five, and question 14, on Article 131", with question 13 explained rather than counted as a refusal |
| the wagon | **fixed in form.** "sealed into a goods wagon at Tirur on the evening of 19 November and opened at Podanur after midnight, on 20 November", the wrong date deleted from source and page. One defect left, below |
| chapter 15 | **on the page for the first time**: 38 judges, the eight strengths, the 2026 Act. "Act 14 of 2026" is still stated flat, with no "to verify" |

## 4. Two defects left, both small and both in prose

### V-04a · the wagon's toll contradicts itself in one sentence

> "The record gives the toll several ways, **56 dead when the doors opened** and 6 more on the platform, and 64, 67 and 70 in all. This book follows the return of **64 at the doors** and 70 in all."

56 at the doors and 64 at the doors are the same quantity given twice with two values. The page says it follows one and then follows the other. Choose: either **64 at the doors and 70 in all** and drop the 56 and the 6, or keep the 56 and the 6 as a variant with its source named, and then 70 cannot be the total. This is a one-line fix and it must be made before the page is called closed.

### V-04b · the Act number is still unverified

"being Act 14 of 2026" appears twice, once in the sequence and once in the current affairs window. Everything else in that paragraph checks out: 34 to 38, puisne 33 to 37, assent 11 August 2026, deemed in force from mid May, eight strengths and seven increases. **The Act number appears in no report I can find.** It is one clause and one "to verify" away from being defensible.

## 5. Where the queue stands

Closed and verified on their branch: chapter 16, chapter 11, chapter 01 part 2, chapter 01 part 3, chapter 18. Open: chapter 14's two blockers, chapter 10's substituted list, the 14 room plates, chapters 20 to 24 unpublished, the 101 figure problems.
