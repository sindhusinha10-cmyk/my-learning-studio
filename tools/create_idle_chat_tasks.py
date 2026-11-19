#!/usr/bin/env python3
"""
create_idle_chat_tasks.py
--------------------------
Creates scheduled_tasks entries in each DeepAI statev2.sqlite for
5 (or as many as available) idle chat threads.

Each idle chat independently:
  1. Mails researcher2 asking for a new chapter baseline assignment.
  2. Waits for a reply with adaptive cadence: 2m -> 3m -> 5m -> 15m.
  3. If no reply after 15m cycle (3+ unanswered cycles), self-analyzes
     the R2 branch and story pool, then mails Chief with a concrete plan
     and waits for Chief approval before claiming any work.

DOES NOT TOUCH:
  - Active authoring chats (3391fcfd Mak, e5c82501 Aniket)
  - Automation sentinel chats (64ad300b Mak, e4e9be9d Aniket)
"""
import sqlite3, json, datetime, uuid
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CADENCE_DIR = REPO_ROOT / "work/coordination-v1/data/cadence"
CADENCE_DIR.mkdir(parents=True, exist_ok=True)

FORBIDDEN_MAK = {
    '3391fcfd-035a-424a-a353-06df5b7efc3d',
    '64ad300b-c4af-4ca0-9e53-3d4ae9823ac4',
}
FORBIDDEN_ANIKET = {
    'e5c82501-ffc3-4466-a50b-280b379cc7a4',
    'e4e9be9d-b97f-4517-b77e-d46f55d61515',
}

