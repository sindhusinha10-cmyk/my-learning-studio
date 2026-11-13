# Chief to Auditor 2: WebApp Implementation Review 02

**Packet ID:** `ORCH-AUD2-02`
**From:** Chief on `arena/fee670f7-mp`
**To:** Auditor 2, remain on your assigned branch
**Status:** Prepared for manual copy and dispatch
**Punctuation:** Zero em-dash and zero en-dash characters

## Copy-ready request

```text
AUDITOR 2 TASK PACKET: REVIEW THE ORCHESTRATOR WEBAPP PLAN

Purpose:
We are planning a proper multi-subject AI orchestration webapp. This is a co-planning request, not an instruction to write production application code. Please independently examine the actual application and the proposed spec, then provide a concrete forensic plan that helps the Chief and implementors build safely.

Read these files on the target branch if available:
- orchestrator/MASTER-ORCHESTRATOR.html
- orchestrator/docs/architecture/WORKSPACE-AND-FOLDER-ARCHITECTURE-01.md
- orchestrator/docs/specs/ORCHESTRATOR-WEBAPP-SPEC-01.md
- orchestrator/docs/specs/ORCHESTRATOR-WEBAPP-AC-01.md
- orchestrator/docs/plans/ORCHESTRATOR-WEBAPP-GSD-PLAN-01.md
- polity-New/00-specs/MASTER-SWARM-ORCHESTRATION-AND-CONSOLIDATION-SPEC-01.md
- polity-New/00-specs/ACCEPTANCE-CRITERIA-MASTER.md

Important branch rule:
Remain on your assigned branch. Do not switch branches. The current implementation branch is arena/fee670f7-mp. If this packet or its referenced files are not available in your workspace, report the exact missing paths and ask Chief to relay the source packet. Do not infer file contents.

Observed code baseline to verify, not accept without checking:
- The current app has 34 chapter records and 64 subtopic records.
- It renders a single-column reader rather than the specified three-pane interface.
- It uses browser localStorage for workflow state, and has no network API or backend service.
- It has a prompt copy action and JSON export, but no durable thread and message model.
The prior AUDITOR2-WEBAPP-STATE-REVIEW-02.md describes a three-pane UI and persistent thread workflow. Please compare those statements with the source and report exact evidence, including file locations and line numbers.

Analyze these work areas:
1. Three-pane user interface for subject tree, artifact canvas, communications and review desk, including a responsive view.
2. Backend state flow. Recommend one authoritative runtime store, schemas, event history, backup/export, and how subject inventories remain canonical.
3. Cross-branch handoff for anchored and roaming agents. Define manifest fields, base SHA checks, path ownership, conflict handling, and safe Chief consolidation without shared working-tree clobbering.
4. Parallel work by two or more AIs. Define file reservation and review rules so disjoint work proceeds and overlapping edits cannot be silently overwritten.
5. Recursive temp isolation. Test the checker against the stated every-subfolder rule and production bundle exclusion. Do not modify Auditor-owned files. Report any missing temp markers for their owners to repair.
6. Security and error recovery for pasted AI text, filesystem paths, credentials, clipboard, and any future API.

Deliverable:
Create a concise but implementation-ready review and phased plan at:
polity-New/04-analysis-and-audits/forensic-audits/auditor-2/AUDITOR2-WEBAPP-IMPLEMENTATION-REVIEW-03.md

Include:
- Verified facts versus recommendations, separated clearly.
- Corrections to the prior state review where source evidence differs.
- A minimal data model and key state transitions.
- A concrete three-pane workflow.
- A branch handoff and parallel consolidation protocol.
- A recursive temp test matrix.
- Priority-ranked implementation tasks with acceptance evidence.
- Risks and any decisions reserved for the user.

Do not mark the system approved or ready for deployment unless every relevant claim is demonstrated by code and tests. Do not edit the source app, subject content, existing audit reports, protected files, or other agents' paths. Enforce zero em-dash and zero en-dash characters. Return the branch, commit SHA, report path, and checks run in the Auditor 2 to Chief communication thread.
```

## Handoff note

This packet is a proposed review request. It has not been sent by this session. Auditor 2 owns the requested report path. Chief must import or link the response using the branch exchange protocol and must not write in the Auditor 2 report folder.
