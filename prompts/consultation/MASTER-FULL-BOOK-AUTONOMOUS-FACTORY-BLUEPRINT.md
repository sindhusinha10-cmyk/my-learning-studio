# Master Comprehensive Architecture & Execution Plan: Full-Book Factory Operating System

**Document ID**: `prompts/consultation/MASTER-FULL-BOOK-AUTONOMOUS-FACTORY-BLUEPRINT.md`  
**Working Branch**: `arena/f3417d95-mp` (Baseline commit: `bcf3a8a`)  
**Target Execution Engine**: DeepAI Code / Cline Multi-Agent Swarm with Local Repository Runtime (`F:\Code by Akshat\mppsc`)  
**Core Participants**: Editorial Lead, Researcher 1 (Curriculum & Taxonomy Director), Researcher 2 (Source Ingestion & Evidence Engine), Implementor 1 (HTML/SVG Author), Auditor 1 (Source Fidelity Auditor), Auditor 2 (Cognitive Transfer Auditor), Auditor 3 (Syntax & Zero-Dash Auditor), Kilo (Full-Stack Integrator), Webapp AI (Next.js UI & Print Engineer)  
**Scope Invariant**: Strictly ZERO em-dashes and ZERO en-dashes. Canonical academic citations only. Real PDF physical page citations only (zero calculated fallback math).

---

## 1. Executive Mission & Foundational Decisions

We are moving definitively beyond disconnected research snippets, isolated test topics, and bureaucratic checklist loops. Our goal is to run an automated, end-to-end production factory to complete **ONE FULL FLAGSHIP TEXTBOOK** (Target Volume: **Indian Polity** or **Modern History**) from Chapter 01 to the final chapter.

Every single chapter will pass through the complete 16-phase factory pipeline, resulting in:
1. A publication-grade static HTML textbook with `@media print` CSS and offline PDF proof readiness.
2. Responsive, accessible inline SVG diagrams with dedicated text twins (`<div class="sr-only visual-twin">`).
3. Tested exam pedagogy including Trigger, Mechanism, Outcome, 5 Exam Traps, 3-marker, 5-marker, and 11-marker model answer frameworks, and 8 changed-fact cognitive transfer questions (TX1 to TX8).
4. Direct integration into the Next.js webapp (`webapp/src/lib/subjectPocData.ts`) with zero runtime errors.

---

## 2. Exhaustive Roster of Available Free Models & Context Window Protocols

All models in DeepAI Code and Cline operate under an active context ceiling of approximately **320k to 326k tokens**. To prevent token exhaustion, session memory degradation, and rule violations, whole books must never be fed into prompts.

### Model Specialization Matrix:
| Role in Factory | Assigned Model | Key Strengths & Responsibilities |
|---|---|---|
| **Master Orchestrator / Swarm Director** | **DeepSeek V4.1 Flash 1017** (0 Theos, 320k) | High-order reasoning, enforces gates, supervises subagents, prevents circular halts |
| **Document Reader & Evidence Extractor** | **Qwen 3.8 Flash** (0 Theos, 320k) & **Gemini 3 Flash Preview** (Free via Cline, 1M context) | Rapid text ingestion, extracts claims from 15k-token chapter PDF extracts |
| **Authoring & HTML Compiler (Implementor 1)** | **DeepSeek V4.1 Flash** & **Nemotron 3 Ultra** (Free via Cline) | Writes clean semantic HTML, structures pedagogical phases, embeds SVGs |
| **Visual Diagram & SVG Architect** | **Nemotron 3.5 Super VL** (Free via Cline) | Validates SVG viewBox, responsive layout, dual-panel steppers, and greyscale contrast |
| **Source Fidelity Auditor (Auditor 1)** | **GLM 5.3 Flash** (0 Theos, 320k) | Verifies extracted quotes and page locators against physical reference PDFs |
| **Cognitive Transfer Auditor (Auditor 2)** | **DeepSeek V4.1 Flash** | Formulates and validates L2 changed-fact transfer probes (TX1-TX8) and falsification tests |
| **Code Syntax & Zero-Dash Auditor (Auditor 3)** | **Gemma 4 31B** (Free via Cline) | Runs `python tools/nodash.py`, checks SVG XML well-formedness, verifies accessibility |
| **Webapp & Next.js Integrator (Kilo / Webapp AI)** | **North Mini Code** & **DeepSeek V4.1 Flash** | Updates TypeScript data stores, tests `npm run build`, verifies `@media print` styling |

