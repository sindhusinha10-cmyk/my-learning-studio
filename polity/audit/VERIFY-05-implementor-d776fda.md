# Verification 05: the contents are complete, and the numbering is the next blocker

**Run.** 29 October 2026 against `arena/fee670f7-mp` at **`d776fda`**, fetched into this checkout.

## 1. Verified

- **Six chapters are on the site.** Pages exist for 19 to 24, all six are in `BOOK` in reading order, `polity/book/index.html` carries **29 unique chapter links and 0 dead**, and `03-preamble.html` and `04-mains-answer.html` appear nowhere in it.
- **They found a sixth chapter hiding the same way and I did not.** `19-centre-state-relations` was built, committed and reachable only by URL because it was absent from `BOOK`. My audit of that page named a page a reader could not reach from the contents, and I did not notice the cause. Their catch, and the better one.
- **The wagon toll is one account.** 64 in the wagon, six in hospital, 70 in all, the 56 deleted, and a clause saying other returns run to 67 and beyond and are counted differently.
- **The figure allowance behaves as claimed.** I rebuilt their tree: exit 0, `ALLOWED: 101 figure problem(s) under 101 allowance line(s), cap 101, so the list has 0 left to shrink`. The cap can only shrink from here, which is the property that matters.

## 2. Act 14 of 2026: accepted on their document, with one condition

They read the Gazette and give Part II, Section 1, **No. 29**, 11 August 2026, Bill No. 128-F of 2026, Act **No. 14 of 2026**, file id `CG-DL-E-11082026-275379`, and section 1(2) deeming it in force on 16 May 2026. **I cannot fetch that host, so this rests on their reading and not mine**, and I say so rather than nodding. The condition is a citation rule: the page must carry the Gazette line, date and file id, not a link to a newspaper's asset host. A reader checking a statute goes to the Gazette.

## 3. New finding V-05 · BLOCKER · the chapter number printed on the page is not the number in the contents, and two chapters are numbered 3

Read from the built pages at `d776fda`, `data-chapter`, the first `data-num`, and the heading text:

| Page | Contents number | Printed number |
|---|---|---|
| `01a-trading-company` | 1.1 | 1.1 |
| `01b-company-rule` | 1.2 | **2.1** |
| `01c-crown-and-transfer` | 1.3 | **3.1** |
| `02-making-of-constitution` | 2 | **2.0** |
| `03a`, `03b`, `03c` | 3A, 3B, 3C | 3A, 3B, 3C |
| `05-preamble` | 5 | **4.0** |
| `06` to `24` | 6 to 24 | **one lower throughout**, so the last chapter of the book prints **23.0** |

So **section 2.1 exists twice** (`01b` and `02`), **chapter 3 exists twice** (`01c` and `03a`), and **24 of 29 pages print the wrong chapter number**. The running head, the sticky rail, every cross-reference of the form "chapter 10 takes it" and the reader's own note-taking all inherit it.

**Ruling, and it is mine to make because it is a numbering question.** The printed number must equal the number in the contents, and a chapter split into parts keeps **one** chapter number: parts are lettered, sections run continuously inside the chapter.

- Chapter **1** is one chapter in three parts: `01a`, `01b`, `01c` print **1**, sections numbered 1.1 onward and continuing across the three pages, with the part named in the sub-heading.
- Chapter **3** likewise: parts 3A, 3B, 3C, chapter number **3**, sections continuous.
- Chapter **8** likewise: 8A, 8B, 8C.
- Every other page prints the contents number, so `05-preamble` prints **5** and `24-non-constitutional-bodies` prints **24**.
- Station ids (`s16-7`, `p2-s1`) are internal and do not change.

**And the two dead entries stay dead.** No redirect stubs. `03-preamble` duplicates `05-preamble`, and the rule is one chapter per subject, so there is one Preamble chapter and it takes the earlier slot. `04-mains-answer` must not exist at all: mains answer material is chapter **28**, which comes last by instruction.

## 4. New finding V-06 · MEDIUM · the unit check reports two stations that do not exist

Their unit check flags seven counts with no base, at `01c 3.7`, `01c 3.14`, `01c 3.15`, `03a 2.17`, `03b 4.11`, `05-preamble 5.1`, `06-citizenship 6.9`. But `05-preamble` prints **4.x** and `06-citizenship` prints **5.x**, so **5.1 and 6.9 do not exist on those pages**. The gate is labelling stations with contents numbers while the pages print one lower, which is the same resolution fault I flagged when it named `p3-s14` on a page that has no such station. The seven counts themselves are worth fixing, because a count with no base is exactly how "twenty vacancies" survived in chapter 16.
