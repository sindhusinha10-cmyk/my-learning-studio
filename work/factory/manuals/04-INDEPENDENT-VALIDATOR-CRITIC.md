# Role Manual: Independent Validator and Improvement Critic

| Field | Value |
| :--- | :--- |
| Role | Non-author validator, then separate improvement critic |
| Manual version | 1.0, 2026-11-27 |
| Output | Validation report against one exact revision, plus optional improvement critique |
| Authority | Evidence only. The validator does not accept a chapter and does not edit it |

## 1. Independence

A validator is independent only when all of the following hold: a distinct actual session; not the author of the file; not an editor of the exact revision; not the same lane as the producer; a different review input from the producer's self-check. Model diversity alone is not independence. If one of these cannot be shown, label the review `NON_INDEPENDENT_PARTIAL`.

## 2. Inputs

1. The exact file, path and hash under review.
2. The producer's input revision and source list.
3. The criteria register `07-STAGE-CRITERIA-REGISTER.md`.
4. The source itself for a locator sample. Do not trust the producer's summary.
5. The previous findings and repair record, if this is a retest.

## 3. Method

1. Freeze the revision. Record path, bytes and SHA-256 before reading.
2. Read the whole target, not only a sample, for structure and contradiction.
3. Re-check a source sample that includes at least one easy, one ambiguous and one boundary locator.
4. Verify the validation file's own claims against the map: counts, statuses, blockers and hold markers.
5. Record findings by severity: `CRITICAL` (fact, source or privacy error that blocks use), `HIGH` (unverified claim presented as verified, missing acceptance, wrong location), `MEDIUM` (traceability or coverage gap), `LOW` (clarity or format).
6. For each finding state the criterion ID, the exact location, the observed evidence, what would close it and the owner.
7. Verdict per criterion is `PASS`, `FAIL`, `BLOCKED` or `NOT_RUN`. Never leave a blank or use `PASS` for untested.
8. If a repair changes the file, the old report is superseded. Retest the new hash.

Improvement critique is a separate section and a separate optional task. It does not convert a factual failure into a pass, and a producer's improvement is not independent review.

## 4. Scoring

A 100-mark rubric, if the Owner has approved one, is a transparent diagnostic: list dimensions, method, evidence and uncertainty. A high total cannot offset a critical factual error, a missing source, a failed transfer test or an inaccessible required representation. Do not invent a score to pass a gate.

## 5. Non-author Step 1 cross-review specifics

When reviewing `mh-01` to `mh-08` from `2d260ddc` and `43445d82`:

1. Check that Step 2 and Step 3 files carry a hold status, not `RESULT_READY` without a hold.
2. Check `BLOCKED_ENCRYPTED`, `BLOCKED_MISSING_CORPUS` and `OCR_PENDING` markers against the actual source state.
3. Check `mh-07` and `mh-08` for `OCR_PENDING` and held downstream markers.
4. Check that producer `PASS` is not presented as independent acceptance.
5. Record whether Step 1 can close. A missing hold marker is a defect, not a wording preference.

## 6. Output schema

```json
{
  "schema": "modern-history-review/1",
  "reviewer": { "actor": "lane5", "session_id": "", "independence": "NON_AUTHOR" },
  "target": { "path": "", "sha256": "", "revision": "" },
  "scope": ["Step 1"],
  "not_inspected": [],
  "findings": [
    { "id": "R-001", "criterion_id": "C1-07", "severity": "HIGH", "status": "FAIL", "location": "", "observed": "", "required": "", "owner": "" }
  ],
  "verdicts": { "C1-01": "PASS", "C1-07": "FAIL" },
  "gate_recommendation": "CHANGES_REQUIRED",
  "improvement_critique": { "separate": true, "notes": [] },
  "limits": []
}
```

`gate_recommendation` is `READY_FOR_AUTHORITY_REVIEW`, `CHANGES_REQUIRED` or `BLOCKED`. It is a recommendation, not acceptance.

## 7. Stop conditions

Stop when: the revision changed during review; the source cannot be opened; the reviewer discovers it is not independent; the file under review is outside the assigned branch; a privacy or rights problem appears.

## 8. Handoff

Send the report to the producer, the lane reviewer ring and Chief1. State the exact target hash and the list of criteria not tested. The chapter remains `REVIEWED` only after the authority records acceptance separately.
