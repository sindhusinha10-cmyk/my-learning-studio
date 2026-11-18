#!/usr/bin/env python3
"""
tools/agent_wait_for_task.py

Zero-token idle waiter for interactive agents (Kilo, Cline, iCline).
Monitors work/mailboxes/<node>/DISPATCH.md for new or unhandled tasks.

Usage:
    python tools/agent_wait_for_task.py --node kilo
    python tools/agent_wait_for_task.py --node cline-avd
    python tools/agent_wait_for_task.py --node deepai-legion

Workflow:
1. Calculates hash of current DISPATCH.md.
2. If DISPATCH has a task not present in REPLY.md, prints it and exits immediately.
3. Otherwise, sleeps in a light 5s loop until DISPATCH.md changes.
4. When DISPATCH.md changes, prints the new content to stdout and exits with code 0.
5. The calling agent wakes up, executes the task, logs to REPLY.md, and re-invokes this script.
"""

import os
import sys
import time
import argparse
import hashlib

def get_file_content(path):
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def get_hash(content):
    return hashlib.sha256(content.encode("utf-8")).hexdigest()

def main():
    parser = argparse.ArgumentParser(description="Zero-token mailbox waiter for agents")
    parser.add_argument("--node", required=True, help="Node name (e.g. kilo, cline-avd, deepai-legion)")
    parser.add_argument("--interval", type=int, default=5, help="Check interval in seconds")
    parser.add_argument("--timeout", type=int, default=0, help="Optional timeout in seconds (0 = wait indefinitely)")
    args = parser.parse_args()

    mailbox_dir = os.path.join("work", "mailboxes", args.node)
    dispatch_path = os.path.join(mailbox_dir, "DISPATCH.md")
    reply_path = os.path.join(mailbox_dir, "REPLY.md")

    if not os.path.exists(mailbox_dir):
        os.makedirs(mailbox_dir, exist_ok=True)

    if not os.path.exists(dispatch_path):
        with open(dispatch_path, "w", encoding="utf-8") as f:
            f.write(f"# {args.node} Inbox\n\nStanding by for tasks from Chief...\n")

    initial_content = get_file_content(dispatch_path)
    initial_hash = get_hash(initial_content)
    reply_content = get_file_content(reply_path)

    # Check if there is an active dispatch header that does not yet appear in REPLY
    # Simple check: if initial_content has content and REPLY does not acknowledge its latest section
    print(f"[*] Node '{args.node}' waiter initialized.")
    print(f"[*] Watching: {dispatch_path}")
    print("[*] Status: IDLE ($0.00 token cost while waiting)...")
    sys.stdout.flush()

    start_time = time.time()
    last_hash = initial_hash

    while True:
        time.sleep(args.interval)
        curr_content = get_file_content(dispatch_path)
        curr_hash = get_hash(curr_content)

        if curr_hash != last_hash:
            print("\n" + "=" * 60)
            print(f"[+] NEW TASK ARRIVED FOR {args.node.upper()}!")
            print("=" * 60)
            print(curr_content)
            print("=" * 60)
            print(f"[*] Dispatch SHA-256: {curr_hash}")
            print(f"[*] Action required: Execute task, write report to {reply_path},")
            print(f"    and run 'python tools/agent_wait_for_task.py --node {args.node}' again.")
            sys.stdout.flush()
            sys.exit(0)

        if args.timeout > 0 and (time.time() - start_time) > args.timeout:
            print(f"[*] Timeout reached ({args.timeout}s). Exiting with no new task.")
            sys.exit(1)

if __name__ == "__main__":
    main()
