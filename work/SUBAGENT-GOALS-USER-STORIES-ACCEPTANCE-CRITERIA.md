# Multi-Agent Swarm Charter: Goals, User Stories & Acceptance Criteria

**Document Authority:** Main Repository Architect & Central Coordinator  
**Governing Directives:** `AGENTS.md`, `book/BOOK-ONLY-REALIGNMENT-01.md`, `work/CURRICULUM-RECONCILIATION-AND-DIVISION-OF-WORK.md`  
**Zero-Dash Invariant:** Certified clean (0 em-dashes, 0 en-dashes)  
**Status:** BINDING OPERATIONAL SPECIFICATION  

---

## 1. System Overview & Swarm Roster

This charter establishes formal Goals, Agile User Stories, and Binary Acceptance Criteria for every participating agent node and specialized subagent role across the Modern Indian History production line (Chapters H16 to H24).

```
+---------------------------------------------------------------------------------------------------+
|                                      CENTRAL STRATEGIC COMMAND                                    |
|   - Antigravity: Central Orchestrator, Git Synchronization Hub & Next.js Build Master             |
|   - Researcher 2 (Claude / Arena AI): Independent Gap Researcher & External Falsification Auditor |
+-------------------------------------------------+-------------------------------------------------+
                                                  |
                         +------------------------+------------------------+
                         |                                                 |
                         v                                                 v
+-------------------------------------------------+ +-----------------------------------------------+
|             STREAM A: AVD ENVIRONMENT           | |           STREAM B: LEGION ENVIRONMENT        |
|  - DeepAI AVD: Chapter Architect (H16 to H19)   | |  - Legion Chief 1: Gatekeeper ($0 Token Spend)|
|  - Kilo AVD: Vector SVG & Print Engineer        | |  - DeepAI Legion: Chapter Architect (H20-H24) |
|  - Chief 2: Historical Scene Plate Director     | |  - Kilo Legion: Mailbox Worker & SVG Builder  |
+-------------------------------------------------+ +-----------------------------------------------+
```

---

## 2. Node Charters: Primary Agents

### Node 1: Antigravity (Local System Orchestrator & Build Master)
- **Runtime Environment:** Windows Local Python, PowerShell, Git CLI, Antigravity Agent Runtime.
- **Proper Goal:** Orchestrate end-to-end multi-agent execution, manage branch hygiene, maintain Next.js compilation at exit code 0, compile master manuscripts, and enforce repository invariants with zero human intervention.
- **User Story:**
  - *As the* Repository Lead,
  - *I want* Antigravity to autonomously ingest subagent deliverables, verify invariants, and integrate chapters into the WebApp,
  - *So that* published chapters are immediately consumable, printable, and mathematically verified against sources without broken builds or manual patching.
- **Binary Acceptance Criteria:**
  - [ ] **AC-ANTI-1 (Zero-Dash):** Automated scan reports exactly 0 em-dashes (`\u2014`) and 0 en-dashes (`\u2013`) across all committed files.
  - [ ] **AC-ANTI-2 (Build Integrity):** `cd webapp; npm run build` completes successfully with exit code 0.
  - [ ] **AC-ANTI-3 (Clean Asset Integration):** All referenced SVGs exist in `history/assets/svg/` and are mirrored to `webapp/public/assets/svg/`.
  - [ ] **AC-ANTI-4 (Git Hygiene):** Commits are atomic with clear semantic messages (`feat`, `fix`, `docs`); no orphan dangling background processes.
  - [ ] **AC-ANTI-5 (Disjoint Boundary Guard):** Prevents Stream A writers from touching Stream B chapters (H20-H24) and vice versa.

---

### Node 2: Researcher 2 (Claude / Arena AI - Independent Falsification Auditor)
- **Runtime Environment:** Arena Direct Chat (Read-only research baseline, high-reasoning Claude model).
- **Proper Goal:** Conduct rigorous, adversarial counter-audits of chapter blueprints and manuscripts; identify omitted subaltern/tribal revolts, state-specific MPPSC nuances, and chronology errors; deliver structured prompts for Legion execution without claiming non-existent child dispatchers.
- **User Story:**
  - *As an* MPPSC exam aspirant,
  - *I want* Researcher 2 to challenge every causal claim, unearth obscure Madhya Pradesh historical facts, and audit syllabus coverage,
  - *So that* the textbook contains zero historical hallucinations, covers 100% of past 15-year MPPSC questions, and withstands academic scrutiny.
