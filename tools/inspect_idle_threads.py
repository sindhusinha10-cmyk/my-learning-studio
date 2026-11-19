#!/usr/bin/env python3
"""Inspect idle thread candidates for 5-chat R2 work request setup."""
import sqlite3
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

def inspect_db(db_path, forbidden, label):
    con = sqlite3.connect(db_path)
    cur = con.cursor()

    print(f'\n========== {label} THREADS ==========')
    cur.execute('SELECT thread_id, title, created_at FROM orchestration_v2_projection_threads ORDER BY created_at DESC LIMIT 40')
    rows = cur.fetchall()
    candidates = []
    for tid, title, created in rows:
        is_delegated = 'delegated-task' in str(tid)
        is_forbidden = str(tid) in forbidden
        is_automation = '[AUTOMATION]' in str(title or '') or ('Mailbox' in str(title or '') and 'Pool' in str(title or ''))
        skip = is_forbidden or is_delegated or is_automation
        mark = 'SKIP' if skip else 'IDLE'
        reason = ''
        if is_forbidden: reason = '(forbidden-active)'
        elif is_delegated: reason = '(delegated-task-thread)'
        elif is_automation: reason = '(automation-sentinel)'
        print(f'  [{mark}] {reason} {str(tid)[:80]} | {str(title or "")[:45]}')
        if not skip:
            candidates.append({'id': tid, 'title': str(title or '')})

    print(f'\n  SCHEDULED TASKS:')
    cur.execute('SELECT task_id, thread_id, enabled, schedule_json FROM scheduled_tasks')
    for row in cur.fetchall():
        print(f'    task:{row[0]} | thread:{row[1]} | enabled:{row[2]} | {row[3]}')

    con.close()
    return candidates

mak_cands = inspect_db(MAK_DB, FORBIDDEN_MAK, 'MAK')
aniket_cands = inspect_db(ANIKET_DB, FORBIDDEN_ANIKET, 'ANIKET')

print(f'\n\nMAK idle candidates ({len(mak_cands)} total):')
for i, c in enumerate(mak_cands[:10]):
    print(f'  [{i+1}] {c["id"][:80]} | {c["title"][:45]}')

print(f'\nANIKET idle candidates ({len(aniket_cands)} total):')
for i, c in enumerate(aniket_cands[:10]):
    print(f'  [{i+1}] {c["id"][:80]} | {c["title"][:45]}')
