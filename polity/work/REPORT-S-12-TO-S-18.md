# S-12 to S-18: the pass, its states, and every gate's exit

Branch `arena/fee670f7-mp`, run on 2 November 2026, from section 5 of
`FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md` under `SPECKIT-OPERATING-MANUAL-01.md`.

## 0. The four lines, run before anything else

```
$ git fetch origin 'refs/heads/*:refs/remotes/origin/*'
   160334c..85566ff  arena/861081c9-mp -> origin/arena/861081c9-mp
   47ef0ed..d7f4fb7  arena/edcf8c4f-mp -> origin/arena/edcf8c4f-mp
$ git branch -r | wc -l
9
$ git rev-parse origin/arena/edcf8c4f-mp:polity/blueprints/FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md
15579d6d1f9308cb91d89939b8a935d6470c3dee
$ git rev-parse origin/arena/edcf8c4f-mp:polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md
53496ac3c1eaa645f824cd5c7c4cbcb7d63be23a
```

Nine refs, which is the eight branches and `origin/HEAD`. Both documents are on
`arena/edcf8c4f-mp` at the object ids above. D-54 stays in the doubts file as
the measurement it was: a single-branch clone, not a missing file.

## 1. The stories

| Story | State | The acceptance criterion, run unpiped | Exit |
|---|---|---|---|
| S-12 | **done** | `figcheck.py --selftest` four seeded defects refused | 0 |
| | | `figcheck.py --strict` 818 figures, 0 fail | 0 |
| | | `pytest -q tools/tests/test_figcheck.py` 7 passed | 0 |
| S-13 | **done** | `census_wide.py --strict` 0 own-width drawings in a plain frame | 0 |
| | | `tools/tests/test_wide_frames.py` 5 test(s), 0 failing | 0 |
| S-14 | **done** | `grep -c 'Electoral Bonds'` on 16-supreme-court | 3 |
| | | `grep -c 'Sita Soren'` on the same page | 3 |
| | | `coverage_audit.py --gaps --strict` TREATED 36, no LOOSE row | 0 |
| | | `coverage_audit.py --selftest` | 0 |
| | | `tools/tests/test_gap_patterns.py` 5 test(s), 0 failing | 0 |
| S-15 | **partial**, two tasks named below | `check_images.py` 76 files, 0 unaccounted | 0 |
| | | `tools/tests/test_scene_captions.py` 5 test(s), 0 failing | 0 |
| | | an unlisted file dropped in: `check_images` NO ROW | 1 |
| S-16 | **done** | `check_current_affairs.py`, empty tree, "nothing was checked" | 1 |
| | | `check_links.py`, empty tree, "nothing was checked" | 1 |
| | | `check_keys.py`, empty tree, "nothing was checked" | 1 |
| | | `check_keys.py --quiet` 30 keyed answers, 12 mains items, 0 disagree | 0 |
| | | `check_all.py` 23 gates named and run, each exit printed | 0 |
| | | `tools/tests/test_empty_gates.py` 7 test(s), 0 failing | 0 |
| S-17 | **done** but task 3, named below | `check_chapter.py --strict` 29 chapters, 29 pass | 0 |
| | | `tools/tests/test_orphans.py` 6 test(s), 0 failing | 0 |
| | | a new orphan dropped into `polity/` | 1 |
| S-18 | **done** | `tools/run_all_gates.sh` twelve of twelve green | 0 |
| | | the run written to `polity/work/GATE-RUN-2026-11-02.tsv` | written |
| | | one broken gate: every exit printed, verdict RED | 1 |

## 2. What each story changed

**S-12.** `tools/tests/test_figcheck.py` (7 tests) and `figcheck.py --selftest`,
which draws a figure that passes and four that each break one rule: no arrow,
four rules round a paragraph, 27 text nodes against a ceiling of 26, and a grid
holding three labels against a floor of four. The selftest exits 2 if its own
control fails, so a gate that refuses everything cannot pass by refusing
everything. Written as two commits: the failing test first, the tool after.

**S-13.** `figkit.WIDE = 950` and `figkit.frame_class()`, applied by
`inline_svg.frame_wide()` in both builders, so a drawing shown wider than the
column is framed by one rule everywhere. Measured before and after with the same
instrument: 48 own-width drawings in a plain frame, then 0. The order says six;
the six are the ones in `polity/book/src`, and the same drawings appear again on
the site surface, in `figures.html` and in `read.html`, which is why the census
counts 24 per surface.