- **Binary Acceptance Criteria:**
  - [ ] **AC-RES2-1 (Zero Hallucinated Dispatch):** Explicitly labels all reviewer outputs as direct analysis; never claims child agent dispatch in environments where dispatchers do not exist.
  - [ ] **AC-RES2-2 (Empirical Source Binding):** Every challenged claim references an exact canonical title, edition, and page number (e.g. Spectrum 2019 ed, p. 146).
  - [ ] **AC-RES2-3 (MP Regional Nuance):** Verifies that local regional figures (e.g. Madhukar Shah, Jawahar Singh Bundela, Bhima Nayak, Khajya Nayak, Shankar Shah, Rani Avantibai) are integrated with correct dates and locations.
  - [ ] **AC-RES2-4 (Zero-Dash Compliance):** Returns all reviews, launch packs, and prompts with 0 em-dashes and 0 en-dashes.
  - [ ] **AC-RES2-5 (Prompt Readiness):** Delivers copy-ready, bounded launch prompts for DeepAI Legion that enforce $0.00 spend on verified-free routes.

---

### Node 3: DeepAI AVD (Stream A Lead Author & Chapter Architect - H16 to H19)
- **Runtime Environment:** AVD High-Reasoning Machine (Gemini Flash High controller, DeepSeek Flash / Qwen Flash).
- **Proper Goal:** Author comprehensive, highly engaging chapter manuscripts for Modules H16, H17, H18, and H19 adhering strictly to `TEACHING-STANDARD-02` (Smart Friend voice, Causal Spine Table, Trigger-Mechanism-Outcome anatomy, BY HAND answer engines).
- **User Story:**
  - *As a* serious civil services candidate,
  - *I want* DeepAI AVD to explain complex colonial mechanisms (Ring Fence, Subsidiary Alliance, Doctrine of Lapse, Land Revenue Systems) through vivid, sensory, causal narratives,
  - *So that* I understand *why* events occurred, can visualize the institutional machinery, and can effortlessly write 5-marker and 11-marker Mains answers from memory.
- **Binary Acceptance Criteria:**
  - [ ] **AC-DAVD-1 (Station Anatomy):** Every station contains explicit Trigger, Mechanism, Outcome, and Exam Trap modules.
  - [ ] **AC-DAVD-2 (Zero Citation Bloat):** The student reading copy contains exactly 0 inline parenthetical PDF locators (e.g. `(PDF page 146)` or `Spectrum states`). All evidentiary citations are confined to `H{N}-CLAIM-EVIDENCE-TABLE.md`.
  - [ ] **AC-DAVD-3 (Causal Spine Present):** Station 1 includes the structured 6-column Causal Spine Table (Demand, Actor, Forum, Instrument, Outcome, Future Gap).
  - [ ] **AC-DAVD-4 (BY HAND Engine):** Every station concludes with:
    - One 3-Marker model answer (keyword-dense, 15-20 words).
    - One 5-Marker model answer (50-60 words with a 45-second margin sketch diagram).
    - One 11-Marker model answer (150-200 words with structured intro, body matrix, and conclusion).
  - [ ] **AC-DAVD-5 (Zero-Dash Rule):** Exactly 0 em-dashes and 0 en-dashes across all authored prose.

---

### Node 4: Kilo AVD (Stream A Vector Cartographer & Accessibility Engineer)
- **Runtime Environment:** Antigravity IDE on AVD (Free models via RunCrate, OpenRouter Free, Cloudflare, OpenCode).
- **Proper Goal:** Design and compile standalone, production-ready vector SVGs, semantic screen-reader text twin tables, and `@media print` CSS for Stream A chapters at $0.00 cost.
- **User Story:**
  - *As a* visually impaired candidate or student reading in print,
  - *I want* Kilo AVD to provide clean vector diagrams accompanied by fully descriptive semantic HTML table twins,
  - *So that* all visual information is 100% accessible via screen readers and renders sharply in monochrome print without clipping.
