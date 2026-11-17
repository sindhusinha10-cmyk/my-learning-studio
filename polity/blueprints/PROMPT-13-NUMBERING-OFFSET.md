# Fourth round: the chapter numbers are one ahead of the blueprints

**For.** the implementor on `arena/fee670f7-mp`, reading at `5e078ce`.
**Basis.** `AUDIT-NUMBERING-OFFSET-01.md`.
**This is my error, not yours.** My sweep instruction said to take the chapter number from the filename. The filenames are one ahead of the display numbers the blueprints state, so the sweep made the pages agree with the file names and with each other, and the checker went green over a book whose numbers are all one too high from the Preamble onward.

---

## 1. What is wrong, in one line

`data-chapter` runs **1, 2, 3, 5, 6 ... 24** with no 4, because `05-preamble.html` was numbered 5 when the blueprint says that chapter is **04**.

## 2. The mapping to apply

| Page | Prints now | Must print |
|---|---:|---:|
| `05-preamble` | 5 | **4** |
| `06-citizenship` | 6 | **5** |
| `07-union-and-territories` | 7 | **6** |
| `08a`, `08b`, `08c` | 8 | **7** |
| `09-dpsp` | 9 | **8** |
| `10-amendment-basic-structure` | 10 | **9** |
| `11-system-of-government` | 11 | **10** |
| `12-union-executive` | 12 | **11** |
| `13-union-legislature` | 13 | **12** |
| `14-state-executive` | 14 | **13** |
| `15-state-legislature` | 15 | **14** |
| `16-supreme-court` | 16 | **15** |
| `17-high-courts` | 17 | **16** |
| `18-emergency` | 18 | **17** |
| `19-centre-state-relations` | 19 | **18** |
| `20-inter-state-relations` | 20 | **19** |
| `21-local-government` | 21 | **20** |
| `22-uts-scheduled-tribal-areas` | 22 | **21** |
| `23-constitutional-bodies` | 23 | **22** |
| `24-non-constitutional-bodies` | 24 | **23** |

**Chapters 1, 2 and 3 keep their numbers.** `01a`, `01b` and `01c` are three parts of one chapter, and the display numbers the blueprints give them are 1 and 2 and 3, so those three pages are right as they stand.

## 3. What moves with the number

1. The visible heading, the `data-num` of every station on the page, the running head, the title block, and the contents rail in `read.html`.
2. **Every in-text "chapter N" reference.** There are **eight** to numbers that do not exist as pages today: one to chapter 26 and seven to chapter 27. Under the new numbering those become the Administration and Governance chapter and the Prelims Question Bank, both unbuilt, so each reference must either be reworded to name the subject or marked "not yet published". **Do not invent a chapter.**
3. The station ids do **not** change. `s5-*` stays `s5-*` in the Preamble. `RULING-ANCHORS-01.md` stands.

## 4. The checker has to learn the blueprint

`tools/check_numbering.py` compares the page with itself, which is why it reported 370 headings and zero mismatches over this defect. Add one rule: **the chapter number a page prints must equal the display number its blueprint states**, read from `polity/blueprints/chapters/*.md`, by file name. A page whose blueprint is missing is a failure, not a pass.

Then the report is: `data-chapter` runs **1 to 23 with no hole**, the blueprint check is **23 of 23**, and the eight references to unbuilt chapters are named and resolved.

## 5. Order of work, and it does not change the plate

**This sweep first, then the plate.** The plate is at `s2-2`, which is chapter 2, and chapter 2 is not affected; but a plate landed on a misnumbered book has to be re-checked, and a single sweep is cheaper than a second audit.

## 6. Report

1. The twenty pages, old number and new number, and the eight references with their resolution.
2. `check_numbering.py` output including the new blueprint rule, exit code.
3. `data-chapter` values across the book, printed as a list, so the hole is visibly gone.
4. Zero em dashes and zero en dashes, and `figure_allow.tsv` untouched at 95.
