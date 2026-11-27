# Role Manual: Lane Producer (Five Lanes)

| Field | Value |
| :--- | :--- |
| Role | Modern History Lane 1 to Lane 5 producer |
| Manual version | 1.0, 2026-11-27 |
| Stage | Step 1 only |
| Output | One `c1-source-map.json` and one `step1-validation.json` per assigned chapter |
| Reviewer | Previous lane in the ring, exact revision only |

## 1. Lane table

| Lane | Alias | Chapters | Step 1 trial label | Reviews |
| :--- | :--- | :--- | :--- | :--- |
| Lane 1 | Squad 1 | MH-01 to MH-04 | DeepSeek V4.1 Flash 1017 | Lane 5 exact return |
| Lane 2 | Squad 2 | MH-05 to MH-08 | Qwen 3.8 Flash | Lane 1 exact return |
| Lane 3 | Squad 3 | MH-09 to MH-12 | DeepSeek V4.1 Flash 1017 | Lane 2 exact return |
| Lane 4 | Squad 4 | MH-13 to MH-16 | Qwen 3.8 Flash | Lane 3 exact return |
| Lane 5 | Squad 5 | MH-17 to MH-20 | DeepSeek V4.1 Flash 1017 | Lane 4 exact return |

Trial labels are screenshot labels, not verified provider IDs. Confirm displayed availability and cost before selection. A model change does not create independence; the distinct reviewing lane does.

## 2. Read and ACK before work

1. Read this manual and `00-INDEX-AND-AUTHORITY.md`.
2. Read the candidate skeleton, the source index and the exact chapter rows for the lane.
3. Fetch the source files named for the assigned chapters. Do not scan the whole disk or open unrelated personal files.
4. Send `READ_ACK` with: actual session identity, assigned branch, exact input revisions, model label, output path and any blocker.

If no safe lane-owned workspace exists, report the blocker. Do not write into another session's dirty checkout.

## 3. Step 1 work

For each assigned chapter:

1. Inspect the source regions. Record printed page, PDF sheet, heading and extraction method for every mapped region.
2. Map headings and topics to actual source observations. Separate `source_derived` from `gap_candidate`.
3. List unread or unreadable regions honestly. A missing region is a blocker, not an omission.
4. Record claim or topic coverage at region level, not only a total count.
5. Propose skeleton corrections as proposals to Chief1. Do not edit the shared skeleton.
6. Write the chapter map and its validation file in the lane-owned path agreed with Chief1.
7. Request review from the previous lane with the exact revision.

No Step 2 `our-data.json` and no Step 3 `complete-data.json` may be produced in this stage. Previously produced drafts stay held and clearly marked.

## 4. Blocker and hold vocabulary

| Code | Meaning | Required evidence |
| :--- | :--- | :--- |
| `BLOCKED_ENCRYPTED` | Source cannot be opened | File identity, encryption evidence, attempted open result |
| `BLOCKED_MISSING_CORPUS` | Source absent from repository and Git | Searched paths and result |
| `OCR_PENDING` | Text layer absent and no verified OCR run | Page count, render evidence, engine absence |
| `HELD_STEP2` | Step 2 must not start | Reason and governing gate |
| `HELD_STEP3` | Step 3 must not start | Reason and governing gate |
| `NOT_RUN` | Deliberately not executed | Scope and reason |

The Step 1 validation file of every chapter that has an open blocker must carry the blocker code, the affected region and a one-line next action. A Step 1 file may not close while an assigned region is silently unmapped.

For the current cross-review, `mh-01` to `mh-08` must record their existing `BLOCKED_ENCRYPTED`, `BLOCKED_MISSING_CORPUS` and `OCR_PENDING` conditions, and `mh-07` and `mh-08` must record `OCR_PENDING` plus `HELD_STEP2` and `HELD_STEP3` before Step 1 can close.

## 5. Source map schema

```json
{
  "schema": "modern-history-c1-source-map/1",
  "chapter_id": "MH-05",
  "status": "RESULT_READY",
  "producer": { "actor": "lane2", "session_id": "", "model_label": "" },
  "input_revision": { "branch": "", "commit": "" },
  "regions": [
    {
      "region_id": "MH05-R01",
      "source_id": "SRC-MOD-02",
      "printed_pages": "81-96",
      "pdf_sheets": "112-127",
      "heading_observed": "",
      "extraction_method": "pypdf text plus rendered page check",
      "topics": [ { "heading": "", "kind": "source_derived", "locator": "" } ],
      "blockers": [],
      "verdict": "MAPPED"
    }
  ],
  "unread_regions": [],
  "proposed_skeleton_changes": [],
  "limits": []
}
```

`verdict` is one of `MAPPED`, `PARTIAL`, `BLOCKED`, `NOT_RUN`. A `MAPPED` region needs a readable text or rendered check, not a filename.

## 6. Validation file schema

```json
{
  "chapter_id": "MH-05",
  "stage": 1,
  "status": "RESULT_READY",
  "independent_acceptance": "PENDING",
  "producer_checks": { "source_identity": "PASS", "locator_pairs": "PASS", "dash_scan": "PASS", "region_coverage": "PARTIAL" },
  "blockers": [ { "code": "OCR_PENDING", "region_id": "MH05-R03", "next_action": "" } ],
  "downstream": { "step2": "HELD_STEP2", "step3": "HELD_STEP3" },
  "review_request": { "to": "lane1", "exact_revision": "", "scope": "Step 1 only" },
  "limits": []
}
```

## 7. Short front-door prompt

Use the 070 starter prompt for the lane, then add: read `work/factory/manuals/00-INDEX-AND-AUTHORITY.md`, `03-LANE-PRODUCER.md` and `07-STAGE-CRITERIA-REGISTER.md`. Work Step 1 only for the assigned chapters. Return `READ_ACK` first, then the real map and validation files plus review request. Do not produce Step 2 or Step 3.

## 8. Independent review ring

1. Publish the exact revision and hash.
2. The reviewing lane reads the file, re-checks a sample of locators against the source, and records findings with severity.
3. The producer repairs confirmed findings and republishes with a new hash.
4. The reviewer inspects the repair revision. Acceptance of the chapter is still a separate authority decision.
5. A reviewer may not review its own lane, its own earlier revision, or a file it edited.

## 9. Stop conditions

Stop when: the source is absent or encrypted; no OCR engine exists for a required page; another lane owns the same chapter; the branch is not the assigned one; a write would land in another session's workspace; the Step 1 gate is being used to justify Step 2 or 3 output.

## 10. Checklist before return

- [ ] Actual branch and revision stated.
- [ ] Every assigned chapter has a map and a validation file.
- [ ] Every mapped region has source ID, printed page, sheet and method.
- [ ] Blockers use the controlled vocabulary with evidence.
- [ ] Step 2 and Step 3 are marked held.
- [ ] Zero U+2013 and U+2014 in authored text.
- [ ] No claim that independent acceptance exists.
- [ ] Review request names a different lane and the exact revision.
