# StudyForge autonomous recovery plan for MPPSC learning volumes

## 0. Purpose and honest starting point

The objective is a student-ready, understandable, accurate and complete learning system, not a large HTML file count, a pass report, a number of images or agent activity. The user has rejected the present learning quality. The programme must therefore rebuild topics from evidence and learner understanding rather than continue polishing weak output.

This document is a proposed plan, not a claim that a new orchestrator or independent agents are running. Review date: 25 October 2026. The fetched shared branch `arena/861081c9-mp` was inspected at `7ae2967`. The active checkout remains at `9bb93b6` because incoming files overlap valuable untracked work; no reset, clean, overwrite or forced merge is permitted. Reconcile the working tree safely before execution. Existing branch identifiers and previous progress claims must be verified rather than repeated as fact.

### What StudyForge actually does today

- `tools/studyforge.html` is a dynamic interactive planning and generation tool with staged workflows and approval state. Its exact live service requirements and full operational reliability require an end-to-end test.
- `book/audit/MASTER-STUDYFORGE-ORCHESTRATOR.html` at the fetched tip generates prompts, has a paste-and-preview desk and approval controls. Its `saveAgentResponseToRepo()` function displays an alert but does not itself commit, write the file, dispatch a job or synchronize agents. The page is therefore not yet an autonomous swarm backend. Its arbitrary HTML preview uses `innerHTML`; do not feed untrusted generated HTML into an unsandboxed privileged page.
- An orchestration dashboard may be dynamic. The student-facing books retain the existing static HTML5, accessible static SVG and print CSS contract. No script, canvas, animation or dynamic DOM belongs in served book pages.
- In this Arena session we do not have a direct tool to launch or message the named external agents or their chat UIs. A separate runner, enabled provider interfaces and a persistent host are needed. Do not claim that agents are communicating until a live integration test produces traceable replies and committed artifacts.

## 1. Definition of a useful learning topic

Each topic is a lesson that can be understood without the learner having to reconstruct the explanation from labels, bare facts or a diagram. The lesson must answer:

1. Why does this idea exist? Begin with a meaningful problem, not a decorative story.
2. What must the student know first? Explain ordinary language, terms and prerequisite concepts.
3. What exactly happens? Teach the mechanism in a traceable sequence, including conditions, units, exceptions and cause-effect boundaries.
4. Can the reader apply it? Provide a complete worked example and a contrasting case or counterexample where appropriate.
5. How is it different from a similar idea? Give a comparison, misconception or trap with an explanation, not just a warning label.
6. What is the Indian and relevant MP context? Use verified law, history, geography, public data or an explicitly labelled hypothetical example.
7. Can the student retrieve and use it? Provide concise recall, authentic official questions where verified, original practice otherwise, and Mains reasoning where the syllabus supports it.
8. Can it be read in multiple modes? Give static semantic HTML, printable layout and a complete adjacent text equivalent for every explanatory visual.

No prescribed story, ten-frame system or visual count can replace this teaching. The visual scaffolding and dilemma decision already requested for Economy are retained, but representations must communicate actual mechanisms and facts. A chapter-to-display asset map must resolve the counting ambiguity without silently multiplying or deleting assets. A 650-word Economy or English station is a unit boundary, not a chapter limit or a licence to omit content. Split topics across stations when necessary. Do not impose this ceiling on Polity.

## 2. Quality contract and evidence gates

### 2.1 Learner quality gate

An independent subject reviewer answers from the produced lesson, without consulting the source: define the concept, explain the mechanism, solve a changed example, distinguish the nearest competing concept, identify one condition and one trap, and answer a relevant exam question. Record the actual questions, answers and any unsupported leaps. The text fails if the reviewer needs facts that are not taught or if the explanation is merely a collection of headings.

### 2.2 Evidence and syllabus gate

Every claim with legal, historical, quantitative or current content gets a source and location in an internal ledger. Use official primary documents for statutes, judgments, budgets, notices and current figures. Academic authorities and books support conceptual and historical interpretation. Coaching materials are teaching and coverage inputs, not served authorities. A source excerpt is not automatically true: explicitly log disagreement, outdated facts, poor extraction and corrections.

