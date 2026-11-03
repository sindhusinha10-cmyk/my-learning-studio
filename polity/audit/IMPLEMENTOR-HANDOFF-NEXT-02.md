# Implementor handoff: second validated W2 and W8 pair

**Queue source:** `polity/speckit/STORY-LEDGER-01.tsv` in `arena/fee670f7-mp` at `04273d9`. No new
ledger, no ledger edit, no W7 interaction row.
**Prepared by:** Implementor 1, after auditing the first pair. For Auditor 1 to issue.
**Scope:** one W2 station visual and its same-station W8 arithmetic story, page `13-union-legislature.html`.

## 1. Where the first pair stands

`P-SV-017` and `P-RP05-13-union-legislature-h-s12-1` are `DEV_DONE` at `a352ca8` and audited in
`polity/work/AUDIT-P-SV-017-P-RP05-s12-1.md`, where eleven of twelve criteria pass and the twelfth,
D-77, is a defect on another station of the same page. Nothing is marked ACCEPTED: only Auditor 1
signs, and the audit packet is the evidence base for that signature.

Measured at the submitted tip, so the next round starts from numbers and not adjectives:

| Measure | Value at `04273d9` |
|---|---|
| `run_all_gates.sh --no-write` | exit 0, twelve of twelve, GREEN |
| SV01, whole book | 70 findings, exit 1 |
| SV01, page 13 | five stations: `s12-4`, `s12-12`, `s12-17`, `s12-13`, `s12-18` |
| RP05, whole book | 84 findings |
| RP05, page 13 | three stations: `s12-10`, `s12-13`, `s12-15` |
| W7 interaction rows | frozen, 40, excluded |

## 2. The pair, and why this pair was chosen over the obvious one

**Assigned:**

    P-SV-021                          W2  station-visual   s12-13
    P-RP05-13-union-legislature-h-s12-13   W8  arithmetic   s12-13

Both are open in the ledger, both sit on `s12-13`, "Madhya Pradesh in Parliament", 499 words, and it is
the **only station on this page that still carries a W2 and a W8 row together**. Every other pairing on
the page fails the source-to-duty test that handoff 01 put in place:

| Candidate | Why it is not a pair |
|---|---|
| `s12-4` P-SV-018 | its RP05 duty, majority, is already `DEV_DONE`; no W8 row to work |
| `s12-12`, `s12-17`, `s12-18` | W2 rows, but the register gives each `NONE` for duty, so no W8 partner exists |
| `s12-10` | RP05 open on a genuine sum (the committees: 15 + 7 = 22), but it already carries a figure, so there is no W2 row |
| `s12-15` | RP05 open, and it is a table, already carrying its own visual |

**Read this before starting.** The register gives `s12-13` the duty **"money share"**, and the station
carries no money share. What it states is a composition: 29 members to the Lok Sabha, 11 to the Rajya
Sabha, and 230 Assembly members electing those 11. This is exactly the mismatch handoff 01 warned
about, where a station ID pairs a reservation paragraph with a Finance Commission duty.

So the work order below is in two steps, and step one decides whether step two exists.

## 3. Work order

1. **Pre-flight, before any edit.** Run the W8 check as it stands:

       python3 <pack>/representation_audit.py --root <tree> --check RP05 \
           --page 13-union-legislature.html --station s12-13

   Read the station's own text and list every sum it states. If the only arithmetic it carries is a
   composition, and the registered duty is a money share, **do not invent a share**: return the
   conflict as a proposal, naming the sum the station does state and the duty the register would need
   to carry instead, and leave the RP05 row open. A worked sum built on a figure the station does not
   contain is worse than an open row.

