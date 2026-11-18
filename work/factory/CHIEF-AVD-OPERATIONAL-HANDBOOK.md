# Antigravity Chief AVD Operational Master Handbook & Complete Factory Knowledge Base
Date: 2026-11-18 (IST)
Author: Chief Orchestrator (Antigravity)
Audience: Antigravity Chief AVD, DeepAI AVD, Implementor 1, Auditors 1/2/3, Researcher 1/2, Sub-Architects
Canonical Branch: `arena/deepai-master-factory`
Remote Repository: `https://github.com/sindhusinha10-cmyk/mp.git`

---

## 1. What We Are Building: The Grand Vision & Deliverable

We are building the definitive, publication-grade, multi-subject civil services preparation book and interactive static web engine for MPPSC and UPSC, starting with two flagship subjects:
1. **Modern Indian & Madhya Pradesh History** (Paper 1, General Studies).
2. **Indian Constitution, Governance & Polity** (Paper 2, General Studies).
Followed by **Geography, Indian Economy, General Science & Environment, and Hindi/English Language Modules**.

### Core Deliverables Per Chapter:
1. **Static Publication Surface:**
   - HTML5 pages formatted with print CSS (`@media print`) and zero DOM-altering runtime JavaScript.
   - Clean A4 multi-page printable proof for offline physical reading and PDF generation.
2. **Accessible Visual First Architecture:**
   - Standalone responsive SVG diagrams (radial trees, flowcharts, institutional steppers, decision trees).
   - Zero text inside images or raster graphics; every SVG has an accessible text twin (`.sr-only` or visible structured table) for screen readers.
   - Vintage political cartoon engraving style historical scene plates with period-accurate garments, flags, and institutional backgrounds.
3. **Dedicated End-of-Chapter Quick Revision Companion:**
   - Every completed chapter concludes with a 2 to 3-page high-density rapid recall section:
     - Statutory anchor and constitutional clause matrix.
     - Landmark Supreme Court cases and judicial doctrines table.
     - 45-second hand-drawn style answer sketches for 5-marker and 11-marker questions.
     - Exam trap matrix distinguishing UPSC versus MPPSC specific regional nuances.

---

## 2. Multi-Agent Factory Architecture: The 5-Step Pipeline

Every chapter moves through an automated 5-step assembly line to prevent hallucination, scope drift, and circular revisions:

```
[Step 1: Python Extraction] ──> [Step 2: Claude Research] ──> [Step 3: Arena Blueprint] ──> [Step 4: Implementor Assembly] ──> [Step 5: Forensic Audit]
 (Scans PDFs & Bare Texts)       (Fills Gaps & MP Nuance)     (Structures Parts & SVGs)     (Builds HTML, SVGs, Claims)     (Audits & Scores 100/100)
```

### Specific Agent Roles & Divisions of Labor:

| Agent / Role | Primary Operating Territory | Concrete Responsibility |
|---|---|---|
| **Chief Orchestrator (Antigravity)** | `F:\Code by Akshat\mppsc` | Central Git hub across all branches, conflict resolution, gatekeeper, master pipeline enforcement. |
| **Chief AVD (Strategic Co-Lead)** | Active Terminal / Agent Node | Operational co-pilot directing DeepAI AVD, dispatching prompts, tracking tasks, enforcing invariants. |
| **Researcher 1 (Claude Chat)** | `origin/arena/457a4487-mp` | Textbook dossier gap extraction, MP subaltern tribal revolts, state-specific nuances, CAD debate links. |
| **Researcher 2 (Deep Research)** | `F:\Code by Akshat\mppsc researcher2` | Statutory verification, bare act analysis, missing-fact audits, non-biased Indian source grounding. |
| **Main Architect (DeepAI Lead)** | `F:\Code by Akshat\mppsc deepai` | SpecKit design, Question-Driven Engine, module breakdown (~550 words per pedagogical part). |
| **Implementor 1 (Assembly Engine)** | `work/topics/` & `polity/book/` | Authors production HTML, standalone SVG code, YAML claim maps, responsive print layouts. |
| **Auditor 1 (Source Lane)** | Independent verification | Forensically audits claims against primary PDFs and physical book page citations; zero fake page math. |
| **Auditor 2 (Teaching Lane)** | Independent review | Audits pedagogy, cognitive steppers, absence of monolithic walls, answer-writing suitability. |
| **Auditor 3 (Technical Lane)** | Automated tooling | Validates zero dashes (`nodash.py`), valid doctype, zero script tags, print CSS, SVG twins. |

---

## 3. What We Have Built So Far (Exact Inventory)

