# Existing-pool worker execution adapter

R2-IMPLEMENT-014. First implemented slice of R2-AUTONOMY-012/R2-RUNTIME-013, not a fully deployed autonomous fleet. No paid provider or external model route is configured. Source: worker_supervisor.py; tests: tests/test_worker_supervisor.py.

## What executes today

Reads existing authoritative Git story records. Only explicitly configured, SHA256-pinned, IN_PROGRESS stories already assigned to the configured actor qualify. Default is inspect-only. With explicit --execute, invokes a locally trusted literal argv without shell interpolation, with a JSON packet on stdin and a per-attempt output working directory. Captures process exit/logs, hashes, timestamps and PIDs; limits command time; serializes this supervisor instance using an exclusive directory lock. Existing attempts are never launched twice by this runtime, including failed/timed-out attempts. A previous RUNNING record becomes INTERRUPTED_REQUIRES_RECONCILIATION, never automatic duplicate execution. Rereads story immediately before invocation.

This is execution metadata/cache, not a new story pool. It does NOT create tasks, auto-ACK mail, claim stories, accept results, approve blueprints, push Git, modify canonical state or treat tool output as accepted. No executable command is extracted from mail/story text. A successful command yields RESULT_READY with independent_acceptance PENDING. stdout is not a real model invocation unless configured adapter actually invokes a supported model and provides evidence.

## Setup, intentionally opt-in

Run from repository root:

```
python tools/coordination/worker_supervisor.py --config /absolute/operator/jobs.json --runtime /absolute/private/runtime --fetch
```

Append --watch to poll every120seconds while process/host lives. Append --execute ONLY after an authorized operator has reviewed the complete local configuration, executable adapter, capability/free-route evidence and external sandbox. Use jobs:[] initially; it launches nothing.

Example configuration SHAPE, not ready-to-execute values:

```
{
  "jobs": [{
    "story_id": "EXISTING_CLAIMED_STORY_ID",
    "actor": "REGISTERED_CLAIMED_ACTOR",
    "session_id": "ACTUAL_CONFIRMED_SESSION",
    "story_sha256": "EXACT_64_HEX_SHA256_OF_GIT_STORY_BYTES",
    "enabled": false,
    "admitted_free": false,
    "capability_receipt": "Exact reviewed route/cost/tool proof reference, not a catalog claim",
    "argv": ["/absolute/path/to/trusted/adapter", "literal-argument"],
    "timeout_seconds": 300
  }]
}
```

Invalid placeholders are rejected. Human/operator attestation admitted_free does NOT independently verify provider pricing. Enabled adapters must be proven permitted and free before use; no paid fallback. Current config reloads each watch cycle, so protect config ownership/permissions. One configured actor/session is descriptive local metadata, NOT remote identity authentication. Never expose this CLI as unauthenticated HTTP execution.

Input includes full existing story data, source commit/hash, output directory and role constraints. The configured adapter must treat task content as untrusted data and honor inherited source/tool/ownership limits. Put checkpoints/artifacts inside its output directory. Review output separately and publish actual result via the existing authorized integration workflow. Never infer model reasoning, human reading, source fidelity or acceptance from exit0.

## Boundaries and remaining production work for Kilo Aniket

- NOT an OS sandbox: cwd/env filtering does not prevent filesystem/network access or hostile code. Use a restricted container/account with path/network limits and disk/log quotas before running any model/untrusted adapter. Executables/configuration are local code authority. Limited env deliberately excludes provider tokens; do not weaken it by dumping host environment. Use an authorized external credential mechanism only if actually needed; do not put secrets in Git/config/prompts/logs.
- Local lock prevents same runtime duplicate launches, NOT cross-host claims. Current canonical claim must already exist; input race can still occur after final read. Production requires authoritative transactional claim lease/cancellation checks and fenced production writes. Do not allow this initial adapter to write shared production paths.
- No model SDK/provider integration invented. No DeepAI/Legion/Antigravity launch/resume API verified. Unsupported host remains RUNNER_UNAVAILABLE. Sessions cannot be awakened by polling alone.
- No persistent hosting or service manager configured. A killed supervisor/host needs an actual external supported restart mechanism. Interrupted attempts deliberately require reconciliation; no blind restart/lease theft. OS death recovery lock retained for safety; inspect processes and artifacts before any lock recovery.
- Timeout kills process group on POSIX; Windows descendants require external job/container containment. Child daemonization is not contained. Logs can grow; external quotas required.
- No automatic task creation, story transitions, peer assignment, quorum counting or model/human acceptance. Existing blueprint approval and final release/human gates stay in force. Review-and-repair state transitions must use actual authenticated existing service integration after independent tests.
- Failed fetch returns SUPERVISOR_ERROR and does not launch cached work in that cycle. Without --fetch, the operator explicitly accepts reading the locally fetched remote ref. No merge/push/branch switching.
- Test fixtures use local Python processes only. They do not demonstrate a free model route, actual independent peer review, production frontend integration, multi-host lease race safety, host reboot recovery or completed book.

## Integration sequence

Chief relays onboarding to new Kilo Aniket, obtains actual identity/ACK and reserves nonconflicting paths. Kilo verifies actual supported invocation and persists exact setup. Start inspection-only with empty jobs; then isolated local fixture; then one authorized non-production claimed story under sandbox and actual independent reviewer. Add authenticated transaction/lease/fence and supported host supervisor, connect same-origin existing Studio run status, test pause/restart/conflict/quorum/failure, then seek reviewed rollout. Existing authorized chapter work continues in parallel. Do not claim all-AI autonomy from passing local adapter tests.
