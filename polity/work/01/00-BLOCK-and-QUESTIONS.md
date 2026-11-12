# Chapter 01, version 2: what is blocked, what was repaired, and the six answers needed

Written 25 October 2026. Read this before the first line of v2 is drafted. Two of the
brief's preconditions could not be met, and five editorial decisions in section 10 of the
brief are for the author, not the implementor.

---

## 1. The branch question (brief, first paragraph) is answered: no collision

The brief asks the implementor to say, before starting, whether its branch descends from
`arena/edcf8c4f-mp`.

It does. `git merge-base --is-ancestor` returns true:

| ref | commit | relation to this working branch |
| --- | --- | --- |
| `origin/arena/edcf8c4f-mp` | `2ab5ea1` | ancestor |
| `arena/fee670f7-mp` (this branch) | `1f97098` | one commit ahead of `2ab5ea1` |
| `origin/main` | `c93f576` | the branch point of both |

Nothing was overwritten and nothing needs merging. The plate work of the previous session
(the 1772 London drawing, the chapter 01 text fixes) is all inside `2ab5ea1`, so v2 starts
from it rather than from a bare chapter.

## 2. The block: the three working papers the brief says to read first do not exist

The brief opens by requiring three files to be read before any drafting:

- `polity/audit/PROMPT-01-revision.md`
- `polity/audit/PLATE-PLAN.md`
- `polity/audit/charter-1600-v2.svg`

They are not on this branch, not on `origin/arena/edcf8c4f-mp`, not on `origin/main`, and
not on any branch in the repository. Checked four ways, all negative:

1. `git ls-tree` of `polity/audit/` on six refs (`origin/main`, `origin/arena/edcf8c4f-mp`,
   `origin/arena/fee670f7-mp`, `feature/01-historical-background-research`,
   `feature/ch02-making-audit`, `feature/ch03-preamble`): no such tree, zero files.
2. `git log --all --diff-filter=A` for each of the three names: no add commit, on any
   branch, ever.
3. Full-tree filename search on the working branch: nothing matching those names.
4. Nearest audit material that does exist: `polity/prompts/`, `polity/work/00-AUDIT-2026-10-24.md`,
   `polity/work/01/17-audit-check-2026-10-25.md`, `tools/audit.py`. None of them contain
   the plate frame, the `text()` helper, or the 31-particular worked example the brief
   refers to.

**Consequence.** The brief's plate grammar (four bands of 110, 250, 165 and 160 on a 980
frame; at least twelve particulars; no empty 120 by 120 patch; measured labels) can be
implemented from the numbers and rules as written. What cannot be implemented is anything
that assumes the prototype has been read: the prototype's `text()` helper, its label
measurement convention, and its worked example. Rather than reconstruct a prototype from
memory and call it the prototype, the measurement helper is being written fresh in
`tools/` (see section 5), with the same rules stated in the brief.

If the three files exist on the author's machine or in another repository, they need to be
committed before the plate redraw starts, because 139 figures have to be sorted into piles
A to D against them.

## 3. The five section 5 text fixes: three done, two waiting on a decision

| item | state |
| --- | --- |
| three chairmen corrected | done. The Joint Select Committee is chaired by **Linlithgow** (April 1933 to November 1934), not Lothian; **Hoare** moved the bill; Lothian's committee was a separate one on financial relations. The card in the committee room figure now reads Linlithgow. |
| Cossijurah caption | already correct in the built page (`alt` reads "Cossijurah, 1779"); no change needed |
| stray `470.0` | fixed at source. The figure builder returned the canvas height as its third value, and the renderer printed it as the caption; it now returns a caption. The figure index reads "what 1935 gave and what 1950 did with it", full stop. |
| reading time badges | blocked: the number depends on the date range and the word ceiling below |
| move the 1793 to 1813 time jump forward | queued; it is a paragraph move inside 1B and needs the word ceiling to know where the join falls |
| one single date range | blocked: needs approval (question 1) |

## 4. Repairs made while waiting, all verified

These were on the verified-debt list and did not need any of the six answers.

1. **The footer is no longer a coaching attribution.** One string in
   `tools/build_polity.py` was printing "Source: StudyIQ handout for this topic" on 32
   pages. It is replaced by two constants:
   - chapter 01 pages: *Sources: M. Laxmikanth, Indian Polity, 8th edition, chapter 1, pages
     25 to 35; the Government of India Act 1935 as printed; Constituent Assembly Debates,
     volume VII.*
   - every other chapter: *Sources: M. Laxmikanth, Indian Polity, 8th edition; the
     Constitution of India as printed; D.D. Basu, Introduction to the Constitution of India.*

   The page range is stated only where it was actually read, so the line stays true on
   chapters 02 to 27. `grep -c StudyIQ polity/*.html` now returns nothing.
