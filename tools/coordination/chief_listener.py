"""Chief dedicated background listener: checks for incoming mail, git updates, or task completions."""
import sys
import time
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def check_inbox():
    cmd = [sys.executable, str(ROOT / 'tools/coordination/coordination.py'), '--actor', 'chief', 'inbox']
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True)
    return res.stdout.strip()

def main():
    print("[Chief Listener] Starting background listener loop (checking every 20 seconds)...")
    checks = 0
    while True:
        try:
            # 1. Fetch remote changes silently
            subprocess.run(["git", "fetch", "origin"], cwd=str(ROOT), capture_output=True, text=True, timeout=15)
            
            # 2. Check unread structured mail for chief
            out = check_inbox()
            if out and out != "[]":
                print(f"[Chief Listener] INCOMING MAIL DETECTED FOR CHIEF:\n{out}\nExiting to trigger processing!")
                sys.exit(0)
            
            checks += 1
            if checks % 6 == 0:
                print(f"[Chief Listener] Active check #{checks}: inbox clean, origin fetched.")
                
            time.sleep(20)
        except Exception as e:
            print(f"[Chief Listener] Error: {e}", file=sys.stderr)
            time.sleep(20)

if __name__ == '__main__':
    main()
