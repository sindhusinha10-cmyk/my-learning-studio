# Implementor 1: start the traceable source and chapter evidence build

## Mission and first action

Build the first inspectable evidence corpus, not a summary collection and not an opaque vector database. Read `00-MASTER-EXECUTION-AND-ASSIGNMENTS.md` and `01-DATA-AND-HANDOFF-CONTRACT.md` beside this prompt. Then work in your current assigned session branch and only your new namespace `work/knowledge-base/implementor-1/**`, subject to a collision check. Do not switch branches or modify canonical books/webapp files.

Create `RUN-STATE.md` with actual input refs, source scopes, work started, errors and next ready steps. Do not write another high-level proposal instead of producing the first source/page records.

## 1. Reconcile and triage the inventory

Use Researcher 2's `inventory/SOURCE-CANDIDATES.jsonl` as a starting snapshot, not a live source of truth. Verify path availability and hashes before processing. Newly available files require new records; changed bytes require new source identity. Preserve aliases for exact duplicates.

The snapshot includes produced proofs and non-resource documents among its 237 tracked paths. The 118 source-candidate classification is a directory heuristic. Do not ingest generated lesson PDFs as independent source books or accept a filename as proof of author/edition.

Review metadata errors and encrypted/unreadable files early. Build a worklist that distinguishes source candidate, derived publication, duplicate alias, unsupported format and unresolved. Record why each object is included, deferred or excluded. A file outside resource directories can still be a legitimate source; a file inside them can be unsuitable.

Books with unofficial/informal provenance remain leads unless cleared under the project's source rules. For constitutional/legal assertions prioritize the actual legal text and accepted authorities. For current economics prioritize dated official material. Preserve rather than conceal provenance restrictions.

## 2. Ingest a small real batch now

Choose one ready pilot source and its relevant, explicit page range. Do not claim five books complete in one batch. Process page boundaries accurately, retaining PDF index and printed labels separately. Open actual pages, not only text-search hits.

Extract prose with enough surrounding context to retain conditions, exceptions and qualifications. Record footnotes and non-prose elements. For a table, preserve headers, units and cells. For a formula, preserve numerator, denominator and rounding/approximation. For a map, retain legend and describe the relationship without inventing coordinates.

If OCR fails, mark the element/page partial or unreadable and propose a targeted visual/OCR repair. An empty text result must not become a blank-page classification. Do not claim OCR ran if it did not. Do not install large or paid tooling without need/authorization.

Full extracted text and page renders should follow repository rights, size and storage conventions. Do not commit whole books, giant OCR dumps or generated caches by default. Commit manifests, bounded permitted evidence and reproducible extraction configuration. Explain how a reviewer can access the exact original locally.

## 3. Produce source-wise evidence before synthesis

For each meaningful unit, create a stable evidence record using the contract. Preserve source voice separately from your inference. Capture a qualification even if it makes the record less tidy.

If two passages conflict, retain both records and propose a relation. Do not silently choose the one matching the existing lesson. If two passages appear equivalent, compare dates, conditions, quantities and jurisdiction before deduplicating. Every merged record keeps a route to its source.

A chapter evidence manifest lists the source chapter identity, covered pages, evidence IDs and unresolved elements. It does not assert that every fact was captured merely because every page has text.

## 4. Five-topic slice progression

Use the master plan's KB-POL/HIS/ECO/GEO/LAN slices. Start whichever has accessible suitable evidence; keep others moving through inventory and source discovery.

- Polity: separate CAD draft Article 1 from later Preamble wording. Preserve draft/current article numbering and mirror limits.
- History: separate rulers, soldiers and modern-state geography. Treat exact battlefield details and 1858 implementation claims as evidence questions, not scene-writing opportunities.
- Economy: retain series/period and measurement versus mechanism. A dated textbook cannot certify today's corridor, rates or index weights.
- Geography: log the lack of a canonical local geography source rather than manufacturing one. A previously inspected mirror is a lead whose acquisition/rights/identity must be preserved. Son-to-Ganga is not Son-to-Yamuna.
- Language: locate actual relevant pages in a suitable source. Author-created minimal pairs are synthetic examples, not statements issued by a government department.

Do not force a second source or an MP anecdote to meet a count. Expand sources where an actual unresolved claim warrants it.

## 5. Build simple retrieval first

Implement local exact/keyword lookup over evidence text and locators, with structured filters. Prefer a portable implementation such as SQLite FTS5 when available. Preserve the raw evidence files and explain how to rebuild the index.

Return queries with evidence IDs, context and caveats, not just generated answers. Handle punctuation, variant spellings, scripts, article numbers and negation deliberately.

Only add vectors when an authorized local/free method is available. Record model/version/license, dimensions, chunking, corpus hash and actual results. If unavailable, state VECTOR_NOT_BUILT; do not create random vectors or call keywords embeddings. Remote upload requires explicit rights/security authorization.

Work with Auditor 3's query set without optimizing only for its visible wording. Preserve misses and incorrect retrievals. Searchability is not completeness.

## 6. Handoff outputs

For each immutable batch, produce:

- `batch-manifest.json`: source refs, selected page scope, artifact hashes and producer identity.
- `sources.jsonl`, `pages.jsonl`, `evidence.jsonl` and chapter manifests.
- `slice.json`: contract-compatible structural test input.
- `coverage.jsonl`: evidence dispositions within this batch, with explicit provisional/deferred destinations where consolidation is not ready.
- `QUESTIONS.md`: real source/extraction uncertainties and next unblocked actions.
- `EXTRACTION-REPORT.md`: tools, versions, opened scope, errors and actual checks.
- Local retrieval code/config and reproducible query output when implemented.
- A rights-aware external-AI packet after topic consolidation is reviewed; do not export restricted text first and ask permission later.

Auditor 1 receives the actual evidence batch and source access details. Auditor 2 receives the same version for consolidation. Auditor 3 receives manifests, structural input and retrieval implementation. Do not claim dispatch acknowledgment; record file publication only unless a response is actually observed.

## 7. Repair and return

Fix producer defects in a new version while preserving the reviewed input. Link each repair to the exact finding and explain which dependent outputs need retesting. If a reviewer requests a claim unsupported by available sources, report the gap instead of inventing it.

Run structural checks and your own source spot checks. Label them producer self-checks. Do not mark independent acceptance or release approval yourself.

Return full commit SHA, current branch, exact completed scope, artifact paths, tool commands/results, failures, pending review and next ready batch. Keep progressing on independent pages while one question is pending. Stop dependent acceptance for unreadable decisive text, unresolved source identity or a critical contradiction.
