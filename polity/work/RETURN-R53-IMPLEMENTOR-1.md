# Return, order 53. Implementor 1, branch `arena/fee670f7-mp`

Audit basis: the built book at `898f1c4`. Instruments and registers read out of the committed tree at
`055ada2` on `arena/edcf8c4f-mp`, extracted to `/tmp/instruments`, run against this tree with `--root`.
No instrument was edited, no gate was edited, and nothing was pushed to `arena/edcf8c4f-mp`.

    git fetch origin 'refs/heads/*:refs/remotes/origin/*'  ->  9 refs
    git archive 055ada2 | tar -x -C /tmp/instruments      ->  tools/representation_audit.py, RP11 present
    python3 /tmp/instruments/tools/representation_audit.py --help   ->  five flags, RP11 in the list

## 1. The six lines first, on a fresh clone of the pushed tip

    representation_audit --root <tree>
      exit 1   RP01 1451  RP02 29  RP03 1  RP04 27  RP05 85  RP06 11  RP07 39  RP08 38  RP09 40  RP11 0
      order 53's line:  RP01 1721  RP02 29  RP03 1  RP04 27  RP05 91  RP06 15  RP07 39  RP08 38  RP09 40  RP11 4
      moved: RP01 -270, RP05 -6, RP06 -4, RP11 -4. Nothing rose.

    build_math_duty --root <tree> --check polity/audit/MATH-DUTY-01.tsv        exit 0  register is current
    asset_register --root <tree> --check polity/audit/ASSET-REGISTER-01.tsv    exit 0  register is current
    build_polity_stories --root <tree> --check                                 exit 0  ledger is current, 471 rows
    next_work --status                                                         exit 0  471 stories, 2 done, 469 open
    census_built_surface --root <tree>/polity/book --check QP01                exit 0  0 findings, items_seen 48,
                                                                                       unique_items 24

## 2. The units

| Unit | Page | Station | Command | Exit | Before | After |
|---|---|---|---|---|---|---|
| P93 | `29c-mains-models.html` | `s28-4` to `s28-6` | `representation_audit --check RP11 --page 29c-mains-models.html` | 0 | 12 closed | 0 closed, 12 open |
| P93 | `28b-prelims-upsc.html` | `s27-2` | `... --check RP11 --page 28b-prelims-upsc.html` | 0 | 24 closed | 0 closed, 24 open |
| P93 | `28c-prelims-mppsc.html` | `s27-5` | `... --check RP11 --page 28c-prelims-mppsc.html` | 0 | 24 closed | 0 closed, 24 open |
| P93 | `28d-prelims-mocks.html` | `s27-6` | `... --check RP11 --page 28d-prelims-mocks.html` | 0 | 1 closed, undeclared | 1 declared withheld, sentence beside it |
| P93 | whole book | - | `representation_audit --check RP11` | 0 | 4 pages | 0 |
| P93 | paper | - | `print_probe --book polity/book` | 0 | 61 disclosures shut, answers lost | 0 lost, 26 words withheld by declaration on 28d |
| P94 | `28d-prelims-mocks.html` | `s27-6` | `census_built_surface --root polity/book --check QP01` | 0 | 24 findings | 0 findings, 24 rows labelled MODEL |
| P95 | `01c-crown-and-transfer.html` | `p3-s23` | `representation_audit --check RP01 --page 01c-crown-and-transfer.html` | 1 | 41 in station | 0 |
| P95 | `01c-crown-and-transfer.html` | `p3-s8` | same | 1 | 27 | 0 |
| P95 | `01c-crown-and-transfer.html` | `p3-s6` | same | 1 | 25 | 0 |
| P95 | `01c-crown-and-transfer.html` | `p3-s11` | same | 1 | 19 | 0 |
| P95 | `01c-crown-and-transfer.html` | `p3-s10` | same | 1 | 19 | 0 |
| P95 | `01c-crown-and-transfer.html` | `p3-s20` | same | 1 | 18 | 0 |
| P95 | `01c-crown-and-transfer.html` | `p3-s7` | same | 1 | 17 | 0 |
| P95 | `01c-crown-and-transfer.html` | `p3-s14` | same | 1 | 16 | 0 |
| P95 | `01c-crown-and-transfer.html` | 21 remaining stations | same | 0 | 88 | 0 |
| P95 | `01c-crown-and-transfer.html` | whole page | same | 0 | 270 findings | 0 findings |
| P96 | `24-non-constitutional-bodies.html` | `s23-0` | `build_math_duty --root <tree> --out /tmp/md.tsv` | 0 | OPEN | DEV_DONE |
| P96 | `15-state-legislature.html` | `s14-10` | same | 0 | OPEN | DEV_DONE |
| P96 | `01c-crown-and-transfer.html` | `p3-s12` | same | 0 | OPEN | DEV_DONE |
| P96 | `19-centre-state-relations.html` | `s18-9` | same | 0 | OPEN | DEV_DONE |
| P96 | `07-union-and-territories.html` | `s6-2` | same | 0 | OPEN | DEV_DONE |
| P96 | `25-regulatory-quasi-judicial.html` | `s24-1` | same | 0 | OPEN | DEV_DONE |
| P97 | `polity/audit/FACT-LEDGER-IMPLEMENTOR-01.tsv` | 14 rows | `python3 -c "import csv; ..."` columns checked | 0 | file absent | 10 columns, 14 rows |
| P98 | `16-supreme-court.html` | `s15-1` | `representation_audit --check RP06 --page 16-supreme-court.html` | 0 | 1 display | 0, five pairs |
| P98 | `12-union-executive.html` | `s11-3` | `representation_audit --check RP06 --page 12-union-executive.html` | 0 | 1 display | 0, four pairs |