### 4-Tier 320k Context Window Safeguards:
- **Tier 1 (Zero Context)**: Python (`fitz` / `PyMuPDF`) extracts only 10 to 20 body pages per chapter from local disk (~15k tokens).
- **Tier 2 (Evidence Extraction)**: Researcher 2 processes the 15k-token extract to produce the 5-file Topic Knowledge Pack (~25k tokens).
- **Tier 3 (Authoring)**: Implementor 1 ingests the 25k pack and outputs the production HTML chapter (~35k tokens).
- **Tier 4 (Audit & Test)**: Auditors test the chapter in an isolated turn (~15k tokens).
- **Result**: Every subagent turn uses under 40k tokens, leaving 280k+ tokens of headroom.

---

## 3. The End-to-End 16-Phase Production Operating System

Researcher 1 and Researcher 2 must plan, schedule, and execute all 16 phases sequentially per chapter:

### Stage A: Evidence Extraction & Source Grounding (Phases 1-4)
- **Phase 1: Curriculum & Chapter Boundary Chartering (Researcher 1)**
  - Establish exact syllabus alignment (MPPSC Mains Paper II / Paper I).
  - Define measurable learner outcomes, core concepts, and excluded out-of-scope topics.
- **Phase 2: Targeted PDF Text Slicing (Local Python / Researcher 2)**
  - Ingest reference books from `polity/resource/` (Laxmikanth 8th ed, D.D. Basu, J.N. Pandey, Constitution of India) or `history/resource/modern/` (Grover, Rajiv Ahir, Banerjee Dube, NCERT).
  - Extract physical PDF pages, verify SHA-256 hashes, and reject calculated fallback page numbers.
- **Phase 3: Topic Knowledge Pack Assembly (Researcher 2)**
  - Output standard 5-file pack under `work/researcher-2/knowledge-base/topics/<chapter-slug>/`:
    1. `01-evidence-register.md` (Verbatim quotes, citations, qualifiers).
    2. `02-fact-sheet.md` (Trigger, Mechanism, Outcome, institutional nuances).
    3. `03-visual-spec.md` (Blueprint for SVG diagrams with text twins).
    4. `04-audit-probes.md` (8 changed-fact transfer questions TX1-TX8).
    5. `05-dispatch-manifest.json` (Machine-readable hand-off for downstream agents).
- **Phase 4: Independent Source Fidelity Audit (Auditor 1)**
  - Cross-check every citation against opened PDF pages. Verify edition years (e.g. Spectrum 2017 vs 2019 title page).
  - Output formal sign-off (`PASS`, `CHANGES_REQUESTED`, or `BLOCKED`).

### Stage B: Pedagogical Architecture & Drafting (Phases 5-8)
- **Phase 5: Subtopic Blueprinting & Narrative Flow (Researcher 1)**
  - Divide chapter into modular ~550-word subtopics.
  - Structure each subtopic with: Trigger, Statutory Mechanism, Constitutional Outcome, and 5 Exam Traps.
- **Phase 6: Visual Twin & SVG Specification (Researcher 1 & Nemotron 3.5)**
  - Specify visual requirements: Flowchart, dual-panel comparison, or institutional hierarchy.
  - Mandate `<div class="sr-only visual-twin">` containing complete equivalent teaching text.
- **Phase 7: Full HTML Module Authoring (Implementor 1)**
  - Compile production-grade static HTML under `polity/book/` (or `history/book/`).
  - Strict publication standard: Zero client-side JavaScript for teaching content; semantic HTML5 markup.
