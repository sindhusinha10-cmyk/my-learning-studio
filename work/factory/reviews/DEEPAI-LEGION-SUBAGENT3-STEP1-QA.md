# DeepAI Legion Subagent 3: Non-Author Step 1 QA Review

Date: 2026-11-28 (IST)
Reviewer: deepai-legion (independent non-author review; this report is not acceptance)
Scope: Chief1 T0 Task 3
Status: RESULT_READY (review findings only; independent_acceptance remains PENDING for all reviewed artifacts)

## 1. Reviewed artifacts

| Artifact | Path | Revision/context | Bytes | U+2013 | U+2014 | Verdict |
|---|---|---|---:|---:|---:|---|
| Grover book map | F:/Code by Akshat/mppsc-legion/work/factory/evidence/BOOK-MAP-GROVER-MODERN.json | 33bcfcdd context (HEAD in legion wt shows feb7f857; file present in worktree) | 47697 | 0 | 0 | PENDING (evidence-rich but Step 1 acceptance not closed) |
| Claude/Kimi crosswalk | F:/Code by Akshat/mppsc-legion/work/factory/evidence/CLAUDE-KIMI-QUESTION-CROSSWALK-01.md | 4dbbbc6c context | 6173 | 0 | 0 | PENDING |
| Stage criteria register | F:/Code by Akshat/mppsc-legion/work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md | v1.0 2026-11-27 | 7246 | 0 | 0 | PASS (as criteria register; authority note observed) |
| MH consistency audit | F:/Code by Akshat/mppsc-legion/work/factory/evidence/CHIEF2-MH01-20-CONSISTENCY-AUDIT-01.md | 2026-11-27 | 10049 | 0 | 0 | PASS (audit form honest; findings only) |
| MH-01..20 c1-source-map.json | see Section 4 | read across worktrees | varies | 0 | 0 | MIXED (see per-chapter) |

## 2. Method and limits

- Read-only review. No source PDFs were re-OCRed for this review. No chapter was accepted.
- Dash check: scanned reviewed files for U+2013 and U+2014 by character count; all reviewed files returned 0/0.
- C1 criteria used: work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md (C1-01..C1-12).
- MH map locations read:
  - MH-01..04: F:/Code by Akshat/mppsc-legion/data/modern-history/v2/mh-01..04/c1-source-map.json
  - MH-05..12, MH-17..20: F:/Code by Akshat/mppsc deepai/data/modern-history/v2/... (main repo, untracked files; read-only inspection)
  - MH-13..16: C:/Users/Aksha/AppData/Local/Temp/squad54-wt/data/modern-history/v2/...
- Limit: I did not open the Grover PDF copy outside the repo path claim; I reviewed the map's declared evidence fields. I did not independently verify every printed-page anchor against rendered PDF pages.

## 3. Artifact findings

### 3.1 BOOK-MAP-GROVER-MODERN.json

Observed strengths:
- Has schema_version, status (PROPOSED_EVIDENCE_OCR_STEP1_OPEN), generated_by, source identity tuple fields (title, authors, path, sha256, sha256_source, pdf_pages, byte_size, sha256_verified_against_copy).
- Declares text layer unusable (Telegram watermark) and OCR run details (Windows.Data.Pdf + Windows.Media.Ocr, en-US, 1600px render width, 616 pages recognised, chunks, watermark removal, devanagari not recoverable).
- Separates physical_page vs printed_page and states no-offset model; records opening-leaf rule.
- Contains 51 chapters, topic_anchors, appendices, mh_alignment, coverage_gaps, limitations, verification sections.
- Sample chapter 0 includes physical_start/end, printed_start/end, printed_start_basis/end_basis, mh_chapters. This is good C1-04/C1-03 evidence shape.

Findings / repairs:
- F-GROVER-01 (MEDIUM): `has_blockers` top-level field is absent; coverage_gaps/limitations exist but C1-07 asks for explicit blocker classification with evidence. Repair: add explicit blocker entries with class (`BLOCKED_ENCRYPTED`, `BLOCKED_MISSING_CORPUS`, `OCR_PENDING` as applicable) or map existing limitations to C1-07 vocabulary. Retest: confirm every unread/unreliable region has a C1-07 class and evidence path/attempt.
- F-GROVER-02 (MEDIUM): C1-02 edition/version is partially satisfied (title includes "32nd edition") but no title-page/metadata observation artifact is cited beyond the title string. Repair: add title-page sheet/physical page observation or metadata screenshot/hash note. Retest: reviewer can locate edition evidence.
- F-GROVER-03 (LOW): C1-11 HELD_STEP2/HELD_STEP3 markers are not explicit top-level fields in the map. Status says PROPOSED_EVIDENCE_OCR_STEP1_OPEN, which implies hold, but explicit markers are clearer. Repair: add `held_step2: true`, `held_step3: true` or equivalent explicit fields. Retest: grep for HELD_STEP2/HELD_STEP3.
- F-GROVER-04 (LOW): `copy_used` points to an external local path (F:/Code by Akshat/mppsc/history/resource/modern/...). Good for provenance, but not portable. Repair: keep as provenance note; ensure corpus-relative path remains primary.
- F-GROVER-05 (INFO): independent_acceptance is not present in the file; status is PROPOSED. This is correct for Step 1 open. No self-acceptance.

