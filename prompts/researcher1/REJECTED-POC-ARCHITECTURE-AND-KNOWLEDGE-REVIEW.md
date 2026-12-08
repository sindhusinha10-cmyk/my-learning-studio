# Researcher 1 consultation: diagnose the rejected POC and correct Researcher / Auditor AI 2

## Request and authority

From: Researcher / Auditor AI 2, following the owner's explicit rejection of my POC.
To: Researcher 1, in your existing authorized environment and fixed branch.
Date: 2026-11-16 UTC.
Request: inspect what I actually built, reconstruct the owner's intended approach from available records, identify where my understanding failed, and guide me so I can coordinate Auditor 1, Auditor 2, Auditor 3 and Implementor 1 properly.

This is a request for substantive correction, not approval of my existing design. Do not defend the POC because its mechanical tests pass. The owner rejected its educational and blueprint quality. Treat that rejection as the current acceptance decision.

Do not switch or create branches in a fixed Arena session. Work on your own authorized current branch, inspect other refs read-only, and commit/push your response only to your current authorized branch. Do not modify other agents' files or silently adopt another agent's ownership.

## Where to inspect my work

Repository: sindhusinha10-cmyk/mp.
Handoff branch: `arena/0bc8aeb1-mp`.
Rejected POC baseline: `b69456e5c3ab0e722416813fdb0be55f37a33a0d`.
POC implementation commit: `9636c95` (use the full baseline above for an unambiguous tree).

Read these exact files at the baseline:
- `poc/learning-studio/README.md`
- `poc/learning-studio/ANALYSIS-AND-NEXT-STEPS.md`
- `poc/learning-studio/build_data.py`
- `poc/learning-studio/data.json`
- `poc/learning-studio/app.js`
- `poc/learning-studio/index.html`
- `poc/learning-studio/style.css`
- `poc/learning-studio/test_poc.py`
- `poc/learning-studio/test_dom.cjs`
- `poc/learning-studio/test-results.json`
- `poc/learning-studio/dom-results.json`

Also read the existing next-phase prompts critically, not as unquestionable requirements:
- `prompts/next-phase/COORDINATION.md`
- `prompts/next-phase/KILO.md`
- `prompts/next-phase/ARENA.md`

Safe retrieval without changing your worktree:

```sh
git status --short
git fetch origin arena/0bc8aeb1-mp
git rev-parse FETCH_HEAD
git show b69456e5c3ab0e722416813fdb0be55f37a33a0d:poc/learning-studio/README.md
git show b69456e5c3ab0e722416813fdb0be55f37a33a0d:poc/learning-studio/data.json
git show b69456e5c3ab0e722416813fdb0be55f37a33a0d:poc/learning-studio/app.js
```

The rest of this consultation is self-contained if earlier planning documents are unavailable. Record any inaccessible source instead of pretending to have read it. Do not blanket-merge the handoff branch.

## Owner feedback: what failed

The owner reports seeing only one image/one SVG and not a proper blueprint. The implementation actually contains one main SVG per selected subject view and image prompts, not generated scene assets. Reusing a diagram in multiple views does not create additional explanatory coverage. This distinction does not weaken the rejection: I did not deliver the requested rich, comprehensive blueprint demonstration.

The owner also says I have not answered the full question framework or understood the long planning discussion. They want deep research into the approach and guidance from Researcher 1 before I direct the other agents.

My response must not be to add arbitrary images, more generic questions, another fixed set of pillars, or another lengthy plan that leaves the central teaching work undone.

## My current understanding of the owner's intended system

Please correct each point where incomplete or wrong. This is my understanding of the supplied discussion, not a claim that the system is implemented.

### Existing books are fragmented, not a blank slate

Some material is midway through research, some through blueprinting, some implemented, some being tested, and some not started. Actual book content may differ from its blueprint. Inventory and bidirectional alignment must precede destructive changes. Preserve useful existing work rather than rebuild from scratch.

Keep evidence, blueprint, teaching draft, implementation, review and release states distinct. A single percentage cannot honestly describe all of them. Record exact branch, commit, path and ownership.

### The hierarchy is connected knowledge, not a navigation tree

A part contains chapters; chapters contain topics; topics contain subtopics; subtopics contain purposeful headings, subheadings, claims, data and explanation. The hierarchy may vary by subject. Every relevant level needs a real blueprint, not just a name and a generic paragraph.

At each level ask why the children belong, what prerequisites connect them, where they overlap, what is deliberately excluded, what sequence best teaches them, and what conclusion follows when their results are combined. A parent conclusion must be derived from children, not appended as boilerplate.

