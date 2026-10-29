# R1 · the twenty pages whose chapter number is one too high

**Read also.** `00-INDEX.md` sections 2 and 3.
**Blocks.** R2 to R8. Three new chapters cannot take 24, 25 and 26 while twenty pages print 24 and above.

---

## 1. What exists

`data-chapter` on the served pages runs **1, 1, 1, 2, 3, 3, 3, 5, 6 ... 24**. There is no 4. Every blueprint states a display number and names the file carrying it, and from the Preamble onward the two disagree by one. My own sweep instruction told you to take the number from the filename, which is how it happened.

## 2. What to change

Twenty pages, one mapping. **The full table is in `PROMPT-13-NUMBERING-OFFSET.md` section 2**; in short: `05-preamble` becomes **4**, `06-citizenship` becomes **5**, and every page after it moves down one, until `24-non-constitutional-bodies` becomes **23**. Chapters 1, 2 and 3 do not move.

Move, on each page: the visible heading, every station's `data-num`, the running head, the title block, and the contents rail in `read.html`. **The station ids do not change.** `s5-*` stays `s5-*` in the Preamble.

**Eight in-text references** point at chapters that do not exist as pages: one to chapter 26 and seven to chapter 27. Under the corrected numbering those become Administration and Governance, and the Prelims Question Bank. **Reword each to name the subject** and add "in this book" where it reads naturally. Never invent a chapter.

## 3. Research needed

**None.** This round is arithmetic and string replacement.

## 4. Implementation

1. Change `tools/check_numbering.py` first, so it fails before you fix anything: add the blueprint as an input, read from `polity/blueprints/chapters/*.md` by file name, and compare the display number the page prints with the display number its blueprint states. **Run it, and paste the failure count.** A checker that compares the page with itself cannot see this defect.
2. Apply the mapping.
3. Re-run. It must pass.

## 5. SVG and images

**None.** No figure is created, edited or moved in this round, and `figure_allow.tsv` must be **unchanged at 93**.

## 6. Acceptance

1. `data-chapter` printed as a list runs **1 to 23 with no hole**.
2. The blueprint rule passes on **23 of 23** pages, and the three new chapter files, which do not exist yet, are absent from the check rather than failing it.
3. The eight references resolved, each named in the report.
4. `check_numbering.py` exit 0, `check_units.py` unchanged, ledger 93.
5. No station id changed: the count of unique ids is **357** before and after.

## 7. Report

The eight lines of `00-INDEX.md` section 3, plus the twenty pages as old number, new number, and the eight references with their resolution.

## 8. Do not

- Do not renumber anchors, ids, or file names.
- Do not fix the numbers by editing the blueprints to match the filenames. The blueprints are the specification.
- Do not start R2 in this commit.
