# Stage 0.a: the move, reported

One page. Commit 0.a of the recut, 26 October 2026, from `cc60185`.

## What this commit is

The chapter was two pages cut at 1858. It is three pages cut at 1757 and 1857, with the
apparatus after them, and every one of the 41 sections travelled whole. This commit is the
move and nothing else: the surgery at 1757 is commit 0.b, so that the move can be audited as
a move.

| old address | new address | range |
| --- | --- | --- |
| `01-historical-background.html` (s1-0, s1-1) | `01a-trading-company.html` | 1600 to 1772 for now, 1600 to 1757 after 0.b |
| `01-historical-background.html` (s1-2 to s1-9) | `01b-company-rule.html` | 1773 to 1853 |
| `01b-crown-rule.html` (s1-9b to s1-20) | `01c-crown-and-transfer.html` | 1857 to 1950 |
| `01b-crown-rule.html` (s1-21 to s1-31) | the same file, apparatus | 4.1 to 4.11 |

The two old addresses keep a redirect stub, on the site and in the book, with the canonical
address, a `noindex`, and a one-line explanation. Numbering follows the structure file: part
1 uses 1.x, part 2 uses 2.x, part 3 uses 3.x, the apparatus uses 4.x, and every old anchor
survives as `<a id="s1-14"></a>` beside its new id.

## The proof, and it is printed rather than asserted

    python3 tools/split_ch01.py --prove
    41 sections, 3 touched by a declared edit, 38 moved byte for byte
    18 declared replacements applied and no other prose change

    python3 tools/figure_map.py --report
    139 old figures, 139 new figures, 139 mapped, 0 unmatched

    python3 tools/check_polity.py
    checked 39 pages, 578 diagrams
    all clean

    python3 tools/gap_scan.py
    139 checked, 37 absent, 18 thin, 84 present

    python3 tools/fact_register.py --check
    1137 rows, 0 not found on their page

    python3 tools/nodash.py
    no dashes on the served surfaces

    python3 tools/platekit.py --test
    platekit self test: 7 checks passed

The figure map matches on captions, not on arithmetic, so it would have failed if a figure had
been dropped or duplicated. 578 diagrams before and after. The gap scan returns the same three
numbers it returned before the move, which is the strongest fact-level statement available:
the scanner does not know the chapter moved.

Running text: 79,812 words before, 79,969 after. The 157 are the three part cards and the 18
repairs in receipt R8, not a fact.

## The 18 repairs, and why a pure move was not possible

Every one is a reference to the chapter's own furniture: a part number, a section number, or a
phrase about "halves". The chapter said "this half" sixteen times, and there are three parts
now, so the sentence would have been false. Each is listed in `21-merge-receipts.md` R8 with
the old text, the new text and the reason. The one that matters most is number 8: the old page
opened part 3 by saying "the first half closed with the Company dissolved", which was already
wrong, because the Company is dissolved inside that page. The move made the error visible.

Two sentences were moved into part 2 rather than edited: the ledger is in part 2 now, so the
sentence that names it had to name part 2.

## What else changed in this commit, and why

1. `build_polity.py` and `build_book.py`: three cards instead of two, three book entries, the
   three sources wired to the three slugs.
2. `reading_time.py`: three pages measured instead of two. The badges are 34, 99 and 280
   minutes at 180 words a minute for a first read, computed from the built pages.
3. `nodash.py`: nine served surfaces instead of seven. The old list still named the retired
   pair, so the guard would have been watching a redirect and the new pages would have been
   unguarded. That was a defect introduced by the move, found by reading the tool rather than
   by running it.
4. `fact_register.py`, `image_register.py`, `gap_scan.py`, `pile_sort.py`, `audit_books.py`:
   the three page paths.
5. `stub_pages.py` is new: it writes the four stubs and keeps the house shell, because a stub
   that fails `check_polity` would be the same kind of defect as the broken link it fixes.
6. `complete_ch1.py` and `gloss_cards.py` are marked spent. They patch the pre-split section
   ids, they have already been applied, and their ids are aliases now. Rewriting them would
   pretend they still have work to do.

## What this commit does not do

The cut at 1757. Part 1 still ends at 1772, which is why its own card says 1600 to 1757 while
its last section is the starting point of 1772. That contradiction is the exact subject of
0.b, and it is left standing on purpose rather than hidden inside this diff.

## The three tools, and the standing instruction

`nodash`, `check_polity` and `platekit --test` all exit 0 at the end of this commit. The
one-page report, the two maps and the receipts are committed with it. Nothing under
`polity/audit/` was edited; `git log --oneline -- polity/audit/` shows the auditor's commits
only.
