# Owner Discussion Record: Teaching Research and Workstream Decisions

Date: 2026-11-16 UTC

Status: OWNER-DIRECTION-RECORDED; Gemini task NOT DISPATCHED; mail NOT SENT; implementation NOT ACCEPTED

Purpose: Preserve the Owner's decisions from the current discussion and provide one copy-ready Gemini research task. This is a decision record and handoff draft, not a replacement for the existing book-production plan, canonical task pool, source gates, or actual Chief assignments.

## 1. Owner's teaching objective

The learner-facing books must teach through clear, coherent explanations and engaging storytelling where the subject and evidence support it. They must not become disconnected facts rearranged under headings. Storytelling is a teaching method, not permission to invent events, dialogue, motives, dates, sources, or causal certainty.

The Owner wants the authoring AI to study varied YouTube teaching approaches and use them as inspiration. The AI may select, combine, adapt, or invent a teaching approach for a particular topic or subtopic. The approach library is optional. It must not become one mandatory style per subject, a fixed chapter template, or a quota for stories, images, SVGs, examples, or teaching methods.

The appropriate method is selected from the learner's question and goal, prior knowledge, evidence available, conceptual structure, likely misconceptions, and what would make the explanation clearer. One chapter may need several approaches. A topic such as Globalisation in India might use:

- a source-grounded historical narrative for selected historical development;
- a process or flow explanation for an economic mechanism;
- dated evidence and comparisons for current effects across sectors or groups;
- a worked calculation or chart interpretation where numbers matter;
- a synthesis that connects the subtopics without forcing one simplistic causal story.

Images, maps, SVGs, charts, analogies, cases, and prose are selected only when they explain a real learner question. A raster-image-plus-SVG composition is one possible form, not a universal rule. Every visual needs accurate meaning, appropriate provenance and rights, and an accessible equivalent.

## 2. Teaching references and candidate pool

Owner-nominated references to inspect include:

- History Connect / Siddharth Singh.
- Khabargaon / Alif Laila.
- Bookstawa.
- Drishti IAS / Siddharth Arora.
- Sudarshan Gurjar.
- Piyush Varshney, including the book the Owner has. Confirm its exact title and edition from the Owner before making book-specific claims.
- Aman Vashisht.

Research may look beyond PSC or UPSC educators. Candidate programmes and creators mentioned for possible investigation include Khan Academy, 3Blue1Brown, StatQuest, Gapminder / Hans Rosling, Veritasium, CrashCourse, Mrunal Patel, Think School, PMF IAS, National Geographic Education, BBC Learning English, and other relevant educators discovered during research. These are candidates, not rankings, endorsements, or proof of accuracy. Their current popularity and specific teaching methods have not been independently established by this record.

For every examined video, report its exact title and URL, publication date and duration when available, the actual review method and coverage, and timestamps or transcript scope where possible. Distinguish directly observed teaching moves from interpretations and new proposals. Never claim a complete video review after examining only a segment or transcript excerpt. Popularity indicators require an observation date and verifiable basis. Do not reproduce copyrighted scripts or imitate a creator's distinctive voice.

## 3. Cross-topic teaching approach library

The research deliverable should include 10 to 20 optional approach cards. Each card should state:

1. Teaching purpose, central learner question, and intended understanding.
2. Signs that the approach fits and signs that it does not.
3. Needed prerequisites, evidence, source material, and likely misconceptions.
4. A practical sequence for explaining the concept.
5. Suitable prose, visual, case, map, analogy, data, or worked-example options and why they help.
6. A short application to one or more topics, including a Globalisation in India subtopic where useful.
7. A comprehension or transfer check.
8. Risks, evidence limits, and fact-checking needs.
9. Ways to combine, adapt, or replace the approach with a newly designed one.

Possible categories to investigate include question-led narrative, chronology, document investigation, map and spatial reasoning, mechanism walkthrough, cause-and-effect analysis, comparison, case study, data story, worked calculation, reasoning proof, analogy with limits, misconception diagnosis, competing interpretations, hypothetical simulation, concept mapping, and micro-to-macro explanation. This list is open, not a required checklist.

The final authoring guidance should let AI decide at topic or subtopic level and record a brief rationale. It must say explicitly that an AI may create a new method when no existing approach fits. A reviewer checks that the method improves understanding without distorting or dropping important evidence. AI self-review and popularity are not proof of learner understanding.

## 4. Work ownership and sequence

The Owner's corrected responsibility split is:

