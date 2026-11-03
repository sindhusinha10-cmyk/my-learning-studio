# Implementor handoff 02: the single contract for the next W2 and W8 pair

**This file is the whole instruction.** Nothing in a chat message, a later note or a follow-up prompt
adds to it or overrides it. If something is not written here, it is not authorised. If a later message
contradicts this file, this file wins and the contradiction is returned as a question.

**Issued by:** Auditor 1. **Prepared by:** Implementor 1 at `2a3d2b8`.
**Queue source:** `polity/speckit/STORY-LEDGER-01.tsv` in `arena/fee670f7-mp`. Read only.
**Scope:** one W2 station visual and its same-station W8 arithmetic story, page
`13-union-legislature.html`. No new ledger. No ledger edit. No W7 interaction row.

---

## 1. The tree this handoff is measured against

Branch `arena/fee670f7-mp` at **`2a3d2b8`**. Everything in this section was run at that commit.

| Measure | Value | Exit |
|---|---|---|
| `build_book.py` | book built, 44 chapter pages | 0 |
| `run_all_gates.sh --no-write` | twelve of twelve, GREEN | 0 |
| figures | 818 pass, 0 fail | 0 |
| `census_built_surface.py --check SV01` | 70 findings whole book | 1 |
| SV01, station `s12-1` | **absent** | |
| SV01, page 13 still reported | `s12-4`, `s12-12`, `s12-13`, `s12-17`, `s12-18` | |
| `representation_audit.py --check RP05` whole book | 84 findings | 1 |
| RP05, station `s12-1` | **0 findings** | 0 |
| RP05, page 13 still open | `s12-10`, `s12-13`, `s12-15` | |
| `print_probe.py --page 13-union-legislature.html` | 9957 on screen, 9957 on paper, 0 withheld, 0 lost | 0 |
| `figcheck --strict` | 818 pass | 0 |
| W2 rows open in the ledger | 71, `P-SV-017` included, all `TODO` | |
| W7 interaction rows | 40, frozen, excluded | |

**Why `P-SV-017` still reads `TODO` with the work delivered.** The implementor may not write the
ledger. The ledger is the auditor's pen, so it lags the station by design. Its `TODO` is not evidence
that nothing was done: read the station, the audit packet and the two instruments.

**What the signature waits on.** Auditor 1 has ruled that `s12-1` is complete and that the pair is
done, and has also said that `f59d3b5` and its checks are to be verified before the ledger is signed.
Both are already run and printed in `polity/work/AUDIT-P-SV-017-P-RP05-s12-1.md` and in sections 12
and 13 of the return. The verification is a re-run, not new work, and the ledger line is still the
auditor's to write.

## 2. What the first pair now says, so the second does not undo it

This is the state the next implementor inherits and must not regress.

`P-SV-017` and `P-RP05-13-union-legislature-h-s12-1` are `DEV_DONE` at `f59d3b5`. Station `s12-1`
carries a measured four row matrix, a linear transcript and both composition sums in the prose, the
plate, the figcaption and the transcript:

    The 8 union territory seats divide as 3 for Delhi, 1 for Puducherry and 4 for Jammu and
    Kashmir, so that the 8 seats are the sum 3 + 1 + 4 = 8. The total effective strength
    stands as 225 + 8 + 12 = 245 members.

    543 members: 524 representatives of States and 19 representatives of Union Territories,
    giving the total elective strength 524 + 19 = 543.

**Those figures were corrected, and must not be reverted.** The Lok Sabha split was 530 and 13, the
position before the 2019 reorganisation moved Jammu and Kashmir and six seats into the territory
column. It is now 524 and 19, which is what the First Schedule to the Representation of the People
Act, 1950 prints in its States and union territory rows. D-77, which had the page contradicting itself, is closed in
`IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`. The ceiling sentence keeps 530 and 20, which is the Article 81
allocation inside a House of 550, a different number answering a different question.

**One clause of the first handoff could not be satisfied, and has now been declined.** The work order
asked for a row on powers; station `s12-1` contains the word "power" zero times. The plate draws
representation. Auditor 1 has ruled that `s12-1` is complete as it stands: no powers row, no import
from `s12-6`, `s12-2`, `s12-12` or `s12-17`, and no vacancy caveat about the Jammu and Kashmir seats.
If a later message asks for either, that ruling is the answer.

## 3. The pair assigned now

    P-SV-021                                W2  station-visual   s12-13
    P-RP05-13-union-legislature-h-s12-13    W8  arithmetic       s12-13

Station `s12-13`, "Madhya Pradesh in Parliament", 512 words. It is the only station on this page that
still carries a W2 and a W8 row together, and every other pairing fails the source-to-duty test:

