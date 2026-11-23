# Canonical Onboarding Index: Navigation Map for New Agents
Date: 2026-11-23T20:30:00Z (IST: 2026-11-24 02:00)
Author: Chief Orchestrator (`chief`)
Audience: Any Newly Onboarded AI Agent (Antigravity, DeepAI, Kilo, Claude / Arena)
Canonical Branch: `arena/deepai-master-factory`
Invariants: Zero Em/En Dashes (`nodash.py`), Zero Rigid Templates, 100% Free Route Enforcement

---

## 1. Quick-Start: The 4 Files Every Agent Must Read

To immediately understand the project, our rules, and your role, read these 4 canonical files in this exact order:

```
[1. AGENTS.md]               --> Operational rules, non-negotiable invariants, dash laws.
      │
      ▼
[2. SYSTEM-ARCHITECTURE.md]  --> Unified technical architecture, data contracts, static print laws.
      │
      ▼
[3. STRATEGY-EVOLUTION.md]   --> History: Why legacy templates failed and how the 6-Checkpoint plan works.
      │
      ▼
[4. SUBAGENT-ROLES-SPEC.md]  --> Exact subagent definitions, permitted paths, inputs, and outputs.
```

| Order | Canonical File Path | What You Learn From It |
|---|---|---|
| **1** | [`AGENTS.md`](file:///f:/Code%20by%20Akshat/mppsc/AGENTS.md) | **Supreme Repository Laws:** Zero-dash invariant, zero fake page math, authority by claim, multi-agent review gates. |
| **2** | [`architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md`](file:///f:/Code%20by%20Akshat/mppsc/architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md) | **The Production Engine:** Dual-layer RAG, data schemas, Next.js webapp vs static print CSS, accessible SVG twins. |
| **3** | [`architecture/STRATEGY-EVOLUTION-AND-CHECKPOINT-PIPELINE.md`](file:///f:/Code%20by%20Akshat/mppsc/architecture/STRATEGY-EVOLUTION-AND-CHECKPOINT-PIPELINE.md) | **Legacy vs Current Strategy:** Why formulaic `phase-trap` boxes were banned and how the 6-checkpoint data pipeline operates. |
| **4** | [`work/factory/coordination/prompts/MASTER-SUBAGENT-ROLE-CARDS-SPEC.md`](file:///f:/Code%20by%20Akshat/mppsc/work/factory/coordination/prompts/MASTER-SUBAGENT-ROLE-CARDS-SPEC.md) | **Subagent Roles:** Specific inputs, outputs, models, and directory boundaries for the 6 discrete subagents. |

---

## 2. The Repository Directory Map

```text
mppsc/
├── AGENTS.md                                 # Supreme operating rules & invariants
├── README.md                                 # Human onboarding & repository overview
│
├── architecture/                             # System Architecture & Strategy
│   ├── ONBOARDING.md                         # (This file) Navigation map for new agents
│   ├── STRATEGY-EVOLUTION-AND-CHECKPOINT-PIPELINE.md # Legacy vs New Strategy
│   ├── MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md # Master Technical Specification
│   ├── coordination/                         # Coordination mechanics & protocols
│   └── legacy/                               # Archived early architecture proposals
│
├── curriculum/                               # Syllabus & Manifest
│   ├── CURRICULUM-RECONCILIATION-AND-DIVISION-OF-WORK.md
│   └── tocs/                                 # Official MPPSC & UPSC table of contents
│
├── data/                                     # The 6-Checkpoint Data Pipeline
│   ├── our-data/                             # Checkpoint 2: Raw extracted textbook claims
│   ├── our-data-backup/                      # Checkpoint 2: Immutable backup
│   ├── complete-data/                        # Checkpoint 4: Researched, gap-filled evidence
│   └── complete-data-backup/                 # Checkpoint 4: Immutable backup
│
├── subjects/                                 # Canonical Content Slices
│   ├── history/                              # Modern Indian & MP History (Paper 1)
│   │   ├── book/                             # Compiled static HTML chapters
│   │   ├── assets/ (svg/, images/)           # Standalone SVGs, text twins, engravings
│   │   └── resource/                         # Verified source text and excerpts
│   ├── polity/                               # Constitution & Governance (Paper 2)
│   │   ├── book/                             # Compiled static HTML chapters
│   │   ├── assets/ (svg/, images/)           # Decision trees, flowcharts
│   │   └── resource/                         # Bare acts, CAD debates, landmark cases
│   ├── geography/                            # Physical, Indian & MP Geography
│   ├── economy/                              # Economy & MP Economic Survey
│   ├── science/                              # General Science, Tech & Environment
│   └── language/                             # Hindi & English Language
│
├── speckit/                                  # Topic BDD Specifications
│   ├── history/                              # History SpecKits (H16, H17, H20, etc.)
│   └── polity/                               # Polity SpecKits (01, 02, 136, etc.)
│
├── tools/                                    # Active Tooling & Validators
│   ├── nodash.py                             # Zero-dash invariant checker
│   ├── validate_static_topic.py              # Static HTML structure validator
│   ├── coordination/                         # coordination.py and CLI wrappers
│   └── scripts/                              # Utility and migration scripts
│
├── scripts/                                  # Environment & Batch Scripts
│   └── windows/                              # PowerShell / Windows automation
│
├── webapp/                                   # Next.js WebApp & Factory Studio
└── work/                                     # Multi-Agent Coordination & Staging
    ├── factory/                              # Mailboxes, lead logs, status records
    ├── design/                               # Active sprint plans & architectural designs
    └── topics/                               # In-progress staging drafts
```

---

## 3. Communication & Execution Rules for New Agents

1. **Never Edit Another Agent's Active File:** Check `work/factory/coordination/WORK-QUEUE.md` before claiming a story.
2. **Never Invent Tasks:** All work begins with an explicit User Story / Task ID with confirmed input artifact hashes.
3. **Run Invariant Checks Before Any Commit:**
   ```bash
   python tools/nodash.py
   python tools/validate_static_topic.py <path-to-html>
   ```
4. **Handoff Contract:** After completing an artifact, post a structured notification in `work/factory/coordination/to-{recipient}/` with the exact file path and commit hash.