The syllabus anchor records exact official exam, paper, unit and topic. Official PYQs need original paper, year, question and key provenance. Other questions are labelled original model practice. Budget figures say BE, RE or actual, period and units. Statistical series say base, vintage, geography, price basis and denominator. State-specific claims need state-level sources. Flag unverified facts rather than silently promote them.

### 2.3 Coverage gate

Maintain source -> PDF page -> atomic claim or example -> syllabus topic -> lesson location -> disposition -> reviewer. Every page is assigned, including diagrams, introductions, detours and scanned material. A text extraction count, heading, keyword hit, filled ledger or existing green test is not coverage. Each disposition is `COVERED_VERIFIED`, `PARTIAL`, `WRONG`, `MISSING`, `OUT_OF_SCOPE_WITH_REASON`, `NEEDS_OCR` or `PENDING`. Never calculate percent covered from unread pages.

Temporarily defer standalone MCQ books, not official exam papers. Preserve source files, duplicate identities and hashes. Check licence and redistribution restrictions; avoid reproducing large portions of third-party books. Teach in original language and cite appropriately.

### 2.4 Independent technical and accessibility gate

Use deterministic tests for nonempty required files, exact station anchors, semantic HTML, broken links, SVG XML, unique IDs, document structure, source and output consistency, raw and entity-decoded em/en dashes, scripts, hidden visual twins and negative fixtures. A check that skips a requirement must report `NOT_APPLICABLE` or `UNTESTED`, never a pass.

Perform actual desktop, mobile, A4, grayscale and assistive-technology checks. Record date, commit, viewport, browser, device or screen reader, screenshots and findings. Automated tools supplement but do not replace human or qualified independent evaluation. If no screen reader or human review is available, the status remains pending; never synthesize proof.

### 2.5 States and stop conditions

`SOURCE_PENDING -> EXTRACTED -> FACT_CHECKED -> LESSON_DRAFT -> AUTHOR_REVISED -> INDEPENDENT_REVIEW -> TECHNICAL_PROOF -> DEV_DONE -> ACCEPTED`.

A rejected unit returns to the first failed gate. `ACCEPTED` requires source, teaching, technical, visual and exam evidence at an immutable commit. No generic percentage is awarded. Block only the affected claim or unit while other units proceed. A hard stop applies to destructive Git actions, unavailable credentials, restricted operations or repeated unsafe failures. The dashboard reports waiting items, not fake success.

## 3. StudyForge-based orchestration architecture

### 3.1 Separate the authoring control plane from books

Build a local controller with a persistent database and worker processes. StudyForge is the planning and review interface, not the source of truth. Store task state, evidence and messages in structured files or SQLite, and persist durable artifacts in the repository where appropriate. Generated caches, PDF extraction indexes, screenshots and large datasets remain in ignored or external storage unless explicitly needed. Record versions and hashes in small tracked manifests.

Core components:

- **Scheduler:** creates deterministic unit tasks, dependencies and budgets; handles leases, retry and timeout.
- **Message bus:** durable inbox/outbox for agent-to-agent questions and results, with task ID, role, source commit, timestamp, sequence, correlation ID, exact output paths and evidence. A question routes to a responsible worker and does not stop unrelated tasks.
- **Workers:** adapters for researchers, writers, source reviewers, technical testers and independent auditors. Each returns a structured result plus artifact paths, never a self-declared acceptance alone.
- **Integrator:** the only writer to a given canonical file at a time. Checks base commit and ownership, applies bounded patches, detects concurrent edits, runs tests and records provenance.
- **Review dashboard:** shows claims, source pages, lesson, facts, figures, tests, review status, cost and bottlenecks. It cannot change the status to accepted solely by a checkbox.
- **Evidence store:** source IDs and page anchors, extracted text confidence, OCR status, claim links and dated official source copies or references, subject to permitted usage.

### 3.2 Real transport options and constraints

Preferred: official, documented API or supported CLI for each agent provider, using the user's already-authorized account and permitted automation. This needs a persistent runtime, provider access and possibly usage charges or quotas. Do not ask the user to paste secrets into chat or put credentials in Git. Use the platform's supported secure authentication, if available.

