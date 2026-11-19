# Trial E: Worker Queue/Recovery Integration Results

**Date:** 2026-11-19T14:41:03.937555+00:00
**Supervisor:** C:\Users\AkshatSinha\Documents\avd\mppsc avd\tools\coordination\worker_supervisor.py
**Jobs Config:** C:\Users\AkshatSinha\Documents\avd\mppsc avd\work\trials\trial-e-queue-recovery\jobs.json
**Runtime:** C:\Users\AkshatSinha\Documents\avd\mppsc avd\work\trials\trial-e-queue-recovery\runtime
**Python Executable:** C:\Users\AkshatSinha\AppData\Local\Python\pythoncore-3.14-64\python.exe

## Test Results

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

## Test Details

### inspect_only

**Result:** PASS

**Details:**
```json
{
  "observed_at": "2026-11-19T14:40:45.265634+00:00",
  "mode": "INSPECTION_ONLY",
  "worker_presence": "UNKNOWN_OUTSIDE_RECORDED_ATTEMPTS",
  "results": [
    {
      "state": "PREPARED_NOT_EXECUTED",
      "story_id": "US-01",
      "revision": "0c0b61a9a491f35bc284548894c8ca9a6b44f6a5",
      "attempt_key": "f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4"
    }
  ]
}
```

### execute_mode

**Result:** PASS

**Details:**
```json
{
  "observed_at": "2026-11-19T14:40:46.286172+00:00",
  "mode": "TRUSTED_LOCAL_COMMAND_EXECUTION",
  "worker_presence": "UNKNOWN_OUTSIDE_RECORDED_ATTEMPTS",
  "results": [
    {
      "attempt_id": "f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4",
      "story_id": "US-01",
      "actor": "chief",
      "session_id": "trial-e-session-001",
      "state": "RESULT_READY",
      "started_at": "2026-11-19T14:40:46.157816+00:00",
      "input_revision": "0c0b61a9a491f35bc284548894c8ca9a6b44f6a5",
      "story_sha256": "a985bd0e2fe466af2531ae8c047914fc016ca65cd20e4b6991773eeb264e0b32",
      "capability_receipt": "trial-e-capability-receipt",
      "admitted_free": "OPERATOR_ATTESTED_NOT_INDEPENDENTLY_VERIFIED",
      "config_sha256": "a8a1a65e67dd6ba1a2b18d9d1ab98cbc11239aa75a92152bc768038cabf47ef9",
      "independent_acceptance": "PENDING",
      "pid": 18460,
      "exit_code": 0,
      "finished_at": "2026-11-19T14:40:46.281162+00:00",
      "logs": {
        "stdout.log": {
          "sha256": "cd2eca3535741f27a8ae40c31b0c41d4057a7a7b912b33b9aed86485d1c84676",
          "bytes": 7
        },
        "stderr.log": {
          "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
          "bytes": 0
        }
      }
    }
  ]
}
```

### singleton_lock

**Result:** PASS

**Details:**
```json
{
  "result1": {
    "observed_at": "2026-11-19T14:40:52.483253+00:00",
    "mode": "TRUSTED_LOCAL_COMMAND_EXECUTION",
    "worker_presence": "UNKNOWN_OUTSIDE_RECORDED_ATTEMPTS",
    "results": [
      {
        "attempt_id": "f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4",
        "story_id": "US-01",
        "actor": "chief",
        "session_id": "trial-e-lock-session",
        "state": "RESULT_READY",
        "started_at": "2026-11-19T14:40:47.350426+00:00",
        "input_revision": "0c0b61a9a491f35bc284548894c8ca9a6b44f6a5",
        "story_sha256": "a985bd0e2fe466af2531ae8c047914fc016ca65cd20e4b6991773eeb264e0b32",
        "capability_receipt": "trial-e-lock-receipt",
        "admitted_free": "OPERATOR_ATTESTED_NOT_INDEPENDENTLY_VERIFIED",
        "config_sha256": "a86a66e79395e581d94be6ea376398d39f08eb047862e0a2dba4be234ed017af",
        "independent_acceptance": "PENDING",
        "pid": 20008,
        "exit_code": 0,
        "finished_at": "2026-11-19T14:40:52.478003+00:00",
        "logs": {
          "stdout.log": {
            "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "bytes": 0
          },
          "stderr.log": {
            "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "bytes": 0
          }
        }
      }
    ]
  },
  "result2": {
    "state": "SUPERVISOR_ERROR",
    "error": "Supervisor lock exists. Reconcile process/attempts; never blindly remove it.",
    "observed_at": "2026-11-19T14:40:47.100317+00:00"
  }
}
```

### timeout_handling

**Result:** PASS

