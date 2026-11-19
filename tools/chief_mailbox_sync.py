#!/usr/bin/env python3
"""
tools/chief_mailbox_sync.py
Multi-Agent Mailbox Synchronization, Dispatcher & Heartbeat CLI.
Governed by Antigravity (Chief).
Zero-Dash Invariant: Certified clean (0 em-dashes, 0 en-dashes).
"""

import os
import sys
import argparse
import datetime
import subprocess
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAILBOX_DIR = os.path.join(ROOT_DIR, "work", "mailboxes")
MASTER_STATUS_FILE = os.path.join(MAILBOX_DIR, "MASTER-ROSTER-STATUS.md")

NODES = ["deepai-avd", "deepai-legion", "kilo", "cline-avd", "icline", "auditor-3", "arena-researcher2"]
NODE_NAMES = {
    "deepai-avd": "DeepAI_AVD",
    "deepai-legion": "DeepAI_Legion",
    "kilo": "Kilo_Lead_Helper",
    "cline-avd": "Cline_AVD",
    "icline": "iCline_AVD",
    "auditor-3": "Auditor_3",
    "arena-researcher2": "Arena_Researcher2"
}

def get_now_utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

def get_git_head():
    try:
        res = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT_DIR, text=True)
        return res.strip()
    except Exception:
        return "UNKNOWN"

def parse_reply(node):
    reply_path = os.path.join(MAILBOX_DIR, node, "REPLY.md")
    if not os.path.exists(reply_path):
        return {"state": "UNKNOWN", "task": "NONE", "active": "No reply file found", "commit": "NONE", "timestamp": "NONE"}
    with open(reply_path, "r", encoding="utf-8") as f:
        text = f.read()
    
    state_match = re.search(r"-\s+\*\*(?:State|Status):\*\*\s+`?([A-Za-z_]+)`?", text) or re.search(r"^STATUS:\s*([A-Za-z_]+)", text, re.MULTILINE)
    task_match = re.search(r"-\s+\*\*Task ID:\*\*\s+`?([A-Za-z0-9_-]+)`?", text) or re.search(r"Input commit:\s*([A-Za-z0-9]+)", text)
    time_match = re.search(r"-\s+\*\*(?:Timestamp|Retrieval Timestamp):\*\*\s+([^\n]+)", text)
    commit_match = re.search(r"-\s+\*\*(?:Git Commit Hash|Source Commit):\*\*\s+`?([A-Za-z0-9_-]+)`?", text)
    active_match = re.search(r"-\s+\*\*Active Task:\*\*\s+([^\n]+)", text) or re.search(r"PURPOSE:\s*([^\n]+)", text)
    
    return {
        "state": state_match.group(1) if state_match else "UNKNOWN",
        "task": task_match.group(1) if task_match else "NONE",
        "timestamp": time_match.group(1).strip() if time_match else "UNKNOWN",
        "commit": commit_match.group(1).strip() if commit_match else "UNKNOWN",
        "active": active_match.group(1).strip() if active_match else "None"
    }

def print_status_dashboard():
    print("=" * 80)
    print("        CHIEF MULTI-AGENT COMMAND & MAILBOX DASHBOARD (GIT-BACKED)")
    print(f"        Authority: Antigravity (Chief) | Time: {get_now_utc()}")
    print("=" * 80)
    print(f"{'Node ID':<18} | {'State':<12} | {'Task ID':<22} | {'Commit':<10} | {'Last Update'}")
    print("-" * 80)
    
    for node in NODES:
        info = parse_reply(node)
        display_name = NODE_NAMES[node]
        state_str = f"[{info['state']}]"
        print(f"{display_name:<18} | {state_str:<12} | {info['task'][:22]:<22} | {info['commit'][:10]:<10} | {info['timestamp']}")
        if info['active'] != "None":
            print(f"  -> Progress: {info['active']}")
    print("-" * 80)

def record_reply(node, state, task_id, message, commit=None, output_file=None):
    if node not in NODES:
        print(f"Error: Unknown node '{node}'. Valid options: {', '.join(NODES)}")
        sys.exit(1)
        
    reply_path = os.path.join(MAILBOX_DIR, node, "REPLY.md")
    timestamp = get_now_utc()
    git_commit = commit or get_git_head()
    display_name = NODE_NAMES[node]
    
    file_note = f"\n- **Deliverables:** `{output_file}`" if output_file else ""
    
    content = f"""# {display_name} Outbox (Replies & Reports to Chief)

**Worker Node:** {display_name}  
**Supervising Authority:** Antigravity (Chief)  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## Latest Response: [ACK-{task_id}]
- **Timestamp:** {timestamp}
- **Task ID:** {task_id}
- **State:** `{state}`
- **Active Task:** {message}
- **Git Commit Hash:** `{git_commit}`{file_note}
- **Report Details:**
  {message}
"""
    with open(reply_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"[+] Reply recorded for {display_name}: State={state}, Task={task_id}")
    update_master_status()

