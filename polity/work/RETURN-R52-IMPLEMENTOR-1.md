# Return, order 52. Implementor 1, branch `arena/fee670f7-mp`

Audit basis: the built book at `d3d5d79`. Instruments read out of the committed tree at `ff39be7` on
`arena/edcf8c4f-mp`, extracted to `/tmp/instruments`, run against this tree with `--root`. No instrument
was edited, no ledger row was edited, and nothing was pushed to `arena/edcf8c4f-mp`.

    git fetch origin 'refs/heads/*:refs/remotes/origin/*'   ->  9 refs
    git archive ff39be7 | tar -x -C /tmp/instruments       ->  tools/representation_audit.py present
    git log --oneline -1 at the start                      ->  d3d5d79

## 1. The four lines first

    representation_audit --root <tree>
      exit 1   RP01 1721  RP02 29  RP03 1  RP04 27  RP05 91  RP06 15  RP07 39  RP08 38  RP09 40
      before:  RP01 2032  RP02 29  RP03 1  RP04 27  RP05 98  RP06 17  RP07 39  RP08 42  RP09 40
      moved:   RP01 -311, RP05 -7, RP06 -2, RP08 -4. No check moved upward.

    build_math_duty --root <tree> --check polity/audit/MATH-DUTY-01.tsv
      exit 0   register is current

    asset_register --root <tree> --check polity/audit/ASSET-REGISTER-01.tsv
      exit 0   register is current

    build_polity_stories --root <tree> --check
      exit 0   ledger is current, 484 rows

The fourth command as the order prints it, `--check polity/speckit/STORY-LEDGER-01.tsv`, exits 2:
`unrecognized arguments`. That builder's `--check` takes no path. The command above is the one that
runs, and D-71 records the difference.

    next_work --ledger polity/speckit/STORY-LEDGER-01.tsv --status
      484 stories, 2 done, 482 open

## 2. The units

| Unit | Story / row | Page | Station | Command | Exit | Before | After |
|---|---|---|---|---|---|---|---|
| P84 | FACT-LEDGER F-001 | `10-amendment-basic-structure.html` | `s9-1` | `grep -c "two thirds of those voting" tools/figures_all.py` | 0 | 1 | 0 |
| P85 | RP01 | `24-non-constitutional-bodies.html` | all | `representation_audit --check RP01 --page 24-...` | 0 | 124 | 0 |
| P85 | RP01 | `19-centre-state-relations.html` | all | `representation_audit --check RP01 --page 19-...` | 0 | 95 | 0 |
| P85 | RP01 | `12-union-executive.html` | all | `representation_audit --check RP01 --page 12-...` | 0 | 92 | 0 |
| P86 | MATH-DUTY `OPEN` | `10-amendment-basic-structure.html` | `s9-1` | `build_math_duty --root <tree> --out /tmp/md.tsv` | 0 | OPEN | DEV_DONE |
| P86 | MATH-DUTY `OPEN` | `10-amendment-basic-structure.html` | `s9-2` | same | 0 | OPEN | DEV_DONE |
| P86 | MATH-DUTY `OPEN` | `13-union-legislature.html` | `s12-6` | same | 0 | OPEN | DEV_DONE |
| P86 | MATH-DUTY `OPEN` | `19-centre-state-relations.html` | `s18-8` | same | 0 | OPEN | DEV_DONE |
| P86 | MATH-DUTY `OPEN` | `19-centre-state-relations.html` | `s18-12` | same | 0 | OPEN | DEV_DONE |
| P88 | RP08 | `28b-prelims-upsc.html` | `s27-2` | `representation_audit --check RP08 --page 28b-...` | 0 | 1 display | 0 |
| P88 | RP08 | `28c-prelims-mppsc.html` | `s27-5` | `representation_audit --check RP08 --page 28c-...` | 0 | 1 display | 0 |
| P88 | RP08 | `28d-prelims-mocks.html` | `s27-6` | `representation_audit --check RP08 --page 28d-...` | 0 | 1 display | 0 |
| P88 | RP08 | `29c-mains-models.html` | `s28-4` to `s28-6` | `representation_audit --check RP08 --page 29c-...` | 0 | 1 display | 0, 12 details |
| P91 | labels | `28b-prelims-upsc.html` | `s27-2` | `grep -c ">MODEL<" polity/book/src/28b-prelims-upsc.html` | 0 | 0 | 13 |
| P91 | labels | `28c-prelims-mppsc.html` | `s27-5` | `grep -c ">MODEL<" polity/book/src/28c-prelims-mppsc.html` | 0 | 0 | 13 |
| P86 | MATH-DUTY `OPEN` | `18-emergency.html` | `s17-6` | `build_math_duty --root <tree> --out /tmp/md2.tsv` | 0 | OPEN | DEV_DONE |
| P86 | MATH-DUTY `OPEN` | `13-union-legislature.html` | `s12-4` | same | 0 | OPEN | DEV_DONE |
| P89 | RP06 | `05-preamble.html` | `s4-8` | `representation_audit --check RP06 --page 05-preamble.html` | 0 | 1 display | 0, four pairs |

