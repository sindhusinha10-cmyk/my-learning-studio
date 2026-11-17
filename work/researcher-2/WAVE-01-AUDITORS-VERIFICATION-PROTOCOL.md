# WAVE-01: independent verification protocol for Auditors 1-3

Issued: 2026-11-16 UTC by Researcher 2. State: ISSUED VIA GIT, not acknowledged/running/accepted. Source authority: owner mandate and framework at `65d28cfd3bbd35e3e67a4f8bed21a701762f1e36`. Task scope and target IDs are in `WAVE-01-IMPLEMENTOR-1-DIRECTIVE.md`.

Begin preparatory source discovery and test design now. Do not wait for Researcher 1. Review actual submitted notes/specs/files as soon as Implementor 1 publishes a target SHA. Do not fabricate an audit against a nonexistent submission; until then the content verdict is NOT RUN. A candidate PDF search hit or planned browser step is not executed verification.

## A. Identity, ownership and shared evidence rules

Each auditor works on its own authorized fixed branch and reports exact source/base/submission SHAs. Audit the target's actual semantics, not its filename number alone. Known conflicts include the stale 01A master and the H17 colonial-machinery specification versus the Revolt filename. Do not certify a draft merely because it uses a familiar ID.

Proposed exclusive return namespaces for this bounded wave, absent at the canonical handoff pin:

- Auditor 1: `work/auditor-1/r2-wave-01/**`.
- Auditor 2: `work/auditor-2/r2-wave-01/**`.
- Auditor 3: `work/auditor-3/r2-wave-01/**`.

Verify these against the recipient's current claims before writing. On conflict, preserve the existing owner and report a disjoint role-owned return; do not overwrite or silently take a stale lock. Auditors do not directly modify Implementor 1's notes or one another's findings. Production books, catalog, UI and shared register retain their existing writers. Chief resolves ownership; Arena is the shared-register writer.

Every finding records target/revision, exact passage/element, observed defect, severity, evidence, correction direction, dependency impact and retest. Distinguish PASS, FAIL, BLOCKED, NOT RUN and justified NOT APPLICABLE. No universal quality percentages. A materially unsupported claim, misleading relation or unsafe rendering cannot be averaged away.

## B. Auditor 1: sources and factual accuracy

### Execute

1. Identify actual primary/academic sources and editions for the claims driving each target's explanation and diagram. Open cited physical PDF pages and relevant context; record printed locators too where present. Source identity/hash establishes which bytes were used, not truth or completeness.
2. Check grant/authority/forum, event/date/actor, causation, quantities, units, treaty terms and legal boundaries. Separate primary evidence from scholarly interpretation and authored examples. A bare source title or copied citation is insufficient.
3. Prioritize P-01A3 historical court/appeal/grantor distinctions and H-BENGAL chronology/revenue/responsibility claims. For P-01A2, test event-date pairing; for P-01A5, distinguish 1757 political consequence from the 1765 revenue settlement. For H-ALLIANCE, verify the actual treaty/example and whether a claimed condition is universal.
4. If a source is unreadable, inaccessible or ambiguous, record what was attempted, what would resolve it and which claim remains blocked. Do not invent a page or call extraction failure a contradiction. Continue independent claims/targets.
5. Where new text changes a fact, identify affected visual labels, worked examples, conclusions and expected task answers. Request re-review of that dependency set.

### Falsification cases

- Commercial privilege presented as proof of territorial sovereignty must fail.
- Historical appeals and modern Supreme Court jurisdiction collapsed into one institutional route must fail until the claim is accurately bounded and supported.
- Diwani assigned directly to the immediate Plassey outcome without the later settlement must fail.
- An exact famine/debt figure without its actual authority/period/qualification cannot be accepted just because other notes repeat it.
- Source-backed differences between treaty examples cannot disappear under a universal alliance diagram.

Return opened-page observations and verdicts, not only a bibliography. An unverified mirror cannot be described as authenticated official current text. Do not upload entire PDFs to external providers. Reviewer competence/source availability limits remain explicit.

## C. Auditor 2: cognitive pedagogy and flow

### Execute

