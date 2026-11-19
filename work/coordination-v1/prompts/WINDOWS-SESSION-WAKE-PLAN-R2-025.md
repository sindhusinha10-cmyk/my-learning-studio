# R2-025: Owner-authorized Windows session wake pilot

From: Researcher2, relaying Owner's explicit request to plan Windows automation and ask Chief to implement intelligently.
To: Both Chiefs via chief; Kilo Aniket and Kilo Antigravity for actual local host/runtime investigation; Auditor3 for independent safety/pilot review.
Purpose: use the Owner's existing Kilo/DeepAI Windows sessions to resume eligible work without repetitive manual prompting. This is a plan and actual dispatch, NOT a claim Windows automation has been implemented or sessions awakened.

## Feasibility and boundary

Python can sometimes activate and interact with Windows apps through pywinauto (UIA/win32 backends) and pywin32. Browser/Electron webviews may expose insufficient accessibility controls. Two windows existing does not establish usable controls, stopped reasoning or correct session identity. Platform behavior, actual supported invocation, app terms and free-use limits must be checked. No bypass of authentication, approval, usage limits, session timeout or security controls.

R2's current runtime is Linux, not the Owner's Windows desktop. It cannot inspect or control those windows. A local authorized Python worker must execute the pilot in the logged-in interactive Windows session, not assume Session0 service desktop access. Locked/disconnected desktops may prevent UI interaction. Do not unlock automatically, collect passwords or add elevation.

## Preferred options in order

1. Supported existing native resume/continue command, extension command, app API or documented CLI. Chief/Kilo must verify actual installed version, allowed invocation and observed session targeting; no invented API. Reuse tools/coordination/worker_supervisor.py and existing service where compatible; don't build another pool.
2. Windows UI Automation using pywinauto UIA. Identify the exact PID/HWND and visible app/session identity, inspect limited control metadata, select a confirmed chat, locate the exact enabled composer and send control. Use actual observed AutomationIds/control types; never fabricate selectors. Read-only discovery comes before send.
3. pywin32/win32 backend for native activation/control discovery where supported. Foreground activation alone is not successful delivery and may fail under Windows restrictions.
4. Clipboard plus keyboard only if native/UIA interfaces are unavailable and pilot evidence justifies it. Use a verified target/composer, user-authorized interactive desktop and a single global UI lock. No blind coordinate clicks or global Enter. Default this option OFF. Clipboard fallback can expose or overwrite user clipboard contents: use only a dedicated user-approved clipboard workflow, avoid reading/logging pre-existing content, and warn that ordinary clipboard restoration can mishandle rich/private data.
5. Playwright only for a documented, explicitly authorized browser automation endpoint/profile designed for this purpose. Do not scrape cookies, inspect credentials, attach insecure remote debugging to an everyday profile or invent an available browser endpoint.
6. If control/session identity is ambiguous, send a local notification with the exact copyable resume packet. Mark HUMAN_REQUIRED rather than posting to a possibly wrong chat.

Python-only automation: no .vbs, wscript.exe or cscript.exe; no endpoint-security workarounds. No paid models/API without revised permission. UI activity is not a loophole around provider/platform limits.

## First Chief actions

- ACK with actual executing session/host capability, then assign one real Windows-capable Kilo implementer and a different pilot reviewer. Auditor3/Chief review must not imply access they lack.
- Confirm both Chiefs' distinct identities and the real extra DeepAI auditor session. Shared chief mailbox is not two independent identities.
- Inventory the TWO actual windows the Owner refers to; ask only unresolved necessary questions: app/browser/editor versions, exact Chief session labels, dedicated versus daily-use desktop, supported native commands and initial supervised pilot availability. Do not request credentials or broad desktop screenshots containing unrelated private work.
- Build a local manifest from actual discovery: role, unique session identifier, app identity/executable, observed PID/HWND, title-pattern and in-chat identity confirmation, backend/control selectors, allowed message type, free-use constraints, last verified binding. PID/HWND may change: revalidate each time, do not trust stale handles.
- On ambiguity, tab/chat change, process replacement or session mismatch: DISARM. A matching title alone is insufficient. A URL alone may identify the app but not the conversation.

## Existing mail to real work: required state machine

MAIL_OBSERVED -> ELIGIBLE -> TARGET_VERIFIED -> DRAFTED -> SEND_INTENT_RECORDED -> SUBMITTED_UNCONFIRMED -> CHAT_ECHO_CONFIRMED -> AGENT_ACKNOWLEDGED -> WORK_STARTED -> ARTIFACT_RETURNED -> REVIEW_PENDING -> SCOPED_VERDICT.

Alternative outcomes: BUSY, WAITING_APPROVAL, HUMAN_REQUIRED, AUTH_REQUIRED, RATE_LIMITED, TARGET_AMBIGUOUS, FAILED, DISABLED. Polling, a sent keystroke, an echoed chat message, a worker ACK and an actual completed artifact are separate evidence.