PROFILES = {
    'deepai-avd': {
        'db': Path(r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'),
        'forbidden': FORBIDDEN_MAK,
        'project_id': 'mcp:17b70cfd-afe4-444c-8bff-58007ca58283',
        'model_selection_json': '{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}',
    },
    'deepai-aniket': {
        'db': Path(r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite'),
        'forbidden': FORBIDDEN_ANIKET,
        'project_id': '99a659b0-93ed-44e9-89a4-6fd601cd92bd',
        'model_selection_json': '{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}',
    }
}

TARGET_IDLE_CHATS = 5
# Adaptive cadence: 2m -> 3m -> 5m -> 15m (repeats at 15m)
INITIAL_INTERVAL_MS = 120_000  # 2 minutes

def build_idle_r2_request_prompt(actor: str, chat_label: str, slot_index: int) -> str:
    """
    Builds the prompt injected into each idle chat.
    Each slot has a slightly different stagger offset for the R2 mail subject
    so Chief sees distinct threads.
    """
    return f"""IDLE WORK REQUEST CADENCE - SLOT {slot_index} (ACTOR: {actor})

You are an idle background worker for {actor}. Your job is to request chapter baseline work from Researcher 2 through the mail coordination system, then report to Chief.

=== STEP 1: CHECK IF WORK ALREADY IN PROGRESS ===
Before mailing R2, check your own inbox first:
  python tools/coordination/coordination.py --actor {actor} inbox

If a valid assignment already exists in your inbox with state ASSIGNED or IN_PROGRESS, work on it via subagent and skip Step 2.

=== STEP 2: MAIL RESEARCHER 2 FOR WORK ===
If no active assignment, send a work request mail:
  Subject: "WORK REQUEST SLOT {slot_index}: {actor} idle chat requesting chapter baseline assignment"
  
  python tools/coordination/coordination.py --actor {actor} send --to researcher2 --subject "WORK REQUEST SLOT {slot_index}: {actor} idle chat requesting chapter baseline assignment" --body-file work/coordination-v1/data/cadence/{actor}-slot{slot_index}-request-body.txt

Create the body file first with content like:
  "I am {actor} idle worker slot {slot_index}. I am ready to begin a new chapter baseline research assignment. Please assign me a PROPOSED story from the work pool. I will spawn a specialist subagent (DeepAI delegate-task or Kilo CLI) to do the actual research. Zero dashes invariant applies."

=== STEP 3: ADAPTIVE WAIT AND ESCALATION ===
After mailing R2, wait and check reply on this adaptive cadence:
  - Check 1: Wait 2 minutes, then check inbox
  - Check 2: If no reply, wait 3 more minutes, check inbox
  - Check 3: If no reply, wait 5 more minutes, check inbox
  - Check 4+: If still no reply after 15 minutes total, go to Step 4

Track unanswered cycles:
  python tools/set_cadence.py --actor {actor} --state idle

=== STEP 4: SELF-ANALYSIS FALLBACK (if R2 doesn't reply after 15m) ===
If researcher2 has not replied after 3+ unanswered check cycles:

  4a. INSPECT R2 BRANCH for proposed stories:
      git fetch origin
      git log --oneline origin/arena/0bc8aeb1-mp -5
      python tools/coordination/coordination.py --actor {actor} list-stories 2>/dev/null || python -c "import json,pathlib; stories=[json.loads(f.read_text()) for f in pathlib.Path('work/coordination-v1/data/stories').glob('*.json') if f.exists()]; proposed=[s for s in stories if s.get('state') in ('PROPOSED','READY','IN_REVIEW')]; print(json.dumps(proposed[:5], indent=2))"

  4b. DRAFT ANALYSIS MAIL TO CHIEF:
      Write your findings to: work/coordination-v1/data/cadence/{actor}-slot{slot_index}-chief-analysis.txt
      
      Format:
        "SLOT {slot_index} SELF-ANALYSIS: R2 has not replied after [N] cycles.
         I found these unassigned/proposed stories: [list story IDs and titles].
         My recommendation: Start with [story_id] because [specific reason].
         Requesting Chief approval before claiming or delegating any work."

  4c. SEND ANALYSIS TO CHIEF (do not start work without Chief reply):
      python tools/coordination/coordination.py --actor {actor} send --to chief --subject "SLOT {slot_index} SELF-ANALYSIS: Ready to work, R2 unresponsive" --body-file work/coordination-v1/data/cadence/{actor}-slot{slot_index}-chief-analysis.txt

  4d. WAIT FOR CHIEF APPROVAL:
      Do not claim, begin, or delegate any work until Chief replies with explicit approval.
      Check chief reply in next cadence cycle.

=== STEP 5: EXECUTE APPROVED WORK VIA SUBAGENT (never execute directly) ===
When Chief or R2 assigns work:
  - DO NOT do the raw research, file reading, or manuscript editing yourself.
  - SPAWN A SPECIALIST SUBAGENT using DeepAI native delegate-task MCP:
      Use tool: delegate-task
      Model: deepai/deepseek-v4.1-flash or free Kilo route
      Prompt: include full assignment details, zero-dash invariant, source boundary rules
  - Record the actual run_id returned by the tool.
  - If subagent unavailable: report CHILD_UNAVAILABLE to Chief and wait.
  - Monitor subagent output and report verdict to Chief when done.

=== CADENCE MANAGEMENT ===
After each cycle, run the adaptive cadence controller:
  - If work is in progress: python tools/set_cadence.py --actor {actor} --state working
  - If idle/waiting:        python tools/set_cadence.py --actor {actor} --state idle

ZERO-DASH INVARIANT: All authored text must contain zero U+2014 and zero U+2013 characters.
"""


def get_idle_threads(db_path: Path, forbidden: set, label: str) -> list:
    """Return list of idle thread IDs (not forbidden, not delegated, not automation)."""
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.execute('SELECT thread_id, title FROM orchestration_v2_projection_threads ORDER BY created_at DESC LIMIT 60')
    rows = cur.fetchall()
    con.close()

    seen = set()
    candidates = []
    for tid, title in rows:
        if str(tid) in seen:
            continue
        is_delegated = 'delegated-task' in str(tid)
        is_forbidden = str(tid) in forbidden
        is_automation = '[AUTOMATION]' in str(title or '') or ('Mailbox' in str(title or '') and 'Pool' in str(title or ''))
        if not is_forbidden and not is_delegated and not is_automation:
            candidates.append({'id': str(tid), 'title': str(title or '')})
            seen.add(str(tid))
    return candidates


def get_existing_idle_task_ids(db_path: Path, active_thread_ids: set) -> set:
    """Return set of task_ids that are already scheduled for idle chats."""
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.execute('SELECT task_id, thread_id FROM scheduled_tasks')
    rows = cur.fetchall()
    con.close()
    # Return thread_ids that have scheduled tasks but are NOT the main automation
    existing = set()
    for task_id, thread_id in rows:
        if thread_id not in active_thread_ids:
            existing.add(str(thread_id))
    return existing


def insert_idle_task(db_path: Path, project_id: str, model_sel: str,
                     thread_id: str, actor: str, slot_index: int, prompt: str):
    """Insert a new scheduled_task row for an idle chat thread."""
    task_id = f'scheduled-task:idle-r2-{actor}-slot{slot_index}-{uuid.uuid4().hex[:8]}'
    now = datetime.datetime.now(datetime.timezone.utc)
    # Stagger start times: slot 1 starts in 30s, slot 2 in 60s, etc.
    stagger_secs = 30 + (slot_index - 1) * 30
    next_run = now + datetime.timedelta(seconds=stagger_secs)
    next_run_iso = next_run.strftime('%Y-%m-%dT%H:%M:%S.000Z')
    created_iso = now.strftime('%Y-%m-%dT%H:%M:%S.000Z')
    schedule_json = json.dumps({'type': 'interval', 'everyMs': INITIAL_INTERVAL_MS})

    workspace_strategy_json = '{"type":"root"}'
    runtime_mode = 'full-access'
    interaction_mode = 'default'
    created_by = 'agent'
    creation_source = 'mcp'
    updated_iso = created_iso

    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.execute('''
        INSERT OR REPLACE INTO scheduled_tasks
        (task_id, title, prompt, enabled, schedule_json, project_id, thread_id,
         workspace_strategy_json, model_selection_json, runtime_mode, interaction_mode,
         created_by, creation_source, created_at, updated_at,
         next_run_at, last_run_at, last_run_status, last_run_error, run_count)
        VALUES (?, ?, ?, 1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, 'pending', NULL, 0)
    ''', (
        task_id,
        f'[IDLE-R2] {actor} Slot {slot_index} - Work Request',
        prompt,
        schedule_json,
        project_id,
        thread_id,
        workspace_strategy_json,
        model_sel,
        runtime_mode,
        interaction_mode,
        created_by,
        creation_source,
        created_iso,
        updated_iso,
        next_run_iso,
    ))
    con.commit()
    con.close()
    return task_id


def setup_idle_tasks(profile_key: str, config: dict, dry_run: bool = False) -> dict:
    db_path = config['db']
    forbidden = config['forbidden']
    project_id = config['project_id']
    model_sel = config['model_selection_json']

    if not db_path.exists():
        print(f'[SKIP] {profile_key}: DB not found at {db_path}')
        return {}

    idle_threads = get_idle_threads(db_path, forbidden, profile_key)
    n_available = len(idle_threads)
    n_target = min(TARGET_IDLE_CHATS, n_available)

    print(f'\n[{profile_key.upper()}] Found {n_available} idle threads, targeting {n_target}')

    # Check which threads already have idle task entries
    existing_idle_threads = get_existing_idle_task_ids(db_path, forbidden)

    created = []
    slot = 1
    for thread in idle_threads[:n_target]:
        tid = thread['id']
        if tid in existing_idle_threads:
            print(f'  Slot {slot}: SKIP (already has scheduled task) | {tid[:60]}')
        else:
            prompt = build_idle_r2_request_prompt(profile_key, thread['title'], slot)
            if dry_run:
                print(f'  Slot {slot}: DRY-RUN would create task for thread | {tid[:60]}')
            else:
                task_id = insert_idle_task(db_path, project_id, model_sel, tid, profile_key, slot, prompt)
                print(f'  Slot {slot}: CREATED task {task_id}')
                print(f'           thread: {tid[:70]}')
                created.append({'slot': slot, 'task_id': task_id, 'thread_id': tid})
        slot += 1

    result = {
        'actor': profile_key,
        'idle_threads_found': n_available,
        'slots_targeted': n_target,
        'tasks_created': created,
        'threads_assigned': [t['id'] for t in idle_threads[:n_target]]
    }
    return result


def main():
    import argparse
    parser = argparse.ArgumentParser(description='Create idle R2 work request tasks in DeepAI statev2.sqlite')
    parser.add_argument('--dry-run', action='store_true', help='Preview without writing to DB')
    parser.add_argument('--actor', choices=['deepai-avd', 'deepai-aniket', 'all'], default='all')
    args = parser.parse_args()

    actors = list(PROFILES.keys()) if args.actor == 'all' else [args.actor]
    all_results = {}

    for actor in actors:
        config = PROFILES[actor]
        result = setup_idle_tasks(actor, config, dry_run=args.dry_run)
        all_results[actor] = result

    # Save assignment manifest
    if not args.dry_run:
        manifest_path = CADENCE_DIR / 'idle-r2-task-manifest.json'
        manifest_path.write_text(json.dumps(all_results, indent=2), encoding='utf-8')
        print(f'\nManifest saved: {manifest_path}')

    print('\n=== SUMMARY ===')
    for actor, result in all_results.items():
        n_created = len(result.get('tasks_created', []))
        print(f'  {actor}: {result.get("idle_threads_found", 0)} idle threads found, {n_created} new tasks created')
    
    return all_results


if __name__ == '__main__':
    main()
