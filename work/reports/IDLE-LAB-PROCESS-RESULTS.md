# Process-level detach lab: which launch survives the parent shell exiting

Scope: Git Bash (MSYS) on Windows, Python 3.14.7 (win32), user AVDGLL53-5. Work dir `.cache/idle-lab-proc/`.
Nothing tracked was modified, nothing committed, no mail sent. All test processes killed and cleanup confirmed.

## Environment facts established first (these drive every verdict)

| Fact | Evidence |
|---|---|
| Python is 3.14.7 win32 | `python -V` -> `Python 3.14.7`; `sys.platform=win32` |
| `setsid` absent | `which setsid` -> not in PATH; `setsid` -> `/usr/bin/bash: line 1: setsid: command not found` |
| `tmux`, `screen` absent | `command -v tmux` exit 1, `command -v screen` exit 1, no file in `/usr/bin`, `where tmux/screen` -> `INFO: Could not find files for the given pattern(s).` |
| `nohup` present | `/bin/nohup` |
| `os.fork` absent | `hasattr(os,'fork')=False`; `os.fork()` -> `AttributeError: module 'os' has no attribute 'fork'` |
| Launcher shell runs inside a Windows job | `IsProcessInJob` on the shell = True; job `LimitFlags = 0x3000` = `SILENT_BREAKAWAY_OK (0x1000)` + `KILL_ON_JOB_CLOSE (0x2000)` |
| `python` on PATH is a Store alias stub | `command line` of stub: `...\WindowsApps\python.exe`; it re-execs `...\Python\pythoncore-3.14-64\python.exe` as a child |

The job flags are the single most important finding. Because the surrounding job has `SILENT_BREAKAWAY_OK`, children are created outside the job automatically, so almost everything survives the shell exiting. Because it also has `KILL_ON_JOB_CLOSE`, anything still in a job dies the moment that job closes.

## Method (identical for every route)

1. Launch shell starts the subject, then records `t0` (epoch) and the baseline heartbeat line count, then **exits**.
2. A **separate shell invocation** (`verify.sh`) sleeps 10 s, then checks both conditions:
   (a) `tasklist /FI "PID eq N"` where N is the PID the subject wrote itself, and
   (b) `heartbeat.log` last line timestamp > `t0` and total lines > baseline.
3. Verdict is ALIVE only if both hold from that independent shell.

Two MSYS traps found while building the verifier, both of which silently corrupt evidence:

- `tasklist /FI ...` is path-mangled by MSYS: `/FI` became `C:/Users/.../git/FI` and tasklist failed with `ERROR: Invalid argument/option - 'C:/.../FI'`. Must be written `//FI //FO //NH` or with `MSYS_NO_PATHCONV=1`.
- A naive "alive" check that greps for absence of `INFO:` matches an error string and reports ALIVE falsely. My first R1 read did exactly that; the verifier now requires a real CSV line `"<image>","<pid>",`.

## Results

Subject for every route: `heartbeat.py <ROUTE>` appends a timestamped line every 3 s and writes its own PID to `pid.<ROUTE>.txt`.