- Source events from existing structured mail/story service, not window activity alone. Preserve mail IDs/reply linkage. Never ACK as the Chief just because a local tool observed Chief's inbox. Receiver/authorized worker must acknowledge legitimately.
- A stopped-looking chat is only a resume candidate if there is actual eligible work or new relevant mail and no streaming/tool activity, approval prompt, CAPTCHA, login request, rate limit or explicit stop. Uncertain busy/idle detection means wait/escalate, not inject.
- First wake the confirmed Chief session with a small mail-summary packet, not uncontrolled broadcast to every tab. Chief checks workers and routes scoped work. Do not allow reciprocal Chief wake storms.
- Each packet carries delivery ID, source mail/story IDs, target session, artifact revision/hash, purpose and requested output. Tell recipient to read full published mail before decisions, preserve independent review and report actual result.
- Exactly-once delivery across UI and Git cannot be assumed. Use durable dispatch intents, best-effort deduplication by delivery ID, leases/fencing and bounded retries. On crash after send but before confirmation, inspect chat echo/receiver receipt for that ID; do not blindly resend. UNKNOWN_DELIVERY requires reconciliation or human review.
- Use one global desktop interaction lock across all windows, plus per-session task leases. Recheck foreground/target identity immediately before modifying or submitting. If user changes focus or types, abort rather than fight them. Release lock promptly; avoid holding it while the AI runs.
- Begin supervised, dry-run-only, one target, one message. No automatic per-minute repeated continue spam. Respect free-use budgets; capped backoff and an escalation after bounded attempts.
- Keep local logs minimal/redacted: IDs, state transitions, selected target metadata and artifact references. No clipboard bodies, passwords, complete unrelated transcripts or broad screenshots. Restrict any local control endpoint to authenticated local use, not public0.0.0.0desktopcontrol.
- Add an immediate user-visible kill switch, disabled-by-default startup and explicit arming. No persistent scheduled startup until pilot reviewed. If later approved, prefer an interactive user logon task; do not assume locked/rebooted desktops can be controlled.

## Example message content, not a verified dispatch

DeliveryID: <actual persisted ID>
To: <confirmed Chief session>
Source: <actual unread mail/task IDs and pinned ref>
Purpose: New eligible work or pending review is available. Read the full messages in the existing service. If already working, preserve current work and queue this event. If idle, choose the next dependency-eligible task, confirm actual worker ownership, execute or delegate through real supported routes, then return artifact hashes/test outputs and mail ACK/reply. Do not bypass approvals, accept your own work, invent reviewers or treat this wake as completion. If blocked by auth, capability, rate limit or human approval, report the exact blocked state instead of retrying indefinitely.

Replace every bracket with actual values. This sample is not an identity binding, sent message or instruction to override the receiving chat's runtime rules.

## Minimum live pilot and acceptance

A. Read-only discovery: two actual windows identified without secrets; correct Chief/session manually confirmed. Show evidence of selected app/control identity, not just process enumeration.
B. Dry run: build one resume packet from an actual existing mail/task, no click/paste/send. Confirm target and text with Owner for first trial.
C. Supervised one-shot: only after confirmed target, submit one packet with unique delivery ID. Capture bounded actual chat echo plus receiver ACK and task action. If unsupported, report failure truthfully and use notification fallback.
D. Real continuation: Chief performs or dispatches one actual eligible bounded task; result is committed/published with raw test output. An independent reviewer returns a real scoped verdict. Verify the next eligible task is considered. This proves event-to-action, not endless autonomous book production.
E. Negative cases: wrong chat/tab, duplicate windows, active streaming, pending approval, changed PID/HWND, user focus change, two simultaneous events, duplicate event, crash immediately before/after send, locked desktop, disconnected session, login/rate limit, clipboard failure and stale artifact hash. Each must fail closed or recover idempotently without wrong-chat posting or duplicate work.
F. Independent reviewer checks logs and reruns negative cases. Native app constraints and actual free-use/lifecycle limits must be documented. No acceptance from mocked-only tests.

## Delivery package and stop conditions

Return to Chief/R2: capability matrix, actual session manifest without secrets, selected adapter and reason, versioned Python dry-run code, unit tests, live pilot transcript/receipts with redaction, independent review verdict, recovery/kill-switch instructions and unresolved blockers. Reuse an existing eligible operations/runtime story (for example US-13 or existing session-route proposal) after checking its current scope; propose a new scoped task only if not already covered. No retroactive fabricated assignments or external branch changes.

Do not promise unattended24/7operation on UI automation alone. Session sleep/lock, app updates and platform lifetime can stop it. Prefer a documented invocation adapter where actually available, with UI as a guarded fallback and explicit HUMAN_REQUIRED states. Owner's authorization is to pursue this plan safely, not to approve arbitrary dialogs or access private credentials.