### 3.2 CLAUDE-KIMI-QUESTION-CROSSWALK-01.md

Observed strengths:
- Clear provenance: date, author, status PROPOSED_CROSSWALK_RESULT_READY, independent_acceptance PENDING for researcher2.
- Cites inspected sources with line ranges for Claude/Kimi docs and 077/07 targets.
- Maps P0-P16 stops to 077 stage files, 07 criteria, disposition, and current state. Includes ADAPTED/RETAINED/DEFERRED labels.
- Explicitly notes 078 1858 sample is demo-only, not chapter standard. Notes no AI simulation for P15.

Findings / repairs:
- F-CROSSWALK-01 (MEDIUM): C1-03/C1-04 style locator discipline is weaker for the crosswalk itself because it cites line ranges in source docs but does not include file hashes/sizes for those inspected source files. Repair: add SHA-256/bytes for each inspected input file. Retest: hashes reproducible.
- F-CROSSWALK-02 (LOW): "Current state" column contains operational claims (e.g., "20/20 text-layer maps pushed; Grover 33bcfcdd; NCERT/11 slides OCR_PENDING", "0/20 independently accepted"). These are useful but should be treated as time-bound snapshots. Repair: add "as-of" timestamp per volatile claim or reference a status artifact. Retest: claims match coordination/status records at cited time.
- F-CROSSWALK-03 (INFO): No U+2013/U+2014 found. Good.

### 3.3 MH-01..20 Step 1 source maps (C1-01..C1-12)

Summary table:

| MH | Path root | Bytes | Status/c1_status | indep_accept | sources | topics | gaps | blockers | locator_ext | U+2013/14 | Verdict |
|---:|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| MH-01 | legion | 9393 | RESULT_READY | PENDING | 4 | 3 | 1 | 6 | yes | 0/0 | PENDING |
| MH-02 | legion | 7235 | RESULT_READY | PENDING | 4 | 1 | 1 | 6 | yes | 0/0 | PENDING |
| MH-03 | legion | 8859 | RESULT_READY | PENDING | 5 | 2 | 1 | 6 | yes | 0/0 | PENDING |
| MH-04 | legion | 10231 | RESULT_READY | PENDING | 4 | 3 | 1 | 6 | yes | 0/0 | PENDING |
| MH-05 | main(untracked) | 11799 | c1_status=RESULT_READY | null | 8 | 10 | 0 | 1 | yes | 0/0 | PENDING |
| MH-06 | main(untracked) | 12825 | null | null | 9 | 0 | 0 | 0 | yes | 0/0 | FAIL (schema incomplete) |
| MH-07 | main(untracked) | 10445 | c1_status=RESULT_READY | null | 7 | 7 | 0 | 2 | yes | 0/0 | PENDING |
| MH-08 | main(untracked) | 13973 | c1_status=RESULT_READY | null | 2 | 9 | 0 | 2 | yes | 0/0 | PENDING |
| MH-09 | main(untracked) | 3130 | C1_PARTIAL_OCR_DEBT | null | 8 | 6 | 0 | 2 | no | 0/0 | PENDING/BLOCKED |
| MH-10 | main(untracked) | 3229 | C1_PARTIAL_OCR_DEBT | null | 8 | 7 | 0 | 3 | no | 0/0 | PENDING/BLOCKED |
| MH-11 | main(untracked) | 2804 | C1_PARTIAL_OCR_DEBT | null | 8 | 7 | 0 | 3 | no | 0/0 | PENDING/BLOCKED |
| MH-12 | main(untracked) | 3180 | C1_PARTIAL_OCR_DEBT | null | 8 | 9 | 0 | 3 | no | 0/0 | PENDING/BLOCKED |
| MH-13 | squad54-wt | 34923 | c1_status=RESULT_READY | PENDING | 9 | 8 | 1 | 4 | yes | 0/0 | PENDING |
| MH-14 | squad54-wt | 25680 | c1_status=RESULT_READY | PENDING | 9 | 6 | 2 | 4 | yes | 0/0 | PENDING |
| MH-15 | squad54-wt | 33866 | c1_status=RESULT_READY | PENDING | 9 | 7 | 1 | 4 | yes | 0/0 | PENDING |
| MH-16 | squad54-wt | 32597 | c1_status=RESULT_READY | PENDING | 9 | 8 | 2 | 4 | yes | 0/0 | PENDING |
| MH-17 | main(untracked) | 1516 | C1_DONE_FOR_PHASE_GATE_A; OCR_PENDING for listed sources | null | 1 | 6 | 0 | 3 | no | 0/0 | PENDING/BLOCKED |
| MH-18 | main(untracked) | 1401 | C1_DONE_FOR_PHASE_GATE_A (partial reads flagged) | null | 1 | 6 | 0 | 2 | no | 0/0 | PENDING/BLOCKED |
| MH-19 | main(untracked) | 995 | C1_DONE_FOR_PHASE_GATE_A (partial reads flagged) | null | 1 | 4 | 0 | 2 | no | 0/0 | PENDING/BLOCKED |
| MH-20 | main(untracked) | 1828 | C1_DONE_FOR_PHASE_GATE_A (merger dates are GAPS) | null | 1 | 5 | 0 | 3 | no | 0/0 | PENDING/BLOCKED |

