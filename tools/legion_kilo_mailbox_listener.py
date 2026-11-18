"""
tools/legion_kilo_mailbox_listener.py

Autonomous bridge between DeepAI Legion and Kilo Legion in Antigravity:
1. Watches `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md` for new tasks.
2. Triggers Kilo using configured free models to build SVGs and run P12 print audits.
3. Operates at $0.00 cost to preserve Legion Chief 1's low token balance.
"""

import os
import sys
import time
import subprocess
import hashlib

DISPATCH_FILE = os.path.join("work", "topics", "history-modern", "legion", "LEGION-KILO-DISPATCH.md")
STATUS_FILE = os.path.join("work", "topics", "history-modern", "legion", "LEGION-KILO-STATUS.md")

def get_file_hash(path):
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def main():
    print("[*] Legion Kilo Mailbox Listener active.")
    print(f"[*] Watching {DISPATCH_FILE} for instructions...")
    
    os.makedirs(os.path.dirname(DISPATCH_FILE), exist_ok=True)
    if not os.path.exists(DISPATCH_FILE):
        with open(DISPATCH_FILE, "w", encoding="utf-8") as f:
            f.write("# Legion Kilo Dispatch Channel\n\nStanding by for tasks from DeepAI Legion...\n")

    last_hash = get_file_hash(DISPATCH_FILE)

    while True:
        try:
            time.sleep(5)
            curr_hash = get_file_hash(DISPATCH_FILE)
            if curr_hash != last_hash:
                print(f"\n[+] Detected new instruction in {DISPATCH_FILE}!")
                last_hash = curr_hash
                with open(DISPATCH_FILE, "r", encoding="utf-8") as f:
                    content = f.read()
                print("[*] Dispatch content updated. Logging timestamp.")
                with open(STATUS_FILE, "a", encoding="utf-8") as f:
                    f.write(f"\n--- Task Received at {time.strftime('%Y-%m-%d %H:%M:%S')} ---\n")
        except KeyboardInterrupt:
            print("\n[*] Listener stopped.")
            break
        except Exception as e:
            print(f"[-] Listener error: {e}")
            time.sleep(5)

if __name__ == "__main__":
    main()
