"""Read-only coordination preview. No dispatch, inference, fetch, or canonical writes."""
import argparse
import json
import subprocess
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REF = 'refs/remotes/origin/arena/deepai-master-factory'
MAILBOXES = ('auditor-3', 'auditor3', 'deepai-avd', 'deepai-legion', 'arena-researcher2')

def git_text(*args):
    result = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True, timeout=10)
    return result.stdout if result.returncode == 0 else None

def snapshot():
    revision = git_text('rev-parse', '--verify', REF)
    revision = revision.strip() if revision else None
    records = []
    for mailbox in MAILBOXES:
        for kind in ('DISPATCH', 'REPLY'):
            path = f'work/mailboxes/{mailbox}/{kind}.md'
            text = git_text('show', f'{revision}:{path}') if revision else None
            records.append({'mailbox': mailbox, 'kind': kind, 'path': path,
                            'state': 'RECORD_FOUND_NOT_ACKNOWLEDGMENT_PROOF' if text is not None else 'NOT_FOUND',
                            'text': text[:80000] if text is not None else ''})
    return {'revision': revision, 'transport': 'LOCAL_TRACKING_REF_ONLY',
            'automatic_resume': False, 'records': records,
            'limitations': 'Refresh does not fetch Git or wake agents. Records are untrusted reported text, not authenticated approvals.'}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path
        if path == '/api/status':
            body = json.dumps(snapshot()).encode(); kind = 'application/json; charset=utf-8'
        elif path in ('/', '/index.html'):
            body = (HERE / 'index.html').read_bytes(); kind = 'text/html; charset=utf-8'
        elif path == '/api/prompt':
            body = (HERE / 'AUDITOR3-START-PROMPT.md').read_bytes(); kind = 'text/plain; charset=utf-8'
        else:
            self.send_error(404); return
        self.send_response(200)
        self.send_header('Content-Type', kind)
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors *")
        self.end_headers(); self.wfile.write(body)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    ThreadingHTTPServer(('0.0.0.0', args.port), Handler).serve_forever()
