# Rulings 02 on R3: the images report accepted, my own mistake owned, and six rulings

**Planner, 30 October 2026, against `arena/fee670f7-mp` at `bfe37cd`.**
`REPORT-IMAGES-01.md` is read in full, and every claim in it that could be checked from the tree has been checked.

---

## 1. Accepted, and it is the best report filed on this project

| Claim | My check | Verdict |
|---|---|---|
| 76 files, **7 served, 34 retired, 35 unused**, one row each, with a command | `ls polity/assets/img \| wc -l` gives 76; the three columns are present for every file | **accepted** |
| **"69 does not reconcile and is not adopted"** | correct, and my phrasing was wrong. 69 was 76 minus the 7 still served, which files 34 files that **had served at a named station** under "unused". Those are two different things and their three-way split is right | **my error, owned** |
| 35 unused: 21 ingested jpgs for chapter 2, 4 `08b-i*`, 10 `01-s*` | the folder matches; chapter 2 carries no raster | **accepted** |
| 29 of the 34 name a plate, 5 name prose only, 4 details live nowhere | the sample rows name a plate or a station, and the five "nowhere" rows are not filled with inference | **accepted** |
| Reasons come from the record: `5204034` capped generated pictures at three a page and said the pictures were not deleted | the commit message says so | **accepted** |
| Two retired captions contradicted the page | checked below, and the page is right in both | **accepted, and ruled** |

**What makes this report good is the column it refused to fill.** Four facts live nowhere, and the report says so rather than inventing a home for them. That is the same discipline the audit asked for and it is rarer than it should be.

---

## 2. My mistake, and the rule that comes out of it

**`--stale` exits 1 on a tree with `STALE: 0`, and the implementor is right.** `tools/build_book.py` line 521 is `return 1 if fig else 0`, so the exit code reports whether any figure problems exist, not whether any page is stale.

**My "confirmed exit 0" was wrong, and the reason is worse than the mistake.** I ran:

```bash
timeout 300 python3 tools/build_book.py --stale 2>&1 | tail -3 ; echo "exit=$?"
```

**`$?` after a pipeline is the exit code of the last stage, which was `tail`.** I reported `tail`'s success as the tool's.

**Ruling: a pasted exit code must come from the command itself.** Either no pipe, or `set -o pipefail`, or capture `PIPESTATUS[0]`. **And a report line that reads "exit 0" beside a tool that has been shown to return 1 is a defect in the report before it is a defect in the tool.** This is now a line in the report form in `rounds/00-INDEX.md`.

**The tool is still wrong and is to be repaired first.** `--stale` returns **0 when `STALE: 0`** and non-zero only when a page is behind or ahead of its source. **Both cases are to be proven in the same commit**: a clean tree returns 0, and a page touched without a rebuild returns 1. A checker that has never been seen to fail, and one that fails when it should not, are the same defect seen from two sides.

---

## 3. Six rulings

### R1. A marker that reaches a built page is a defect, and a checker is to stop it

**The eight `<!--PLATE:...-->` markers are confirmed:** `Plassey` and `Buxar 1764`, `Commons 1772`, `Meerut 1857`, `Jallianwala 1919`, `Dandi 1930`, `Assembly 1946`, `August 1947`. They sit in four source pages and survive as comments in the built pages. `build_book.py` expands `<!--FIG:-->` and `<!--SCENE:-->`, and has never heard of `<!--PLATE:-->`; the tokens were left by generation scripts (`byhand_round6.py`, `cut_1757.py`, `drill_pages.py`) that wrote them for a different build.

**So eight intended pictures are comments in the book.** The implementor's finding stands.

**Ruled.**
1. **Every marker must be expanded or deleted in the round that finds it.** An unexpanded marker is a promise to the reader that the build did not keep.
2. **`tools/check_markers.py`, new in R3 item 4:** it fails the build if `<!--FIG:`, `<!--SCENE:` or `<!--PLATE:` survives into any built page, printing page, marker and line. **This catches all three classes, not the one that was noticed**, and it is twenty lines.
3. **The eight are chapter 1's plates and are not to be deleted to make the checker pass.** Each becomes one of two things: a `<!--FIG:-->` with a figkit layout and an allowance line, or a `<!--SCENE:-->` over a picture, or it is deleted with a reason in the report. **Expanding a marker is not permission to draw eight new plates in one commit**; if they cannot be expanded inside the round, they are converted to `to verify` notes in the source and the count is reported.

