"""Start Step 0 extraction for Economy books missing pages.json and poll to terminal.

Reads testing/economy_missing_ids.json, POSTs /api/batch-start on the live
127.0.0.1:8089 server (X-Step0-Token taken from the served index page meta tag),
then polls testing/economy_extraction_start.json job ids via their run
state.json files (authoritative, same source the server reads) until
COMPLETED/ERROR or an ~8 minute budget expires. Stdlib only.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = 'http://127.0.0.1:8089'
RUNS_ROOT = HERE.parent / 'runtime' / 'step0' / 'runs'
TERMINAL = {'COMPLETED', 'ERROR', 'INSPECTED', 'INTERRUPTED'}
BUDGET_S = 480
POLL_S = 20

book_ids = json.loads((HERE / 'economy_missing_ids.json').read_text(encoding='utf-8'))
print('books to extract:', len(book_ids))


def http(url, payload=None, token=None, timeout=30):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method='POST' if payload is not None else 'GET')
    req.add_header('Content-Type', 'application/json')
    if token:
        req.add_header('X-Step0-Token', token)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, json.loads(resp.read().decode())


# 1. CSRF token from the served index page (injected meta tag)
try:
    with urllib.request.urlopen(BASE + '/', timeout=15) as resp:
        html = resp.read().decode('utf-8', errors='replace')
except Exception as e:
    print('FATAL index page fetch failed:', e)
    sys.exit(2)
m = re.search(r'name="csrf-token" content="([0-9a-f]+)"', html)
if not m:
    m = re.search(r'const token = "([0-9a-f]{20,})"', html)
if not m:
    print('FATAL csrf token not found in served index page')
    sys.exit(3)
token = m.group(1)
print('csrf token acquired (length %d)' % len(token))

# 2. POST batch-start
started = None
try:
    status, body = http(BASE + '/api/batch-start', {
        'book_ids': book_ids, 'action': 'convert', 'engine': 'auto',
        'language': 'eng', 'workers': 2,
    }, token=token, timeout=60)
    started = {'http_status': status, 'body': body}
    print('batch-start HTTP', status)
    print('queued:', body.get('queued'), 'job_ids:', len(body.get('job_ids') or []))
    for s in body.get('skipped') or []:
        print('SKIPPED', s.get('book_id'), s.get('reason'))
except urllib.error.HTTPError as e:
    detail = e.read().decode('utf-8', errors='replace')
    started = {'http_status': e.code, 'error': detail}
    print('FATAL batch-start refused HTTP', e.code, detail)
except Exception as e:
    started = {'error': str(e)}
    print('FATAL batch-start error:', e)

(HERE / 'economy_extraction_start.json').write_text(
    json.dumps(started, indent=2), encoding='utf-8')

job_ids = (started or {}).get('body', {}).get('job_ids') or []
skipped_ids = [s.get('book_id') for s in (started or {}).get('body', {}).get('skipped') or []]
if not job_ids:
    print('No jobs queued; nothing to poll.')
    sys.exit(0)

# job id -> (book_id, run_dir) from jobs.json on disk (written by the server at start)
jobs_file = HERE.parent / 'runtime' / 'step0' / 'jobs.json'
job_meta = {}
jobs_all = json.loads(jobs_file.read_text(encoding='utf-8'))
for jid in job_ids:
    j = jobs_all.get(jid) or {}
    job_meta[jid] = (j.get('book_id'), j.get('run_dir'))


def read_state(run_dir):
    try:
        return json.loads((Path(run_dir) / 'state.json').read_text(encoding='utf-8'))
    except Exception:
        return {}


# 3. Poll state.json files until terminal or budget expires
last = {}
deadline = time.time() + BUDGET_S
while time.time() < deadline:
    time.sleep(POLL_S)
    now = {}
    for jid in job_ids:
        bid, rd = job_meta.get(jid, (None, None))
        st = read_state(rd) if rd else {}
        now[jid] = (bid, st.get('status'), st.get('phase'), st.get('error'))
    for k, v in now.items():
        if last.get(k) != v:
            print(time.strftime('%H:%M:%S'), v[1], v[0], str(v[2])[:60],
                  ('ERR:' + str(v[3])[:150]) if v[3] else '')
    last = now
    done = sum(1 for v in now.values() if v[1] in TERMINAL)
    print('progress: %d/%d terminal' % (done, len(job_ids)))
    if done == len(job_ids):
        break
else:
    print('BUDGET EXHAUSTED; some jobs not terminal')

# 4. Verify artifacts on disk for each book
verify = {}
for jid in job_ids:
    bid, rd = job_meta.get(jid, (None, None))
    if not rd:
        continue
    st = read_state(rd)
    verify[bid] = {
        'job_id': jid,
        'status': st.get('status'),
        'pages_json': (Path(rd) / 'pages.json').is_file(),
        'book_md': (Path(rd) / 'book.md').is_file(),
        'run_dir': rd,
    }
out = {
    'started': started,
    'queued': len(job_ids),
    'skipped': skipped_ids,
    'verify': verify,
    'verified_at': time.strftime('%Y-%m-%dT%H:%M:%S'),
}
(HERE / 'economy_extraction_run.json').write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding='utf-8')
for bid, v in sorted(verify.items()):
    print(('OK  ' if v['status'] == 'COMPLETED' and v['pages_json'] and v['book_md'] else 'BAD '),
          bid, v['status'], 'pages.json=', v['pages_json'], 'book.md=', v['book_md'])
print('wrote', HERE / 'economy_extraction_run.json')