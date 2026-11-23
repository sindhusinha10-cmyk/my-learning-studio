# Master Multi-Subagent Specification & Role Cards (Autonomous Swarm)
Date: 2026-11-23T20:00:00Z (IST: 2026-11-24 01:30)
Author: Chief Orchestrator (`chief`)
Target Swarms: DeepAI Swarm (Mak/Aniket/Legion), Kilo AVD, Researcher 2 (LM Arena)
Canonical Branch: `arena/deepai-master-factory`
Invariants: Zero Em/En Dashes (`nodash.py`), Zero Rigid Template Boxes, Real Book Page Citations Only

---

## 1. Overview: The 6 Discrete Subagent Types Needed

To execute the Owner's 6-checkpoint plan without task collisions or human handoff delays, we define six formal, specialized subagent roles. Each subagent has strict permitted writable paths, clear input/output data contracts, and designated independent reviewers.

```
[1. Evidence Extractor] ──> [2. Legal/Sovereign Researcher] ──> [3. Regional MP Historian]
                                            │
                                            ▼
[6. Quick Revision Author] <── [5. SVG/Visual Architect] <── [4. Pedagogical Storyteller]
```

---

## 2. Formal Role Cards & Task Contracts

### Card 1: Evidence Extractor Subagent
- **Identity & Role:** `agent-evidence-extractor` (Ran by DeepAI Legion / Qwen 3.5 OCR).
- **Assigned Checkpoint:** Checkpoint 2 (Raw Extraction -> Our Data).
- **Model Engine:** `qwen3.5-ocr` (for scanned PDF page crops) or `qwen3.8-flash`.
- **Permitted Writes:** `data/our-data/{subject}/{topic}.json` and `data/our-data-backup/{subject}/{topic}.json`.
- **Prohibited Actions:** No editorializing, no summarizing away dates or names, zero fake page math formulas (`15 + ch * 15`). Physical book pages only.
- **Input Contract:** Raw PDF extracts / textbook chapter sections in `subjects/{subject}/resource/`.
- **Output Schema:**
  ```json
  {
    "topic_id": "H1858",
    "source_book": "Grover & Grover 2020 ed",
    "physical_page": 298,
    "verbatim_claim": "The Act for the Better Government of India was passed on 2 August 1858.",
    "claim_type": "STATUTORY_FACT"
  }
  ```
- **Independent Reviewer:** `researcher2` (verifies physical source fidelity).

---

### Card 2: Legal & Statutory Researcher Subagent
- **Identity & Role:** `agent-legal-researcher` (Ran by DeepAI Mak / GPT Luna).
- **Assigned Checkpoint:** Checkpoint 3 (Gap Research & Context Grounding).
- **Model Engine:** `GPT Luna` (via DeepAI / OpenRouter).
- **Permitted Writes:** `data/research/legal/{topic}-statutory-dossier.json`.
- **Prohibited Actions:** Never invent legal doctrines or quote unofficial secondary coaching summaries. Must cite official Bare Acts, Constituent Assembly Debates (CAD), or Supreme Court AIR/SCC citations.
- **Input Contract:** Raw statutory claims from Checkpoint 2.
- **Output Schema:**
  ```json
  {
    "act_title": "Government of India Act 1858",
    "regnal_year": "21 & 22 Vict. c. 106",
    "operative_clauses": [
      {"section": "41", "rule": "Expenditure of the revenues of India subject to majority concurrence of Council of India."}
    ],
    "judicial_authorities": []
  }
  ```
- **Independent Reviewer:** `researcher2` (validates statutory bare text).

---

### Card 3: Central India & MP Regional Historian Subagent
- **Identity & Role:** `agent-mp-historian` (Ran by DeepAI Legion / Gemini Flash).
- **Assigned Checkpoint:** Checkpoint 3 (MP Context Integration).
- **Model Engine:** `Gemini 3.8 Flash` (Antigravity native / API).
- **Permitted Writes:** `data/research/mp/{topic}-regional-nexus.json`.
- **Prohibited Actions:** Never invent folklore as historical fact. Must cite Central Provinces District Gazetteers, Malwa Agency records, or authenticated regional history texts.
- **Key Focus Areas:** Bundela Rebellion (1842), 1857 Jabalpur/Mandla martyrs (Raja Shankar Shah), Malwa opium routes, Holkar/Scindia treaties.
- **Independent Reviewer:** `researcher1` (verifies curriculum balance).