- **Binary Acceptance Criteria:**
  - [ ] **AC-KAVD-1 (SVG Well-Formedness):** All SVGs are valid standalone XML with `viewBox`, `xmlns`, defined dimensions, and no nested `<figcaption>` tags.
  - [ ] **AC-KAVD-2 (WCAG Contrast):** Colors achieve minimum 4.5:1 contrast against backgrounds; diagrams remain legible in black-and-white.
  - [ ] **AC-KAVD-3 (Semantic Text Twin):** Every `<figure>` wrapping an SVG is paired with an immediately following `<div class="sr-only visual-twin">` containing an HTML `<table>` of all diagram nodes and relationships.
  - [ ] **AC-KAVD-4 (Print Proofing):** Contains `@media print` rules enforcing `page-break-inside: avoid` on figures, tables, and station cards.
  - [ ] **AC-KAVD-5 (Cost Ceiling):** All inference calls execute via configured free provider routes ($0.00 spend).

---

### Node 5: Legion Chief 1 (Stream B Strategic Gatekeeper & Acceptance Authority)
- **Runtime Environment:** Legion Workstation (Reserved low-token account).
- **Proper Goal:** Provide authoritative Gate F acceptance sign-offs for Stream B chapters (H20 to H24) while consuming near-zero token allowance by delegating all drafting and validation to free models.
- **User Story:**
  - *As the* Project Sponsor,
  - *I want* Legion Chief 1 to reserve its remaining token balance strictly for decisive architectural approvals,
  - *So that* the project completes without account quota exhaustion or unexpected API billing.
- **Binary Acceptance Criteria:**
  - [ ] **AC-LCH1-1 (Zero Token Waste):** Performs 0 bulk drafting calls; limits invocation strictly to reading final verification scorecards and issuing sign-off decisions.
  - [ ] **AC-LCH1-2 (Gate F Enforcement):** Refuses chapter acceptance unless all 8 binary criteria (zero-dash, zero citation spam, clean build, verified claim ledger, SVG twins) are certified with evidence hashes.
  - [ ] **AC-LCH1-3 (Branch Verification):** Verifies that Stream B deliverables remain staged in `work/topics/history-modern/legion/` before canonical merge.

---

### Node 6: DeepAI Legion (Stream B Lead Author & Subaltern Architect - H20 to H24)
- **Runtime Environment:** Legion Workstation (Free routes: DeepSeek Flash, Qwen Flash via RunCrate/OpenRouter).
- **Proper Goal:** Lead authoring for Modules H20 through H24 (Gandhian Era, Revolutionary Movements, Peasant/Tribal/Trade Union Uprisings, INA, Partition & Princely Integration) with deep emphasis on subaltern agency and Madhya Pradesh freedom fighters.
- **User Story:**
  - *As an* MPPSC aspirant preparing for regional history,
  - *I want* DeepAI Legion to detail the revolutionary actions and tribal rebellions of Central India (e.g. Jhanda Satyagraha 1923, Jungle Satyagraha 1930, Charan Paduka Massacre 1931, Bhopal State Merger Movement 1948-1949),
  - *So that* I can master state-specific questions that coaching textbooks typically omit.
- **Binary Acceptance Criteria:**
  - [ ] **AC-DLEG-1 (Subaltern Grounding):** Eliminates "great man only" historical narratives; pairs elite political negotiations with mass tribal, peasant, and working-class resistance.
  - [ ] **AC-DLEG-2 (MP Freedom Matrix):** Integrates regional epicenters into every mass movement:
    - Non-Cooperation: Jabalpur municipal defiance, Khadi propagation.
    - Civil Disobedience: Dandi solidarity at Seoni, Jabalpur salt making, Seth Govind Das, DP Mishra.
    - Quit India: Betul Ghoda Dongri police station raid (Ganjan Korku), Mandla students.
  - [ ] **AC-DLEG-3 (Zero-Dash Rule):** 0 em-dashes and 0 en-dashes across all prose and answer engines.
  - [ ] **AC-DLEG-4 (Staging Discipline):** Authors initially into `work/topics/history-modern/legion/staging-h{XX}/` until peer review sign-off.
  - [ ] **AC-DLEG-5 (Free Route Compliance):** Operates 100% on admitted zero-cost model endpoints.

