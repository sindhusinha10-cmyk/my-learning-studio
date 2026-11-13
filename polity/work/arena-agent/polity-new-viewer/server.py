#!/usr/bin/env python3
"""Read-only, allowlisted local preview of the Polity New blueprint inventory."""
from collections import Counter
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse
import argparse

ROOT = Path(__file__).resolve().parents[4]
MANIFEST = ROOT / 'polity-New/01-blueprints/BLUEPRINT-COVERAGE-MANIFEST-01.json'
PACKET = 'polity/work/arena-agent/polity-new-viewer/AGENT-ASSIGNMENTS.md'
DOCS = {
    'Arena 01B gap analysis': 'polity/work/arena-agent/01b-blueprint-gap-analysis/README.md',
    '01B fact and evidence matrix': 'polity/work/arena-agent/01b-blueprint-gap-analysis/fact-evidence-matrix.md',
    'Prepared agent assignments': PACKET,
    'Chief 01B gap analysis': 'subjects/polity/00-source-vault/chapter-01b-blueprint-gap-analysis.md',
    '01B source and coverage ledger': 'polity-New/02-research-and-data/statutory-acts/CHAPTER-01B-SOURCE-AND-COVERAGE-01.md',
    'One-chapter operating model': 'polity-New/00-specs/ONE-CHAPTER-RESEARCH-TO-VALIDATION-OPERATING-MODEL-01.md',
    '01A pilot and design options': 'polity-New/01-blueprints/parts/part-01-constitutional-history/pilot-01A/01A.1-three-designs-and-blueprint.md',
    'GSD state (reported status)': '.gsd/STATE.md',
    'Auditor 2 proposed orchestration plan': 'polity-New/04-analysis-and-audits/forensic-audits/auditor-2/AUDITOR2-SWARM-ORCHESTRATION-PLAN-01.md',
    'Auditor 2 reported webapp review': 'polity-New/04-analysis-and-audits/forensic-audits/auditor-2/AUDITOR2-WEBAPP-STATE-REVIEW-02.md',
    'Implementor 1 chapter version comparison': 'polity-New/04-analysis-and-audits/ONE-CHAPTER-GAP-ANALYSIS-AND-VERSION-DECISION-01.md',
}
PROTOTYPE = 'polity/work/arena-agent/01b-blueprint-gap-analysis/charter-acts-prototype.html'
STYLE = '''
:root{font-family:Inter,system-ui,sans-serif;color:#182c35;background:#f3f5f1}*{box-sizing:border-box}body{margin:0}a{color:#155f52;text-decoration:none}a:hover{text-decoration:underline}.top{background:#112b2e;color:#e9f4ee;padding:23px 5%;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}.brand{font-size:1.1rem;font-weight:800;letter-spacing:.02em}.top a{color:#c8e7d6;font-size:.9rem}.wrap{max-width:1360px;margin:auto;padding:36px 5% 70px}.eyebrow{text-transform:uppercase;letter-spacing:.14em;font-size:.72rem;font-weight:800;color:#417267}h1{font-family:Georgia,serif;font-size:clamp(2rem,4vw,3.2rem);line-height:1.1;color:#183b38;margin:.45rem 0 1rem}h2{font-family:Georgia,serif;color:#183b38;font-size:1.5rem;margin:0 0 .6rem}h3{font-size:1rem;color:#1a403b;margin:0 0 .35rem}p{line-height:1.55}.intro{max-width:790px;color:#536962;margin:0}.tag{font-size:.75rem;font-weight:700;border:1px solid #c7d9ce;border-radius:30px;padding:5px 10px;color:#41655b;white-space:nowrap}.hero{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;margin-bottom:26px}.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.metric,.card{background:white;border:1px solid #dce5dd;border-radius:12px;box-shadow:0 2px 8px #1b40320a}.metric{padding:20px}.metric strong{display:block;font:700 2rem Georgia,serif;color:#184a3d}.metric span{display:block;color:#557169;font-size:.85rem}.metricsnote{font-size:.82rem;color:#5a716a}.columns{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(280px,1fr);gap:20px;margin-top:26px}.card{padding:23px;margin-bottom:18px}.section-head{display:flex;justify-content:space-between;gap:15px;align-items:baseline;flex-wrap:wrap}.sub{color:#637a72;font-size:.87rem}.chapters{display:grid;gap:0}.chapter{padding:14px 0;border-top:1px solid #e8eee9}.chapter:first-child{border-top:0}.chapter-top{display:flex;justify-content:space-between;gap:10px}.chapter-title{font-weight:700}.chapter-id{font-size:.75rem;color:#51796b;font-weight:800;margin-right:8px}.atoms{display:flex;gap:7px;flex-wrap:wrap;margin-top:9px}.pill{font-size:.76rem;padding:4px 9px;background:#f0f6f1;border:1px solid #e0ebe2;border-radius:6px}.muted{color:#85978f}.status{font-size:.75rem;color:#78613b;background:#faf4e7;padding:4px 8px;border-radius:5px;white-space:nowrap}.alert{background:#fff8e9;border:1px solid #edd8a9;border-radius:9px;padding:12px 14px;color:#6b552e;font-size:.88rem;line-height:1.5}.links{display:grid;gap:10px;margin-top:15px}.link{display:block;padding:11px 12px;border:1px solid #e2ebe3;border-radius:8px;font-size:.9rem;font-weight:650}.link:hover{background:#f5faf6;text-decoration:none}.item{border-top:1px solid #e8eee9;padding:13px 0}.item:first-of-type{border:0}.item p{font-size:.86rem;margin:.3rem 0;color:#586c65}.label{font-size:.7rem;color:#967046;font-weight:800;text-transform:uppercase;letter-spacing:.08em}.reader{background:white;border:1px solid #dce5dd;border-radius:12px;padding:25px}.reader pre{white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.6;font: .9rem ui-monospace,monospace;color:#263b35}.reader .path{font-size:.8rem;color:#5d786c;overflow-wrap:anywhere}footer{color:#72857c;font-size:.8rem;margin-top:30px}@media(max-width:800px){.grid{grid-template-columns:repeat(2,1fr)}.columns{grid-template-columns:1fr}.wrap{padding:25px 4% 50px}}@media(max-width:420px){.grid{grid-template-columns:1fr 1fr}.metric{padding:14px}.metric strong{font-size:1.6rem}}
'''


