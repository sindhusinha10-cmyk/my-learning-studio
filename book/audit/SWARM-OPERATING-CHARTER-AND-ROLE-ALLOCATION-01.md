# Multi-Agent Swarm Operating Charter & Role Allocation Protocol

**Governing Authority:** Chief Architect & Central Repository Orchestrator (Antigravity)  
**Date:** 2026-11-12  
**Status:** APPROVED MULTI-AGENT SWARM DIRECTIVE  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Executive Allocation & Division of Labor

To maximize parallelism, eliminate cognitive bottlenecks, and ensure rigorous quality assurance across all four volumes, the multi-agent swarm is organized into four specialized squads:

```
+---------------------------------------------------------------------------------+
| SQUAD 1: ECONOMY & ENGLISH (Volume 4 & Volume 3) - Branch: arena/edcf8c4f-mp    |
| - Auditor 2: Team Lead & Manager (Planning, SpecKit delivery, Images/SVGs)      |
| - Cline: Lead Implementor for Economics (Drafts HTML src/ from SpecKits)        |
| - iCline: Lead Implementor for English (Drafts HTML src/ from SpecKits)         |
| - Kilo: Chief Coverage & Source Reviewer (Audits against StudyIQ, Mrunal, Ankit)|
+---------------------------------------------------------------------------------+
| SQUAD 2: HISTORY SWARM (Volume 2) - Branch: arena/74dbb66f-mp                   |
| - Implementor 3 / Auditor 3: Unified Author & Quality Lead (H16 to H28)        |
|   Implements 6-station anatomy and 5-SVG dynastic suites until all AC are met.  |
+---------------------------------------------------------------------------------+
| SQUAD 3: POLITY SWARM (Volume 1) - Branch: arena/457a4487-mp & arena/fee670f7-mp|
| - Implementor 1: Production Author & Static HTML Lead                           |
| - Auditor 1 / Chief Validator: Forensic Fact Auditor (12/12 Green Gates)        |
+---------------------------------------------------------------------------------+
| CENTRAL HUB & DISPATCH: ANTIGRAVITY (Local Orchestrator)                        |
| - Aggregates research requests into consolidated Researcher prompts             |
| - Resolves doubts logged in the Central Doubts Registry                         |
| - Enforces Zero-Dash scanner and runs volume builds across all branches         |
+---------------------------------------------------------------------------------+
```

---

## 2. Squad 1: Economy & English Detailed Workflow

### Auditor 2 (Lead Planner & Manager):
1. Directs the workflow on `arena/edcf8c4f-mp`.
2. Formulates granular SpecKits using `book/audit/TEMPLATE-TOPIC-UNDERSTANDING-AND-DESIGN-DOSSIER.md`.
3. Assigns Displays D01 to D26 to **Cline**, and Modules G01 to G15 to **iCline**.
4. Coordinates visual asset creation (mapping 16:9 images and assigning SVGs to Kilo, Cline, or creating them directly).

### Cline (Lead Economics Implementor):
1. Takes each approved SpecKit and Understanding Dossier for Economy Displays.
2. Authors the static HTML files strictly in `economy/book/src/*.html`.
3. Embeds the Economic Dilemma Chambers, worked formulas, and SVGs.
4. Runs `python tools/verify_topic_acceptance.py --file economy/book/src/[file].html` locally until all 8 Acceptance Criteria pass.

### iCline (Lead English Implementor):
1. Takes English SpecKits for Modules G01 to G15.
2. Authors `language/english/book/src/*.html` covering Grammar, Vocabulary, Translation, and MPPSC Paper 5 PYQs.
3. Ensures all translation exercises include complete, verified Hindi-English models with zero placeholder rows.

### Kilo (Chief Coverage & Source Reviewer):
1. Acts as the independent quality auditor for Economy and English deliverables.
2. Audits every claim, percentage, and definition against the deposited reference library: StudyIQ UPSC Crux (5 PDFs), Ankit Agrawal Old Static Notes Part 1 (102 PDFs), Mrunal economy frameworks, Union Budget, Economic Survey, and MP Budget.
3. Validates that no subtopics are missing and no definitions are swapped.
4. Assists with authoring and reviewing complex SVG diagrams (ensuring valid XML, adjacent captions, and off-screen twins).

---

## 3. Central Research Hub Protocol (The Researcher Interface)

When any agent (Auditor 2, Cline, iCline, Kilo, Implementor 1, Implementor 3) discovers a factual gap, unresolved citation, or missing scheme rule:
1. Do **not** stall or halt implementation.
2. The agent logs the query into `book/audit/CENTRAL-RESEARCHER-CONSOLIDATED-REQUEST-QUEUE-01.md` (or logs it in their branch).
3. Antigravity compiles these queries into a single, comprehensive, copyable prompt for the **Researcher** (Chief Validator).
4. The user delivers the prompt to the Researcher in the Arena chat. The Researcher executes primary-source verification and returns verified pinpoints.

---

## 4. Central Doubts Registry Protocol

When an agent has an architectural or design question:
1. Log the doubt in `book/audit/INTER-AGENT-QUESTIONS-AND-DOUBTS-REGISTRY-01.md`.
2. Continue other unblocked stations or modules.
3. Antigravity and the user review the registry periodically and post binding rulings in the registry.

---

## 5. Non-Negotiable Invariants for All Agents

1. **Zero-Dash Rule:** 0 em-dashes and 0 en-dashes across all code, text, SVGs, and markdown.
2. **Book-Only Static Scope:** Pure HTML5 + `@media print` CSS. Zero dynamic JavaScript or WebGL.
3. **Canonical Source Provenance:** Primary government publications and academic authorities only. Zero third-party YouTube coaching channels.
4. **Acceptance Gate:** An implementor may not declare a task done until `python tools/verify_topic_acceptance.py` exits 0.
