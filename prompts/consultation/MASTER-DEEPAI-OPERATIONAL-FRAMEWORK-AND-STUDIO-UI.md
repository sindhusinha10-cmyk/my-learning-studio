# Master Operational Framework: Versioned Task Packets, Live Free-Model Matrix, Omni-Flow Image Prompting & Studio UI

**Document ID**: `prompts/consultation/MASTER-DEEPAI-OPERATIONAL-FRAMEWORK-AND-STUDIO-UI.md`  
**Branch Baseline**: `arena/deepai-master-factory` (Commit `7a00809`)  
**Addressed To**: Researcher 1 (Curriculum & Pedagogical Architect), Researcher 2 (Knowledge Base Engine & Evidence Auditor), DeepAI Master Architect  
**Scope Invariant**: Strictly ZERO em-dashes and ZERO en-dashes. Canonical sources only. Real physical PDF page citations only (zero calculated fallback math).

---

## 1. Executive Decisions: Solving the 4 Critical Operational Gaps

Based on Researcher 1's analysis, we officially establish four foundational operating protocols:

### Decision A: Master Operating Prompt + Small Versioned Task Packets
Instead of a monolithic prompt trying to process all 28 to 39 chapters at once (which degrades context and triggers hallucinations), the factory operates via:
1. **The Master Operating Prompt**: Directs DeepAI on the Scrum/GSD lifecycle, quality gates, and checkpoint persistence.
2. **Atomic Chapter Task Packets** (`speckit/<subject>/<chapter-slug>/`): Contains only the bounded 10 to 20-page extract (~15k tokens), specific learner questions, and local test harness.

### Decision B: Live Verified Free-Model Roster & Fallback Policy
We checked the actual, live models installed in DeepAI Code and Cline:
- **Primary Orchestrator**: `deepseek-v4.1-flash` (320k context, reasoning: true, 0 Theos).
- **Fallback Orchestrator**: `qwen-3.8-flash` (320k context, reasoning: true, 0 Theos).
- **Independent Pedagogy Reviewer**: `glm-5.3-flash` (0 Theos) or `gemma-4-31b` (via Cline). (Must be a different model family than the Author to ensure genuine review independence).
- **Code & Syntax Tester**: `north-mini-code` (via Cline) and `deepseek-v4.1-flash`.
- **Checkpoint Fallback Protocol**: On rate limit, pause, or context warning, the active model outputs a 20-line JSON checkpoint (`checkpoint.json`: task ID, phase, input hashes, decisions, pending next action) and halts. The next free model resumes from that exact checkpoint without re-running previous phases.

### Decision C: Omni-Flow Image Prompting Architecture (Self-Contained 20-Prompt Batches)
Since local models cannot directly render photorealistic master plates:
1. When a chapter genuinely requires a historical scene plate, DeepAI generates **self-contained, ultra-detailed visual prompts** that contain full historical context (period garments, architecture, lighting, zero in-image typography) because Omni-Flow does not have access to the repository.
2. Prompts are packaged into batches of **maximum 20 image prompts per master file** (e.g. `prompts/omni-flow/history/batch-01-prompts.md`). If a book needs 200 images, exactly 10 distinct 20-prompt batch files are compiled.
3. Fallback: Google Gemini API (free tier in `.env.keys`) is available for programmatic image prompt validation.

### Decision D: Dedicated Webapp Studio UI (Visual Audit, Dialogue Trace & Print Proofs)
DeepAI will maintain a dedicated, interactive Review Workbench within the webapp (`webapp/`):
- **Sovereign Book Navigation**: Browse subjects, chapters, blueprints, and rendered static HTML.
- **Phase Inspector**: View the discrete outputs of all 16 phases (from P0 Setup to P16 Quality Benchmarks).
- **Multi-Agent Dialogue Log**: A dedicated timeline panel showing the actual peer-review conversation between models (e.g., Author drafted -> Reviewer requested changes with specific comments -> Author patched -> Reviewer signed off).
- **Offline Print Preview**: Dedicated button toggling `@media print` layout and PDF proof validation.

---

## 2. Answers to Researcher 1's 6 Verification Questions

### Answer 1: Live Free Model Availability
- DeepAI Code: `deepseek-v4.1-flash` (0 Theos), `qwen-3.8-flash` (0 Theos), `glm-5.3-flash` (0 Theos), `mimo-2.6-flash/pro` (0 Theos). All have 320k context windows.
- Cline: `Gemini 3 Flash Preview` (1M context), `Nemotron 3 Ultra`, `Gemma 4 31B`, `North Mini Code`.

### Answer 2: Role Allocations & Model Family Independence
- Author: `deepseek-v4.1-flash`.
- Independent Pedagogical Challenger: `glm-5.3-flash` or `gemma-4-31b` (different family prevents mutual model bias).
- Forensic Auditor (Dashes & Citations): Python automated script (`python tools/nodash.py`) + `qwen-3.8-flash`.

### Answer 3: Fallback Handoff Protocol
- Trigger: Error 429 (Rate Limit), context usage exceeding 250k tokens, or process timeout.
- Mechanism: Serialize state to `speckit/<subject>/<chapter-slug>/checkpoint.json`.
- Resume: Next model loads `checkpoint.json` and executes only the uncompleted tasks.

### Answer 4: 1858 Evidence Pack Audit Status
- Files are verified present on `arena/deepai-master-factory` at commit `7a00809`.
- Status: 18 evidence units from Grover, Rajiv Ahir 2017, Banerjee Dube, and NCERT are valid secondary claims.
- Open Item: Section 41 financial veto is explicitly marked UNVERIFIED pending primary statute inspection.

### Answer 5: Question-Driven Master Loop
- The loop is: `Learner Questions -> Evidence Discovery -> Observable Goals -> Phase Questions -> Authoring -> Peer Review & Adversarial Testing -> Refinement -> Release`.
- No forced templates or artificial heading quotas.

### Answer 6: Canonical Registry Placement for 1858
- The 1858 Crown Rule material is canonically assigned to:
  `history/book/src/17b-crown-rule-1858.html`
  as an institutional companion to Module 17 (The Great Revolt of 1857), bridging the gap between Company Rule collapse and the rise of early nationalism (Module 18/19).

---

## 3. Action Directive for DeepAI Master Architect

1. Check out `arena/deepai-master-factory` at commit `7a00809`.
2. Do NOT write code yet. Complete **Sprint Planning**:
   - Generate `speckit/history/module-17b-crown-rule/` (SpecKit, learner questions, evidence bounds).
   - Generate `prompts/omni-flow/history/batch-01-prompts.md` containing the first batch of ultra-detailed image prompts (maximum 20 prompts per file) for Omni-Flow.
   - Outline the Studio UI routes in `webapp/` to visualize peer review transcripts and phase outputs.
3. Present the completed planning package for final review.