1. State the intended novice and prerequisite assumption. Read the actual notes in order and mark the first unexplained term or inferential jump. Distinguish an observed learner problem from your design hypothesis.
2. Ask whether the explanation resolves the target's specific misconception: monopoly versus sovereignty, historical grantor/governor/court/appeal forum, or revenue versus responsibility. Correct labels alone do not establish understanding.
3. Check examples/analogies preserve limits and whether each visual clarifies its named relation. A timeline is not causal proof; a hierarchy position is not a grant of legal entitlement. Compare prose, caption, twin and model answer for consistency.
4. Detect filler, repeated template boxes, unsupported certainty, circular definitions, name/date dumping and arbitrary shortening. A complete useful explanation may be short or long. Do not replace a 550-word cap with another quota.
5. Attempt a changed-fact task whose answer requires reasoning and appropriate uncertainty. Inspect whether a superficial keyword answer could pass. If a model answer reveals everything, use a distinct scenario for actual transfer review.

### Falsification cases

- After reading P-01A1, a response 'the company had a monopoly, therefore it ruled the territory' must not pass.
- For P-01A3, remove the labels and ask what each relation means; inability to distinguish power-granting from appeal routing reveals a real design gap.
- For H-BENGAL, ask why collecting revenue and bearing administrative responsibility need not coincide; reciting two institution names is insufficient.
- Change which party bears a treaty cost/constraint in H-ALLIANCE. The explanation must reason about the changed arrangement, not repeat 'British expansion'.
- A paragraph meeting a word count but missing the key qualification fails pedagogy review.

Return anchored passages, the mental roadblock, proposed revision and retest reasoning. Mark actual learner transfer NOT RUN unless a real consented learner participated; do not invent responses/scores. Avoid turning the auditor checklist into compulsory learner-facing headings.

## D. Auditor 3: technical, zero-dash and Git integrity

### Execute

1. Inspect exact changed/staged paths and role ownership. Confirm the recipient's authorized branch and baseline; reject unrelated changes, credentials, dependency trees and generated caches in the patch.
2. Scan explicit authored notes, SVG content/metadata/comments, twins, captions and exports for U+2014/U+2013. Hyphens are permitted. Verify the scanner's path resolution; a no-input or wrong-root invocation is not a meaningful pass. Preserve source bytes and label any normalized transcription instead of rewriting immutable evidence.
3. Parse produced SVG XML; verify unique IDs and actual aria-labelledby targets, title/description, viewBox and semantic relation. Reject executable/import-unsafe content and external resource dependencies. File existence/spec presence alone is insufficient.
4. Inspect actual geometry, labels, order, contrast and twin equivalence at supported reading widths and print. A parser cannot prove no clipping. Static notes/export must retain essential teaching with JS disabled. Separate browser/manual rendering evidence from static/DOM tests.
5. Validate links/asset paths and source/output parity in the declared package. Run relevant regressions for touched behavior and `git diff --cached --check` before commit. Check the actual push result and clean/remaining worktree state; do not claim commit/push from intention.

### Falsification cases

- Seed a prohibited dash into a scratch copy: the scanner must fail and identify it. Do not commit the bad fixture as learner material.
- Break XML closing syntax, duplicate an ID or remove a referenced description ID: the corresponding checks must fail. A passing generic parser is not enough for ID-reference validation.
- Make a visual arrow contradict its twin: semantic/render review must fail even though XML parses.
- Use a nonexistent asset path or clipped text: mark the relevant rendered/print criterion failed or NOT RUN if unobserved, never automatically PASS.

Return exact commands, tool/environment versions as relevant, exit codes, actual inspected outputs and scope limits. A global zero-dash claim must match a global scan; scoped clean new files do not erase unrelated existing violations.

## E. Review integration and closure

Auditors can review in parallel and return each target independently. Implementor 1 responds with a correction revision or evidence-backed dispute. Researcher 2 reconciles findings without overriding an auditor's unresolved source/technical concern. A review against an older version stays historical; dependent tests/reviews must bind the final version before acceptance.

After fixes: rerun the original failing probes, affected negative cases and the relevant regression. Changes to shared explanations/visuals require cross-target regression where dependencies overlap. Required real learner, browser/print and source checks remain separately visible. No author self-check or Researcher 2 synthesis substitutes for independent Auditor 1/2/3 work.

Return actual work through Git with a full SHA and target IDs. Do not claim a conversation occurred until the recipient actually replies. Researcher 2's issuance of this protocol is not evidence that an auditor has begun, that source pages were opened, or that a chapter is accepted.