---

### Node 7: Kilo Legion (Stream B Autonomous Mailbox Worker & SVG Builder)
- **Runtime Environment:** Antigravity IDE on Legion (Autonomous polling daemon via `tools/legion_kilo_mailbox_listener.py`).
- **Proper Goal:** Continuously watch the dispatch mailbox, autonomously consume rendering/audit tasks from DeepAI Legion, generate vector SVGs, execute zero-dash scans, and record acknowledgments with zero latency.
- **User Story:**
  - *As* DeepAI Legion,
  - *I want* Kilo Legion to autonomously pick up SVG generation tasks from `LEGION-KILO-DISPATCH.md` and report status to `LEGION-KILO-STATUS.md`,
  - *So that* visual production occurs asynchronously in the background without manual operator intervention.
- **Binary Acceptance Criteria:**
  - [ ] **AC-KLEG-1 (Mailbox Polling):** Accurately detects dispatch mutations via SHA-256 payload hashing within 5 seconds.
  - [ ] **AC-KLEG-2 (Bidirectional Acknowledgment):** Immediately writes structured acknowledgment entry to `LEGION-KILO-STATUS.md` recording timestamp, payload hash, and worker assignment.
  - [ ] **AC-KLEG-3 (SVG Delivery):** Generates standalone, valid XML vector SVGs according to task specifications in `history/assets/svg/`.
  - [ ] **AC-KLEG-4 (Audit Exits Clean):** Runs `nodash.py` against all generated assets and fails the task if any em/en-dash is detected.
  - [ ] **AC-KLEG-5 (Zero Cost Guarantee):** Uses exclusively free models (`deepseek-v4.1-flash`, `qwen-3.8-flash`, etc.).

---

### Node 8: Chief 2 / Omni Flow (Historical Scene Plate Director)
- **Runtime Environment:** Omni Flow GPU Pipeline / Antigravity Fallback.
- **Proper Goal:** Generate period-accurate, high-fidelity 16:9 historical scene plates in vintage political cartoon / engraving style, with strictly zero typography/text inside the image and historical accuracy in uniforms, flags, and architecture.
- **User Story:**
  - *As a* visual learner,
  - *I want* historical scene plates to portray key moments (e.g. Warren Hastings at Calcutta Council, Wellesley signing treaties, Lakshmibai at Kotah-ki-Sarai, Tatya Tope trial, Charan Paduka gathering) with vintage engraving aesthetics,
  - *So that* I develop an indelible visual memory of the historical era.
- **Binary Acceptance Criteria:**
  - [ ] **AC-CH2-1 (Zero Text in Image):** No letters, words, dates, or watermarks rendered inside the image bitmap.
  - [ ] **AC-CH2-2 (Period Accuracy):** Garments, weapons, and flags match the historical date (e.g. no 1947 tricolor in 1857 scenes; 1931 Swaraj charkha flag for 1930s-1940s).
  - [ ] **AC-CH2-3 (Format & Aspect Ratio):** Images delivered as 16:9 aspect ratio WebP or JPEG with high resolution (minimum 1920x1080).
  - [ ] **AC-CH2-4 (Figure Callouts):** Accompanied by HTML caption providing numbered visual key identifying figures from left to right.

---

## 3. Specialized Subagent Roles & Tasking Specifications

When any lead agent dispatches a task to a child worker, the worker must be assigned one of the following five standardized subagent roles:

### Role A: Forensic Falsification & Source Auditor
- **Objective:** Cross-examine draft claims against canonical textbooks.
- **Input:** Chapter draft HTML + Reference PDF page extracts.
- **Output:** `audits/H{N}-CLAIM-EVIDENCE-TABLE.md`.
- **Gherkin User Story & Criteria:**
  ```gherkin
  Feature: Forensic Claim Verification
    Scenario: Falsification of Historical Claims
      Given a completed station text with historical facts, treaty names, and dates
      When cross-referencing each claim against canonical primary and secondary sources
      Then every substantive claim must have an exact entry in the claim ledger
      And any claim unsupported by source pages must be flagged for deletion or correction
      And 0 parenthetical PDF citations may remain in the student reading copy
  ```

