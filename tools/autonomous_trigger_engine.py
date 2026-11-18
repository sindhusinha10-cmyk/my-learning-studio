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

NODES = ["deepai-avd", "deepai-legion", "kilo", "cline"]
NODE_NAMES = {
    "deepai-avd": "DeepAI_AVD",
    "deepai-legion": "DeepAI_Legion",
    "kilo": "Kilo_Lead_Helper",
    "cline": "Cline"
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
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def drop_initial_dispatches():
    log_event("[+] Initializing Chief Test Handshake Dispatches across all nodes...")
    
    # 1. DeepAI AVD
    avd_dispatch = os.path.join(MAILBOX_DIR, "deepai-avd", "DISPATCH.md")
    with open(avd_dispatch, "w", encoding="utf-8") as f:
        f.write(f"""# DeepAI AVD Inbox (Dispatches from Chief)

**Worker Node:** DeepAI_AVD  
**Supervising Authority:** Antigravity (Chief)  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## Active Dispatch: [PING-TEST-HANDSHAKE-AVD]
- **Timestamp:** {get_now_utc()}
- **Priority:** HIGH
- **Action Type:** HANDSHAKE_AND_STATION_S1_STANDBY
- **Message from Chief:**
  This is the official Chief Handshake ping. Please inspect your workload.
  - If you are BUSY: Update REPLY.md with `State: BUSY`, current task, and ETA.
  - If you are READY: Update REPLY.md with `State: IN_PROGRESS` and commence drafting Station S1 for Chapter H17 (The Great Revolt of 1857).
- **Target File:** `history/book/src/17-great-revolt-1857.html`
""")
    log_event("  -> DeepAI AVD dispatch dropped.")

    # 2. DeepAI Legion
    legion_dispatch = os.path.join(MAILBOX_DIR, "deepai-legion", "DISPATCH.md")
    with open(legion_dispatch, "w", encoding="utf-8") as f:
        f.write(f"""# DeepAI Legion Inbox (Dispatches from Chief)

**Worker Node:** DeepAI_Legion  
**Supervising Authority:** Antigravity (Chief)  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## Active Dispatch: [PING-TEST-HANDSHAKE-LEGION]
- **Timestamp:** {get_now_utc()}
- **Priority:** HIGH
- **Action Type:** HANDSHAKE_AND_STATION_S1_STANDBY
- **Message from Chief:**
  This is the official Chief Handshake ping for Stream B.
  - If you are BUSY (completing active D1/S3 workers): Update REPLY.md with `State: BUSY` and confirm workers run without disruption.
  - If you are READY: Update REPLY.md with `State: IN_PROGRESS` to stage Chapter H20 Station S1 in `work/topics/history-modern/legion/staging-h20/`.
- **Target Directory:** `work/topics/history-modern/legion/staging-h20/`
""")
    log_event("  -> DeepAI Legion dispatch dropped.")

    # 3. Kilo Lead Helper
    kilo_dispatch = os.path.join(MAILBOX_DIR, "kilo", "DISPATCH.md")
    with open(kilo_dispatch, "w", encoding="utf-8") as f:
        f.write(f"""# Kilo Inbox (Dispatches from Chief)

**Worker Node:** Kilo (Lead Technical Helper)  
**Supervising Authority:** Antigravity (Chief System Orchestrator)  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## Active Dispatch: [PING-TEST-HANDSHAKE-KILO]
- **Timestamp:** {get_now_utc()}
- **Priority:** CRITICAL
- **Action Type:** HANDSHAKE_AND_WO_H17_SVG_SUITE
- **Message from Chief:**
  This is the official Chief Handshake ping. Deploy your 4 small helpers (svg-architect, svg-builder, twin-builder, nodash-validator) on the 4 standalone SVGs for Chapter H17:
  1. `svg-h17-s1-expansion-mechanisms.svg`
  2. `svg-h17-s4-steel-frame-pyramid.svg`
  3. `svg-h17-s9-mp-1857-epicenters.svg`
  4. `svg-h17-s11-1858-constitutional-shift.svg`
- **Output Directory:** `history/assets/svg/` (mirrored to `webapp/public/assets/svg/`)
""")
    log_event("  -> Kilo Lead Helper dispatch dropped.")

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

def run_overnight_cycle(max_iterations=120, sleep_seconds=15):
    log_event("================================================================================")
    log_event("      AUTONOMOUS OVERNIGHT TRIGGER & MONITORING DAEMON ACTIVE")
    log_event("      Chief Authority: Antigravity | Zero-Dash Invariant Enforced")
    log_event("================================================================================")
    
    drop_initial_dispatches()
    
    # Commit initial dispatches
    try:
        subprocess.run(["git", "add", "work/mailboxes/"], cwd=ROOT_DIR, check=True)
        subprocess.run(["git", "commit", "-m", "chore(dispatch): drop initial Chief test handshake dispatches"], cwd=ROOT_DIR, capture_output=True)
        subprocess.run(["git", "push", "origin", "arena/deepai-master-factory"], cwd=ROOT_DIR, capture_output=True, timeout=20)
        log_event("[+] Initial dispatches committed and pushed to origin/arena/deepai-master-factory.")
    except Exception as e:
        log_event(f"[-] Commit warning: {e}")

    _, current_hashes = scan_replies({})
    
    log_event(f"[*] Entering autonomous surveillance loop (Polling every {sleep_seconds}s)...")
    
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
                with open(reply_path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                # Check state
                state_match = re.search(r"-\s+\*\*State:\*\*\s+`?([A-Za-z_]+)`?", content)
                state = state_match.group(1) if state_match else "UNKNOWN"
                log_event(f"    State recorded: [{state}]")
                
                # Update master status
                try:
                    subprocess.run([sys.executable, "tools/chief_mailbox_sync.py", "--status"], cwd=ROOT_DIR, capture_output=True)
                except Exception:
                    pass

    log_event("[*] Overnight cycle completed target duration. Standing by for Chief review.")

if __name__ == "__main__":
    drop_dispatches = "--dispatch-only" in sys.argv
    if drop_dispatches:
        drop_initial_dispatches()
    else:
        # Run 240 iterations = 1 hour default
        run_overnight_cycle(max_iterations=240, sleep_seconds=15)