def e(value):
    return escape(str(value), quote=True)


def document_url(path):
    return '/doc?path=' + quote(path, safe='')


def read_manifest():
    return json.loads(MANIFEST.read_text(encoding='utf-8'))


def existing(path):
    candidate = (ROOT / path).resolve()
    return candidate.is_relative_to(ROOT) and candidate.is_file()


def allowed_paths(manifest):
    allowed = set(DOCS.values())
    for chapter in manifest['chapters']:
        allowed.add(chapter['output_path'])
        for atom in chapter['subtopics']:
            allowed.add(atom['output_path'])
    return {p for p in allowed if existing(p) and p.endswith('.md')}


def page(title, content):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | Polity New</title><style>{STYLE}</style></head><body><header class="top"><div class="brand">&#9670; &nbsp; StudyForge / Polity New</div><nav><a href="/">Coverage overview</a> &nbsp; / &nbsp; <a href="{document_url(PACKET)}">Agent assignments</a> &nbsp; / &nbsp; <a href="/prototype">SVG prototype</a></nav></header><main class="wrap">{content}<footer>Read-only preview. Counts describe files and recorded manifest states, not factual or editorial acceptance.</footer></main></body></html>'''


def dashboard():
    manifest = read_manifest()
    chapters = manifest['chapters']
    atoms = [a for c in chapters for a in c['subtopics']]
    chapters_present = sum(existing(c['output_path']) for c in chapters)
    atoms_present = sum(existing(a['output_path']) for a in atoms)
    counts = Counter(a['status'] for a in atoms)
    rows = []
    for c in chapters:
        path = c['output_path']
        title = e(c['title'])
        title_link = f'<a href="{document_url(path)}">{title}</a>' if existing(path) else f'<span class="muted">{title}</span>'
        atom_links = []
        for a in c['subtopics']:
            label = e(a['sub_id'])
            if existing(a['output_path']):
                atom_links.append(f'<a class="pill" title="{e(a["title"])}" href="{document_url(a["output_path"])}">{label} &rarr;</a>')
            else:
                atom_links.append(f'<span class="pill muted" title="{e(a["title"])}">{label} / no file</span>')
        rows.append(f'<div class="chapter"><div class="chapter-top"><div><span class="chapter-id">{e(c["chapter_id"])}</span><span class="chapter-title">{title_link}</span></div><span class="status">{e(c["status"])} in manifest</span></div><div class="atoms">{"".join(atom_links)}</div></div>')
    links = ''.join(f'<a class="link" href="{document_url(path)}">{e(name)} &rarr;</a>' for name, path in DOCS.items() if existing(path))
    body = f'''<div class="hero"><div><div class="eyebrow">Blueprint workspace / working snapshot</div><h1>Build the complete picture.</h1><p class="intro">Explore the actual Polity New chapter inventory, inspect draft blueprints, and see the next research and review assignments. A file existing is a starting point, not proof of complete coverage.</p></div><div><span class="tag">Read only &middot; local repository</span></div></div>
<div class="grid"><div class="metric"><strong>{len(chapters)}</strong><span>chapters in manifest</span></div><div class="metric"><strong>{len(atoms)}</strong><span>subtopics in manifest</span></div><div class="metric"><strong>{chapters_present} / {len(chapters)}</strong><span>chapter draft paths present</span></div><div class="metric"><strong>{atoms_present} / {len(atoms)}</strong><span>subtopic draft paths present</span></div></div>
<p class="metricsnote">Calculated from the current working tree and the Polity New path manifest. Atom status labels in that manifest: {counts.get('in progress',0)} in progress, {counts.get('blocked',0)} blocked, {counts.get('not started',0)} not started. These are recorded states, not acceptance or evidence coverage. Other blueprint trees are not counted.</p>
<div class="columns"><div><section class="card"><div class="section-head"><div><div class="eyebrow">Chapter navigator</div><h2>Blueprint inventory</h2></div><span class="sub">Select a chapter or subtopic</span></div><p class="sub">Only existing draft paths open. Missing paths are shown for planning, not as finished work.</p><div class="chapters">{''.join(rows)}</div></section></div>
<aside><section class="card"><div class="eyebrow">Current focus</div><h2>01B coverage pilot</h2><div class="alert">The manifest, Chief's studio and GSD records make different status claims. The 01B evidence review found unresolved source and fact gaps. Do not treat a ledger state or a 63-ID count as verification.</div><div class="item"><span class="label">Arena recommendation</span><h3>Check sources before scaling</h3><p>Reconcile 1765 evidence, 1773 and 1781 scope, 1784 control and 1793 to 1853 provisions. Audit all prior-book figures and exercises.</p></div><div class="item"><span class="label">Design recommendation</span><h3>Choose the visual for the idea</h3><p>Use different diagrams where useful, include text twins and sources, and review each image for historical accuracy. Try the Charter Acts prototype above.</p></div><div class="item"><span class="label">Prepared, not dispatched</span><h3>Parallel research, one integration owner</h3><p>Kilo, Cline, iCline and Implementor 1 have separate 01B research lanes. Auditor 1 reviews actual returns. Antigravity coordinates.</p></div></section>
<section class="card"><div class="eyebrow">Other AI recommendations</div><h2>Ideas to evaluate</h2><div class="item"><span class="label">Auditor 2 document</span><h3>Three-pane workspace</h3><p>Proposes a curriculum tree, reading canvas and dispatch desk. The repository also contains a separate review of a single-column prototype. Treat both as proposals or reported reviews, not proof this viewer has those capabilities.</p></div><div class="item"><span class="label">Chief 01B document</span><h3>Visual scaffolding and data mapping</h3><p>Proposes dated diagrams and a comparison of acts. Its 63-of-63 verification claim and some suggested causal diagrams conflict with the evidence gaps identified by Arena; check each claim before reuse.</p></div></section><section class="card"><div class="eyebrow">Reported by user</div><h2>Other AI updates</h2><p class="sub">Economy (Kilo): 37/37 tests and bounded repairs reported. English (Cline): two file updates and checker success reported. These results were not independently rerun here; seven whole-book structural gaps were also reported. A remote branch exists at b9dbe59, but the report is not attributed to that exact commit.</p></section>
<section class="card"><div class="eyebrow">Working documents</div><h2>Analysis &amp; handoffs</h2><div class="links">{links}</div></section></aside></div>'''
    return page('Coverage overview', body)


