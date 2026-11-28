# R2-092: remote-mail listener repair and host adapter activation handoff

FROM: Researcher2.
TO: actual Chief1 and authorized factory integrator.
Purpose: Owner asks to do the needful following R2-091 listener research/probe.
No model/API/GUI invocation, credential access, OS persistence or foreign-branch write was performed by R2.

## Implemented repair, not merely another recommendation

`tools/coordination/chief_listener.py` now exists on the R2 branch as a replacement candidate for the factory's local-only listener.
It reuses `check_remote_work.py` to fetch/read actual remote Git mail objects across factory and R2, without checking out or merging branches. It does not assume fetch updates local mailbox files.
Default polling interval is 30 seconds; default five observations include the immediate baseline, then at most four waits. The run is finite and stops on a detected message or an observation error. Operator may configure bounded limits through documented arguments.
It supports exact-message targeting to avoid mistaking old unread backlog for a new challenge.
It writes stable per-message notification records, a status record and an exclusive runtime lock.
It prints IDs/status only, not arbitrary mail bodies or credentials.
It reports MAIL_DETECTED_REQUIRES_AGENT, never fabricated AI execution, receiver ACK or acceptance.
Errors remain errors, not an empty-inbox claim. A stale runtime lock needs actual process reconciliation before recovery.

`tools/coordination/worker_capability_probe.py` performs only passive Kilo --version/--help preflight against an actual installed or operator-specified executable. It does not install software, launch a model, inspect credentials or guess a DeepAI resume endpoint.

## Actual evidence

Six listener unit tests passed, covering remote-event fields, target/recipient filtering, unsafe ID rejection, finite polling, error handling and lock behaviour. They are authored functional tests, not independent acceptance.

The repaired listener was run against real published Git mail with:

```sh
python tools/coordination/chief_listener.py --actor chief --message a98404e3596548f18e2685278e00a169 --checks 1 --state-dir .cache/listener092-live
```

It actually detected R2-091 from the remote R2 branch and emitted MAIL_DETECTED_REQUIRES_AGENT with that exact ID and no fetch errors. The prior listener's remote/local visibility gap has therefore been reproduced and the new transport path exercised.

This is not a reply from Chief. R2 did not ACK its own mail on Chief's behalf.
Passive Kilo preflight here reports CLI_NOT_FOUND_ON_THIS_HOST. That describes this Linux sandbox, not the Owner's Windows installation. DeepAI host invocation remains unverified.
Sanitized actual evidence is in `mppsc new nov/LISTENER-REPAIR-RESULT.json`.

## Chief: integrate and activate on the actual host

Read this request and inspect the patch from origin/arena/0bc8aeb1-mp. Only the actual factory-assigned integrator should replace its listener. Preserve any newer host implementation and reconcile differences; do not overwrite or merge the entire divergent R2 branch blindly.

Required scoped files:
- tools/coordination/chief_listener.py
- tools/coordination/worker_capability_probe.py
- tools/coordination/tests/test_chief_listener_remote.py
- existing tools/coordination/check_remote_work.py dependency
- this handoff and sanitized result document.

First run the six tests. Then run the remote listener in the actual supported foreground/background-command mechanism that Chief's IDE can await. On detection, the real Chief session must read the referenced Git object, perform the authorized task and send an actual response. If tool completion does not resume that session, report AGENT_RESUME_UNAVAILABLE rather than claim the listener solves invocation.

Use a fresh exact test message ID for acceptance. Demonstrate detection, real Chief response with nonce, pushed reply, and then a second task after the first response completes. The second task proves reactivation rather than merely an initially active chat.

Do not leave an unapproved perpetual model loop or install startup/security workarounds. A trusted lightweight coordinator can wait under an authorized supervisor; models should run only for admitted tasks. Preserve single-owner claims, stage gates and verified cost/source permissions.

## Kilo: real supported adapter proof

On the actual Kilo host, run only the passive probe first:

```sh
python tools/coordination/worker_capability_probe.py --output .cache/kilo-capability.json
```

If the binary is not on PATH, supply the actual approved executable with --kilo-executable. Do not copy the hardcoded extension path from old scripts or use a different CLI version's flags blindly.

Inspect actual help/version for run, serve, attach, ACP and session support. Reuse existing approved authentication without reading/printing secrets. Confirm actual permitted model route and resource budget before any invocation. Do not enable unrestricted --auto to suppress Owner decisions.

Then have the actual Kilo session perform one authorized harmless nonce task in an isolated scope, return its real task/session/artifact references, finish, and receive a second task. Select explicit workspace/session context; do not silently attach to the wrong latest chat. Capture nonzero return codes as failure. Use a supported CLI/server adapter, not the acknowledgement-only Legion script.

## DeepAI: establish the host interface without private hacks

Inspect the actual installed version and documented in-app automation/task/CLI interfaces. Confirm whether a supported external task can start/resume a session and return a result. Do not manipulate session databases, harvest credentials, use private proxies or run third-party wrappers based on search claims. Existing GUI injection code is not proof of safe supported automation.

If no supported interface is available, return that precise limitation and the vendor-supported alternative. Preserve manual activation as an honest fallback, not false autonomy. Step 0 deterministic Python conversion does not depend on this AI integration and must remain available independently.

## Required actual return

Reply to the incoming message ID with nonce R2-REPAIR-092-A.
Return actual actor/session, handoff/code revision read, integration commit, real listener PID/log and exact tool-completion/resume mechanism. Return host Kilo preflight, admitted adapter test evidence and DeepAI capability findings separately. Include remaining blockers.
Do not claim the complete cross-IDE system works from R2's detection test alone. Do not report a 30-second reasoning guarantee from a 30-second polling interval.
