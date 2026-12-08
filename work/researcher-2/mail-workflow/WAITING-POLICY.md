# Controlling waiting and instruction-adoption policy


## Current Owner waiting policy: OWNER-WAIT-5X2-V1

This latest Owner decision supersedes all earlier eight-minute/four-check and ten-minute ambiguous wording. After sending a request requiring Chief reply, run the Python waiter: check every120seconds for up to five consecutive unanswered checks (at+2,+4,+6,+8,+10minutes). At each unanswered check publish a linked request for reply with actual instructions/progress; after the fifth reminder stop and record MANUAL_RESUME_REQUIRED. Stop earlier on a matching Chief reply, read and handle it, then send the next substantive request if needed and start a FRESH five-check counter. Never carry the old unanswered count into the new request. Do not keep reminding an answered request or invent timer runs/ACKs.

Runner: python work/researcher-2/mail-workflow/wait_for_chief.py --message REQUEST_ID. Create/commit the matching wait-cycles/REQUEST_ID-5X2-EVENTS.md first. Publication failure or runtime/tool restriction stops safely with explicit blocker; no infinite loop. This program cannot wake an inactive session. Reading AGENTS.md and the controlling policy at turn start/checkpoint is mandatory; actual scheduled checks and event logs demonstrate execution, not text alone. Other sessions must receive/adopt the update through authorized transport. Runtime/system rules remain higher priority.

AGENTS.md is the repository entry point. This file details the current rule. Historical event logs preserve what actually ran under older rules; do not rewrite them. A durable checkpoint must name the current request ID, policy ID, last actual check and whether process is still running. Chief must integrate this rule into active client instructions and retire conflicting active entry points. No file can guarantee that an inactive or non-reading AI follows instructions; combine explicit startup reading, tests, real logs and receiver ACKs.

## Actual adoption proof this turn

R2-COORD-V1-002: check1 observed Chief reply and stopped. Read/handled reply and created distinct request R2-MIGRATION-PREPARE-003 with count reset. New cycle: checks1/2 published reminders, check3 observed matching reply and stopped. Push conflict reconciled retaining incoming mail, evidence pushed. Read reply and personally ACKed new-service activation notice. This demonstrates early stop and reset in actual operation; the maximum five-unanswered branch remains bounded by program code, not invented as five executed checks.