- **Phase 8: SVG Markup & Greyscale Print Audit (Auditor 3)**
  - Verify SVG XML tags, responsive viewBox, and readability in greyscale print.

### Stage C: Rigorous Forensic Quality Assurance (Phases 9-12)
- **Phase 9: Zero-Dash Invariant Audit (Auditor 3 & Gemma 4 31B)**
  - Automated scan using `python tools/nodash.py`. Enforce strictly 0 em-dashes and 0 en-dashes.
- **Phase 10: Cognitive Transfer & Falsification Testing (Auditor 2)**
  - Administer 8 changed-fact scenarios (TX1 to TX8) where variables change to expose shallow memorization.
  - Administer 8 true/false falsification probes (F1 to F8).
- **Phase 11: Exam Answer-Writing Scaffolding (Researcher 1)**
  - Construct MPPSC Mains question bank:
    - 3-Marker definitions (exact 15-word institutional answers).
    - 5-Marker analytical answers (50 words with cause-effect breakdown).
    - 11-Marker comprehensive essays (200 words with introduction, statutory provisions, landmark judgments, critical appraisal, and conclusion).
    - 45-second ballpoint sketches for exam hall answer sheets.
- **Phase 12: High-Yield Quick Recap Synthesis (Researcher 1 & Implementor 1)**
  - Build comprehensive end-of-chapter memory tables, chronological steppers, and article/case rosters.

### Stage D: Webapp & Print Release Verification (Phases 13-16)
- **Phase 13: Webapp State & Router Integration (Webapp AI / Kilo)**
  - Bind chapter data, metadata, and visual twins into `webapp/src/lib/subjectPocData.ts`.
  - Validate TypeScript compilation (`npm run build` exits 0).
- **Phase 14: Print CSS & Offline PDF Proof (Webapp AI)**
  - Verify `@media print` rules, page breaks, margins, and print-twin visibility.
- **Phase 15: Cross-Chapter Continuity Audit (Researcher 2)**
  - Check chronological links, statutory consistency, and vocabulary across chapters.
- **Phase 16: Definitive Release Gate (Editorial Lead)**
  - Verify all audit sign-offs, log the chapter in the master ledger, and approve publication release.

---

## 4. Deep Architectural Questions & Design Directives

Researcher 1 and Researcher 2 must formulate their detailed architectural responses:

### Questions for Researcher 1 (Curriculum & Pedagogical Director):
1. **Flagship Book Decision**:
   - Compare **Indian Polity** (39 chapters, comprehensive constitutional coverage) vs. **Modern History** (28 chapters, Topic 1 Crown Rule 1858 already completed at `ef0c2082`). Which volume should the automated factory process first, and what is the exact batching schedule (e.g. 5 chapters per batch)?
2. **Pedagogical Standardization**:
   - Provide the exact, standardized JSON/Markdown template for the 5 Exam Traps and the 3-marker, 5-marker, and 11-marker answer rubrics to be stamped across every chapter.
3. **Visual Twin Standards**:
   - What are the precise pedagogical rules dictating when a concept requires an SVG flowchart vs. a dual-panel stepper vs. an institutional hierarchy tree?

### Questions for Researcher 2 (Source Ingestion & Evidence Engine):
1. **Local Extraction Protocols**:
   - Define the exact Python script parameters to extract 15k-token slices from `polity/resource/` or `history/resource/modern/` without human intervention.
2. **Asynchronous Audit Pipeline**:
   - How will Auditor 1 (Fidelity), Auditor 2 (Cognitive Transfer), and Auditor 3 (Syntax/Dashes) run concurrently on Chapter N while Implementor 1 drafts Chapter N+1?
3. **Defect Remediation Protocol**:
   - When an Auditor flags `CHANGES_REQUESTED` (as Auditor 1 did on Spectrum 2017 vs 2019 title pages), how does the system apply atomic line patches without rewriting the entire chapter?

---

## 5. Non-Halting Mandate

Researcher 1 and Researcher 2 must remain in active planning mode until every chapter roadmap, model assignment, and verification rubric is fully specified and committed.
