# Full-book factory: Researcher 2 operational design

## Superseding owner correction

The owner has rejected fixed Exam Trap counts, mandatory answer bands, word/visual quotas and checklist-led phase operation. These are NOT active production requirements. The P01-P16 table below is an obsolete factory crosswalk, not a replacement for the original question-driven phases. Use the inspected architecture goal/question/peer/test/betterment flows, subject to the latest owner instructions. This document is retained as historical proposal; extraction safety, honest status and revision-bound independent review remain useful. See ../QUESTION-ENGINE-CORRECTION.md. No volume selection or proposed catalog is owner-approved by this plan alone.

## 1. Decision, scope and observed baseline

Blueprint actually read: prompts/consultation/MASTER-FULL-BOOK-AUTONOMOUS-FACTORY-BLUEPRINT.md at ec2fd7118b0feb5152a5db6dbd7390b5ed2c0a9c. This is Researcher 2's proposed operational response, not another agent's acknowledgement, a running scheduler or editorial release approval.

Recommend **Modern History as the first new flagship volume**, with the proposed28-chapter reading order in MODERN-HISTORY-28-ROADMAP.md and its machine-readable JSON. Reasons: the available Grover/Spectrum/Banerjee-Dube/NCERT collection supports bounded historical-source comparison, and the1858 pack provides an existing engineering calibration slice. History still needs primary sources and careful interpretation; it is not automatically easier or source-cleared.

Polity remains a viable subsequent volume and the Article136 pack remains usable. However, current-law authentication, judgments, amendment/version tracking and the mislabelled Pandey input make a full Polity release more dependent on authority verification. The blueprint's39-chapter count is not established as the canonical repo catalog: existing polity/book/src has split subchapters and alternate historical-background files. Do not use the old synthetic vector builder's chapter list as bibliographic truth.

Critical scope correction: existing history/book/src01-28 spans ancient/medieval/modern/MP heritage, NOT28 Modern History chapters. The new proposed Modern History volume is a distinct catalog, not a rename/overwrite of that book. Its extent is late-Mughal/eighteenth-century context through1950 synthesis. Existing modern-related drafts may be candidates for reuse, but must be compared against the new charter and evidence before credit. Chief should resolve catalog identity explicitly; source preparation and safe tool testing need not stop meanwhile.

Two real bounded source packages exist on Researcher2's branch:

- History1858 at ef0c2082: eighteen units, ten partial pages, independent exact-pack review pending.
- Article136 at d4d41f50: fifteen units, five partial pages, independent exact-pack review pending.

These counts do not represent completed chapters or full books. No pipeline or model runner is deployed by this proposal.

## 2. Batching, reading order and work-in-progress limits

Production order is not reader order. B0 uses MH11/1858 to exercise intake, source review, drafting, asynchronous audits and web/print proof. Supply a prerequisite summary from MH05/MH10 and label it provisional if those chapters are not ready. Do not claim1858 teaches all background by itself.

- B0: MH11 calibration and outstanding primary-source questions.
- B1: MH01-MH05, foundations, Europeans, Bengal, expansion, Company government.
- B2: MH06-MH10, agrarian/economic/social change, resistance,1857.
- B3: MH12-MH15; reuse the reviewed MH11 result in its reading position.
- B4: MH16-MH20, Swadeshi through interwar alternatives.
- B5: MH21-MH25, Civil Disobedience through late-war crisis.
- B6: MH26-MH28, Partition, integration and synthesis; final volume-wide checks.

This covers all28 IDs exactly once for primary production. Batch size is packaging, not a requirement to finish five chapters before any review. WIP proposal: at most two unreleased chapter drafts per author and one active slice per source-review task. Reduce WIP when review backlog grows; do not manufacture model calls to fill slots. Estimate throughput only after measuring actual B0 task duration, defect recurrence and reviewer capacity. No dates or completed future stages are invented.

## 3. Exact local extraction interface

New tested helper in this folder: slice_source.py. Use the PyMuPDF environment available in this checkout; provision the dependency separately elsewhere.

