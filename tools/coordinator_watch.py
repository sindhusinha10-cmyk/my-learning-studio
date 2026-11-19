#!/usr/bin/env python3
"""Coordinator watch loop.

Owner instruction implemented here:
wait 2 minutes, then 5, then 10, then 15, then every 30 minutes for 2 hours,
and if there is no work then stop.

Cumulative wake targets in minutes: 2, 5, 10, 15, 45, 75, 105, 135.

At each wake the program snapshots the mailbox and report files, compares them
with the baseline taken when the window opened, lists open unanswered items, and
writes the result. If work is present it stops with exit code 10 so the caller
acts and opens a fresh window. If the whole window has no work it stops with 0.

Options:
    --check-only        one scan now, no sleeping
    --reset-baseline    rewrite the baseline and exit
    --restart-on-work   keep waiting after work instead of stopping
    --window-minutes N  override the last target, default 135

Zero dash invariant: no em-dashes and no en-dashes in this file.
"""

import argparse
import glob
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_DIR = os.path.join(REPO, "work", "reports", "coordinator-watch")
STATE_FILE = os.path.join(STATE_DIR, "state.json")
LOG_FILE = os.path.join(STATE_DIR, "LOG.md")
WORK_FILE = os.path.join(STATE_DIR, "WORK-FOUND.json")

WAKE_MINUTES = [2, 5, 10, 15, 45, 75, 105, 135]
OPEN_STATES = {"NEW", "DISPATCHED", "REQUEST_PUBLISHED", "IN_PROGRESS", "ACKNOWLEDGED"}


def utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def watched_files():
    patterns = [
        "work/mailboxes/*/DISPATCH.md",
        "work/mailboxes/*/REPLY.md",
        "work/mailboxes/*.md",
        "work/mailboxes/*/*/*.md",
        "work/reports/*.md",
    ]
    found = set()
    for pattern in patterns:
        for path in glob.glob(os.path.join(REPO, pattern)):
            rel = os.path.relpath(path, REPO).replace("\\", "/")
            if not rel.startswith("work/reports/coordinator-watch/"):
                found.add(rel)
    return sorted(found)


def digest(rel_path):
    with open(os.path.join(REPO, rel_path), "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def snapshot():
    return {rel: digest(rel) for rel in watched_files()}


def load_state():
    if not os.path.exists(STATE_FILE):
        return None
    with open(STATE_FILE, encoding="utf-8") as handle:
        return json.load(handle)


def save_state(state):
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(STATE_FILE, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(state, handle, indent=2, sort_keys=True)


def append_log(line):
    os.makedirs(STATE_DIR, exist_ok=True)
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("# Coordinator Watch Log\n\n")
            handle.write("Owner schedule: wakes at 2, 5, 10, 15 minutes, then every 30 minutes to 135 minutes.\n")
            handle.write("Stops when work is found (exit 10) or when the window closes with no work (exit 0).\n\n")
            handle.write("| Window | Wake | Elapsed | Result | Detail |\n")
            handle.write("| :--- | :--- | :--- | :--- | :--- |\n")
    with open(LOG_FILE, "a", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def open_items():
    """Open items are DISPATCH blocks whose status is open and whose block title
    is not yet present anywhere in the same mailbox REPLY file."""
    found = []
    for dispatch in sorted(glob.glob(os.path.join(REPO, "work", "mailboxes", "*", "DISPATCH.md"))):
        agent = os.path.basename(os.path.dirname(dispatch))
        reply_path = os.path.join(os.path.dirname(dispatch), "REPLY.md")
        reply_text = ""
        if os.path.exists(reply_path):
            with open(reply_path, encoding="utf-8", errors="replace") as handle:
                reply_text = handle.read()

        blocks = []
        current = None
        status = None
        with open(dispatch, encoding="utf-8", errors="replace") as handle:
            for raw in handle:
                line = raw.strip()
                if line.startswith("## "):
                    if current:
                        blocks.append((current, status))
                    current = line[3:].strip()
                    status = None
                elif "STATUS:" in line or "State:" in line:
                    token = line.split("STATUS:", 1)[1] if "STATUS:" in line else line.split("State:", 1)[1]
                    token = token.replace("*", "").replace("`", "").strip()
                    if token:
                        status = token.split()[0].upper()
        if current:
            blocks.append((current, status))

        for title, state in blocks:
            if state in OPEN_STATES and title not in reply_text:
                found.append({"agent": agent, "title": title, "status": state})
    return found


def scan(state):
    baseline = state["baseline"]
    current = snapshot()
    changed = sorted(rel for rel, value in current.items() if baseline.get(rel) not in (None, value))
    added = sorted(rel for rel in current if rel not in baseline)
    removed = sorted(rel for rel in baseline if rel not in current)
    items = open_items()
    return {
        "timestamp": utc_now(),
        "work": bool(changed or added or removed or items),
        "changed": changed,
        "added": added,
        "removed": removed,
        "open_items": items,
        "files_watched": len(current),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--reset-baseline", action="store_true")
    parser.add_argument("--restart-on-work", action="store_true")
    parser.add_argument("--window-minutes", type=int, default=WAKE_MINUTES[-1])
    args = parser.parse_args()

    state = load_state()
    if state is None or args.reset_baseline:
        state = {
            "window_id": datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
            "started": utc_now(),
            "baseline": snapshot(),
        }
        save_state(state)
        if args.reset_baseline:
            print("baseline reset at " + state["started"] + " with " + str(len(state["baseline"])) + " files")
            return 0

    window_id = state["window_id"]
    started = time.time()

    if args.check_only:
        result = scan(state)
        print(json.dumps(result, indent=2))
        return 10 if result["work"] else 0

    targets = [m for m in WAKE_MINUTES if m <= args.window_minutes]
    if args.window_minutes not in targets:
        targets.append(args.window_minutes)

    print("watch window " + window_id + " opened " + state["started"])
    print("wake targets, minutes: " + ", ".join(str(t) for t in targets))

    wake_index = 0
    for target_minutes in targets:
        delay = target_minutes * 60.0 - (time.time() - started)
        if delay > 0:
            time.sleep(delay)
        wake_index += 1
        elapsed = int(round((time.time() - started) / 60.0))
        result = scan(state)
        if result["work"]:
            detail = "changed=" + str(len(result["changed"]))
            detail += " added=" + str(len(result["added"]))
            detail += " open=" + str(len(result["open_items"]))
            append_log("| `" + window_id + "` | " + str(wake_index) + " | T+" + str(elapsed) + " min | WORK_FOUND | " + detail + " |")
            print(json.dumps(result, indent=2))
            with open(WORK_FILE, "w", encoding="utf-8", newline="\n") as handle:
                json.dump(result, handle, indent=2, sort_keys=True)
            if args.restart_on_work:
                state["baseline"] = snapshot()
                state["window_id"] = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
                state["started"] = utc_now()
                save_state(state)
                started = time.time()
                print("work found, baseline advanced, window restarted")
                continue
            print("work found, stopping with exit code 10")
            return 10
        append_log("| `" + window_id + "` | " + str(wake_index) + " | T+" + str(elapsed) + " min | NO_WORK | watched " + str(result["files_watched"]) + " files |")
        print("T+" + str(elapsed) + " min: no work")

    append_log("| `" + window_id + "` | end | T+" + str(targets[-1]) + " min | STOPPED_NO_WORK | window closed |")
    print("no work in the window, stopping with exit code 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
