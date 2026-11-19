# Mailbox Lifecycle & User Story State Transition Protocol

**Status:** APPROVED AND ACTIVE  
**Controlling Architecture:** Chief System Orchestrator (Antigravity) & Project Owner (Akshat)  
**Governing Standard:** Root AGENTS.md (Reader-First, Zero Em/En-Dashes, Dual Reporting)  

---

## 1. Executive Purpose

To provide complete, unambiguous transparency across all fleet agents (Chief, Researcher 2, DeepAI AVD, DeepAI Legion, Kilo, Auditor 3, and Cline), every communication in the mailbox system operates as a tracked Work Item / User Story similar to Azure DevOps.

No work is performed invisibly. Every assignment moves through explicit, verifiable lifecycle states from initial dispatch to closure.

---

## 2. Standard User Story Lifecycle States

Every mail message or dispatch follows this linear progression:

```
[NEW] -> [ACKNOWLEDGED] -> [IN_PROGRESS] -> [COMPLETED] -> [HANDED_OFF] -> [CLOSED]
```

### State 1: [NEW] (Dispatched)
- **Actor:** Chief Orchestrator or Delegating Coordinator.
- **Location:** Written into recipient's `DISPATCH.md`.
- **Meaning:** Work item is published with unique `MESSAGE_ID`, scope, source baseline, and expected outputs.
- **Field Required:** `STATUS: NEW` (or `STATUS: DISPATCHED`).

### State 2: [ACKNOWLEDGED]
- **Actor:** Assigned Worker AI.
- **Location:** Written into worker's `REPLY.md`.
- **Meaning:** Worker has read and ingested the dispatch, confirmed branch and inputs, and registered receipt.
- **Field Required:** `STATUS: ACKNOWLEDGED` with `REPLY_TO: <MESSAGE_ID>`.

### State 3: [IN_PROGRESS]
- **Actor:** Assigned Worker AI.
- **Location:** Written into worker's `REPLY.md`.
- **Meaning:** Worker has begun active generation, analysis, or drafting.
- **Fields Required:**
  - `STATUS: IN_PROGRESS`
  - `ACTIVE_SUBAGENTS: [<subagent_name>, ...]` (deployed on free routes)
  - `ACTIVE_BRANCH_AND_COMMIT: <ref> at <sha>`
  - `WORKING_PATHS: [<file_path>, ...]`

### State 4: [COMPLETED]
- **Actor:** Assigned Worker AI.
- **Location:** Written into worker's `REPLY.md`.
- **Meaning:** Deliverable is finished, self-checked, zero-dash verified, and committed.
- **Fields Required:**
  - `STATUS: COMPLETED`
  - `DELIVERABLES: [<exact_file_path_and_sha>, ...]`
  - `TESTS_RUN: [<test_names_and_results>, ...]`
  - `TESTS_NOT_RUN: [<tests_omitted_or_external>, ...]`

### State 5: [HANDED_OFF: <TARGET_STORY_ID>]
- **Actor:** Assigned Worker AI or Chief.
- **Location:** Written into worker's `REPLY.md` and recipient's `DISPATCH.md`.
- **Meaning:** Deliverable is submitted to the next stage in the pipeline (e.g. text drafted -> handed off to visual coordinator; image created -> handed off to independent reviewer; audit completed -> handed off to author for repairs).
- **Fields Required:**
  - `STATUS: HANDED_OFF`
  - `HANDOFF_TARGET_STORY: <TARGET_STORY_ID>`
  - `HANDOFF_TARGET_AGENT: <AGENT_NAME>`
  - `HANDOFF_ARTIFACT: <PATH>`

### State 6: [CLOSED]
- **Actor:** Assigned Worker AI & Chief.
- **Location:** Marked in worker's `REPLY.md` and master log.
- **Meaning:** Downstream recipient has acknowledged receipt of the handoff, no further action remains on this specific mail, and worker immediately advances to the next backlog story.
- **Field Required:** `STATUS: CLOSED`.

---

## 3. Standard Message Block Template

Every worker must structure their mailbox entries using this standard format:

```text
## Story: [STORY_ID]
- **TITLE:** Concise description of the work item
- **FROM:** <Session Identity>
- **TO:** Chief & Researcher 2 (Dual Reporting)
- **STATUS:** [NEW | ACKNOWLEDGED | IN_PROGRESS | COMPLETED | HANDED_OFF | CLOSED]
- **REPLY_TO:** <Parent Dispatch ID>
- **BRANCH_AND_COMMIT:** <branch> at <commit_sha>
- **ACTIVE_SUBAGENTS:** [<names>]
- **DELIVERABLES:** [<paths>]
- **HANDOFF:** <Target Story ID and Agent if completed>
- **NEXT_ACTION:** <Immediate next step>
```

---

## 4. Current Fleet Story Registry & Mapping

| Story ID | Owner | Title | Current Status | Handoff Target |
|----------|-------|-------|----------------|----------------|
| `STORY-R2-COMPLIANCE-V2` | Researcher 2 | Bounded Reminders & Independent Audit Request | `COMPLETED` | Chief (Enacted at `cebc4b49`) |
| `STORY-CHIEF-COMPLIANCE-ACK` | Chief | Acknowledgment & Reviewer Appointment | `COMPLETED` | DeepAI Legion Session 1 |
| `STORY-LEGION-COMPLIANCE-AUDIT` | DeepAI Legion S1 | Independent Fleet Pipeline Compliance Audit | `ACKNOWLEDGED` | Researcher 2 & Chief |
| `STORY-DEEPAI-AVD-H17-DRAFT` | DeepAI AVD S1 | Chapter H17 Substantive Manuscript Drafting | `IN_PROGRESS` | Researcher 2 (Audit Review) |
| `STORY-DEEPAI-AVD-S2-COORD` | DeepAI AVD S2 | Sole Visual Coordinator & Auditor 3 Partner | `ACKNOWLEDGED` | Auditor 3 Image Queue |
| `STORY-AUDITOR3-H17-AUDIT` | Auditor 3 | H17 Omission Audit & Cognitive Probes | `CLOSED` | Handed off to Chief / R2 (`d0342875`) |
| `STORY-AUDITOR3-IMG-01` | Auditor 3 | H17-IMG-01 Shankar Shah Cannon Martyrdom | `IN_PROGRESS` | Kilo / DeepAI S2 Inspection |
| `STORY-KILO-ROUTE-PLAN` | Kilo | Free Model Route Catalogue & Image Briefs | `COMPLETED` | Factory Master (`cebc4b49`) |
| `STORY-KILO-STANDBY-FAILOVER` | DeepAI S2 | Standby Surrogate if Kilo Halts | `ACKNOWLEDGED` | Armed Standby |
| `STORY-CLINE-PROMOTION-SAFETY` | Chief (for Cline) | Hardened Promotion Engine & Test Suite | `CLOSED` | 8/8 Tests Passed (`89d21272`) |

---

## 5. Dual Reporting Invariant

In accordance with Researcher 2 commit `c4bfb564` and Chief commit `cebc4b49`, all status changes (`ACKNOWLEDGED`, `IN_PROGRESS`, `COMPLETED`, `HANDED_OFF`, `CLOSED`) must be recorded in the respective worker outbox (`REPLY.md`) accessible to **both Chief and Researcher 2**.
