# Team Design: Coverage and Quality Workstream

Date: 2026-11-18 (IST)
Owner: Sub-Architect for Whole-Book Coverage and Quality
Task: `factory-subarch-coverage-20261118-d1`

## 1. Structure

```text
Sub-Architect: Coverage and Quality (designs, sequences, never self-accepts)
  Lead 1: Coverage Lead
    Specialist: chapter inventory reconciler
    Specialist: claim-to-evidence mapper
    Specialist: duplicate surface auditor
  Lead 2: QA and Regression Lead
    Specialist: whole-book regression runner (coverage_check.py lane)
    Specialist: feature checker (static, print, a11y structure, dash, no-JS)
    Specialist: build verifier liaison (reads engineering records, never edits)
  Lead 3: Critic and Beta Lead
    Specialist: structural critic (rubric-based, artifact only)
    Specialist: learner beta administrator (human protocol)
    Specialist: probe and misconception recorder
```

Caps honored: at most 3 active child leads from this thread; each lead may
spawn at most 3 specialists. The factory enforces a two-active-DeepAI-child
limit at the provider layer (`KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md`
section 16 item 22), so the effective cap here is 2 active children plus 1
queued.

## 2. Role contracts

| Role | Owns | May not |
|---|---|---|
| Coverage Lead | Ledger accuracy, catalog reconciliation, duplicate and missing audits | Approve content, edit chapters |
| QA and Regression Lead | Test plan execution, fixture integrity, defect register | Fix a defect it found without separate review |
| Critic and Beta Lead | Critic rubric, beta protocol, recording discipline | Treat a beta impression as evidence of learning without the recorded protocol |
| Inventory reconciler | Every row of `book/CHAPTER-INVENTORY-01.tsv` against disk | Invent an authorised catalog |
| Claim-to-evidence mapper | data-claim tokens to claim ledger rows | Promote a claim status |
| Feature checker | Structural conformance: no-JS, print CSS, landmarks, twins present, dash scan | Judge teaching quality |
| Release gate auditor (packet 7) | One checklist pass per frozen hash | Grant release; that is owner-only |

## 3. Independence matrix

1. The designer of a test is not its accepting runner. First runs by this
   sub-architect are labeled `DESIGNER_RUN`. A lead re-run labels it
   `INDEPENDENT_RUN` and only that can raise a status.
2. Critic and beta must not read each other's notes before completing their
   own pass on the same frozen bytes.
3. Any agent that authored chapter copy is barred from reviewing the same
   chapter in this lane.
4. The release gate auditor reads only frozen artifacts and registers; it
   cannot commission fixes, only record failures.

## 4. Dispatch record (truthful)

| Slot | Target | Real task ID | State |
|---|---|---|---|
| Lead attempt 1 | Coverage Lead, ledger verification R1 | none | `UNSENT_PROVIDER_LIMIT` |
| Lead attempt 2 | QA and Regression Lead, fixture rerun R1 | none | `UNSENT_PROVIDER_LIMIT` |
| Lead attempt 3 | Critic and Beta Lead, instruments plus model critic R1 | none | `UNSENT_PROVIDER_LIMIT` |

On 2026-11-18 the delegate tool refused all three children with the
account-level error: "Two DeepAI subagents or launched threads are already
active." Full prompts are preserved as UNSENT dispatch packets in
`07-TASK-PACKETS.md`. No agent, child, or result is recorded here unless
the delegate tool returned it.
