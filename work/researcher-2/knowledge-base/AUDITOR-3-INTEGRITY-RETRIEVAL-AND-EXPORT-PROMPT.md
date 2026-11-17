# Auditor 3: technical integrity, retrieval quality and portable exports

## Mission and boundaries

Audit whether the evidence system preserves identity, retrieves important material and exports enough authorized context for another AI. Read the master assignments and data contract. Write only `work/knowledge-base/auditor-3/**` after checking for collisions. Use your actual current branch. Do not modify the webapp, another agent's corpus or shared registers.

You are the technical reviewer for this assignment, not automatically the History author role also called Auditor 3 in other documents. If you author a test tool, its self-test does not become independent source validation.

Start immediately with contract fixtures, inventory reconciliation and retrieval-test design. A missing corpus blocks production retrieval results, not all useful preparation.

## 1. Verify identity and referential integrity

Check required fields, unique IDs, source byte identities, explicit page numbering and referenced objects. Detect duplicate evidence IDs, missing pages in declared scope, dangling claim citations and silent topic aliases. Stable IDs must not point to different meanings across versions.

Check that exact-duplicate source paths retain aliases and do not inflate distinct-source counts. Different scans/editions must not be merged solely by title. Check metadata error and non-opened states remain visible.

Verify each review and acceptance references the exact manifest/version/hash. A new extraction must invalidate or explicitly scope older approvals. A revised consolidated claim must trigger affected citation/coverage/retrieval checks.

Researcher 2's starter `tools/validate_slice.py` is deliberately small. Test and extend it in your own path. Its passing result does not certify content, rights or complete coverage. Inspect the implementation before describing its capabilities.

## 2. Validate denominators and coverage behavior

Check declared source/page scope against actual rows. A range of 10-12 needs rows for 10, 11 and 12; a missing row is not zero work magically accepted. A partial page remains partial even when its prose evidence records are mapped.

Check every evidence unit in scope has a traceable disposition. Merges must reference a retained record; exclusions need reasons; deferred records must prevent unsupported claims of full slice completion.

Check claim-backward support references technically exist. Leave semantic entailment to source review, but detect unsupported claims with empty evidence IDs and synthetic records used as empirical support.

Report page, element, evidence, topic and lesson metrics separately. Do not publish a single completeness percentage with mixed denominators. No arbitrary quality threshold is supplied by this commission.

## 3. Build a real retrieval evaluation set

Prepare queries with expected evidence IDs and reasons after manually inspecting evidence with source/subject reviewers. Keep a calibration set and a changed-wording holdout set. Do not train the examples solely to match visible strings.

Cover several failure types as applicable:

- Exact legal/article/date and rare administrative-term lookup.
- Variant spellings such as Tatya/Tantia without conflating Tantia Bhil.
- Semantic paraphrase of a concept without its title words.
- An exception or footnote rather than the broad rule.
- A contradiction requiring both records to be returned.
- A dated statement where current applicability must be withheld.
- A table cell, unit or formula condition omitted by prose-only retrieval.
- A negative/no-evidence query that should not produce a confident factual answer.
- Cross-subject evidence needed for one nominal subject topic.

Record actual result IDs, ranking/context, missed expected evidence and inappropriate material. Use recall@k or other metrics only with a defined query set, expected set and k; explain their limits. Similarity scores are not confidence in truth.

If only keyword/structured search is implemented, test it honestly. If vectors are built, verify model/version, dimensions, license/entitlement, local/remote processing, corpus manifest and reproducibility. If not built, state VECTOR_NOT_BUILT. No random-vector stand-in or fabricated benchmark is acceptable.

## 4. Test failure and rebuild behavior

Delete or rename a disposable evidence record and verify a broken reference fails. Change a source hash and verify stale index/review detection. Include a decisive qualification outside a small chunk and check whether context retrieval recovers it.

Test duplicate aliases, repeated printed page labels, null printed labels, OCR-corrupt text, different editions and partial extraction. Preserve raw text alongside normalized search text so punctuation or script normalization does not erase distinctions.

Rebuild the index from manifests in a clean disposable environment where feasible. Record missing dependencies and actual commands. Never alter original PDFs or production corpora to inject a fault; use fixtures/copies.

## 5. Test external-AI portability and rights

Export a packet, then review it as if the receiver has no GitHub, filesystem, hidden chat or vector database. Can the receiver identify the question, sources, key evidence, exceptions, disagreements and unknowns from the packet alone?

A list of paths is not a self-contained packet. A fluent summary without provenance is not enough either. Verify that references resolve within the exported packet or are explicitly external/inaccessible.

Check rights treatments and absence of credentials, private data or whole restricted books. A metadata-only packet must state that support text is withheld and detailed verification is limited. Automated secret/pattern scanning is supplemental, not a privacy guarantee.

Verify exported content still distinguishes synthetic examples from real claims, historical policy from current rules and proposed visuals from actual assets.

## 6. Integration limits

This assignment does not authorize canonical app changes. A future adapter proposal should specify relative URLs, root path handling, correct subject identity, honest missing states and versioned manifests. A 200 response showing the wrong subject must fail.

If you actually run a browser or app test in an authorized disposable environment, record browser version, tested ref, viewport, actions and results. Otherwise mark browser NOT RUN. Do not relabel curl, XML validation or a build as browser acceptance.

## 7. Deliverables and return

Produce `INTEGRITY-REPORT.md`, reproducible tools/fixtures, `RETRIEVAL-QUERY-SET.jsonl`, actual `RETRIEVAL-RESULTS.jsonl` when a corpus is available, `EXPORT-REVIEW.md`, and `FAILURES-AND-RETESTS.md`. Include all inputs/versions, commands, environment limits and actual observations.

Return structured findings to the producing agent for repair. Do not patch their files directly. Verify exact repair revisions and preserve previous results. Mark unrun dependent checks explicitly.

Return current branch, full commit SHA, tested scope, passes/failures, unavailable capabilities, independent source/pedagogy review limits and next ready action. Your technical pass is not owner publication approval.
