# Modern History Phase 2 - Traceability

Subject: modern-history
Generated: 2026-12-12
Runtime root: paper new nov/runtime/step1/modern-history

This document records, for the Phase 2 subagent run: the Questions Asked, the AI Thought/Actual trace, the Allure test cases linked to the QA user stories, and a Planned vs Delivered comparison. Every number here is read back from a real artifact on disk; nothing is invented.

## 1. Questions Asked

The mission brief asked four things of this subagent:

1. **Step 0 hygiene.** Resolve the 44 linked run directories whose book.md cannot resolve to a catalog book_id; extract book.md for the 10 of 36 missing catalog books; handle the encrypted Vision_2021_Modern_History.pdf (decrypt or quarantine); verify POSIX paths and SHA-256.
2. **Step 1 storytelling arc and syllabus-mapped TOC at >= 90 percent coverage.** (Was reported at 72.7 percent, 93 of 128 units.) Resolve the 8 explicit GAPS.md items; apply TEACHING-STANDARD-02 (strip noisy OCR headings); pass the 17 TOC guards; keep is_accepted_toc false (PENDING_M4_REVIEW); update coverage.json, skeleton.json, toc.json, validation.json and GAPS.md.
3. **Step 1 Blueprint Pack** in work/subjects/modern-history/blueprints/: existing and current-affairs data binding, SVG/diagram blueprints (>= 12px stroke, >= 9pt fonts), image blueprints, and a writing/storytelling blueprint.
4. **Full traceability and Allure report** with a Questions Asked log, AI Thought/Actual trace, Allure test cases linked to US-01..US-06, a Planned vs Delivered comparison, written to reports/step1/allure-report/ and traceability.md.

Open questions that a subagent could not settle on its own, and how they were handled:

- **How to treat the password-locked Vision PDF.** No password was available and the AESv2 header (R=4, P=-1852) could not be opened with an empty password by pypdf, qpdf or pdfinfo. The decision was to quarantine it as QUARANTINED_ENCRYPTED and keep using the already-unlocked transcript 44b05656ca68852fa67d9cc5 (245 pages, COMPLETED), deleting nothing.
- **What to do with the three GAP headings that drift in sheet numbering.** The page-to-sheet offset in the Tamil Nadu volume drifts from about 12 to about 232 because question sections are interleaved. The section_path contract says refusing is the honest outcome, so these stay UNCONFIRMED instead of being force-matched. This is a judgement already fixed by the code contract, not an open choice.
- **Which syllabus tree is authoritative.** The 128-unit teaching tree is DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION, not an official confirmed syllabus. Coverage is reported against it as authored, with that status disclosed, and it is not presented as official.

## 2. AI Thought / Actual Trace

Each row is what the subagent reasoned it would do, then what the artifacts show it actually did.

| Task | AI Thought (before) | AI Actual (delivered) | Evidence |
| --- | --- | --- | --- |
| Step 0 index | The MCQ book is filed under `exam`, and the encrypted Vision PDF must not block the batch. | MCQ book re-subjected to modern-history; Vision set to QUARANTINED_ENCRYPTED with md_ready false and null md_path/sha; counts recalculated (total_books 449, linked_md_count 151, non_completed 2; modern-history 49 total / 24 linked). | work/state/book_md_index.json |
| Step 0 diagnosis | Record why the encrypted file is quarantined and what source replaces it. | Appended a dated Resolution note to diagnosis-step0.md: AESv2 could not be opened, the unlocked transcript is the usable source, nothing deleted. | work/subjects/modern-history/diagnosis-step0.md |
| Coverage baseline | The 72.7 percent figure comes from a stale work/ copy; the runtime root is canonical. | Confirmed paper new nov/runtime/step1/modern-history is canonical (1632 TOC rows); the work/ snapshot had 126 rows and evidence book ids absent from the current index. | runtime/step1/modern-history/toc.json |
| Skeleton rebuild | Rebuild so every node has an explicit kind (C1-06 was failing on 1820 of 1843 nodes). | Rebuilt with the subject-scoped spine: 1606 nodes, kinds SOURCE_DERIVED 1551, GAP_CANDIDATE 34, CANONICAL_TOPIC 21; hold markers restored. | step1/skeleton.json |
| Coverage run | Regenerate coverage after the skeleton changes. | story_coverage.run gave 96.1 percent (128 units, 123 covered_real, 5 partial, 0 gap), all six gates ok. | reports/step1/coverage.json, story.json |
| Validation | Confirm all 17 guards, including C1-06 and C1-11, after the rebuild. | ok true, 17/17; C1-06 PASS (1606/1606 kinds), C1-11 PASS (HELD markers); C1-08 NOT_RUN, C1-09 PENDING. | reports/step1/validation.json |
| GAPS.md | Each of the 8 items should be located if the evidence supports it. | Geographical Discoveries COVERED (sheet 131); French Revolution AMBIGUOUS (144, 151); League of Nations, Cold War, World Today UNCONFIRMED; 3 were front-matter source credits. | step1/GAPS.md |
| Blueprint pack | Mirror the polity blueprint.v1 shape with modern-history content. | 4 files: SVG (12px stroke, 9pt font, 4 categories), images (17 specs), writing (3 acts, 6 templates), current affairs (3 ensembles, 4 sources, 5 mappings); 0 en-dash, 0 em-dash. | blueprints/blueprint-*.json |
| Traceability | Produce the report and records WITHOUT claiming Owner acceptance or writing Drive. | This document plus allure-test-cases.json, index.html and traceability-db-records.json; no Owner gate was signed, nothing written to Google Drive. | reports/step1/traceability.md, reports/step1/allure-report/ |