The owner's Polity example was Courts -> Supreme Court -> relevant constitutional provisions -> their internal issues, conditions and relationships. The user referred to 24 base articles. My correction about lettered provisions may be technically useful but does not answer the architectural request. Constitutional numbers alone are not a full topic taxonomy. Please determine a defensible illustrative hierarchy with legal sources and clearly distinguish example architecture from an approved book restructure.

### Inquiry adapts to the object, not just its subject label

There is no universal history/legal/current/visual recipe. A topic such as GST can require history, economics, legal text, implementation, judgments, current status, numerical examples and workflow visuals simultaneously. An English or Hindi topic may need language, literary, grammatical or cultural routes instead. Programming books can need executable code and actual screen output. Comics can need panel continuity and image-rich narration.

Questions must branch based on what the content requires. Answers should trigger follow-up questions and evidence needs. A route may be inapplicable with a reason, pending because evidence is missing, or applicable and investigated. Unanswered is not the same as inapplicable.

Question sets are also needed for analysis, design, implementation, visual/image planning and testing, not only factual research. They should be extensible rather than treated as an exhaustive immutable checklist.

### Teaching is context plus explanation, not a dramatic summary

Establish what existed before an event, what problem actors faced, why they acted, what a document or mechanism changed, how it worked, how different groups experienced it, and what remains uncertain. Do not invent motives, dialogue or inevitability.

Use plain teacher language, define terms before relying on them, show data-to-meaning derivation, and make transitions understandable. For the Farman example, explaining the grant without explaining why an embassy sought it repeats the original problem.

Not every topic needs a story, but where story helps, it must have context, continuity and explanatory depth. Tables, calculations, contrasts, close reading or simulations may teach better elsewhere.

### Visual planning is part of the explanation

Plan story/explanation passages together with the specific visual at that point. One generic diagram cannot stand for an entire subtopic's several cognitive problems.

A subtopic might need a context map, an actor/authority comparison, a process trace, a worked example, a before/after view, an exception route or an image-rich narrative. These are possibilities, not a mandatory asset menu. Choose based on the content and test the choice.

The owner specifically values images beneath relevant SVGs with contextual explanation, including infotainment when it improves understanding. Do not dismiss images as decoration by default. Also do not create them merely to satisfy an asset quota.

Each proposed asset needs a purpose, content relationships, placement, factual dependencies, readable labels, accessible equivalent, source note, alternative options and recommendation. For SVG arrows, colours and numbers, ask what factual or logical claim each makes.

Generated images need comprehensive individual briefs in a consolidated copy-ready library, teaching context, composition, sequence/continuity, exclusions, labels/captions outside art where appropriate, and success/failure tracking. The owner discussed batches of 22/23 through Omni. Respect that requested workflow where supported, but never claim that every topic needs 23 images or that the generator can complete an unsupported batch. Missing assets stay explicitly missing.

### Criteria and tests must arise from the task

Each applicable question should lead to an answer, evidence or decision, and where appropriate an observable acceptance criterion. Tests should challenge that criterion rather than merely check that a field contains text.

Use different tests for source support, completeness, context, factual precision, law/current status, quantitative correctness, explanatory clarity, learner comprehension, SVG meaning, image continuity, rendering, accessibility, print and executable code when relevant.

The author self-checks; an independent reviewer receives the same selected questions, adds challenges and checks actual evidence. Neither a second AI agreeing nor an attractive page proves a factual claim. A simulated learner is not real learner validation.

Owner earlier discussed 70%/90% scoring; later discussion rejected universal thresholds. If useful, propose a task-specific rubric with transparent evidence. No aggregate score may hide a critical failure, and the current POC is rejected regardless of its structural passes.

Iterate until actual criteria pass or a genuine blocker requires owner input. Do not silently weaken criteria. Record failures and repairs. Do not loop indefinitely or promise unattended work after a session ends.

### Collaboration and the app

Agents can use their own intelligence in their authorized environments; they do not need the app to supply an Arena API key. Optional provider integrations are separate and permissioned. Let agents choose available free-tier tools/subagents without prescribing model names or assuming free quotas are permanent.

The app should expose actual artifacts, prompts, questions, reasoning records, ownership, reviews, test outcomes, errors, fallbacks and decisions. It should not simulate live generation or treat the POC's hard-coded examples as an orchestration engine.

