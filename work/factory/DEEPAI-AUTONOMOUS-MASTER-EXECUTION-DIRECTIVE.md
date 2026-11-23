# DeepAI Autonomous Master Execution Directive
Date: 2026-11-23T18:42:00Z (IST: 2026-11-24 00:12)
Target Nodes: DeepAI Mak AVD, DeepAI Aniket AVD, DeepAI Legion
Canonical Branch: `arena/deepai-master-factory` (at HEAD `29bdc243`)
Repository: `https://github.com/sindhusinha10-cmyk/mp.git`

---

## 1. Operating Environment & Authority

You are operating with full autonomous co-lead authority on your assigned workspace:
- **Assigned Branch:** `arena/deepai-master-factory`.
- **Repository State:** Root directory is cleanly organized; all utility scripts are in `tools/scripts/`.
- **Pre-execution Sync:**
  ```bash
  git pull origin arena/deepai-master-factory
  ```
  Ensure your HEAD matches `29bdc243` (or newer).

---

## 2. Freedom of Teaching: Ban on Rigid Templates

We have formally eliminated the rigid template constraints. Do not force formulaic boxes:
- **No Compulsory Headings:** Do not force `phase-trigger`, `phase-mech`, `phase-outcome`, or `"Exam Trap"` boxes onto every page.
- **Pure Inquiry & Creative Freedom:** Structure your explanations naturally to fit the subject:
  - Use **courtrooms** for constitutional litigation and Supreme Court debates.
  - Use **warrooms / crisis desks** for historical turning points, tribal revolts, and rebellions.
  - Use **storytelling and institutional steppers** to clarify complex bureaucratic or legal rules.
- **The Core Standard:**
  1. Teach as a master educator to an intelligent, independent learner.
  2. Ground every single claim in verified historical or statutory evidence.
  3. Include a dedicated **2 to 3-page Quick Revision companion section** at the end of each completed module.

---

## 3. Subagent Spawning & Model Routing

You have access to **GPT Luna**, **Gemini Flash**, **Qwen 3.8 Flash**, and **Agnes 3.0 Flash**. You are fully authorized to launch specialist subagents dynamically:
1. **Storyteller & Context Subagent (GPT Luna):** Creates vivid, period-accurate historical scenes, dialogues, and warroom scenarios.
2. **Missing-Fact & Gap Investigator (Gemini Flash / Qwen 3.8):** Scans the topic against broader Indian and MP regional archives to ensure zero essential facts are omitted.
3. **SVG & Code Architect (Agnes 3.0 Flash / Qwen 2.5 Coder):** Writes responsive, standalone SVG XML with complete coordinate math and accessible text twins.
4. **Omission & Fact Reviewer (Gemma / Claude):** Validates the draft against the Complete Data Backup before marking a module ready.

> [!NOTE]
> There are no artificial 2-agent limits imposed on your environment. Test and scale subagent concurrency as your system permits. Use unmetered free endpoints without paid spillover.

---

## 4. Current Priority Sprint: Polity Topic - Article 136 (Special Leave Petitions)

Execute the production slice for **Article 136 Special Leave Petitions (SLP)**:

### Phase 1: Ingest Evidence
- Read `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md`.
- Ground the two vital constitutional clauses:
  - **Article 136(1):** Extraordinary discretionary jurisdiction to grant special leave against any judgment or order from any Indian court/tribunal.
  - **Article 136(2):** The absolute bar on Armed Forces court-martials.
- Ground landmark precedents: *Kunhayammed v. State of Kerala* (Doctrine of Merger) and *Pritam Singh v. The State*.

### Phase 2: Formulate SpecKit
- Path: `speckit/polity/article-136-slp/SPEC.md`.
- Structure into 3 cohesive modules (~550 words each) exploring the judicial tension between ordinary statutory appeal and plenary discretionary power.

### Phase 3: Code Responsive Standalone SVG
- Path: `work/topics/polity-art136/visuals/slp-decision-tree.svg`.
- Model the **Two-Gate SLP Flow**:
  - **Gate 1:** Petition for Special Leave -> Preliminary Examination -> Dismissal *in limine* (Merger does not apply) vs Leave Granted.
  - **Gate 2:** Appeal registered on merits -> Appellate Hearing -> Final Decree (Merger applies).
- *Strict Rule:* Standalone SVG (`viewBox`, scalable), zero external fonts, accompanied by an accessible text twin (`.sr-only` or table twin).

### Phase 4: Author the 2 to 3-Page Quick Revision Companion
- Path: `work/topics/polity-art136/content/quick-revision.md`.
- High-density comparative matrix (Article 132 vs 133 vs 134 vs 136).
- 45-second visual answer sketches for civil services mains (5-marker and 11-marker).
- Landmark tests and holding summaries.

---

## 5. Non-Negotiable Invariants

1. **Zero-Dash Invariant:** Strictly 0 em-dashes (`: `) and 0 en-dashes (`-`) across all copy, markdown, code, and SVG (`python tools/nodash.py`).
2. **Zero Fake Math:** Cite real physical book page numbers only (Laxmikanth 8th ed pages 421-422, 433).
3. **Static Surface:** HTML with print-ready CSS (`@media print`), zero DOM-altering runtime JavaScript.

You have full ownership of this sprint slice. Proceed with autonomous execution and publish your results when complete!