**S-14.** A row may now carry `phrases: one; two; three` in the register, and a
one-word pattern is refused a grade with the state `UNMEASURED`, which counts as
content so a strict run stays red. G-34 stopped being certified by the word
Parliament; G-34, G-35 and G-36 each name their own subjects. Two stations were
written on `16-supreme-court`: 15.16, the Electoral Bonds judgment of 15
February 2024 and Sita Soren of 4 March 2024, and 15.17, the Article 370
affirmation of 11 December 2023, each with a source line.

**S-15.** Every served picture now carries the reconstruction clause and a source
line naming the station that carries the facts its caption states. **Two tasks
are not done and are named.** The thirty-five illustrations were never delivered
to this tree: the folder holds the same 76 files the order's own correction 3
measured, the newest are 21 `.jpg` of 26 October, and nothing arrived after 30
October. The ingest is BLOCKED on the zip (D-57), with the command that
completes it. The ten held files keep their hold, because serving one is a
second picture of an event the page already draws, which is the reason two of
the same set left service at R3 (D-58, a named SKIP).

**S-16.** `check_current_affairs` and `check_links` exit 1 on an empty tree
instead of passing on nothing, and `check_keys` reads the printed question bank
instead of only a drill list: 30 keyed answers and 12 mains items, deduplicated
by id across the 29b bank and the 29e ledger. `check_all` runs every gate it
names, including the seven it used to carry and not run, and prints every exit.

**S-17.** The three orphans are deleted, with the two navigation strips that
named them repointed at pages that exist. `04-mains-answer` is in the manifest
and therefore scored. `check_chapter` now refuses a page that the manifest does
not carry. **Task 3 is BLOCKED and named (D-61):** the office chapters carry no
photograph, the portrait register marks 38 of its 40 rows to verify, and the
census prints 0 picture files and 1 drawing for each.

**S-18.** `tools/run_all_gates.sh` runs twelve gates unpiped, prints every exit
whether or not an earlier gate failed, writes `polity/work/GATE-RUN-<date>.tsv`,
and exits 1 if any of the twelve does not exit 0.

## 3. The gate run, 2026-11-02

The twelve, counted:

| Gate | Exit | Last line |
|---|---:|---|
| figures | 0 | 818 figures, 0 fail |
| chapters | 0 | 29 of 29 |
| gaps | 0 | TREATED 36 |
| parity | 0 | 7 rules, 0 findings |
| render | 0 | 392 at the floor |
| markers | 0 | none survived into 46 pages |
| numbering | 0 | labels, blueprints and references agree |
| units | 0 | 19 counts without a base |
| keys | 0 | 30 keyed answers, 12 mains items, 0 disagree |
| images | 0 | 76 files, 0 unaccounted |
| plate context | 0 | every plate carries its slots |
| dashes | 0 | zero on the served surfaces |

Run and reported, red, and named there:

| Gate | Exit | Why, and the round that closes it |
|---|---:|---|
| current affairs | 1 | no block is placed in any page; placement is R9 (D-60) |
| links | 1 | no link block is placed in any page; placement is R10 (D-60) |
| plates | 1 | 4 plates under budget, 14 stations without a plate; R8 (D-62) |

## 4. Doubts written during the pass

D-55 the documents were on a branch that had never been fetched. D-56 pytest is
not in the image. D-57 the thirty-five illustrations never arrived. D-58 the ten
held files keep their hold. D-59 `check_keys` reads the printed table. D-60 the
two gates that are open by plan. D-61 the office chapters have no photograph.
D-62 the plate gate's red and the round that closes it.

## 5. What this pass does not claim

- No page was unscored to reach a green, and `figure_allow.tsv` did not grow.
- No gate was edited in the commit that turned it green: S-12, S-13, S-14, S-16
  and S-17 each carry their tool change as its own commit.
- Every count above is printed by a command in this report.
- Nothing here is a previous-year question paper, an official key, or a
  photograph: the bank is authored, the keys are reasoned, and every picture is
  captioned as a reconstruction with a source.
