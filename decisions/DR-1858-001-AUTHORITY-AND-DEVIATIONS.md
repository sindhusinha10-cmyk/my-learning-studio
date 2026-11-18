# DR-1858-001: Authority, Deviations and Review Repairs

Status: ACCEPTED BY MAIN ARCHITECT, NOT A RELEASE DECISION

Date: 2026-11-18

Topic: `history-1858`

Charter: `G1-1858`

Evidence revision: `POST_AUDIT_AUD1-H1858-R1`

Decision owner: Main Architect

## 1. Why this record exists

The phase architect returned `CHANGES_REQUESTED` on the planning package with pre-authoring blockers PA-1 to PA-8. Auditor 2 returned `CHANGES_REQUESTED` on draft r1 with essential patches 1 to 11. This record states which changes the Main Architect accepted, which evidence boundary remains, and what may not be claimed.

This is not an acceptance of the draft, not a teaching result, not a technical result and not a release approval.

## 2. Decisions

### D1. Planning repairs accepted

PA-1 to PA-8 are accepted and applied to the planning package, the charter, the test plan and the task list.

### D2. Teaching repairs accepted

Auditor 2 essential patches 1 to 11 are accepted. The r2 draft removes the quarantined co-option clause, removes novelty markers from rows with no established before-state, adds the issuer to the instrument table, scopes the standfirst negative, qualifies the financing onset, adds the Viceroy distinction, and changes the limits list to evidential silence where the packet is silent.

### D3. Canonical source tree

`history/book/src/` is the canonical source tree for this slice. `history/book/` is a legacy distribution copy and is not edited here. No copy is made to `webapp/public/book/` before technical acceptance and release clearance.

### D4. Matrix row mapping

The charter requires seven rows. The artifact has five verified matrix rows plus three evidence-boundary rows. The mapping is:

| Charter row | Artifact location | Status |
|---|---|---|
| Territories | Evidence-boundary table, row 1 | Not asserted by a committed claim |
| London policy authority | Matrix row 1 | Verified |
| Checking council | Matrix row 2 | After-state only; before-state not established |
| Parliamentary accountability | Matrix row 3 | After-state only; before-state not established |
| European troops | Evidence-boundary table, row 2 | Not asserted by a committed claim |
| Governor-General in Council | Matrix row 4 for office continuity, plus evidence-boundary row 3 for composition | Split; composition not asserted |
| Payment from Indian revenues | Matrix row 5 | After-state only; no start date established |

The count does not reconcile as five plus three equals seven. The Governor-General in Council row was split, so there are eight placements for seven charter rows. This is a recorded deviation, not charter compliance.

The source pages carry related material on territories, army reorganisation and a four-member Governor-General's Council, but those observations are not committed claims at this evidence revision. The boundary table is packet-scoped. It must not be read as a claim that the sources are silent or that those things did not change.

### D5. Matrix encoding

A triangle is used only where a before-state is compared. Rows with no verified before-state carry a direct after-state label instead. The financing row carries no marker shape and no body, and states that no start date is established. The SVG title and description describe five rows, never seven.

### D6. Primary-source boundary

The page does not teach clause-level Act content, exact Proclamation text, Section 41, Council tenure, rights, Company dissolution, or a date for the imperial title. The textbooks remain at TEXTBOOK authority. The source review verdict `HOLD_PRIMARY_SOURCE` remains in force.

### D7. Section 41 and the recap

No Section 41 label or rule appears in learner copy or the recap. The topic record carries the primary-source hold. The recap adds no new fact and does not use `H1858-E15`.

### D8. O3 assessment basis

O3 is assessed on verified paraphrase only. Exact wording is not assessed because the page has no quotation and the packet has no primary Proclamation text.

### D9. O5 assessment basis

O5 is assessed on rejecting an 1858 origin for the imperial title and on treating the 1861 reform as later. The page does not supply a later title date, and no later date may be required of a learner.

### D10. E16 use

`H1858-E16` is used for the 1857 reconquest setting and for the troops boundary row. It is not used to assert a troop figure, a ratio or an army composition. The evidence-boundary introduction is a meta statement and carries no claim ID.

### D11. Independence and blind-first limit

The authoring route was DeepSeek. The phase architect, source reviewer and teaching reviewer ran on Qwen. Independence is family-level and nominal, not institutional separation. `AUD1-H1858-R1` was an open-book review of the packet, not a blind-first review. That limit travels with the record.

### D12. Commit and branch limits

The imported evidence pack commit `ef0c2082` is content-verified but is not an ancestor of local HEAD. The local branch head differs from the expected launch baseline and from remote head. No reset, merge or branch switch is authorised by this record. Both limits must travel to any handoff or release note.

## 3. What may not be claimed

- Seven-row charter compliance.
- That gate A3 is closed or passed.
- That territories, European troops or Council composition did not change.
- That the evidence-boundary table is evidence for those rows.
- That Section 41 concurrence existed or did not exist.
- That the Company was legally dissolved or continued trading after 1858.
- That the imperial title dates from 1858 or from any other specific later date.
- That any teaching probe was administered.
- That print, greyscale, screen-reader or offline checks passed.
- That the draft is accepted or released.
- That the source review is a release approval.
- That model-family separation is neutrality.

## 4. Open gates after this decision

- A1: `BLOCKED` on the primary Act and a provenance-bearing Proclamation, and on open gaps G01, G02 and G03.
- A2: `NOT_RUN`; no probe was administered.
- A3: `BLOCKED`; the five-row deviation keeps the charter seven-row requirement unmet, and print and greyscale checks are not run.
- A4: `NOT_RUN`; no technical acceptance.
- A5: `NOT_RUN`; no release approval, rights clearance or owner decision.

## 5. Review records used

- `work/topics/history-1858/reviews/auditor-1-source-review-r1.md`
- `work/topics/history-1858/reviews/phase-architect-planning-r1.md`
- `work/topics/history-1858/reviews/auditor-2-teaching-r1.md`

## 6. Next action at the time of this record

This action was carried through r4. The current progression decision is in `decisions/DR-1858-002-PROGRESSION-R4.md`. The r4 pair is frozen at HTML `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` and claim map `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`.

## 7. Revision-bound supersession note

The prohibition in section 3 on claiming that print, greyscale or offline checks passed was correct when this record was written. It is now superseded only at the frozen r4 revision:

- HTML SHA `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`
- claim-map SHA `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`
- record `work/topics/history-1858/reviews/auditor-3-technical-r4.md`

At that revision, the 8-page A4 print proof, the 120 dpi greyscale matrix check and the network-isolated load were executed and passed. This supersession does not extend to any other revision and does not apply to the assistive-technology screen-reader proof, which remains `NOT RUN`. It does not close A1, A2, A3, A4 or A5.
