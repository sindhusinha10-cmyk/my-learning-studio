# Knowledge Base Audit: Polity Vector Store

Date: 2026-11-18 (IST)
Target: `subjects/polity/00-source-vault/knowledge_vectors.sqlite`
Verdict: NOT EVIDENCE-GRADE, DO NOT REUSE FOR CLAIM VALIDATION

## What exists

| Property | Observed value |
|---|---:|
| File size | 851,968 bytes |
| Tables | 1 (`chunks`) |
| Rows | 205 |
| Distinct chapter IDs | 41 |
| Vector dimension | 256 |
| Distinct source JSON values | 41 |
| Distinct fact JSON values | 41 |
| Distinct chapter parts | 10 |

Columns: `chunk_id`, `chapter_id`, `chapter_title`, `part`, `module_name`, `text`, `sources_json`, `facts_json`, `vector_json`.

## Why it is not evidence-grade

1. Every sampled chunk carries the same three generic fact types: `constitutional_text`, `case_law`, and `state_nuance`. That pattern is applied even to ancient and medieval history chapters where a "landmark Supreme Court bench holding" cannot exist.
2. The first chapter, Trading Company Rule 1600 to 1765, cites Laxmikanth page 30 for multiple chunks. A single repeated page number is not a claim locator.
3. Source records contain book title, author, section, and page only. They do not contain edition identity beyond a label, file hash, PDF page index, printed page image, quotation, or verification state.
4. The source labels include `Physics Wallah Udaan Polity 2026`, `Ghatna Chakra Purvavlokan Polity 2026`, and `CivilsDaily Smash Mains X-Factor Polity`. These are not the canonical authorities named in `AGENTS.md`.
5. The store contains no review record, no claim ID, no evidence status, and no mapping to a source page that was actually opened.
6. The vector is a retrieval aid only. It cannot establish truth, edition, page, or rights.

## Consequence

The store may be used only as a discovery index after its source records are rebuilt and audited. It must not be used to validate a claim, to generate a citation, or to satisfy a source gate.

## Required repair

1. Define the canonical source registry for Polity with exact edition, file hash, rights state, and physical page count.
2. Rebuild chunks from actual opened pages, not from generic templates.
3. Store claim IDs, printed page, PDF page index, exact locator, bounded quotation or paraphrase, and verification status.
4. Remove or quarantine every generated fact that is not traceable to an opened source.
5. Add a gold-set retrieval test before making any recall claim.
6. Bind each accepted chunk to a review record and a revision hash.

## Current gate effect

This does not block the 1858 pilot, which has its own evidence packet. It does block any claim that the Polity knowledge base is ready, audited, or reusable.

## Independent audit result

Task: `factory-wave2-kb-audit-20261118-d1`
Model: `deepai/qwen-3.8-flash`
Status: completed
Access: read-only SQLite URI, no writes

The independent auditor reached the same controlling verdict: the store is not evidence-grade and must be quarantined from claim, citation, and locator duties.

### Independently confirmed by the Lead

- File size: 851,968 bytes.
- File SHA-256: `0e87cea9427a0c7efff1760ec9f1f90b1c98ed5fbdb601640563fb823a72678e`.
- One table, `chunks`; 205 rows; 41 distinct chapter IDs; five chunks per chapter.
- All 205 texts contain the same boilerplate tail sentence.
- All 615 fact objects fall into three templates: 205 `constitutional_text`, 205 `case_law`, and 205 `state_nuance`.
- Five source labels only: Laxmikanth 8th edition, Ghatna Chakra preview, Physics Wallah Udaan, CivilsDaily Smash Mains, and S. G. Subramanian.
- Zero source rows for CAD, official Constitution text, Basu, Pandey, Austin, Ambedkar, or any other primary authority.
- Twelve numeric Laxmikanth chapters satisfy `page = (chapter_id + 1) * 15` with no exception.
- The store contains no file hash, edition identity beyond a label, PDF page versus printed page pair, rights status, review status, or embedding model identity.

### Arithmetic correction to the independent report

The report says "43 of 39 distinct page values are reused across chapters." That sentence is internally inconsistent. The Lead recomputation gives:

- 43 distinct `(book, page)` pairs in total.
- 8 of those 43 pairs are reused by more than one chapter.
- 39 distinct page numbers in total.
- 9 of those 39 page numbers are reused across chapters.
- The maximum reuse is four chapters on one page.

The forensic finding stands. The exact sentence must not be quoted.

### Reported by the independent auditor, not re-run by the Lead

These findings are accepted as auditor observations pending a second check:

- The 15-chunk sample and its TOC-fragment section strings.
- Cosine similarity ranges within and across chapters.
- The exact count and content of keymap facts.
- The direct contradiction between the store's Laxmikanth page 420 assignment and the opened Article 136 register page.

They do not change the verdict because the confirmed facts already establish that the store cannot be used as a source.

## Quarantine rule

Until rebuild:

1. Every row is `NO_CLAIM` and every page is `UNVERIFIED_PLACEHOLDER`.
2. No page number, quotation, case holding, amendment number, or date from this store may enter learner copy, a keymap verification, or an exam answer as sourced.
3. No statement of the form "Laxmikanth says at page X" may use a value from this store.
4. Physics Wallah Udaan and CivilsDaily Smash Mains are `NON_CANONICAL_LEAD_ONLY`.
5. The vault README claim of "Phase 1 Complete" must be downgraded to `STUB` until the rebuild passes review.
6. No raw page text or page image may be exported while rights remain unresolved.

## Rebuild sequence

1. Freeze the current database hash as the pre-rebuild artifact.
2. Create a source identity layer with path, SHA-256, physical page count, edition evidence, text-layer state, and rights state.
3. Quarantine non-canonical labels.
4. Rebuild chunks from actual extracted passages, not from chapter and module grid cells.
5. Populate facts from keymaps only after each fact has an opened page row or an explicit lead-only flag.
6. Record the embedding model and version for every vector.
7. Add `source_id`, `pdf_page`, `printed_page`, `extraction_method`, `rights_status`, `review_status`, `claim_status`, `reviewer`, and `review_ref`.
8. Require an independent opened-page sample before any locator becomes `VERIFIED`.
9. Run the rebuild through the Topic Knowledge Pack pipeline, not whole-library cataloging.

## Gate effect

The Polity knowledge base remains blocked for sourcing. The 1858 pilot is unaffected because it uses its own evidence packet.

The next safe Polity action is containment and source identity, not retrieval.
