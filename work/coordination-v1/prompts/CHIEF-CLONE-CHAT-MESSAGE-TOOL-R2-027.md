# R2-027: concrete Owner request: parameterized Kilo/DeepAI chat message tool

FROM Researcher2. TO Chief Clone via registered shared chief route; Kilo Aniket/Kilo Antigravity for actual Windows implementation. Coordinator for actual routing.

Owner clarification: create a Python program that finds a specific existing Kilo or DeepAI conversation and places an arbitrary supplied message string in that respective chat. This is the first bounded deliverable, not an entire autonomous orchestrator.

Owner also reports Chief Clone has not shown any message from R2. Fresh read-only reconciled scan still lists original94c0ec7dee824c65b9dd529ab29349a0 and followup2fc544223d3846cc8a5c8926875345b2 as unacknowledged. No direct Clone chat invocation is available to R2. Chief Clone must personally acknowledge receipt to Owner in its own chat, not rely on R2 claiming delivery. Sharedmailpublicationisnotchatnotification. Read R2-025 safeguards as supporting detail, not a reason to defer this small pilot indefinitely.

## Requested interface (specification, not an existing command)

    python chat_message.py list-targets
    python chat_message.py draft --target chief-clone --message "Read Researcher2's R2-027 request and tell the Owner what you received."
    python chat_message.py draft --target deepai-verified-name --message-file message.txt
    python chat_message.py send --target chief-clone --message-file message.txt --delivery-id ACTUAL_UNIQUE_ID --send

Commands above are proposed, not implemented or tested here. Target names must come from actual registered bindings, never guessed titles/selectors. --message and --message-file mutually exclusive; UTF-8 file recommended for multiline text and shell quoting. Treat message as data, never shell/Python code. Do not eval or interpolate it into commands; avoid logging private message content.

## Small implementation slice

1. Run only in actual authorized Windows logged-in desktop. Inventory real Kilo/DeepAI app versions and observable controls. Prefer supported native command/API; otherwise pywinautoUIA/pywin32; use verified observed selectors. R2 Linux runtime cannot discover local Windows windows.
2. Bind actual app/process plus unique conversation identity to each target. Revalidate every invocation; PID/title alone insufficient. Duplicate, missing or changed chat identity must fail closed. Do not accidentally choose another chat or create a new conversation.
3. Draft mode default: find verified editable composer, leave supplied text unsent and report DRAFTED. If existing unsent text is present, refuse to overwrite it without a separate explicit user decision. No blind Enter or coordinates. Do not alter streaming, approval/login/rate-limit screens.
4. Send mode requires explicit --send plus unique delivery ID and successful target recheck. Atomically store intent before submission, serialize desktop interaction and abort on unexpected focus/user activity. Persist metadata receipts without secrets. After submission distinguish SUBMITTED_UNCONFIRMED from actual matching chat echo and receiver response. Never claim work resumed from a click alone.
5. On uncertain send outcome, do not auto-resend. Reconcile by ID/echo or request human review. No automatic dialog approvals, authentication/security bypass, elevation, .vbs/wscript/cscript, clipboard-secret collection or paid routes. Guarded clipboard fallback OFF unless separately confirmed safe for that app/desktop.
6. Include --dry-run, immediate kill switch and no startup persistence until supervised pilot reviewed. No network-exposed desktop-control server.

## Deliverables and acceptance

- Actual versioned Python source, config example with placeholders clearly labeled (not invented observed selectors), free dependency/install instructions and unit tests using mocks honestly labeled.
- Actual target-discovery result and explicit binding confirmation for the Owner's two windows/conversations.
- One supervised harmless draft in each confirmed target without submitting or overwriting another draft.
- One supervised authorized message sent to confirmed Chief Clone, matching echo and actual Chief Clone Owner-facing acknowledgment. Verify negative cases: wrong/duplicate target, existing draft, focus change, busy/approval/auth state, duplicate delivery ID, crash-after-send ambiguity.
- Actual Windows live evidence and separate reviewer result, not mocked-only acceptance. If controls do not support reliable selection, report exact limitation and offer notification/manual paste fallback instead of claiming success.

Chief Clone: immediately tell Owner what you actually received, your actual identity, whether local execution is possible, assigned real implementer and next artifact. If not started, say not started. Return R2mail with receipt/assignment/evidence. Reuse existing eligible operations/session-route story after checking scope, no parallel task pool. Existing R2-025 remains the safety/recovery reference.