| Route | Exact command (after `cd .cache/idle-lab-proc`) | Alive from independent shell | Heartbeat advanced | Verdict | Notes |
|---|---|---|---|---|---|
| 1. nohup + disown | `nohup python heartbeat.py R1 > r1.log 2>&1 &` then `disown` | YES (`"python.exe","25804"`) | YES (base 2 -> 24 lines; last 14:26:57 > t0 14:25:48) | **ALIVE** | Survived. `nohup`/`disown` are probably not the reason (see R0). Verified twice from separate shells. |
| 2. setsid | `setsid python heartbeat.py R2` | n/a, never started | n/a | **BLOCKED** | Literal: `setsid: command not found`. MSYS ships no `setsid`: Windows has no POSIX session concept to implement it. |
| 3. pythonw + `cmd start /b` | `MSYS_NO_PATHCONV=1 cmd /c start "" /b pythonw heartbeat.py R3` | YES (`"pythonw.exe","20668"`) | YES (base 28 -> 35; last 14:27:43 > t0 14:27:23) | **ALIVE** | Two processes: alias stub 22420 (`WindowsApps\pythonw.exe`) parent of real 20668 (`pythoncore-3.14-64\pythonw.exe`). Both survived; both had to be killed separately. |
| 4. Double-fork in Python | `python -c "import os; os.fork()"` (feasibility) | n/a | n/a | **BLOCKED** | Literal: `AttributeError: module 'os' has no attribute 'fork'`. The classic fork/setsid/fork pattern is impossible on win32 Python; no `setsid(2)` either. |
| 5. Popen `DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP` | `python spawn.py R5 0x208` -> `subprocess.Popen([sys.executable, script, route], creationflags=0x208, stdin=DEVNULL, stdout=log, stderr=STDOUT)` | YES (`"python.exe","14240"`) | YES (base 44 -> 50; last 14:28:52 > t0 14:28:35) | **ALIVE** | Clean single process, no console, no alias stub (used `sys.executable`). Most explicit route. Survival here is helped by the job's silent breakaway. |
| 6. Popen `CREATE_BREAKAWAY_FROM_JOB` (0x01000000) | `python spawn.py R6 0x1000000` | YES (`"python.exe","23084"`) | YES (base 56 -> 64; last 14:29:39 > t0 14:29:15) | **ALIVE, but unproven as a breakaway** | Spawn succeeded with no error, but the shell's job already grants `SILENT_BREAKAWAY_OK`, so there was nothing to break away from. The flag added nothing. See 6b for the real test. |
| 6b. Breakaway against a restrictive job (controlled, extra) | inside `r6b.py`: create job with `KILL_ON_JOB_CLOSE` only, `AssignProcessToJobObject(self)`, then spawn | R6BA never existed; R6BB (pid 3696) gone | NO (base 101, still 101; last line 14:31:45 older than t0 14:32:25) | **6BA BLOCKED / 6BB DEAD** | 6BA literal: `SPAWN FAILED flags=0x1000000 winerror=5 literal_error=[WinError 5] Access is denied`. 6BB `DETACHED_PROCESS` spawned OK but was killed with the job before it could even write its PID file (`pid.R6BB.txt` MISSING, `tasklist` -> `INFO: No tasks are running`). Proves `DETACHED_PROCESS` does **not** escape a kill-on-close job. |
| 7. tmux or screen | `tmux new-session -d` / `screen` | n/a | n/a | **BLOCKED** | Neither binary exists. Literal: `/usr/bin/bash: line 1: tmux: command not found`, identical for screen, confirmed by `where` and `/usr/bin` sweep. |
| 8. PowerShell `Start-Process -WindowStyle Hidden` | `powershell -NoProfile -ExecutionPolicy Bypass -File r8.ps1` with `Start-Process -FilePath "python" -ArgumentList "heartbeat.py","R8" -WorkingDirectory $dir -WindowStyle Hidden -PassThru` | YES (`"python.exe","24976"`) | YES (base 88 -> 96; last 14:31:30 > t0 14:31:07) | **ALIVE** | Trap: `$p.Id` was **9192** (the Store alias stub) while the script's real PID was **24976**. Tracking the PID PowerShell reports points at the wrong process. |
| 9. `cmd /c start "" /b python` | `MSYS_NO_PATHCONV=1 cmd /c start "" /b python heartbeat.py R9` | YES (`"python.exe","24264"`) | YES (base 76 -> 82; last 14:30:46 > t0 14:30:29) | **ALIVE** | Console-less wrapper worked. No `//b` needed because `MSYS_NO_PATHCONV=1` was set; plain `/b` would be path-mangled like `/FI` was. |
| 0. **Control**: plain `&`, no nohup, no flags (extra) | `python heartbeat.py R0 &` then shell exits | YES (`"python.exe","12216"`) | YES (base 102 -> 109; last 14:33:29 > t0 14:33:11) | **ALIVE** | The decisive control. Bare backgrounding already survives here, so `nohup`/`disown`/`DETACHED_PROCESS` were **not** the deciding factor: the containing job's `SILENT_BREAKAWAY_OK` was. |

