# Round report: the tree proved, five planner files copied, and the register scrub closed

```
round          the implementor round whose section 0 is the tree proof and whose workstream 1 is the scrub
baseline       3af7782, the item 1 commit
branch         arena/fee670f7-mp
report         one block a commit, ten rows a block, as section 10 of the round asks
```

## 0. The tree, proved before a byte was changed

```
git log -1 --format='%h %ci %s'
c93f576 2026-10-22 13:21:44 +0000 Initial commit
git rev-parse --abbrev-ref HEAD
arena/fee670f7-mp
python3 tools/check_all.py ; echo "EXIT=$?"
python3: can't open file '/home/user/mp/tools/check_all.py'          EXIT=2
python3 tools/figcheck.py --strict ; echo "EXIT=$?"
774 figures, 155 fail, 619 pass                                      EXIT=1
```

The tree was not the branch: the sandbox had reverted to the initial commit with `polity/` and `tools/`
as untracked directories. Recovered the way the previous round recovered it, and the tree this report
measures is `3af7782` plus the fifteen commits below.

```
mv polity tools /tmp/stale3 && git checkout -- README.md
git fetch origin 'refs/heads/*:refs/remotes/origin/*'                EXIT=0
git reset --hard 3af7782                                             EXIT=0
```

## 1. The gate files, copied by path and not edited

`check_all.py` exited 2 because a gate file was missing, which is what section 0 says it means. Six files
were copied by path from `arena/edcf8c4f-mp` at `3745e5b`, one commit each, byte identical and unedited.

| row | commit | command | exit | before | after | proof | doubts | not done | next |
|---|---|---|---|---|---|---|---|---|---|
| gate file | `f0961cc` | `git checkout origin/arena/edcf8c4f-mp -- tools/check_all.py` | 0 | check_all absent, `check_all` exit 2 | sixteen gates read, `check_all` exit 2 for one absent gate | not a figure row | D-01 | the other five files | `check_copy.py` |
| gate file | `0d35656` | `git checkout origin/arena/edcf8c4f-mp -- tools/check_copy.py` | 0 | copy gate absent | `check_copy` runs, 44 lines, exit 1 | not a figure row | D-01 | check_copy clean | the ledger |
| ledger | `0db6cf9` | `git checkout origin/arena/edcf8c4f-mp -- polity/blueprints/WORK-UNITS-01.tsv` | 0 | WORK absent, `check_all --work` not read | 62 packets, 12 books, 48 polity | not a figure row | D-02 | none | portrait register |
| register | `a7c2db1` | `git checkout origin/arena/edcf8c4f-mp -- polity/blueprints/PORTRAIT-REGISTER-01.tsv` | 0 | absent | 41 rows read | not a figure row | D-02 | none | ruling |
| ruling | `048015b` | `git checkout origin/arena/edcf8c4f-mp -- polity/blueprints/RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md` | 0 | absent | 373 lines read | not a figure row | D-02 | none | prompt system |
| prompt | `20f367b` | `git checkout origin/arena/edcf8c4f-mp -- polity/blueprints/MASTER-PROMPT-SYSTEM-01.md` | 0 | absent | 289 lines read | not a figure row | D-02 | none | the scrub |

`python3 tools/check_all.py` after the six copies: `VERDICT: GREEN on every closed gate, with 3 gate(s)
open by plan and still red: render, plates, copy`, **EXIT=0**.

## 2. Workstream 1, the register scrub, fourteen pages worst first

`python3 tools/register_check.py --strict` before: **38 pages, mean 4.3 per 1000, 14 above the ceiling
of 3.0, EXIT=1**. After: **38 pages, mean 1.1 per 1000, 0 above the ceiling, EXIT=0**.

| row | commit | command | exit | before | after | proof | doubts | not done | next |
|---|---|---|---|---|---|---|---|---|---|
| 1 of 14 `polity/src/03-elite-document` | `ed97bfa` | `python3 tools/register_check.py polity/src/03-elite-document.html` | 0 | 24.9 | 0.6 | not a figure row | D-05, D-06 | the page still has no manifest entry and its served copy is stale | 26 |
| 2 of 14 `book/26-elections-rpa` | `4c43855` | `python3 tools/register_check.py polity/book/src/26-elections-rpa.html` | 0 | 14.8 | 0.0 | not a figure row | D-08 | none | 27 |
| 3 of 14 `book/27-administration-governance` | `bfc33de` | `python3 tools/register_check.py polity/book/src/27-administration-governance.html` | 0 | 14.7 | 0.4 | not a figure row | D-08 | none | 25 |
| 3b, one sentence | `3701cd2` | `python3 tools/build_book.py` | 0 | the IT Act and the Guarantee Act ran together | two sentences, 2000 and 2010, both already on the page | not a figure row | none | none | 25 |
| 4 of 14 `book/25-regulatory-quasi-judicial` | `8bc7525` | `python3 tools/register_check.py polity/book/src/25-regulatory-quasi-judicial.html` | 0 | 12.4 | 1.5 | not a figure row | D-08 | one coaching hit and one contrast turn remain | 24 |
| 5 of 14 `book/24-non-constitutional-bodies` | `bad56eb` | `python3 tools/register_check.py polity/book/src/24-non-constitutional-bodies.html` | 0 | 10.9 | 2.2 | not a figure row | D-18 | the eight questions of the recap station stay | 08c |
| 6 of 14 `book/08c-exploitation-religion-minorities` | `0677749` | `python3 tools/register_check.py polity/book/src/08c-exploitation-religion-minorities.html` | 0 | 10.6 | 2.9 | not a figure row | D-09 | thirteen questions stay, and they are content | 08a |
| 7 of 14 `book/08a-architecture-of-rights` | `e087a33` | `python3 tools/register_check.py polity/book/src/08a-architecture-of-rights.html` | 0 | 10.3 | 2.2 | not a figure row | D-18 | none | 11 |
| 8 of 14 `book/11-system-of-government` | `a92d7bf` | `python3 tools/register_check.py polity/book/src/11-system-of-government.html` | 0 | 9.0 | 2.4 | not a figure row | D-18 | seven rhetorical links remain | 23 |
| 9 of 14 `book/23-constitutional-bodies` | `07c11f5` | `python3 tools/register_check.py polity/book/src/23-constitutional-bodies.html` | 0 | 7.6 | 2.0 | not a figure row | D-18 | none | 12 |
| 10 of 14 `book/12-union-executive` | `3da85bf` | `python3 tools/register_check.py polity/book/src/12-union-executive.html` | 0 | 7.6 | 2.5 | not a figure row | D-18 | one instruction, four metaphors remain | 08b |
| 11 to 14 of 14 `08b`, `21`, `22`, `20` | `95448a3` | `python3 tools/register_check.py --strict` | 0 | 6.9, 6.8, 6.5, 4.8 | 1.1, 2.9, 2.5, 2.7 | not a figure row | D-09 | none | the figures |