- **Chief:** accountable for end-to-end completion and integration of the webapp and its outstanding requirements, and for ensuring the existing Kilo work is coordinated, completed, tested, and reported honestly.
- **Kilo:** retains the existing technical implementation assignment for the webapp. Do not create a duplicate Kilo assignment from this record.
- **Researcher2:** handles the remaining subject-side teaching-method research, planning, and authorized bounded subject work for Modern History, Economics, and Polity.

The webapp is a supporting authoring and review tool. It is not a prerequisite for book work. Webapp integration and subject source/scope/review work can proceed in parallel. The static learner book must remain readable and printable without requiring the Studio.

The existing `work/design/book-production-049/BOOK-PRODUCTION-PLAN-R2-049.md` and current project gates remain controlling. Do not create a competing master plan. Do not promote full books or chapters past their applicable source, scope, design, independent-review, accessibility, print, and Owner-authorization gates merely because a prototype or webapp route exists.

## 5. Evidence checked for current readiness

### Webapp

`work/researcher-2/end-to-end/EXECUTION-REPORT.md` documents a five-subject lesson prototype and browser/build test evidence. `work/researcher-2/end-to-end/binding/OWNER-APPLY.patch` is explicitly an unapplied patch tested against a disposable app copy, not canonical integration. The report records that the backend at port 8095 was not running in that isolated execution and that independent source review, learner transfer, screen-reader testing, full subject print review, and formal Owner acceptance were not run. Chief owns end-to-end completion; Kilo retains its existing technical work.

### Modern History

`work/researcher-2/knowledge-base/full-book-factory/MODERN-HISTORY-28-ROADMAP.md` is a proposed roadmap, not proof of a complete or approved book. A bounded 1857 Central India lesson exists under `work/researcher-2/end-to-end/topics/history/`; its report says independent primary-source corroboration is pending. `work/researcher-2/reviews/R2-073-STAGE-COMPLETION-AND-UI-CONTRACT-REVIEW.md` records producer drafts and zero independent acceptance through Step 3 at the inspected revision. Continue eligible source and scope work; do not call the full book accepted.

### Economics

A bounded inflation lesson exists under `work/researcher-2/end-to-end/topics/economy/`. `work/researcher-2/knowledge-base/prepared/pilot-v2/economy-topic-manifest.json` records partial page scope and independent review pending. The prototype deliberately excludes current policy rates, current corridor status, live CPI/WPI weights, and current statutory reserve instructions. Current claims require dated authoritative evidence.

### Polity

A bounded Preamble lesson exists under `work/researcher-2/end-to-end/topics/polity/`. `work/researcher-2/knowledge-base/prepared/pilot-v2/polity-topic-manifest.json` records partial source scope and independent review pending. The lesson's own source ledger identifies mirror and transcript limitations. Important constitutional and legal claims require authoritative text and qualified independent review before acceptance.

These bounded examples can inform method selection and review. They do not establish whole-book completeness, independent acceptance, or actual learner success.

## 6. Copy-ready Gemini research prompt

Gemini is not invoked by this record. The Arena conversation did not have a Gemini connector. The following is a prompt for the Owner to provide to Gemini through an authorized route.

