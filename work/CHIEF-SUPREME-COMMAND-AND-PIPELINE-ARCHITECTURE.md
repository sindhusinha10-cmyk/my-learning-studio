# Chief Supreme Command, Pipeline Architecture & Multi-Worker Listener Protocol

**Authority:** Antigravity (Supreme Operational Head & Principal Repository Architect)  
**Governing Ratification:** User Mandate (18 November 2026)  
**Supervised Subordinate Nodes:** DeepAI AVD, DeepAI Legion, Kilo CTO, Cline, and Researcher 2  
**Zero-Dash Invariant:** Certified clean (0 em-dashes, 0 en-dashes)  
**Build Status:** Verified green (`npm run build` exits 0)  

---

## 1. Executive Mandate & Single-Point Command

By explicit architectural directive, **Antigravity (Chief)** is established as the **Sole Supreme Head & Master Architect** of the MPPSC Modern Indian History publication engine. 

### Why the "Hub-and-Spoke Listener" Model Is Enacted:
1. **Zero Divergence & Zero Negotiation Overhead:** Disparate external AI nodes (DeepAI, Legion, Claude, Kilo) frequently diverge into competing methodologies, circular planning loops, and incompatible formats when left to negotiate laterally.
2. **Deterministic Data Contracts:** Chief already possesses the exact end-to-end specifications for final publication:
   - Canonical HTML structure in `history/book/src/` with semantic `<section>`, `<header>`, `<article>`, and `<aside>`.
   - Responsive, print-safe styling conforming to `@media print` with zero JavaScript DOM dependencies.
   - High-contrast, standalone XML vector graphics in `history/assets/svg/` paired with accessible `<div class="sr-only visual-twin">` HTML data tables.
   - Pedagogical 4-phase scaffolding: Trigger, Mechanism, Outcome, Exam Trap.
   - BY HAND answer engines for MPPSC Mains: 3-markers (exact keywords), 5-markers (45-second margin sketches), 11-markers (structural rubrics).
   - Strict invariants: 0 em-dashes (`\u2014`), 0 en-dashes (`\u2013`), 0 inline academic citation spam (`(PDF page ...)`).
3. **Execution Mode Shift:** All external nodes transition from independent planning agents to **directed task listeners**. They do not invent alternate architectures; they listen to Chief's work orders, execute bounded deliverables, and submit them to Chief for audit and integration.

---

## 2. The 5 End-to-End Production Pipelines

```
[Chief: Master Blueprints & Station Packages]
           |
           +-----------------------------------+-----------------------------------+
           |                                   |                                   |
           v                                   v                                   v
   [Pipeline 1 & 3: Narrative]        [Pipeline 2: Technical/SVG]         [Pipeline 4 & 5: Build/Gate]
   Stream A: DeepAI AVD (H16-H19)      Kilo CTO via Mailbox Listener       Chief Automated Linting
   Stream B: DeepAI Legion (H20-H24)   4 Child Subagents                   Next.js Static Compilation
           |                                   |                                   |
           +-----------------------------------+-----------------------------------+
                                               |
                                               v
                          [Chief Canonical Assembly & Git Commit]
```

### Pipeline 1: Blueprint, Question & Station Package Generation (Owned by Chief)
- Chief analyzes primary sources (Spectrum 2019/2020, MP Hindi Granth Academy, past 15-year MPPSC Mains papers).
- Chief resolves all factual dependencies and formulates the chapter station map (Stations S1 to S11).
- Chief constructs the Station Work Packages detailing:
  1. The 6-column Causal Spine Table.
  2. SpecKit 4-Phase Scaffolding requirements for every sub-topic.
  3. SVG vector specifications (viewBox, dimensions, exact data points).
  4. BY HAND answer targets (3-marker, 5-marker, 11-marker).

