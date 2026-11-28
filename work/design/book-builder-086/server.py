"""Owner decision workshop; standard-library server, not the production book app."""
import hashlib
import json
import os
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from datetime import datetime, timezone
from threading import Lock

ROOT = Path(__file__).resolve().parent
STATE = Path(os.environ.get('BOOK_QNA_STATE', '.cache/book-builder-086/decisions.json')).resolve()
QUESTIONS = json.loads((ROOT / 'questions.json').read_text())
MODEL = json.loads((ROOT / 'model.json').read_text())
MUTEX = Lock()

def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {'answers': {}, 'locked': False, 'revision': 0}

def validate(answers):
    if not isinstance(answers, dict):
        raise ValueError('Answers must be an object')
    known = {q['id']: q for q in QUESTIONS}
    for key, value in answers.items():
        if key not in known or not isinstance(value, dict):
            raise ValueError('Unknown or invalid answer')
        choice, custom = value.get('choice', ''), value.get('custom', '')
        if choice not in ['', 'custom'] + known[key]['options'] or not isinstance(custom, str) or len(custom) > 12000:
            raise ValueError('Invalid choice or oversized custom answer')
    return answers

def artifact_bindings(answers):
    choice = answers.get('visual-choice', {}).get('choice')
    asset = next((a for a in MODEL['alternatives'] if a['id'] == choice), None)
    accepting = answers.get('review-final', {}).get('choice') == 'Approve this assembled example version'
    if accepting and not (
        answers.get('review-skeleton', {}).get('choice') == 'Approve this example skeleton' and
        answers.get('review-placement', {}).get('choice') == 'Approve this example placement' and
        answers.get('review-text', {}).get('choice') == 'Approve this example text version' and
        asset and answers.get('review-svg', {}).get('choice') == 'Approve selected example SVG bundle' and
        answers.get('review-images', {}).get('choice') == 'Accept no raster images for this example'
    ):
        raise ValueError('Example approval requires skeleton, placement and text approval, an actual selected/reviewed SVG bundle, and an explicit no-image decision. Production remains blocked.')
    return {'modelHash': MODEL['contentHash'], 'selectedAsset': choice if asset else None,
            'assetHash': asset['hash'] if asset else None,
            'assembledHash': hashlib.sha256(MODEL['finals'][choice].encode()).hexdigest() if asset else None,
            'scope': 'WORKSHOP_EXAMPLE_ONLY', 'productionAcceptance': 'BLOCKED'}

def complete(answers):
    return all(answers.get(q['id'], {}).get('choice') and
               (answers[q['id']]['choice'] != 'custom' or answers[q['id']].get('custom', '').strip()) for q in QUESTIONS)

class Handler(BaseHTTPRequestHandler):
    def send(self, code, obj, kind='application/json; charset=utf-8'):
        data = json.dumps(obj, ensure_ascii=False).encode() if kind.startswith('application/json') else obj
        self.send_response(code)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        route = self.path.split('?')[0]
        if route in ['/api/state', '/api/export']:
            return self.send(200, load())
        if route == '/api/questions':
            return self.send(200, QUESTIONS)
        files = {'/': ('index.html', 'text/html; charset=utf-8'), '/example': ('EXAMPLE.md', 'text/plain; charset=utf-8')}
        if route not in files:
            return self.send(404, {'error': 'Not found'})
        name, kind = files[route]
        self.send(200, (ROOT / name).read_bytes(), kind)

    def do_POST(self):
        if self.headers.get('Sec-Fetch-Site') == 'cross-site':
            return self.send(403, {'error': 'Cross-site write rejected'})
        if not self.headers.get('Content-Type', '').startswith('application/json'):
            return self.send(415, {'error': 'JSON required'})
        if self.path not in ['/api/save', '/api/lock']:
            return self.send(404, {'error': 'Not found'})
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if size < 1 or size > 400000:
                raise ValueError('Invalid request size')
            payload = json.loads(self.rfile.read(size))
            answers = validate(payload.get('answers'))
            if payload.get('modelHash') != MODEL['contentHash']:
                raise ValueError('Artifact version changed or missing. Reload before reviewing.')
            bindings = artifact_bindings(answers)
            with MUTEX:
                previous = load()
                if previous['locked']:
                    return self.send(409, {'error': 'Decisions locked. A separately authorized revision is required.'})
                if payload.get('revision') != previous['revision']:
                    return self.send(409, {'error': 'Another tab saved changes. Reload before editing.'})
                locking = self.path == '/api/lock'
                if locking and not complete(answers):
                    raise ValueError('Answer every question before locking')
                state = {'answers': answers, 'locked': locking, 'revision': previous['revision'] + 1,
                         'updated_at': datetime.now(timezone.utc).isoformat(),
                         'status': 'OWNER_DECISIONS_LOCKED' if locking else 'DRAFT', 'artifactBindings': bindings}
                if locking:
                    state['sha256'] = hashlib.sha256(json.dumps(answers, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
                STATE.parent.mkdir(parents=True, exist_ok=True)
                # Preserve each successful version, then atomically replace the live snapshot.
                (STATE.parent / ('revision-%04d.json' % state['revision'])).write_text(json.dumps(state, ensure_ascii=False, indent=2))
                temp = STATE.with_suffix('.tmp')
                temp.write_text(json.dumps(state, ensure_ascii=False, indent=2))
                temp.replace(STATE)
            self.send(200, state)
        except (ValueError, TypeError, AttributeError) as exc:
            self.send(400, {'error': str(exc)})

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '8088'))), Handler).serve_forever()
