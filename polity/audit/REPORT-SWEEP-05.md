# Report: the numbering sweep, measured before and after

**For.** the auditor, on `arena/fee670f7-mp`.
**Basis.** measured at **`6e24d7d`**, which is the commit the prompt was written against, and again at the tree that carries this file. Nothing was merged; the earlier state was read in a worktree of `6e24d7d`, so the before column is that commit itself and not a memory of it.
**Status.** the sweep landed in `aeed28c` with the fourteen corrections, and this report supplies the four counts the prompt asks for, chapter by chapter, plus one correction of my own earlier framing. The check that produces them is `tools/check_numbering.py`, which takes `--src` so that the same script can be pointed at the old tree and at the new one.

---

## 1. The four counts, before and after

The four are the ones the prompt names, with the definitions the numbers require:

- **numbered**: headings carrying a `data-num`.
- **plain**: of those, headings whose visible number begins with digits.
- **lettered**: headings whose visible number carries a letter in its chapter part, such as `3A.0`, `3B.4`, `7C.9`. The prompt's "67 with no visible number" is exactly this set, and the arithmetic proves it: 368 numbered headings less 301 plain is 67.
- **disagree**: plain headings whose visible chapter is not the chapter in their own `data-num`, their page's `data-chapter`, and the contents entry.

| Count | At `6e24d7d`, before | At this tree, after |
|---|---|---|
| numbered headings | **368** | **369** |
| plain visible number | **301** | **369** |
| lettered, so "no visible number" | **67** | **0** |
| printing a number that disagrees | **280** | **0** |
| agreeing, for completeness | 21 | 369 |
| cross references on the old numbers | **20** (and 4 pointing nowhere) | **0** (and the same 4 pointing nowhere) |
| exit code of the check | **1** | **0** |

**369 and not 368, and the reason is on the record.** The thirty sixth station of the round is the Goods and Services Tax Council station added to chapter 20 under item 5 of the fix list, so chapter 20 moved from six headings to seven. The three hundred and sixty eight of `6e24d7d` are all still there, and the sweep touched every one of them that needed it.

**A correction to my own earlier report.** `REPORT-FIXLIST-05.md` said "348 headings whose visible number was wrong and is now right" and "0 headings without a visible number". The first number is right only if the 67 lettered headings are counted as disagreeing, which is how my first script counted them: it compared `3A` with `3` and called that a disagreement. Under the prompt's definition those 67 are not "printing a number that disagrees", they are printing a label the sweep replaces, so the number is **280 disagreeing and 67 lettered** at `6e24d7d`, which is what the table says and what the prompt measured. The second number was wrong as written: the 67 did carry a number, a lettered one. Both readings end at zero after the sweep, but the before column has to use the auditor's definitions, and this does.

---

## 2. Chapter by chapter

Two columns per page: the headings that disagreed at `6e24d7d`, and the same count at this tree. The reference column is the number of N.M tokens the page's prose, tables and figure captions carry, then how many of them name a station.

| Chapter | Page | Headings before | Disagreeing before | Headings after | Disagreeing after | Refs | Refs to a station, before to after |
|---|---|---|---|---|---|---|---|
| 1 | `01a-trading-company` | 2 | 0 | 2 | 0 | 12 | 12 to 12 |
| 1 | `01b-company-rule` | 11 | 11 | 11 | 0 | 13 | 13 to 13 |
| 1 | `01c-crown-and-transfer` | 29 | 29 | 29 | 0 | 57 | 55 to 56 |
| 2 | `02-making-of-constitution` | 19 | 0 | 19 | 0 | 3 | 0 to 3 |
| 3 | `03a-the-assembly` | 9 | 0 (9 lettered) | 9 | 0 | 0 | 0 to 0 |
| 3 | `03b-the-charges` | 11 | 0 (11 lettered) | 11 | 0 | 0 | 0 to 0 |
| 3 | `03c-the-legacy` | 7 | 0 (7 lettered) | 7 | 0 | 0 | 0 to 0 |
| 5 | `05-preamble` | 12 | 12 | 12 | 0 | 1 | 0 to 1 |
| 6 | `06-citizenship` | 13 | 13 | 13 | 0 | 0 | 0 to 0 |
| 7 | `07-union-and-territories` | 10 | 10 | 10 | 0 | 0 | 0 to 0 |
| 8 | `08a-architecture-of-rights` | 13 | 0 (13 lettered) | 13 | 0 | 4 | 0 to 4 |
| 8 | `08b-equality-and-freedom` | 14 | 0 (14 lettered) | 14 | 0 | 0 | 0 to 0 |
| 8 | `08c-exploitation-religion-minorities` | 13 | 0 (13 lettered) | 13 | 0 | 4 | 0 to 4 |
| 9 | `09-dpsp` | 11 | 11 | 11 | 0 | 1 | 1 to 1 |
| 10 | `10-amendment-basic-structure` | 11 | 11 | 11 | 0 | 1 | 1 to 1 |
| 11 | `11-system-of-government` | 11 | 11 | 11 | 0 | 0 | 0 to 0 |
| 12 | `12-union-executive` | 15 | 15 | 15 | 0 | 1 | 1 to 1 |
| 13 | `13-union-legislature` | 16 | 16 | 16 | 0 | 3 | 3 to 3 |
| 14 | `14-state-executive` | 11 | 11 | 11 | 0 | 1 | 1 to 1 |
| 15 | `15-state-legislature` | 13 | 13 | 13 | 0 | 0 | 0 to 0 |
| 16 | `16-supreme-court` | 16 | 16 | 16 | 0 | 3 | 3 to 3 |
| 17 | `17-high-courts` | 17 | 17 | 17 | 0 | 3 | 3 to 3 |
| 18 | `18-emergency` | 14 | 14 | 14 | 0 | 1 | 1 to 1 |
| 19 | `19-centre-state-relations` | 20 | 20 | 20 | 0 | 15 | 6 to 6 |
| 20 | `20-inter-state-relations` | 6 | 6 | **7** | 0 | 0 | 0 to 0 |
| 21 | `21-local-government` | 10 | 10 | 10 | 0 | 12 | 8 to 11 |
| 22 | `22-uts-scheduled-tribal-areas` | 9 | 9 | 9 | 0 | 11 | 11 to 11 |
| 23 | `23-constitutional-bodies` | 8 | 8 | 8 | 0 | 6 | 6 to 6 |
| 24 | `24-non-constitutional-bodies` | 17 | 17 | 17 | 0 | 10 | 6 to 10 |
| | **total** | **368** | **280** | **369** | **0** | **162** | **131 to 151** |