Alternative: Playwright or Python UI automation **only where the provider explicitly permits it** and only within a user-authorized, authenticated, persistent browser session. This session's sandbox does not automatically have access to the user's browser tabs or external agent UIs. Browser selectors, session expiration, CAPTCHA, rate limits, UI changes and provider terms make UI automation less reliable. Do not bypass CAPTCHA, security controls or access restrictions. A coordinator can pause a blocked worker and continue other work, but it cannot guarantee zero human intervention when a provider requires reauthentication or approval.

If no supported adapter exists, keep the task in `WAITING_FOR_TRANSPORT` with an exportable prompt. The existing copy/paste StudyForge interface remains a manual fallback, not autonomous execution. Do not invent agent access, no-key availability, responses or sign-offs.

### 3.3 Protocol, lease and retry

Task envelope: `job_id`, `unit_id`, subject, role, target branch and base commit, permitted input paths, exact source excerpts and pins, output schema, acceptance contract, deadline, budget, required independent reviewer and idempotency key.

Result: `job_id`, attempt, actual model/provider or agent identity where available, source commit, claimed status, output file and SHA-256, claims and citations, confidence, warnings, unresolved questions and tests. Raw responses must be stored or hashed with redaction of secrets.

Leases prevent two agents editing the same file. Heartbeats and bounded retries handle crashes. Once a result is validated, use the idempotency key to avoid duplicate writes. If an agent times out, check whether its work already completed before retrying. Conflicting edits go to a review queue, never last-writer-wins. Use a finite repair cycle: first failure -> return precise evidence -> repair -> full regression. After repeated failure, mark blocked and move to another independent unit.

Agents may discuss through the bus: reviewer sends numbered findings, writer answers each with a patch and evidence, source verifier adjudicates disputed claims, and auditor retests. The audit role must be independent of the writer, including a separate context and no self-certification. The system records all exchanges without needing a user to relay routine messages.

### 3.4 Git safety

Use the current Arena session branch only for this session. The session cannot create, switch to or push other branches. Other agents working on their already assigned branches follow their own environment rules. Here, use isolated read-only snapshots or detached worktrees for comparison and a single integration path on the current branch. Fetch before integration and push; never force, reset, clean or overwrite another person's work. The current untracked collisions require inventory, content comparison and a verified backup before any fast-forward. Do not store important work only inside a Git stash, since the sandbox's Git metadata may not persist between turns. Preserve and reconcile source and generated copies.

## 4. Operating workflow: one topic from source to publication

### Stage A: source intake

1. Freeze the exact source revision and hash. Inventory syllabus, official papers, PDFs, EPUBs, existing lessons and assets.
2. Extract embedded text and tables page by page, retaining page numbers and coordinates. Render page images for scanned or low-confidence pages. Use OCR where permitted, with confidence and a human or independent visual check for formulas, names, dates, tables and Hindi.
3. Split a page into atomic claims, examples, equations, definitions, exceptions and pedagogical sequence. Preserve original context. Link duplicates without deleting files.
4. Flag stale, contradictory or unsourced statements and send specific excerpt-based questions to an appropriate source reviewer. External researchers without repository access receive the exact excerpt and syllabus, with 2 to 5 numbered response parts.

### Stage B: learning blueprint

The planner records the learner's prerequisite, common confusion, exact learning outcomes, source coverage, explanation path, worked example, counterexample, MP context, question routes and suitable representations. It drafts a concept map and decides whether a story, timeline, table, comparison, equation or legal-case discussion genuinely helps. The independent reviewer challenges omissions and misleading simplifications.

### Stage C: explanation and evidence

The writer authors a complete, readable lesson in small coherent units. Every specialist term is defined before use. A separate verifier checks dates, units, legal text, formulas and citations. Illustrative numbers and invented dialogue are explicitly labelled. Real cases cite both argument and outcome; judgments name court, date, holding and paragraph, and do not fabricate dialogue.

### Stage D: visuals and answer practice

Create an image only if it carries a teaching function and has a factual lock and prompt. Overlay static SVG pointers or dialogue where useful. Never put essential facts only in raster text. Give complete text equivalents and provenance. For Mains, build a sourced answer framework and printable sketch. Genuine handwritten answers require a real source or clearly identified author; do not generate an image and describe it as a real student's handwriting.

