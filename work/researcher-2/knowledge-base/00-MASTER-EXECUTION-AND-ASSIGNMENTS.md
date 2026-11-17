# Evidence-first knowledge base: execution order and agent assignments

## Authority and actual state

The owner requested detailed instructions for Implementor 1 and Auditors 1, 2 and 3 after considering both researchers' recommendations. This package is that execution commission, not a claim that the four agents have acknowledged or run it.

Researcher 1's supplied recommendation is accepted: source-wise evidence precedes consolidation, vectors are a retrieval aid, coverage is measured within a named scope, and validation must run in both directions. Its reported 1,664-line prompt update has not been found at the fetched published Researcher 1 or shared tips in this pass. Do not claim its exact file was inspected. The owner's pasted recommendation is sufficient to proceed with this package.

New completed preparation in this pass:

- Read-only inventory of 237 tracked PDF/EPUB/DOCX paths at `7ba4fb7c89a52bfe431450b0dd57e30bca175f65`.
- 118 paths satisfy the initial resource/reference directory heuristic. This is triage, not source acceptance.
- 215 distinct present byte objects across the 237 paths. Preserve aliases; different filenames can contain identical bytes.
- PDF metadata was readable for 228 paths; 2 paths have limited/unavailable metadata; 7 paths were not opened by the PDF metadata reader. These categories include non-source and non-PDF objects. The initial inventory tool mishandled null metadata on two encrypted files; it was repaired and rerun without calling those files corrupt.
- No source prose was extracted by that inventory. No page was marked content-reviewed. No vector index was built. No source was authorized for external upload.

The inventory is under `inventory/`. The actual input snapshot and structural tests are under `evidence/`. Existing books, canonical app files, source PDFs and other agents' work remain untouched.

## The result we are building

A durable knowledge base must preserve:

1. Immutable source identity and page context.
2. Page-level extraction dispositions, including failures and non-prose content.
3. Evidence records with qualifications, conflicts and period/jurisdiction.
4. Chapter manifests and many-to-many topic links.
5. Consolidated topic dossiers that retain source differences.
6. Hybrid retrieval and self-contained external-AI packets.
7. Source-forward and claim-backward coverage checks.
8. Questions, decisions, repairs and independently scoped acceptance.

The vector store is replaceable. Source identity, evidence IDs and validation history must survive a change of embedding model or database.

This is a rolling workflow. Do not wait for every book to be extracted before completing and testing a small topic. Do not leap directly from indexing to final textbook authoring either.

## Inputs to read

Read `01-DATA-AND-HANDOFF-CONTRACT.md`, then your role prompt. The RAG commission is context, not a dependency on receiving an external RAG response:

`work/researcher-2/RAG-ALL-SUBJECTS-CONTEXT-AND-INQUIRY-PROMPT.md`

The earlier five-topic lessons are candidate teaching specimens, not canonical source records:

`work/researcher-2/end-to-end/topics/`

Their source locators and limits are recorded in `work/researcher-2/evidence/SHOWCASE-CHECKS.json`. An author-produced lesson cannot replace the original evidence supporting it.

## Single-writer allocations

These new output namespaces are assigned by this commission. Check for existing work and conflicting active locks before creating them; if occupied, use a disjoint run folder and report the conflict. Never overwrite another writer's records.

| Agent | New write namespace | Responsibility |
|---|---|---|
| Implementor 1 | `work/knowledge-base/implementor-1/**` | Intake, source/page records, initial evidence, retrieval implementation and packets |
| Auditor 1 | `work/knowledge-base/auditor-1/**` | Source identity, faithful extraction and evidence support review |
| Auditor 2 | `work/knowledge-base/auditor-2/**` | Consolidation, conceptual questions, source-forward/topic coverage and teaching-readiness recommendations |
| Auditor 3 | `work/knowledge-base/auditor-3/**` | Schema/referential integrity, retrieval evaluation, negative tests and export/privacy checks |
| Researcher 2 | `work/researcher-2/knowledge-base/**` | This commission, preparation inventory and coordination evidence |

Auditor 2 may author a proposed consolidation. Auditor 1 checks its source fidelity; Auditor 3 checks its technical traceability. Auditor 2's own pedagogy check is not independent review of its own writing. No author silently accepts its own output on behalf of the owner.

Existing unrelated authoring assignments remain distinct. No authorization here permits modifying `webapp/**`, canonical chapter files, the global task register or another owner's source registers. Produce integration recommendations or patches in your owned path if needed.

Each session works on its actual Arena-assigned branch. Do not switch to another agent's branch, force-push or assume a branch mentioned in an old document is your current one. Commit and push only to your current branch. Include full commit IDs in returns.

## Wave 1: library inventory plus a bounded five-topic slice

Inventory the whole accessible source shelf while advancing these independent slices:

| Slice | Boundary and question | Initial evidence leads, not accepted records |
|---|---|---|
| KB-POL-01 | Preamble wording, popular authority, draft versus final text | Opened constitutional reproduction PDF 32; CAD 13 Dec 1946 and 15 Nov 1948, with mirror limits |
| KB-HIS-01 | Laxmibai/Tatya/Gwalior and 1858 administrative aftermath | Local Spectrum PDF 206-209 and 213-217; corroborating primary/academic sources still needed |
| KB-ECO-01 | Price level/rate, CPI/WPI and conditional transmission | Local Ramesh Singh PDF 181-182, 189, 193-194, 355-357; dated authority only; RBI current-framework work separate |
| KB-GEO-01 | Relief versus drainage: Narmada/Son/Satpura | Previously visually checked NCERT mirror PDF 18-19, 28-29; canonical local geography source gap must be logged |
| KB-LAN-01 | Agency/modality/conditions in administrative voice and precis | Local English source candidates; locate and inspect actual relevant pages before citing; authored minimal pairs separately labelled |

The slice boundaries are a workable starting point, not a complete chapter, regional-leader catalogue or library acceptance. Confirm exact titles and page identities. Do not copy cached mirror bytes into Git or represent excluded cache files as portable canonical sources. If an external source must be reacquired, record its real origin, date, bytes and rights limits.

No fabricated second source is required to meet a count. Seek corroboration according to claim risk. If an appropriate authority is inaccessible, mark that evidence gap and continue independent work.

## Start now without waiting in a circle

Implementor 1: triage source candidates, select a bounded source/page batch, preserve provenance and return the first inspectable batch.

Auditor 1: independently inspect inventory errors, edition/authority identity and the supplied source leads. Prepare page-based fidelity checks while extraction is underway.

Auditor 2: define each slice's promised conceptual coverage, likely false inferences and cross-source questions. Do not write a final consolidated factual narrative before inspectable evidence exists.

Auditor 3: build negative fixtures and retrieval evaluation cases from this contract. Audit the inventory tool's scope and counters immediately; prepare tests without pretending the production index exists.

Everyone records real progress, open questions and exact input versions in their own namespace. Work on unblocked responsibilities while awaiting a specific dependent artifact. Do not invent interagent conversations or approval events.

## Handoff sequence within each slice

Implementor returns a named batch manifest and freezes its version for review. It may continue a different batch.

Auditor 1 returns evidence-supported findings at that exact version, not vague advice to improve quality.

Auditor 2 produces a source-linked topic consolidation and questions, retaining disagreements and omissions. It returns proposed parts/prerequisites only after the topic's coverage is understood.

Auditor 3 validates identities, relations, local retrieval and exported context. Schema validity cannot overrule source or conceptual defects.

Repairs return to the responsible producer. Reviewers retain their earlier reports and issue a new finding disposition. The repaired input receives a new version; stale approvals do not carry forward automatically.

Only then recommend whether a slice is ready for a teaching blueprint. Current-affairs research can occur earlier when a specific unresolved question requires it; it does not wait until the final phase.

## Two-direction coverage and appropriate publication boundaries

Claim-backward: every non-synthetic factual claim in a topic dossier, visual label, answer key or final lesson must trace to adequate evidence or be visibly uncertain.

Source-forward: every evidence unit in the declared slice must be mapped to a topic/lesson destination, merged with a traceable equivalent, deferred or excluded with a reason. Audit whether extraction missed units in the first place by checking source pages independently.

These are different denominators. A 100% mapping of extracted records does not prove 100% extraction of a book. Sampling source pages gives scoped confidence, not mathematical proof of no omission. Describe targeted high-risk checks and sampled checks separately.

The library state, source state, batch state, topic state and lesson state are separate. One topic passing does not complete the source book or its parent volume.

## Required reporting and stop conditions

Every return reports actual input refs, scope, files produced, checks run, failures, unresolved gaps and next ready work. Record attempted tool failures as well as successes. Never imply an external service or browser ran without an actual result.

Block acceptance of dependent claims when source identity, a critical exception, unreadable decisive material or a serious contradiction remains unresolved. Continue unaffected work. Block external sharing when rights or privacy are not cleared. Do not block basic local inventory merely because embeddings are unavailable.

Owner decisions needed later: acceptable source-set boundaries for each book, approval of canonical integration, external-sharing permissions where relevant, and final release acceptance. Do not ask these as a reason to postpone the ready inventory/pilot work.

## Completion criteria for this commission's downstream work

- Inventory scope and exclusions are explicit; failures have actionable dispositions.
- All selected pilot pages have dispositions and defined page-number semantics.
- All pilot evidence and relations are inspectable and versioned.
- Topic consolidation preserves source differences and missing coverage.
- Local exact/structured retrieval works before vector retrieval is claimed.
- If vectors are built, model/license/version, corpus scope and actual evaluation are reported.
- External-AI packets are usable without repository access and do not export unauthorized source text.
- Omission fixtures and contradiction/qualifier tests can actually fail.
- Independent checks are identified by real reviewer and exact version.
- No claim of universal completeness, final publication or fake agent execution appears in the return.