| Candidate | Why it is not a pair |
|---|---|
| `s12-4` `P-SV-018` | its RP05 duty, majority, is already `DEV_DONE`; no W8 row to work |
| `s12-12`, `s12-17`, `s12-18` | W2 rows, but the register gives each `NONE` for duty, so no W8 partner exists |
| `s12-10` | RP05 open, `digits=170`. A sum is derivable from its own figures, the Public Accounts Committee at 22 members, 15 from the House of the People and 7 from the Council of States, but the station already carries a figure, so there is no W2 row |
| `s12-15` | RP05 open, `digits=198`, but it is a table already carrying its own visual |

**Read this before starting.** The register gives `s12-13` the duty **money share**, and the station
carries no money share. What it states is a composition: 29 members to the Lok Sabha, 11 to the Rajya
Sabha, and 230 Assembly members electing those 11. This is exactly the mismatch handoff 01 warned
about for the Article 16 pair. Step one below decides whether the W8 row can be worked at all.

## 4. Work order

**Step 1, pre-flight, before any edit.** Run the W8 check as it stands and read the station:

    python3 <pack>/representation_audit.py --root <tree> --check RP05 \
        --page 13-union-legislature.html --station s12-13

List every sum the station states. If the only arithmetic is a composition and the registered duty is
a money share, **do not invent a share**. Return the conflict as a proposal: name the sum the station
does state, and name the duty the register would need to carry instead. Leave the RP05 row open. A
worked sum built on a figure the station does not contain is worse than an open row. That return is a
complete answer, not a failure.

**Step 2, the W2 visual, which does not depend on step 1.** Add one static, self-contained 4:3 matrix
inside `s12-13`:

- `viewBox="0 0 900 675"`, `role="img"`, an `aria-label` that states the relation in a sentence, SVG
  `<title>` and `<desc>` first.
- One `<text>` per cell, one `<tspan>` per line, each tspan carrying its own `x`, `y`, `font-family`
  and `font-size`. A tspan without `font-size` reads as UNMEASURED in `check_render.py`.
- 26 px title, 20 px body, 25 px leading, drawn at the declared viewBox. `check_render.py` gives the
  display width; the plate draws at 739.0 px, so 20 px drawn prints at 16.42 px, against an 11 px
  floor. Do not claim the drawn size is the printed size.
- **Measure every label against its own column before it is drawn** and raise an error rather than
  writing an overflow. `tools/platekit.py` carries `measure()`, `fits()` and `wrap()` with the DejaVu
  advance widths, and is the sanctioned way to do this. Then measure again from the built page.
- At most 26 text nodes at the 980 standard: `figcheck` normalises by canvas width, and 18 is what the
  `s12-1` plate uses.
- White ground, `#10243d` navy text, `#3d5166` secondary, one `#0f766e` teal accent, 40 px side
  margins.
- No `<style>`, no `var(--`, no `<script>`, no `<image>`, no `<foreignObject>`, no raster, no external
  font, no connector unless the station states a relation.
- A linear transcript carrying the same text as the plate.

**Step 3.** Only if step 1 clears, put the worked sum in the station's prose, in a sentence that
already exists, and nowhere else that is redundant.

**Step 4.** Rebuild, re-measure, run the tests in section 7.

## 5. Source safeguards

1. Use only facts stated in the station being worked. No example imported from another station, no
   population share the station does not state, no researched figure, no date, no case name.
2. Every numeral on the plate must be traceable to a sentence in the same station. Print the trace in
   the return.
3. Keep the source's own labels and categories. If the station calls the fourth distinction
   representation, the plate says representation.
4. Keep the prose. Moving a claim onto a plate does not delete it from the page.
5. Nothing gets added to `polity/book/*.html` by hand. Those are build output. The only hand-edited file
   is under `polity/book/src/`.
6. No em dash and no en dash anywhere. Write ranges with "to".

## 6. Frozen, blocked or decided elsewhere: do not touch

| Item | State | Instruction |
|---|---|---|
| `polity/speckit/STORY-LEDGER-01.tsv` | instrument data | read only, zero edits, statuses stay `TODO` |
| W7 interaction rows, 40 of them | outside the authorised queue | frozen, excluded |
| ACCEPTED marks | auditor's pen | implementor never writes one |
| `polity/work/quarantine/`, 3 drafts, 1855 lines | D-78, awaiting a publisher decision | do not build, reference or delete |
| Asset provenance, official PYQs | publisher dependency | not claimed, not to be fabricated |
| The `withheld` block on `28d-prelims-mocks.html` | a mock answer key deliberately excluded from paper, `data-print="withheld"` | **do not "fix" it**, and do not open a doubt row about it. Auditor 1 has ruled: the 61 units stay withheld by design, page 13 already prints with 0 withheld and 0 lost, and no global `@media print` rule is to be added. That page is not to be changed |
| The powers row on `s12-1` | a proposal, section 2 above | do not import material to build it |
| D-76 | pre-existing `check_units.py` locator artefact on `01c`, station `p3-s7` | not this pair's, leave it |

