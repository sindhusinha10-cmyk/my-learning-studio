# Repository Restructuring & Clean Architecture Plan (Root to Modular Domains)
Date: 2026-11-23T18:40:00Z
Author: Chief Orchestrator (`chief`)
Target Branch: `arena/deepai-master-factory`
Invariants Enforced: Zero-Dash (`nodash.py`), Git Preserved History, Zero Accidental Deletions

---

## 1. Executive Summary: The Problem with Current Layout

Our repository currently has **63 loose files in the root folder** and a fragmented subject directory tree:
- **32 loose one-off Python scripts** (`check.py`, `add_toc_rows.py`, `verify_mount.py`, `canonicalize_paths.py`, etc.) sitting directly in the root directory rather than in `tools/` or `scripts/`.
- **11 loose batch scripts** (`run_commit.bat`, `run_push.bat`, `agent_workflow.bat`, `deploy_ch2_images.bat`, etc.) polluting the top level.
- **Scattered documentation & memos** (`newplan architecture.txt`, `chief_status_report.txt`, `tmp_val.txt`, etc.).
- **Dual/redundant subject directories** (`polity` vs `polity-New`, `language` vs `english`, `book` vs `history/book` vs `polity/book`).

This clutter causes confusion for subagents, triggers merge conflicts, slows down Git index operations, and makes it hard to locate the canonical production files.

---

## 2. Target Canonical Directory Architecture

```
mppsc/
├── .github/                            # CI/CD workflows and actions
├── architecture/                       # High-level architecture, contracts, and specs
│   ├── MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md
│   └── ...
├── curriculum/                         # Syllabus, ToC ledgers, and curriculum mappings
│   ├── CURRICULUM-RECONCILIATION-AND-DIVISION-OF-WORK.md
│   └── tocs/
├── data/                               # Structured evidence data & backup checkpoints
│   ├── our-data/                       # Checkpoint 2: Raw textbook extractions
│   ├── our-data-backup/                # Checkpoint 2: Immutable backup
│   ├── complete-data/                  # Checkpoint 4: Researched & gap-filled data
│   └── complete-data-backup/           # Checkpoint 4: Immutable backup
├── subjects/                           # Canonical subject content modules
│   ├── history/                        # Paper 1: Modern & MP History
│   │   ├── book/                       # Published HTML chapters (H16, H17, H20, etc.)
│   │   ├── assets/ (svg/, images/)     # Standalone SVGs and scene plates
│   │   └── resource/                   # Verified source text and excerpts
│   ├── polity/                         # Paper 2: Constitution & Governance
│   │   ├── book/                       # Published HTML chapters (01, 02, 136, etc.)
│   │   ├── assets/ (svg/, images/)     # Decision trees, flowcharts
│   │   └── resource/                   # Bare acts, CAD debates, landmark cases
│   ├── geography/                      # Paper 1: Physical, Indian & MP Geography
│   ├── economy/                        # Paper 2: Indian Economy & MP Economic Survey
│   ├── science/                        # Paper 3: General Science, Tech & Environment
│   └── language/                       # Paper 4/5: Hindi & English Language
├── speckit/                            # SpecKits and BDD criteria per topic
│   ├── history/
│   └── polity/
├── webapp/                             # Next.js / Static web engine & Factory Studio
├── tools/                              # Active production tooling & validators
│   ├── nodash.py                       # Zero-dash invariant checker
│   ├── validate_static_topic.py        # Structural HTML validator
│   ├── coordination/                   # coordination.py and CLI wrappers
│   └── scripts/                        # Maintenance, ledger, and migration scripts
├── work/                               # Multi-agent coordination, staging & reviews
│   ├── factory/                        # Mailbox, logs, status, registers
│   └── topics/                         # In-progress staging slices
├── AGENTS.md                           # Core agent operating rules & invariants
└── README.md                           # Project onboarding & build instructions
```

---

## 3. Step-by-Step Relocation & Migration Mapping

