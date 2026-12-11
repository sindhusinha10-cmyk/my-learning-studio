"""Step 0 material linker and new-book intake helper (stdlib-only).

Supports:
- mode == "link_existing": attach a dash-clean supplement markdown file under an
  existing book directory (<work_root>/subjects/<subject>/books/<target_book_id>/supplements/<slug>.md)
  and append metadata to step0_meta.json under "linked_materials" without altering
  existing metadata or unlocking a frozen TOC.
- mode == "new_book": create either a current affairs markdown file under
  <work_root>/subjects/<subject>/current/<slug>.md (rebuilding current_index.json
  when pipeline_state.build_current_index is available) or a canonical book folder
  under <work_root>/subjects/<subject>/books/<book_slug>/ with book.md, pages.json,
  and step0_meta.json.
- list_linked_materials: scan books and current/ entries for a subject.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
from typing import Any, Dict, List, Optional

_SAFE_SUBJECT_RE = re.compile(r'^[a-z0-9][a-z0-9_-]*$')
_SAFE_BOOK_ID_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_-]*$')
_PAGE_MARKER_RE = re.compile(r'<!--\s*page\s*:\s*(\d+)\s*-->', re.IGNORECASE)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _scrub_dashes(text: str) -> str:
    """Replace en-dash (U+2013) and em-dash (U+2014) with ASCII hyphen sequences."""
    return str(text or '').replace('\u2014', ' - ').replace('\u2013', '-')


def _validate_subject(subject: Any) -> Optional[str]:
    if not isinstance(subject, str):
        return 'Invalid subject: must be a string'
    if '..' in subject or '/' in subject or '\\' in subject:
        return 'Invalid subject: path traversal is not allowed'
    if not _SAFE_SUBJECT_RE.fullmatch(subject):
        return 'Invalid subject: must match ^[a-z0-9][a-z0-9_-]*$'
    return None


def _validate_book_id(book_id: Any) -> Optional[str]:
    if not isinstance(book_id, str) or not book_id.strip():
        return 'Invalid target_book_id: non-empty safe id is required'
    if '..' in book_id or '/' in book_id or '\\' in book_id:
        return 'Invalid target_book_id: path traversal is not allowed'
    if not _SAFE_BOOK_ID_RE.fullmatch(book_id):
        return 'Invalid target_book_id: must match ^[A-Za-z0-9][A-Za-z0-9_-]*$'
    return None


def _slugify(value: str, fallback: str = 'material', max_len: int = 80) -> str:
    cleaned = _scrub_dashes(str(value or '')).strip().lower()
    slug = re.sub(r'[^a-z0-9_-]+', '-', cleaned)
    slug = re.sub(r'-{2,}', '-', slug).strip('-_')
    if not slug or not re.match(r'^[a-z0-9]', slug):
        slug = fallback
    if len(slug) > max_len:
        slug = slug[:max_len].rstrip('-_') or fallback
    return slug


def _atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f'.{path.name}.{os.getpid()}.tmp')
    tmp.write_text(text, encoding='utf-8')
    tmp.replace(path)


def _atomic_write_json(path: Path, payload: Any) -> None:
    _atomic_write_text(path, json.dumps(payload, indent=2, ensure_ascii=True) + '\n')


def _read_json_safe(path: Path, default: Any = None) -> Any:
    if not path.is_file() or path.is_symlink():
        return default
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        return default


def _sync_book_md_index_new_book(index_path: Path, entry: Dict[str, Any]) -> None:
    """Upsert a new_book entry into book_md_index.json (supports books-list or id-keyed dict)."""
    raw = _read_json_safe(index_path, None)
    book_id = str(entry['id'])
    if isinstance(raw, dict) and isinstance(raw.get('books'), list):
        books = list(raw['books'])
        replaced = False
        for idx, item in enumerate(books):
            if isinstance(item, dict) and (item.get('id') == book_id or item.get('book_id') == book_id):
                books[idx] = entry
                replaced = True
                break
        if not replaced:
            books.append(entry)
        updated = dict(raw)
        updated['books'] = books
        _atomic_write_json(index_path, updated)
        return
    if isinstance(raw, dict) and len(raw) > 0:
        updated = dict(raw)
        updated[book_id] = entry
        _atomic_write_json(index_path, updated)
        return
    _atomic_write_json(index_path, {'books': [entry]})


def _sync_book_md_index_link_existing(
    index_path: Path,
    target_book_id: str,
    linked_at: str,
    total_linked: int,
) -> None:
    """Increment/update linked_materials_count and last_linked_at if target exists in book_md_index.json."""
    raw = _read_json_safe(index_path, None)
    if not isinstance(raw, dict):
        return
    if isinstance(raw.get('books'), list):
        books = list(raw['books'])
        changed = False
        for idx, item in enumerate(books):
            if isinstance(item, dict) and (
                item.get('id') == target_book_id or item.get('book_id') == target_book_id
            ):
                entry = dict(item)
                try:
                    prev = int(entry.get('linked_materials_count') or 0)
                except (TypeError, ValueError):
                    prev = 0
                entry['linked_materials_count'] = max(prev + 1, int(total_linked))
                entry['last_linked_at'] = linked_at
                books[idx] = entry
                changed = True
                break
        if changed:
            updated = dict(raw)
            updated['books'] = books
            _atomic_write_json(index_path, updated)
        return
    if target_book_id in raw and isinstance(raw[target_book_id], dict):
        updated = dict(raw)
        entry = dict(raw[target_book_id])
        try:
            prev = int(entry.get('linked_materials_count') or 0)
        except (TypeError, ValueError):
            prev = 0
        entry['linked_materials_count'] = max(prev + 1, int(total_linked))
        entry['last_linked_at'] = linked_at
        updated[target_book_id] = entry
        _atomic_write_json(index_path, updated)
        return
    for key, val in raw.items():
        if isinstance(val, dict) and (
            val.get('id') == target_book_id or val.get('book_id') == target_book_id
        ):
            updated = dict(raw)
            entry = dict(val)
            try:
                prev = int(entry.get('linked_materials_count') or 0)
            except (TypeError, ValueError):
                prev = 0
            entry['linked_materials_count'] = max(prev + 1, int(total_linked))
            entry['last_linked_at'] = linked_at
            updated[key] = entry
            _atomic_write_json(index_path, updated)
            return


def _build_pages_json(title: str, content: str, chunk_size: int = 3000) -> List[Dict[str, Any]]:
    clean_content = _scrub_dashes(content or '').strip()
    if not clean_content:
        preview = _scrub_dashes(title)[:160]
        return [{
            'page_number': 1,
            'char_count': len(title),
            'preview': preview,
        }]

    matches = list(_PAGE_MARKER_RE.finditer(clean_content))
    pages: List[Dict[str, Any]] = []
    if matches:
        for idx, match in enumerate(matches):
            start = match.end()
            end = matches[idx + 1].start() if idx + 1 < len(matches) else len(clean_content)
            body = clean_content[start:end].strip()
            page_num = int(match.group(1))
            preview = re.sub(r'\s+', ' ', body)[:160]
            pages.append({
                'page_number': page_num,
                'char_count': len(body),
                'preview': preview,
            })
        return pages

    for idx in range(0, len(clean_content), chunk_size):
        chunk = clean_content[idx:idx + chunk_size]
        preview = re.sub(r'\s+', ' ', chunk).strip()[:160]
        pages.append({
            'page_number': (idx // chunk_size) + 1,
            'char_count': len(chunk),
            'preview': preview,
        })
    return pages


def _distinct_slug(parent: Path, base_slug: str, suffix_ext: str = '') -> str:
    candidate = base_slug
    counter = 2
    while (parent / f'{candidate}{suffix_ext}').exists():
        candidate = f'{base_slug}-{counter}'
        counter += 1
    return candidate


def _try_rebuild_current_index(subject_dir: Path) -> Optional[Dict[str, Any]]:
    try:
        from pipeline_state import build_current_index
    except Exception:
        try:
            from step0.pipeline_state import build_current_index
        except Exception:
            return None
    try:
        return build_current_index(subject_dir)
    except Exception:
        return None


def link_or_create_material(
    work_root: Path,
    subject: str,
    mode: str,
    title: str,
    content: str = '',
    source_path: str = '',
    target_book_id: str = '',
    material_type: str = 'notes',
    book_md_index_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """Link supplementary material to an existing book or create a new book/CA entry."""
    subj_err = _validate_subject(subject)
    if subj_err:
        return {'ok': False, 'error': subj_err}

    if mode not in ('link_existing', 'new_book'):
        return {'ok': False, 'error': "Invalid mode: must be 'link_existing' or 'new_book'"}

    clean_title = _scrub_dashes(str(title or '').strip())
    if not clean_title:
        return {'ok': False, 'error': 'title is required'}

    clean_content = _scrub_dashes(str(content or ''))
    clean_source_path = _scrub_dashes(str(source_path or '').strip())
    mat_type = str(material_type or 'notes').strip().lower() or 'notes'

    root = Path(work_root)
    subject_dir = root / 'subjects' / subject

    if mode == 'link_existing':
        bid_err = _validate_book_id(target_book_id)
        if bid_err:
            return {'ok': False, 'error': bid_err}

        books_root = subject_dir / 'books'
        book_dir = books_root / target_book_id
        if not book_dir.is_dir() or book_dir.is_symlink():
            return {'ok': False, 'error': 'Target book not found'}
        try:
            if not book_dir.resolve().is_relative_to(books_root.resolve()):
                return {'ok': False, 'error': 'Target book not found'}
        except OSError:
            return {'ok': False, 'error': 'Target book not found'}

        supplements_dir = book_dir / 'supplements'
        supplements_dir.mkdir(parents=True, exist_ok=True)
        supp_slug = _distinct_slug(supplements_dir, _slugify(clean_title, fallback='supplement'), '.md')
        supp_path = supplements_dir / f'{supp_slug}.md'
        linked_at = _utc_now()

        header_lines = [
            '---',
            f'title: {clean_title}',
            f'subject: {subject}',
            f'target_book_id: {target_book_id}',
            f'material_type: {mat_type}',
            f'source_path: {clean_source_path}',
            f'linked_at: {linked_at}',
            '---',
            '',
            f'# {clean_title}',
            '',
        ]
        body_text = clean_content.strip()
        full_md = '\n'.join(header_lines) + (body_text + '\n' if body_text else '')
        full_md = _scrub_dashes(full_md)
        _atomic_write_text(supp_path, full_md)
        digest = _sha256_bytes(supp_path.read_bytes())

        meta_path = book_dir / 'step0_meta.json'
        existing_meta = _read_json_safe(meta_path, None)
        meta: Dict[str, Any] = dict(existing_meta) if isinstance(existing_meta, dict) else {
            'book_id': target_book_id,
            'subject': subject,
        }
        linked_list = list(meta.get('linked_materials')) if isinstance(meta.get('linked_materials'), list) else []
        linked_list.append({
            'id': supp_slug,
            'title': clean_title,
            'path': str(supp_path),
            'sha256': digest,
            'material_type': mat_type,
            'linked_at': linked_at,
            'source_path': clean_source_path,
        })
        meta['linked_materials'] = linked_list
        _atomic_write_json(meta_path, meta)

        if book_md_index_path is not None:
            _sync_book_md_index_link_existing(
                Path(book_md_index_path),
                target_book_id,
                linked_at,
                len(linked_list),
            )

        return {
            'ok': True,
            'mode': 'link_existing',
            'subject': subject,
            'target_book_id': target_book_id,
            'supplement_path': str(supp_path),
            'sha256': digest,
            'requires_delta_match': True,
            'toc_unlocked': False,
        }

    # mode == 'new_book'
    base_slug = _slugify(clean_title, fallback='book')
    if mat_type == 'current_affairs':
        current_dir = subject_dir / 'current'
        current_dir.mkdir(parents=True, exist_ok=True)
        book_slug = _distinct_slug(current_dir, base_slug, '.md')
        ca_path = current_dir / f'{book_slug}.md'
        body_text = clean_content.strip()
        ca_md = _scrub_dashes(f'# {clean_title}\n\n{body_text}\n' if body_text else f'# {clean_title}\n')
        _atomic_write_text(ca_path, ca_md)
        digest = _sha256_bytes(ca_path.read_bytes())
        _try_rebuild_current_index(subject_dir)
        return {
            'ok': True,
            'mode': 'new_book',
            'subject': subject,
            'book_slug': book_slug,
            'book_dir': str(ca_path),
            'material_type': mat_type,
            'sha256': digest,
            'requires_delta_match': True,
            'toc_unlocked': False,
        }

    books_root = subject_dir / 'books'
    books_root.mkdir(parents=True, exist_ok=True)
    book_slug = _distinct_slug(books_root, base_slug)
    book_dir = books_root / book_slug
    book_dir.mkdir(parents=True, exist_ok=True)

    body_text = clean_content.strip()
    book_md = _scrub_dashes(f'# {clean_title}\n\n{body_text}\n' if body_text else f'# {clean_title}\n')
    book_md_path = book_dir / 'book.md'
    _atomic_write_text(book_md_path, book_md)
    digest = _sha256_bytes(book_md_path.read_bytes())

    pages = _build_pages_json(clean_title, body_text)
    _atomic_write_json(book_dir / 'pages.json', pages)

    created_at = _utc_now()
    meta = {
        'book_id': book_slug,
        'title': clean_title,
        'subject': subject,
        'material_type': mat_type,
        'source_path': clean_source_path,
        'source_sha256': digest,
        'created_at': created_at,
        'md_ready': True,
        'linked_materials': [],
    }
    _atomic_write_json(book_dir / 'step0_meta.json', meta)

    if book_md_index_path is not None and mat_type in ('book', 'notes'):
        _sync_book_md_index_new_book(
            Path(book_md_index_path),
            {
                'id': book_slug,
                'book_id': book_slug,
                'title': clean_title,
                'subject': subject,
                'md_path': str(book_md_path),
                'md_ready': True,
                'status': 'COMPLETED',
                'source_sha256': digest,
                'md_sha256': digest,
                'material_type': mat_type,
                'linked_materials_count': 0,
            },
        )

    return {
        'ok': True,
        'mode': 'new_book',
        'subject': subject,
        'book_slug': book_slug,
        'book_dir': str(book_dir),
        'material_type': mat_type,
        'sha256': digest,
        'requires_delta_match': True,
        'toc_unlocked': False,
    }


def list_linked_materials(work_root: Path, subject: str) -> Dict[str, Any]:
    """Scan a subject's books and current/ folder for linked materials."""
    subj_err = _validate_subject(subject)
    if subj_err:
        return {'ok': False, 'error': subj_err}

    subject_dir = Path(work_root) / 'subjects' / subject
    books_root = subject_dir / 'books'
    books: List[Dict[str, Any]] = []
    linked_count = 0

    if books_root.is_dir():
        for bdir in sorted(books_root.iterdir()):
            if not bdir.is_dir() or bdir.is_symlink():
                continue
            meta = _read_json_safe(bdir / 'step0_meta.json', {})
            if not isinstance(meta, dict):
                meta = {}
            linked = meta.get('linked_materials')
            if not isinstance(linked, list):
                linked = []
            linked_count += len(linked)
            books.append({
                'book_id': str(meta.get('book_id') or bdir.name),
                'title': str(meta.get('title') or bdir.name),
                'material_type': str(meta.get('material_type') or 'book'),
                'md_ready': bool(meta.get('md_ready', (bdir / 'book.md').is_file())),
                'linked_materials': linked,
                'linked_count': len(linked),
            })

    current_dir = subject_dir / 'current'
    current_entries: List[Dict[str, Any]] = []
    if current_dir.is_dir():
        for md_path in sorted(current_dir.glob('*.md')):
            if not md_path.is_file() or md_path.is_symlink():
                continue
            current_entries.append({
                'id': md_path.stem,
                'file': md_path.name,
                'path': str(md_path),
            })

    return {
        'ok': True,
        'subject': subject,
        'books': books,
        'linked_count': linked_count,
        'current_count': len(current_entries),
        'current_entries': current_entries,
    }
