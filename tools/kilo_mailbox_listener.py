"""
tools/kilo_mailbox_listener.py

Autonomous bridge between DeepAI and Kilo in Antigravity:
1. Watches `work/topics/history-modern/h16/KILO-DISPATCH.md` for new tasks from DeepAI.
2. When DeepAI appends or updates a task, this listener triggers Kilo CLI
   (`kilo.exe run --auto ...`) in the workspace.
3. Kilo executes the instruction using its configured free models, generates the SVGs/audits,
   and writes the completion status back to `work/topics/history-modern/h16/KILO-STATUS.md`.
"""

import os
import sys
import time
import subprocess
import hashlib

DISPATCH_FILE = r"work\topics\history-modern\h16\KILO-DISPATCH.md"
STATUS_FILE = r"work\topics\history-modern\h16\KILO-STATUS.md"
KILO_EXE = r"C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.27-win32-x64\bin\kilo.exe"

def get_file_hash(path):
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def execute_kilo_task(instruction):
    print(f"[*] Dispatching task to Kilo: {instruction[:80]}...")
    cmd = [
        KILO_EXE,
        "run",
        "--auto",
        instruction
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        print("[+] Kilo executed successfully.")
        return proc.stdout
    except Exception as e:
        print(f"[-] Kilo execution failed: {e}")
        return str(e)

def main():
    print(f"[*] Kilo Mailbox Listener active.")
    print(f"[*] Watching {DISPATCH_FILE} for instructions from DeepAI...")
    last_hash = get_file_hash(DISPATCH_FILE)

    while True:
        try:
            current_hash = get_file_hash(DISPATCH_FILE)
            if current_hash and current_hash != last_hash:
                print(f"[!] New instructions detected from DeepAI in {DISPATCH_FILE}!")
                last_hash = current_hash
                
                with open(DISPATCH_FILE, "r", encoding="utf-8") as f:
                    content = f.read()

                # Trigger Kilo to process the dispatch file
                prompt = f"Execute the latest tasks specified in {DISPATCH_FILE}. Follow all constraints and write results."
                output = execute_kilo_task(prompt)

                with open(STATUS_FILE, "w", encoding="utf-8") as sf:
                    sf.write(f"# Kilo Execution Status\n\n**Last Hash:** `{current_hash}`\n\n**Output:**\n```text\n{output}\n```\n")
                print(f"[+] Status updated in {STATUS_FILE}.")

            time.sleep(5)
        except KeyboardInterrupt:
            print("\n[*] Stopping listener.")
            break
        except Exception as e:
            print(f"[-] Loop error: {e}")
            time.sleep(5)

if __name__ == "__main__":
    main()
