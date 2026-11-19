"""
DeepAI Local Hibernation & Event-Driven Mail Waiter
Adheres strictly to OWNER-WAIT-5X2-V1, AGENTS.md, and Zero-Dash standard.
Checks remote and local inbox every 120s for up to 5 checks (10 minutes total).
Wakes up immediately on incoming mail or exits cleanly with MANUAL_RESUME_REQUIRED.
"""

import sys
import time
import subprocess
from pathlib import Path

def run_cmd(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res.stdout.strip()

def check_inbox(actor, root_dir):
    mail_dir = Path(root_dir) / "work" / "coordination-v1" / "data" / "mail" / actor
    if not mail_dir.exists():
        return []
    unacked = []
    for p in mail_dir.glob("*.json"):
        try:
            txt = p.read_text(encoding="utf-8")
            if '"ack": null' in txt or '"ack":null' in txt:
                unacked.append(p.name)
        except Exception:
            pass
    return unacked

def main():
    actor = sys.argv[1] if len(sys.argv) > 1 else "deepai-avd"
    root_dir = Path(__file__).resolve().parents[2]
    print(f"[*] DeepAI Hibernate Waiter active for actor: {actor}")
    print(f"[*] Root directory: {root_dir}")
    print("[*] Policy: OWNER-WAIT-5X2-V1 (120s interval, max 5 checks)")

    max_checks = 5
    interval = 120

    for i in range(1, max_checks + 1):
        print(f"\n[Check {i}/{max_checks} at +{ (i-1)*2 }m] Fetching remote branch updates...")
        run_cmd("git fetch --all --quiet")
        
        # Check remote work helper
        check_out = run_cmd(f"python tools/coordination/check_remote_work.py --actor {actor}")
        if check_out:
            print(f"[*] Remote check output:\n{check_out}")

        unacked = check_inbox(actor, root_dir)
        if unacked:
            print(f"\n[+] WAKEUP EVENT: Detected {len(unacked)} unacknowledged messages: {unacked}")
            print("[+] Hibernation broken successfully. Proceeding to task execution.")
            sys.exit(0)

        if i < max_checks:
            print(f"[-] No incoming mail. Hibernating for {interval}s...")
            time.sleep(interval)

    print("\n[!] 5 checks exhausted (+10 minutes elapsed). Hibernation cycle complete.")
    print("[!] Status: MANUAL_RESUME_REQUIRED (clean state preserved).")
    sys.exit(1)

if __name__ == "__main__":
    main()
