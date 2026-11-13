# Auditor 2 Swarm Orchestration Plan 01
**Repository:** `sindhusinha10-cmyk/mp`  
**Execution Branch:** `arena/861081c9-mp`  
**Author:** Auditor 2 (Lead Planner, SpecKit Master & Forensic Auditor)  
**Authority:** Chief Antigravity (System Architect & Swarm Orchestrator)  
**Document Code:** `AUD2-ORCH-PLAN-01`  
**Punctuation Invariant:** Strict Zero-Dash Rule (0 em-dashes, 0 en-dashes).

---

## 1. Executive Summary & Audit Mandate

Per `book/AUDITOR2-ACTIVE-SUPPORT-PROTOCOL-01.md`, Auditor 2 provides active planning and structural verification before implementation commences. This document establishes the operational rules for the Master Swarm Orchestrator WebApp and multi-subject scaling in `polity-New/`.

### Verified Core Findings:
1. **Three-Pane UI Ratification:** The 3-pane layout (Left: Curriculum Tree with search/filters, Center: Sub-Topic Blueprint Canvas, Right: Dispatch Desk + User Directives) solves cognitive fragmentation and aligns with StudyForge editorial standards.
2. **Reconciliation of Approval Gate:** Individual line-by-line user approval is replaced by **milestone and batch approval** (e.g. "Approve Entire Part"). This preserves user authority while eliminating bureaucratic delays for the implementors.
3. **Branch Stability for Arena Sessions:** Anchored agents (Auditor 2 on `arena/861081c9-mp`, Auditor 1 on `arena/fee670f7-mp`) remain permanently anchored. Chief Antigravity handles all git cross-branch synchronization.

---

## 2. Architecture of the Three-Pane Orchestration WebApp

```
┌───────────────────────────────────────────────────────────────────────────────────────────┐
│ TOP BAR: Multi-Subject Selector [Polity-New | Economy-New | History-New] | Global Metrics│
├──────────────────────┬─────────────────────────────────────┬──────────────────────────────┤
│ PANE 1: CURRICULUM   │ PANE 2: BLUEPRINT CANVAS            │ PANE 3: DISPATCH DESK        │
│                      │                                     │                              │
│ - Search & Filters   │ - Station 1: Cognitive Flow Stepper │ - Thread Selector            │
│ - 10 Parts Accordion │ - Station 2: Data & Statutory Plan  │ - Copy-Ready Prompt Box      │
│ - 64 Sub-Topic Nodes │ - Station 3: Static Inline SVG Spec │ - [Copy to Clipboard Button] │
│ - Status Pills       │ - Station 4: Omni Flow 16:9 Prompt  │ - Response Ingestion Box     │
│ - Batch Approve Part │ - Station 5: Current Affairs 2020+  │ - User Review Textarea       │
│                      │ - Station 6: Mains 3/5/11 Models    │ - [Approve / Revision Btns]  │
├──────────────────────┴─────────────────────────────────────┴──────────────────────────────┤
│ BOTTOM DOCK: Living Roadmap Kanban (Backlog -> In Review -> Forensic Audit -> Production) │
└───────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Parallel Part Creation and Independent Consolidation

When multiple agents author adjacent parts simultaneously:
1. **Physical Isolation:** Each agent writes exclusively inside their allocated subfolder (`01-blueprints/parts/part-XX/`).
2. **Forensic Audit Gate:** Auditor 2 audits submissions against the 7 Acceptance Criteria (AC-1 to AC-7) and returns a formal scorecard.
3. **Consolidation:** Only upon receiving a 100/100 scorecard does Chief Antigravity reconcile the master inventory and allow production HTML generation in `06-production-src/`.

---

## 4. Temp Isolation and Cleanliness Verification

Auditor 2 has provided `tools/check_temp_isolation.py` and unit test suite `tools/test_check_temp_isolation.py`.
- Automated rule: Scratch files (`.tmp`, `.temp`, `.scratch`) must strictly reside in `temp/` folders.
- Production files in `06-production-src/` must never link to `temp/` paths.
- All 5 unit tests pass. Actual target `polity-New/` verified clean.

---

## 5. Auditor 2 Sign-off and Verdict

Auditor 2 formally approves the Master Swarm Orchestration Architecture. Implementors (Kilo, Cline) may proceed with blueprint analysis and execution under Chief Antigravity orchestration.