### A. Root Python Utility Scripts $\rightarrow$ `tools/scripts/`
The following 32 loose utility scripts will be moved using `git mv` to preserve commit history:
- `add_data_number_ids.py` $\rightarrow$ `tools/scripts/`
- `add_ledger_entries.py`, `add_ledger_entries_v2.py` $\rightarrow$ `tools/scripts/`
- `add_source_locators.py`, `add_source_locators_v2.py` $\rightarrow$ `tools/scripts/`
- `add_toc_rows.py`, `complete_toc_ledger.py`, `complete_toc_mapping.py` $\rightarrow$ `tools/scripts/`
- `analyze_audit.py` $\rightarrow$ `tools/scripts/`
- `canonicalize_and_ocr.py`, `canonicalize_paths.py` $\rightarrow$ `tools/scripts/`
- `check.py`, `check_all.py`, `check_all_detail.py`, `check_details.py` $\rightarrow$ `tools/scripts/`
- `check_stations.py`, `check_station_positions.py`, `check_subtopics.py` $\rightarrow$ `tools/scripts/`
- `compute_manifest.py`, `write_manifest.py` $\rightarrow$ `tools/scripts/`
- `copy_ch2_images.py` $\rightarrow$ `tools/scripts/`
- `create_official_inventory.py`, `generate_number_ledger.py`, `generate_number_ledger_v2.py` $\rightarrow$ `tools/scripts/`
- `fix_dashes.py`, `fix_svg_fonts.py` $\rightarrow$ `tools/scripts/`
- `prove_ocr.py`, `set_timer_20s.py`, `test_backend.py` $\rightarrow$ `tools/scripts/`
- `verify_all_8_svgs.py`, `verify_all_svgs.py`, `verify_mount.py`, `verify_svg.py` $\rightarrow$ `tools/scripts/`

### B. Root Batch Files $\rightarrow$ `scripts/windows/`
- `agent_workflow.bat`, `cleanup_branches.bat`, `complete_merge.bat` $\rightarrow$ `scripts/windows/`
- `check_remote_branches.bat`, `deploy_ch2_images.bat`, `push_to_arena.bat` $\rightarrow$ `scripts/windows/`
- `run_backend.bat`, `run_commit.bat`, `run_push.bat`, `run_webapp.bat`, `setup_ch02_branch.bat` $\rightarrow$ `scripts/windows/`

### C. Temporary / Status Memos $\rightarrow$ `work/archive/memos/`
- `chief_researcher2_proposal.txt`, `chief_status_report.txt`, `deployment_confirmation.txt`, `ocr_proof_log.txt`, `tmp_val.txt` $\rightarrow$ `work/archive/memos/`
- `newplan architecture.txt` $\rightarrow$ `work/design/NEWPLAN-ARCHITECTURE-CHECKPOINTS.md` (formatted as clean markdown).

### D. Architectural Documents $\rightarrow$ `architecture/`
- `AGENT-COORDINATION-RUNBOOK-01.md` $\rightarrow$ `architecture/coordination/`
- `AGENT-DEPLOY-GOVERNANCE-PROMPT.md` $\rightarrow$ `architecture/governance/`
- `KILO-CLINE-ICLINE-TASK-DIRECTIVES-01.md` $\rightarrow$ `architecture/lanes/`
- `MASTER-ALL-AI-PIPELINE-DIRECTIVE-01.md` $\rightarrow$ `architecture/pipeline/`
- `MULTI-BRANCH-COORDINATED-EXECUTION-01.md` $\rightarrow$ `architecture/coordination/`

---

## 4. Execution Directives for Subagents & Autonomous Nodes

```markdown
### Implementation Prompt for Repository Clean-Up Task

You are tasked with executing Phase 1 of the Repository Clean-Up Plan.

#### Safety Invariants:
1. Use `git mv` for all relocations to preserve full Git blame and commit history.
2. Do NOT touch, rename, or move frozen production files:
   - `work/topics/history-1858/content/draft-r4.html`
   - `work/topics/history-1858/content/draft-r4-claims.yaml`
   - `history/book/16-advent-europeans-expansion-v2.html`
   - `AGENTS.md` and `tools/nodash.py`
3. After moving scripts to `tools/scripts/` and batch files to `scripts/windows/`, run:
   ```bash
   python tools/nodash.py
   git status --short
   ```
4. Verify that no broken relative path imports occur in existing test runners.
```