### Stage E: challenge, proof and publish

A different reviewer attempts the learner quality test and checks source coverage. Technical workers run regression and negative fixtures, then inspect rendered output. The integrator publishes only reviewed content with a source/output manifest. A post-publish monitor flags stale rules and data without silently changing historical answers.

## 5. Subject-specific recovery plans

### 5.1 Polity and governance

**Learning problem:** legal provisions are easily converted into article-number lists without explaining who acts, under what authority, what limits apply and why courts disagree.

**Inputs:** Constitution and amendments, Constituent Assembly Debates, actual judicial opinions and orders, official statutes and MP rules, plus Basu, Pandey, Granville Austin, Ambedkar and other standard academic works. Preserve existing Polity ownership and independent review. Do not assume a prior 12/12 gate means the subject is complete.

**Teaching design:** explain constitutional trigger -> legal power -> actor and process -> limitation or remedy -> real case -> exam trap. Use side-by-side constitutional text and plain explanation, decision trees, annotated case timelines and a balanced courtroom where parties' actual positions and the holding are sourced. A legal diagram must not replace statutory detail.

**First vertical slice:** Governor and state bills. Reconcile Article 156(1) pleasure, Article 156(3) term and continuance, Articles 200 and 201, and the actual Presidential Reference. Cite judgment paragraphs; do not invent exact holdings. Then independently test cases, exceptions and MP relevance. No arbitrary 650-word cap.

**Workstream:** constitutional foundations; rights and remedies; Union and state institutions; federalism and local governance; bodies, elections, public administration and MP provisions; official PYQs and Mains. Resolve disputed legal findings before publication while other topics progress.

### 5.2 History of India and Madhya Pradesh

**Learning problem:** chronology alone does not teach why events happened, what institutions changed, or how national and MP history connect.

**Inputs:** NCERT and standard histories, primary archive records, gazetteers, MP sources and verified official exam papers. Preserve the current 28-module architecture unless the Chief issues a documented change; verify actual source-to-module map.

**Teaching design:** chronology -> causes and actors -> institutions and economy -> evidence and interpretation -> consequence -> MP connection -> comparison or trap. Use maps, sourced timelines, annotated treaty clauses and differentiated interpretations. Source primary text accurately; mark reconstructed dialogue as fictional.

**First slice:** a coherent 1857 MP episode or another high-evidence unit, using official archive or academic records for place, date, actors and consequences. Cross-check execution dates and avoid invented scenes. Do not use a fixed visual count to substitute for evidence.

**Workstream:** ancient, medieval, modern and MP regional history in parallel. Separate H16 opening transition from earlier medieval coverage, and integrate dynasties without duplicating or collapsing their periods. Evidence and OCR quality remain explicit.

### 5.3 Geography of India and Madhya Pradesh

The fetched root at `7ae2967` has no top-level `geography/` directory. This is an inventory observation, not proof that no Geography work exists elsewhere. First identify all source locations, official syllabus and existing ownership, then define canonical paths with the Chief. Do not invent an existing chapter count.

**Teaching design:** locate -> physical process -> spatial pattern -> human impact -> MP example -> map and exam trap. Teach scale, orientation, units and time periods. Use labelled static maps with text alternatives, cross-sections, climate graphs and soil-to-crop comparisons, sourced from official maps and data.

**First slice:** MP river basin and drainage. Explain divide, tributary, slope, irrigation and seasonal effects using a sourced basin map, a worked catchment example and contrasts with another basin. Verify current project statistics.

**Workstream:** physical geography; India climate, soils, agriculture and resources; human/economic geography; MP geography and environment; map skills, current events and exam practice. Validate map boundaries and accessible legends.

### 5.4 Indian economy and Madhya Pradesh

**Learning problem:** labels and diagrams have replaced the conceptual bridge, arithmetic and evidence. The previous D01 audit found contradictions between the price-basis table and the corrected SVG, and source notes themselves can contain errors.

**Inputs:** full StudyIQ, Ankit and Mrunal notes plus other relevant books, MoSPI, RBI, Union and MP budgets and surveys, Gazette notifications and official exam papers. Existing inventory at an earlier snapshot found 102 Ankit Part 1 PDFs, 16 StudyIQ PDFs and other sources. Confirm latest paths, duplicates and full page counts rather than trusting a transferred-file claim.