2. **The W2 visual, which is unaffected by step one.** Add one static, self-contained 4:3 matrix
   inside `s12-13`, `viewBox="0 0 900 675"`, title and desc first, 26 px title drawn, 20 px body drawn,
   white ground, navy type, one accent, source locator in a bottom strip, and a linear transcript. Use
   only what `s12-13` states: the state's 29 and 11, the 230 electors, the unicameral legislature and
   the three consequences the station draws from it, and the member's tools it names. No connector
   unless the station states a relation. The page's own house style is set by the `s12-1` plate, which
   is now the model.

3. **If step one clears**, do the worked sum in the station's prose, in a sentence that already exists,
   and nowhere else.

4. Measure before writing: wrap and width-check every label against its column, as the `s12-1`
   generator does, so an overlong label cannot be committed. Re-measure after the build.

## 4. Two blockers that are not this pair's, and must not be quietly fixed

**D-77, the page contradicts itself on the Lok Sabha split.** `s12-1` and its new plate say
543 = 530 states + 13 union territories; the card at `s12-15` line 567 says 524 states + 19 union
territories. Both add to 543, so no gate fires. The card is outside both this pair and the last one.
Do not fix it in this round without a source; if the auditor rules, the fix is one line and belongs in
its own commit with its own evidence.

**The union territory split, 3 + 1 + 4 = 8, is still a proposal.** It is not in the book, no file here
states it, and it stays a proposal until a source arrives or the publisher rules. It is not part of
this handoff.

## 5. Acceptance carried by the two stories

**W2, `P-SV-021`**

- Acceptance: `s12-13` carries its static figure and SV01 no longer reports that station.
- Negative: delete the figure from that station and confirm SV01 reports it again.

**W8, `P-RP05-13-union-legislature-h-s12-13`**

- Acceptance: RP05 reports no finding for `s12-13` and no other RP05 unit has regressed.
- Negative: remove the worked line and confirm the station is reported again.
- Conditional: if step one finds no money share in the station, the correct return is a proposal and
  the row stays open. That is a complete answer, not a failure.

## 6. Rules that have not changed

No instrument, auditor register or gate edited in any commit. No ledger row touched. No story marked
ACCEPTED by the implementor. No W7 row. No page, blueprint or built file hand edited. No new fact, no
researched figure, no PYQ label. No em or en dash; ranges written with "to". Every figure in a return
printed by the command that produced it, and the artefact in the committed tree at the pushed tip.

## 7. Pasteable implementor prompt

```text
Implement only these two existing queue stories from the latest tree at 04273d9: P-SV-021 (W2) and P-RP05-13-union-legislature-h-s12-13 (W8), both at 13-union-legislature.html, station s12-13, Madhya Pradesh in Parliament. Work in that station only.

First, pre-flight: run the W8 check for the station, read the station's text, and list every sum it actually states. The math duty register gives this station the duty "money share" and the station carries no money share; it carries a composition (29 to the Lok Sabha, 11 to the Rajya Sabha, 230 electors for the 11). If no money share exists in the source, do not invent one: return the conflict as a proposal naming the sum the station does state and the duty the register would need instead, leave the RP05 row open, and complete the W2 story on its own.

For the W2 story, add one static self-contained 4:3 matrix SVG with viewBox "0 0 900 675" inside the station: SVG title and description first, 26 px title and 20 px body labels at the declared viewBox, source locator in a bottom strip, readable visible labels, a linear transcript carrying the same text, white background, black or dark navy type, one high contrast accent, generous print margins. Move at least three claims the station already makes onto the plate and keep the prose. Use connectors only where the source states a relationship. Use only elements, numbers and relationships named in s12-13 itself: no researched facts, no imported example, no figure from another station. No raster, no foreignObject, no style block, no script, no external font or image.

Match the house style of the s12-1 plate that now closes station 12.1. Wrap and width-check every label against its column before committing, and re-measure the built page after.

Do not edit the ledger, do not touch W7 interaction rows, do not mark anything ACCEPTED, do not fix D-77 (the s12-15 card's split) or print the union territory split. Report DEV_DONE only for work whose actual self-tests you ran, with each command and its exit code.
```