2. **The punctuation guard is in the renderers, not in a checklist.** New file
   `tools/nodash.py`. `build_polity.py` calls it on every chapter page, on `scenes.html`
   and on `figures.html`; `build_book.py` calls it on every book page and on `read.html`.
   A page carrying an em dash or an en dash is **refused, not repaired**: the build lists
   the offending snippets, skips the write, and exits non zero. There is deliberately no
   automatic substitution, because swapping a dash for a comma changes grammar and hides
   the sentence that needed rewriting.
3. **A pre-commit check.** `tools/hooks/pre-commit` plus `tools/hooks/install.sh`; installed
   in this clone. It runs the same scan, so a hand edit to a built file cannot be committed
   without a rebuild.
4. **The whole site is now dash free, not only the seven surfaces.** 33 site pages and the
   book pages scan clean. Fixing the seven would have left 47 occurrences in other pages
   from the same cause (a dash used as an appositive), so they were all repaired at source:
   `04-mains-answer` (6), `20-inter-state-relations` (5), `26-elections-rpa` (3),
   `21-local-government` (1), `27-administration-governance` (1), plus the event and figure
   registries behind `scenes.html` and `figures.html`. One of these was an escaped
   `\u2013` in a figure caption ("1946 to 1949") that no character scan would have found;
   the guard now catches it at render time.

Build state after these changes: `build_polity.py` 33 pages, `build_book.py` book built,
`check_polity.py` "checked 35 pages, 574 diagrams, all clean", `register_check.py` mean 0.0,
`nodash.py` clean on all seven surfaces.

## 5. What is ready to start the moment the answers arrive

- `tools/platekit.py`: label measurement helper. Measures a string at a given size and
  weight, fits it into a band, and refuses an overflowing or colliding label at build time
  rather than at inspection time. Written fresh, because the prototype's helper is missing.
- The four piles. Chapter 01 carries **139 figures** across the two parts (47 in 1A, 92 in
  1B) and **57 tables**. The brief's duplicate clusters are all findable in the registry:
  Allahabad 1765, Cossijurah, Simla 1906, Jallianwala, the Poona Pact, the Flag Satyagraha,
  the 1857 general figure, "which category finished when", and the ladder/line pair.
- The five ledgers in `polity/work/01/` and the three no-loss files (`20` to `22`). They are
  not started, because the date range decides which rows belong and the word ceiling decides
  which rows can also be carried by plates.

## 6. The six answers needed

**Answered 25 October 2026. The decisions are recorded in `18-DECISIONS.md`, and the
recommendations below stand only as the record of what was asked.**

Recommendations are the implementor's; the decisions are the author's.

1. **Date range.** One range on the chapter, and the parts inherit it.
   Recommendation: chapter *1600 to 1950*, part 1A *1600 to 1858*, part 1B *1858 to 1950*.
   Reasons: 1600 is the charter that creates the Company, which is the first instrument in
   ledger A, and 1950 is the handoff to Chapter 02. Any change also moves the reading time
   badges.
2. **Khilafat and Non-Cooperation in part 1B in full, or forward referenced to Chapter 02.**
   Recommendation: in full, but as a plate plus one ledger row rather than two pages of
   prose. They are the causal link from Rowlatt (1919) to the Simon boycott (1927) and to
   the 1935 Act; forward referencing them breaks the chain the chapter is built on, and the
   no-loss protocol would then require receipts for facts that live outside the chapter.
3. **Word ceiling for v2.** Recommendation: 26,000 prose words for 1A and 46,000 for 1B,
   counted without SVG text (today: 18,947 and 41,817 prose, 25,329 and 53,969 with SVG
   text). The ceiling is a ceiling, not a target: the no-loss rule means prose may grow,
   and plates then buy words back by deleting the paragraphs they replace.
4. **The 1770 Bengal famine hedge.** Recommendation: keep "perhaps a third", attributed to
   the range historians give, with the note that the Company's own figures were lower and
   are not independent. Any harder number would be an invented fact.
5. **Archival photographs.** Three options: fetch public domain files from Wikimedia Commons
   with a licence field per row in `26-image-register.csv`; use only what is already in
   `image repo/01 chapter/`; or draw every plate and use no photographs at all.
   Recommendation: the first, restricted to files whose Commons page states public domain,
   with the licence, the file name and the retrieval date in the register, and no generated
   likeness of any named person anywhere.
6. **The missing working papers.** Commit `PROMPT-01-revision.md`, `PLATE-PLAN.md` and
   `charter-1600-v2.svg` if they exist elsewhere, or confirm that the plate grammar in the
   brief is the whole specification and the prototype is withdrawn. Until this is answered,
   the sort into piles A to D is done against the brief's rules only.
