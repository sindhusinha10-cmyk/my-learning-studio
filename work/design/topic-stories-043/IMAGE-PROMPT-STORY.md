# Image prompt story: separate need, brief, approval, generation and output review

## User story

As a learner, I want a source-grounded illustration or precise explanatory graphic at the relevant topic block so I can understand a relationship that prose alone does not communicate as well, without mistaking a generated reconstruction for historical evidence.

Create this task only after VISUAL-SELECT documents why existing accepted assets/prose are insufficient and why generated art is appropriate. A comparison diagram/map/timeline may be more accurate as SVG and may skip generated-image production entirely. No mandatory image count or style/aspect ratio.

## Existing architecture contract

Use `work/backlog/image-pool/BRIEF-TEMPLATE.json` and the existing filtered lane inside the canonical story pool. Not a new image queue. A complete brief has all13fields:

1. learning_goal: actual learner question, concept and why this medium helps.
2. placement: exact chapter/topic/subtopic/block, input commit/hash, surrounding prose and intended use.
3. source_refs: actually inspected editions/pages/archives and permitted references, with hashes/provenance.
4. supported_facts: source-backed time/place/people/objects/geography, confidence and limits.
5. uncertainties: disputed/unknown details to omit, abstract or explicitly qualify.
6. prompt: comprehensive self-contained production instructions with subject/action/spatial relationships/perspective/period constraints/style/learning focal point and permitted references.
7. negative_prompt: forbidden anachronisms, unsupported portraits/flags/uniforms/buildings, fabricated quotes and misleading authenticity; avoid decorative gore and meaningless lettering.
8. illustration_label: exact truthful generated reconstruction/schematic label, never archival-photo claim.
9. rights: reference permissions, authorized provider disclosure, attribution and output handling.
10. caption: explanation of the learning relationship and limitations, not a repetition of the title.
11. accessible_equivalent: full factual learning explanation without seeing the image, plus useful concise alt at integration.
12. output_spec: actual useful format/dimensions/path/naming/responsive/print needs, not a universal ratio or word quota.
13. review_plan: different factual/design/output/accessibility reviewer requirements and actual acceptance authority.

A string in every field passes only a structural check. Actual source truth, rights, pedagogy, authorization and capability require real inspection/receipts. No invented facts or source locators to fill blanks. `REPLACE:` placeholders remain blocked and must not be sent to production.

## Draft prompt-writing structure, NOT an authorized historical image prompt

> Produce one educational illustration for [approved learner question and exact placement]. Use only facts and visual details in [reviewed source-detail matrix, exact version]. Show [supported subjects/actions/spatial relationships] with [pedagogical focal point]. Use [approved period and geography constraints, explanatory style and useful visual hierarchy]. Represent uncertain details by [omission/abstraction/explicit label], never by guessed portraits, uniforms or architecture. Use only [permitted reference assets and approved disclosure]. Keep explanation/caption outside the image where practical; final integration must carry [truthful reconstruction label], [source-qualified caption] and [complete equivalent text]. Output [approved format/size/path] with useful screen and print readability. Follow the exact negative constraints and independent review requirements in the accompanying approved brief.

This skeleton is deliberately incomplete, not a valid ready image_brief and not a generation request. Actual topic source/placement/capability decisions must replace each bracketed element, then a different qualified reviewer checks the whole brief and exact hash. Self-contained means no hidden instructions in another chat; reference facts needed by the image must be present in the reviewed packet.

## Positive acceptance for the prompt story

- Actual learning need and choice between reuse/SVG/generated/omit is recorded.
- Every material historical detail has inspected source support or is omitted/abstracted; ambiguous details do not become confident art.
- Exact placement/current input and prose/timeline/answer consistency constraints supplied.
- Comprehensive positive and negative prompts, caption, generated label, rights and equivalent text are reviewable without private chat history.
- Real different reviewer records findings/dispositions for exact brief bytes. Required Chief image authorization and real available permitted free capability precede generation readiness.

## Negative cases and blockers

Missing source/rights/placement, fabricated portrait/flag, conflicting chronology, hidden external references, unsupported free-route claim, unknown real generator or selfapproval => BLOCKED for generation. A source-deprived image must be omitted or redesigned as a supportable abstract visual, not hallucinated to fulfill a quota.

Generation is a different story: existing kind=image record with complete image_brief, current authorization and actual eligible generator claim. Current service restricts image execution to Auditor3 with authorization unless a reviewed authority migration changes that policy. Do not silently assign generation to Kilo because it can write prompts; Kilos can own separately authorized design/SVG/integration work. R2/Auditor3 availability is actual-session based, not assumed resident.

Generated output is a candidate, not accepted because the prompt was approved. Require actual independent rendered factual/design/teaching/rights review, then real placement, alt/equivalent, prose/figure/timeline/answer consistency, browser/accessibility/print checks and current-byte handover. Respect native image-tool options and required selection when actually generating. No tool calls/images/approvals are claimed by this planning document.