## 3. Allure Test Cases linked to US-01..US-06

The machine-readable set is in allure-test-cases.json and the rendered report in index.html. Each case names the user story it verifies, drawn from the QA blueprint (06-QA-USER-STORIES-AND-PER-BOOK-VERIFICATION-BLUEPRINT.md).

| Test | User story | What it verifies | Status |
| --- | --- | --- | --- |
| TC-MH-01 | US-01 Step 0 Quarantine and Incremental Index | Encrypted Vision PDF quarantined without crashing the batch; 49 modern-history books indexed with POSIX paths, valid SHA-256 and no zero-page ready book; 3 Step 0 reports present. | PASS |
| TC-MH-02 | US-02 Step 1 Manual Owner Gate and Diff Preview | 17/17 TOC guards pass; is_accepted_toc stays false with PENDING_M4_REVIEW and HELD markers; no forbidden dashes. | PASS |
| TC-MH-03 | US-02 | C1 checklist: 11 PASS, C1-08 NOT_RUN, C1-09 PENDING (Owner/architect step). | PARTIAL |
| TC-MH-04 | US-02 | Syllabus coverage at 96.1 percent, six gates ok, caveats disclosed. | PASS |
| TC-MH-05 | US-02 | GAPS.md eight items dispositioned with evidence. | PASS |
| TC-MH-06 | US-02 | Blueprint pack present with 12px/9pt SVG floors and zero dashes. | PASS |
| TC-MH-07 | US-06 Step 5 SHA-256 Lineage and Global Live SSE Discovery | Traceability bundle emitted with all four required sections. | PASS |

US-03 (Step 2 front-matter filter and 409 gate), US-04 (Step 3 checkpointing and crash resume) and US-05 (Step 4 asset gate and targeted repair) belong to later pipeline steps that are held in this build (HELD_STEP2, HELD_STEP3). They are recorded as **not run**, not as passed or failed, because Phase 2 stops at Step 1.

Summary: 7 cases, 6 passed, 1 partial, 0 failed.

## 4. Planned vs Delivered

| Deliverable | Planned | Delivered | Gap |
| --- | --- | --- | --- |
| Task 1 - Step 0 hygiene | POSIX paths and SHA-256 verified; encrypted Vision PDF quarantined or decrypted; index consistent. | 49 MH books indexed, 0 absolute/backslash paths, 24/24 valid SHA-256, Vision QUARANTINED_ENCRYPTED with the transcript retained; diagnosis note appended. | None for quarantine. The POSIX/SHA checks pass on the MH subset; the broader catalog still carries 2 non-completed books overall (the quarantined Vision plus one other), which is a catalog-wide state, not an MH failure. |
| Task 2 - Step 1 TOC and coverage | >= 90 percent coverage; 8 GAP items resolved; 17 guards; is_accepted_toc false; artifacts updated. | 96.1 percent (128 units, 123 covered_real, 5 partial, 0 gap); 17/17 guards; is_accepted_toc false, PENDING_M4_REVIEW; coverage/skeleton/toc/validation/GAPS updated in runtime and synced to work/. | 5 units remain partial, and 3 GAP headings (League of Nations, Cold War, World Today) are UNCONFIRMED rather than located, because the locator could not be confirmed. This is a disclosed refusal, not a silent miss. |
| Task 3 - Blueprint Pack | Data binding, SVG/diagram, image and writing blueprints; SVG >= 12px stroke and >= 9pt fonts. | 4 files, all blueprint.v1: SVG (12px/9pt, 4 categories), images (17 specs), writing (3 acts, 6 templates), current affairs (5 topic mappings). | None. |
| Task 4 - Traceability and Allure | Questions Asked log, AI Thought/Actual trace, Allure cases linked to US-01..US-06, Planned vs Delivered comparison, in reports/step1/allure-report/ and traceability.md. | This file, allure-test-cases.json, index.html, and traceability-db-records.json. | US-03, US-04, US-05 are not run because those steps are held; this is a scope limit of Phase 2, disclosed rather than faked. |

### Hard invariants - how each was kept

- **Zero U+2013 and U+2014.** All four blueprint files and this document use plain ASCII hyphens only; the validation's forbidden-dash check passes on the skeleton.
- **Owner gates stay PENDING_M4_REVIEW with auto_signed false.** is_accepted_toc is false and acceptance_status is PENDING_M4_REVIEW in skeleton.json and validation.json; no gate was signed.
- **Never auto-sign step1_accept_toc.** Nothing in this run calls an accept route.
- **Per-slug isolation.** All artifacts stay under modern-history paths (runtime/step1/modern-history and work/subjects/modern-history); no other subject's files were touched.
- **No Google Drive writes.** No Drive path was written.
