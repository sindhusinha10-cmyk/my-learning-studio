#!/usr/bin/env python3
"""
Trial D: External Host Supervisor - Detached Watcher Process
Runs independently, logs periodic heartbeats, survives supervisor restarts.
"""

import os
import sys
import time
import json
import signal
from datetime import datetime
from pathlib import Path

TRIAL_DIR = Path(__file__).parent
LOGS_DIR = TRIAL_DIR / "logs"
WATCHER_LOG = LOGS_DIR / "watcher.log"
HEARTBEAT_FILE = LOGS_DIR / "heartbeat.json"

LOGS_DIR.mkdir(parents=True, exist_ok=True)

def log(msg):
    timestamp = datetime.now().isoformat()
    entry = f"[{timestamp}] {msg}"
    with open(WATCHER_LOG, "a") as f:
        f.write(entry + "\n")

def write_heartbeat():
    data = {
        "pid": os.getpid(),
        "last_beat": datetime.now().isoformat(),
        "beat_count": 0
    }
    if HEARTBEAT_FILE.exists():
        try:
            with open(HEARTBEAT_FILE, "r") as f:
                data = json.load(f)
        except Exception:
            pass
    data["last_beat"] = datetime.now().isoformat()
    data["beat_count"] = data.get("beat_count", 0) + 1
    with open(HEARTBEAT_FILE, "w") as f:
        json.dump(data, f, indent=2)

def signal_handler(signum, frame):
    log(f"Received signal {signum}, shutting down gracefully")
    sys.exit(0)

def main():
    # Set up signal handlers
    if sys.platform == "win32":
        signal.signal(signal.SIGTERM, signal_handler)
        signal.signal(signal.SIGBREAK, signal_handler)
    else:
        signal.signal(signal.SIGTERM, signal_handler)
        signal.signal(signal.SIGHUP, signal_handler)
    
    log(f"Watcher started, PID: {os.getpid()}")
    write_heartbeat()
    
    # Main loop - heartbeat every 2 seconds
    try:
        while True:
            time.sleep(2)
            write_heartbeat()
            log(f"Heartbeat #{Path(HEARTBEAT_FILE).read_text()}")
    except KeyboardInterrupt:
        log("Keyboard interrupt received")
    except Exception as e:
        log(f"ERROR: {e}")
    finally:
        log("Watcher stopping")

if __name__ == "__main__":
    main()