**Details:**
```json
{
  "observed_at": "2026-11-19T14:40:55.383887+00:00",
  "mode": "TRUSTED_LOCAL_COMMAND_EXECUTION",
  "worker_presence": "UNKNOWN_OUTSIDE_RECORDED_ATTEMPTS",
  "results": [
    {
      "attempt_id": "f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4",
      "story_id": "US-01",
      "actor": "chief",
      "session_id": "trial-e-timeout-session",
      "state": "TIMED_OUT_REQUIRES_RECONCILIATION",
      "started_at": "2026-11-19T14:40:53.342653+00:00",
      "input_revision": "0c0b61a9a491f35bc284548894c8ca9a6b44f6a5",
      "story_sha256": "a985bd0e2fe466af2531ae8c047914fc016ca65cd20e4b6991773eeb264e0b32",
      "capability_receipt": "trial-e-timeout-receipt",
      "admitted_free": "OPERATOR_ATTESTED_NOT_INDEPENDENTLY_VERIFIED",
      "config_sha256": "9a03c666c3d01caadf0e6baade7eb08c5e3194821714f7e8601f55a048636d24",
      "independent_acceptance": "PENDING",
      "pid": 26080,
      "finished_at": "2026-11-19T14:40:55.380011+00:00",
      "logs": {
        "stdout.log": {
          "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
          "bytes": 0
        },
        "stderr.log": {
          "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
          "bytes": 0
        }
      }
    }
  ]
}
```

### interrupted_reconciliation

**Result:** PASS

**Details:**
```json
{
  "observed_at": "2026-11-19T14:40:57.102298+00:00",
  "mode": "TRUSTED_LOCAL_COMMAND_EXECUTION",
  "worker_presence": "UNKNOWN_OUTSIDE_RECORDED_ATTEMPTS",
  "results": [
    {
      "state": "EXISTING_ATTEMPT",
      "record": {
        "attempt_id": "f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4",
        "story_id": "US-01",
        "actor": "chief",
        "session_id": "trial-e-quick-session",
        "state": "INTERRUPTED_REQUIRES_RECONCILIATION",
        "started_at": "2026-11-19T14:40:56.327043+00:00",
        "input_revision": "0c0b61a9a491f35bc284548894c8ca9a6b44f6a5",
        "story_sha256": "a985bd0e2fe466af2531ae8c047914fc016ca65cd20e4b6991773eeb264e0b32",
        "capability_receipt": "trial-e-quick-receipt",
        "admitted_free": "OPERATOR_ATTESTED_NOT_INDEPENDENTLY_VERIFIED",
        "config_sha256": "b512da7c77901a132488392e1af85e8b0d4ccdefea10d709d97b4a50d27a33b2",
        "independent_acceptance": "PENDING",
        "pid": 21220,
        "exit_code": 0,
        "finished_at": "2026-11-19T14:40:56.460330+00:00",
        "logs": {
          "stdout.log": {
            "sha256": "a7ae2f068762a86d8a3bb98d7c3cecb9c3515bc098d9f55feffcd1c53e73cf99",
            "bytes": 7
          },
          "stderr.log": {
            "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "bytes": 0
          }
        },
        "observed_at": "2026-11-19T14:40:57.094681+00:00"
      }
    }
  ]
}
```

### recovery_after_stop

**Result:** PASS

**Details:**
```json
{
  "observed_at": "2026-11-19T14:40:58.626883+00:00",
  "mode": "TRUSTED_LOCAL_COMMAND_EXECUTION",
  "worker_presence": "UNKNOWN_OUTSIDE_RECORDED_ATTEMPTS",
  "results": [
    {
      "state": "EXISTING_ATTEMPT",
      "record": {
        "attempt_id": "f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4",
        "story_id": "US-01",
        "actor": "chief",
        "session_id": "trial-e-recovery-session",
        "state": "RESULT_READY",
        "started_at": "2026-11-19T14:40:57.969570+00:00",
        "input_revision": "0c0b61a9a491f35bc284548894c8ca9a6b44f6a5",
        "story_sha256": "a985bd0e2fe466af2531ae8c047914fc016ca65cd20e4b6991773eeb264e0b32",
        "capability_receipt": "trial-e-recovery-receipt",
        "admitted_free": "OPERATOR_ATTESTED_NOT_INDEPENDENTLY_VERIFIED",
        "config_sha256": "15b7deea4a46833447c8bae6d9c6b093f18dcdee41e6db5b077fe3a8586d540b",
        "independent_acceptance": "PENDING",
        "pid": 15872,
        "exit_code": 0,
        "finished_at": "2026-11-19T14:40:58.090065+00:00",
        "logs": {
          "stdout.log": {
            "sha256": "7a596ab6f3d6649135da523126342f450e1f5f96d03d5ca09ed42f8cf9adb68d",
            "bytes": 15
          },
          "stderr.log": {
            "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "bytes": 0
          }
        }
      }
    }
  ]
}
```

