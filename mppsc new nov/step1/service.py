"""Step 1 orchestration service. Additive, local, and deterministic by default."""
import json
import os
from pathlib import Path
import shutil
import threading
import time
from datetime import datetime, timezone

PROJECT = Path(__file__).resolve().parents[1]
REPO = PROJECT.parent
RUNTIME_STEP1 = PROJECT / 'runtime' / 'step1'
LEGACY_CANDIDATE = REPO / 'data' / 'modern-history' / 'CANDIDATE-MH-TOC-SKELETON-01.json'
PACKET_FILES = ('manifest.json', 'skeleton.json', 'coverage.md', 'GAPS.md')


class Step1Busy(Exception):
    """A build is already running."""


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def atomic_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    os.replace(temp, path)


def read_json(path, fallback=None):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return fallback


def relative_path(path):
    try:
        return Path(path).resolve().relative_to(REPO).as_posix()
    except (OSError, ValueError):
        return Path(path).name


class Step1Service:
    def __init__(self, store, root=None):
        self.store = store
        self.root = Path(root) if root else RUNTIME_STEP1
        self.root.mkdir(parents=True, exist_ok=True)
        self.lock = threading.Lock()
        self.building = False

    def _toc_module(self):
        from step1 import toc_extractor
        return toc_extractor

    def _skeleton_module(self):
        from step1 import skeleton_builder
        return skeleton_builder

    def _run_state(self, job):
        return self.store.read(Path(job['run_dir']) / 'state.json', {})

    def _completed_jobs(self, book_id=None):
        """Latest COMPLETED Step 0 job per book, including evidence that is missing on disk."""
        latest = {}
        for job in self.store.jobs.values():
            if book_id and job.get('book_id') != book_id:
                continue
            state = self._run_state(job)
            if state.get('status') != 'COMPLETED':
                continue
            run = Path(job['run_dir'])
            md = run / (state.get('md_file') or 'book.md')
            pages = run / 'pages.json'
            book = self.store.catalog.get(job.get('book_id'), {})
            stamp = str(state.get('finished_at') or job.get('created_at') or '')
            entry = dict(book_id=job['book_id'], job_id=job['id'], title=book.get('title') or job['book_id'],
                         relative_path=book.get('relative_path') or '', md_path=md, pages_path=pages,
                         md_file=relative_path(md), pages_file=relative_path(pages), finished_at=stamp,
                         language=book.get('language') or 'unknown')
            prior = latest.get(job['book_id'])
            if prior is None or stamp >= prior['finished_at']:
                latest[job['book_id']] = entry
        return [latest[key] for key in sorted(latest)]

    def completed_books(self, book_id=None):
        """Latest COMPLETED job per book with both book.md and pages.json present."""
        return [entry for entry in self._completed_jobs(book_id)
                if entry['md_path'].is_file() and entry['pages_path'].is_file()]

    def inventory(self):
        rows = []
        for entry in self.completed_books():
            rows.append(dict(book_id=entry['book_id'], job_id=entry['job_id'], title=entry['title'],
                             relative_path=entry['relative_path'], md_file=entry['md_file'],
                             language=entry['language'], finished_at=entry['finished_at']))
        return rows

    def _book_specs(self, book_id=None):
        specs = []
        for entry in self._completed_jobs(book_id=book_id):
            specs.append(dict(book_id=entry['book_id'], title=entry['title'], md_path=str(entry['md_path']),
                              pages_path=str(entry['pages_path']), md_rel=entry['md_file']))
        return specs

    def _legacy(self):
        payload = read_json(LEGACY_CANDIDATE)
        if not isinstance(payload, dict):
            return []
        raw = payload.get('chapters') or payload.get('nodes') or []
        if not isinstance(raw, list):
            return []
        return [dict(source_file=LEGACY_CANDIDATE.name, item=item, is_accepted=False) for item in raw if isinstance(item, dict)]

    def _ai_router(self, model=None):
        try:
            from step0.free_model_router import route_free_completion
        except ImportError:
            from free_model_router import route_free_completion
        prompt_path = PROJECT / 'prompts' / 'step1-skeleton-prompt.md'

        def route(prompt, system=None):
            text = str(prompt or '')
            try:
                template = prompt_path.read_text(encoding='utf-8')
            except OSError:
                template = ''
            if template:
                text = template.replace('{{TOC_SEED}}', text)
                for marker in ('{{BOOK_ID}}', '{{BOOK_TITLE}}', '{{PAGE_COUNT}}', '{{MD_FILE}}',
                               '{{PAGE_LEDGER}}', '{{LEGACY_REFS}}'):
                    text = text.replace(marker, '[not supplied in this draft]')
            return route_free_completion(text, self.store.secrets_snapshot(), system, preferred=model)
        return route

    def build(self, book_id=None, include_ai=False, model=None):
        if book_id is not None and (not isinstance(book_id, str) or len(book_id) > 120):
            raise ValueError('book_id must be a short string')
        if model is not None and (not isinstance(model, str) or len(model) > 240):
            raise ValueError('model selector is invalid')
        if not self.lock.acquire(blocking=False):
            raise Step1Busy('A Step 1 build is already running. Wait for it to finish.')
        self.building = True
        try:
            specs = self._book_specs(book_id=book_id)
            if not specs:
                raise ValueError('No completed Step 0 book has both book.md and pages.json.')
            generated_at = utc_now()
            toc_module = self._toc_module()
            skeleton_module = self._skeleton_module()
            toc = toc_module.build_toc(specs, generated_at=generated_at)
            router = self._ai_router(model) if include_ai else None
            skeleton = skeleton_module.build_skeleton(toc, legacy=self._legacy(), generated_at=generated_at,
                                                       include_ai=bool(include_ai), router=router)
            if not isinstance(skeleton, dict):
                raise ValueError('The skeleton builder returned no data.')
            skeleton['acceptance_status'] = 'PENDING_M4_REVIEW'
            skeleton['is_accepted_toc'] = False
            stale_export = self.root / 'export'
            if stale_export.exists():
                shutil.rmtree(stale_export)
            atomic_json(self.root / 'toc.json', toc)
            atomic_json(self.root / 'skeleton.json', skeleton)
            atomic_json(self.root / 'state.json', dict(updated_at=generated_at, toc_sha256=self._sha(self.root / 'toc.json'),
                                                       skeleton_sha256=self._sha(self.root / 'skeleton.json'),
                                                       job_id=book_id, include_ai=bool(include_ai)))
            return self.state()
        finally:
            self.building = False
            self.lock.release()

    @staticmethod
    def _sha(path):
        import hashlib
        try:
            return hashlib.sha256(Path(path).read_bytes()).hexdigest()
        except OSError:
            return ''

    def state(self):
        toc = read_json(self.root / 'toc.json', {})
        skeleton = read_json(self.root / 'skeleton.json', {})
        if not isinstance(toc, dict):
            toc = {}
        if not isinstance(skeleton, dict):
            skeleton = {}
        nodes = skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else []
        gaps = skeleton.get('gaps') if isinstance(skeleton.get('gaps'), list) else []
        coverage = skeleton.get('coverage') if isinstance(skeleton.get('coverage'), dict) else {}
        inventory = self.inventory()
        artifacts = {entry['book_id']: '/api/artifact?job=' + entry['job_id'] + '&kind=md' for entry in inventory}
        safe_nodes = []
        for node in nodes:
            if not isinstance(node, dict):
                continue
            copy = dict(node)
            maps = []
            for item in node.get('source_map') or []:
                if not isinstance(item, dict):
                    continue
                point = dict(item)
                point.pop('md_path', None)
                point.pop('path', None)
                point['artifact_url'] = artifacts.get(str(point.get('book_id') or ''), '')
                maps.append(point)
            copy['source_map'] = maps
            safe_nodes.append(copy)
        packet = self._packet()
        return dict(schema_version='step1.state.v1', generated_at=skeleton.get('generated_at') or toc.get('generated_at') or '',
                    acceptance_status='PENDING_M4_REVIEW', is_accepted_toc=False,
                    nodes=safe_nodes, gaps=gaps, coverage=coverage,
                    toc=dict(books=toc.get('books') or [], gaps=toc.get('gaps') or []),
                    books=inventory, blockers=self._blockers(toc),
                    manifest=(packet or {}).get('manifest', {}), export=packet,
                    has_skeleton=bool(nodes))

    def _blockers(self, toc):
        blockers = []
        for book in toc.get('books') or []:
            if not isinstance(book, dict):
                continue
            for item in book.get('blockers') or []:
                blockers.append(dict(book_id=book.get('book_id'), detail=str(item)[:600]))
        return blockers[:200]

    def node(self, node_id):
        state = self.state()
        for node in state['nodes']:
            if node.get('id') == node_id:
                return dict(node=node, acceptance_status=state['acceptance_status'], is_accepted_toc=False)
        raise KeyError('Unknown Step 1 node')

    def export(self):
        if not self.lock.acquire(blocking=False):
            raise Step1Busy('A Step 1 build or export is already running. Wait for it to finish.')
        try:
            return self._export()
        finally:
            self.lock.release()

    def _export(self):
        skeleton = read_json(self.root / 'skeleton.json', {})
        toc = read_json(self.root / 'toc.json', {})
        if not isinstance(skeleton, dict) or not skeleton.get('nodes'):
            raise ValueError('Build a skeleton before exporting.')
        skeleton_module = self._skeleton_module()
        target = self.root / 'export'
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True, exist_ok=True)
        skeleton_module.write_export(skeleton, target, toc=toc)
        packet = self._packet()
        if packet is None:
            raise ValueError('Review packet was not written.')
        return packet

    def _packet(self):
        target = self.root / 'export'
        manifest = read_json(target / 'manifest.json', {})
        if not isinstance(manifest, dict) or not manifest:
            return None
        return dict(export_dir='runtime/step1/export', manifest=manifest,
                    files=[dict(name=name, url='/api/step1/export/file?name=' + name,
                                bytes=(target / name).stat().st_size) for name in PACKET_FILES if (target / name).is_file()],
                    acceptance_status='PENDING_M4_REVIEW', is_accepted_toc=False)

    def packet_file(self, name):
        if name not in PACKET_FILES:
            raise ValueError('Unknown packet file')
        path = (self.root / 'export' / name).resolve()
        if not path.is_file() or not path.is_relative_to((self.root / 'export').resolve()):
            raise ValueError('Packet file is not available')
        return path