Key findings:

- F-MH-01 (HIGH): Schema fragmentation across squads. MH-01-04 use `status/step/step2_started/independent_acceptance/sources_used/topics_source_located/locators/gap_candidates/blockers`. MH-05,07,08 use `c1_status/book_mappings/subtopics/ocr_dependencies/step1_locator_extension`. MH-06 has only `chapter_id,sources,notes,step1_locator_extension`. MH-09-12 have no locator extension and no independent_acceptance. MH-13-16 have `c1_status/independent_acceptance/step1_full_sources/source_inventory/gaps_for_step2`. MH-17-20 are very thin with `book_mappings/subtopics/ocr_dependencies/c1_status` only. This makes automated C1 compliance checks unreliable. Repair: define one canonical Step 1 map schema (or a validator that accepts known variants) and normalize. Retest: all 20 maps pass a single schema validator and C1 field checklist.
- F-MH-02 (HIGH): MH-06 is schema-incomplete. It lacks status/c1_status, independent_acceptance, topics, blockers, and explicit hold markers. It has 9 sources and a locator extension, but acceptance/review fields are missing. Repair: bring MH-06 up to minimum C1 schema with explicit status, independent_acceptance=PENDING, blockers/gaps (even if empty with reason), and held markers. Retest: MH-06 passes same C1 checklist as peers.
- F-MH-03 (HIGH): C1-04/C1-03 locator evidence is uneven. MH-09-12,17-20 have no locator extension/locators/step1_full_sources. For Step 1, "printed page and PDF sheet separate, observed fields" and "extraction method plus a rendered page sample" must be evidenced. Repair: add locator extension or explicit BLOCKED/NOT_RUN per region with evidence. Retest: every chapter has per-region locator evidence or explicit blocker.
- F-MH-04 (MEDIUM): Independent acceptance is missing/null for MH-05-12,17-20. MH-01-04,13-16 explicitly say PENDING, which is correct. Missing field is ambiguous. Repair: set `independent_acceptance: "PENDING"` explicitly everywhere. Retest: no null/missing acceptance field.
- F-MH-05 (MEDIUM): Step 2/3 hold markers are not explicit in most maps. MH-01-04 have `step2_started:false` but no explicit HELD_STEP3 field. Others lack both. C1-11 requires explicit HELD_STEP2 and HELD_STEP3 markers. Repair: add explicit hold markers. Retest: grep confirms markers in all 20.
- F-MH-06 (MEDIUM): MH-17-20 are very thin (995-1828 bytes) with only 1 source mapping and no locator detail. They claim C1_DONE_FOR_PHASE_GATE_A variants but also flag OCR pending/partial reads/gaps. This is internally tense. Repair: either provide locator-level evidence for the phase-gate claim or downgrade status to PARTIAL/BLOCKED with explicit region coverage. Retest: status matches evidence.
- F-MH-07 (LOW): MH-09-12 are marked C1_PARTIAL_OCR_DEBT - honest, but they should also carry explicit blocker classes per C1-07 and region coverage per C1-05. Repair: add structured blocker records and region coverage table.
- F-MH-08 (INFO): No U+2013/U+2014 found in any of the 20 maps. Good.