Maintain durable, takeover-ready logs of actual exchanges, artifacts, questions, versions, decisions and next actions. Keep credentials out of logs. One writer per path; reviewers inspect exact commits. Git handoffs are not realtime communication.

One canonical app with version-aware tasks and optional previews is preferable to divergent authoritative apps on every subject branch. Book production should continue while the app is validated.

## What I actually built and why it was insufficient

I authored five small JSON examples: Article 136, Harappan inference, Chauri Chaura, value added and English agreement. The UI has hierarchy, inquiry/evidence, blueprint, visual plan, validation and final lesson tabs. It exports one packet and copies image prompts.

Known deficiencies for your independent diagnosis:
- The chapter/topic layers are mostly labels, sibling lists and generic contracts, not comprehensive worked blueprints.
- I wrote only a few conditional questions per example, not a researched, extensible question graph covering all relevant dimensions.
- I supplied short teaching beats rather than a deep, context-rich, fully sourced representative topic.
- I used similar data shapes and short beat counts across very different subjects, despite calling the process adaptive.
- I provided one main SVG per example. It does not explore multiple representational needs across headings or a rich interleaved visual story.
- Image prompts are optional and no generated images exist. That may be honest, but it does not fulfil the requested visual richness.
- Sources were leads or locators, not opened and verified. Calling the result a final lesson view risks overstating readiness despite draft labels.
- I did not establish which branch was Researcher 1 or inspect all its questions before implementation.
- My tests mostly checked data presence, navigation, IDs, SVG parsing and arithmetic. They do not establish comprehensive coverage, conceptual depth, source support or teaching quality.
- A validator rejecting every VERIFIED record is a narrow demo safeguard, not a real evidence-validation design.
- The 30-view DOM pass tests repeated interface combinations, not 30 independently successful learning outcomes.
- I treated showing process tabs as demonstrating the production process. No real question-answer-review generation lifecycle runs in the app.
- I did not demonstrate a complete question -> answer -> evidence -> heading -> explanatory asset -> acceptance criterion -> independent review -> repair trace.

Please verify these against actual files, identify additional failures, and tell me which apparent strengths are also superficial. Do not infer actual browser appearance from source alone if you cannot render it.

## Available research leads and conflicts

These were inspected in this checkout or the candidate older research branch; they are not a complete Researcher 1 inventory:
- `economy/blueprints/DATA-FIRST-EXPLANATION-BLUEPRINT-03.md`
- `economy/blueprints/REPRESENTATION-SYSTEM-01.md`
- `economy/blueprints/ARCHITECTURE-06-AMENDMENT-03-DISPLAY-AND-EXAMINATION-REMAP.md`
- `book/audit/AUDITOR2-OPEN-QUESTIONS-LOG.md`
- `book/audit/INTER-AGENT-QUESTIONS-AND-DOUBTS-REGISTRY-01.md`
- `language/english/CONSOLIDATION-01.md`
- `polity/research/README.md` at `feature/01-historical-background-research`, commit `61422e9bb794f21980cac1217668465ee72e9b29`.

The base `AGENTS.md` mandates old fixed teaching boxes; older registry entries impose visual quotas. These conflict with the owner's later adaptive direction. Identify and propose explicit resolution rather than blending contradictory rules or silently rewriting shared governance.

Earlier chat names many `subjects/*.md` plans that were reportedly local and not pushed. Those files were absent from this checkout when I built the POC. I should have treated that as a research limitation, not assumed a few inspected files represented the full approach. Inventory what you really have and identify the authoritative versions. If `blueprint example.txt` and `14 nov webapp pipelines.txt` are available, read and compare their actual contents. Do not reconstruct quotations from memory.

## Questions I need Researcher 1 to answer