The five pages at 0 disagreeing before the sweep are the ones that were already right: chapter 1 part 1, chapter 2, and the three lettered parts of chapter 3 and of chapter 8, whose labels were lettered rather than wrong. That is why the sum of the "disagreeing before" column is 280 and not 348.

---

## 3. The cross references, and the number 33

The prompt says 33 at `6e24d7d`. I cannot reproduce 33 from that tree under any definition I have tried, so the count is reported with its pattern and its categories instead of being asserted. The pattern is a keyword from the set `station`, `section`, `See`, `at`, `in`, `Read`, `from`, `card at`, `ledger at`, `fork at`, `§` followed by a token of the form `N.M`, outside headings, comments and inline SVG, which is the widest reading of "cross reference" in the book.

| Category | At `6e24d7d` | At this tree |
|---|---|---|
| tokens matched | 162 | 162 |
| point at a station that exists in the book | 131 | 151 |
| are decimal magnitudes and not references, such as `at 6.03 per cent` | 7 | 7 |
| carry an old label only, so they had to be rewritten | **20** | **0** |
| point at no station at all | 4 | 4 |
| occurrences actually rewritten by the sweep | not applicable | **72** |

The 72 are 68 occurrences written by the sweep script (52 distinct page-level pairs, since a page can cite the same station more than once), plus the three prose section references in chapter 2 (`4.6` twice and `4.7` once, to the Preamble page, which is chapter 5 and prints `5.6` and `5.7`), plus the one part 2 pointer in chapter 1 part 3. Five prose chapter labels were also rewritten: `Chapter 4, The Preamble` became `Chapter 5, The Preamble` in five places, with the `#s4-6` and `#s4-7` anchors left exactly as they were.

Other definitions I measured at `6e24d7d`, in case 33 is one of them and the difference is worth a line in the next round: references whose number belongs to another page's old labels, 15; references whose chapter part differs from the page's `data-chapter`, 88; references whose chapter part is not among the page's visible chapters, 82; references that resolve to a station already in the new numbering, 42; tokens introduced by `at` alone, 21. None is 33.

**The four that point nowhere.** `01c-crown-and-transfer` carries `§5.8` three times and `§5.2` once, in the study schedule and the checklist. Chapter 1's stations run `1.1` to `1.42`, so no station 5.8 or 5.2 exists, and the same table cites `work/01/05-final-blueprint.md §9`, which shows the pointer is to the working file and not to a page. Rewriting them would break a pointer that is right in its own scheme, so they are left and named here. The check prints them as a WARNING and keeps exit 0, and `--strict` makes them fail, which is the switch the next round can use if the auditor wants the gate red until they are resolved.

---

## 4. The gates, re-run on this tree

| Gate | Result |
|---|---|
| `python3 tools/build_book.py` | exit 0, "book built" |
| `python3 tools/build_book.py --check` | exit 0, "book checks out" |
| `python3 tools/build_book.py --stale` | exit 1, "STALE: 0 page(s) behind or ahead of their own source" |
| Figure allowance | 95 problems under 95 lines, cap 95, 0 left to shrink |
| `python3 tools/check_numbering.py` | exit 0, the four counts above |
| `python3 tools/check_polity.py` | exit 0, "checked 40 pages, 774 diagrams, all clean" |
| `python3 tools/nodash.py` | exit 0, "no dashes on the served surfaces"; 0 em or en dashes in all 29 sources |

---

## 5. The floor layout, and the two constraints that hold while it lands

No `floor` layout exists in `tools/figkit.py` at this tree, and none landed in this round: `grep` for `floor` over `tools/*.py` returns nothing, so there is no new layout to review and no figure was added to a served page.

The two constraints are checked and both hold, unchanged from `6e24d7d`:

1. **The 11 unit floor at W = 980 is not lowered.** `W = 980.0` stands at `tools/figkit.py:44`, and the floor is enforced in `tools/figcheck.py:73`: a plate whose smallest type is under 11 px is a structural problem, and a page-level plate is the only thing exempt. Neither file is touched by this round.
2. **`tools/figure_allow.tsv` stays at 95 lines or fewer.** It stands at **95 data lines with `# cap: 95`**, which is exactly the cap, so there is **no headroom**: a new figure that trips a structural check cannot buy a line. That is the intended behaviour and the build enforces it in two places, `tools/build_book.py:494` ("%d lines against a cap of %d. The list may only shrink") and `tools/build_book.py:499` (a line that no longer matches a live problem is a stale allowance and fails the build). Both are `sys.exit`, so a new structural failure fails the build rather than spending a line, which is what the prompt asks for and not something to work around.

No plate goes into a served page in this round. The conditional hold stands and motion stays NO GO; nothing in this report touches either.