What a repair was, in every case: the coaching frame was replaced with the thing it framed. A
`Trap pair` box became the named distinction it carried, `Not "X"` became the statement that is true, a
`which is why` link was joined to its sentence, `the arithmetic of` became the count, `memorise` became
the figure to carry, and the two `revise this in one sitting` frames became the order the chapter is
read in. No sentence carrying a gloss, an actor, an article, a clause or a case name was deleted, and no
figure, plate or station was touched.

**Not claimed:** the pages were not read at a rendered width. There is no renderer in this environment,
which is `Q-R4-01`; the register gate is a text measurement and is reported as one.

## 3. What is not done, and why the round stops here

Three of the round's five workstreams are untouched and one is half done.

1. **Workstream 2, the figures.** 83 chapter figures fail `figcheck --strict` and 326 of 392 carry a
   label below the floor at 739.0 px, which is 9,769 runs. The round's own acceptance for a figure is
   that it is **seen at its own rendered measure by a person and signed off by slug**, and the three
   routes it offers all end there. No renderer exists in this environment, so no figure can be signed
   off here, and a mechanical pass is not acceptance by the round's own rule. Doing the re-base and
   reporting it as done would be the failure the round spends a paragraph forbidding. It is left whole
   and reported as owed (D-16).
2. **Workstream 3, the 36 gap rows.** The recheck and the writing are not started. The measurement that
   the step needs is reported instead: `coverage_audit.py --gaps --strict` gates 21 rows and 11 are open,
   so 25 of the 36 rows have no gate behind them (D-12), and the register's state column is the 25
   October snapshot the round itself calls stale.
3. **Workstream 4, the unbuilt artefacts** (Appendix A, displays 27 and 28, the office chapter) and
   **workstream 5, the generated back matter**, are not started. Both depend on the ledger rows and on
   the article register, and both are the largest blocks in the round.
4. **`check_copy.py` is still red**: 32 files scanned, 43 lines that talk about the page, being 30
   places in the works, 9 addresses to the reader and 4 second counts. The register scrub of 44 to 43
   moved one line because the scrub is by page and `check_copy` counts by line kind.
5. **`build_polity.py --check`** still exits 1 on `03-elite-document.html` and on nothing else (D-05).

## 4. The commands, unpiped, at this commit

```
python3 tools/check_all.py                      EXIT=0   sixteen gates, three open by plan
python3 tools/register_check.py --strict        EXIT=0   38 pages, mean 1.1, 0 above 3.0
python3 tools/build_book.py                     EXIT=0   book built, allowance 93 of 93
python3 tools/build_book.py --check             EXIT=0   book checks out
python3 tools/nodash.py                         EXIT=0   no dashes on the served surfaces
python3 tools/check_images.py                   EXIT=0   7 served, 10 held, 59 retired
python3 tools/check_markers.py                  EXIT=0   no marker survived
python3 tools/check_numbering.py                EXIT=0   labels, blueprints and references agree
python3 tools/check_fonts.py                    EXIT=0   34 pages, 68 URLs, 0 failures
python3 tools/check_facsimile.py                EXIT=0   7 marks, 206 words
python3 tools/check_current_affairs.py          EXIT=0   no block in the tree, reported as such
python3 tools/check_links.py                    EXIT=0   no block in the tree, reported as such
python3 tools/check_copy.py                     EXIT=1   43 lines
python3 tools/figcheck.py --strict              EXIT=1   155 fail
python3 tools/check_render.py                   EXIT=1   9,769 runs below the floor
python3 tools/build_polity.py --check           EXIT=1   03-elite-document.html: no manifest entry
```

Em and en dashes were byte checked on all fourteen changed source pages and their built pages before
every commit: 0 on every file.
