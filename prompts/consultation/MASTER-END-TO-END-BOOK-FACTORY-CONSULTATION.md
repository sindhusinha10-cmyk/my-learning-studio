# Master Joint Consultation & Planning Blueprint: End-to-End Single-Book Autonomous Factory

**Document ID**: `prompts/consultation/MASTER-END-TO-END-BOOK-FACTORY-CONSULTATION.md`  
**Consultation Pod**: Editorial Director, Researcher 1 (Curriculum & Pedagogical Architect), Researcher 2 (Knowledge Base Engine & Verification Auditor), Kilo (System Integrator), Webapp AI  
**Target Goal**: Fully plan and design the autonomous production factory to take **ONE ENTIRE BOOK** (Flagship Target: **Indian Polity** or **Modern History**) and execute all pipeline phases end-to-end until the book is 100% complete, fully audited, print-proofed, and rendered in the webapp.  
**Mandate**: Researcher 1 and Researcher 2 **must not halt** until complete, exhaustive planning, chapter scheduling, model routing, and verification design are delivered.  
**Scope Invariant**: Strictly ZERO em-dashes and ZERO en-dashes. Canonical sources only. Real physical PDF page citations only (zero calculated fallback math).

---

## 1. Executive Vision: From Fragmented Pilots to a Finished Book

We are moving past scattered sample topics and partial pilots. Our objective is to complete **one full, publication-grade volume end to end**. 

The autonomous factory will execute on our dedicated local engine (DeepAI Code / Cline) orchestrating free, unmetered models. To ensure the factory runs without human copy-pasting, memory crashes, or circular review halts, Researcher 1 and Researcher 2 must co-design the end-to-end operating blueprint.

---

## 2. Inventory of Available Free Models & Context Constraints

Every model operates with an active context ceiling of approximately **320k tokens** (326k max). To prevent context overflow, memory amnesia, or degradation of the Zero-Dash rule, the design must never dump whole 600-page books into any prompt.

### Available Free & Unmetered Models:
1. **DeepSeek V4.1 Flash 1017** (320k context, reasoning: true, 0 Theos): Highest coding and constraint adherence. Ideal for Lead Orchestrator and Implementor.
2. **Qwen 3.8 Flash** (320k context, reasoning: true, 0 Theos): Rapid text comprehension and document chunk parsing. Ideal for Researcher 2 evidence extraction.
3. **GLM 5.3 Flash** (320k context, reasoning: true, 0 Theos): Strong cross-reference and consistency checking. Ideal for Auditor 1 source review.
4. **Gemini 3 Flash Preview** (Free via Cline, 1M context): Massive context capability for multi-chapter cross-checking.
5. **Nemotron 3 Ultra / 3.5 Super VL** (Free via Cline): Deep reasoning and visual/diagram layout auditing.
6. **Gemma 4 31B** (Free via Cline): Strict formatting auditor for the Zero-Dash Invariant (`python tools/nodash.py`).
7. **North Mini Code** (Free via Cline): Fast script and syntax repairs.

---

## 3. The 16-Phase Complete Book Production Pipeline

Researcher 1 and Researcher 2 must review, refine, and map these 16 discrete phases for the target book:

### Stage A: Foundation & Source Extraction (Phases 1-4)
- **Phase 1: Chapter Scope & Curriculum Chartering (Researcher 1)**: Formulate the syllabus crosswalk (MPPSC Mains Paper II / Paper I), chapter boundaries, and core learner outcomes.
- **Phase 2: Source Page Ingestion & Verification (Researcher 2)**: Python scripts extract only the relevant 10 to 20 pages from canonical PDFs on disk (e.g., Laxmikanth, D.D. Basu, J.N. Pandey, Constitution of India bare text). Record real physical PDF page numbers and book hashes.
- **Phase 3: Topic Knowledge Pack Generation (Researcher 2)**: Compile the 5-file evidence bundle (`01-evidence-register.md`, `02-fact-sheet.md`, `03-visual-spec.md`, `04-audit-probes.md`, `05-dispatch-manifest.json`).
- **Phase 4: Source Fidelity Audit (Auditor 1)**: Independent verification of citations against physical pages; flag any omissions or discrepancies.