### stale_worker_rejection

**Result:** PASS

**Details:**
```json
{
  "observed_at": "2026-11-19T14:41:00.415475+00:00",
  "mode": "TRUSTED_LOCAL_COMMAND_EXECUTION",
  "worker_presence": "UNKNOWN_OUTSIDE_RECORDED_ATTEMPTS",
  "results": [
    {
      "state": "EXISTING_ATTEMPT",
      "record": {
        "attempt_id": "f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4",
        "story_id": "US-01",
        "actor": "chief",
        "session_id": "trial-e-stale-session",
        "state": "INTERRUPTED_REQUIRES_RECONCILIATION",
        "started_at": "2026-11-19T14:40:59.706946+00:00",
        "input_revision": "0c0b61a9a491f35bc284548894c8ca9a6b44f6a5",
        "story_sha256": "0000000000000000000000000000000000000000000000000000000000000000",
        "capability_receipt": "trial-e-stale-receipt",
        "admitted_free": "OPERATOR_ATTESTED_NOT_INDEPENDENTLY_VERIFIED",
        "config_sha256": "6b6e0b06e471c61b7b4221cfe4fe0704caba38f0228b1c0a09b8a07f25caac50",
        "independent_acceptance": "PENDING",
        "pid": 20288,
        "exit_code": 0,
        "finished_at": "2026-11-19T14:40:59.822088+00:00",
        "logs": {
          "stdout.log": {
            "sha256": "1b0e29b2d076a433db4b959fa00cdfc1f9744716be29c732ddae0b404a9aabe1",
            "bytes": 12
          },
          "stderr.log": {
            "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "bytes": 0
          }
        },
        "observed_at": "2026-11-19T14:41:00.408366+00:00"
      }
    }
  ]
}
```

### duplicate_claim_rejection

**Result:** PASS

**Details:**
```json
{
  "observed_at": "2026-11-19T14:41:01.842059+00:00",
  "mode": "TRUSTED_LOCAL_COMMAND_EXECUTION",
  "worker_presence": "UNKNOWN_OUTSIDE_RECORDED_ATTEMPTS",
  "results": [
    {
      "state": "EXISTING_ATTEMPT",
      "record": {
        "attempt_id": "f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4",
        "story_id": "US-01",
        "actor": "chief",
        "session_id": "trial-e-duplicate-session-1",
        "state": "RESULT_READY",
        "started_at": "2026-11-19T14:41:01.253626+00:00",
        "input_revision": "0c0b61a9a491f35bc284548894c8ca9a6b44f6a5",
        "story_sha256": "a985bd0e2fe466af2531ae8c047914fc016ca65cd20e4b6991773eeb264e0b32",
        "capability_receipt": "trial-e-duplicate-receipt-1",
        "admitted_free": "OPERATOR_ATTESTED_NOT_INDEPENDENTLY_VERIFIED",
        "config_sha256": "f98eb08ecebd35dbc38430c637151dd011fa5ffc87113aa1b27b6c3adecb61c6",
        "independent_acceptance": "PENDING",
        "pid": 26620,
        "exit_code": 0,
        "finished_at": "2026-11-19T14:41:01.354149+00:00",
        "logs": {
          "stdout.log": {
            "sha256": "cdbe2f91977a7ed7200542a41072651f70af2673cea4e9a9f68692284c073ed7",
            "bytes": 7
          },
          "stderr.log": {
            "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "bytes": 0
          }
        }
      }
    }
  ]
}
```

### artifact_preservation

**Result:** PASS

**Details:**
```json
{
  "attempt_dirs": [
    "C:\\Users\\AkshatSinha\\Documents\\avd\\mppsc avd\\work\\trials\\trial-e-queue-recovery\\runtime\\attempts\\f3c450a3a3e78803a07da59b6b592d600ee4ddf170a7777374984b78e29d53e4"
  ]
}
```

### fenced_writes

**Result:** PASS

**Details:**
```json
{}
```

## Limitations

1. Loopback/local lease tests do not constitute cross-host race proof.
2. Windows process isolation differs from Unix (no killpg, uses process.kill()).
3. Singleton lock is filesystem-based (directory creation), not distributed.
4. Story state validation relies on git ref `refs/remotes/origin/arena/deepai-master-factory`.
5. No actual mail/pool mutation tested - supervisor is read-only for pool.
6. Capability receipt is operator-attested, not independently verified.