```sh
.cache/consultation-venv/bin/python work/researcher-2/knowledge-base/full-book-factory/slice_source.py \
  --source 'path/to/verified-source.pdf' \
  --sha256 FULL_64_CHARACTER_LOWERCASE_HASH \
  --pages 94 --max-pages 20 --max-chars 60000
```

Default returns metadata/quality flags only, not raw page text. It requires exact hash and explicit physical PDF page positions; there is no chapter-number-to-page fallback. To persist an authorized local raw text slice, add:

```sh
--write-local .cache/factory/RUN_ID/topic-slice.md --local-storage-authorized
```

That flag records an operator assertion; it is not an automatic rights decision. Raw files are restricted to excluded .cache. Existing output/manifest conflicts fail. Encrypted, out-of-range, oversized or hash-mismatched inputs fail instead of guessing/truncating. Low-text and suspect-encoding slices require visual review before raw relay. Printed labels remain unverified until read on the page. Extracted source punctuation is preserved; zero-dash enforcement applies to authored documents, not falsification of raw quoted source bytes.

The helper flags common quality failures, not every corruption. Grover's overlay-only text and image-only Basu demonstrate why a successful text extraction call is not source acceptance. Render only the selected pages for visual inspection/OCR review where permitted. Confirm a page's actual content, order, columns, footnotes and diagrams; do not ask the model to reconstruct absent words.

Automated source discovery may suggest candidate page positions by text/TOC search. Such positions are leads, not accepted citations; human/AI source review still needs exact pages. Autonomous extraction can run without per-page human approval only within recorded permissions and quality gates. It cannot eliminate unresolved identity, rights or historical interpretation decisions.

## 4. Strict context admission, not imaginary token arithmetic

The requested15k-35k token window is an **admission envelope**, not an obligation to pad small slices. Keep actual per-call input plus reserved output at or below35000 tokens where the runtime can measure it. If a meaningful unit is smaller than15000, do not add unrelated material. If it exceeds the cap, split at a concept boundary and preserve cross-slice references. Ten-to-twenty pages is a planning lead, not a tokenizer.

Before dispatch account for system/developer instructions, tool schemas, prior conversation, evidence/blueprint, tool output and expected response. Use the exact model tokenizer or provider usage interface when available. The supplied320k/326k capacities and named/free models are unverified external-runtime assumptions. Do not guarantee headroom by subtracting a line-count estimate from320000.

slice_source.py records characters, null token_count and UNMEASURED state. It does NOT certify an exact token budget. Strict autonomous dispatch must remain TOKEN_BUDGET_UNVERIFIED until the external runner records actual tokenizer ID/count and output reserve. A conservative character cap reduces risk but is not universal tokenizer proof. Manual small-context inspection can continue with honest estimates; do not label it a measured strict-budget run.

Python local execution does not feed a PDF into the model, but text printed/read through tools does consume context. Never cat a full-library index, raw600-page PDF text or giant diff into an agent turn. Return candidate IDs, locator metadata, bounded errors and the next required passage. Each clean turn loads an immutable compact topic manifest and only dependencies needed for its task. Durable records survive scratch-session disposal.

## 5. Sixteen phases with explicit gates and repair routes

