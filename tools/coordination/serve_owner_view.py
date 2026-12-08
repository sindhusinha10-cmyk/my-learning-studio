#!/usr/bin/env python3
"""Read-only owner-view adapter for the existing Learning Studio POC, not an agent runner."""
import argparse
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import subprocess
import threading
from urllib.parse import urlparse

REPO = Path(__file__).resolve().parents[2]
STUDIO = REPO / 'poc/learning-studio'
BRANCHES = ('arena/deepai-master-factory', 'arena/0bc8aeb1-mp')

def git(*args):
    p = subprocess.run(['git', '-C', str(REPO), *args], capture_output=True, text=True, timeout=40)
    if p.returncode: raise RuntimeError(p.stderr.strip()[:600])
    return p.stdout

def combine(messages):
    out = {}
    for record in messages:
        mid = record['data']['id']
        # Receiver ACK may be on its own branch before integration.
        if mid not in out or record['data'].get('ack'):
            out[mid] = record
    return sorted(out.values(), key=lambda r: (str(r['data'].get('time', '')), r['data']['id']), reverse=True)

def snapshot():
    result = {'observed_at': datetime.now(timezone.utc).isoformat(), 'refs': [], 'stories': [], 'messages': [], 'errors': [], 'runtime_presence': 'UNKNOWN: published records are not live model telemetry', 'scope': 'Read-only Git-backed POC; no dispatch, approval, claim, generation or task execution'}
    messages = []
    for branch in BRANCHES:
        ref = 'refs/remotes/origin/' + branch
        try:
            git('fetch', 'origin', '+refs/heads/' + branch + ':' + ref)
            rev = git('rev-parse', ref).strip()
            result['refs'].append({'branch': branch, 'commit': rev})
            files = git('ls-tree', '-r', '--name-only', rev, 'work/coordination-v1/data').splitlines()
            for path in files:
                if not path.endswith('.json'): continue
                if '/mail/' not in path and not (branch == BRANCHES[0] and ('/stories/' in path or path.endswith('/config.json') or path.endswith('/migration.json'))): continue
                try:
                    data = json.loads(git('show', rev + ':' + path))
                    record = {'data': data, 'commit': rev, 'path': path, 'branch': branch}
                    if '/mail/' in path: messages.append(record)
                    elif '/stories/' in path: result['stories'].append(record)
                    elif path.endswith('/config.json'): result['roster'] = data.get('agents', [])
                    elif path.endswith('/migration.json'): result['migration'] = data.get('phase', 'UNKNOWN')
                except (ValueError, KeyError, RuntimeError) as exc:
                    result['errors'].append({'path': path, 'error': str(exc)[:600]})
        except (RuntimeError, subprocess.TimeoutExpired) as exc:
            result['errors'].append({'branch': branch, 'error': str(exc)[:600]})
    result['messages'] = combine(messages)
    result['migration'] = result.get('migration', 'UNKNOWN')
    result['roster'] = result.get('roster', [])
    result['health'] = 'PARTIAL' if result['errors'] else 'FETCHED_RECORDS_ONLY'
    return result

class Store:
    def __init__(self):
        self.lock = threading.Lock()
        self.value = {'health': 'LOADING', 'stories': [], 'messages': [], 'roster': [], 'refs': [], 'errors': [], 'migration': 'UNKNOWN', 'runtime_presence': 'UNKNOWN', 'scope': 'Waiting for first Git fetch'}
    def refresh(self):
        value = snapshot()
        with self.lock: self.value = value
    def get(self):
        with self.lock: return self.value

def receipt_kind(mail):
    """Interpret receipt provenance without rewriting historical evidence or authenticating actors."""
    ack = mail.get('ack')
    if not ack:
        return 'NO_ACK_RECORDED'
    if str(ack.get('input_ref', '')).startswith('Auto-ACK by zero-token listener'):
        return 'AUTOMATED_TRANSPORT_ONLY'
    return 'ACK_RECORDED_NOT_ACCEPTANCE'

def public_state(value):
    state = {k:v for k,v in value.items() if k != 'messages'}
    state['messages'] = [{**r, 'receipt_kind': receipt_kind(r['data']), 'data': {k:v for k,v in r['data'].items() if k != 'body'}} for r in value['messages'][:100]]
    state['total_messages'] = len(value['messages'])
    state['message_limit'] = 100
    return state

def make_handler(store):
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs): super().__init__(*args, directory=str(STUDIO), **kwargs)
        def do_GET(self):
            path = urlparse(self.path).path
            if path == '/api/fleet': return self.reply(public_state(store.get()))
            if path == '/api/health':
                v = store.get(); return self.reply({k:v.get(k) for k in ('health','observed_at','errors','scope')})
            if path.startswith('/api/messages/'):
                mid = path[len('/api/messages/'):]
                if not re.fullmatch(r'[a-f0-9]{32}', mid): return self.reply({'error':'Invalid message ID'},400)
                for r in store.get()['messages']:
                    if r['data']['id'] == mid: return self.reply(r)
                return self.reply({'error':'Message not found in fetched records'},404)
            if path.startswith('/api/'): return self.reply({'error':'Unknown read-only endpoint'},404)
            # Serve only explicit POC assets, never arbitrary repository/symlink paths.
            if path not in ('/','/index.html','/app.js','/style.css','/data.json','/fleet.html','/fleet.js','/fleet.css'):
                return self.reply({'error':'Not an exposed asset'},404)
            return super().do_GET()
        def do_POST(self): self.reply({'error':'Read-only POC: mutations require approved authenticated integration'},405)
        def reply(self, value, code=200):
            body = json.dumps(value).encode()
            self.send_response(code); self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(body)
    return Handler

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',type=int,default=8782);a=p.parse_args()
    store=Store()
    def loop():
        while True:
            try: store.refresh()
            except Exception as exc:
                with store.lock: store.value={**store.value,'health':'REFRESH_FAILED','errors':[{'error':str(exc)[:600]}]}
            threading.Event().wait(120)
    threading.Thread(target=loop,daemon=True).start()
    print('Owner POC: /fleet.html. Git polling120seconds; no model wakeups or writes.',flush=True)
    ThreadingHTTPServer(('0.0.0.0',a.port),make_handler(store)).serve_forever()

if __name__ == '__main__': main()