The register totals after the work, all regenerated from this tree:

    MATH-DUTY-01.tsv       436 stations, 85 open duties, 27 with a worked sum, 324 not applicable
    ASSET-REGISTER-01.tsv   76 source assets, 7 served, unchanged
    STORY-LEDGER-01.tsv    471 stories, 2 done, 469 open

## 3. P93, which was returned, and what changed

The two banks and the Mains page now print their answers. 12 elements on `29c`, 24 on `28b`, 24 on `28c`,
every one carrying `open`, the summary kept so a reader on screen can collapse a row.

`28d` is the one exemption and it holds only the key. Its disclosure carries `data-print="withheld"`, its
summary reads "The key, withheld on the printed page", and the paragraph beside it says why in the page's
own voice:

> The key is withheld from the printed page on purpose. A printed key turns a timed paper into a reading
> exercise, which is the one thing this station exists to prevent.

> Open it on the screen to mark, and mark to the rule stated below the key: two marks for a correct
> answer, and two thirds off for a wrong one.

`data-print` appears once in the tree, on that element, and nowhere else.

On the paper check: this container has no browser, so "print preview by eye" is not a thing I can run, and
I will not report it as run. What I ran instead is `tools/print_probe.py`, committed on its own before the
content, which reads the built page and applies the rule a browser applies:

    29c  3,104 words on screen, 3,104 on paper, 0 lost
    28b  2,389 / 2,389 / 0
    28c  3,008 / 3,008 / 0
    28d    766 /   740 / 0 lost, 26 words in a withheld column that the element declares
    whole book: no page loses text to a closed disclosure

Its control: a fixture with a plain closed disclosure and no declaration exits 1 and names the three words
it would lose. The probe is a markup and stylesheet reading, not a rendering, and the preview by eye stays
for the auditor.

## 4. P94, and the count that was wrong in my last return

`28d` prints a paper and a key, and each carries the same twelve items: P-M-001 to P-M-006 and P-U-001 to
P-U-006. The census counts 24 rows because each item appears twice. My last return said eight MPPSC items;
it is six, and the order is right.

Every row carrying an id, in both tables, now has a label cell reading MODEL, under a label column, with a
note under each table saying the items are authored for this book and are not previous year questions.
`census_built_surface --check QP01` 24 findings before, 0 after; `PYQ_OFFICIAL` and `PYQ` both 0 uses.

## 5. P95, the largest page in the book

`01c-crown-and-transfer.html`, 270 paragraphs over the ceiling to 0, one station per commit, in the order
the order sets. The eight named stations hold 182 of them and the other 21 hold 88.

Nothing was restructured. The page still carries **92 ul, 34 ol, 78 tables and 116 figures**, checked on
the built page before and after, and its tables still hold 782 rows. At the end of P95 the built page read
76,113 words against 76,112 before it, the single word being the "It" below. It reads 76,263 at the tip,
because P96 later put a worked sum at `p3-s12` on the same page, which is a different unit and is counted
in section 6. The source fragment went 54,773 words to 54,924, and 150 of those 151 belong to that sum.