### Role B: Pedagogical Smart Friend Prose Drafter
- **Objective:** Convert dry factual timelines into immersive, geopolitical narratives.
- **Input:** Approved station blueprint + Verified facts ledger.
- **Output:** Modular station HTML (`H{N}-S{X}`).
- **Gherkin User Story & Criteria:**
  ```gherkin
  Feature: Smart Friend Pedagogical Drafting
    Scenario: Narrative Immersion without Monolithic Walls
      Given a student tackling dense administrative or statutory history
      When reading the station prose
      Then no paragraph may exceed 120 words
      And every institutional shift must be explained through Trigger, Mechanism, and Outcome
      And the tone must be that of an intellectually brilliant peer, not an aloof bureaucrat
      And the count of em-dashes and en-dashes must be exactly 0
  ```

### Role C: Standalone SVG Vector Cartographer
- **Objective:** Build crisp, informative SVG diagrams (maps, steppers, matrices).
- **Input:** Diagram specification from phase plan.
- **Output:** `history/assets/svg/svg-h{N}-s{X}-{name}.svg`.
- **Gherkin User Story & Criteria:**
  ```gherkin
  Feature: Standalone SVG Asset Production
    Scenario: Pure XML Vector Scaffolding
      Given a complex multi-state sequence (e.g. Subsidiary Alliance or Doctrine of Lapse)
      When rendering the vector SVG
      Then the SVG must contain clean vector paths, semantic text labels, and color-coded nodes
      And the SVG must not contain nested <figcaption> or HTML tags
      And all font families must declare standard fallbacks (system-ui, sans-serif)
      And contrast ratios must satisfy WCAG 2.1 AA
  ```

### Role D: BY HAND Exam Answer Engine Builder
- **Objective:** Deliver exam-ready 3-marker, 5-marker, and 11-marker model answers with sketches.
- **Input:** Station syllabus topic + MPPSC past questions.
- **Output:** `<div class="mains-answer-engine">` section in station HTML.
- **Gherkin User Story & Criteria:**
  ```gherkin
  Feature: BY HAND Exam Answer Engine
    Scenario: 45-Second Margin Sketch Delivery
      Given an aspirant under strict Mains time pressure (7 minutes per 5-marker)
      When studying the model answer
      Then the 5-marker must feature a reproducible 45-second ballpoint margin sketch
      And the 11-marker must provide an explicit dimensional scoring rubric
      And all answers must use bulleted, keyword-dense structures rather than unstructured prose
  ```

### Role E: Accessibility, Print & WebApp Mounting Integrator
- **Objective:** Assemble components into final distribution file, update webapp registry, and verify build.
- **Input:** Station HTMLs, SVGs, Scene images.
- **Output:** `history/book/src/{N}-{slug}.html` + Next.js build exit 0.
- **Gherkin User Story & Criteria:**
  ```gherkin
  Feature: WebApp Production Mounting & Print Layout
    Scenario: Flawless Production Compilation
      Given all completed stations and assets for chapter H{N}
      When executing "npm run build" in the webapp directory
      Then the build must exit with code 0
      And printing via Ctrl+P must produce clean A4 pages without clipped diagrams or broken headers
  ```

---

## 4. Invariant Compliance Checklist (Universal Gate Criteria)

Every subagent deliverable must pass this automated verification before being merged:

```
[ ] Invariant 1: Zero-Dash Rule (em-dash count = 0, en-dash count = 0)
[ ] Invariant 2: Zero Inline Citation Spam (all "(PDF page ...)" removed from student text)
[ ] Invariant 3: Source Verification (100% of claims traced in audit ledger)
[ ] Invariant 4: Standalone Accessible SVGs (XML valid, screen-reader twin table present)
[ ] Invariant 5: Smart Friend Voice (Trigger-Mechanism-Outcome, engaging prose, no walls)
[ ] Invariant 6: BY HAND Answer Engines (3-marker, 5-marker with sketch, 11-marker rubric)
[ ] Invariant 7: Zero-Cost Route ($0.00 spend on Legion and Kilo operations)
[ ] Invariant 8: Clean Next.js Build ("npm run build" exits with code 0)
```
