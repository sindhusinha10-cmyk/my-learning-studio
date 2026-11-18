# Auditor 2 Teaching and Transfer Review R4

Review ID: `AUD2-H1858-R4`

Reviewer: Auditor 2, independent teaching and transfer lane. Not the author of r4.

Date: 2026-11-18

Branch observed: `arena/deepai-master-factory`

Write scope: this file only. No other file was edited. Nothing was committed, pushed, switched or reset.

## Frozen target verification

| File | Expected SHA-256 | Observed SHA-256 | Result |
|---|---|---|---|
| `work/topics/history-1858/content/draft-r4.html` | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` | MATCH |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` | MATCH |

The claim map's `artifact_sha256` field carries the same frozen HTML hash and matches. Both files were read completely.

## Verdict

`ACCEPT_FOR_SOURCE_AND_TECHNICAL_CLOSE`

Both R3 essential repairs are applied verbatim, the one commissioned optional repair is applied, and no other content or layout changed. No remaining defect was found in the teaching and transfer lane. This acceptance closes the Auditor 2 loop on the frozen r4 revision only; it is not release approval and it does not close A1 to A5.

## 1. Scope of the r4 change

Diffed against the frozen r3 files. HTML, three lines changed:

1. Line 8: `artifact-status` meta raised `DRAFT_R3_NOT_RELEASE_APPROVED` to `DRAFT_R4_NOT_RELEASE_APPROVED`. Expected revision metadata.
2. Line 835: Table 4 caption now reads "Table 4. Required comparisons the committed packet does not assert". This is R3 essential patch 1, applied verbatim as specified.
3. Line 649: matrix-intro sentence now reads "the committed packet does not describe the earlier arrangement". This is R3 optional patch 3, applied verbatim as specified.

Claim map, five lines changed: `artifact_path`, `artifact_status`, `artifact_revision`, `artifact_sha256` (expected revision metadata, with the HTML hash correctly updated to the frozen r4 value), and line 204, where the `evidence-boundary-table` section `heading` now reads "Evidence boundary: three comparisons the committed packet does not assert (Table 4)". This is R3 essential patch 2, applied verbatim as specified.

No other byte differs. The `deliberately_absent_content`, `figure_and_twin`, `promise_classification`, `counts` and `labelled_non_claim_text` blocks are unchanged from r3, which is correct because no content they describe changed.

R3 optional patches 4 (standfirst "never shows" phrasing, line 450) and 5 ("Most confusion about 1858 comes from...", line 471) were not applied and were not commissioned for r4. They remain carried-forward optional observations, not defects, consistent with their R3 classification.

## 2. Boundary section is now uniformly packet-scoped

The map heading at line 204 quotes the frozen page h3 at line 832 exactly, with the expected "(Table 4)" suffix. Every silence statement in the learner-visible boundary section is now packet-scoped: the h3, the introductory paragraph ("the committed packet does not assert them ... taught from the committed packet"), the caption, all three "What is not asserted" cells ("The committed packet does not assert this detail"), and the two-councils closing paragraph. A scan for the superseded source-denying vocabulary ("committed accounts", "accounts do not assert", "sources are silent", "the sources do not", "no source ... says") returns zero hits in the HTML. The matrix intro and the SVG legend ("no verified before-state in this packet") use the same packet vocabulary. This satisfies `DR-1858-001` D4, which records that the opened source pages do carry territory, army-reorganisation and four-member Council observations that are not committed claims: the page now denies assertion by the packet, never silence by the sources, on those three topics.

Remaining "the accounts used here do not say" sentences elsewhere on the page (announcement-created-offices negation, enforceable-rights limit, financial-powers limit, dissolution negation, imperial-title non-date, financing-onset limit) are about material with no committed observation in the opened pages, were audited and accepted in R1 to R3, and are outside the D4 class. No regression.

## 3. Prior essential patches re-verified on the frozen r4

All checks were re-run against `draft-r4.html` and `draft-r4-claims.yaml`, not inherited from r3:

- Co-option absent: zero occurrences of "co-opt" in the HTML. The quarantined CFR-03 tail is not repeated; the map's E05 qualifier states the subset use honestly.
- No triangle on rows 2 and 3: exactly two `<path>` triangles, the row 1 change marker (line 682) and the legend glyph (line 745). Rows 2 and 3 carry direct "after state / before unknown" labels. Page intro, SVG `desc`, legend, twin and map `figure_and_twin` agree.
- Financing start undated: SVG "start not dated", figcaption "its start date is not established", twin "The accounts do not date when this financing began", recap item 7 undated.
- Issuer present: Table 1 column "Issuer, and where announced"; Proclamation cell reads "Reported as a Queen's Proclamation, announced at Allahabad and associated with Canning".
- Standfirst scoped: "which promises this evidence never shows as machinery at all", claim-tagged E01 E03 E09.
- Financial limits evidential: limits bullet reads "Nothing in the accounts settles the financial powers of the London council ... this page teaches none, and the figure below draws no such link."
- Viceroy distinction applied: "customary rather than a statutory title ... whether it later acquired statutory force is not established here"; the PA-1 negative is absent.
- Single-source rows marked: E05 "only one of the four textbooks", E09 "as dated by Spectrum" in both date cells plus "one secondary textbook" in the boundary box, E11 "One textbook reports", E13 "One textbook describes", E14 "One textbook states this" and "as one textbook states" in the recap. The closing-note promise holds for all five.
- Counts: `data-claim` attributes recount to exactly 118; `labelled_non_claim_text` items sum 1 + 6 + 4 + 5 + 6 + 13 + 1 = 36 with `total: 36`. The 36th item ("evidence-boundary introductory paragraph that states only what the committed packet does not assert") matches the r4 paragraph wording. 18 distinct claim IDs, exactly H1858-E01 to H1858-E18, all in the packet.

## 4. No new overreach

Zero occurrences of "Section 41"; the only concurrence mentions are negations that teach absence without naming a section. No Council tenure, eligibility or vacancy rule taught; the single "tenure" mention says it would need the Act. No imperial-title date; the limits bullet is epistemic. No Company-afterlife claim; the only dissolution mention is the scoped negation. No territory list, troop figure or Council composition taught as fact; they appear only inside the labelled boundary table as non-assertions. No quotation of any source text; no calculated page. Source register page pairs equal the AUD1-verified locators. The three changed lines add no fact, so no new claim support is required.

## 5. Recap and probes

Quick Recap: exactly 8 items; H1858-E15 absent; every item restates claims used above with its qualifiers (single-textbook wording in items 3 and 7, textbook attribution in item 5, 1861 kept as a later pointer in item 8); no new fact. Probes: nothing on the page or in the map claims administration; `charter.yaml` still records the T and M rows as `NOT_RUN` / `MAPPED_NOT_ADMINISTERED`; the test plan keeps "The mapping is a review recommendation, not a result." This review administered nothing.

## Remaining repairs

Essential: none.

Optional (carried forward, not commissioned for r4, no gate dependency): the R3 optional items 4 and 5 (standfirst "never shows" flavour; "Most confusion" frequency framing). Neither contradicts a decision record or a claim map entry.

## Limits

This is an AI teaching and transfer review, not human learner evidence. No probe was administered and no learner result is claimed or implied. No source PDF was opened by this reviewer; all source and locator facts were inherited from `AUD1-H1858-R1` and `DR-1858-001`. Per `DR-1858-001` D11, lane independence is family-level and nominal only. No print proof, greyscale proof, screen-reader pass, keyboard, contrast, browser or build test was performed. The reviewer wrote only this file.

## Gate statement

This review is not release approval and does not accept the draft for publication. It does not close A1, A2, A3, A4 or A5. A1 remains `BLOCKED` on the primary Act and a provenance-bearing Proclamation (G01, G02, G03). A2 remains `NOT_RUN`; no probe was administered. A3 remains `BLOCKED`; the five-plus-three row mapping is a recorded deviation, not charter compliance, and the visual, print and greyscale proofs are unexecuted (G09, G13). A4 remains `NOT_RUN`; the technical lane must now read this same frozen revision `dfb01b45...` / `fa0f6569...`. A5 remains `NOT_RUN`; rights are unresolved and no owner decision exists.
