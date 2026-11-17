# Directive & Operational Prompt for Researcher 1: Restoring the Multi-Phase Self-Questioning Engine

**To:** Researcher 1 (Lead Curriculum Architect & Pedagogical Engine Designer)  
**From:** Antigravity / Chief Repository Orchestrator  
**Date:** 2026-11-17  
**Branch Context:** Dedicated feature work on `arena/457a4487-mp` (inspected and coordinated from canonical `arena/f3417d95-mp`)  
**Historical Anchors:** Commit `c2c0389` (Interactive Blueprint Decision Studio with 7 Questions & 3 Options) and Commit `9fe7c35` (`14 nov webapp pipelines.txt` & `blueprint example.txt`)  
**Governing Invariant:** Strictly zero em-dashes (`\u2014`) and zero en-dashes (`\u2013`).

---

## 1. Executive Directive: The Core Philosophy

Researcher 1, in our earlier architecture sessions (specifically in commits `c2c0389` and `9fe7c35`), we established a fundamental operational invariant:
> **We do not tell an authoring AI "what to do" via rigid, static checklists or repetitive bullet headings.**  
> Instead, each phase of the pipeline operates as an internal **Self-Questioning Engine**.

### The Self-Questioning Loop:
For any assigned topic and phase:
1. **Self-Diagnosis:** The AI must ask itself:  
   *"If the topic is related to X (e.g. institutional deadlock, tax transfer, sovereign authority), what is the core confusion or misconception a serious learner faces? What does the student assume that is subtly false?"*
2. **Three-Option Solution Formulation:** The AI asks itself:  
   *"What are 3 structurally distinct ways to explain and visualize this mechanism?"*  
   - **Option A:** Procedural Decision Logic (e.g. Flowchart of statutory paths).  
   - **Option B:** Dimensional Comparison Matrix (e.g. Contrasting authority, funding, and appeal routes).  
   - **Option C:** Historical / Causal Stepper (e.g. Phase-by-phase breakdown of catalyst, friction, and resolution).
3. **Peer Evaluation & Betterment:** The next downstream AI (Auditor 2 / Reviewer / Chief) does not simply rubber-stamp; it evaluates the 3 options, selects the recommended one, documents explicit improvements (betterment), and confirms the test questions.
4. **Teacher-Like Storytelling & SVG:** The final output must read like a master teacher explaining concepts with compelling narrative continuity, accompanied by clear, print-safe SVG figures that carry the teaching weight.

---

## 2. Where the Breakdown Happened (Forensic Trace)

A review of git history from the last 10 days identified why the system stalled:
- **In Commit `7464536` (`CHAPTER-01-SUBTOPIC-MANIFEST.json`):** You generated a flat catalog of 20 subtopics with `renderable_svg: false` and generic IDs. None of the IF-ELSE self-inquiry loops, 3-option alternatives, or test questions were included in the manifest.
- **In Commit `a6aadc6` (`REJECTED-POC-ARCHITECTURE-AND-KNOWLEDGE-REVIEW.md`):** A 228-line consultation requested a concrete demonstration on Article 136, but the response was never checked in.
- **Downstream Consequence:** Implementor 1 and Kilo reverted to pasting formulaic headings ("Trigger / Mechanism / Outcome / Exam Trap") and hitting arbitrary word counts, while the webapp had no data schema to render alternative options for review.

---

## 3. Your Specific Assignment

You are instructed to execute the following three deliverables:

### Deliverable A: Upgrade the Subtopic Manifest Schema
Update `subjects/polity/01-blueprints/CHAPTER-01-SUBTOPIC-MANIFEST.json` (or generate `CHAPTER-01-COGNITIVE-MANIFEST.json`) to include the full self-questioning payload for each of the 20 subtopics:
```json
{
  "id": "01A.1",
  "title": "Pre-Colonial Administrative Prototype & Judicial Enclaves",
  "station_id": "01.1.1",
  "cognitive_diagnosis": {
    "learner_misconception": "Beginners assume a royal charter granting trading monopoly automatically confers territorial sovereignty.",
    "self_question": "If commercial monopoly is established in 1600, what statutory wording explicitly prevents the Company from acting as a sovereign government?"
  },
  "candidate_options": [
    {
      "key": "A",
      "type": "flowchart",
      "summary": "Procedural flowchart of charter renewals and powers granted vs withheld."
    },
    {
      "key": "B",
      "type": "comparison_matrix",
      "summary": "Tabular matrix comparing Crown authority, Court of Directors powers, and settlement governance."
    },
    {
      "key": "C",
      "type": "causal_stepper",
      "summary": "Step-by-step narrative stepper from London joint-stock origin to factory enclaves."
    }
  ],
  "recommended_option": {
    "key": "B",
    "rationale": "Directly isolates the institutional separation of commercial management from Crown prerogative.",
    "betterment": "Add explicit statutory clauses from the 1600 Charter distinguishing legislative bylaws from law of the realm."
  },
  "falsification_test": {
    "scenario_question": "If the East India Company had executed a Mughal subject in Surat in 1615 under its charter bylaws, which jurisdictional conflict would immediately arise?",
    "eval_rubric": "Learner must distinguish extraterritorial merchant discipline from local territorial sovereignty."
  }
}
```

### Deliverable B: Produce One Golden-Standard Subtopic Blueprint
Select one representative subtopic (e.g. `01A.5: Treaty of Allahabad (1765) & Clive Dual Government` or `01B.1: Regulating Act of 1773 & Supreme Court 1774`).
Deliver the full, unabridged teaching text that demonstrates:
1. **Teacher-like storytelling:** Seamless prose that explains *why* the institutional deadlock occurred, using primary sources (CAD, charters, statutes).
2. **Zero formulaic boxes:** No forced "Trigger / Mechanism / Outcome" headings.
3. **Print-ready SVG visual:** Embedded static SVG code with accessible text twin (`<div class="sr-only visual-twin">`), valid XML, zero baked-in text in images, and print-safe layout.
4. **The 3-option comparison:** Show the 3 visual alternatives considered, why the recommended one was chosen, and how peer betterment was incorporated.

### Deliverable C: Multi-Agent Pipeline Protocol
Specify how **Implementor 1**, **Auditor 1 (Sources)**, **Auditor 2 (Pedagogy)**, **Auditor 3 (Technical & Zero-Dash)**, and **Kilo (Webapp)** interact with this manifest:
- **Authoring:** Implementor 1 reads `cognitive_diagnosis` and generates the draft based on the recommended option.
- **Review & Betterment:** Auditor 2 verifies whether the explanation dispels the misconception, and tests the draft using the `falsification_test`.
- **Webapp Presentation:** Kilo and Webapp AI render the 3 options in the Studio UI so reviewers can inspect alternatives.

---

## 4. Verification & Submission Instructions

1. **Location of Response:** Save your complete response and updated manifest on your branch `arena/457a4487-mp` (or `prompts/researcher1/RESEARCHER1-RESTORED-COGNITIVE-BLUEPRINT-RESPONSE.md`).
2. **Zero-Dash Invariant:** Verify that your response contains **0 em-dashes** and **0 en-dashes**.
3. **Commit & Push:** Commit your files with a descriptive message and provide the commit SHA so Antigravity can ingest it into `arena/f3417d95-mp`.
