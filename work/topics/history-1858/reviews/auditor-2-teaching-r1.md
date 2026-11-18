# Auditor 2 Teaching and Transfer Review R1

Review ID: `AUD2-H1858-R1`

Reviewer: Auditor 2, teaching and transfer lane, Qwen family

Date: 2026-11-18

Artifacts reviewed:

- `work/topics/history-1858/content/draft-r1.html`
- SHA-256: `5fd8410e950b7264f736234ec193f40dbc350325c23ac1a80a2c5a4b74ee1f83`
- `work/topics/history-1858/content/draft-r1-claims.yaml`
- SHA-256: `102e40c155dcedf409c9fa24a705e0062b5dc99f31349d4ca64e3a9146a807cc`

Verdict: `CHANGES_REQUESTED`

The page is a genuine explanation, not a fact list. It is held back by five loci where it asserts more than the committed packet and its conflict register support. None is a fabrication; all are requalifiable in one revision.

## Findings by question

### 1. Puzzle and sequence

The three-layer distinction and the assurance-versus-machinery test carry the page. Table 3 and the recap serve the question. The sequence is sound for a learner without parliamentary background: puzzle, London, India, instruments, promises, limits, matrix, recap.

The vocabulary is the bottleneck. Terms left unglossed on first use include British cabinet minister, responsibility to Parliament, metropolitan direction, Court of Directors, co-option, Crown paramountcy and statutory title. This was recorded as optional enrichment, except the co-option term, which had to be removed for evidence reasons.

### 2. Act and Proclamation

They are kept distinct by instrument, function and date, and the page explicitly names the swap. Table 1 failed O2's issuer element because the Proclamation row named only a place and a person, not an issuing authority. The Act's conventional name was absent because no committed claim supports it.

### 3. Promises and implementation

The promise-versus-machinery treatment is strong and defensive. One slide was found: the standfirst said the promises were "never machinery at all". The evidence supports "not shown as machinery here", not a universal historical negative.

### 4. Held items

The primary-source hold, the absence of Section 41, the Council tenure limit, unresolved rights, the Company dissolution limit and the imperial-title limit were all carried honestly. The Viceroy paragraph named a customary-versus-statutory distinction but did not apply it, leaving T7 short of an answer.

### 5. Matrix

The three light panels are honest. The financing row was the best-constructed cell. Two problems were found:

- Rows 2 and 3 carried "new body" and "new channel" triangles while their before cells said the earlier state was not established. That asserted novelty without a comparison.
- The financing row sat in an "After 1858" column without stating that the packet does not date when the financing began.

### 6. Recap

Eight items, all from verified claims used above. E15 was absent. The plan, not the page, wrongly required a Section 41 recap entry; the page correctly followed the charter and omitted it.

### 7. Claim map

The map was unusually auditable. Defects:

- `data_claim_attributes_total` said 115; the actual regex count was 116.
- The `labelled_non_claim_text` item counts summed to 23 with `total: 22`.
- Section headings were not enumerated.
- E05's qualifier said later vacancy questions were not taught, while the page taught later replacement by co-option. That contradicted CFR-03.

### 8. Risky specifics

Dates were fully qualified. The Council of fifteen was correctly downgraded four times. The eight and seven selection account was labelled single-secondary, but the appended co-option clause overreached. Canning was cautious and correct. The Viceroy distinction was under-applied. Dual control was correct.

### 9. Probes

The reviewer did not administer T1 to T8 or M1 to M5. It assessed answerability only:

- T1, T2, T4 and T8 were answerable.
- T3 was ambiguous because its key required the label Section 41, which the page deliberately omits.
- T5 and M5 could not be answered as written because the page supplies no later instrument or date.
- T6 was answerable only if the key did not credit a claim that the Company kept trading.
- T7 was ambiguous until the Viceroy distinction was applied.
- M1, M2, M3 and M4 were answerable from the page.

Recommended mapping, not administered: M1 to T1, M2 to T1, M3 to T6, M4 to T4, M5 to T5.

### 10. Omissions

O2 was essential because the issuer was missing from Table 1. O5 was essential because the page could not name the later instrument that the probe expected. The territory list, troop figures, Council composition, Proclamation text and Section 41 were correctly treated as held gaps.

## Essential patches accepted

1. Remove the E05 co-option clause or requalify it with the CFR-03 limit.
2. Change the checking-council marker to an after-state label and remove its triangle.
3. Change the parliamentary-accountability marker to an after-state label and remove its triangle.
4. Add to the financing twin qualifier that the accounts do not date when the financing began.
5. Add the issuing authority to Table 1 and rename the column.
6. Scope the standfirst negative to this evidence.
7. Change the financial-powers limit to evidential silence.
8. Apply the Viceroy distinction, bounded by the packet.
9. Correct the claim map counts, enumerate headings, and fix E05's qualifier.
10. Reword T3, T5, T6, T8 and M5, and record the mapping recommendation.
11. Remove the Section 41 recap requirement from the plan.

## Claims to remove or requalify

- Remove: the later co-option clause.
- Requalify: "new body" and "new channel" markers and their triangles.
- Requalify: "never machinery at all".
- Requalify: "It did not settle the financial powers" as evidential silence.
- Requalify by addition: financing onset.
- Do not add: Section 41, the Royal Titles Act, 1877, exact Act or Proclamation wording, or the Company's post-1858 corporate fate.

## Limits

This is an AI teaching and transfer review, not human learner evidence. No probe was administered. No source PDF or locator was re-opened. No print, greyscale, screen-reader, keyboard, contrast, browser or build test was performed. The review was read-only. Release is not approved.

## Main Architect disposition

Accepted. Patches 1 to 11 were applied in r2. The review is not an acceptance, not a learner result and not a release approval. r2 must be re-reviewed at its frozen SHA.
