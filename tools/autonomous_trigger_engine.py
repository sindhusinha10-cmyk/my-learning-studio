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

NODES = ["deepai-avd", "deepai-legion", "kilo", "cline-avd", "cline-legion"]
NODE_NAMES = {
    "deepai-avd": "DeepAI_AVD",
    "deepai-legion": "DeepAI_Legion",
    "kilo": "Kilo_Lead_Helper",
    "cline-avd": "Cline_AVD",
    "cline-legion": "Cline_Legion"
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
  This is the official Chief Handshake ping. Deploy your 4 small helpers on H17 SVGs.
""")
    log_event("  -> Kilo Lead Helper dispatch dropped.")

    # 4. Cline AVD
    cline_avd_dispatch = os.path.join(MAILBOX_DIR, "cline-avd", "DISPATCH.md")
    with open(cline_avd_dispatch, "w", encoding="utf-8") as f:
        f.write(f"""# Cline AVD Inbox (Dispatches from Chief)

**Worker Node:** Cline_AVD (Stream A Code & Patch Helper)  
**Supervising Authority:** Antigravity (Chief)  
**Assigned Stream:** Stream A (Chapters H16 to H19)  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## Active Dispatch: [GREETING-20261118-CLINE-AVD]
- **Timestamp:** {get_now_utc()}
- **Priority:** NORMAL
- **Action Type:** LIVE_GREETING_HANDSHAKE
- **Message from Chief & User:**
  Greetings Cline AVD! Confirm your readiness for surgical code patches on Stream A.
""")
    log_event("  -> Cline AVD dispatch dropped.")

    # 5. Cline Legion
    cline_legion_dispatch = os.path.join(MAILBOX_DIR, "cline-legion", "DISPATCH.md")
    with open(cline_legion_dispatch, "w", encoding="utf-8") as f:
        f.write(f"""# Cline Legion Inbox (Dispatches from Chief)

**Worker Node:** Cline_Legion (Stream B Code & Patch Helper)  
**Supervising Authority:** Antigravity (Chief)  
**Assigned Stream:** Stream B (Chapters H20 to H24)  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## Active Dispatch: [GREETING-20261118-CLINE-LEGION]
- **Timestamp:** {get_now_utc()}
- **Priority:** NORMAL
- **Action Type:** LIVE_GREETING_HANDSHAKE
- **Message from Chief & User:**
  Greetings Cline Legion! Confirm your readiness for surgical code patches on Stream B.
""")
    log_event("  -> Cline Legion dispatch dropped.")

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
    log_event(f"[*] Entering autonomous surveillance loop (Polling every {sleep_seconds}s across 5 nodes)...")
    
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
                    
                    state_match = re.search(r"-\s+\*\*State:\*\*\s+`?([A-Za-z_]+)`?", content)
                    state = state_match.group(1) if state_match else "UNKNOWN"
                    log_event(f"    State recorded: [{state}]")
                    
                    subprocess.run([sys.executable, "tools/chief_mailbox_sync.py", "--status"], cwd=ROOT_DIR, capture_output=True)
                except Exception:
                    pass

    log_event("[*] Overnight cycle completed target duration. Standing by for Chief review.")

if __name__ == "__main__":
    drop_dispatches = "--dispatch-only" in sys.argv
    if drop_dispatches:
        drop_initial_dispatches()
    else:
        run_overnight_cycle(max_iterations=240, sleep_seconds=15)
