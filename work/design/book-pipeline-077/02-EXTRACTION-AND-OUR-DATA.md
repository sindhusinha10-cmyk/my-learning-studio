# Lossless extraction and attributed OurData

Status: execution contract, not evidence this stage is complete.

## Input

ApprovedStep1, authorized source PDFs/images, extraction tool/version/settings, approved skeleton and source identities.

## Processing and solution approach

Benchmark representative clean, scanned, custom-font, two-up, Hindi/table/infographic regions. Hybrid extraction/OCR avoids duplicate text. Freeze raw blocks with sourceID/hash/PDFsheet/observed label/bbox/order/kind/method/text/hash. AI proposes block-to-heading mappings; Python copies original text. Keep OCR corrections separate. Preserve meaning in figures/tables/footnotes with explicit review status. Record primary placement, links, reviewed exclusions and unresolved blocks. Freeze backup and restore in isolated destination.

## Output

Per-book Markdown plus raw immutable extraction, page/block manifests, corrections, attributed OurData, placement ledger, exclusions, backup manifest and restoration evidence.

## Validation and testing

PDF-to-extraction fidelity separate from block-to-placement accounting. Check missing regions, OCR dates/names/numbers/negation, columns/tables/footnotes/captions/diagrams. Check set/hash equality, no invented IDs/duplicate primary placement, context-preserving semantic placement. Restore/parse/hash comparisons and independent visual/source review.

## Inquiry and rethinking seeds

Could a missed footnote reverse meaning? Did OCR skip an image region on text page? Is source text unchanged? Is everything accounted for? Is it in the right context? Can the exact snapshot be restored?

Producer generates additional topic-specific questions. Independent critic challenges assumptions, options, missing perspectives, clarity and representations. Record proposed change, evidence, likely benefit, risk, adopt/reject/defer rationale, affected artifacts and retest. Do not mechanically impose these questions as learner headings.

## Exit and next stage

Necessary unresolved blocks zero; fidelity risks reviewed, explicit exclusions justified; exact placement and independent backup check. Hashes do not prove OCR captured the PDF. Never blank originals.

Next: Step3A gap research and verified CompleteData.

## Common contract applying to this stage

Read 00-INDEX.md, 07-VALIDATION-AND-IMPROVEMENT.md, 08-VISUAL-MENU-AND-SAFETY.md and09-CONTINUITY-AND-PARALLEL-PROTOCOL.md. Original Claude/Kimi question banks remain linked authoritative inputs subject to latest Owner corrections; this file is not an exhaustive substitute.

Actual stage record: taskID, question/outcomeIDs, inputs(path/revision/hash/locator), eligibility, producer/session/model/runID, actual action/tool/version/settings, result path/hash, questions/decisions, self-checks, non-author findings/limits, improvement alternatives and dispositions, repair/retest refs, gate decision and next cursor. Record result generation and observation times separately. No secrets or raw private reasoning logs; record actions and concise decision rationale.

UI must open full safe inputs, readable outputs and validation reports, not only count/boolean/status or500character preview. Privacy-sensitive full source dumps stay internal. PASS/FAIL/BLOCKED/NOT_RUN/PENDING explicitly; saved logs not live reasoning. An author/model switch is not independent review. Repeat meaningful tests as risks/findings require, not rote model voting. No failure averaged away, no quota replaces outcomes.

Do not delete prior valid work or blindly rerun everything. Inventory exact current artifact, identify missing/failed criterion, repair smallest sufficient slice and retest dependents. Ask peer on ambiguity; record reversible options and proceed on explicit delegated safe default. No irreversible/source-scope/security/cost/rights/Owner release guesses.