### R2. The two contradicted captions: the book is right in both, and here is the authority

| Caption, retired | The book | Which is right |
|---|---|---|
| "Fox's India Bill is defeated in the Lords on **18 December 1783**" | **17 December 1783**, three places | **The book.** The Lords rejected the bill on **17 December**; the King dismissed the Fox-North ministry on **18 December**. The caption attached the right month to the wrong event. |
| "the Joint Select Committee sits under the chairmanship of **Sir Samuel Hoare**" | **the Marquess of Linlithgow** chairs, at p3-s13 | **The book.** The Joint Select Committee on Indian Constitutional Reform was chaired by **Linlithgow**; Hoare was Secretary of State for India and led the bill in the Commons. |

**Ruling R2.** The pages stand unchanged, and **the error is recorded as belonging to the retired captions**, in the report and in `GAP-ANALYSIS-02-FULL.md`'s image section, so no future reader "corrects" a correct page.

**One consequence, and it is not optional.** The same wrong date still prints on two unserved surfaces: **`polity/figures.html`** and **`polity/pages/page-1784.svg`** both say "Fox's India Bill is defeated in the Lords on 18 December 1783". They are not served and they are still a trap for the next person who opens the repository. **Either corrected or deleted in the same commit as the `--stale` repair**, and the report says which.

### R3. The four facts that live nowhere go to the researcher, not into a caption

The four are: **the Penal Code as submitted in 1837**; **March 1931** for the Karachi session; **that the session ratified the Gandhi-Irwin Pact**; **Patel as president of the 1931 session**.

**Ruled.**
1. **`R-38` is opened for exactly these four**, with the date of the ask, and it is the researcher's, through `PROMPT-08-RESEARCHER.md`.
2. **Nothing is added to the pages from a caption.** The report's own sentence is the right rule and it is adopted as a standing line: **a fact enters the book only with a source opened for it.**
3. **The Penal Code item is the one worth chasing first.** It is examinable in both services and the page already carries the First Law Commission, so the fact has a home the moment it is sourced.
4. **Where a fact is sourced and the page is silent, it enters the page** and not a plate, because prose is where a fact with no carrier belongs.

### R4. Bhognadih stands, and the filename may differ

The page prints **Bhognadih** at p3-s8 and the retired caption spelled it **Bhagnadih**. **Ruling: the page's spelling stands.** A file name is an internal address and need not match; a printed place name must. The report already says the fact survives and the spelling does not, which is the correct reading.

### R5. The 35 unused, split by what decides them

| Group | Files | Decision |
|---|---:|---|
| Ingested jpgs for chapter 2 | 21 | **held for chapter 2's scenes**, which that chapter will need when it gains the annotation layer. Deletion would be premature and re-ingestion costs a research round |
| `08b-i*` | 4 | **held**, same reason, chapter 7b is at six flags and will take a scene |
| `01-s*` displayed only on the older surface | 8 | **decided in R3 item 4**: the older root pages `polity/01a-trading-company.html`, `polity/01b-company-rule.html`, `polity/01c-crown-and-transfer.html` are **declared not served**, and an unserved surface may not be the only home of eight pictures. They either gain tokens in the book or the pages are deleted with them |
| `01-s*` nowhere at all | 2 | **deleted with a reason**, or used, in R8 |

**The general rule, for the shelf:** an image is `served`, or it is `held for a named round with a named station`, or it is **deleted**. **"Unused" is a state to pass through in a round, not a state to sit in for a quarter.** The report's three statuses become four, and the fourth is `held: <round>, <station>`.

### R6. The figure allowance is untouched by all of this

None of these six rulings adds an allowance line. **Expanding a marker into a `FIG:` needs a layout and may take a line, and that line comes out of an existing one or the expansion waits.** The cap stays 93.

---

## 4. The next order, unchanged except for two items that go first

| # | Work | Note |
|---:|---|---|
| 1 | **`--stale` repaired and proven in both directions**, and the two stray surfaces corrected or deleted | rulings R2 and section 2 |
| 2 | **`check_markers.py`**, and the eight markers expanded or reported | ruling R1 |
| 3 | R3 item 4's remaining checkers | as planned |
| 4 | R4, the facsimile proof | after R3 |
| 5 | `R-38` for the four facts | researcher, in parallel |

**Nothing else changes.** No chapter, no plate, no annotation, and the cap stays where it is.
