#!/usr/bin/env python3
"""
headless_automation.py - Headless automation daemon for DeepAI/Kilo pipeline.
Runs EVERY 20 seconds using Kilo CLI (zero GUI, zero window focus).

Architecture:
  1. Polls work/coordination-v1/data/mail/<profile>/inbox/ for new mail
  2. For each unread mail, generates a prompt file and runs:
     kilo run -m <model> --prompt-file <prompt.md>
   3. Marks mail as ACKed after successful execution

Works completely headless - no GUI, no window focus, no mouse clicks.
Runs on free models via Kilo CLI.

WORKSPACE: C:\Users\AkshatSinha\Documents\avd\mppsc avd
KILO_BIN: C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe
"""

import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

# Configuration
WORKSPACE = Path(r"C:\Users\AkshatSinha\Documents\avd\mppsc avd")
KILO_BIN = r"C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe"
MAIL_DIR = WORKSPACE / "work" / "coordination-v1" / "data" / "mail"
POLL_INTERVAL = 20  # seconds
MODEL = "deepseek/deepseek-v4-flash"  # Free model via OpenRouter via Kilo

# Profile configurations: profile_name -> mailbox_dir
PROFILES = {
    "mak": WORKSPACE / "work" / "coordination-v1" / "data" / "mail" / "deepai-avd",
    "aniket": WORKSPACE / "work" / "coordination-v1" / "data" / "mail" / "deepai-aniket",
}


def load_json(path):
    """Safely load JSON file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"[{datetime.now().isoformat()}] JSON load error {path}: {e}")
        return None


def save_json(path, data):
    """Safely save JSON file."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print(f"[{datetime.now().isoformat()}] JSON save error {path}: {e}")


def get_unread_mails(mail_dir):
    """Get all unread mail files from inbox."""
    inbox_dir = mail_dir / "inbox"
    if not inbox_dir.exists():
        return []

    mails = []
    for f in sorted(inbox_dir.glob("*.json")):
        data = load_json(f)
        if data and not data.get("ack"):
            mails.append({"file": f, "data": data})
    return mails


def create_prompt_file(mail_data, profile_name):
    """Create a prompt file from mail data."""
    prompt_dir = WORKSPACE / "work" / "coordination-v1" / "data" / "prompts" / profile_name
    prompt_dir.mkdir(parents=True, exist_ok=True)

    prompt_id = f"{mail_data['data'].get('id', 'unknown')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    prompt_file = prompt_dir / f"{prompt_id}.md"

    content = f"""# Automated Mail Task: {mail_data['data'].get('subject', 'No subject')}
**Sender:** {mail_data['data'].get('sender', 'unknown')}
**Time:** {mail_data['data'].get('time', 'unknown')}
**Task ID:** {prompt_id}

## Message Body
{mail_data['data'].get('body', 'No body content')}

## Instructions
Process this message and report findings back via mail reply.
"""

    prompt_file.write_text(content, encoding="utf-8")
    return prompt_file


def run_kilo_prompt(prompt_file, model=MODEL):
    """Run kilo CLI with prompt file - headless, no GUI."""
    cmd = [
        str(KILO_BIN),
        "run",
        "-m", model,
        "--prompt-file", str(prompt_file),
    ]

    print(f"[{datetime.now().isoformat()}] Running: kilo run -m {model} --prompt-file {prompt_file}")

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        print(f"[{datetime.now().isoformat()}] Kilo timed out after 300s")
        return False

    if result.returncode == 0:
        print(f"[{datetime.now().isoformat()}] Kilo completed successfully")
        if result.stdout:
            print(f"Output: {result.stdout[:500]}")
        return True
    else:
        print(f"[{datetime.now().isoformat()}] Kilo failed (exit {result.returncode})")
        if result.stderr:
            print(f"Stderr: {result.stderr[:500]}")
        return False


def mark_as_acked(mail_file, mail_data):
    """Mark mail as acknowledged by writing ACK."""
    ack_data = {
        "id": mail_data.get("id"),
        "time": datetime.now().isoformat(),
        "ack": {
            "id": mail_data.get("id"),
            "time": datetime.now().isoformat(),
        }
    }
    save_json(mail_file, ack_data)
    print(f"[{datetime.now().isoformat()}] ACKed: {mail_data.get('id')}")


def process_profile(profile_name, mail_dir):
    """Process all unread mails for a profile."""
    print(f"\n[{datetime.now().isoformat()}] Processing profile: {profile_name}")
    mails = get_unread_mails(mail_dir)

    if not mails:
        print(f"  No unread mail for {profile_name}")
        return 0

    print(f"  Found {len(mails)} unread mail(s)")

    processed = 0
    for mail_info in mails:
        mail_data = mail_info["data"]
        print(f"  Processing: {mail_data.get('subject', 'No subject')} from {mail_data.get('sender')}")

        # Create prompt file
        prompt_file = create_prompt_file(mail_data, profile_name)

        # Run kilo CLI headless
        success = run_kilo_prompt(prompt_file, MODEL)

        if success:
            # Mark as ACKed
            mark_as_acked(mail_info["file"], mail_data)
            processed += 1

    return processed


def main():
    print(f"[{datetime.now().isoformat()}] Starting headless automation daemon")
    print(f"  Workspace: {WORKSPACE}")
    print(f"  Kilo binary: {KILO_BIN}")
    print(f"  Poll interval: {POLL_INTERVAL}s")
    print(f"  Model: {MODEL}")
    print(f"  Profiles: {list(PROFILES.keys())}")
    print("Press Ctrl+C to stop\n")

    while True:
        try:
            for profile_name, mail_dir in PROFILES.items():
                if mail_dir.exists():
                    process_profile(profile_name, mail_dir)
                else:
                    print(f"[{datetime.now().isoformat()}] Mail dir not found: {mail_dir}")

            time.sleep(POLL_INTERVAL)
        except KeyboardInterrupt:
            print("\nShutting down automation daemon...")
            break
        except Exception as e:
            print(f"[{datetime.now().isoformat()}] Error: {e}")
            time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()