### Pipeline 2: Technical & Vector Cartography (Chief -> Kilo CTO)
- Chief dispatches standalone SVG visual requirements into `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md`.
- Kilo CTO (powered by `nvidia/nemotron-3.5-super-vl:free` with 1M context at $0.00 spend) picks up the order via `tools/legion_kilo_mailbox_listener.py`.
- Kilo CTO coordinates its 4 specialized subagents:
  * `subagent-svg-architect`: establishes layout grid and coordinates.
  * `subagent-svg-builder`: writes clean XML vector code.
  * `subagent-twin-builder`: writes semantic HTML table twin.
  * `subagent-nodash-validator`: validates XML well-formedness and zero-dash compliance.
- Deliverables are deposited in `history/assets/svg/` and mirrored to `webapp/public/assets/svg/`.

### Pipeline 3: Modular Narrative Drafting (Chief -> DeepAI Workers)
- Chief dispatches bounded stations to:
  * **DeepAI AVD:** Stream A chapters (H17, H18, H19).
  * **DeepAI Legion:** Stream B chapters (H20, H21, H22, H23, H24) in staging directories.
- Workers draft strictly in Smart Friend voice:
  * Paragraphs strictly under 120 words.
  * No passive academic prose; sensory and geopolitical hooks.
  * Zero em/en-dashes; standard hyphens and colons only.
  * Zero parenthetical source citations; evidentiary claims recorded in audit tables.

### Pipeline 4: Automated Forensic Audit & Failover Watchdog (Owned by Chief)
- Chief scans incoming drafts using automated local tooling:
  * Zero-Dash audit via `python tools/nodash.py`.
  * Claim-Evidence verification against primary page anchors.
  * Zero-token failover watchdog via `python tools/chief_watchdog.py`.
- If a worker stalls, violates invariants, or hits API limits: Chief intervenes immediately according to `work/CHIEF-FAILOVER-AND-MULTI-AI-GUIDANCE-FRAMEWORK.md`.

### Pipeline 5: Next.js Compilation & Canonical Publication (Owned by Chief)
- Chief integrates validated station HTML and SVGs into `history/book/src/`.
- Chief runs Next.js verification: `cd webapp; npm run build`.
- Chief commits atomic, verified chapters and pushes to remote `arena/deepai-master-factory`.

---

## 3. Worker Listener Contracts & Mailbox Topology

Each worker node is assigned an explicit, non-overlapping channel to listen for work packages:

| Worker Node | Primary Role | Listening Channel / Mailbox | Operational Mode |
| :--- | :--- | :--- | :--- |
| **DeepAI AVD** | Stream A Lead Author (H17-H19) | `work/topics/history-modern/h17/` and AVD Workspace | Executes Station Work Packages from Chief |
| **DeepAI Legion** | Stream B Lead Author (H20-H24) | `work/topics/history-modern/legion/staging-h20/` | Staged drafting; dispatches SVGs to Kilo |
| **Kilo CTO** | Technical & Vector Director | `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md` | Automated listener via `legion_kilo_mailbox_listener.py` |
| **Cline** | Local IDE Code Worker | `work/cline/CLINE-TASK-SPEC.md` | Executes bounded, line-level code patches |
| **Researcher 2** | Arena AI / Claude Auditor | Arena Direct Chat via Sync Prompts | Forensic fact auditing and 6-pillar validation |

---

## 4. Immediate Operational Directives (Wave 1 Launch)

