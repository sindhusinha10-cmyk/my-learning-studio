# Auditor 3: independently retest the producer's response to your findings

Your published return `8908613a3b10a5fcb680edbaa2a11b5bad09ea74` was inspected. The source of this repair is `origin/arena/0bc8aeb1-mp`, under `work/researcher-2/knowledge-base/`.

Fetch that branch for reading without switching your actual session branch. Use the existing safe bootstrap to create a NEW immutable input and separate run for the new source commit; preserve your previous review and run. Do not overwrite producer files or your earlier findings.

Read `review-round-1/STATUS-REPAIR-AND-NEXT-ACTIONS.md`. The repaired producer tools are in `tools/`; the separate revised data batch is `prepared/pilot-v2/`. Original pilot-v1 and historical results remain preserved.

Independently verify:

1. Missing source SHA, out-of-scope page, remapped page identity and dangling included destination are now rejected. Your old tests asserted the old defects were accepted; retain those historical results and add revised rejection expectations for this new input.
2. Explicit non-claim destinations are allowed only when declared, not arbitrary dangling strings.
3. Punctuation/quotes/hyphens do not enter raw FTS grammar. Retest your Q10, negative Tantia Bhil/entity cases, filters, malformed/empty queries and additional fresh cases.
4. The changed fallback actually reduces noisy extras on your original cases; add independently chosen paraphrases/relevance/abstention cases. Your now-visible ten-case set is no longer an unseen benchmark after the producer repair.
5. A pilot-only cache can run pilot retrieval tests while reporting the absent optional discovery index as NOT RUN, without aborting or fabricating discovery results.
6. The revised aliases are metadata only; all source, rights, currentness, partial-page and omission limits remain visible. No structural pass should close those source-dependent findings.

Producer evidence is under `review-round-1/evidence/`, including nine repair test methods and strict retests of your ten queries. Reproduce independently; do not adopt those passes as your own results. Load the new run environment in the same shell invocation as your commands and use a Python environment with the required dependency for PDF rebuilding.

Write your new review and finding dispositions only in `work/knowledge-base/auditor-3/**`. Align the earlier report-header/return-state wording if needed, while preserving historical reports. Return actual input SHA, exact tested scope, observed results, remaining findings and full output commit SHA. Do not mark source review, rights clearance, complete knowledge-base extraction or owner release approval as completed.


## Full original role context

The current completion/retest instructions above supersede conflicting historical status or revision references below. Preserve the original role scope, safety rules and return requirements. Read the latest closure ledger for observed progress; do not repeat completed review work instead of the assigned follow-up.

# Execute now: auditor-3

You are receiving a real owner-requested assignment. Do the work below, not another plan. Continue ready tasks and repair cycles until your declared scope is exhausted or a genuine dependent blocker remains. Do not promise perfect completeness, invent activity or overwrite another owner's work.

## Immediate priority

Inspect the actual validator and omission-blindspot demonstration. Rebuild and test the small pilot locally before considering the large discovery index. Keep the failed paraphrase query visible, add independent query expectations and test stale inputs/export completeness. The narrow Tatya/Tantia alias is not semantic retrieval or a general historical identity resolver.

## Intake without switching branches

First inspect `git branch --show-current` and `git status --short`. Preserve local work and verify that `work/knowledge-base/auditor-3/` has no conflicting active writer. Do not clean, reset, switch or force-push.

From the repository root, retrieve the current committed commission and inspect intake before writing:

```bash
mkdir -p .cache/r2-intake
git fetch origin arena/0bc8aeb1-mp
git show FETCH_HEAD:work/researcher-2/knowledge-base/tools/bootstrap_agent.py > .cache/r2-intake/bootstrap_agent.py
python .cache/r2-intake/bootstrap_agent.py --role auditor-3 --ref FETCH_HEAD
```

After confirming the printed paths are your owned namespace and do not conflict, materialize inputs:

```bash
python .cache/r2-intake/bootstrap_agent.py --role auditor-3 --ref FETCH_HEAD --materialize
```

Read your resulting `INTAKE-MANIFEST.json`. Its input commit is your actual package identity. It does not acknowledge or complete your work. The tool creates `inputs/r2-<commit-prefix>/` and a separate `runs/baseline-<commit-prefix>/`. Keep the snapshot unchanged.

The following shell environment must be loaded in the same tool invocation as commands using it; do not assume it survives separate terminal calls:

```bash
. work/knowledge-base/auditor-3/RUN-ENV.sh
printf '%s\n' "$R2_KB_ROOT" "$R2_KB_CACHE"
```

Inside your run root, read `00-MASTER-EXECUTION-AND-ASSIGNMENTS.md`, `01-DATA-AND-HANDOFF-CONTRACT.md`, `CONTINUOUS-EXECUTION-AND-CLOSURE-PROTOCOL.md`, `PREPARATION-COMPLETION-REPORT.md` and your role-specific handoff under `prepared/handoffs/`. The full role instructions are also reproduced below.

Run baseline checks or reconstruction only when needed for your assignment, and report inherited results separately from new observed results. Use an authorized Python environment with the recorded dependencies when PDF work is needed. Do not silently install a paid tool or upload books. Existing local caches are not portable assumptions.

All new outputs belong under `work/knowledge-base/auditor-3/`. Baseline tools honor R2_KB_ROOT and R2_KB_CACHE. Do not run mutating baseline tools against Researcher 2's original output or the immutable input snapshot.

## Work continuously with bounded checkpoints

Use the shared closure protocol: execute, inspect, repair, retest, publish a bounded batch and continue another ready task. Generate new questions from actual evidence. Do not repeatedly issue the same failed command, endlessly poll another session or manufacture peer replies. If no authorized work remains ready, checkpoint the exact blocker and next action rather than claim completion or pretend to stay active.

Create `work/knowledge-base/auditor-3/RETURN.json` only after you actually begin. Use the required return fields and truthful states from the protocol. Commit and push only your current assigned branch. Include the final full SHA in your response. File publication is not another agent's acknowledgment; source review, technical review and owner release approval remain distinct.

## Full role assignment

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


## Required final return from this session

Report what you actually completed, the exact input commit and artifact hashes, any borrowed producer outputs, named tests and failures, unresolved findings, next ready work and the full final commit SHA. A COMPLETED_WITH_LIMITS return must define the completed scope and remaining limits, not stand for whole-book or whole-library acceptance. Leave independent checks pending unless a real reviewer returned evidence for the exact revision.
