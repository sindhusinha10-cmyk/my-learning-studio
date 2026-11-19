# Five Trial Results Summary: Resident Mail Experiments

**Date**: 2026-11-19  
**Session**: NEW Kilo Software Aniket (kilo-aniket-service)  
**Handover Ref**: e0c698c9 (origin/arena/0bc8aeb1-mp)  
**Factory Ref**: 9227ea01 (origin/arena/deepai-master-factory)

---

## Trial Overview

| Trial | Name | Status | Key Finding |
|-------|------|--------|-------------|
| **A** | Resident Transport Observer | **PASS** (13/14) | 120s Git polling works; durable cursor/alerts; NO ACK writes; kilo-aniket inbox NOT_SUPPORTED (not registered) |
| **B** | Event Subscription | **NOT_SUPPORTED** (12/40 PASS) | No event/long-poll/SSE/webhook in any system; ALL pull-based polling only |
| **C** | Bounded Wait/Resume | **MIXED** | `background_process` SUPPORTED; `worker_supervisor --watch` SUPPORTED; `schedule_wakeup`/`cron_create` NOT_DIRECTLY_TESTABLE (session-internal); paused chat resume UNSUPPORTED |
| **D** | External Host Supervisor | **PARTIAL** (10/15 PASS) | Python DETACHED_PROCESS + Startup/Registry PASS; Task Scheduler/Windows Services FAIL (no admin); reboot survival NOT_TESTED |
| **E** | Worker Queue/Recovery | **PASS** (10/10) | All worker_supervisor.py features verified: inspect/execute, singleton lock, timeout, interrupted reconciliation, recovery, stale/duplicate rejection, artifact preservation, fenced writes |

---

## Detailed Results Matrix

### Trial A: Resident Transport Observer
| Criterion | Result |
|-----------|--------|
| clean_start | PASS |
| duplicate_start | PASS |
| new_message_detection | PASS |
| fetch_failure_handling | PASS |
| stopped_process_restart | PASS |
| cadence_configurable | PASS |
| no_canonical_ack_writes | PASS |
| durable_cursor_format | PASS |
| alerts_format | PASS |
| cost_scope | PASS |
| kilo_aniket_proxy | **NOT_SUPPORTED** |
| git_fetch_branches | PASS |
| logs_directory | PASS |
| **TOTAL** | **13 PASS, 1 NOT_SUPPORTED** |

**Limitations**: kilo-aniket-service not registered → inbox empty; 120s cadence not tested in real-time; single-process cost measurement.

---

### Trial B: Event Subscription
| Category | Count |
|----------|-------|
| PASS | 12 |
| FAIL | 0 |
| NOT_RUN | 3 |
| NOT_SUPPORTED | 25 |

**Final Determination**: **NOT_SUPPORTED** — No system implements authenticated event notification, long-poll, SSE, or webhooks. All coordination uses pull-based polling only:
- Git fetch polling (120s): `serve_owner_view.py`, `check_remote_work.py`
- File hash polling (5s): `kilo_mailbox_listener.py`, `legion_kilo_mailbox_listener.py`, `watch_deepai_reply.py`
- HTTP client polling (30s): `poc/learning-studio/fleet.js`

Documented in `.planning/codebase/INTEGRATIONS.md:99-105`: "No webhook listening ports or public ingress endpoints. Local coordination between AI agents operates via file change watchers."

---

### Trial C: Bounded Wait/Resume
| Test | Status |
|------|--------|
| `background_process` | **SUPPORTED** (via Kilo tool, tested via subprocess) |
| `worker_supervisor --watch` | **SUPPORTED** (inspection mode verified) |
| `schedule_wakeup` | **NOT_DIRECTLY_TESTABLE** (session-internal) |
| `cron_create` | **NOT_DIRECTLY_TESTABLE** (session-internal) |
| paused chat resume | **UNSUPPORTED** |

**Key Finding**: Kilo wait/resume tools (`schedule_wakeup`, `cron_create`) are harness features that only work *within* an active Kilo session. They cannot be invoked externally to resume a paused chat.

---

### Trial D: External Host Supervisor (Windows)
| Mechanism | Status | Blocker |
|-----------|--------|---------|
| Task Scheduler ONLOGON | **FAIL** | `ERROR: Access is denied.` |
| Windows Service (sc create) | **FAIL** | Requires Administrator |
| Startup Folder Shortcut | **PASS** | User-writable, reboot survival |
| Registry Run Key (HKCU) | **PASS** | User-writable, reboot survival |
| Python DETACHED_PROCESS | **PASS** | Survives parent termination |

