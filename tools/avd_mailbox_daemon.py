#!/usr/bin/env python3
"""
tools/avd_mailbox_daemon.py
Zero-Token Automated Mailbox Listener and ACK Daemon for DeepAI AVD.
Operates completely locally at $0.00 cost (0 LLM tokens).
Zero-Dash Invariant: Certified clean (0 em-dashes, 0 en-dashes).
"""

import os
import sys
import time
import json
import uuid
import datetime
import subprocess
import argparse

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAIL_DIR = os.path.join(ROOT_DIR, "work", "coordination-v1", "data", "mail", "deepai-avd")
REPLY_FILE = os.path.join(ROOT_DIR, "work", "mailboxes", "deepai-avd", "REPLY.md")
DISPATCH_FILE = os.path.join(ROOT_DIR, "work", "mailboxes", "deepai-avd", "DISPATCH.md")

def get_now_utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f+00:00")

def get_formatted_time():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

def git_command(args, allow_fail=False):
    try:
        res = subprocess.run(["git"] + args, cwd=ROOT_DIR, capture_output=True, text=True, timeout=60)
        return res.returncode == 0, res.stdout.strip(), res.stderr.strip()
    except Exception as e:
        if not allow_fail:
            print(f"[-] Git command error: {e}")
        return False, "", str(e)

def sync_remote():
    ok, stdout, stderr = git_command(["pull", "--no-rebase", "origin", "arena/deepai-master-factory"], allow_fail=True)
    if ok:
        if "Already up to date" not in stdout:
            print(f"[+] Git pulled updates from origin: {stdout}")
    else:
        print(f"[*] Git pull status: {stderr or stdout}")

def process_unacked_mail():
    if not os.path.exists(MAIL_DIR):
        return 0

    new_acks = []
    for fname in sorted(os.listdir(MAIL_DIR)):
        if not fname.endswith(".json"):
            continue
        fpath = os.path.join(MAIL_DIR, fname)
        try:
            with open(fpath, "r", encoding="utf-8-sig") as f:
                data = json.load(f)
        except Exception as e:
            print(f"[-] Error reading {fname}: {e}")
            continue

        if data.get("ack") is None:
            mail_id = data.get("id", fname.replace(".json", ""))
            sender = data.get("sender", "unknown")
            subject = data.get("subject", "No subject")
            
            ack_id = uuid.uuid4().hex
            now_iso = get_now_utc()
            ack_obj = {
                "id": ack_id,
                "time": now_iso,
                "actor": "deepai-avd",
                "kind": "RECEIVER_ACK",
                "message": mail_id,
                "input_ref": f"Auto-ACK by zero-token listener; sender: {sender}; subject: {subject}"
            }
            data["ack"] = ack_obj

            try:
                with open(fpath, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                new_acks.append((mail_id, sender, subject, ack_id))
                print(f"[+] Acknowledged message {mail_id} from {sender} (0 tokens used).")
            except Exception as e:
                print(f"[-] Failed to write ACK for {fname}: {e}")

    if new_acks and os.path.exists(REPLY_FILE):
        try:
            with open(REPLY_FILE, "a", encoding="utf-8") as f:
                f.write(f"\n\n---\n\n## Automated Zero-Token Mailbox Acknowledgment [{get_formatted_time()}]\n")
                f.write(f"- **Worker:** DeepAI AVD Zero-Token Listener Daemon\n")
                f.write(f"- **Cost Overhead:** $0.00 (0 LLM Tokens Consumed)\n")
                f.write(f"- **Acknowledged Messages:**\n")
                for mail_id, sender, subject, ack_id in new_acks:
                    f.write(f"  * Mail ID `{mail_id}` from `{sender}`: \"{subject}\" (ACK ID: `{ack_id}`)\n")
        except Exception as e:
            print(f"[-] Failed to append to REPLY.md: {e}")

    return len(new_acks)

def push_acks():
    ok, out, _ = git_command(["status", "--porcelain"])
    if not ok or not out:
        return

    git_command(["add", "work/coordination-v1/data/mail/deepai-avd/*.json"])
    git_command(["add", "work/mailboxes/deepai-avd/REPLY.md"])
    
    commit_ok, _, _ = git_command(["commit", "-m", "chore(mail): auto-ack incoming mail for deepai-avd via zero-token listener"])
    if commit_ok:
        push_ok, p_out, p_err = git_command(["push", "origin", "arena/deepai-master-factory"])
        if push_ok:
            print("[+] Successfully pushed automated ACKs to remote.")
        else:
            print(f"[-] Push failed: {p_err}")

def run_loop(interval=60):
    print(f"[*] DeepAI AVD Zero-Token Mailbox Daemon started.")
    print(f"[*] Polling interval: {interval} seconds. Token cost per poll: $0.00.")
    print(f"[*] Watching mailbox: {MAIL_DIR}")

    while True:
        try:
            sync_remote()
            acked_count = process_unacked_mail()
            if acked_count > 0:
                push_acks()
            time.sleep(interval)
        except KeyboardInterrupt:
            print("\n[*] Stopping listener.")
            break
        except Exception as e:
            print(f"[-] Daemon loop error: {e}")
            time.sleep(interval)

def main():
    parser = argparse.ArgumentParser(description="Zero-Token Mailbox Listener for DeepAI AVD")
    parser.add_argument("--interval", type=int, default=60, help="Poll interval in seconds (default: 60)")
    parser.add_argument("--single-run", action="store_true", help="Run once and exit without looping")
    args = parser.parse_args()

    if args.single_run:
        sync_remote()
        count = process_unacked_mail()
        if count > 0:
            push_acks()
        print(f"[*] Single run complete. {count} message(s) acknowledged.")
    else:
        run_loop(interval=args.interval)

if __name__ == "__main__":
    main()