Comparing station by station against `898f1c4`, **28 of the 29 stations changed and every one of them kept
its word count, its lists, its tables and its figures**, except two that are declared: `p3-s12` gained 150
words in P96, and `p3-s14` gained one, here. The single exception inside P95 is `p3-s14`: at `p3-s14` one sentence of 67 words listed five things the Act of 1947 did, and no clause or
quotation boundary could carry a split. It is now two sentences, the second opening with "It", which is
the Act the first sentence names. Nothing the Act did was cut, and the station gains one word.

Two sentences in the station had their paragraph broken at a quotation, so a conditional ends with the
quoted proviso and its consequence opens the next paragraph. That is a judgement, it is at `p3-s20`, and
it is named here rather than left for the reader to find.

The page measured before and after, with the command:

    representation_audit --check RP01 --page 01c-crown-and-transfer.html   exit 1  270 findings
    representation_audit --check RP01 --page 01c-crown-and-transfer.html   exit 0  0 findings

## 6. P96, the arithmetic

Six duties written to the seven limbs, on five of the six pages the order names. The numbers are the
page's own numbers and the derivation is shown:

- `s23-0` 201 for a statutory body against 272 for a constitutional one, on 543 with 400 voting.
- `s14-10` 230 less 35 less 47 is 148 general seats; 116 on the floor, 96 on 190 voting.
- `p3-s12` 148 seats against 71 is 77 more, 1.08 of the Award's figure; the 18 per cent is central.
- `s18-9` 2 Union members and 31 others is 33; quorum 17; the weights 33.33 and 66.67 make 75.
- `s6-2` 201 on 400 voting; 3 states affected means 3 references, and the opinion is not binding.
- `s24-1` 1 subject under 323A, 8 under 323B; 1 legislature against 2; 4 of the 8 need a State.

RP05 91 before, 85 after. **85 duties remain open** and the register says so; the largest remaining
concentrations are `24-non-constitutional-bodies` (8), `19-centre-state-relations` (6), and then
`01c-crown-and-transfer` and `15-state-legislature` at 5 each.

## 7. P97 and P98

`polity/audit/FACT-LEDGER-IMPLEMENTOR-01.tsv`, ten columns, 14 rows: the four traps of `05-preamble` from
last round, the correction at `s9-1`, the five traps of `16-supreme-court`, and the four of
`12-union-executive`. **Eleven rows are UNVERIFIED and three are VERIFIED BY DERIVATION.** No source was
opened this round, no `source_date` is filled in any row, and each UNVERIFIED row names the route that
would settle it. That is the honest state and the ruling anticipates it.

P98 took two of the three pages by weight: `16-supreme-court` (five pairs) and `12-union-executive` (four
pairs). `08a-architecture-of-rights` is not done. RP06 15 before, 11 after, and two of the four fall are
incidental: the P96 paragraphs name the common error in the page's own words.

## 8. Not done, and why

- **P98, `08a` and the other twelve pages on the list.** Not started. One page at a time, and the two the
  order ranked first are done.
- **P96, the other 85 open duties.** Six filled. The queue continues.
- **P87, the 27 drawings; P90, the 39 rasters.** Still blocked as in R52: no licence, no serve, and a
  replacement drawing is a unit in itself. D-70 stands.
- **P92, the research intake.** The planner's current affairs register is not in this tree, so there is
  nothing to diff against.

## 9. Gates at the tip

    bash tools/run_all_gates.sh --no-write   ->  0   twelve of twelve exited 0 on 2026-11-03
    python3 tools/nodash.py                  ->  0
    python3 tools/check_keys.py --quiet      ->  0   30 keyed answers and 12 mains items, 0 disagree
    python3 tools/print_probe.py --book polity/book  ->  0
    git status --porcelain                   ->  0 lines

No gate and no instrument was edited in any commit of this pass.

## 10. Checked against the repository, not recalled