| Phase | Writer / output | Required acceptance evidence | Failure / repair route |
|---|---|---|---|
| P01 Boundary charter | Researcher1: outcomes, prerequisite concepts, reading scope, syllabus mapping | Exact syllabus source or mapping UNVERIFIED; reviewable scope and exclusions | Missing authority stays a named question; no invented marks alignment |
| P02 Source slice | Researcher2/local tool: hashes, page selection, quality metadata | Source identity checked; usable text/visual pages; permission scope; token admission before relay | Hash/quality failure to extraction/identity repair; no fallback pages |
| P03 TKP | Researcher2: evidence/prose/visual/probes/manifest plus machine data | Every teaching claim linked, qualified; page coverage/dispositions explicit | Add missing units or mark partial; do not hide gaps with schema PASS |
| P04 Source audit | Auditor1: exact-input source-forward return | Opened source pages and scope; fidelity/omission/edition/rights decisions | CHANGES_REQUESTED to producer; independently retest changed evidence |
| P05 Narrative blueprint | Researcher1: conceptual hurdle, sequence, prerequisite bridges | Explain why sections belong and where examples/answers test outcomes | Repair conceptual gaps before requiring author to improvise facts |
| P06 Representation | Assigned visual writer: spec and accessible equivalent | Relation encoded, evidence per visual element, no-visual option considered | Change representation or omit decoration; never invent image evidence |
| P07 HTML draft | Implementor1: static semantic content/assets | Source-linked supported text, working local links, visible review state | Author fixes content/markup; preserve stable claim/section IDs |
| P08 Visual/print checks | Auditor3: rendering, greyscale, XML and layout evidence | Actual renderer screenshots, text twin, contrast and print legibility | SVG/XML validity alone insufficient; revise and rerender |
| P09 Authored character check | Auditor3/tool: zero-dash result and scoped file list | Nonzero failure on U+2013/U+2014 in authored scope; no raw-source mutation | Small author patch; rerun exact scan and affected layout |
| P10 Conceptual/transfer audit | Auditor2: actual answers/assessments and new probes | Independent question/application checks, misconceptions and dispositions | Author/blueprint repairs; fresh changed-fact retest, no answer-key-only PASS |
| P11 Answer scaffolds | Researcher1/author:3/5/11-marker task variants and sketch | Applicable exam-format source or authored-practice label; sourced reasoning | Repair unsupported facts or inaccurate exam mandates; rerun A1/A2 affected scope |
| P12 Recap | Author: compressed synthesis, references, scope limits | No new unsupported facts; dates/actors/terms consistent with chapter | Repair summary and retest what compression removed or distorted |
| P13 Web integration | Kilo/WebappAI: metadata/loader/routes | Build/type/link tests and on-demand navigation, correct revision display | Integrator fixes adapter; not a source-content rewrite |
| P14 Offline proof | WebappAI: static/offline bundle, print CSS and PDF | Network-off navigation, local assets, actual print/PDF checks | Fix resource paths/print CSS, rerender every affected page |
| P15 Continuity | Researcher2: volume-level terms/date/entity/argument audit | Cross-chapter references and contradictions reconciled against sources | Patch responsible chapter; invalidate impacted prior reviews |
| P16 Release | Editorial lead: exact revision and release decision | All required independent reviews current, blockers resolved/accepted explicitly, complete declared coverage | No automatic publication from green scripts; ready work elsewhere continues |

P08/P09/P10 may run concurrently on one immutable draft. P04 can start earlier against evidence. P11/P12 changes after a conceptual audit trigger a delta re-audit; phase numbers are a tracking convention, not permission to bypass downstream revalidation. A complete book additionally requires volume-wide P13-P16, not just a set of isolated chapter passes.

## 6. Asynchronous multi-auditor execution

Use a durable queue keyed by volume_id/chapter_id/topic_id/input_revision/artifact_hash. States: PLANNED, READY, CLAIMED, RUNNING, CHANGES_REQUESTED, BLOCKED, READY_FOR_RETEST, ACCEPTED_FOR_SCOPE, SUPERSEDED. ACCEPTED_FOR_SCOPE is not editorial release.

Separate queues for evidence audit (A1) and draft audits (A2/A3), with independent outputs and one writer per path. A1 can inspect a page slice while the author works on another chapter whose evidence is already cleared. A2 and A3 inspect the same frozen draft concurrently. A1 performs a final claim-delta comparison against that draft so author-added facts do not escape review.

A job record must include input commit/hashes, owner, declared page/claim scope, permissions, token admission, required dependencies, status, heartbeat/lease, attempt number, output ref/SHA, checks and unresolved findings. A heartbeat is runtime evidence, not inferred from a plan. The orchestrator atomically claims a job; expiry permits a retry but never two live writers on the same output. Duplicate returns for the same revision are reconciled, not blindly overwritten. Retry only recoverable failures within a bounded attempt budget; deterministic source defects become BLOCKED and release the worker to another ready task.