def doc_page(path):
    text = (ROOT / path).read_text(encoding='utf-8')
    body = f'<p><a href="/">&larr; Back to coverage overview</a></p><div class="reader"><div class="eyebrow">Repository document / read only</div><h1>Blueprint document</h1><p class="path">{e(path)}</p><pre>{e(text)}</pre></div>'
    return page('Blueprint document', body)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        try:
            if parsed.path == '/':
                output = dashboard().encode('utf-8')
            elif parsed.path == '/doc':
                path = parse_qs(parsed.query).get('path', [''])[0]
                if path not in allowed_paths(read_manifest()):
                    self.send_error(404)
                    return
                output = doc_page(path).encode('utf-8')
            elif parsed.path == '/prototype':
                output = (ROOT / PROTOTYPE).read_bytes()
            else:
                self.send_error(404)
                return
        except (OSError, ValueError, KeyError):
            self.send_error(500, 'Unable to read the configured blueprint data')
            return
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Security-Policy', "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'")
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Length', str(len(output)))
        self.end_headers()
        self.wfile.write(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8080)
    args = parser.parse_args()
    server = ThreadingHTTPServer(('0.0.0.0', args.port), Handler)
    print(f'Polity New viewer listening on port {args.port}', flush=True)
    server.serve_forever()


if __name__ == '__main__':
    main()