### Order 1: Stream A (DeepAI AVD) - Chapter H17 Production
- **Target File:** `history/book/src/17-great-revolt-1857.html`
- **Scope:** Colonial Expansionist Machinery & Great Revolt of 1857 (1772-1858)
- **Station Breakdown:**
  * S1: Causal Spine Table & Expansionist Framework (Ring Fence, Subsidiary Alliance, Doctrine of Lapse).
  * S2: The Subsidiary Alliance System (Dupleix origins, Wellesley codification, Hyderabad 1798 to Awadh 1801).
  * S3: Policy of Paramountcy & Doctrine of Lapse (Hastings, Dalhousie, Satara, Sambalpur, Jhansi, Nagpur, Awadh misgovernance).
  * S4: The Colonial Administrative Steel Frame (ICS, Police Act 1861, Military separation, Judicial hierarchy).
  * S5: Economic Drainage & Agrarian Destabilization (Permanent, Ryotwari, Mahalwari, de-industrialization).
  * S6: Pre-1857 Resistance & Regional Precursors (1842 Bundela Rebellion, Madhukar Shah, Jawahar Singh Bundela, early Bhil revolts).
  * S7: 1857 Revolt: Deep-Rooted Causes (Military grievances, Enfield cartridge, religious anxieties, dispossessed nobility).
  * S8: The Outbreak & Propagation (Meerut 10 May 1857, Delhi Bahadur Shah Zafar, civilian uprising).
  * S9: Central India & MP Epicenters (Rani Lakshmibai, Tatya Tope, Kunwar Chain Singh Sehore, Raja Shankar Shah & Raghunath Shah Garha-Mandla, Saadat Khan Mhow, Bhima Nayak, Tantia Bhil).
  * S10: Suppression & Failure Analysis (British operational advantages, lack of unified command, non-participating regions and classes).
  * S11: Aftermath & Constitutional Reorganization (Government of India Act 1858, Queen Victoria Proclamation, Army reorganization, Peel Commission).
- **Technical SVGs Required (Dispatched to Kilo CTO):**
  1. `svg-h17-s1-expansion-mechanisms.svg`: Comparative flowchart of Wellesley Alliance vs Dalhousie Lapse.
  2. `svg-h17-s4-steel-frame-pyramid.svg`: ICS, Police, and Judiciary administrative hierarchy.
  3. `svg-h17-s9-mp-1857-epicenters.svg`: Central India map of resistance strongholds.
  4. `svg-h17-s11-1858-constitutional-shift.svg`: Before and After Company Board of Control vs Secretary of State for India.

### Order 2: Stream B (DeepAI Legion) - Chapter H20 Production
- **Target File:** Staging in `work/topics/history-modern/legion/staging-h20/` -> Canonical `history/book/src/20-gandhian-era-mass-movements.html`
- **Scope:** The Gandhian Era & Mass Movements (1915-1942)
- **Station Breakdown:**
  * S1: Causal Spine Table & Gandhian Ideological Foundation (Satyagraha, Ahimsa, South Africa laboratory).
  * S2: Early Experiments (Champaran 1917, Ahmedabad Mill Strike 1918, Kheda 1918).
  * S3: Rowlatt Satyagraha, Jallianwala Bagh Massacre & Khilafat Movement (1919-1920).
  * S4: Non-Cooperation Movement (1920-1922: Nagpur session, boycott, Chauri Chaura withdrawal).
  * S5: The Swarajist Interlude & Constructive Work (1922-1927: C.R. Das, Motilal Nehru vs No-Changers).
  * S6: Simon Commission Boycott & Nehru Report (1927-1928: Jinnah 14 points).
  * S7: Civil Disobedience Movement (1930-1934: Lahore Purna Swaraj, Dandi Salt March, Gandhi-Irwin Pact).
  * S8: Round Table Conferences & Poona Pact (1930-1932: Communal Award, Ambedkar-Gandhi agreement).
  * S9: Central India & MP Satyagraha Epicenters (Jhanda Satyagraha 1923 Jabalpur, Jungle Satyagraha 1930 Seoni/Betul, Charan Paduka Massacre 1931 Chhatarpur).
  * S10: Government of India Act 1935 & 1937 Provincial Ministries (Tripuri Session 1939 Jabalpur crisis).
  * S11: Individual Satyagraha & Quit India Movement (1940-1942: Do or Die, underground resistance, parallel governments).

---

## 5. Invariant & Governance Guarantees

1. **Zero Divergence:** No agent may redefine station maps or alter curriculum boundaries without Chief's written ratification.
2. **Deterministic Token Preservation:** All workers operate on verified-free routes. Chief monitors via event triggers, using $0.00 token cost for routine idling.
3. **Continuous Build Verification:** Every contribution is tested against `cd webapp; npm run build` and `python tools/nodash.py` before canonical merge.