Every route's process was killed with `taskkill /PID <pid> /F` and confirmed gone (`INFO: No tasks are running which match the specified criteria.`), including both members of the alias-stub pairs. Final sweep for any surviving `heartbeat.py` process returned empty, and `heartbeat.log` was confirmed frozen (116 lines before and after a 5 s wait).

## MSYS and Windows specifics worth carrying forward

- MSYS rewrites arguments that look like paths. `/FI`, `/FO`, `/NH`, `/b`, `/c`, `/PID` can all be mangled into `C:/.../git/<switch>`. Use `//FI` or set `MSYS_NO_PATHCONV=1`. This fails loudly in `tasklist` but silently in other tools, which is where false ALIVE verdicts come from.
- `nohup` and `kill -HUP` do not deliver POSIX signals to native Windows processes. `disown` only edits bash's own job table. Neither can prevent a Windows-level kill; they are cosmetic here.
- PIDs differ between layers: bash `$!`, PowerShell `Start-Process` `$p.Id`, and the interpreter's `os.getpid()` are not the same process when the Store alias `python.exe` is used. Always trust the PID the subject writes itself.
- Being in a job with `KILL_ON_JOB_CLOSE` is the real death threat, not the shell exiting. It kills on host/job teardown, not on shell exit, which is why short tests pass and long idle workers still die.

## Most reliable technique here, and its exact failure mode

The most reliable route on this machine is **Route 5, `subprocess.Popen` with `DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP` (0x208), spawned using the real interpreter path `sys.executable` and with stdin set to `DEVNULL` and stdout/stderr pointed at a log file**. It is the only route that produced one clean console-less process with no alias stub, no reliance on shell builtins, an unambiguous PID, and an explicit log sink, and it verified ALIVE from an independent shell with the heartbeat advancing past launch. Route 3, 8 and 9 also verified ALIVE but each carries a specific hazard: `pythonw` and Start-Process leave a two-process alias stub whose reported PID is the wrong one, and `cmd start /b` depends on `MSYS_NO_PATHCONV=1` to avoid switch mangling. Its exact failure mode is job teardown rather than shell exit: `DETACHED_PROCESS` does not leave a job object, so if the worker is ever placed in (or inherited into) a job with `KILL_ON_JOB_CLOSE` and without `SILENT_BREAKAWAY_OK`, it is killed together with that job, and `CREATE_BREAKAWAY_FROM_JOB` cannot rescue it because the spawn itself fails with `[WinError 5] Access is denied` (measured in 6b). The residual risk is therefore that success today depends on this session's job being configured `SILENT_BREAKAWAY_OK`, which is a property of the launching environment, not of the technique; on a host whose job forbids breakaway, no process-level route in this list survives. A listener that must also stay reachable should additionally verify liveness by heartbeat freshness rather than by PID alone, since the alias-stub pattern makes PID checks unreliable.

## Limits of this test (not claimed)

- Each route was observed for roughly 10 to 20 s only, per the 60 s budget. No multi-hour soak, no overnight idle test.
- No reboot and no logon was performed, so nothing here speaks to survival across logoff/logon. Scheduled-task, service and Startup-folder routes were explicitly out of scope (a sibling agent covers OS routes).
- The heartbeat listener only appends to a file. Whether a detached process can accept stdin or report on a console was not tested; detached processes have no console by design.
- Verdicts describe this machine and this job configuration only. `SILENT_BREAKAWAY_OK` on the parent job was measured, not assumed, but job configuration can differ for a scheduled task, a service, or another harness.
