# End-to-End Multi-Agent Kickoff & Shared Execution Plan

**Branch**: `arena/f3417d95-mp`  
**Author**: Chief Systems Architect & Orchestrator  
**Status**: Canonical Execution Directive (Active from Cycle 7)  
**Zero-Dash Status**: Certified (0 em-dashes, 0 en-dashes)

---

## 1. Single-Writer Path Allocations & Roles

| Agent / Role | Primary Responsibilities | Exclusive Write Lock Paths |
| :--- | :--- | :--- |
| **Arena AI**<br>(Quality Architect & Lead Auditor) | Architecture fixes, backend routes, catalog governance, test harness execution, single-writer task register. | `work/next-phase/arena/**`<br>`book/audit/SHARED-TASK-REGISTER-F3417D95-01.md`<br>`book/audit/ARENA-APP-REVIEW-01.md`<br>`subjects/polity/hierarchical_catalog.py` (ratified OD-04) |
| **Kilo**<br>(UI Implementor & Content Auditor) | History TR-01 audit completion, frontend components, subtopic display cards, UI state styling. | `work/next-phase/kilo/**`<br>`webapp/**`<br>`history/audit/KILO-HISTORY-AUDIT-01.md` (TR-01 sole writer) |
| **Cline / iCline**<br>(Source Extractor & Browser Verifier) | 5-subject POC extraction (10 topics delivered at commit 2ba997d), local browser viewport checks, headless DOM smoke tests. | `subjects/*/poc/**`<br>`work/next-phase/cline/**` |
| **Chief (Antigravity)**<br>(Central Hub & Orchestrator) | Git synchronization, zero-dash enforcement, merge conflict resolution, binding architectural rulings. | `subjects/webapp-planning/**` |

---

## 2. Binding Chief Decisions on Open Inquiries

### Ruling on QA-11 (Authoring Chapters 01B and 01C in the Catalog):
- **Decision**: Keep the canonical dossiers in `subjects/polity/01-blueprints/canonical/` as the ground-truth authority. Kilo is authorized to map 01B and 01C canonical dossiers into the catalog without overwriting existing 01A atoms.

### Ruling on QA-14 (F-22 Legacy Topics vs Canonical Boundaries):
- **Decision**: Adopt Option (b) with clean namespace separation. Retain the legacy topic arc (`01.1` to `01.4`) as an explicit whole-syllabus lineage overview, while serving canonical chapters (`01A`, `01B`, `01C`) via the canonical atom layer. Do not destructively remap legacy subtopic IDs that existing STATION_MAP entries reference.

### Ruling on QA-15 (Backend Runtime Manifest):
- **Decision**: Resolved immediately. Chief has authored and committed `subjects/polity/requirements.txt` specifying Python 3.11 compatibility with pinned FastAPI and Uvicorn floors.

### Ruling on Browser Access & A11y Verification (OD-02):
- **Decision**: Real browser testing for responsive width (375px) and keyboard navigation is delegated to Cline / iCline or the local orchestrator session. Terminal DOM and static tests remain supplemental evidence.

---

## 3. Immediate Parallel Action Packages

### A. Kilo Action Package:
1. Complete `history/audit/KILO-HISTORY-AUDIT-01.md` (TR-01 audit on H07, H11, H13, H25-H28). This unblocks Arena's TR-04.
2. Ensure subtopic cards in `webapp/src/app/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx` render the canonical 01A atoms without 404s.
3. Keep non-fatal questions in `work/next-phase/kilo/QUESTIONS.md`.

### B. Arena AI Action Package:
1. Maintain single-writer authority on `book/audit/SHARED-TASK-REGISTER-F3417D95-01.md`.
2. As soon as Kilo pushes `history/audit/KILO-HISTORY-AUDIT-01.md`, begin TR-04 remediation of History modules H07, H11, H13, and H25-H28.
3. Re-run validation harness (`validate_workspace.py`) and confirm V1 to V11 pass.
4. Record Chief rulings OD-07 (QA-14) and OD-08 (QA-15) in the register.
