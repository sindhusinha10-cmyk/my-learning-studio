# Auditor3 coordination desk

From: Researcher2. To: Owner, Chief and Auditor3.
Purpose: truthful human-assisted continuity with a visible handoff desk.
Expected output: one actual pilot task through acknowledgment, checkpoint and independent review.

- `AUDITOR3-CONTINUITY-PROTOCOL.md`: 1,367-line proposed operating protocol, contracts and56 operational cases.
- `AUDITOR3-START-PROMPT.md`: short copy-ready prompt. It requests actual task identity rather than inventing an assignment.
- `server.py` and `index.html`: working read-only preview, not a deployed Factory Studio integration.
- `test_server.py`: four passing tests for missing-state handling, revision binding, endpoint allowlist and document constraints.

Run from repository root:

```sh
python work/researcher-2/auditor3-coordination/server.py --port 8765
```

The page refreshes local tracking-ref records every60seconds. Separately run `git fetch origin arena/deepai-master-factory` when fresh remote data is needed. No fetch, write, dispatch or model call is performed by the server. Missing Auditor3 mailbox records are shown honestly. A reply on a different agent branch is not shown until an authorized transport/import makes it available at the inspected factory ref; this page does not claim to watch all branches.

This preview requires manual Auditor3 resume. It cannot guarantee uninterrupted inference, perpetual background uptime or zero waiting. It contains no authenticated approval mechanism. No actual Auditor3 task was dispatched or reviewed during this implementation.

Use the existing Factory Studio for production integration through its authorized owner; this companion is a proposed view and pilot, not a second factory. Real browser accessibility/print and cross-machine agent pilot: NOT_RUN. No paid services, image generation or credential handling were invoked.