Example schedule, not actual dispatch:

1. Freeze MH11 evidence revision E1; A1 reviews E1. Author does not invent its missing primary rule.
2. Once supported scope is cleared, freeze MH11 draft D1; A2 and A3 run on D1 concurrently and A1 checks claim delta.
3. Author starts a READY MH01/MH02 slice rather than waiting idly. MH12 cannot inherit unreviewed MH11 claims.
4. Reconcile results keyed to D1. If any required review requests changes, the chapter is not releasable even if other scripts pass.
5. Publish D2 as a new immutable revision, retain D1 findings, rerun affected scopes and obtain current review bindings.

Required roles remain independent even if one external operator launches them. Role/model names alone do not prove independent review; do not let the author write another role's acceptance. This Arena session has no subagent dispatch tool; the queue/lease scheduler remains an external implementation requirement, not a delivered running service.

## 7. Atomic defect remediation

Finding record: finding_id, reviewer, input SHA, path/section/claim ID, observed defect, expected behavior, source locator, severity, owner and required retest. Distinguish source fact, omission, wording, software, visual and policy/permission defects.

A patch proposal carries expected old-file SHA plus an exact unique old-text match, replacement text, affected claim/section IDs and rationale. Apply only when both hash and unique match succeed. On mismatch return PATCH_CONFLICT; never fuzzy-replace a similar paragraph elsewhere. The file writer applies it on their own session branch, preserving review history and other agents' namespaces. Git commit binds the change; no force push or shared-branch switching.

Patch line numbers are navigation hints, not stable identity. Recompute topic manifests and indexes after evidence changes; rebuild affected HTML, then run targeted regression plus full chapter structural checks. A changed date can affect prose, answers, tables, SVG and recap; dependency invalidation must include all of them. Source identity/edition changes require rereading locators, not a global year substitution. Existing1858/Article136 packs are not edited incidentally as part of this planning deliverable.

A2 may ask for a substantive explanation repair rather than a tiny patch. Atomic means bounded and reviewable, not an arbitrary rule forbidding necessary restructuring. If the narrative is fundamentally defective, record the rewrite scope and independently review it rather than hide it behind dozens of local green replacements.

## 8. Pedagogical rubric and answer/sketch contract

Latest directive requests five Exam Traps,3/5/11-marker answers and ballpoint sketches. Provide those as separately identifiable assessment assets, not repetitive headings forced into every paragraph. Target one coherent subtopic near550 words when useful; expand/split for prerequisites and conclusions rather than truncate essential teaching. No unsupported current-affairs/MP/case-law attachment is added merely to satisfy a slot.

Use five meaningful distinction tests per chapter where justified; if the evidence supports fewer, record the gap and seek more suitable source material instead of inventing an exam prediction. Trigger/mechanism/outcome can be planning lenses for institutional change, not a universal historical-writing template. The exact15/50/200-word constraints in the blueprint are proposal defaults until the relevant exam instructions are checked. Label unverified formats authored practice. Approximate timing such as45 seconds for a ballpoint sketch is a trial target, not a measured learner performance claim.

The machine-readable template PEDAGOGY-ASSET-TEMPLATE.json distinguishes prompt, intended misconception, source evidence, applicability, answer role, format authority and actual test result. Five trap slots and three answer bands are present, all honestly UNAUTHORED/UNVERIFIED in the blank template. No fabricated teaching content or PASS is prefilled.

Assessment dimensions: factual/citation correctness, question alignment, causal/institutional reasoning, comparison/qualification, clear organization and accessible language. A short definition prioritizes precise boundary; a medium answer needs explanation; a long answer needs a reasoned structure and relevant evidence, not compulsory judgments on a history question. Do not invent numeric weights/cutoffs or claimed MPPSC marking rules without an authority. All incorrect core facts require repair even when prose scores well.

