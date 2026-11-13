# Master Swarm Orchestration and Multi-Subject Consolidation Spec 01
**Repository:** `sindhusinha10-cmyk/mp`  
**Active Execution Branch:** `arena/861081c9-mp`  
**Governing Authority:** Chief Antigravity System Architect & Swarm Orchestrator  
**Auditing Partner:** Auditor 2 (Lead Planner & Compliance Auditor)  
**Implementation Partners:** Kilo (Blueprint Architect & Economy Lead), Cline (English & Production Implementor)  
**Invariant Status:** Strict Zero-Dash Rule (0 em-dashes, 0 en-dashes).

---

## 1. Architectural Mission and Vision

This specification establishes the future-proof repository architecture, multi-agent dispatch system, and multi-subject consolidation pipeline across the MPPSC publication curriculum. It addresses three structural operational challenges:
1. **Multi-Subject Scaling with Zero Collision:** Ensuring Polity, Economy, History, Geography, MP Heritage, and Science & Tech exist in complete structural symmetry without cross-subject contamination.
2. **Parallel Agent Execution and Consolidation:** Enabling multiple autonomous AIs (e.g. Kilo and Cline, or Implementor 1 and Central Researcher) to author adjacent parts or sub-topics simultaneously, followed by conflict-free forensic consolidation by Chief Antigravity and Auditor 2.
3. **Agent Branch Mobility Architecture:** Clear demarcation between Roaming Tier agents (who can change Git branches) and Anchored Tier agents (who remain pinned to specific feature branches).

---

## 2. Standardized 8-Pillar Subject Directory Invariant

Every subject volume created in this repository must implement this identical 8-pillar hierarchy:

```
<subject>-New/
├── 00-specs/                             # Sovereign Specifications, Rules & Standards
│   └── temp/                             # Ephemeral spec drafts & scratch criteria
├── 01-blueprints/                        # Chapter & Sub-Topic Blueprint Architecture
│   ├── parts/                            # Modular blueprints organized by Parts
│   │   └── temp/
│   ├── master-inventory.json             # Structured 10-Part / 64-topic JSON register
│   └── temp/                             # Ephemeral blueprint drafts & raw notes
├── 02-research-and-data/                 # Canonical Evidence & Fact Ledgers
│   ├── statutory-acts/                   # Verbatim constitutional acts & central gazettes
│   ├── cad-debates/                      # Constituent Assembly Debates archival dates & pins
│   ├── supreme-court-precedents/         # Landmark case citations, ratios & bench strengths
│   ├── current-affairs-2020-2024/        # 2020-2024 major incidents + 2024+ deep dives
│   ├── mp-state-nuance/                  # MP PESA 2022, MPPSC archives, Jabalpur High Court
│   └── temp/                             # Ephemeral web search logs & raw text scrapings
├── 03-visuals-pipeline/                  # Visual Assets & Scaffolding
│   ├── inline-svgs/                      # Static inline SVGs with <div class="sr-only visual-twin">
│   │   ├── specs/                        # Coordinate layout plans & viewBox definitions
│   │   ├── production/                   # Tested production SVG code blocks
│   │   └── temp/                         # Scratch vectors & experimental sketches
│   ├── omni-plates/                      # 16:9 Historical Scene Plates
│   │   ├── prompts/                      # Omni Flow prompts (zero text, 1931 Swaraj flag)
│   │   ├── observation-guides/           # 4-point student visual reading guides
│   │   └── temp/                         # Test image generations & prompt iterations
│   └── hand-drawn-sketches/              # 45-second exam hall ballpoint diagram templates
│       ├── models/                       # 11-marker answer sketches
│       └── temp/                         # Test drawings & drafting trials
├── 04-analysis-and-audits/               # Multi-Agent Forensic Reviews & Critiques
│   ├── peer-reviews/                     # Kilo and Cline blueprint reviews & enhancements
│   ├── forensic-audits/                  # Auditor 1 & Auditor 2 independent verification
│   ├── reconciliations/                  # Chief Antigravity synthesis & patch orders
│   └── temp/                             # Ephemeral scorecard logs & raw diff checks
├── 05-communication/                     # Inter-Agent Discussion & Handoff Hub
│   ├── threads/                          # Modular discussion channels (Chief-to-Kilo, Kilo-to-Aud2, etc.)
│   ├── SWARM-EXCHANGE-DISPATCH.md       # Master conversation ledger with copy-blocks
│   └── temp/                             # Transient clipboard storage
├── 06-production-src/                    # Production HTML Chapters (Pure HTML5)
│   ├── chapters/                         # 01a-trading-company.html, etc. (created post-approval)
│   ├── css/                              # Print CSS, editorial typography, print layouts
│   └── temp/                             # Staging proofs & pre-release HTML checks
└── 07-exam-vault/                        # Exam Hall Practical Output
    ├── mains-model-answers/              # 3, 5, 11-marker verified answers
    ├── prelims-master-bank/              # High-frequency PYQ trends & elimination logic
    └── temp/                             # Practice drafts & question banks
```

