# Stage Criteria Register

| Field | Value |
| :--- | :--- |
| Version | 1.0, 2026-11-27 |
| Owner | Chief2 synthesis, reviewed by `researcher2` |
| Status | `PROPOSED_CRITERIA`, navigation aid. The existing R01 to R13 and A01 to A13 acceptance matrix remains authoritative where it exists |

This register gives every role the same criterion IDs and verdict words. It does not replace the repository's existing acceptance matrix, the Owner decision or the independent reviewer's judgement. A `PASS` here is a criterion check on one revision, not a chapter acceptance.

## 1. Verdict vocabulary

| Verdict | Meaning |
| :--- | :--- |
| `PASS` | The stated evidence was inspected and satisfies the criterion on this exact revision |
| `FAIL` | The evidence contradicts the criterion |
| `BLOCKED` | The criterion cannot be tested because a named dependency is absent, encrypted or unreadable |
| `NOT_RUN` | Deliberately not executed; scope and reason recorded |
| `PENDING` | Awaiting an independent actor; not a pass |

Never leave a criterion blank. Never use `PASS` for untested work. `BLOCKED` is honest progress, not failure of the role.

## 2. Step 1 criteria

| ID | Criterion question | Required evidence |
| :--- | :--- | :--- |
| C1-01 | Does each mapped source have an identity tuple? | Source ID, file name, bytes, SHA-256, repository path |
| C1-02 | Is the edition or version recorded? | Title page or metadata observation, not an assumed reprint |
| C1-03 | Was the region actually readable? | Extraction method plus a rendered page sample |
| C1-04 | Are printed page and PDF sheet separate, observed fields? | Both locator values for every mapped region |
| C1-05 | Is region coverage complete for the assigned chapter? | Region list with `MAPPED`, `PARTIAL`, `BLOCKED`, `NOT_RUN` |
| C1-06 | Are source-derived topics separated from gap candidates? | Explicit `kind` on every topic |
| C1-07 | Are blockers classified with evidence? | `BLOCKED_ENCRYPTED`, `BLOCKED_MISSING_CORPUS`, `OCR_PENDING` with paths or attempts |
| C1-08 | Are unread regions disclosed? | Named regions and reason, not an empty list by default |
| C1-09 | Does the chapter agree with the candidate skeleton? | Diff or explicit proposal to Chief1 |
| C1-10 | Do legacy references join to real files? | `legacy_id_crosswalk_v2` join status and missing file names |
| C1-11 | Are Step 2 and Step 3 held? | `HELD_STEP2` and `HELD_STEP3` markers |
| C1-12 | Is the return free of invented facts and forbidden dashes? | Zero U+2013 and U+2014 in authored text; claims traced to a region |

## 3. Step 2 criteria

| ID | Criterion question | Required evidence |
| :--- | :--- | :--- |
| C2-01 | Does every claim exist with a stable ID? | Claim ledger keyed by ID |
| C2-02 | Does every claim carry a source locator? | Source ID plus printed page or sheet |
| C2-03 | Was the cited passage actually read? | Inspection receipt or excerpt, not a search snippet only |
| C2-04 | Are numbers, dates, names and territorial terms exact? | Compared against the opened source |
| C2-05 | Are negation, qualification and uncertainty preserved? | Claim text keeps limits and disputed readings |
| C2-06 | Are OCR-derived claims labeled? | OCR slice ID and verification state |
| C2-07 | Are source conflicts preserved rather than harmonized? | Conflict record with both readings |
| C2-08 | Does coverage match the approved blueprint scope? | Coverage map with gaps and exclusions |
| C2-09 | Is inference separated from observation? | `observed` versus `inferred` field or equivalent |
| C2-10 | Is Step 3 held? | `HELD_STEP3` marker |
| C2-11 | Is producer validation distinct from acceptance? | `independent_acceptance: PENDING` until a reviewer signs |
| C2-12 | Is the result revision-bound? | Output hash plus input revision |

## 4. Step 3 criteria

| ID | Criterion question | Required evidence |
| :--- | :--- | :--- |
| C3-01 | Is there an approved blueprint for the exact chapter revision? | Blueprint path, hash and approval record |
| C3-02 | Does the teaching explain background, mechanism, relationship and consequence where relevant? | Reader test or reviewer notes; no universal template |
| C3-03 | Are causal claims supported and qualified? | Claim and source mapping; uncertainty visible |
| C3-04 | Is there a compact revision companion? | Path and scope based on accepted facts |
| C3-05 | Is the exam companion separate and current? | Official pattern verified; no invented marks or PYQ attribution |
| C3-06 | Does every factual paragraph trace to a verified claim? | Prose-to-claim map |
| C3-07 | Does each visual have a stated meaning and an accessible equivalent? | Visual record plus semantic text |
| C3-08 | Does teaching work with JavaScript disabled? | Static reader proof or inspection |
| C3-09 | Do print and accessibility checks pass on the actual render? | Print proof, keyboard and assistive-technology checks |
| C3-10 | Is the authored text free of U+2013 and U+2014? | Checker output with scope |
| C3-11 | Did a qualified non-author review the exact revision? | Reviewer identity, target hash and findings |
| C3-12 | Is acceptance recorded by the designated authority, separate from build success? | Acceptance record naming the artifact hash |

## 5. Cross-cutting criteria

| ID | Criterion question | Applies to |
| :--- | :--- | :--- |
| X-01 | Are artifact path, revision and SHA-256 stated? | Every return |
| X-02 | Is the dash rule checked on authored output? | Every authored text, Markdown, HTML and SVG |
| X-03 | Are rights, privacy and source-use limits recorded? | Any source excerpt, image or external disclosure |
| X-04 | Is every claimed session, model, cost and review actual? | Every dispatch and return |
| X-05 | Is the state vocabulary exact? | Every ledger and mail |
| X-06 | Is prior accepted work preserved and the change revertible? | Every integration and repair |

## 6. Gate rules

1. Step 1 closes only when every chapter has a map, every assigned region is `MAPPED`, `PARTIAL` with an owner, or explicitly `BLOCKED`; every blocker is recorded; at least one non-author cross-lane review covers the exact revisions; and the Owner TOC disposition is recorded.
2. Step 2 starts only after Step 1 closure. A producer draft may exist as held evidence but is not promoted.
3. Step 3 starts only after Step 2 review and an approved blueprint for the exact chapter.
4. Build success, HTTP 200, syntax validity and a present filename are technical signals only. None of them closes a stage.
5. A high rubric score cannot offset a critical factual error, a missing source, a failed transfer test or an inaccessible required representation.
6. Any change to a criterion, threshold or gate requires a recorded Owner or designated architect decision, not a quiet edit to this table.

## 7. Mapping note

Where the existing repository uses R01 to R13 for research or A01 to A13 for artifact acceptance, this register supplies an additional navigation layer. If the two disagree, the existing approved matrix governs until the Owner or architect reconciles them. Record the conflict rather than overwriting either.
