"""
Universal Local Agent Hibernation & Event-Driven Mail Waiter
Supports: deepai-avd, deepai-legion, kilo, kilo-aniket, kilo-antigravity
Adheres strictly to OWNER-WAIT-5X2-V1, AGENTS.md, and Zero-Dash standard.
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
    # Check strictly the designated actor to prevent cross-actor alias bleed
    target_actors = [actor]

    unacked = []
    for act in set(target_actors):
        mail_dir = Path(root_dir) / "work" / "coordination-v1" / "data" / "mail" / act
        if not mail_dir.exists():
            continue
        for p in mail_dir.glob("*.json"):
            try:
                txt = p.read_text(encoding="utf-8")
                if '"ack": null' in txt or '"ack":null' in txt:
                    unacked.append((act, p.name))
            except Exception:
                pass
    return unacked

def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help", "help"):
        print("Usage: python tools/coordination/universal_hibernate_waiter.py [ACTOR]")
        print("Actors supported: deepai-avd, deepai-legion, kilo, kilo-aniket, kilo-antigravity (default: kilo)")
        return

    actor = sys.argv[1] if len(sys.argv) > 1 else "kilo"
    root_dir = Path(__file__).resolve().parents[2]
    print(f"[*] Universal Local Hibernation Waiter active for: {actor}")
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
            print("[+] Hibernation broken successfully. Worker ready for execution.")
            sys.exit(0)

        if i < max_checks:
            print(f"[-] No unassigned mail. Checking work pool, asking Chief, and maintaining clean context ({interval}s)...")
            time.sleep(interval)

    print("\n[!] 5 checks completed (+10 minutes elapsed).")
    print("[!] Worker instruction: Query 'python tools/coordination/coordination.py --actor " + actor + " features' to claim READY work, mail Chief, and compact context if needed.")
    print("[!] Status: READY_FOR_NEXT_WORK.")
    sys.exit(0)

if __name__ == "__main__":
    main()
