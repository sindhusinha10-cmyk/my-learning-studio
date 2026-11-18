# Auditor 2 Teaching and Transfer Review R3

Review ID: `AUD2-H1858-R3`

Reviewer: Auditor 2, independent teaching and transfer lane. Not the author of r3.

Date: 2026-11-18

Branch observed: `arena/deepai-master-factory`

Write scope: this file only. No other file was edited. Nothing was committed, pushed, switched or reset.

## Frozen target verification

| File | Expected SHA-256 | Observed SHA-256 | Result |
|---|---|---|---|
| `work/topics/history-1858/content/draft-r3.html` | `9874a3defa472066266b4653ff7a6bcce7b637dc0d72c76fdca048a3a19703dd` | `9874a3defa472066266b4653ff7a6bcce7b637dc0d72c76fdca048a3a19703dd` | MATCH |
| `work/topics/history-1858/content/draft-r3-claims.yaml` | `5223a80c3367258b390fa3fc8853e78625a983af8b210173913937e5d101eca5` | `5223a80c3367258b390fa3fc8853e78625a983af8b210173913937e5d101eca5` | MATCH |

The claim map's `artifact_sha256` field carries the same frozen HTML hash and matches. Both files were read completely.

## Verdict

`CHANGES_REQUESTED`

Five of the six r3 repairs are fully applied. One repair, the packet-scoping of the evidence-boundary section, is applied in the heading, the introductory paragraph and the three table cells, but not in the Table 4 caption, which still denies assertion by "the committed accounts". The claim map additionally carries the superseded boundary heading verbatim. Both residuals are one-line edits of the same class the Main Architect fixed, and both contradict `DR-1858-001` D4, which states that the source pages carry the material and that the boundary table "must not be read as a claim that the sources are silent". No other defect was found. No fabrication, no orphan claim and no learner-result claim exists on the page.

## Per-repair findings

### Repair 1. Claim-map triangle text matches the SVG

APPLIED. The map's `figure_and_twin.rows` row 2 and row 3 now read "direct after-state label, hatched box, no triangle"; `encoding` now reads "Triangle marks the one compared authority change; rows without a verified before-state carry direct after-state labels". The SVG contains exactly two `<path>` triangles: the row 1 change marker (line 682) and the legend glyph (line 745). The four other row groups contain none. The page intro (line 649), the SVG `desc`, the legend ("Triangle: authority changed") and the twin rows all agree with the map. The R2 essential patches 1 and 2 are closed.

### Repair 2. Table 2 religion and amnesty rows say "one textbook"

APPLIED. The religion row reads "One textbook reports a promise of religious freedom, with no interference from British officials" (line 786); the amnesty row reads "One textbook describes an amnesty excluding persons convicted of directly participating in the murder of British subjects" (line 800). The map's `promise_classification` marks E11 and E13 `single_source: true`. The closing note promise ("Where a claim depends on a single textbook, the page says so") is now satisfied for all five `single_source` claims: E05 ("only one of the four textbooks"), E09 ("as dated by Spectrum" in both Table 1 date cells plus "one secondary textbook" in the boundary box), E11, E13, and E14 ("One textbook states this" in the twin; "as one textbook states" in recap item 7). The R2 essential patch 3 is closed.

### Repair 3. Boundary section is packet-scoped, not source-denying

PARTIALLY APPLIED. The h3 heading (line 832) and the introductory paragraph (line 833) now say "the committed packet does not assert", and all three "What is not asserted" cells (lines 847, 852, 857) begin "The committed packet does not assert this detail". This is correct against the AUD1 record, which shows GROVER 234 / 204 carrying an army reorganisation section and SPECTRUM 230 / 201 carrying a qualitative European-troops sentence, while nothing is committed.

Defect A (essential): the Table 4 caption (line 835) still reads "Required comparisons the committed accounts do not assert". The accounts do assert some of this material at the opened pages; only the packet does not commit it. The caption is inside the learner-visible boundary section and repeats exactly the denial pattern this repair was commissioned to remove, contradicting DR-1858-001 D4.

Defect B (essential, map): the claim map's `sections` entry for `evidence-boundary-table` still carries `heading: "Evidence boundary: three comparisons the accounts do not support (Table 4)"` (map line 204). It misquotes the frozen page heading and preserves the superseded "accounts do not support" wording. This is the same map-versus-page mismatch class as R2 essential patch 1.

### Repair 4. Canning sentence

APPLIED. Line 517: "Grover identifies Lord Canning as first Viceroy, and Spectrum associates the Allahabad announcement with Canning. Neither statement dates the Viceroy designation to November 1858, and this page does not infer a date." The sentence no longer denies an appointment the sources report; it denies only a date, which is what the packet supports. No date is attached to Canning anywhere on the page. The twin qualifier keeps the matching hold: "no appointment date is inferred from the label, and the office is not dated to November 1858". The map's E08 qualifier matches the packet's own wording.

### Repair 5. Table 1 "Reported as a Queen's Proclamation"

APPLIED. The Proclamation issuer cell reads "Reported as a Queen's Proclamation, announced at Allahabad and associated with Canning", exposing the title as a textbook report. This closes R2 optional patch 4.

### Repair 6. Print CSS recap compaction

APPLIED AS INTENT. `@media print` now sets `#recap { font-size: 9.5pt; line-height: 1.35; }` and `#recap .recap-list li { margin-bottom: 0.15rem; }`, alongside the pre-existing `#promises` page break and the `break-inside: avoid` set. The compaction targets the recap block specifically. Whether item 8 in fact clears the page in a rendered PDF is a print proof the technical lane must run; this review observed the CSS only.