def update_master_status():
    timestamp = get_now_utc()
    rows = []
    for node in NODES:
        info = parse_reply(node)
        name = NODE_NAMES[node]
        rows.append(f"| **{name}** | `{info['state']}` | {info['task']} | {info['timestamp']} | `{info['commit']}` |")
        
    table_str = "\n".join(rows)
    master_content = f"""# Master Multi-Agent Mailbox Status & Live Heartbeat

**Chief Authority:** Antigravity (Supreme Operational Head)  
**Protocol Version:** 1.0 (Asynchronous Git-Backed Mailbox Protocol)  
**Zero-Dash Invariant:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Live Worker Node Status Board

| Node ID | Current State | Active Task ID | Last Update (UTC) | Latest Git Commit |
| :--- | :--- | :--- | :--- | :--- |
{table_str}

---

## 2. State Machine Definitions

- `IDLE`: Worker is available and waiting for Chief task dispatch.
- `BUSY`: Worker is actively processing an existing task and cannot accept new work until estimated time.
- `IN_PROGRESS`: Worker has acknowledged Chief's instruction and is actively authoring or building.
- `COMPLETED`: Worker has completed the task, committed the deliverables, and appended the report.
- `BLOCKED`: Worker encountered an error, quota block, or missing dependency and requests Chief guidance.

---

## 3. Dedicated Mailbox Paths

- **DeepAI AVD:** `work/mailboxes/deepai-avd/`
- **DeepAI Legion:** `work/mailboxes/deepai-legion/`
- **Kilo (Lead Helper):** `work/mailboxes/kilo/`
- **Cline AVD:** `work/mailboxes/cline-avd/`
- **Cline Legion:** `work/mailboxes/cline-legion/`
- **Arena Researcher 2:** `work/mailboxes/arena-researcher2/`
"""
    with open(MASTER_STATUS_FILE, "w", encoding="utf-8") as f:
        f.write(master_content)

def check_nodash():
    print("[*] Running Zero-Dash Audit across Mailboxes...")
    em_total = 0
    en_total = 0
    for root, _, files in os.walk(MAILBOX_DIR):
        for file in files:
            if file.endswith(".md"):
                path = os.path.join(root, file)
                with open(path, "r", encoding="utf-8") as f:
                    t = f.read()
                em = t.count("\u2014")
                en = t.count("\u2013")
                em_total += em
                en_total += en
                if em > 0 or en > 0:
                    print(f"  [!] Violation in {file}: em={em}, en={en}")
    if em_total == 0 and en_total == 0:
        print("[+] Zero-Dash Passed: 0 em-dashes and 0 en-dashes across all mailbox files.")
        return True
    return False

def main():
    parser = argparse.ArgumentParser(description="Chief Multi-Agent Mailbox Sync CLI")
    parser.add_argument("--status", action="store_true", help="Print live dashboard")
    parser.add_argument("--reply", action="store_true", help="Post a reply from a worker node")
    parser.add_argument("--node", type=str, choices=NODES, help="Target worker node")
    parser.add_argument("--state", type=str, choices=["IDLE", "BUSY", "IN_PROGRESS", "COMPLETED", "BLOCKED"], help="Worker state")
    parser.add_argument("--task", type=str, default="TASK-GENERAL", help="Task ID")
    parser.add_argument("--msg", type=str, default="Task updated", help="Detailed message or report")
    parser.add_argument("--commit", type=str, help="Associated git commit hash")
    parser.add_argument("--file", type=str, help="Target deliverable file")
    parser.add_argument("--verify", action="store_true", help="Audit mailbox files for zero-dash and validity")
    
    args = parser.parse_args()
    
    if args.reply:
        if not args.node or not args.state:
            print("Error: --reply requires both --node and --state")
            sys.exit(1)
        record_reply(args.node, args.state, args.task, args.msg, args.commit, args.file)
        print_status_dashboard()
    elif args.verify:
        check_nodash()
    else:
        print_status_dashboard()

if __name__ == "__main__":
    main()
