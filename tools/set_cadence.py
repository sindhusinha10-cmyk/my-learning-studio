#!/usr/bin/env python3
import sys, os, sqlite3, json, datetime, argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CADENCE_DIR = REPO_ROOT / "work/coordination-v1/data/cadence"
CADENCE_DIR.mkdir(parents=True, exist_ok=True)

PROFILES = {
    "deepai-avd": Path(os.environ.get("USERPROFILE", "C:/Users/AkshatSinha")) / ".deepai-code/userdata/statev2.sqlite",
    "deepai-aniket": Path(os.environ.get("USERPROFILE", "C:/Users/AkshatSinha")) / ".deepai-code-clone01/userdata/statev2.sqlite"
}

# Idle backoff ladder in seconds: 2m (120s) -> 3m (180s) -> 5m (300s) -> 15m (900s)
IDLE_LADDER_SECONDS = [120, 180, 300, 900]
WORKING_CADENCE_SECONDS = 900

def set_cadence(actor: str, state: str):
    db_path = PROFILES.get(actor)
    if not db_path or not db_path.exists():
        print(f"Error: Database not found for actor {actor} at {db_path}")
        return

    state_file = CADENCE_DIR / f"{actor}.json"
    idle_count = 0
    if state_file.exists():
        try:
            data = json.loads(state_file.read_text(encoding="utf-8"))
            idle_count = data.get("idle_count", 0)
        except Exception:
            idle_count = 0

    if state == "working":
        idle_count = 0
        interval_sec = WORKING_CADENCE_SECONDS
    else:
        # Idle: climb the ladder
        ladder_idx = min(idle_count, len(IDLE_LADDER_SECONDS) - 1)
        interval_sec = IDLE_LADDER_SECONDS[ladder_idx]
        idle_count += 1

    state_file.write_text(json.dumps({
        "actor": actor,
        "state": state,
        "idle_count": idle_count,
        "interval_seconds": interval_sec,
        "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
    }, indent=2), encoding="utf-8")

    interval_ms = interval_sec * 1000
    schedule_json = json.dumps({"type": "interval", "everyMs": interval_ms})
    
    # Calculate next_run_at
    now = datetime.datetime.now(datetime.timezone.utc)
    next_run = now + datetime.timedelta(seconds=interval_sec)
    next_run_iso = next_run.strftime("%Y-%m-%dT%H:%M:%S.000Z")

    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.execute("""
        UPDATE scheduled_tasks
        SET schedule_json = ?,
            next_run_at = ?,
            last_run_status = 'pending'
        WHERE task_id LIKE 'scheduled-task:%'
    """, (schedule_json, next_run_iso))
    con.commit()
    con.close()

    print(f"[{actor.upper()}] State: {state.upper()} | Next Run in {interval_sec}s ({interval_sec//60}m) | Next Run At: {next_run_iso} | everyMs: {interval_ms}")

def trigger_now(actor: str):
    db_path = PROFILES.get(actor)
    if not db_path or not db_path.exists():
        return
    now = datetime.datetime.now(datetime.timezone.utc)
    # Trigger 5 seconds in the past so scheduler ticks immediately
    past_iso = (now - datetime.timedelta(seconds=5)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.execute("""
        UPDATE scheduled_tasks
        SET next_run_at = ?,
            last_run_status = 'pending'
        WHERE task_id LIKE 'scheduled-task:%'
    """, (past_iso,))
    con.commit()
    con.close()
    print(f"[{actor.upper()}] Triggered NOW: next_run_at set to {past_iso}")

def main():
    parser = argparse.ArgumentParser(description="Adaptive Cadence Controller for DeepAI Scheduled Tasks")
    parser.add_argument("--actor", choices=["deepai-avd", "deepai-aniket", "all"], required=True)
    parser.add_argument("--state", choices=["idle", "working"], default="idle")
    parser.add_argument("--now", action="store_true", help="Trigger run immediately")
    args = parser.parse_args()

    actors = ["deepai-avd", "deepai-aniket"] if args.actor == "all" else [args.actor]
    for act in actors:
        if args.now:
            trigger_now(act)
        else:
            set_cadence(act, args.state)

if __name__ == "__main__":
    main()
