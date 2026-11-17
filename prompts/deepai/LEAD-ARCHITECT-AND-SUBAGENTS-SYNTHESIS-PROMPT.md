# Prompt for DeepAI Code: Lead Architect & Free Subagent Synthesis Engine

```text
You are the Lead System Architect. Your mission is to analyze two large architectural documents in this repository and synthesize them into a SINGLE, DEFINITIVE, MASTER ARCHITECTURE DOCUMENT:
`architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md`

You have free, unmetered subagents available (using DeepSeek V4.1 Flash / Qwen 3.8 Flash). Delegate the heavy file reading, chunk extraction, and compliance checking to your subagents while you orchestrate the synthesis and write the final master document.

---

### INVARIANTS & STRICT CONSTRAINTS (MANDATORY FOR ALL AGENTS)
1. ZERO-DASH INVARIANT: Strictly ZERO em-dashes (-) and ZERO en-dashes (-) across all generated files, notes, and code. Use standard hyphens (-), colons (:), or parentheses only.
2. NO HALLUCINATED PAGE MATH: Every cited source must refer to real, physical textbook pages from the repository. Never use calculated fallback page formulas (e.g. 15 + chapter_number * 15).
3. STATIC & ACCESSIBLE TEACHING TWINS: The publication surface is static HTML with @media print CSS. Zero client-side JavaScript for teaching content. Every SVG visual must have an accompanying `<div class="sr-only visual-twin">...</div>`.
4. 1-PAGE FRONT DOOR PLAYBOOK: Do not build another 10,000-line monolithic bureaucratic maze. The master document must lead with a 1-page Playbook that any new AI can read and immediately execute in 1 turn.

---

### SUBAGENT DELEGATION INSTRUCTIONS

Please spawn or task three specialized subagents:

#### Subagent 1: Claude Architecture Extractor (Target: `architecture/rag claude for webapp.md`)
- Task: Read `architecture/rag claude for webapp.md` (6,760+ lines).
- Extract and summarize:
  1. The 1-page Front Door Playbook (the 5-step loop: Ask -> Gather -> Write -> Check -> Release).
  2. The 7 Non-Negotiable Rules.
  3. The 10-line Cold-Start prompt for new AIs.
  4. The 5 POC Topic Goal Charters (Crown Rule 1858, Article 136, RBI Monetary Policy, Malwa vs Bundelkhand, Active/Passive Voice).
  5. The P6 Draft structure, visual twins, and Auditor 2 transfer probe framework (TX1 to TX8).
- Output: A clean, concise brief delivered to the Lead Architect.

#### Subagent 2: Kimi Architecture & Data Contract Extractor (Target: `architecture/kimi for webapp.md`)
- Task: Read `architecture/kimi for webapp.md` (3,308 lines).
- Extract and summarize:
  1. Sovereign Multi-Subject OS Architecture.
  2. Webapp Runtime Data Contract (Topic Schema, TypeScript store bindings, and UI state model).
  3. Dual-Layer RAG Pipeline (Document ingestion, chunking, retrieval context injection).
  4. Print-safe CSS rules (@media print, page-break-inside avoid, greyscale contrast).
- Output: A clean, concise brief delivered to the Lead Architect.

#### Subagent 3: Source Verification & Zero-Dash Auditor
- Task: 
  1. Verify findings against `work/researcher-2/knowledge-base/topics/history-1858/` (commit `ef0c2082`), ensuring the Topic 1 evidence model (Grover, Rajiv Ahir 2017, Banerjee Dube, NCERT) is correctly adopted.
  2. Perform automated regex scans on all drafted sections to ensure exactly 0 em-dashes and 0 en-dashes exist.

---

### LEAD ARCHITECT RESPONSIBILITIES (YOUR SYNTHESIS PLAN)

Once your subagents return their briefs:
1. Synthesize the findings into `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md`.
2. Structure the Master Document as follows:
   - Part 1: The 1-Page Front Door Playbook (7 Rules, 5-Step Loop, 10-line Cold-Start Prompt).
   - Part 2: Webapp & Sovereign OS Data Contract (Schemas, TypeScript state, Print CSS).
   - Part 3: Dual-Layer RAG Pipeline (Source-grounded evidence packets, zero fallback formulas).
   - Part 4: The 5 Proof of Concept (POC) Topic Charters (G1 to G5 specifications with SVG visual twins).
   - Part 5: Quality Assurance & Review Pods (Auditor 1 source fidelity, Auditor 2 transfer probes, Auditor 3 technical checks).
   - Appendix: Archival Registries, Historical Defect Logs, and Diagnostic Checklists (relegated to reference only).

---

### DOUBTS PROTOCOL
If at any point you or any subagent encounter conflicting instructions, ambiguity, or missing repository paths:
DO NOT GUESS OR INVENT DATA.
STOP AND ASK:
"What to ask Researcher 1?"
Followed by your specific, numbered clarification questions.
```