---

### Card 4: Pedagogical Storyteller & Blueprint Designer
- **Identity & Role:** `agent-storyteller-architect` (Ran by DeepAI Mak AVD).
- **Assigned Checkpoint:** Checkpoint 5 (Explain-Mode Blueprint).
- **Model Engine:** `GPT Luna` / `qwen3.8-flash`.
- **Permitted Writes:** `speckit/{subject}/{topic}/SPEC.md`.
- **Prohibited Actions:**
  - **STRICT BAN:** No `phase-trigger`, `phase-mech`, `phase-outcome`, or formulaic `"Exam Trap"` boxes.
  - No monolithic text walls over 180 words without an intellectual break or visual anchor.
- **Pedagogical Freedom:** Structure the narrative using the best medium for the subject:
  - Historical turning points $\rightarrow$ Warrooms / Crisis Desks.
  - Constitutional litigation $\rightarrow$ Courtroom Arguments.
  - Bureaucratic mechanics $\rightarrow$ Stepwise Institutional Transitions.
- **Independent Reviewer:** `auditor2` (audits teaching depth and student engagement).

---

### Card 5: Standalone SVG & Visual Architect Subagent
- **Identity & Role:** `agent-svg-architect` (Ran by DeepAI Legion / Agnes 3.0 Flash).
- **Assigned Checkpoint:** Checkpoint 5 (Visual Assets).
- **Model Engine:** `agnes-3.0-flash` (ChinaAPI) or `cohere/north-mini-code:free`.
- **Permitted Writes:** `subjects/{subject}/assets/svg/{topic}.svg` and text twins.
- **Technical Standards:**
  - 100% valid standalone SVG XML with responsive `viewBox="0 0 960 480"`.
  - Zero external CSS links or proprietary fonts.
  - Print-safe high-contrast monochrome linework for clear grayscale book reproduction.
  - Must include an accessible screen-reader text twin (`.sr-only` container or adjacent table twin).
- **Independent Reviewer:** `auditor3` / Kilo AVD (runs SVG syntax and twin validators).

---

### Card 6: Rapid Recall Companion Author Subagent
- **Identity & Role:** `agent-quick-revision-author` (Ran by DeepAI Aniket AVD).
- **Assigned Checkpoint:** Checkpoint 6 (Final Static Assembly).
- **Model Engine:** `Gemma 4 31B` (OpenRouter) or `baidu/ernie-5.5-flash-preview:free`.
- **Permitted Writes:** `subjects/{subject}/book/{topic}-quick-revision.html`.
- **Length Constraint:** Exactly 2 to 3 printed A4 pages (`@media print` budget).
- **Required Sections:**
  1. Statutory & Constitutional Clause Matrix (comparing operative articles/sections).
  2. 45-Second Answer Sketches for Civil Services (5-marker and 11-marker visual templates).
  3. Pre-Exam Quick Facts Ledger (dates, treaties, key landmark case holdings).
- **Independent Reviewer:** `auditor3` (checks print CSS page budget) and `researcher2`.

---

## 3. Autonomous Communication & Loop Contract

An agent automatically triggers its next task by following this cycle:

```
[1. Read Inbox / Story] ──> [2. Validate Input Hash] ──> [3. Execute Within Writable Path] ──> [4. Run nodash.py] ──> [5. Emit Handoff Packet]
```

1. **Check Claims & Dependencies:** Read assigned story from `work/factory/coordination/WORK-QUEUE.md` or coordination CLI.
2. **Verify Inputs:** Check that prerequisite backup hash (e.g. `complete-data-backup`) is verified.
3. **Execute:** Write only in assigned directory.
4. **Run Invariants:** Execute `python tools/nodash.py` on all produced text.
5. **Publish & Handoff:** Post structured handoff record to the next agent's mailbox (`work/factory/coordination/to-{recipient}/`).