**Teaching design:** everyday economic question -> actors and incentives -> accounting or policy mechanism -> transparent worked numbers -> India and MP evidence -> counterexample and exam trap. The four-column dilemma must represent actual arguments and evidence, not a forced golden mean. Use image, SVG and text only where they add comprehension.

**First slice:** national income and value added, then fiscal deficit and mandi price deficiency. For national income, explicitly reconcile GDP at market prices, GVA at basic prices and net product taxes; distinguish factor cost and residency. Provide a complete numerical example, zero-tax assumption where applicable and consistent figure and twin. Review current 2022-23 national accounts series against MoSPI.

**Workstream:** D01 to D06 foundations; D07 to D12 money, banking and agriculture; D13 to D16 industry and external sector; D17 to D23 MP; D24 to D26 statistics, schemes and current data; Economic Reasoning F00. Verify statutory scheme details and data before publishing. Preserve the 16 explanatory SVG specifications and source-to-page ledger. Auditor 2 independently reviews but does not edit production HTML.

### 5.5 Science and technology

The fetched root has no top-level `science/` directory. Locate source books, syllabus and any existing work before defining the volume structure.

**Teaching design:** observation -> scientific principle -> mechanism with labelled diagram -> everyday and Indian/MP application -> limitations and safety -> exam trap. Use equations only after defining quantities and units. Distinguish established science from emerging technology and time-sensitive policy. Static cross-sections, sequences and comparison tables need complete text twins.

**First slice:** a syllabus-anchored foundational topic with adequate official and textbook evidence, selected from the actual inventory rather than assumed. The blueprint must state prerequisite, experiment or numerical worked example and common misconception.

**Workstream:** foundational physics, chemistry and biology; environment and health; technology and current applications, as supported by the official syllabus. Verify medical and safety guidance with official sources.

### 5.6 Ethics, integrity and aptitude

The fetched root has no top-level `ethics/` directory. Locate actual syllabus, existing work and authoritative source shelf before creating canonical units.

**Teaching design:** define a value -> distinguish neighbouring values -> expose competing duties -> map stakeholders and alternatives -> reasoned action -> implementation and accountability. Use case studies with realistic administrative constraints, not a list of quotations or a single supposedly perfect answer. Mark fictional examples as fictional.

**First slice:** conflict of interest and public accountability in a district office. Compare disclosure, recusal and institutional safeguards; identify legal rules only when sourced. Provide a short answer and a detailed case response with a transparent rubric.

**Workstream:** values and moral reasoning; attitude and aptitude; emotional intelligence; integrity and public service; governance, accountability and MP-administration scenarios; case studies and Mains practice, all anchored to the actual official syllabus.

### 5.7 General English Paper 5

English is a separate required learning stream alongside the six general volumes. Preserve the reported `english/` ST01 to ST03 work and reconcile it with the canonical `language/english/book/src/` target; do not silently discard or overwrite either.

**Inputs:** exact MPPSC Paper 5 syllabus and official PYQs, Aman notes page by page including introductions, detours, returns and deepening, other grammar books and authoritative dictionaries or grammar references. The 292-page Aman PDF contains scanned pages; text that only captures a watermark is not successful OCR. Verify the reported four-part English dossier and integration.

**Teaching design:** explain the meaning and use -> form -> contextual examples -> common misreading -> contrast -> graded practice -> bilingual translation where appropriate -> feedback and transfer. Use the approved five-step spiral as a teaching framework, but verify actual content, answer keys and source mapping.

**First slice:** articles and sound, including `a university` and `an hour`; explain why spelling alone is insufficient, then test new examples and provide Hindi-English explanations. Follow with the present-perfect and `since` distinctions without teaching false universal rules.

**Workstream:** grammar foundations, syntax and correction, vocabulary and comprehension, translation, precis and composition. Separate official questions from original exercises. A station count and a passing word-budget check do not prove the student can answer.

## 6. Parallelism and speed without losing quality

