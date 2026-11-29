import json
with open('mppsc new nov/runtime/step0/catalog.json') as f:
    catalog = json.load(f)
with open('mppsc new nov/runtime/step0/jobs.json') as f:
    jobs = json.load(f)

book_status = {}
for jid, job in jobs.items():
    bid = job.get('book_id')
    s = job.get('status', 'UNKNOWN')
    if bid not in book_status:
        book_status[bid] = []
    book_status[bid].append(s)

subjects = {}
for rid, info in catalog.items():
    rel = info.get('relative_path', '')
    parts = rel.replace('\\\\', '/').split('/')
    if len(parts) >= 2:
        subj = parts[1]
    else:
        subj = 'unknown'
    
    statuses = book_status.get(rid, [])
    statuses = [s for s in statuses if s != 'inspect']
    if not statuses:
        status = 'untouched'
    elif all(s == 'COMPLETED' for s in statuses):
        status = 'completed'
    elif any(s == 'ERROR' for s in statuses):
        status = 'error'
    elif any(s == 'INTERRUPTED' for s in statuses):
        status = 'interrupted'
    elif any(s == 'RUNNING' for s in statuses):
        status = 'running'
    else:
        status = 'other'
    
    if subj not in subjects:
        subjects[subj] = {'completed': 0, 'error': 0, 'interrupted': 0, 'untouched': 0, 'other': 0}
    subjects[subj][status] = subjects[subj].get(status, 0) + 1

print('Books by subject:')
for s, c in sorted(subjects.items()):
    print(f'  {s}: completed={c["completed"]}, error={c["error"]}, interrupted={c["interrupted"]}, untouched={c["untouched"]}, other={c["other"]}, total={sum(c.values())}')