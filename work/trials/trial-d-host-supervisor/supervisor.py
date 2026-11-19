#!/usr/bin/env python3
"""
Trial D: External Host Supervisor - Detached Python Watcher Process
Tests stop/kill and bounded restart (max 3 attempts), persistent cursor, process-manager restart simulation.
"""

import os
import sys
import time
import json
import signal
import subprocess
import atexit
from datetime import datetime
from pathlib import Path

TRIAL_DIR = Path(__file__).parent
LOGS_DIR = TRIAL_DIR / "logs"
CURSOR_FILE = LOGS_DIR / "cursor.json"
STATE_FILE = LOGS_DIR / "state.json"
WATCHER_LOG = LOGS_DIR / "watcher.log"
SUPERVISOR_LOG = LOGS_DIR / "supervisor.log"

LOGS_DIR.mkdir(parents=True, exist_ok=True)

def log_supervisor(msg):
    timestamp = datetime.now().isoformat()
    entry = f"[{timestamp}] {msg}"
    with open(SUPERVISOR_LOG, "a") as f:
        f.write(entry + "\n")
    print(entry)

def log_watcher(msg):
    timestamp = datetime.now().isoformat()
    entry = f"[{timestamp}] {msg}"
    with open(WATCHER_LOG, "a") as f:
        f.write(entry + "\n")

def read_cursor():
    if CURSOR_FILE.exists():
        try:
            with open(CURSOR_FILE, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return {"last_check": None, "restart_count": 0, "total_checks": 0}

def write_cursor(data):
    with open(CURSOR_FILE, "w") as f:
        json.dump(data, f, indent=2)

def read_state():
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return {"status": "stopped", "pid": None, "start_time": None}

def write_state(data):
    with open(STATE_FILE, "w") as f:
        json.dump(data, f, indent=2)

def spawn_detached_watcher():
    """Spawn a detached Python watcher process using DETACHED_PROCESS flag."""
    watcher_script = TRIAL_DIR / "watcher.py"
    if not watcher_script.exists():
        log_supervisor("ERROR: watcher.py not found")
        return None
    
    try:
        if sys.platform == "win32":
            CREATE_NEW_PROCESS_GROUP = 0x00000200
            DETACHED_PROCESS = 0x00000008
            proc = subprocess.Popen(
                [sys.executable, str(watcher_script)],
                creationflags=CREATE_NEW_PROCESS_GROUP | DETACHED_PROCESS,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
            )
        else:
            proc = subprocess.Popen(
                [sys.executable, str(watcher_script)],
                start_new_session=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
            )
        log_supervisor(f"Spawned detached watcher PID: {proc.pid}")
        return proc.pid
    except Exception as e:
        log_supervisor(f"ERROR spawning watcher: {e}")
        return None

def kill_process(pid):
    """Kill a process by PID."""
    try:
        if sys.platform == "win32":
            subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True)
        else:
            os.kill(pid, signal.SIGTERM)
        log_supervisor(f"Sent kill signal to PID: {pid}")
        return True
    except Exception as e:
        log_supervisor(f"ERROR killing PID {pid}: {e}")
        return False

def is_process_alive(pid):
    """Check if a process is still running."""
    try:
        if sys.platform == "win32":
            result = subprocess.run(
                ["tasklist", "/FI", f"PID eq {pid}"],
                capture_output=True, text=True
            )
            return str(pid) in result.stdout
        else:
            os.kill(pid, 0)
            return True
    except Exception:
        return False

def bounded_restart(max_attempts=3):
    """Perform bounded restart with max attempts."""
    state = read_state()
    cursor = read_cursor()
    
    if state.get("status") == "running":
        pid = state.get("pid")
        if pid and is_process_alive(pid):
            log_supervisor(f"Watcher already running at PID {pid}")
            return True
    
    for attempt in range(1, max_attempts + 1):
        log_supervisor(f"Restart attempt {attempt}/{max_attempts}")
        pid = spawn_detached_watcher()
        if pid:
            state = {"status": "running", "pid": pid, "start_time": datetime.now().isoformat()}
            write_state(state)
            cursor["restart_count"] = cursor.get("restart_count", 0) + 1
            write_cursor(cursor)
            log_supervisor(f"Watcher restarted successfully at PID {pid}")
            return True
        time.sleep(1)
    
    log_supervisor(f"FAILED: All {max_attempts} restart attempts exhausted")
    state = {"status": "failed", "pid": None, "start_time": None}
    write_state(state)
    return False

def stop_watcher():
    """Stop the watcher process."""
    state = read_state()
    pid = state.get("pid")
    if pid and is_process_alive(pid):
        kill_process(pid)
        time.sleep(0.5)
        if is_process_alive(pid):
            log_supervisor(f"WARNING: PID {pid} still alive after kill")
        else:
            log_supervisor(f"Watcher PID {pid} stopped")
    state = {"status": "stopped", "pid": None, "start_time": None}
    write_state(state)
    return True

def simulate_process_manager_restart():
    """Simulate process-manager restart (supervisor restarts, watcher should survive)."""
    log_supervisor("=== Simulating process-manager restart ===")
    state = read_state()
    pid = state.get("pid")
    if pid and is_process_alive(pid):
        log_supervisor(f"Watcher PID {pid} survived supervisor restart")
        return True
    else:
        log_supervisor("Watcher did not survive - performing bounded restart")
        return bounded_restart()

def run_check_cycle():
    """Run a single check cycle - update cursor."""
    cursor = read_cursor()
    cursor["last_check"] = datetime.now().isoformat()
    cursor["total_checks"] = cursor.get("total_checks", 0) + 1
    write_cursor(cursor)
    log_supervisor(f"Check cycle #{cursor['total_checks']} at {cursor['last_check']}")
    return cursor

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Trial D Supervisor")
    parser.add_argument("action", choices=["start", "stop", "restart", "status", "check", "simulate-pm-restart"])
    parser.add_argument("--max-attempts", type=int, default=3)
    args = parser.parse_args()
    
    log_supervisor(f"Supervisor invoked: {args.action}")
    
    if args.action == "start":
        if not bounded_restart(args.max_attempts):
            sys.exit(1)
    elif args.action == "stop":
        stop_watcher()
    elif args.action == "restart":
        stop_watcher()
        time.sleep(1)
        if not bounded_restart(args.max_attempts):
            sys.exit(1)
    elif args.action == "status":
        state = read_state()
        cursor = read_cursor()
        pid = state.get("pid")
        alive = pid and is_process_alive(pid) if pid else False
        print(json.dumps({
            "state": state,
            "cursor": cursor,
            "alive": alive
        }, indent=2))
    elif args.action == "check":
        run_check_cycle()
    elif args.action == "simulate-pm-restart":
        simulate_process_manager_restart()

if __name__ == "__main__":
    main()