Representation selection: sequence/branch -> flowchart; contrast -> matrix/paired views; command/delegation -> hierarchy or labelled relations; spatial claim -> evidence-based map; quantitative claim -> properly labelled sourced chart. Text/table/no visual is valid when more honest. Show uncertainty, exceptions and scale; provide equivalent teaching text and greyscale labels. Sketch trial: reproduce relevant relations without colour or copied decorative detail; measure actual time/readability when administered and record NOT_RUN otherwise.

## 9. Webapp integration: actual inspection versus proposal

At ec2fd71, webapp/package.json exists on the fetched external ref and defines next build. The beginning of webapp/src/lib/subjectPocData.ts inspected here defines a central Record with title/fullText strings, including long prose in title fields. This is not evidence of a verified modular book loader, semantic rendering or safe offline delivery. The webapp subtree is not present in this session's current checkout. No npm/build/browser/print command was run here.

Proposed integration: keep the registry as a small index of topic IDs, short titles, stable paths, source-package revision, review state and dependencies. Load the selected topic's static content on demand through an explicit allowlisted manifest, not an eager import of every fullText. Keep server-only evidence/cache paths out of client bundles. Sanitize externally supplied HTML at the content boundary and avoid arbitrary executable source input. Preserve the static/no-teaching-JS artifact even if the navigation shell uses React.

Kilo owns adapter/integration changes; WebappAI owns UI/print behavior as agreed, with disjoint paths or a serialized patch handoff. A static export or server-capable deployment must be selected explicitly; do not assume a dynamic Next app is already offline. Authoritative chapter content remains versioned source artifacts, not divergent copied strings in TypeScript.

Acceptance: fresh install from lockfile where available, npm run build, type errors and route failures treated as failures, direct URL/refresh test, lazy-loading/network inspection, chapter navigation, review badges/limits visible, no raw PDF text/client secrets in bundles. For any live preview bind0.0.0.0 and use browser-safe relative service URLs. Build success alone cannot validate historical content or offline behavior.

## 10. Offline and print proof

Create a versioned static bundle with local fonts/assets or explicit fallbacks, local SVGs, relative chapter links, content/source manifest and release-state labels. Test with network disabled; no required CDN/API should break reading. A download link alone is not an offline test.

Print includes visible text equivalents for diagrams, sensible page breaks, readable body/caption sizes, tables without clipped columns, non-orphaned headings, grayscale distinction, source notes and footers that do not obscure content. Check the chosen paper size/margins on every chapter and sample every distinct layout type, then inspect all pages of the full merged proof for blank/clipped/missing content. Record renderer/browser/version, commands, page count, screenshots/defect log and output hashes. Keep large generated PDFs/screenshots in excluded artifact storage with reproducible manifests unless repository policy explicitly permits tracked proof assets.

The merged book must have continuous table of contents/page references, internal links, cross-chapter glossary consistency, accessible reading order and source index. Do not mark print accepted from CSS presence or SVG XML parsing. Actual screenshot, PDF and assistive-technology results remain NOT_RUN until executed by the responsible session.

## 11. Completion and continuing under blockers

Done for a chapter: declared scope and meaningful source-forward coverage accepted, all facts/qualifiers linked, independent A1/A2/A3 findings resolved for exact current revision, answer/recap/visual delta checks current, web/offline proof accepted and editorial release explicitly recorded. An excluded subtopic or missing primary source remains visible, not rebranded complete by shrinking scope silently.

Done for the volume: all approved28 catalog rows meet their contracts, cross-chapter continuity/chronology and exam asset indexes reconciled, full offline/print proof and editorial release complete. A source book being indexed is not a produced textbook; a textbook containing many citations is not a fully extracted source library.

The non-halting instruction means continue ready work, preserve checkpoints and switch to independent tasks when blocked. It does not authorize fabricated source access, unlimited retries, unapproved paid/provider use, false reviewer signatures, branch-policy violations or an infinite planning loop. Once this roadmap/design is delivered, the next work should be a ready production/review task, not another generic framework.