```text
TASK: Research YouTube teaching approaches and create an optional cross-domain
inspiration library for an AI that authors accurate, engaging learning books.

PURPOSE
Study how educators teach, identify transferable methods, and show how an
AI could choose or invent a suitable approach for each topic or subtopic.
Do not write our final books. Do not make one method mandatory for a subject.
One subject or chapter may need several different approaches.

OWNER-PROVIDED REFERENCES
Inspect specific accessible lessons from:
- History Connect / Siddharth Singh
- Khabargaon / Alif Laila
- Bookstawa
- Drishti IAS / Siddharth Arora
- Sudarshan Gurjar
- Piyush Varshney, including the book whose exact title and edition the Owner
  will provide
- Aman Vashisht

Search beyond PSC and UPSC coaching as well. Find relevant YouTube educators
and programmes in history, documentary storytelling, economics, policy,
geography and mapping, science, mathematics, logic and reasoning, statistics,
language and grammar, and data communication. Include additional creators
only when a specific accessible lesson demonstrates a teaching move worth
studying.

RESEARCH INTEGRITY
1. Analyze named videos or lessons, not channel names alone. Record the exact
   title, URL, channel, publication date and duration when available.
2. Record what was actually inspected: full video, specific timestamps,
   transcript, or a partial excerpt. State gaps. Never claim full review after
   partial access.
3. Separate observed technique, your interpretation, and a proposed new
   method. If popularity is claimed, provide a dated, verifiable basis or say
   popularity was not verified. Do not invent metrics or rankings.
4. Treat creators as teaching references, not factual authorities for the
   book. Verify book claims separately from suitable primary or scholarly
   sources. Provide links and locators for factual claims where possible.
5. Do not copy scripts, distinctive phrasing, scenes, or a creator's voice.
   For history, do not invent dialogue, motives, sensory details, or events as
   fact. Label hypothetical teaching cases clearly.
6. If the video or book is inaccessible, state exactly what could not be
   checked and what evidence would be needed.

DELIVERABLE A: VIDEO AND CREATOR CATALOGUE
For each selected lesson, report its teaching move, the learner difficulty it
may address, a possible book adaptation, what must not be copied or assumed,
and factual, rights, or access limitations. Distinguish actual observation
from a candidate suggestion. Do not rank one teacher per subject.

DELIVERABLE B: 10 TO 20 OPTIONAL APPROACH CARDS
Create 10 to 20 genuinely different, reusable methods. For each provide:
- method name, learner question, and intended understanding;
- when it fits and when it is a poor fit;
- prerequisites, evidence needs, and likely misconception;
- a practical explanation sequence;
- useful prose, examples, visual or data representations and why they help;
- a short illustrative application;
- a comprehension or transfer check;
- risks, source requirements, and limits;
- ways to combine, adapt, or invent a better method.
Consider, but do not limit yourself to, question-led narrative, chronology,
source investigation, maps and spatial reasoning, mechanism explanation,
causal analysis, analogy with limits, comparison, case study, worked logic
or calculation, data story, misconception diagnosis, competing
interpretations, hypothetical simulation, and concept mapping.

DELIVERABLE C: SHOW TOPIC-LEVEL VARIATION
Use Globalisation in India to show how teaching can vary inside one topic:
- historical development and context;
- an economic mechanism;
- current impacts across groups or sectors;
- a quantitative or chart question;
- a synthesis connecting history and current mechanisms.
For each, recommend an approach and explain why it fits. Identify required
sources. Do not invent current data; cite dated, authoritative evidence or
mark it as a research need.
Also briefly show possible approach choices for a Modern History episode,
a Polity argument or institutional change, an Economics concept, a Geography
map question, a reasoning problem, and an English grammar concept.

DELIVERABLE D: AUTHORING-AI SELECTOR
Write an instruction for an authoring AI that tells it to inspect the learner
goal, evidence, prior knowledge, conceptual structure, and likely confusion;
choose, combine, adapt, or invent an approach; explain why it fits; and retain
claim traceability and important qualifications. It must state that the
library is optional, not a quota or fixed template. If none fits, create a
better approach or teach plainly.

DELIVERABLE E: LIMITS AND REVIEW
List unreviewed videos, incomplete transcripts, missing source checks, rights
questions, and popularity claims not verified. Suggest independent checks for
factual accuracy, explanation coherence, visual meaning, and learner
understanding. Do not claim a lesson is effective merely because it is
popular or engaging.

OUTPUT
Return a concise synthesis, a linked reference catalogue, the 10 to 20
approach cards, the Globalisation worked example, the authoring-AI selector,
and the open research limitations. Use the teaching approaches as
inspiration. Never force every topic into the same style.
```

## 7. Communication status

The Owner requested mail to `chief`, `deepai-avd`, and `kilo`. This session did not send those messages. A follow-up read-only inspection found Kilo's Step 1 coverage-mapping specification and recipient-addressed Markdown notes to Researcher2, Chief1, Chief2, and antigravity-avd in fetched ref `origin/arena/deepai-master-factory` at `3c20d12f3dd13ebb7c4b2aa71dd0f2afab2aef52`. The commit metadata is dated 2026-12-08, later than the controlling system date, so its chronology is anomalous. Branch presence does not prove recipient acknowledgment or Owner acceptance. See `KILO-COVERAGE-MAPPING-AND-STEP1-ARCHITECTURE-REVIEW.md` for the read-only review and findings.

The read-only remote checker is not a sender, and local `tools/coordination/coordination.py status` reported `initialized: false`. The active branch is behind its published ref and contains substantial existing uncommitted and untracked work. No force-push, branch switch, merge, or other-branch write was attempted. Do not describe a local draft as delivered mail; resume delivery only through an authorized, current transport and branch workflow.