Register totals after the work, all three regenerated from this tree and committed at the paths the
checks read:

    MATH-DUTY-01.tsv       436 stations, 93 open duties, 18 with a worked sum, 325 not applicable
    ASSET-REGISTER-01.tsv   76 source assets, 7 served
    STORY-LEDGER-01.tsv    484 stories, 2 done, 482 open

## 3. What each unit did to the text

**P84.** F-001 named a wrong figure label, not the prose. The drawing `ch10-routes` read "a majority of
the House and two thirds of those voting" where Article 368(2) says a majority of the total membership
and two thirds of the members present and voting. The label was corrected and nothing else was touched.
The order's verification command for this row, `--check RP04 --page 10-amendment-basic-structure.html`,
reads 0 findings before and after, because RP04 measures drawings with no article and fewer than two
numerals. D-69 records that and gives the check that does measure it: a text search, 1 before, 0 after.

**P85.** The three worst pages, split at boundaries that already stood in the text. Reader visible words
are unchanged on all three: 12002, 14058, 9280. No word sequence was deleted, checked with `difflib`
against the pre-edit files, zero losing operations. Where a cut fell inside a quotation the quote is
closed and reopened, and one 54 word statutory quotation at `s11-3` became a blockquote rather than
being broken mid clause. That blockquote is the whole of the 0.6 per cent fall in the instrument's
paragraph count on page 12, inside the five per cent the order allows.

**P86.** Five stations now carry the seven columns the duty names, in the station and not in a chapter
card: the rule in words, the symbols, the derivation, the worked example, the examination use, the limit
and the common error. Majority stations first, then the money share on page 19.

**P88.** The reasoning of each authored item is in a native `details` row: 24 rows on 28b and 24 on 28c.
The question, the four options and the key stay printed. No hover, no tooltip, no slider, no script.

## 4. What was not done, and why

These are logged as blockers in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`, one line each, and none
of them stopped the pass.

- **P87, the drawings that could be moved, 27 findings.** Not started. A replacement drawing carries the
  article, two numerals with their base, the actors, the caption and the alt text, and eighteen of the
  findings are a label set reused verbatim across `01a` and `01c`. Writing one replacement is a unit in
  itself and a wrong one would be worse than the finding.
- **P89, the traps, 15 findings remain.** One page is done, `05-preamble.html`, four pairs, each sourced
  to an article, a case or an amendment the page already cites. The remaining pages need the same
  treatment one at a time. The order also asks for a fact ledger row per trap, and `FACT-LEDGER-01.tsv`
  is one of the nine instruments: I may run it and may not edit it. The traps therefore carry their
  sources in the page, in the page's own Sources line, and D-72 asks the auditor to open the ledger rows.
- **P90, the rasters, 39 findings.** Not started, and it cannot be: the register lists 21 stock files
  with licence UNKNOWN and 48 generated files unserved. NO LICENCE, NO SERVE leaves nothing servable.
- **P91, the examination labels, done on the two keyed banks.** 24 rows labelled MODEL, a label column
  beside the item, and a note under each bank saying what MODEL means. The eight MPPSC mock items on 28d
  print no key and are left unlabelled until a row can say what they are; none is labelled PYQ, because
  none is one. The twelve facsimile answers are described in their summary line as transcribed and
  typeset, never as original handwritten answers.
- **P92, the research intake and the current affairs reconciliation.** Not started. The planner's
  current affairs register is not in this tree, so there is nothing to diff against yet.
- **P86, the remaining 93 open duties.** Five were filled this pass. The other 93 keep their rows and
  their reasons; the queue continues at `next_work`.

## 5. Gates at the end of the pass

    bash tools/run_all_gates.sh --no-write   ->  0   twelve of twelve exited 0 on 2026-11-03
    python3 tools/nodash.py                  ->  0   no dashes on the served surfaces
    python3 tools/check_keys.py --quiet      ->  0   30 keyed answers and 12 mains items, 0 disagree
    python3 tools/check_parity.py            ->  0   7 rules, 0 findings
    git status --porcelain                   ->  0 lines

The twelve gates were not edited in any commit of this pass. The five content commits name the unit each
one closes.