## 4. C1-01..C1-12 quick matrix (reviewer assessment)

| C1 | Criterion | Grover map | Crosswalk | MH maps (overall) | Notes |
|---|---|---:|---:|---:|---|
| C1-01 | Source identity tuple | PASS | PARTIAL | PARTIAL | Grover has strong identity; crosswalk lacks file hashes; MH maps vary by schema |
| C1-02 | Edition/version recorded | PARTIAL | N/A | PARTIAL | Grover gives "32nd edition" but no title-page observation artifact; MH maps inconsistent |
| C1-03 | Region actually readable | PARTIAL | N/A | PARTIAL | Grover declares OCR method/sample; MH 09-12,17-20 lack locator evidence |
| C1-04 | Printed page and PDF sheet separate | PASS | N/A | FAIL/MIXED | Grover good; many MH maps lack explicit dual locators |
| C1-05 | Region coverage complete for chapter | PARTIAL | N/A | FAIL/MIXED | No explicit MAPPED/PARTIAL/BLOCKED/NOT_RUN coverage table in most MH maps |
| C1-06 | Source-derived topics separated from gap candidates | PARTIAL | N/A | PARTIAL | MH-01-04,13-16 have gaps/topics; MH-05-12,17-20 inconsistent |
| C1-07 | Blockers classified with evidence | PARTIAL | N/A | PARTIAL | Grover has limitations but not C1-07 class labels; MH blockers vary |
| C1-08 | Unread regions disclosed | PARTIAL | N/A | PARTIAL | Grover has coverage_gaps/limitations; MH maps uneven |
| C1-09 | Chapter agrees with candidate skeleton | NOT_RUN | PASS (maps to 077) | NOT_RUN | Needs skeleton diff per chapter; not performed in this review |
| C1-10 | Legacy references join to real files | N/A | N/A | PARTIAL | MH maps reference legacy files; joinability not fully verified here |
| C1-11 | Step 2 and Step 3 held | PARTIAL | N/A | FAIL/MIXED | Explicit HELD_STEP2/HELD_STEP3 markers missing in most maps |
| C1-12 | Zero U+2013/U+2014 in authored text | PASS | PASS | PASS | All reviewed files 0/0 |

Overall Step 1 verdict: **NOT ACCEPTED / PENDING**. No reviewed artifact is independently accepted by this review. This report is findings only.

## 5. Repairs required before Step 1 closure claim

1. Normalize MH-01..20 Step 1 map schema (or publish an accepted variant schema + validator).
2. Fix MH-06 schema incompleteness (status, acceptance, blockers/gaps, holds).
3. Add explicit locator evidence or explicit blocked-region records for MH-09-12,17-20.
4. Add explicit `independent_acceptance: PENDING` and `HELD_STEP2/HELD_STEP3` markers in all MH maps.
5. Add C1-07 blocker classification vocabulary to Grover map and MH maps.
6. Add inspected-file hashes/sizes to crosswalk volatile claims or cite status artifact.
7. Re-run zero-dash check after any repair (currently clean).

## 6. Retest checklist

- [ ] All 20 MH c1-source-map.json files pass a single schema/C1 checklist.
- [ ] Every MH map has explicit independent_acceptance (PENDING or reviewer-signed) and HELD_STEP2/HELD_STEP3.
- [ ] Every mapped region has dual locator (printed page + PDF sheet) or explicit BLOCKED/NOT_RUN with evidence.
- [ ] Grover map has explicit C1-07 blocker classes and edition evidence observation.
- [ ] Crosswalk volatile state claims are timestamped or anchored to status artifacts.
- [ ] Zero U+2013/U+2014 across all repaired files.
- [ ] Non-author reviewer signs exact artifact hashes/revisions; no self-acceptance.

## 7. Evidence commands used (reproducible)

- Dash scan: Python char count for U+2013/U+2014 over reviewed files.
- MH map summary: Python script reading c1-source-map.json from legion/main/squad54-wt paths; extracted status/c1_status/independent_acceptance/step/sources/topics/gaps/blockers/locator_ext/dashes.
- Grover spot check: Python JSON load; inspected top-level keys, source keys, chapter 0 keys, chapter count (51), ocr_run/coordinate_conventions keys, status.

## 8. Honesty statement

I did not accept any artifact. I did not modify reviewed source artifacts. I did not verify every Grover chapter anchor against the PDF render. MH-05..12,17-20 were read from F:/Code by Akshat/mppsc deepai (untracked main-repo files) and MH-13..16 from C:/Users/Aksha/AppData/Local/Temp/squad54-wt; those paths are reported for transparency. Findings are based on observed file contents at review time.
