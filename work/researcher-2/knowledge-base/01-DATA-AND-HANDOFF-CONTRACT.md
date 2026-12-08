# Portable evidence and handoff contract, version 1

This contract defines inspectable records, not a requirement to buy a database or populate meaningless fields. JSONL plus ordinary files is an acceptable first implementation. SQLite FTS5 is a useful local exact/keyword layer if available. Retain source records independently of any embedding database.

## Identity and storage

Use source byte identity for exact duplicate detection. `SRC-<full SHA256>` identifies a byte object, not a verified edition. Preserve every path/alias and bibliographic assertion separately. Different scans of the same edition remain separate byte objects until bibliographic comparison establishes their relationship. A metadata title may be wrong.

Use explicit stable IDs for pages, evidence units, topic dossiers and output claims. IDs must not silently change meaning. Source/page identity includes the source hash and a 1-based PDF page index. Printed page labels are a separate nullable string because Roman numerals, repeated labels and inserts occur.

Never deduplicate evidence solely because embeddings are close. Two similar passages may differ in a decisive exception, tense or jurisdiction.

Keep immutable batch directories under your owned namespace. A batch manifest names each file, hash, role, source scope and producer version. Do not mutate a batch already being reviewed; return a revised batch or clearly versioned replacement.

## Source manifest: required information

- `source_id`, SHA256, original aliases and actual format.
- Bibliographic title, author/issuing body, edition/date and language where verified.
- Separate asserted and verified metadata; do not derive an edition from filename alone.
- Page count and numbering system where applicable.
- Source class: primary text, official data, academic secondary, reference compilation, informal lead, authored example or unresolved.
- Authority, authenticity and current-applicability status with reason.
- Rights/export status. Default to no full-text external export until cleared.
- Acquisition origin and actual retrieval date if external.
- Related editions/duplicates and known missing or corrupt components.
- Inventory pin and actual producing branch/ref.

## Page manifest and extraction dispositions

One row per page in the declared batch scope. Do not imply that rows for pages 10-12 cover pages 1-200.

Required fields: `page_id`, `source_id`, `pdf_page`, `printed_label`, `disposition`, `modalities`, `evidence_ids`, `issue`.

Allowed dispositions:

- `EXTRACTED_UNREVIEWED`: content extracted; fidelity not yet reviewed.
- `EXTRACTED_REVIEWED`: bounded fidelity check completed; reviewer/version elsewhere.
- `PARTIAL`: some material captured, missing portions named in `issue`.
- `UNREADABLE`: extraction failed or decisive content cannot be read.
- `NONCONTENT_CONFIRMED`: actual blank/decorative page confirmed, reason recorded.
- `DUPLICATE_LINKED`: actual duplicate page linked to retained counterpart with reason.
- `DEFERRED`: not yet processed, reason and dependent impact stated.

Modalities can include prose, footnotes, table, formula, map, diagram, caption, index or glossary. The presence of a modality is not proof it was captured. Track element-level status when one page has readable prose and an unreadable table.

No page becomes NONCONTENT merely because OCR returned an empty string. A chapter index can support source navigation even when it does not supply a factual claim. Capture or deliberately classify it.

## Evidence-unit record

Required fields for the initial validator: `evidence_id`, `source_id`, `page_ids`, `kind`, `statement`, `support_locator`, `status`, `qualifiers`, `export_permission`.

Additional fields when material:

- Exact passage or permitted excerpt, with text offsets when reliable.
- `kind`: fact, definition, legal_rule, historical_account, argument, quantitative_data, relationship, formula, nonprose_description or authored_example.
- Actor, action, place, period, jurisdiction and as-of date.
- Qualifications, exceptions, scope, uncertainty and source bias/context.
- Table rows/cells, formula notation and unit definitions rather than a lossy prose substitute alone.
- OCR/extraction confidence as observed quality notes, not a fabricated probability.
- Supporting image/element locator when extraction is incomplete.
- Status: extracted_unreviewed, source_checked, disputed, superseded_for_current_use, pending or synthetic.
- Source voice versus researcher inference; record inference dependencies separately.
- Allowed export treatment: cleared_excerpt, metadata_only, restricted or synthetic_clear.

A source's assertion and our endorsement are different. Record a disputed account faithfully without accepting it as established history. A synthetic example uses a synthetic source record, never a fake page in a real book.

## Chapter and topic manifests

A chapter manifest binds a declared source chapter's title, source page scope and evidence IDs. Do not assume chapters with the same number are equivalent across editions.

A topic manifest binds the conceptual outcome, prerequisites, contributing chapter/page scopes, evidence IDs and unresolved questions. Evidence can serve several topics. No exclusive subject partition is required.

Preserve relations such as supports, qualifies, contradicts, differs_by_period, differs_by_jurisdiction, equivalent_with_limits and inferred_from. Each consequential relation needs an explanation, not merely an edge label.

Every consolidated factual claim names its evidence IDs, qualifications, disagreements and current-validity boundary. Every visual or retrieval answer is also a potential claim-bearing output.

## Source-forward coverage records

