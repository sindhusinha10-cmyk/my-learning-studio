"""Shared Monotonic Forward-Only Hybrid Pipeline state service.

Implements the local contract for Faults 1 to 6:
- Step 0: Shared current affairs indexing (current_index.json)
- Step 1: Delta dirty-unit computation (dirty_units.json) without resetting untouched units
- Pipeline state: Monotonic forward-only stage transitions on work/subjects/<subject>/pipeline-state.json
- Step 3/4/5: Subject-scoped path resolution with legacy fallback reads
- Step 3/4: Chapter freshness calculation (UP_TO_DATE vs UPDATE_AVAILABLE)
- Step 5: Per-chapter owner sign-off manifest (owner_signoff.<subject>.json), never auto-signed
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
from typing import Any, Dict, Iterable, List, Optional, Tuple, Union


STAGE_ORDER: Tuple[str, ...] = (
    'STEP0_INDEXED',
    'STEP1_MATCHED',
    'STEP1_TOC_FROZEN',
    'STEP2_EVIDENCE_BUILT',
    'STEP3_CHAPTERS_WRITTEN',
    'STEP4_BOOK_ASSEMBLED',
    'STEP5_SIGNED_OFF',
)

_STAGE_ALIASES: Dict[str, int] = {
    'STEP0': 0,
    'STEP0_INDEXED': 0,
    'STEP1': 1,
    'STEP1_MATCHED': 1,
    'STEP1_DELTA_MATCHED': 1,
    'STEP1_TOC_FROZEN': 2,
    'STEP1_ACCEPTED': 2,
    'STEP2': 3,
    'STEP2_EVIDENCE_BUILT': 3,
    'STEP3': 4,
    'STEP3_CHAPTERS_WRITTEN': 4,
    'STEP4': 5,
    'STEP4_BOOK_ASSEMBLED': 5,
    'STEP5': 6,
    'STEP5_SIGNED_OFF': 6,
}

VALID_SIGNOFF_STATUSES = frozenset({
    'PENDING',
    'SIGNED',
    'PENDING_RE_SIGNOFF',
    'REJECTED',
})

_PAGE_MARKER_RE = re.compile(r'<!--\s*page\s*:\s*(\d+)\s*-->', re.IGNORECASE)
_HEADING_RE = re.compile(r'^(#{1,3})\s+(.+?)\s*$', re.MULTILINE)
_CA_NUM_RE = re.compile(r'^ca_(\d+)', re.IGNORECASE)
_UNIT_TOKEN_RE = re.compile(r'\bt-\d+(?:-s\d+)?\b', re.IGNORECASE)
_DRIVE_CONFLICT_RE = re.compile(r'\s*\(\d+\)(?=\.[^.]+$|$)')
_SCAN_EXCLUDED_DIRS = frozenset({'.git', 'node_modules', '__pycache__', '.cache', 'dist'})


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f'.{path.name}.{os.getpid()}.tmp')
    tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + '\n', encoding='utf-8')
    tmp.replace(path)


def _read_json(path: Path, default: Any = None) -> Any:
    if not path.is_file() or path.is_symlink():
        return default
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        return default


def sanitize_subject_slug(subject: str) -> str:
    cleaned = re.sub(r'[^a-z0-9_-]+', '-', str(subject or '').strip().lower()).strip('-')
    if not cleaned:
        raise ValueError('subject must be a non-empty slug')
    return cleaned


def _stage_rank(stage: Union[str, int, None]) -> int:
    if isinstance(stage, int):
        if 0 <= stage < len(STAGE_ORDER):
            return stage
        raise ValueError(f'Unknown numeric pipeline stage: {stage}')
    key = re.sub(r'[\s-]+', '_', str(stage or '').strip().upper())
    if key in _STAGE_ALIASES:
        return _STAGE_ALIASES[key]
    raise ValueError(f'Unknown pipeline stage: {stage}')


def _extract_toc_topic_tags(md_path: Path, text: str) -> List[str]:
    tags: List[str] = []
    seen = set()

    def _add(tag: str) -> None:
        norm = str(tag or '').strip().lower()
        if norm and norm not in seen:
            seen.add(norm)
            tags.append(norm)

    stem = md_path.stem
    m = _CA_NUM_RE.match(stem)
    if m:
        num = int(m.group(1))
        _add(f't-{num:02d}')
        if num < 10:
            _add(f't-{num}')

    for tok in _UNIT_TOKEN_RE.findall(text):
        _add(tok)

    # Include meaningful slug tokens from filename (skip numeric prefix and generic 'ca')
    for part in re.split(r'[_\-\s]+', stem.lower()):
        if len(part) >= 3 and part not in {'ca', 'plan', 'current', 'affairs', 'india', 'world'}:
            _add(part)

    # Include normalized top-level heading keywords (bounded)
    for _, heading_text in _HEADING_RE.findall(text)[:6]:
        clean_h = re.sub(r'[^a-z0-9\s]+', ' ', heading_text.lower()).strip()
        if clean_h and len(tags) < 16:
            words = [w for w in clean_h.split() if len(w) >= 4][:3]
            if words:
                _add('_'.join(words))

    return tags


def build_current_index(subject_dir: Union[str, Path]) -> Dict[str, Any]:
    """Index work/subjects/<subject>/current/*.md and linked current_affairs folders.

    Captures SHA-256 hashes, page counts, origin, and TOC topic tags for every
    local markdown file in current/ (origin: 'subject_current') as well as
    sibling work/subjects/current_affairs/current/* subfolders whose
    step0_meta.json lists this subject in linked_subjects (indexing book.md
    with origin: 'linked_current_affairs'). Writes current_index.json atomically.
    """
    base = Path(subject_dir)
    if base.name == 'current' and base.is_dir():
        current_dir = base
        subject_root = base.parent
    else:
        subject_root = base
        current_dir = subject_root / 'current'

    subject_raw = subject_root.name.strip().lower()
    try:
        subject_slug = sanitize_subject_slug(subject_root.name)
    except ValueError:
        subject_slug = subject_raw
    match_tokens = {tok for tok in (subject_raw, subject_slug) if tok}

    entries: List[Dict[str, Any]] = []
    if current_dir.is_dir():
        for md_path in sorted(current_dir.glob('*.md')):
            if not md_path.is_file() or md_path.is_symlink():
                continue
            raw = md_path.read_bytes()
            text = raw.decode('utf-8', errors='replace')
            file_sha = _sha256_bytes(raw)
            page_matches = _PAGE_MARKER_RE.findall(text)
            page_count = len(page_matches) if page_matches else (1 if text.strip() else 0)
            headings = _HEADING_RE.findall(text)
            title = headings[0][1].strip() if headings else md_path.stem
            tags = _extract_toc_topic_tags(md_path, text)
            mtime = datetime.fromtimestamp(md_path.stat().st_mtime, tz=timezone.utc).isoformat().replace('+00:00', 'Z')
            is_plan = md_path.name.upper().endswith('-PLAN.MD')
            entries.append({
                'file': md_path.name,
                'id': md_path.stem,
                'rel_path': f'current/{md_path.name}',
                'origin': 'subject_current',
                'title': title,
                'sha256': file_sha,
                'bytes': len(raw),
                'page_count': page_count,
                'toc_topic_tags': tags,
                'kind': 'plan' if is_plan else 'current_affairs',
                'updated_at': mtime,
            })

    # Check sibling work/subjects/current_affairs/current/* subfolders linked to this subject
    ca_current_dir = subject_root.parent / 'current_affairs' / 'current'
    if ca_current_dir.is_dir():
        for sub in sorted(ca_current_dir.iterdir()):
            if not sub.is_dir() or sub.is_symlink():
                continue
            meta = _read_json(sub / 'step0_meta.json', None)
            if not isinstance(meta, dict):
                continue
            linked_raw = meta.get('linked_subjects')
            if not isinstance(linked_raw, list):
                continue
            linked_norm = set()
            for item in linked_raw:
                s = str(item or '').strip().lower()
                if s:
                    linked_norm.add(s)
                    try:
                        linked_norm.add(sanitize_subject_slug(s))
                    except ValueError:
                        pass
            if not (linked_norm & match_tokens):
                continue
            book_md = sub / 'book.md'
            if not book_md.is_file() or book_md.is_symlink():
                continue
            raw = book_md.read_bytes()
            text = raw.decode('utf-8', errors='replace')
            file_sha = _sha256_bytes(raw)
            page_matches = _PAGE_MARKER_RE.findall(text)
            page_count = len(page_matches) if page_matches else (1 if text.strip() else 0)
            headings = _HEADING_RE.findall(text)
            title = (
                (headings[0][1].strip() if headings else '')
                or str(meta.get('title') or '').strip()
                or sub.name
            )
            tags = _extract_toc_topic_tags(sub / f'{sub.name}.md', text)
            mtime = datetime.fromtimestamp(book_md.stat().st_mtime, tz=timezone.utc).isoformat().replace('+00:00', 'Z')
            entries.append({
                'file': f'current_affairs/{sub.name}/book.md',
                'id': sub.name,
                'rel_path': f'../current_affairs/current/{sub.name}/book.md',
                'origin': 'linked_current_affairs',
                'linked_subjects': [str(x).strip() for x in linked_raw if str(x or '').strip()],
                'title': title,
                'sha256': file_sha,
                'bytes': len(raw),
                'page_count': page_count,
                'toc_topic_tags': tags,
                'kind': 'current_affairs',
                'updated_at': mtime,
            })

    digest_input = '\n'.join(f"{e['file']}:{e['sha256']}" for e in entries).encode('utf-8')
    aggregate_sha = _sha256_bytes(digest_input)

    index_payload: Dict[str, Any] = {
        'schema_version': 'step0.current_index.v1',
        'subject': subject_root.name,
        'generated_at': _utc_now(),
        'count': len(entries),
        'current_affairs_count': sum(1 for e in entries if e.get('kind') == 'current_affairs'),
        'subject_current_count': sum(1 for e in entries if e.get('origin') == 'subject_current'),
        'linked_current_affairs_count': sum(1 for e in entries if e.get('origin') == 'linked_current_affairs'),
        'total_pages': sum(int(e.get('page_count') or 0) for e in entries),
        'current_sha256': aggregate_sha,
        'files': entries,
        'by_file': {e['file']: e for e in entries},
    }

    _atomic_write_json(subject_root / 'current_index.json', index_payload)
    return index_payload


def _normalize_index_entries(index_obj: Optional[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Normalize current_index.json or book_md_index.json into {key: entry_dict}."""
    if not isinstance(index_obj, dict):
        return {}
    out: Dict[str, Dict[str, Any]] = {}

    if isinstance(index_obj.get('files'), list):
        for item in index_obj['files']:
            if isinstance(item, dict):
                key = str(item.get('file') or item.get('id') or item.get('rel_path') or '').strip()
                if key:
                    out[key] = item
        return out

    if isinstance(index_obj.get('by_file'), dict):
        for key, item in index_obj['by_file'].items():
            if isinstance(item, dict):
                out[str(key)] = item
        return out

    if isinstance(index_obj.get('books'), list):
        for item in index_obj['books']:
            if isinstance(item, dict):
                key = str(item.get('book_id') or item.get('id') or item.get('file') or '').strip()
                if key:
                    out[key] = item
        return out

    if isinstance(index_obj.get('books'), dict):
        for key, item in index_obj['books'].items():
            if isinstance(item, dict):
                out[str(key)] = item
        return out

    # Fallback: direct {key: {sha256: ...}} map
    for key, item in index_obj.items():
        if isinstance(item, dict) and ('sha256' in item or 'source_sha256' in item or 'md_sha256' in item):
            out[str(key)] = item
    return out


def _entry_hash(entry: Dict[str, Any]) -> str:
    return str(
        entry.get('sha256')
        or entry.get('md_sha256')
        or entry.get('source_sha256')
        or ''
    ).strip()


def _entry_units(key: str, entry: Dict[str, Any]) -> List[str]:
    raw_units = (
        entry.get('unit_ids')
        or entry.get('toc_topic_tags')
        or entry.get('units')
        or []
    )
    units: List[str] = []
    if isinstance(raw_units, list):
        for u in raw_units:
            s = str(u or '').strip()
            if s:
                units.append(s)
    if not units:
        units.append(Path(key).stem)
    return units


def compute_dirty_units(
    subject_dir: Union[str, Path],
    prev_index: Optional[Dict[str, Any]],
    new_index: Optional[Dict[str, Any]],
) -> Dict[str, Any]:
    """Detect only newly added or hash-changed books/current files and emit dirty_units.json.

    Untouched files and units are preserved cleanly and never reset.
    """
    subject_root = Path(subject_dir)
    prev_map = _normalize_index_entries(prev_index)
    new_map = _normalize_index_entries(new_index)

    added_files: List[str] = []
    changed_files: List[str] = []
    untouched_files: List[str] = []
    removed_files: List[str] = []

    dirty_units_set = set()
    untouched_units_set = set()

    for key in sorted(new_map.keys()):
        new_entry = new_map[key]
        new_hash = _entry_hash(new_entry)
        if key not in prev_map:
            added_files.append(key)
            for u in _entry_units(key, new_entry):
                dirty_units_set.add(u)
        else:
            prev_hash = _entry_hash(prev_map[key])
            if new_hash != prev_hash:
                changed_files.append(key)
                for u in _entry_units(key, new_entry):
                    dirty_units_set.add(u)
            else:
                untouched_files.append(key)
                for u in _entry_units(key, new_entry):
                    untouched_units_set.add(u)

    for key in sorted(prev_map.keys()):
        if key not in new_map:
            removed_files.append(key)

    # Units that are touched by an added/changed file belong in dirty_units, not untouched_units
    untouched_units = sorted(untouched_units_set - dirty_units_set)
    dirty_units = sorted(dirty_units_set)

    payload: Dict[str, Any] = {
        'schema_version': 'step1.dirty_units.v1',
        'subject': subject_root.name,
        'generated_at': _utc_now(),
        'added_files': added_files,
        'changed_files': changed_files,
        'untouched_files': untouched_files,
        'removed_files': removed_files,
        'dirty_units': dirty_units,
        'untouched_units': untouched_units,
        'dirty_count': len(dirty_units),
        'has_changes': bool(added_files or changed_files),
    }

    _atomic_write_json(subject_root / 'dirty_units.json', payload)
    return payload


def read_pipeline_state(subject_dir: Union[str, Path]) -> Dict[str, Any]:
    """Read work/subjects/<subject>/pipeline-state.json or return default monotonic state."""
    subject_root = Path(subject_dir)
    state_path = subject_root / 'pipeline-state.json'
    existing = _read_json(state_path, None)
    if isinstance(existing, dict):
        existing.setdefault('schema_version', 'pipeline.state.v1')
        existing.setdefault('subject', subject_root.name)
        existing.setdefault('stage', 'STEP0_INDEXED')
        existing.setdefault('stage_rank', _stage_rank(existing['stage']))
        existing.setdefault('toc_frozen', False)
        existing.setdefault('owner_gates', {
            'step1_accept_toc': 'PENDING',
            'step5_signoff': 'PENDING',
        })
        existing.setdefault('history', [])
        return existing

    return {
        'schema_version': 'pipeline.state.v1',
        'subject': subject_root.name,
        'stage': 'STEP0_INDEXED',
        'stage_rank': 0,
        'toc_frozen': False,
        'owner_gates': {
            'step1_accept_toc': 'PENDING',
            'step5_signoff': 'PENDING',
        },
        'history': [],
        'updated_at': _utc_now(),
    }


def update_pipeline_state(
    subject_dir: Union[str, Path],
    updates: Dict[str, Any],
    allow_rollback: bool = False,
) -> Dict[str, Any]:
    """Update work/subjects/<subject>/pipeline-state.json with monotonic forward-only guard.

    Raises ValueError if updates attempt to move stage backward or unfreeze an
    already-frozen TOC unless allow_rollback=True is explicitly passed.
    """
    if not isinstance(updates, dict):
        raise ValueError('updates must be a dict')

    subject_root = Path(subject_dir)
    state = read_pipeline_state(subject_root)
    old_stage = state.get('stage', 'STEP0_INDEXED')
    old_rank = _stage_rank(old_stage)

    next_stage = updates.get('stage', updates.get('current_stage', old_stage))
    new_rank = _stage_rank(next_stage)
    canonical_stage = STAGE_ORDER[new_rank]

    if new_rank < old_rank and not allow_rollback:
        raise ValueError(
            f'Monotonic forward-only violation: cannot transition backward from '
            f'{old_stage} (rank {old_rank}) to {canonical_stage} (rank {new_rank}) '
            f'without allow_rollback=True'
        )

    if state.get('toc_frozen') is True and updates.get('toc_frozen') is False and not allow_rollback:
        raise ValueError(
            'Monotonic forward-only violation: cannot unfreeze accepted TOC without allow_rollback=True'
        )

    merged = dict(state)
    for k, v in updates.items():
        if k in ('stage', 'current_stage', 'stage_rank', 'history'):
            continue
        if k == 'owner_gates' and isinstance(v, dict):
            gates = dict(merged.get('owner_gates') or {})
            gates.update(v)
            merged['owner_gates'] = gates
        else:
            merged[k] = v

    merged['stage'] = canonical_stage
    merged['stage_rank'] = new_rank
    merged['updated_at'] = _utc_now()

    history = list(merged.get('history') or [])
    history.append({
        'timestamp': merged['updated_at'],
        'from_stage': old_stage,
        'to_stage': canonical_stage,
        'rollback': bool(allow_rollback and new_rank < old_rank),
    })
    merged['history'] = history[-100:]

    _atomic_write_json(subject_root / 'pipeline-state.json', merged)
    return merged


def get_subject_scoped_paths(runtime_root: Union[str, Path], subject: str) -> Dict[str, Any]:
    """Return canonical subject-scoped paths for Step 2/3/4/5 with legacy fallback reads.

    Canonical paths:
      - runtime/step2/<subject>/our_data.json
      - runtime/step3/<subject>/chapters/
      - runtime/step4/<subject>/book.html
      - runtime/step4/<subject>/book_proof.pdf
      - runtime/step5/owner_signoff.<subject>.json
    """
    rt = Path(runtime_root)
    slug = sanitize_subject_slug(subject)

    canonical_step2_register = rt / 'step2' / slug / 'our_data.json'
    legacy_step2_register = rt / 'step2' / 'subject' / 'our_data.json'

    canonical_step3 = rt / 'step3' / slug / 'chapters'
    alt_step3 = rt / 'step3' / 'subjects' / slug / 'chapters'
    legacy_step3 = rt / 'step3' / 'chapters'

    canonical_book = rt / 'step4' / slug / 'book.html'
    alt_book = rt / 'step4' / 'subjects' / slug / 'book.html'
    legacy_book = rt / 'step4' / 'book.html'

    canonical_pdf = rt / 'step4' / slug / 'book_proof.pdf'
    alt_pdf = rt / 'step4' / 'subjects' / slug / 'book_proof.pdf'
    legacy_pdf = rt / 'step4' / 'book_proof.pdf'

    canonical_signoff = rt / 'step5' / f'owner_signoff.{slug}.json'
    legacy_signoff = rt / 'step5' / 'owner_signoff.json'

    def _pick_dir(primary: Path, secondary: Path, fallback: Path) -> Tuple[Path, bool]:
        if primary.is_dir():
            return primary, False
        if secondary.is_dir():
            return secondary, False
        if fallback.is_dir():
            return fallback, True
        return primary, False

    def _pick_file(primary: Path, secondary: Optional[Path], fallback: Path) -> Tuple[Path, bool]:
        if primary.is_file():
            return primary, False
        if secondary is not None and secondary.is_file():
            return secondary, False
        if fallback.is_file():
            return fallback, True
        return primary, False

    read_step2_register, step2_fallback = _pick_file(canonical_step2_register, None, legacy_step2_register)
    read_step3, step3_fallback = _pick_dir(canonical_step3, alt_step3, legacy_step3)
    read_book, book_fallback = _pick_file(canonical_book, alt_book, legacy_book)
    read_pdf, pdf_fallback = _pick_file(canonical_pdf, alt_pdf, legacy_pdf)
    read_signoff, signoff_fallback = _pick_file(canonical_signoff, None, legacy_signoff)

    return {
        'subject': slug,
        'step2_register': canonical_step2_register,
        'step2_register_fallback': legacy_step2_register if legacy_step2_register.is_file() else None,
        'step3_chapters_dir': canonical_step3,
        'step4_book_html': canonical_book,
        'step4_book_pdf': canonical_pdf,
        'step5_owner_signoff': canonical_signoff,
        'read_step2_register': read_step2_register,
        'read_step3_chapters_dir': read_step3,
        'read_step4_book_html': read_book,
        'read_step4_book_pdf': read_pdf,
        'read_step5_owner_signoff': read_signoff,
        'using_legacy_fallback': {
            'step2_register': step2_fallback,
            'step3_chapters_dir': step3_fallback,
            'step4_book_html': book_fallback,
            'step4_book_pdf': pdf_fallback,
            'step5_owner_signoff': signoff_fallback,
        },
    }


def compute_chapter_freshness(
    chapter_meta: Optional[Dict[str, Any]],
    evidence_sha256: Optional[str],
    current_sha256: Optional[str],
) -> Dict[str, Any]:
    """Compute UP_TO_DATE vs UPDATE_AVAILABLE freshness badge without overwriting chapters."""
    meta = chapter_meta if isinstance(chapter_meta, dict) else {}
    stored_ev = str(meta.get('evidence_sha256') or '').strip()
    stored_ca = str(meta.get('current_sha256') or '').strip()
    latest_ev = str(evidence_sha256 or '').strip()
    latest_ca = str(current_sha256 or '').strip()

    evidence_changed = bool(latest_ev and stored_ev != latest_ev)
    current_changed = bool(latest_ca and stored_ca != latest_ca)
    is_fresh = not (evidence_changed or current_changed)

    return {
        'badge': 'UP_TO_DATE' if is_fresh else 'UPDATE_AVAILABLE',
        'is_fresh': is_fresh,
        'evidence_changed': evidence_changed,
        'current_changed': current_changed,
        'stored_evidence_sha256': stored_ev or None,
        'latest_evidence_sha256': latest_ev or None,
        'stored_current_sha256': stored_ca or None,
        'latest_current_sha256': latest_ca or None,
        'overwrite_blocked': True,
    }


def update_chapter_signoff(
    signoff_path: Union[str, Path],
    chapter_id: str,
    chapter_sha256: str,
    status: str,
    *,
    signed_by: Optional[str] = None,
) -> Dict[str, Any]:
    """Maintain per-chapter sign-off in owner_signoff.<subject>.json.

    Untouched chapters retain their existing SIGNED status while regenerated or
    hash-changed chapters enter PENDING_RE_SIGNOFF. Never auto-signs chapters.
    """
    path = Path(signoff_path)
    cid = str(chapter_id or '').strip()
    if not cid:
        raise ValueError('chapter_id is required')

    csha = str(chapter_sha256 or '').strip()
    if not csha:
        raise ValueError('chapter_sha256 is required')

    req_status = str(status or '').strip().upper()
    if req_status in ('AUTO', 'REFRESHED', ''):
        req_status = 'PENDING_RE_SIGNOFF'
    if req_status not in VALID_SIGNOFF_STATUSES:
        raise ValueError(f'Invalid chapter sign-off status: {status}')

    manifest = _read_json(path, None)
    if not isinstance(manifest, dict):
        manifest = {
            'schema_version': 'step5.owner_signoff.v2',
            'chapters': {},
        }

    chapters = manifest.get('chapters')
    if not isinstance(chapters, dict):
        chapters = {}
        manifest['chapters'] = chapters

    prev_entry = chapters.get(cid) if isinstance(chapters.get(cid), dict) else None
    prev_status = str(prev_entry.get('status') or '').upper() if prev_entry else ''
    prev_sha = str(prev_entry.get('chapter_sha256') or '') if prev_entry else ''

    # Never auto-sign: if a chapter's hash changed and caller did not explicitly sign it,
    # force PENDING_RE_SIGNOFF if it was previously SIGNED.
    final_status = req_status
    if prev_status == 'SIGNED' and prev_sha and prev_sha != csha and req_status != 'SIGNED':
        final_status = 'PENDING_RE_SIGNOFF'

    now_ts = _utc_now()
    entry: Dict[str, Any] = {
        'chapter_id': cid,
        'chapter_sha256': csha,
        'status': final_status,
        'updated_at': now_ts,
        'auto_signed': False,
    }
    if final_status == 'SIGNED':
        entry['signed_at'] = now_ts
        entry['signed_by'] = signed_by or (prev_entry.get('signed_by') if prev_entry else 'Owner')
    elif prev_entry and prev_entry.get('signed_at'):
        entry['previous_signed_at'] = prev_entry.get('signed_at')
        entry['previous_chapter_sha256'] = prev_sha

    chapters[cid] = entry

    total = len(chapters)
    signed_count = sum(1 for v in chapters.values() if isinstance(v, dict) and v.get('status') == 'SIGNED')
    pending_re = sum(1 for v in chapters.values() if isinstance(v, dict) and v.get('status') == 'PENDING_RE_SIGNOFF')
    pending_new = sum(1 for v in chapters.values() if isinstance(v, dict) and v.get('status') == 'PENDING')
    rejected_count = sum(1 for v in chapters.values() if isinstance(v, dict) and v.get('status') == 'REJECTED')

    manifest['updated_at'] = now_ts
    manifest['auto_signed'] = False
    manifest['summary'] = {
        'total_chapters': total,
        'signed': signed_count,
        'pending_re_signoff': pending_re,
        'pending': pending_new,
        'rejected': rejected_count,
        'all_signed': bool(total > 0 and signed_count == total),
    }

    _atomic_write_json(path, manifest)
    return manifest


def check_frontend_dist_freshness(frontend_dir: Union[str, Path]) -> Dict[str, Any]:
    """Compare max mtime of frontend/src/**/* against frontend/dist/index.html mtime.

    Returns {stale, newest_src_mtime, dist_mtime, message}.
    """
    base = Path(frontend_dir)
    src_dir = base / 'src'
    dist_index = base / 'dist' / 'index.html'

    newest_src_mtime: Optional[float] = None
    newest_src_rel: Optional[str] = None
    if src_dir.is_dir():
        for path in src_dir.rglob('*'):
            if not path.is_file() or path.is_symlink():
                continue
            try:
                mt = path.stat().st_mtime
            except OSError:
                continue
            if newest_src_mtime is None or mt > newest_src_mtime:
                newest_src_mtime = mt
                try:
                    newest_src_rel = str(path.relative_to(base))
                except ValueError:
                    newest_src_rel = path.name

    dist_mtime: Optional[float] = None
    if dist_index.is_file() and not dist_index.is_symlink():
        try:
            dist_mtime = dist_index.stat().st_mtime
        except OSError:
            dist_mtime = None

    if dist_mtime is None:
        return {
            'stale': True,
            'newest_src_mtime': newest_src_mtime,
            'dist_mtime': None,
            'message': 'Frontend dist/index.html is missing; run frontend build.',
        }
    if newest_src_mtime is None:
        return {
            'stale': False,
            'newest_src_mtime': None,
            'dist_mtime': dist_mtime,
            'message': 'No frontend src files found; dist/index.html is present.',
        }
    if newest_src_mtime > dist_mtime:
        return {
            'stale': True,
            'newest_src_mtime': newest_src_mtime,
            'dist_mtime': dist_mtime,
            'message': f'Frontend dist is stale: {newest_src_rel or "src"} is newer than dist/index.html. Rebuild frontend.',
        }
    return {
        'stale': False,
        'newest_src_mtime': newest_src_mtime,
        'dist_mtime': dist_mtime,
        'message': 'Frontend dist is up to date.',
    }


def scan_duplicate_filenames(root_dir: Union[str, Path]) -> Dict[str, Any]:
    """Detect Drive (1)/(2) conflict filenames or case-insensitive duplicates before sync."""
    root = Path(root_dir)
    drive_conflicts: List[Dict[str, str]] = []
    case_duplicates: List[Dict[str, Any]] = []

    if root.is_dir():
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(d for d in dirnames if d not in _SCAN_EXCLUDED_DIRS)
            rel_dir = Path(dirpath).relative_to(root)
            rel_dir_str = '.' if str(rel_dir) == '.' else rel_dir.as_posix()

            lower_groups: Dict[str, List[str]] = {}
            for fname in sorted(filenames):
                rel_file = fname if rel_dir_str == '.' else f'{rel_dir_str}/{fname}'
                if _DRIVE_CONFLICT_RE.search(fname):
                    base_name = _DRIVE_CONFLICT_RE.sub('', fname)
                    drive_conflicts.append({
                        'path': rel_file,
                        'file': fname,
                        'base_name': base_name,
                        'reason': 'drive_conflict_suffix',
                    })
                lower_groups.setdefault(fname.lower(), []).append(fname)

            for lower_name, group in sorted(lower_groups.items()):
                if len(group) > 1:
                    case_duplicates.append({
                        'dir': rel_dir_str,
                        'lower_name': lower_name,
                        'files': sorted(group),
                        'reason': 'case_insensitive_duplicate',
                    })

    total_conflicts = len(drive_conflicts) + len(case_duplicates)
    return {
        'ok': total_conflicts == 0,
        'has_duplicates': total_conflicts > 0,
        'root_dir': str(root),
        'drive_conflicts': drive_conflicts,
        'case_duplicates': case_duplicates,
        'conflict_count': total_conflicts,
    }