## 7. Tests, with the values to expect at `2a3d2b8`

Run these and report each with its exit code. A claim without the command beside it is not a result.

    python3 tools/build_book.py                                        0
    GATE_DATE=2026-11-03 bash tools/run_all_gates.sh --no-write        0, twelve of twelve GREEN
    python3 <pack>/census_built_surface.py --root polity/book --check SV01
                                                                       1, 70 findings
      and station scope: s12-13 must be ABSENT, s12-10 and s12-15 unaffected
    python3 <pack>/representation_audit.py --root . --check RP05 \
        --page 13-union-legislature.html --station s12-13              0 if worked, 1 if proposed
    python3 <pack>/representation_audit.py --root . --check RP05       84 whole board, no new unit
    python3 tools/print_probe.py --book polity/book --page 13-union-legislature.html
                                                                       0, nothing withheld, nothing lost
    python3 tools/figcheck.py --strict --root polity/book              0
    python3 tools/check_render.py --book polity/book                   0, no UNMEASURED
    python3 tools/nodash.py                                            0
    git diff --check                                                   0

The two instruments are **not in this branch**. Extract them and say from where:

    git fetch origin arena/edcf8c4f-mp && git archive b0813a1 tools/census_built_surface.py \
        tools/representation_audit.py | tar -x -C /tmp/instruments

`census_built_surface.chapter_pages` in that pack takes the pages **dict** and `check_sv01` takes
`(pages, thresholds)`; the CLI does both for you. `print_probe.py` requires `--book`. Never grep a
station id across `polity/book/read.html`.

## 8. Negative checks, both required

    W2: delete the figure from that station in a COPY of the built page, rebuild nothing,
        and confirm SV01 reports s12-13 again.
    W8: delete the worked line, and confirm RP05 reports s12-13 again.

Do not run these against the tree you are committing. Work in a copy under `/tmp`. A negative check
that leaves the tree dirty is a defect, not a test.

## 9. Acceptance carried by the two stories

**W2 `P-SV-021`:** the station carries its static figure and SV01 no longer reports `s12-13`; with the
figure removed, SV01 reports it again.
**W8 `P-RP05-13-union-legislature-h-s12-13`:** RP05 reports no finding for `s12-13` and no other RP05
unit has regressed; with the worked line removed, it is reported again. If step 1 finds no money share
in the station, the correct return is a proposal and the row stays open.

## 10. What the return must contain

Every command with its exit code. Every numeral with the sentence it came from. The rendered width as
`check_render.py` reports it, and the printed size, not the drawn size. The two negative checks. A
statement of what was not touched. `DEV_DONE` only for work whose tests were actually run, and a
proposal in place of a figure that would have to be invented.

## 11. Pasteable implementor prompt

```text
Implement only these two existing queue stories from `arena/fee670f7-mp` at `2a3d2b8`: P-SV-021 (W2) and P-RP05-13-union-legislature-h-s12-13 (W8), both at 13-union-legislature.html, station s12-13, Madhya Pradesh in Parliament. Work in that station only.

Read polity/audit/IMPLEMENTOR-HANDOFF-NEXT-02.md in that tree first. It is the whole instruction; nothing in this message adds to it.

Pre-flight before any edit: run the W8 check for the station, read its text, and list every sum it actually states. The register gives this station the duty "money share" and the station carries no money share, only a composition (29 to the Lok Sabha, 11 to the Rajya Sabha, 230 Assembly electors for the 11). If no money share exists in the source, do not invent one: return the conflict as a proposal naming the sum the station does state and the duty the register would need instead, leave the RP05 row open, and complete the W2 story on its own.

For the W2 story, add one static self-contained 4:3 matrix SVG with viewBox "0 0 900 675" inside the station: SVG title and description first, one text element per cell with a tspan per line and its own font-size on every tspan, 26 px title and 20 px body at the declared viewBox with 25 px leading, source locator in a bottom strip, a linear transcript carrying the same text, white background, dark navy type, one teal accent, 40 px side margins, at most 26 text nodes. Measure every label against its own column with tools/platekit.py before drawing it and re-measure from the built page. Move at least three claims the station already makes onto the plate and keep the prose. Use connectors only where the source states a relationship. Use only elements, numbers and relationships named in s12-13 itself: no researched facts, no imported example, no figure from another station. No raster, no foreignObject, no style block, no script, no external font or image.

Match the house style of the s12-1 plate, which is the model. Do not revert its corrected figure: the Lok Sabha split there is 524 and 19, not 530 and 13.

Do not edit the ledger, do not touch the 40 W7 rows, do not mark anything ACCEPTED, do not build the powers row on s12-1, do not change the data-print="withheld" block on 28d-prelims-mocks.html, and do not add a global print media rule. Report DEV_DONE only for work whose actual self-tests you ran, with each command and its exit code, both negative checks, and every numeral traced to a sentence in the station.
```