### The Universal Temp Folder Rule
Every single subfolder possesses its own dedicated `temp/` directory. All temporary scripts, intermediate JSON extractions, search logs, and draft sketches must reside in their respective `temp/` folder. At release time, a single cleanup sweep (`Remove-Item -Recurse -Include temp`) safely purges all scratch files without endangering production assets.

---

## 3. Branch Mobility and Agent Topography

The swarm operates across a dual-tier branch architecture to prevent git collisions while enabling rapid cross-feature synchronization:

| Tier | Agents | Branch Mobility Rule | Designated Operating Branches |
|---|---|---|---|
| **Tier 1: Roaming Orchestrators** | Chief Antigravity, Kilo, Cline, iCline | **Full Roaming Authority:** May switch branches, pull remote heads, resolve merges, and dispatch cross-branch packets. | `arena/861081c9-mp`, `arena/fee-master`, `feature/*` |
| **Tier 2: Anchored Specialists** | Auditor 1, Auditor 2, Auditor 3, Implementor 1, Central Researcher | **Branch Anchored:** Strictly bound to their designated feature branch to maintain unbroken audit trails and prevent working directory clobbering. | Auditor 2 on `arena/861081c9-mp`, Auditor 1 on `arena/fee670f7-mp`, Implementor 1 on `arena/fee670f7-mp` |

### Cross-Branch Artifact Exchange Protocol
When an anchored agent (e.g. Auditor 1 on `fee670f7-mp`) produces an audit report needed on `arena/861081c9-mp`:
1. The anchored agent commits their work to their branch with a formal packet header (e.g. `AUDIT-PACKET-CH01-P1`).
2. Roaming agent Chief Antigravity pulls the remote head or runs `git cherry-pick` / `git checkout <branch> -- <file>`.
3. The artifact is ingested into the local `04-analysis-and-audits/` tree on `arena/861081c9-mp`.
4. Auditor 2 and Kilo review the ingested packet locally without leaving their branch.

---

## 4. Parallel Part Creation and Consolidation Mechanics

When two AIs collaborate on chapter parts simultaneously (for instance, Kilo drafting Part 1 while Cline drafts Part 2):

```
[Agent A: Kilo] ────> Writes: 01-blueprints/parts/part-01/ ──┐
                                                              ├──> [Auditor 2 Forensic Gate] ──> [Chief Antigravity Consolidation] ──> Master Register & User Approval
[Agent B: Cline] ───> Writes: 01-blueprints/parts/part-02/ ──┘
```

### The 4-Stage Consolidation Pipeline:
1. **Isolated Authoring Stage:**
   - Agent A writes exclusively inside `01-blueprints/parts/part-01/`.
   - Agent B writes exclusively inside `01-blueprints/parts/part-02/`.
   - Neither agent touches `06-production-src/` or `01-blueprints/master-inventory.json`.
2. **Forensic Gate Stage (Auditor 2 Audit):**
   - Auditor 2 conducts an independent compliance audit against the 7 Acceptance Criteria (AC-1 to AC-7).
   - Auditor 2 issues a definitive scorecard in `04-analysis-and-audits/forensic-audits/auditor-2/`.
   - Any failure (e.g. dash violation, missing statutory citation, visual starvation) triggers an immediate patch directive.
