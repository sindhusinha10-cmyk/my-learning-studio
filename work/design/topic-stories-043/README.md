# R2-043: topic completion, enhancement, test and image-prompt user stories

## What this adds to the architecture

R2-042 defines37featuresand28chaptercompletioncontracts. This package defines **how to break an actual topic gap into bounded user stories** within those existing features, source/claim ledger, story pool, Studio feedback and independent-review architecture.

| Story family | Story types | Purpose |
|---|---:|---|
| Topic completion |8|Baseline, book comparison, conflicts, approved blueprint, explanation, practice, integration and topic exit|
| Enhancement |6|Prerequisites, causal narrative, comparisons, revision, scoped Owner feedback and language clarity|
| Visual/image workflow |5|Need/medium decision, comprehensive prompt brief, independent prompt review, authorized generation and accepted integration|
| Testing and review |13|Source, coverage, teaching, rendered visual, unit, integration, E2E, security, actual AT, actual print, regression, resilience and real human decision|
| Total conditional story types |32|Not32tasksforeveryheadingandnot32newphases|

Each type has a user-story statement, create condition, bounded scope, prerequisite evidence, outputs, positive and negative acceptance, actual reviewer lane, reuse rules and explicit non-applicability/blocker handling.

## Deliverables

1. [User story plan](USER-STORY-PLAN.md): readable per-story scope and acceptance.
2. [Machine-readable recipes](TOPIC-STORY-RECIPES.json):32conditionalstorytypesandtheexisting21phaseorder.
3. [Topic packet and dependencies](TOPIC-PACKET-AND-DEPENDENCIES.md): Chief's instantiation/claim/review and evidence process.
4. [Image prompt story](IMAGE-PROMPT-STORY.md): comprehensive prompt structure,13fieldbriefcontract,positive/negativechecksandgeneration/output-reviewgates.
5. [Image story contract](IMAGE-STORY-CONTRACT.json): generatedversusSVG/map/reuseroutes,actualexistingpool/authority.
6. [H16-S5 planning example](H16-S5-PLANNING-EXAMPLE.json): actual named-commit/hash input,32reasonedplanningdispositionsand3completepreviewreview/designstorypackets. No new canonical claims/tasks or manuscript changes.
7. `PACKAGE-MANIFEST.json`: exact file hashes and limited validation evidence.

## How a real topic proceeds

**Current scoped inputs/owner -> relevant book and claim comparison -> approved blueprint -> actual content/practice/needed enhancement -> accepted visuals as useful -> integrated topic -> applicable independent tests/reviews -> topic exit -> existing chapter exit -> book release.**

Reuse actual accepted work where valid. Current pending work remains pending, not silently accepted. Source findings determine missing topics/subtopics and actual delta size; the old heading list is not the syllabus. A topic may need several source tasks, no generated image, an SVG repair, and a teaching regression story; another may only need a narrow current-byte re-review. No fixed story/word/fact/visual quota.

Required evidence is not optional merely because a separate story is unnecessary. Scope and validate existing matching receipts rather than creating duplicate tasks. Essential missing source/AT/print/human evidence stays blocked. Story state/fixtures/schema/build/line count is not educational acceptance.

## Test strategy and scope

All changed factual/teaching content needs real current source/coverage/teaching dispositions. Actual visual outputs need independent visual fact/design review. Code and cross-service changes require appropriate unit/integration/security/recovery checks; user journeys require actual browser evidence. Accessibility/print/human checks run at the correct real topic/chapter/book scope with valid exact-artifact inheritance only; unavailable is NOT_RUN, not NOT_APPLICABLE.

Source testing means opening actual source pages and checking meaning/provenance/interpretation, not merely matching strings or adding page offsets. A derived manuscript or author's own child report is not independent verification. Actual AT/print/human tests cannot be simulated by model personas.

## Image prompt stories do not authorize image production

First decide REUSE/REPAIR/SVG_OR_MAP/GENERATED_IMAGE/OMIT based on learning need, actual sources and existing assets. A prompt-writing task supplies the comprehensive self-contained13fieldbrief, actual source constraints, exclusions/uncertainties, rights, caption/equivalent and exact placement.

Then a different qualified reviewer checks the prompt; actual authority/capability/free limits and current image execution policy gate generation. Existing imageclaimpolicyreservesgenerationtoAuditor3unlessseparatelyreviewedmigrationchangesit. Prompt writers/Kilos are not automatically approved generators. Actual generated output needs another independent rendered review before integration and browser/AT/print checks. No image/tool call is claimed here.

## Actual example and status

H16-S5inputisfrozenat5e8800b805514b3f10d3bebde85630a76ac90cb6,pathwork/topics/history-modern/h16/manuscripts/S5-two-reformed-armies.md,SHA256e40c8c5d586e77a904f63ef336295a2094636dd88a0b364cc7de73ddc646b761,47468bytes. Revalidate actual target/worktree before work; freeze is not current served identity or source truth.

Three review/design preview packets: source review, teaching review and visual-need decision. Chief must reuse/split existingR2-022-H16-S5andR2-022-H16-EXACT-RETESTscopebeforecreatinganythingnew. There is no assumption that a generated picture is needed or that actual reviewers are available. The image route stays blocked pending real choice/brief/authorization; no invented history to fill a prompt.

**Status: authored planning package, pending actual independent review and Chief disposition.** No new feature, canonical production story, assignee, READY promotion, image or release is inferred. Recipes are not a competing work pool. Existingstoryclaimsandhistoryremainuntouched;thispackageextends042anddoesnotintroduceanewexecutionauthority.
