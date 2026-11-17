# The printed chapter numbers are one ahead of the blueprints, and chapter 4 does not exist

**Found.** 30 October 2026, checking whether the book is complete rather than whether its facts are right.
**Measured at.** `arena/fee670f7-mp` = **`5e078ce`**.
**Owner of the defect.** Me. The numbering sweep ran on my instruction that said "take the chapter number from the filename". The filenames are one ahead, and the sweep wrote them into the pages.

---

## 1. The measurement

The book's pages carry `data-chapter` values **1, 1, 1, 2, 3, 3, 3, 5, 6, 7, 8, 8, 8, 9 ... 24**. There is no 4, and nothing above 24.

Every blueprint states a **Display number** and the file that carries it. From the Preamble onward the two disagree by one, consistently:

| Blueprint | Display number it states | File it names | What the page prints |
|---|---:|---|---:|
| `04-preamble` | **04** | `05-preamble.html` | **5** |
| `05-citizenship` | **05** | `06-citizenship.html` | **6** |
| `23-non-constitutional-bodies` | **23** | `24-non-constitutional-bodies.html` | **24** |
| `24-regulatory-and-quasi-judicial` | **24** | `25-regulatory-quasi-judicial.html` | no page |
| `25-elections` | **25** | `26-elections-rpa.html` | no page |
| `26-administration-and-governance` | **26** | `27-administration-governance.html` | no page |
| `27-prelims-question-bank` | **27** | five files, `28a` to `28e` | no page |
| `28-mains-answer-lab` | **28** | five files, `29a` to `29e` | no page |

**Twenty pages** carry a printed chapter number one higher than their blueprint states: everything from the Preamble to the non-constitutional bodies. The `read.html` contents page was regenerated on the same rule, so it agrees with the error, which is why the sweep reported zero mismatches: the metadata and the labels were made wrong together.

## 2. Why the blueprint numbers are the authority

1. Every blueprint names a display number **and** the file that carries it, and the two have disagreed since the files were named. The higher file numbers come from counting `01a`, `01b` and `01c` as three files while they are three parts of **one** chapter.
2. The names are wrong in a way no reader can see and the numbers are printed, so the visible artefact has to follow the specification.
3. **Two chapters are already referenced that do not exist.** The prose cites **chapter 26** once and **chapter 27** seven times. Under the blueprint numbering those are Administration and Governance, and the Prelims Question Bank, which are planned and unbuilt. Under the filename numbering they would be nothing at all.

## 3. The retraction

`PROMPT-05-FIXLIST-SECOND.md` section 8, step 1, said: "Take the chapter number from the filename: `07` is 7, `13` is 13, and `01a`, `01b`, `01c` are 1, 2 and 3." **That clause is withdrawn.** It produced a sweep with zero mismatches over a book whose chapter numbers are all one too high, and a clean check over a wrong book is the most expensive kind of green.

## 4. The fix, one pass, and the test is not the checker

1. Take each page's display number from its blueprint, not its filename: `05-preamble` is **4**, `06-citizenship` is **5**, and `24-non-constitutional-bodies` is **23**.
2. Apply it to the visible heading, the `data-num`, the running head, the contents rail and the title block, on the **twenty** pages from the Preamble to the non-constitutional bodies.
3. Every in-text "chapter N" reference moves with it, and the **seven references to chapter 27 and the one to chapter 26** are checked against the blueprint list, not guessed.
4. `tools/check_numbering.py` must gain the blueprint as an input. A checker that compares the page to the page cannot see this defect, and it will not see the next one either.
5. **The test is that `data-chapter` runs 1 to 23 with no hole**, and that every "chapter N" reference names a chapter that exists or a blueprint that is marked unbuilt.

## 5. What else the completeness check found, and it is not small

| | |
|---|---|
| Chapters built | **23 of 28** |
| Chapters with no page | **5**: Regulatory and Quasi Judicial Bodies, Elections, Administration and Governance, the Prelims Question Bank, the Mains Answer Lab |
| Stations served | **357** of 360 the blueprints name |
| Figures in the whole book | **15**, against 357 stations |
| Generated images | **0**, and the plan allows them only for the question paper volumes |
| Facts marked "to verify" | **100** in 15 pages |
| Article sweep coverage | **278 of 774 sentences**, 36 per cent |

**The honest sentence.** The prose of twenty three chapters is written, sourced and clean. The book is not finished: it is missing its elections chapter and its two question paper volumes, it has one drawing per twenty four stations, and its chapter numbers are off by one from the fourth onward.
