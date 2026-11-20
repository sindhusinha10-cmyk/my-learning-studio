#!/usr/bin/env python3
"""
send_automated_chat.py - Send automated prompt to DeepAI chat every 20 seconds.

Usage:
    python tools/send_automated_chat.py --target mak --message "Check work pool"
    python tools/chat_message.py --target deepai --message "Check work pool"

Note: DeepAI Code is an Electron desktop client. SQLite scheduled_tasks do NOT
execute automatically. Use chat_message.py (Win32 paste + Enter) or Windows Task
Scheduler for recurring execution.
"""

import subprocess
import sys
import time
import argparse


def send_message(target, message):
    """Send message to DeepAI desktop chat via chat_message.py."""
    result = subprocess.run(
        ["python", "tools/chat_message.py", "send", "--target", target, "--message", message],
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        print(f"[OK] {target}: {result.stdout.strip()}")
    else:
        print(f"[FAIL] {target}: {result.stderr.strip()}")
    return result.returncode == 0


def main():
    parser = argparse.ArgumentParser(description="Send automated chat message to DeepAI")
    parser.add_argument("--target", required=True, help="DeepAI target name (mak, aniket, deepai, etc.)")
    parser.add_argument("--message", required=True, help="Message to send")
    parser.add_argument("--interval", type=int, default=20, help="Interval in seconds (default: 20)")
    parser.add_argument("--once", action="store_true", help="Send once and exit")

    args = parser.parse_args()

    if args.once:
        send_message(args.target, args.message)
    else:
        print(f"Sending to {args.target} every {args.interval}s. Press Ctrl+C to stop.")
        while True:
            send_message(args.target, args.message)
            time.sleep(args.interval)


if __name__ == "__main__":
    main()