#!/usr/bin/env python3
"""Get full thread IDs for all idle candidates."""
import sqlite3, json
from pathlib import Path

MAK_DB = Path(r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite')
ANIKET_DB = Path(r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')

FORBIDDEN_MAK = {
    '3391fcfd-035a-424a-a353-06df5b7efc3d',
    '64ad300b-c4af-4ca0-9e53-3d4ae9823ac4',
}
FORBIDDEN_ANIKET = {
    'e5c82501-ffc3-4466-a50b-280b379cc7a4',
    'e4e9be9d-b97f-4517-b77e-d46f55d61515',
}

def get_idle_threads(db_path, forbidden, label, limit=10):
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.execute('SELECT thread_id, title, created_at FROM orchestration_v2_projection_threads ORDER BY created_at DESC LIMIT 60')
    rows = cur.fetchall()
    
    # Get project_id and model info from scheduled_tasks for reference
    cur.execute('SELECT project_id, model_selection_json, thread_id FROM scheduled_tasks LIMIT 1')
    task_ref = cur.fetchone()
    
    con.close()
    
    print(f'\n========== {label} IDLE THREADS (FULL IDs) ==========')
    if task_ref:
        print(f'  Ref project_id: {task_ref[0]}')
        print(f'  Ref model_sel : {task_ref[1]}')
        print(f'  Ref thread_id : {task_ref[2]}')

    candidates = []
    seen = set()
    for tid, title, created in rows:
        is_delegated = 'delegated-task' in str(tid)
        is_forbidden = str(tid) in forbidden
        is_automation = '[AUTOMATION]' in str(title or '') or ('Mailbox' in str(title or '') and 'Pool' in str(title or ''))
        skip = is_forbidden or is_delegated or is_automation
        if not skip and str(tid) not in seen:
            seen.add(str(tid))
            print(f'  IDLE [{len(candidates)+1}]: {tid}')
            print(f'         title: {str(title or "")[:60]}')
            candidates.append({'id': str(tid), 'title': str(title or ''), 'created_at': created})
            if len(candidates) >= limit:
                break
    return candidates, task_ref

mak_cands, mak_ref = get_idle_threads(MAK_DB, FORBIDDEN_MAK, 'MAK', limit=7)
aniket_cands, aniket_ref = get_idle_threads(ANIKET_DB, FORBIDDEN_ANIKET, 'ANIKET', limit=7)

# Save to JSON for use by create_idle_chat_tasks.py
result = {
    'mak': {
        'candidates': mak_cands,
        'ref_project_id': mak_ref[0] if mak_ref else None,
        'ref_model_selection_json': mak_ref[1] if mak_ref else None,
    },
    'aniket': {
        'candidates': aniket_cands,
        'ref_project_id': aniket_ref[0] if aniket_ref else None,
        'ref_model_selection_json': aniket_ref[1] if aniket_ref else None,
    }
}
out = Path(r'work/coordination-v1/data/cadence/idle-thread-candidates.json')
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, indent=2), encoding='utf-8')
print(f'\nSaved to {out}')