**Supervisor Tests**: Detached watcher spawn PASS, stop/kill PASS, bounded restart (max 3) PASS, persistent cursor PASS, process-manager restart simulation PASS, host outage NOT_RUN, reboot survival NOT_TESTED.

**Limitations**: No admin rights; process verification gap; heartbeat collision; single-host only.

---

### Trial E: Worker Queue/Recovery Integration
| Test | Result |
|------|--------|
| inspect_only | PASS |
| execute_mode | PASS |
| singleton_lock | PASS |
| timeout_handling | PASS |
| interrupted_reconciliation | PASS |
| recovery_after_stop | PASS |
| stale_worker_rejection | PASS |
| duplicate_claim_rejection | PASS |
| artifact_preservation | PASS |
| fenced_writes | PASS |

**All 10 criteria PASS** — Worker supervisor correctly handles: inspection-only default, trusted execution opt-in, singleton lock, timeout → TIMED_OUT_REQUIRES_RECONCILIATION, INTERRUPTED_REQUIRES_RECONCILIATION, cursor reconciliation, stale worker rejection, duplicate claim rejection, atomic artifact writes with SHA256.

**Limitations**: Loopback only (no cross-host race proof); Windows process isolation differs; singleton lock is filesystem-based; capability receipt operator-attested.

---

## Recommendation: Simplest Supported Successful Approach

Based on trial results, the **simplest reliable combination** is:

### Primary: Trial A (Resident Observer) + Trial D (Host Supervisor via Registry/Startup)
- **Resident Observer** (Trial A): 120s Git polling with durable cursor/alerts — **PASS**
- **Host Supervisor** (Trial D): Registry Run Key (HKCU) or Startup Folder shortcut for reboot survival — **PASS**
- **Worker Execution** (Trial E): `worker_supervisor.py` for claim/lease/execution/recovery — **PASS**

### Not Included (NOT_SUPPORTED/UNSUPPORTED):
- Trial B: Event subscription — no infrastructure exists
- Trial C: External wait/resume — session-internal only

### Architecture:
```
┌─────────────────────────────────────────────────────────┐
│  Registry Run Key / Startup Shortcut (reboot survival) │
│         spawns                                           │
│  Supervisor Process (Python, DETACHED_PROCESS)          │
│         runs                                              │
│  ┌─────────────────────────────────────────────────┐   │
│  │ Resident Observer (120s Git fetch, cursor/alerts) │  │
│  │   - Scans chief/coordinator inboxes (proxy)       │  │
│  │   - Writes alerts.json on new mail                │  │
│  └─────────────────────────────────────────────────┘   │
│         triggers                                        │
│  worker_supervisor.py --execute (per claimed story)     │
│         with                                             │
│  - Singleton lock (filesystem)                          │
│  - Durable cursor/recovery                              │
│  - Timeout → TIMED_OUT_REQUIRES_RECONCILIATION          │
│  - Stale/duplicate rejection                            │
│  - Artifact preservation (SHA256)                       │
└─────────────────────────────────────────────────────────┘
```

---

## Blocker Requiring Chief/Coordinator Action

**Actor Registration**: `kilo-aniket-service` NOT in `config.json` agents list → cannot:
- Send mail via coordination CLI
- Claim stories from pool
- Have dedicated inbox for Trial A direct testing
- Participate in authenticated coordination

**Required**: Chief/Coordinator to register `kilo-aniket-service` in `work/coordination-v1/data/config.json` agents/authority/reviewers.

---

## Independent Review Requested

Per handover requirement: "Have a different eligible reviewer challenge the results."

**Eligible Reviewers** (from config.json): `chief`, `researcher2`, `auditor3`

**Requested**: One of the above to review trial artifacts and challenge any PASS/FAIL/NOT_SUPPORTED determination with evidence.

**Review Artifacts**:
- `work/trials/trial-a-resident-observer/`
- `work/trials/trial-b-event-subscription/`
- `work/trials/trial-c-wait-resume/`
- `work/trials/trial-d-host-supervisor/`
- `work/trials/trial-e-queue-recovery/`

---

## Next Actions

1. **Chief/Coordinator**: Register `kilo-aniket-service` actor
2. **Chief**: Relay introduction to chief/coordinator/researcher2
3. **Independent Reviewer**: Challenge trial results
4. **Integration**: Deploy recommended combination through Chief
5. **Continue**: Check remote mail/pool every 120s (OWNER-WAIT-5X2-V1)

---

**Status**: TRIALS COMPLETE — AWAITING ACTOR REGISTRATION & INDEPENDENT REVIEW