3. **Consolidation Stage (Chief Antigravity):**
   - Once Auditor 2 scores 100/100, Chief Antigravity runs a schema validation diff against `01-blueprints/master-inventory.json`.
   - Harmonizes terminology, resolves cross-references, and updates the master inventory.
4. **User Approval Gate (The WebApp Studio):**
   - The consolidated blueprint appears in `POLITY-MASTER-BLUEPRINT-STUDIO.html` with a `PENDING REVIEW` badge.
   - The user inspects the blueprint, adds custom directives, and clicks `✅ Approve Blueprint`.
   - Only upon user approval does production HTML authoring commence in `06-production-src/`.

---

## 5. WebApp Frontend and Backend Architecture

The centralized Swarm Orchestrator WebApp (`orchestrator/MASTER-ORCHESTRATOR.html`) coordinates all subjects and agents:

### Frontend Screen Architecture (Three-Pane Layout)
1. **Master Subject Switcher (Top Header):**
   - Dropdown: `[Polity-New]`, `[Economy-New]`, `[History-New]`, `[Geography-New]`.
   - Global status counters: Total Sub-topics, Approved, In Audit, In Drafting.
   - 1-click theme switch: StudyForge Light Mode (`#f8fafc`) vs High-Contrast Dark Mode.
2. **Left Pane: Curriculum & Sub-Topic Tree:**
   - Navigable tree: Parts -> Chapters -> Sub-Topics.
   - Status indicators on every node (`Draft`, `Review`, `Audit`, `Approved`).
3. **Center Pane: The Deep Sub-Topic Blueprint Canvas:**
   - Station 1: Cognitive Flow Stepper (Trigger -> Mechanism -> Outcome).
   - Station 2: Data Implementation Plan (Statute citation, CAD date, section in `06-production-src/`).
   - Station 3: Static Inline SVG Specification (ViewBox, archetype, `<div class="sr-only visual-twin">`).
   - Station 4: Omni Flow 16:9 Historical Scene Plate Prompt (Zero text, period garments, observation guide).
   - Station 5: Verified Current Affairs (2020-2024 major incidents + 2024+ granular standalone topics).
   - Station 6: Mains Answer Models (3, 5, 11-marker with 45-sec ballpoint diagram sketch).
4. **Right Pane: Multi-Agent Dispatch Desk:**
   - Thread Selector: Chief-to-Kilo, Kilo-to-Auditor2, Auditor2-to-Chief, Next Steps.
   - Pre-formatted prompt cards with **1-Click "📋 Copy to Clipboard"** button.
   - Response ingestion textarea: Paste the AI response to auto-save to `04-analysis-and-audits/` or `05-communication/`.
5. **Bottom Dock: "What to Do Further" Living Kanban:**
   - Drag-and-drop or status-filtered columns: Backlog -> In Drafting -> Peer Review -> Forensic Audit -> Approved.

### Backend Architecture
- **State Store:** Standard JSON files (`01-blueprints/master-inventory.json`, `05-communication/swarm-state.json`).
- **Preview & API Daemon:** Python HTTP daemon running on port 8092 (`task-5360`).
- **Persistence:** LocalStorage in browser for instantaneous UI responsiveness + JSON export/import for cross-session durability.

---

## 6. Strict Invariants

1. **Zero-Dash Invariant:** Strictly 0 em-dashes and 0 en-dashes across all files. Verified via `tools/nodash.py`.
2. **Static Publication Invariant:** Pure HTML5 with `@media print` CSS. Zero dynamic JavaScript carrying teaching content.
3. **Canonical Sources Invariant:** Constituent Assembly Debates, official Ministry of Law publications, Granville Austin, D.D. Basu, Dr. Ambedkar, J.N. Pandey, Laxmikanth, MPPSC 15-year archives. Zero informal coaching handles.
4. **Universal Temp Isolation:** All scratch files restricted to `temp/` folders.