### A. The 1858 Crown Rule Module (Review Loop Closed at r4)
- **Content HTML:** `work/topics/history-1858/content/draft-r4.html` (937 lines, valid HTML, 0 JS, SVG + text twin).
- **Claim Ledger:** `work/topics/history-1858/content/draft-r4-claims.yaml` (18 granular claims verified against Grover & Laxmikanth).
- **Frozen Hashes (Preserved via .gitattributes -text):**
  - `draft-r4.html`: `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` (53,257 bytes).
  - `draft-r4-claims.yaml`: `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` (25,399 bytes).
- **Honest State:** `TEACHING_AND_TECHNICAL_CLOSED at r4`. (Awaiting primary bare text of Section 41 and screen-reader audit before final release).

### B. Master Architecture & Specifications:
- `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md` (1,411 lines master spec: 7 non-negotiable rules, dual-layer RAG, data contracts).
- `work/researcher-2/knowledge-base/deepai-prompt-design/FINAL-DEEPAI-MASTER-PROMPT.md` (609 lines: Section 17 Full-book production, Section 18 Recursive specialist squad, Section 19 Missing-fact research & Indian source bias guardrails, Section 20 Execution security, Section 21 Source-coverage accounting & Quick Revision).
- `work/factory/coordination/` (Mailbox system, `WORK-QUEUE.md`, `CLAIMS.log`, `STATUS-lead.md`, `lane_dispatch.py`).
- `work/topics/history-1858/decisions/` (`DR-1858-001`, `DR-1858-002` recording architectural choices).
- `work/topics/history-1858/speckit/` (Full topic SpecKit specification).

### C. Primary Evidence Dossiers:
- `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` (Bare text of Art 136(1) and 136(2) Armed Forces exclusion, Laxmikanth 8th ed pages 421-422, 433, landmark cases *Kunhayammed*, *Pritam Singh*).

---

## 4. What We Are Building Right Now (Current Active Slices)

### Slice 1: Safe Commit of DeepAI Sub-Architect Deliverables
- In workspace `F:\Code by Akshat\mppsc deepai`, stage and commit all completed sub-architect deliverables (`work/factory/subarchitect-coverage/` QA runs, `work/factory/subarchitect-visual/` visual proposals, reconciled blueprints).

### Slice 2: Sprint 2 on Polity Topic: Article 136 Special Leave Petitions (SLP)
- Grounded on `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md`.
- **Implementor Goal:** Build SpecKit under `speckit/polity/article-136-slp/` and author production HTML.
- **Visual Scaffold:** Two-Gate SVG decision tree:
  - Gate 1: Discretionary Leave Stage (Article 136(1) threshold: substantial question of law, grave injustice).
  - Gate 2: Substantive Appellate Hearing Stage (Doctrine of Merger as settled in *Kunhayammed v. State of Kerala*).
- **Statutory Trap:** Explicit breakdown of Article 136(2) Armed Forces court-martial exclusion without historical conjecture.
- **Companion Section:** 2 to 3-page Quick Revision summary (statutory anchor, landmark test points, 5-marker and 11-marker answer sketches).

### Slice 3: Researcher 2 Primary Source Queue (Tasks R2-01 to R2-12)
- Priority tasks recorded in `work/factory/coordination/RESEARCHER-2-WORK-BRIEF-2026-11-18.md`:
  - `R2-01`: 1858 Act Section 41 bare text and Council powers.
  - `R2-02`: Rights matrix across textbook scans.
  - `R2-03`: Official Article 136 source locator.
  - `R2-04` & `R2-05`: History H16/H17 source packs.
  - `R2-06` to `R2-12`: Reconciling chapter count conflicts (29 vs 39 vs 42) and CAD quotations.

---

## 5. Pedagogical Architecture: The Question-Driven Engine

We strictly prohibit rigid template boxes (e.g. forced "5 Exam Traps", fixed word counts, or formulaic "Trigger/Mechanism/Outcome" boxes). Instead, every topic is driven by the **Pure Question-Driven Engine**:

```
[Learner Questions] ──> [Evidence Discovery] ──> [Observable Goals] ──> [Phase Questions] ──> [Natural Teaching] ──> [Peer Challenge] ──> [Auditor Testing] ──> [Betterment]
```

### The 4 Teaching Beats:
1. **Trigger:** The crisis, constitutional dilemma, or historical catalyst that necessitated legal machinery.
2. **Mechanism:** The institutional statutory rule, seat allocation formula, or judicial test.
3. **Outcome:** The formal constitutional resolution, state structure, or legal precedent.
4. **Exam Trap:** Subtle nuances tested by MPPSC and UPSC (e.g. difference between Court of Directors vs Board of Control, or SLP dismissal in limine vs dismissal after leave granted).

---

## 6. Verified Free Multi-Model Roster (Zero Paid API Spillover)

All nodes must strictly route tasks through these tested and verified zero-cost endpoints:

### A. ChinaAPI (Verified 100% Active)
- **Base URL:** `https://api.chinaapi.ai/v1`
- **Key Location:** Stored in `F:\Code by Akshat\pat\chinaapi ai.txt`
- **Assigned Models:**
  - `agnes-3.0-flash` -> Primary for Implementor 1 (HTML, CSS, SVG code generation).
  - `qwen3.8-flash` -> Primary for Researcher & Main Architect (deep reasoning and syllabus synthesis).
  - `qwen3.5-ocr` -> Dedicated OCR engine for PDF scan extractions.
  - `step-3.5-flash` -> Secondary fallback runner.

### B. OpenRouter Free Tier (Verified 100% Active)
- **Base URL:** `https://openrouter.ai/api/v1/chat/completions`
- **Key Location:** Stored in `F:\Code by Akshat\pat\openrouter saradha.txt`
- **Assigned Free Models (`:free`):**
  - `baidu/ernie-5.5-flash-preview:free` (1.02M context, 200+ tok/s) -> Rapid drafting & context synthesis.
  - `cohere/north-mini-code:free` (256K context) -> Specialized code, SVG & HTML validation.
  - `nvidia/nemotron-3-ultra-550b-a55b:free` (550B MoE) -> Auditor 2 & 3 peer reviews.
  - `google/gemma-4-31b-it:free` (262K context) -> General reasoning and prompt generation.
  - `recraft/recraft-v4.1-flash-v2:free` -> Concept image generation (free through Nov 28).

### C. Cloudflare Workers AI (Verified 100% Active)
- **Account ID:** `81de89cbb4f1d8a371a22b266797c5ff`
- **Key Location:** Stored in `F:\Code by Akshat\pat\cloudfare api.txt`
- **OpenAI-Compatible Route:** `https://api.cloudflare.com/client/v4/accounts/81de89cbb4f1d8a371a22b266797c5ff/ai/v1/chat/completions`
- **Direct REST Route:** `https://api.cloudflare.com/client/v4/accounts/81de89cbb4f1d8a371a22b266797c5ff/ai/run/{model}`
- **Assigned Models:**
  - `@cf/meta/llama-3.3-70b-instruct-fp8-fast` -> Fast 70B drafting and classifier.
  - `@cf/qwen/qwen2.5-coder-32b-instruct` -> Code syntax and SVG layout verification.
  - `@cf/meta/llama-3.2-3b-instruct` -> Instant linter and dash checker.
  - `@cf/baai/bge-m3` -> Top-ranked embeddings for textbook vector search.

> [!CAUTION]
> **Strict Provider Boundaries:**
> 1. **Zero NVIDIA NIM Calls:** Keep NIM completely offline to preserve quotas.
> 2. **Gemini Image 0/0 Quota:** Strict NO-RETRY condition. Do not attempt Gemini image generation.

---

## 7. Non-Negotiable Engineering Rules & Invariants

1. **Zero-Dash Invariant:** Strictly 0 em-dashes (`\u2014`) and 0 en-dashes (`\u2013`) in all copy, markdown, code, and HTML. Run `python tools/nodash.py`.
2. **Zero Fake Math:** Real book physical page numbers only. Never generate calculated page numbers (`15 + ch * 15`).
3. **Strict Source & Attribution Invariant:** No references to informal YouTube or coaching handles. Derivations strictly from official bare acts, CAD debates, and standard canonical texts (Laxmikanth, D.D. Basu, Granville Austin, Grover).
4. **Accessible Visuals:** Standalone responsive SVGs with accessible screen-reader text twins (`.sr-only` or visible structured table).
5. **Quick Revision Companion:** Every completed chapter must have a 2 to 3-page high-density summary.

---

## 8. Master Command Directives for Chief AVD & Antigravity AVD

When launching or guiding nodes, use these explicit execution directives:

### To Guide DeepAI AVD:
1. Ensure working tree in `F:\Code by Akshat\mppsc deepai` is cleanly staged and committed.
2. Advance to **Polity: Article 136 SLP** using `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md`.
3. Generate the Two-Gate SVG diagram and draft the lesson using `agnes-3.0-flash` and `qwen3.8-flash`.
4. Ensure the end-of-chapter 2 to 3-page Quick Revision companion is authored.

### To Guide Implementor 1:
1. Create static HTML topic pages under `work/topics/{topic_name}/content/`.
2. Map every factual sentence to a claim ID in `draft-claims.yaml`.
3. Run `python tools/validate_static_topic.py work/topics/{topic_name}/content/{draft}.html`.

### To Guide Auditor Lanes (Auditor 1, 2, 3):
1. **Auditor 1:** Audit claim IDs against physical source PDFs in `polity/resource/` and `history/resource/`. Verify real page numbers.
2. **Auditor 2:** Audit pedagogy for natural inquiry, stepper clarity, and absence of wall paragraphs.
3. **Auditor 3:** Run `python tools/nodash.py` and inspect DOM for zero script tags and responsive print CSS.
