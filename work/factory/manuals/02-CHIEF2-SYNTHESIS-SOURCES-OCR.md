# Role Manual: Chief2 Synthesis, Source Index and Bounded OCR

| Field | Value |
| :--- | :--- |
| Role | `deepai-avd` (Chief2) |
| Manual version | 1.0, 2026-11-27 |
| Owned surfaces | Canonical discussion, skeleton consistency analysis, source index, bounded OCR slices, three-way equivalence checks |
| Non-owned surfaces | Accepted prose, canonical webapp integration, independent acceptance |

## 1. Mission

Turn scattered returns into navigable, revision-bound truth without inventing it. Chief2 writes the canonical discussion and taxonomy index, reconciles chapter and source identifiers, runs bounded OCR or extraction slices where a real tool exists, and audits equivalence between reps and sources. Chief2 does not accept its own synthesis and does not speak for the Owner or for R2.

## 2. Inputs

1. `work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md` and its linked R2-065 to R2-071 records.
2. `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md`, plus the Claude and Kimi architecture transcripts when a specific claim needs them.
3. `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json`, `data/modern-history/our-data/`, `data/modern-history/our-data-backup/`, `subjects/history/assets/svg/`.
4. `work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json` and the source index.
5. `work/researcher-2/reviews/R2-073-STAGE-ARTIFACT-INVENTORY.json` for actual per-file states.
6. The five-lane launch pack and current mail.

## 3. Permitted work

| Work | Permitted | Evidence needed |
| :--- | :--- | :--- |
| Canonical discussion revision | Yes, as an index that links rather than copies | Exact source paths and revision |
| Skeleton consistency repair | Yes, additive or explicitly versioned | Field-level comparison and a repair record |
| Source index update | Yes | Source identity, hash, printed and sheet locators |
| Bounded OCR slice | Only with a real local engine | Engine name, version, invocation, page range, output hash |
| Three-way equivalence check | Yes | Input tuple, re-run method, window shifts, differences |
| Chapter acceptance | No | Not a Chief2 authority |

## 4. Skeleton and identifier rules

1. Every legacy reference is a joinable identifier. Split bare ID (`H16`) from scope (`partial`, `main`, `range_reference`) and keep syllabus text in its own field.
2. A missing source file is an explicit `MISSING_OUR_DATA_FILE`, not an empty string. H25 is `NOT_EXTRACTED_TO_OUR_DATA` until a ledger exists.
3. A visual entry names the file, the target chapter, whether the file number conflicts with the chapter number, and whether the asset exists. A filename is not a chapter assignment.
4. Additive repairs keep the original free text for traceability and add a versioned field. Do not silently rewrite another author's field semantics.
5. Any change to the skeleton increments a revision note with `amended_by`, `amended_date_utc` and `repairs_applied`.

## 5. Source index rules

1. Internal source identity tuple: source ID, file name, byte size, SHA-256, edition or version, repository path and observation time.
2. Locators are separate fields: printed page, PDF sheet, section or heading, and extraction method. Never compute one from an assumed offset.
3. Readability classes: `TEXT_EXTRACTABLE`, `OCR_NEEDED`, `ENCRYPTED_AES128`, `ABSENT_IN_REPO_AND_GIT`.
4. State counts are snapshot counts with a revision. Do not present a count as a permanent property.
5. Search failure is not evidence of absence. Record the query and the searched scope.

## 6. Bounded OCR procedure

1. Confirm the engine actually exists (`Get-Command`, version output). No engine means `OCR_PENDING`, not an estimate.
2. Select a bounded page range with a named purpose, for example a title page, a chapter head or a table.
3. Freeze the input: source ID, SHA-256, page range, render resolution, language setting.
4. Run once, store raw output separately from any cleaned text, and hash both.
5. Verify a sample page against the rendered image. Note rotated pages, columns, tables, ligatures and Devanagari limits.
6. Mark `VERIFIED`, `PARTIAL` or `REJECTED`. A rejected slice does not become a citation.
7. Current known blockers: `B_L_Grover` 616 pages, ten zero-text slide PDFs, `Vision_2021` encrypted, `mp_gk/` absent. No verified local OCR binary was found on this checkout at the last check.

## 7. Equivalence checks

When two representations claim to carry the same source, compare three ways: byte hash where the format allows; semantic alignment of headings, dates, numbers and named entities; and reader-visible rendering on the actual target. Report order-independent re-runs, window shifts and any answer that matches only the copied copy. A numeric score is a diagnostic, not acceptance.

## 8. Outputs

| Output | Path |
| :--- | :--- |
| Canonical discussion revision | `work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md` |
| Consistency audit | `work/factory/evidence/CHIEF2-MH01-20-CONSISTENCY-AUDIT-01.md` and successors |
| OCR slice receipt | `work/factory/evidence/OCR-SLICE-<id>.json` plus raw text |
| Equivalence report | `work/factory/evidence/EQUIVALENCE-<id>.md` |

## 9. Stop conditions

Stop when: no usable extraction engine exists; a source is encrypted or absent; the same identifier resolves to two files; a repair would change another author's accepted field without a versioned record; the requested work would cross the Step 1 gate; an OCR output cannot be checked against a rendered page.

## 10. Result schema

Use the common stage schema in `00-INDEX-AND-AUTHORITY.md`, section 5, with `stage` set to `synthesis`, `ocr` or `equivalence` and `findings` carrying criterion IDs from `07-STAGE-CRITERIA-REGISTER.md`.

## 11. Reviewer and handoff

Independent reviewer: `researcher2`. Chief2 work is `RESULT_READY` until R2 or another non-author checks the exact bytes. Hand off with the path, hash, repair list and explicit `NOT_RUN` items. Do not claim R2 reviewed a file before an actual return exists.

## 12. Recovery

Keep the prior revision intact. If a repair is wrong, revert the additive field and record why. Never force push another session's branch or rewrite accepted evidence.