## R2 essential patch closure

R2 essential patches 1 and 2 (map triangle text): closed by r3 repair 1. R2 essential patch 3 (E11 and E13 marking): closed by r3 repair 2. All three R2 essential items are applied in both page and claim map.

## Remaining checks

1. Boundary scoping: defect A and defect B above; everything else in the section is packet-scoped. The matrix-intro sentence at line 649, "the accounts used here simply do not describe the earlier arrangement", is source-scoped wording about matrix rows 2 and 3. It survived R1 and R2 review because no committed observation describes an earlier London checking council or an earlier accountability route, and it is not the Territories, troops or Council-composition material that AUD1 saw in the sources. It is listed as optional tightening for consistency with the new packet-scoped vocabulary, not as a defect.
2. No new overreach. Repeated scans of the frozen page: zero "Section 41"; zero co-option; no tenure, eligibility or vacancy rule taught (the only "tenure" mention says it would need the Act); no imperial-title date (the limits bullet is epistemic: "Nothing in the accounts used here dates an imperial title to 1858"); no Company-afterlife claim (the only dissolution mention is the negation at line 611, scoped by "the legal form of that transfer needs the Act itself"); E15 appears only inside the labelled interpretation block, which itself states it is an inference; no quotation marks around source text anywhere; no calculated page; page numbers in the source register equal the AUD1-verified locator pairs (GROVER 230/233/234 to 200/203/204; SPECTRUM 229/230/592/612 to 200/201/569/589; DUBE 152 to 136; NCERT 52/53 to 306/307).
3. Orphan claims: the 18 distinct IDs in `data-claim` attributes are exactly H1858-E01 to H1858-E18; none is outside the packet.
4. Map counts verified against the frozen page: `data_claim_attributes_total: 118` equals the regex count; `labelled_non_claim_text` items sum to 36 with `total: 36`; 17 verified facts plus E15 interpretation-only matches the packet statuses; the three packet-typed interpretations used as INTERPRETATION (E02, E17, E18) match `interpretation_claim_uses: 3`. E15 appears in the sources-table GROVER and DUBE reverse-locator rows, which the map's E15 location note explicitly anticipates ("reverse locator rows only, no new statement"); this is consistent and adds no fact.
5. Recap: exactly 8 items; E15 absent; each item restates claims used above with its qualifiers (single-textbook wording kept in items 3 and 7; textbook attribution kept in item 5); no new fact. The recap checklist item about an undated imperial title remains outside the recap, which R2 already accepted as within range.
6. Zero-dash scan of the frozen page: 0 em-dashes, 0 en-dashes (text-file check only; the official A4 zero-dash result belongs to the technical lane).
7. Probes: nothing on the page or in the map claims administration. The charter records all T1 to T8 and M1 to M5 as `NOT_RUN` / `MAPPED_NOT_ADMINISTERED`, and the test plan carries the R2-patched mapping sentence "a review recommendation, not a result". This review administered nothing and makes no learner result claim.

## Minimal patch list

Essential (2):

1. `draft-r3.html` line 835, Table 4 caption: change "Required comparisons the committed accounts do not assert" to "Required comparisons the committed packet does not assert".
2. `draft-r3-claims.yaml` line 204: change the section `heading` to "Evidence boundary: three comparisons the committed packet does not assert (Table 4)" so the map quotes the frozen page heading.

Optional (3):

3. `draft-r3.html` line 649: change "the accounts used here simply do not describe the earlier arrangement" to "the committed packet does not describe the earlier arrangement" for one consistent vocabulary across all silence statements.
4. `draft-r3.html` line 450: "this evidence never shows as machinery at all" could become "this evidence shows nowhere as machinery" to retire the residual absolutist flavour inside an already scoped sentence.
5. `draft-r3.html` line 471: "Most confusion about 1858 comes from..." could name the two exam errors directly instead of asserting a frequency no claim supports (carried from R1 and R2).

## Claims to remove or requalify

- Remove: none.
- Requalify: the Table 4 caption and the map's boundary heading, per the essential patches.
- Do not add: Section 41, tenure or vacancy rules, any imperial-title date, the Royal Titles Act, exact Act or Proclamation wording, Company post-1858 corporate fate, territory lists, troop figures or Council composition as verified rows.

## Limits

This is an AI teaching and transfer review, not human learner evidence. No probe was administered by this review and no learner result is claimed or implied. No source PDF was opened by this reviewer; all source and locator facts were inherited from `AUD1-H1858-R1` and `DR-1858-001`. No print proof, greyscale proof, screen-reader pass, keyboard, contrast, browser or build test was performed; the recap-compaction finding is a CSS-intent reading, and the zero-dash count is a text-file check. The reviewer wrote only this file.

## Gate statement

This review is not release approval and does not accept the draft. It does not close A1, A2, A3, A4 or A5. A1 remains `BLOCKED` on the primary Act and a provenance-bearing Proclamation (G01, G02, G03). A2 remains `NOT_RUN`; no probe was administered. A3 remains `BLOCKED` on the seven-row charter deviation and unexecuted visual, print and greyscale proofs (G09, G13). A4 remains `NOT_RUN`. A5 remains `NOT_RUN`; rights are unresolved and no owner decision exists. After the two essential one-line repairs, r4 must be re-frozen at a new SHA and re-reviewed, and the technical lane should read the same revision.
