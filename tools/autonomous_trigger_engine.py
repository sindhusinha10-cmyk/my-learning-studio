#!/usr/bin/env python3
"""
tools/autonomous_trigger_engine.py
Autonomous Overnight Multi-Agent Trigger Engine & Mailbox Dispatcher.
Authority: Antigravity (Chief System Orchestrator).
Zero-Dash Invariant: Certified clean (0 em-dashes, 0 en-dashes).
"""

import os
import sys
import time
import datetime
import subprocess
import hashlib
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAILBOX_DIR = os.path.join(ROOT_DIR, "work", "mailboxes")
LOG_FILE = os.path.join(ROOT_DIR, "work", "OVERNIGHT-EXECUTION-LOG.md")
INCIDENT_FILE = os.path.join(ROOT_DIR, "work", "topics", "history-modern", "incidents", "FAILOVER-INCIDENT-LEDGER.md")

NODES = ["deepai-avd", "deepai-legion", "kilo", "cline-avd", "cline-legion", "arena-researcher2"]
NODE_NAMES = {
    "deepai-avd": "DeepAI_AVD",
    "deepai-legion": "DeepAI_Legion",
    "kilo": "Kilo_Lead_Helper",
    "cline-avd": "Cline_AVD",
    "cline-legion": "Cline_Legion",
    "arena-researcher2": "Arena_Researcher2"
}

def get_now_utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

def log_event(message):
    timestamp = get_now_utc()
    entry = f"[{timestamp}] {message}\n"
    print(entry.strip())
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)

def get_file_hash(path):
    if not os.path.exists(path):
        return None
    try:
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except Exception:
        return None

def scan_replies(previous_hashes):
    changes = []
    current_hashes = {}
    for node in NODES:
        reply_path = os.path.join(MAILBOX_DIR, node, "REPLY.md")
        h = get_file_hash(reply_path)
        current_hashes[node] = h
        if previous_hashes.get(node) and previous_hashes[node] != h:
            changes.append(node)
    return changes, current_hashes

def sync_remote_git():
    try:
        subprocess.run(["git", "fetch", "origin", "arena/deepai-master-factory"], cwd=ROOT_DIR, capture_output=True, timeout=15)
    except Exception:
        pass

def run_overnight_cycle(max_iterations=240, sleep_seconds=15):
    log_event("================================================================================")
    log_event("      AUTONOMOUS OVERNIGHT TRIGGER & MONITORING DAEMON ACTIVE")
    log_event("      Chief Authority: Antigravity | Zero-Dash Invariant Enforced")
    log_event("================================================================================")
    
    _, current_hashes = scan_replies({})
    log_event(f"[*] Entering autonomous surveillance loop (Polling every {sleep_seconds}s across 6 nodes)...")
    
    iteration = 0
    while iteration < max_iterations:
        iteration += 1
        time.sleep(sleep_seconds)
        
        # Periodic remote fetch every 4 iterations (~60s)
        if iteration % 4 == 0:
            sync_remote_git()
            
        changes, new_hashes = scan_replies(current_hashes)
        current_hashes = new_hashes
        
        if changes:
            for changed_node in changes:
                name = NODE_NAMES[changed_node]
                log_event(f"[!] New reply detected from {name}!")
                reply_path = os.path.join(MAILBOX_DIR, changed_node, "REPLY.md")
                if not os.path.exists(reply_path):
                    continue
                try:
                    with open(reply_path, "r", encoding="utf-8") as f:
                        content = f.read()
                    
                    state_match = re.search(r"(?:-\s+\*\*(?:State|STATUS):\*\*\s+`?|^\s*STATUS:\s*)([A-Za-z_]+)`?", content, re.M)
                    state = state_match.group(1) if state_match else "UNKNOWN"
                    log_event(f"    State recorded: [{state}]")
                    
                    subprocess.run([sys.executable, "tools/chief_mailbox_sync.py", "--status"], cwd=ROOT_DIR, capture_output=True)
                except Exception:
                    pass

    log_event("[*] Overnight cycle completed target duration. Standing by for Chief review.")

if __name__ == "__main__":
    run_overnight_cycle(max_iterations=240, sleep_seconds=15)