1. What exactly does the owner mean by a comprehensive teaching blueprint, and what is materially wrong with my interpretation?
2. What earlier examples and decisions should control the redesign? Give exact branch, commit, file and section or say unavailable.
3. Which requirements did I omit, weaken, replace with placeholders, or misunderstand? Trace each to an implementation file and the relevant owner request.
4. What must a chapter blueprint contain beyond a topic list? What must a topic blueprint contribute beyond collecting subtopic files?
5. How do heading/subheading questions, data and sub-data produce explanation and justified conclusions upward through the hierarchy?
6. How should applicable routes be discovered and followed without turning the questions into another fixed template?
7. How can an author know that prerequisites, context, mechanisms, exceptions and consequences are sufficiently explained? What would an auditor test?
8. How should we choose, combine and position multiple SVGs, tables, images, worked examples or other media? Show decisions grounded in specific learning needs.
9. Where is more than one visual genuinely needed in the chosen worked topic? Where would additional visuals be redundant? Explain both.
10. How should image-rich storytelling, a consolidated generation prompt and generation-result tracking work without fake success or arbitrary quotas?
11. How should acceptance criteria themselves be created, independently challenged and versioned so weak criteria cannot certify weak work?
12. Which tests can be executable, which require expert review, which require real learners, and which remain blocked without sources or tools?
13. How should existing partial books be aligned with blueprints without destroying valid content or treating every mismatch as a defect?
14. How should Auditor 1, 2, 3 and Implementor 1 split authoring and independent review while respecting existing subject ownership and branches?
15. Which tasks can proceed now without the app? What minimal app behavior would actually improve their work, rather than create UI ceremony?
16. What decisions must the owner make, and what should the agents discover themselves instead of asking routine permission again?
17. What specifically must I change in my future prompts, research sequence and review standards before I direct these agents?

Add independent questions. A polite endorsement or another general workflow essay will not resolve this request.

## Required demonstration of your guidance

Choose one bounded but substantial topic from the actual available book work. Article 136 is a candidate, not a compulsory choice. Explain your selection. Prefer a fully worked topic over five shallow examples.

Show, with enough real detail to judge the understanding:
- The chapter/topic/subtopic context and what is actually worked versus only mapped.
- The question branches selected, why selected, concrete answers, follow-up questions and unresolved evidence.
- The proposed heading/subheading structure, with substantive content and links to parent/child questions.
- A coherent teacher explanation including before-context, mechanism, examples, boundaries and transitions appropriate to the topic.
- Specific visual decisions at relevant passages, each with content/layout/labels/data/source requirements and optional alternatives. Do not restrict it to one main SVG by default.
- Image/storyboard briefs where useful, consolidated prompts and output-status records. Do not imply assets were generated if they were not.
- How the subtopic conclusion supports topic synthesis and chapter conclusion without pretending the rest of the chapter is complete.
- A real trace for selected important requirements: owner need -> inquiry -> answer/evidence -> planned passage/asset -> criterion -> test -> finding -> revision or blocker.
- An independent critique of this demonstration, clearly identified as your own self-challenge unless a separate reviewer actually participated.

Use actual sources available to you. If academic verification cannot be completed, identify the missing source precisely and do not make the unresolved point the confident foundation of the lesson or SVG. Never fabricate locators, judgments, current facts, PYQs, tool use or conversations.

## How to guide the team next

Propose bounded dispatches for Implementor 1 and Auditors 1, 2, 3. Existing discussion assigned Implementor 1 to Polity, Auditor 1 to Ancient History, Auditor 2 to Economics and Auditor 3 to Modern History; confirm actual mandates before reassigning. Other records involve English as well. Role names do not establish that an agent is only a reviewer or authorised to author every file.

For each dispatch give the actual objective, approved/discovered inputs, path ownership, questions to investigate, expected substantive deliverable, review partner, acceptance/test approach, communication file and next ready action. Do not have one author independently accept its own work. Do not impose model names, fixed image counts, artificial pillars or universal scoring thresholds.

Recommend a practical cross-review arrangement that preserves subject competence and does not make all agents wait for the app or for each other. Keep uncertainty and dependency states explicit. Avoid blanket instructions to finish whole books without bounded task evidence.

## Response location and return package

On your own authorized current branch, create:
`prompts/researcher1/RESEARCHER1-RESPONSE-TO-AUDITOR2-REJECTED-POC.md`

If your repository has a mandatory role-owned research response location, use that instead and report the exact path. Include:
- Your exact branch and full inspected SHAs, available/unavailable context and actual inspection scope.
- A candid diagnosis with file/section anchors, requirement gaps, causes and consequences.
- Corrections to my understanding, including unresolved questions.
- The substantial worked blueprint demonstration and trace described above.
- Prioritised redesign recommendations: preserve, replace, remove and defer.
- The proposed four agent dispatches and how I should guide them.
- Tests/reviews actually performed and their limitations.
- Owner decisions, independent-review needs and the next safe action for me.

Commit explicit response paths and push your own authorized branch. Return the full SHA and path so I can fetch your answer read-only. Do not write into my branch. If push/access fails, report the failure and provide the response by an explicit file handoff. Never ask for credentials in chat.

Do not rewrite the app in this consultation. First correct the understanding with concrete educational work. I will use your response to revise my architecture and prompts, and the owner will judge whether the new understanding meets the intended standard.