Required fields: `evidence_id`, `disposition`, `destination`, `reason`.

Allowed dispositions: included, merged, deferred or excluded.

Included records name a destination claim, dossier section or planned teaching destination. Merged records name retained equivalent evidence and explain what uniqueness was checked. Deferred records state why and what remains incomplete. Excluded records state an actual scope/relevance reason, not 'not important' without explanation.

A record can have multiple topic destinations, but its coverage state within a named slice must be unambiguous. Preserve later mappings separately rather than overwrite earlier review history.

## Claim-backward records

Required fields: `claim_id`, `text`, `evidence_ids`, `status`.

`status` is supported, uncertain, synthetic or interpretation. Supported claims need actual evidence IDs. Interpretation records identify inference dependencies and limits; they do not evade source scrutiny. Synthetic records must be explicitly labelled and cannot substantiate empirical claims.

A citation link existing is a technical condition, not proof of entailment. Auditor 1 checks whether the cited material supports the precise claim and its qualifications. Auditor 2 checks whether the claim is explained and used appropriately.

## Retrieval and index contract

Index version names source/evidence manifests and their hashes, index tool/version and any normalization. Preserve original spellings, scripts, numbers and units alongside normalized search fields.

Exact search must support names, date/article tokens and unusual administrative terms. Structured search filters source, page, period, jurisdiction and review status. Semantic search is optional until actually built and evaluated.

For vectors, record embedding model identifier/version, license/entitlement, dimensions, chunk boundaries, input scope, build time and errors. Do not upload restricted text to a remote model. If no authorized model is available, return `VECTOR_NOT_BUILT` and keep the local evidence/keyword work moving.

For any query, return evidence IDs, relevant passages/context, source locators, caveats and retrieval method. Do not transform similarity scores into factual confidence.

A query set must have manually reviewed expected evidence, not just expected words. Separate identity/exception/conflict retrieval from broad topical similarity. Record misses and inappropriate confident answers.

## External-AI export packet

Include plain-language task scope, learner/context need, source identities, permitted evidence excerpts, stable IDs, printed/PDF locators, disagreements, qualifiers, unknowns and desired deliverable. Include a compact glossary where the excerpts require it.

The recipient must not need repository paths, a vector database login or hidden prior messages. Path-only citations are insufficient context. Where text is restricted, include permitted metadata and clearly state what cannot be independently assessed from the packet.

Preserve the difference between a cleared excerpt and public redistribution rights. Do not export whole copyrighted books, private learner records or credentials. A local index does not confer permission to upload its contents.

## Questions and decisions

A question record identifies the difficulty, phase, evidence need, answer alternatives, actual answer/status, consequence for the artifact and next ready action. Questions must reshape work rather than serve as boilerplate.

Gap research can occur during ingestion or consolidation when a concrete question emerges. Date external/current-affairs searches; list source classes checked and not checked. Never claim comprehensive internet coverage.

## Review and repair

A finding records reviewer, role, exact input manifest/hash, affected IDs, observed defect, evidence, severity, dependent impact, required repair and retest. A closed finding names the repair revision and observed retest, not merely a promise.

Minimum batch states: drafted, submitted, under_review, changes_requested, revised, verified_with_limits, accepted_for_next_stage, blocked and superseded. Record actual events and actor identity. The owner decides publication acceptance; a validator cannot invent that event.

## Validation tool shipped with this package

`tools/validate_slice.py` accepts a single JSON object containing arrays `sources`, `pages`, `evidence`, `coverage` and `claims`, plus `scope` mapping source IDs to selected PDF page indices.

Its structural checks catch missing pages, IDs, broken references, missing dispositions and unsupported empty evidence references. It does not determine source authenticity, factual entailment, OCR fidelity, learner understanding, copyright clearance or real retrieval quality. Use its deliberate negative fixtures as examples, not as the entire acceptance suite.

## Round-1 strengthened structural checks

Following Auditor 3 return `8908613a3b10a5fcb680edbaa2a11b5bad09ea74`, the PDF-slice validator now enforces full source hashes and `SRC-<hash>` identities, required source metadata, exact declared page scope and deterministic `source_id:PDF:n` page IDs. Synthetic test sources use explicit synthetic content hashes and metadata rather than an exemption that could hide a real source defect.

Included coverage must point to an existing claim, or to a declared destination in the top-level `destinations` array with a stable `destination_id`. This accommodates dossier sections/planned destinations without accepting arbitrary broken links. Merged coverage still targets retained evidence. These checks concern explicit identities, not semantic equivalence.

Native EPUB/DOCX anchors need a separate format-aware adapter; do not fabricate PDF page IDs for them to satisfy this PDF-only validator. File hashes still establish byte identity, not authenticity, current law, rights or factual support.

Search now quotes/tokenizes user text before FTS MATCH. A disclosed lexical question-prefix fallback suppresses topic-common words; it is not a semantic model and its corpus-specific relevance must be independently evaluated. A missing optional discovery index is reported as NOT_RUN_INDEX_ABSENT so pilot tests remain usable. Source/omission review is not waived by these repairs.