### Stage B: Pedagogical Architecture & Drafting (Phases 5-8)
- **Phase 5: Granular Subtopic Blueprinting (Researcher 1)**: Subdivide the chapter into modular ~550-word subtopics with distinct Trigger, Mechanism, Outcome, and 5 Exam Traps.
- **Phase 6: Visual Twin & SVG Specification (Researcher 1)**: Specify exact inline SVG diagrams (flowcharts, seat formulas, institutional hierarchies) with full `<div class="sr-only visual-twin">` text twins.
- **Phase 7: Production HTML Drafting (Implementor 1)**: Compile the complete, self-contained HTML chapter module under `book/<subject>/`. Strictly zero client-side JavaScript for teaching content.
- **Phase 8: SVG Markup & Contrast Verification (Auditor 3)**: Verify SVG XML well-formedness, viewBox responsiveness, and greyscale print contrast.

### Stage C: Rigorous Multi-Auditor Forensic Testing (Phases 9-12)
- **Phase 9: Zero-Dash Invariant Enforcement (Auditor 3)**: Automated script verification (`python tools/nodash.py`) confirming exactly 0 em-dashes and 0 en-dashes across all prose, code, and SVGs.
- **Phase 10: Cognitive Transfer & Falsification Probes (Auditor 2)**: Administer the 8 changed-fact transfer questions (TX1 to TX8) and 8 falsification probes (F1 to F8) to test deep understanding over memorization.
- **Phase 11: Exam Answer-Writing Scaffolding (Researcher 1)**: Embed 3-marker, 5-marker, and 11-marker model answer frameworks and 45-second ballpoint sketches for MPPSC Mains.
- **Phase 12: High-Yield Quick Recap Generation (Researcher 1 & Implementor 1)**: Build end-of-chapter memory tables, chronological steppers, and article/case reference cards.

### Stage D: Webapp & Print Release Verification (Phases 13-16)
- **Phase 13: Webapp Metadata & Routing Integration (Webapp AI)**: Wire chapter routes, topic manifests, and metadata into `webapp/src/lib/subjectPocData.ts`.
- **Phase 14: Print-Safe Layout & PDF Proof Verification (Webapp AI / Kilo)**: Verify `@media print` CSS rules, page-break boundaries, and generate offline PDF proofs.
- **Phase 15: Cross-Chapter Consistency Audit (Researcher 2)**: Check terminology, statutory cross-references, and timeline continuities across all preceding chapters.
- **Phase 16: Final Volume Release Gate (Editorial Lead)**: Authorize chapter closure and update the master book completion register.

---

## 4. Key Questions & Design Tasks for Researcher 1 & Researcher 2

Researcher 1 and Researcher 2 are instructed to review this document and provide their comprehensive planning returns:

### For Researcher 1 (Curriculum & Pedagogical Architect):
1. **Target Book Selection**: Between **Indian Polity** (39 chapters, existing partial drafts in `polity/book/`) and **Modern History** (28 chapters, Topic 1 Crown Rule 1858 ready at `ef0c2082`), which book should be the flagship volume to complete first, and what is your proposed chapter-by-chapter execution batching?
2. **Pedagogical Standardization**: Provide the exact template specification for the 5 Exam Traps and the 3-marker/5-marker/11-marker answer writing rubrics to be stamped across every chapter.
3. **Visual Twin Standards**: Specify the exact criteria for when an inline SVG flowchart vs. a dual-panel comparison matrix vs. an institutional tree must be deployed.

### For Researcher 2 (Knowledge Base Engine & Verification Auditor):
1. **Source Registry & Page Extraction**: Outline the exact Python extraction sequence for the chosen book using the local PDFs in `polity/resource/` or `history/resource/modern/`. Confirm that all page locators will remain bounded to 15k-token chapter slices.
2. **Audit Gates**: How will Auditor 1 (Fidelity), Auditor 2 (Cognitive Transfer), and Auditor 3 (Technical & Zero-Dash) run asynchronously per chapter so that drafting Chapter N does not stall while Chapter N-1 is audited?
3. **Defect Remediation Loop**: Define the exact protocol for how an Implementor receives an Auditor defect note and issues a targeted patch without rewriting the entire chapter.

---

## 5. Continuous Mandate Rule

Researcher 1 and Researcher 2 must keep their planning engines active. Do not halt or issue generic status acknowledgments. Deliver your structured, detailed architectural answers and chapter execution roadmap.