1. **Phase 0, safety and baseline:** reconcile the active branch and untracked work; inventory actual latest sources and outputs; identify available agent transports; take a reproducible baseline. No time claim until a measured run exists.
2. **Phase 1, representative vertical slices:** in parallel, each subject drafts one small end-to-end lesson using real evidence. Independent reviewers challenge understanding. Use first-failure feedback to improve the pipeline before scaling. The Economy and English work begins immediately; Polity gap work continues under its own ownership.
3. **Phase 2, bounded pipeline:** once the vertical slices meet the learning and evidence gates, issue independent topic units in parallel by source and target ownership. Source extraction for future units can run while authors and reviewers finish current units.
4. **Phase 3, coverage completion:** complete every syllabus unit and source page. Use the page ledger to identify unreviewed, contradictory and OCR-blocked pages. Audit in parallel; no artificial repeated planning rounds.
5. **Phase 4, integration and proof:** verify source/output parity, cross-chapter consistency, official PYQs, current-affairs dates, complete visual equivalents, navigation and printable book. Freeze a commit for independent acceptance.

The scheduler uses a configurable small number of concurrent workers based on provider limits and benchmarked throughput. Measure cycle time, retries, cost and review backlog before raising concurrency. This is faster than doing everything serially, but speed does not justify unverified sources or acceptance by a word-count script.

## 7. Minimum implementation backlog for the orchestration system

### P0: safe execution

- Reconcile untracked files and existing active branch safely, preserving the prior reports and assets.
- Confirm persistent host and actual agent transports. Create a local task database, job/event schemas, leases and audit log.
- Establish one controlled integration writer and immutable source snapshot per job.
- Remove or sandbox the unsafe unsanitized HTML preview. A static dashboard must not claim that a displayed alert has committed a file.

### P1: reliable agent loop

- Build one adapter for an authorized supported provider or permitted UI, plus mocked adapters for testing. Implement status, timeout, retry, duplicate detection, redaction and failure reporting.
- Implement independent writer/reviewer exchange and return actual artifacts. Verify a two-agent end-to-end loop on a harmless fixture before using book files.
- Build source-page and claim ledgers with traceable disposition and independently reviewed corrections. Add OCR-confidence routing.

### P2: publication proof

- Implement semantic HTML, XML, missing/empty/duplicate ID, no-JS, decoded-dash and per-figure twin tests with negative fixtures. Make test results identify scope and skipped checks.
- Generate browser and A4 screenshots and compare measured overflow. Use real assistive-technology tests where available, otherwise retain `PENDING`.
- Add source/output parity and cross-chapter consistency checks. Keep content and infrastructure work in separate files and review tracks.

### P3: operations and recovery

- Display per-topic evidence, unresolved questions, agent replies, rate limits, token/cost budget, retries, elapsed time and last heartbeat.
- Offer pause, resume and replay from durable checkpoints. Test duplicate dispatch, interrupted runs, conflicting edits, invalid citations, changed source PDFs and missing render dependencies.
- Treat unsupported provider or authentication failures as blocked transport. Do not attempt to bypass them.

## 8. Decisions and human involvement

The requested direction is autonomous routine execution and minimal interference. This plan assumes one initial approval of the overall learning standard and one authorized runtime/provider setup. Routine task allocation, agent replies, fix cycles, source verification and reports should then run without the user relaying prompts, subject to actual provider capabilities.

A user may still be needed for provider login, an expired session, financial authorization, a required CAPTCHA, access rights, conflicting editorial policy or an irrecoverable safety issue. Those are explicit exceptions, not recurring approval gates. High-stakes unresolved facts remain pending rather than invented. The user should be able to inspect one representative topic and change the teaching direction without approving every station.

Before scaling, the Chief should confirm the canonical Geography, Science and Ethics homes and role assignments after inspecting existing work. The orchestrator logs any unresolved architectural conflicts and continues unblocked work. No additional repeated planning round is required.

## 9. Acceptance of this plan versus acceptance of the books

This document is a plan for approval. It does not certify any existing topic, promise a finish date, claim that agents are communicating or imply access to a provider. Once the runner exists, every milestone requires an actual commit, readable student artifact, complete evidence and independent review. Progress is reported as completed, pending, blocked and reason, not as invented percentages.