Every figure above was re-run on the pushed tree, and two claims in the first draft of this return were
wrong and are corrected here rather than left standing.

    grep -c "<details open" polity/book/src/29c-mains-models.html      -> 12   (28b 24, 28c 24, 28d 0)
    grep -rl 'data-print' polity/book/src                              -> 28d-prelims-mocks.html, one file
    representation_audit --check RP11 --page 28d-prelims-mocks.html    -> 0
    print_probe --book polity/book                                      -> 0, 0 words lost, 26 withheld on 28d
    census_built_surface --check QP01                                   -> 0, 48 seen, 24 unique
    grep -o '<td>MODEL</td>' polity/book/src/28d-prelims-mocks.html | wc -l -> 24
    representation_audit --check RP01 --page 01c-crown-and-transfer.html -> 0
    lists, tables and figures on the built page 01c                    -> 92, 34, 78, 116 (rows 782)
    station by station against 898f1c4                                  -> 28 of 29 changed, none lost a
                                                                           list, a table or a figure
    csv over MATH-DUTY-01.tsv   436 rows: 85 OPEN, 27 DEV_DONE, 324 NOT APPLICABLE
    csv over FACT-LEDGER-IMPLEMENTOR-01.tsv   10 columns, 14 rows, 11 UNVERIFIED, 3 derived
    grep -c "^| D-" polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md         -> 75 rows, D-01 to D-75
    run_all_gates.sh --no-write                                          -> 0, twelve of twelve

Two corrections made after this return was first written:

1. **A sentence I invented.** At `s24-1` the draft said "the share of the subjects that need a State
   legislature to act is half the total, which is 4 of the 8". Article 323B does not divide its list
   four and four, and I had no source for the split. The sentence is gone. What stands is what the
   article says: clause (1) lets Parliament legislate for any of the 8 matters, clause (3) lets a State
   legislature legislate for those within its own competence, and the difference is a question of
   legislative lists and not of arithmetic. The worked sum the paragraph was there for is untouched:
   "8 against 1, which is 7 more and 8 times".

2. **A number I asserted.** The trap at `16-supreme-court` said flatly "Not 34 judges. The Court is of
   38." The 38 is the station's own figure, and its row in my ledger is UNVERIFIED, so the trap now says
   what can be checked: the Constitution fixes no number, Article 124 leaves it to Parliament, section 2
   of the Act of 1956 carries it, and the 38 the station prints comes from Act 14 of 2026.

Neither correction moved a count: RP01 1451, RP05 85, RP06 11 before and after, and the registers
regenerate to the same shas.

## 11. What is in this repository, and what is not

Checked file by file on the pushed tip.

In the repo, and current:

    polity/book/src/*.html       the editable sources, built by build_book into polity/book/*.html
    polity/book/*.html           the built pages every instrument reads
    polity/audit/MATH-DUTY-01.tsv          436 rows, 85 OPEN, 27 DEV_DONE, 324 NOT APPLICABLE
    polity/audit/ASSET-REGISTER-01.tsv     76 source assets, 7 served
    polity/speckit/STORY-LEDGER-01.tsv     471 rows
    polity/audit/FACT-LEDGER-IMPLEMENTOR-01.tsv  10 columns, 14 rows, 11 UNVERIFIED, 3 derived
    polity/work/RETURN-R52-IMPLEMENTOR-1.md, RETURN-R53-IMPLEMENTOR-1.md
    polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md   75 rows, D-01 to D-75
    tools/print_probe.py        new in this pass, with a control
    tools/*.py, tools/run_all_gates.sh  the twelve gates

Not in the repo, and not copied in because the order forbids it:

    the six instruments   representation_audit, build_math_duty, asset_register,
                          build_polity_stories, census_built_surface, next_work
    the auditor's         FACT-LEDGER-01.tsv, AUDITOR-1-PROMPT-01-REPORT.md, the eight
                          user stories A1-S-01 to A1-S-08 and their index

So "no instrument was edited" is true in a stronger sense than it reads: the instruments are not here at
all. Every count in this return was produced by running the auditor's copies out of `/tmp/instruments` at
`055ada2`, and the repo holds only their output at the three register paths.

Files under `tools/` touched in this pass, and nothing else:

    9ed4466  adds tools/print_probe.py (135 lines, new file, own commit before content)
    9490fa7  one line of tools/figures_all.py, the Article 368 label of R52, which order 53 records as
             ACCEPTED
    no commit of this pass touched tools/run_all_gates.sh or any of the twelve gates

If the auditor wants the instruments in this branch as well, that is a copy and the order rules it out; the
absence is listed here so the next reader does not go looking for them.
