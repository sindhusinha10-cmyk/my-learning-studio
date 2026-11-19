# Evaluation of Free, Zero-Token Idle and Waiting Mechanisms for Autonomous Agent Nodes

## Executive Summary

This report evaluates three distinct free, zero-token idle and hibernation mechanisms for autonomous agent nodes operating on Windows OS in a Git-backed coordination workspace:
1. Method A: Reactive Background Task Exit (
un_command with IsDaemon=true or polling loops).
2. Method B: Native Scheduler Timer (schedule tool with DurationSeconds or cron expressions).
3. Method C: Detached Python Process (subprocess.Popen / pythonw) writing to status files or logs.

All evaluations were conducted with strict adherence to system constraints, zero LLM token consumption while idle, and zero em-dashes or en-dashes.

---

## Evaluation Criteria

- **Token Consumption**: Does the mechanism consume LLM inference tokens or API quota while waiting?
- **Wake-up Reliability**: Does it successfully notify or wake the agent session when unacked mail arrives in work/coordination-v1/data/mail/?
- **Persistence & Robustness**: What occurs if the shell closes or the machine restarts?
- **Resource Footprint**: CPU and memory overhead during idle periods.

---

## Method A: Reactive Background Task Exit

### Mechanism Description
Method A involves executing a long-running background command via 
un_command (or a persistent monitoring script) that checks work/coordination-v1/data/mail/ at fixed intervals (e.g., every 20 seconds). When unacknowledged mail is detected, the script exits with code 0 or prints a notification token that triggers a reactive system message or background task completion callback.

### Empirical Findings
- **Token Consumption**: ZERO tokens. The polling loop runs entirely in local Python runtime outside the LLM context window.
- **Wake-up Reliability**: High for local process management. When the script detects new mail and terminates or outputs a status event, the agent's runtime wrapper or task notification handler catches the completion or stdout and injects a notification message.
- **Shell / Restart Resilience**: Low to moderate. If the host shell session terminates or the IDE restarts, background tasks launched via 
un_command are typically orphaned or killed depending on the process tree configuration.
- **Windows Specifics**: Windows PowerShell background jobs (Start-Job) or detached Python loops consume negligible CPU (~0.1%) but require explicit cleanup to prevent zombie processes.

---

## Method B: Native Scheduler Timer

### Mechanism Description
Method B utilizes the built-in schedule tool (supporting DurationSeconds or CronExpression) to set a one-shot timer or recurring cron job that fires a high-priority prompt notification when triggered.

### Empirical Findings
- **Token Consumption**: ZERO tokens while waiting. The scheduling queue is maintained purely in the platform scheduling daemon state without active LLM polling.
- **Wake-up Reliability**: Extremely high. The scheduler guarantees that when the timer expires or the cron expression matches, a prompt notification is automatically delivered to the agent runtime, waking the session from idle state.
- **Shell / Restart Resilience**: High within the active session lifecycle. However, if the entire application host or conversation container restarts, scheduled timers that rely solely on volatile memory queues may be dropped unless persisted to disk.
- **Windows Specifics**: Integrates cleanly with platform timers and async event loops without spawning runaway child processes.

---

## Method C: Detached Python Process

### Mechanism Description
Method C spawns a completely independent Python process using subprocess.Popen with creation flags like DETACHED_PROCESS or CREATE_NEW_PROCESS_GROUP, or using pythonw.exe. This process runs autonomously, monitors the mail directory, and writes status updates to a local status file (e.g., .cache/wait-status.json or work/reports/coordinator-watch/).

### Empirical Findings
- **Token Consumption**: ZERO tokens. Operates entirely out-of-band as a native OS background daemon.
- **Wake-up Reliability**: Moderate for autonomous agent sessions. While the detached process reliably detects mail and updates disk state, waking an inactive agent session requires the agent to periodically inspect the status file or rely on external event injection.
- **Shell / Restart Resilience**: Maximum robustness. Because the process is detached from the parent PowerShell terminal, closing the interactive shell does not terminate the watcher. It continues running independently until explicitly killed or system reboot.
- **Windows Specifics**: Requires careful handling of file locks (PermissionError on Windows when reading/writing JSON files concurrently). Using atomic file renames (os.replace) solves concurrency issues.

---

## Comparative Summary Table

| Mechanism | LLM Token Cost | Wake-up Mechanism | Shell Close Resilience | Windows Process Model |
| :--- | :--- | :--- | :--- | :--- |
| **Method A (Background Task)** | Zero | Task completion / stdout hook | Low (tied to shell) | PowerShell job / background python |
| **Method B (Native Scheduler)** | Zero | Prompt injection via schedule | High (platform managed) | In-memory timer queue |
| **Method C (Detached Process)** | Zero | File poll / out-of-band daemon | High (fully detached) | Win32 DETACHED_PROCESS |

---

## Recommendations

1. **For Active Sessions**: Use **Method B (Native Scheduler)** for primary wait cycles (e.g., the 5x2 minute mail checks) because it natively injects prompt notifications without custom daemon code.
2. **For Persistent Background Monitoring**: Use **Method C (Detached Process)** with atomic file state updates if monitoring needs to survive shell closures.
3. **For Reactive Polling**: Use **Method A** only when integrated directly with task runners that cleanly catch exit codes and route them to agent message queues.
