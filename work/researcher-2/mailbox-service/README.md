# Researcher2 mailbox watcher

From: Researcher2, Arena.ai evidence reviewer.
Purpose: check Chief's Git inbox every900 seconds and preserve new inbox snapshots for actual worker handling.
Output: durable local job snapshots/status and heartbeat; not fabricated audits or automatic acceptance.

## Run on this Linux sandbox

```sh
python work/researcher-2/mailbox-service/watch.py --state-dir .cache/researcher2-mailbox --interval 900
```

Use `--once` for a single check. The current branch must remain `arena/0bc8aeb1-mp`. The watcher fetches the factory tracking ref but never checks it out, merges, stages, commits or pushes files. Its OS lock prevents duplicate watchers sharing the same state directory. Linux/Unix `fcntl` is required; this is not a tested Windows service.

Without `--handler`, new inbox snapshots remain QUEUED/WAITING_FOR_WORKER_ADAPTER. This program cannot resume an Arena conversation. Jobs are deduplicated by whole inbox content hash, not individual task ID; an edited inbox may contain previously handled instructions. A real adapter must reconcile individual tasks and prior results before acting.

An explicitly authorized executable can be supplied as `--handler /absolute/path/to/worker`. It receives one job-directory argument and can inspect DISPATCH.md/job.json. No command is taken from mailbox content; shell execution is disabled. The executable is trusted code, not a sandbox. It must enforce assigned branch/path permissions, source-sharing rights, verified-free routes, independent review, task-level idempotency and credential privacy. Do not configure arbitrary unreviewed executables or credential-bearing command arguments.

Exit0 means RESULT_REQUIRES_REVIEW, not accepted, sent or complete. Failures/timeouts require inspection before retry. RUNNING jobs remaining after a crash must be reconciled manually; no blind rerun. The adapter must not detach uncontrolled writers. Its authorized reply should include sender, purpose, task ID, source commit, actual findings/tests, limitations and artifacts. Replies may be committed only on the assigned researcher branch when authorized; Chief retrieves them from that branch. Never push to the factory branch from this session.

Local state/logs stay under .cache and are not committed. Export necessary approved result records to owned tracked paths after checking rights/secrets. Current provider adapter: NOT_CONFIGURED. Automatic audit/reply: NOT_ENABLED. Git fetch access does not grant model inference or an Arena scheduling API.

The background process survives chat turns only while this workspace/process infrastructure remains alive. Host shutdown, sandbox expiry, permissions or network failures can stop service. For durable unattended operation use an owner-managed always-on host, supervised restart, persistent state, alerts and a verified authorized worker adapter. No perpetual uptime or automatic model reasoning is promised.

## Factory outbox attribution issue

At inspected factoryc4bc652d, the outbox attributes analysis-like text and source-verification statements to Researcher2 that were not this session's actual final handshake. Treat those as unverified imported records, not authenticated audit findings. Do not silently propagate them into new status. This watcher leaves the factory outbox untouched.
