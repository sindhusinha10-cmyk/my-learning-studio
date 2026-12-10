"""Step 0 notes ingest: PDF upload storage and pasted text or Markdown notes.

This module is pure standard library. It stores source material and hashes it;
it never parses a PDF. There is no OCR, no PDF rendering and no text
extraction here, so a stored PDF proves possession and integrity, not content.
Subject detection is a keyword heuristic over the file name and the first
200000 characters of text. The operator has to confirm the guess before the
note is treated as evidence. The declared HTTP content type is not trusted:
only the bytes are inspected, by looking for a %PDF- header inside the first
1024 bytes.

Security: a browser supplied file name is reduced to one base name, path
separators and control characters are removed, and every destination is
checked to resolve inside project_root. No shell command is run anywhere in
this module.

Only ASCII hyphens are used in this file; no en dash (U+2013) or em dash
(U+2014) appears anywhere.
"""

import hashlib
import json
import os
import re
import tempfile
from functools import lru_cache
from pathlib import Path

SUBJECTS = (
    'modern',
    'ancient',
    'medieval',
    'exam',
    'polity',
    'economy',
    'language',
    'geography',
    'science',
    'other',
)

PDF_ROOT = (
    'sources',
    'pdfs',
)
NOTES_ROOT = (
    'sources',
    'notes',
)

CHUNK_SIZE = 1024 * 1024
MAX_NAME_CHARS = 100
MAX_SCAN_CHARS = 200000
MAX_TEXT_HITS = 3
FILENAME_WEIGHT = 3
PDF_MAGIC = b"%PDF-"
PDF_HEADER_WINDOW = 1024
BACKSLASH = chr(92)
CUSTOM_SUBJECT_RE = re.compile(r'^[a-z][a-z0-9-]{1,47}$')

SUBJECT_KEYWORDS = {
    'modern': (
        'modern', 'modern history', 'colonial', 'colonial india',
        'british rule', 'british india', 'company rule', 'east india company',
        'revolt of 1857', '1857', 'freedom struggle', 'independence movement',
        'national movement', 'congress', 'gandhi', 'gandhian', 'nehru',
        'tilak', 'subhas chandra bose', 'partition', 'viceroy',
        'governor general', 'dalhousie', 'wellesley', 'cornwallis',
        'warren hastings', 'mountbatten', 'moderates', 'extremists',
        'non cooperation', 'quit india', 'swadeshi', 'satyagraha',
        'renaissance', 'social reform',
    ),
    'ancient': (
        'ancient', 'ancient india', 'prehistoric', 'harappa', 'harappan',
        'indus valley', 'vedic', 'vedas', 'upanishad', 'maurya', 'mauryan',
        'gupta', 'ashoka', 'buddhism', 'buddha', 'jainism', 'mahavira',
        'sangam', 'satavahana', 'chola', 'pallava', 'chalukya', 'iron age',
        'stone age',
    ),
    'medieval': (
        'medieval', 'delhi sultanate', 'sultanate', 'mughal', 'mughals',
        'bahmani', 'vijayanagara', 'bhakti', 'sufi', 'akbar', 'aurangzeb',
        'sher shah', 'maratha', 'marathas', 'rajput', 'timur', 'khilji',
        'tughlaq', 'sayyid', 'lodi',
    ),
    'exam': (
        'exam', 'examination', 'syllabus', 'mppsc', 'upsc', 'prelims',
        'mains', 'question paper', 'previous year', 'previous years', 'pyq',
        'answer key', 'mock test', 'test series', 'cut off', 'cutoff',
        'optional subject', 'interview',
    ),
    'polity': (
        'polity', 'constitution', 'constitutional', 'fundamental rights',
        'directive principles', 'parliament', 'legislature', 'judiciary',
        'supreme court', 'high court', 'president', 'governor', 'amendment',
        'panchayat', 'federalism', 'election commission', 'lok sabha',
        'rajya sabha', 'attorney general', 'comptroller', 'citizenship',
        'writ', 'judicial review',
    ),
    'economy': (
        'economy', 'economic', 'economics', 'gdp', 'inflation', 'budget',
        'fiscal', 'monetary', 'rbi', 'reserve bank', 'banking', 'taxation',
        'gst', 'poverty', 'unemployment', 'niti aayog', 'five year plan',
        'foreign trade', 'balance of payments', 'subsidy', 'agriculture',
        'industry', 'service sector',
    ),
    'language': (
        'language', 'grammar', 'hindi', 'english', 'vyakaran', 'essay',
        'translation', 'comprehension', 'vocabulary', 'syntax',
        'letter writing', 'precis', 'sandhi', 'samas', 'alankar', 'matra',
        'muhavara', 'lokokti',
    ),
    'geography': (
        'geography', 'geographical', 'climate', 'monsoon', 'rainfall',
        'river', 'rivers', 'mountain', 'mountains', 'plateau', 'soil',
        'soils', 'vegetation', 'forest', 'forests', 'mineral', 'minerals',
        'latitude', 'longitude', 'drainage', 'watershed', 'madhya pradesh',
        'bhopal', 'indore', 'gwalior', 'jabalpur', 'narmada', 'tapi',
        'betwa', 'chambal', 'satpura', 'vindhya', 'bundelkhand', 'malwa',
    ),
    'science': (
        'science', 'physics', 'chemistry', 'biology', 'cell', 'atom',
        'molecule', 'energy', 'light', 'sound', 'heat', 'ecosystem',
        'biodiversity', 'nutrition', 'disease', 'diseases', 'computer',
        'technology', 'isro', 'satellite', 'environment', 'pollution',
        'vaccine', 'vitamin', 'hormone', 'genetics',
    ),
}


def _fail(reason, **extra):
    """Uniform failure payload. Never carries a path or a traceback."""
    payload = {'ok': False, 'error': reason}
    payload.update(extra)
    return payload


def _normalize_subject(value, allow_custom=False):
    """Return a known subject key in lower case, or None when it is not known.

    allow_custom accepts a safe lower-case slug so an operator-created subject
    can still be stored under its own directory. The slug is still bounded by
    CUSTOM_SUBJECT_RE and is never used as a free path.
    """
    if value is None:
        return None
    candidate = str(value).strip().lower()
    if candidate in SUBJECTS:
        return candidate
    if allow_custom and CUSTOM_SUBJECT_RE.fullmatch(candidate):
        return candidate
    return None


@lru_cache(maxsize=512)
def _keyword_pattern(keyword):
    """Word bounded matcher so that polity does not match inside policy."""
    return re.compile('(?<![a-z0-9])' + re.escape(keyword) + '(?![a-z0-9])')


def _normalize_haystack(value):
    """Lower case and reduce every non alphanumeric character to one space."""
    chars = []
    for char in str(value).lower():
        chars.append(char if char.isalnum() else ' ')
    return ' '.join(''.join(chars).split())


def detect_subject(filename='', text='', explicit=None):
    """Return the best subject key for this upload.

    An explicit, known subject always wins. Otherwise keywords score over the
    sanitized file name (weight 3 per hit) and the first 200000 characters of
    text (weight 1 per hit, capped at 3 hits per keyword). The highest score
    wins; a tie is broken by the fixed order of SUBJECTS so the result is
    deterministic. No keyword hit at all returns other. This is a guess, not
    a classification: a mixed collection or a translated note can be wrong.
    """
    picked = _normalize_subject(explicit)
    if picked:
        return picked
    name = _normalize_haystack(str(filename or ''))
    body = str(text or '')[:MAX_SCAN_CHARS].lower()
    scores = {}
    for subject in SUBJECTS:
        if subject == 'other':
            continue
        total = 0
        for keyword in SUBJECT_KEYWORDS.get(subject, ()):
            pattern = _keyword_pattern(keyword)
            if name:
                total += len(pattern.findall(name)) * FILENAME_WEIGHT
            if body:
                total += min(len(pattern.findall(body)), MAX_TEXT_HITS)
        if total > 0:
            scores[subject] = total
    if not scores:
        return 'other'
    best = max(scores.values())
    for subject in SUBJECTS:
        if scores.get(subject) == best:
            return subject
    return 'other'


def subject_pdf_dir(subject, project_root, allow_custom=False):
    """Return <project_root>/sources/pdfs/<subject> without creating it.

    An unknown or missing subject falls back to other. The path is built from
    fixed parts plus a validated subject slug, so it cannot escape the root.
    """
    chosen = _normalize_subject(subject, allow_custom=allow_custom) or 'other'
    return Path(project_root).joinpath(*(PDF_ROOT + (chosen,)))


def sha256_file(path):
    """Stream a file in 1 MiB chunks and return its SHA-256 hex digest."""
    digest = hashlib.sha256()
    with open(Path(path), 'rb') as handle:
        while True:
            chunk = handle.read(CHUNK_SIZE)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def slugify(text):
    """Return a stable ASCII file stem for a note title.

    Accents are folded with NFKD, everything outside a-z and 0-9 becomes a
    hyphen, and the stem is capped at 60 characters. A title with no ASCII
    letters (for example a Devanagari title) becomes note-<hash prefix>, which
    is stable for the same title and different for a different one.
    """
    import unicodedata

    raw = unicodedata.normalize('NFKD', str(text or ''))
    ascii_text = raw.encode('ascii', 'ignore').decode('ascii')
    chars = []
    for char in ascii_text.lower():
        chars.append(char if char.isalnum() else '-')
    cleaned = '-'.join(''.join(chars).split('-'))
    cleaned = '-'.join(part for part in cleaned.split('-') if part)
    if not cleaned:
        prefix = hashlib.sha256(str(text or '').encode('utf-8')).hexdigest()[:10]
        return 'note-' + prefix
    if len(cleaned) > 60:
        cleaned = cleaned[:60].strip('-')
    return cleaned or 'note'


def _strip_control(value):
    """Drop C0 and DEL control characters from a supplied name."""
    kept = []
    for char in value:
        code = ord(char)
        if code >= 32 and code != 127:
            kept.append(char)
    return ''.join(kept)


def _clean_name_chars(value):
    """Keep a portable subset of characters, mapping the rest to underscore."""
    allowed = ' ._()[]&,+-'
    kept = []
    for char in value:
        if char.isalnum() or char in allowed:
            kept.append(char)
        else:
            kept.append('_')
    return ''.join(kept)


def _safe_pdf_filename(filename):
    """Reduce any supplied name to one safe base name that ends in .pdf.

    Directory components are discarded, so .. and absolute prefixes cannot
    reach the filesystem. A non .pdf extension is replaced, not appended, and
    a name that carries no usable stem becomes upload.pdf.
    """
    raw = _strip_control(str(filename or ''))
    parts = [part for part in raw.replace(BACKSLASH, '/').split('/')
             if part not in ('', '.', '..')]
    name = parts[-1] if parts else ''
    name = ' '.join(name.split()).strip('. ')
    if name.lower() == '.pdf':
        name = 'upload.pdf'
    stem, suffix = os.path.splitext(name)
    if suffix.lower() != '.pdf':
        stem = (stem or name).strip('. ')
        name = (stem + '.pdf') if stem else 'upload.pdf'
    if not name.lower().endswith('.pdf'):
        name = 'upload.pdf'
    stem = name[:-4]
    stem = _clean_name_chars(stem)
    stem = ' '.join(stem.split())
    stem = stem.strip(' ._')
    if not stem:
        stem = 'upload'
    if len(stem) > MAX_NAME_CHARS:
        stem = stem[:MAX_NAME_CHARS].strip(' ._') or 'upload'
    return stem + '.pdf'


def _ensure_within(root_real, candidate):
    """Return the resolved candidate, raising ValueError when it leaves root."""
    resolved = Path(candidate).resolve()
    if resolved != root_real and not resolved.is_relative_to(root_real):
        raise ValueError('destination escapes the project root')
    return resolved


def _unique_destination(dest_dir, name, digest):
    """Return a destination that is free, or holds exactly these bytes.

    A clash with different content gets a content derived suffix so a new
    source is never overwritten silently. A clash with identical content
    reuses the existing name, which keeps repeated uploads idempotent.
    """
    candidate = Path(dest_dir) / name
    if not candidate.exists():
        return candidate
    if candidate.is_file() and sha256_file(candidate) == digest:
        return candidate
    stem, suffix = os.path.splitext(name)
    tag = digest[:8]
    for attempt in range(1, 1000):
        extra = '' if attempt == 1 else '-' + str(attempt)
        candidate = Path(dest_dir) / (stem + '-' + tag + extra + suffix)
        if not candidate.exists():
            return candidate
        if candidate.is_file() and sha256_file(candidate) == digest:
            return candidate
    raise OSError('no free destination name')


def _write_stream(stream, handle, max_bytes):
    """Copy the stream to handle in 1 MiB reads. Return (bytes, error)."""
    total = 0
    while True:
        try:
            chunk = stream.read(CHUNK_SIZE)
        except Exception:
            return None, 'stream read failed'
        if not chunk:
            break
        if isinstance(chunk, str):
            return None, 'stream must provide bytes, not text'
        try:
            data = bytes(chunk)
        except (TypeError, ValueError):
            return None, 'stream produced data that is not bytes'
        total += len(data)
        if max_bytes is not None and total > max_bytes:
            return None, 'stream exceeds the maximum of ' + str(max_bytes) + ' bytes'
        handle.write(data)
    return total, ''


def _looks_like_pdf(path):
    """True when a %PDF- header appears inside the first 1024 bytes."""
    with open(Path(path), 'rb') as handle:
        head = handle.read(PDF_HEADER_WINDOW)
    return PDF_MAGIC in head


def _find_verified_work_book(root_real, subject, digest):
    """Return (book_id, book_md_path, meta) if a verified work/subjects entry matches digest."""
    if not subject or not digest:
        return None
    books_dir = root_real / 'work' / 'subjects' / subject / 'books'
    if not books_dir.is_dir():
        return None
    target_sha = str(digest).strip().lower()
    for book_dir in sorted(books_dir.iterdir()):
        if not book_dir.is_dir():
            continue
        meta_path = book_dir / 'step0_meta.json'
        book_md = book_dir / 'book.md'
        if not meta_path.is_file() or not book_md.is_file():
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(meta, dict):
            continue
        if str(meta.get('source_sha256') or '').strip().lower() != target_sha:
            continue
        try:
            if book_md.stat().st_size <= 0:
                continue
            if not book_md.read_text(encoding='utf-8', errors='replace').strip():
                continue
            book_md_real = _ensure_within(root_real, book_md)
        except (OSError, ValueError):
            continue
        return book_dir.name, book_md_real, meta
    return None


def save_stream(stream, filename, subject, project_root, max_bytes=None, allow_custom_subject=False):
    """Stream an uploaded PDF into sources/pdfs/<subject> and hash it.

    The stream is copied in 1 MiB reads to a temporary file inside the
    destination directory, flushed and fsynced, checked for a PDF header, then
    renamed atomically. There is no artificial size limit while max_bytes is
    None. Failures return {ok: False, error: ...} and leave no temporary file.

    Returns {ok, path, relative_path, bytes, sha256, subject, filename,
    kind: pdf} on success. path is absolute; relative_path uses forward
    slashes and is relative to project_root.
    """
    if stream is None or not hasattr(stream, 'read'):
        return _fail('stream is required')
    if max_bytes is not None and (isinstance(max_bytes, bool)
                                  or not isinstance(max_bytes, int)
                                  or max_bytes <= 0):
        return _fail('max_bytes must be a positive integer or None')
    root = Path(project_root)
    try:
        root_real = root.resolve()
    except OSError:
        return _fail('project root is not usable')
    chosen = _normalize_subject(subject, allow_custom=allow_custom_subject) or detect_subject(filename=str(filename or ''))
    dest_dir = subject_pdf_dir(chosen, root_real, allow_custom=allow_custom_subject)
    name = _safe_pdf_filename(filename)
    try:
        dest_dir.mkdir(parents=True, exist_ok=True)
        descriptor, temp_name = tempfile.mkstemp(prefix='.ingest-', suffix='.part',
                                                 dir=str(dest_dir))
    except OSError:
        return _fail('cannot create the destination directory')
    temp_path = Path(temp_name)
    try:
        with os.fdopen(descriptor, 'wb') as handle:
            total, error = _write_stream(stream, handle, max_bytes)
            if not error:
                handle.flush()
                os.fsync(handle.fileno())
        if error:
            return _fail(error)
        if not total:
            return _fail('stream contained no data')
        if not _looks_like_pdf(temp_path):
            return _fail('stream is not a PDF: no %PDF- header in the first 1024 bytes')
        digest = sha256_file(temp_path)
        existing = _find_verified_work_book(root_real, chosen, digest)
        if existing is not None:
            book_id, book_md_real, _meta = existing
            return {
                'ok': True,
                'reused': True,
                'book_id': book_id,
                'path': str(book_md_real),
                'relative_path': book_md_real.relative_to(root_real).as_posix(),
                'bytes': total,
                'sha256': digest,
                'subject': chosen,
                'filename': name,
                'kind': 'pdf',
            }
        dest = _unique_destination(dest_dir, name, digest)
        dest_real = _ensure_within(root_real, dest)
        os.replace(temp_path, dest_real)
    except OSError:
        return _fail('could not store the upload')
    except ValueError:
        return _fail('destination escapes the project root')
    finally:
        try:
            if temp_path.exists():
                temp_path.unlink()
        except OSError:
            pass
    return {
        'ok': True,
        'path': str(dest_real),
        'relative_path': dest_real.relative_to(root_real).as_posix(),
        'bytes': total,
        'sha256': digest,
        'subject': chosen,
        'filename': dest_real.name,
        'kind': 'pdf',
    }


def _atomic_write_bytes(path, data):
    """Write bytes through a sibling temporary file, fsync, then rename."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temp_name = tempfile.mkstemp(prefix='.note-', suffix='.part', dir=str(path.parent))
    temp_path = Path(temp_name)
    try:
        with os.fdopen(descriptor, 'wb') as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_path, path)
    finally:
        try:
            if temp_path.exists():
                temp_path.unlink()
        except OSError:
            pass


def ingest_text(text, title, subject, project_root, allow_custom_subject=False):
    """Store pasted text or Markdown as UTF-8 under sources/notes/<subject>.

    Line endings are normalized to LF with str.splitlines and one trailing
    newline is ensured. Nothing else in the text is rewritten: the note is the
    evidence, so its wording and spelling stay exactly as supplied.

    Returns {ok, path, relative_path, bytes, sha256, subject, kind: text}.
    """
    if not isinstance(text, str) or not text.strip():
        return _fail('text is required')
    root = Path(project_root)
    try:
        root_real = root.resolve()
    except OSError:
        return _fail('project root is not usable')
    clean = '\n'.join(text.splitlines()) + '\n'
    chosen = _normalize_subject(subject, allow_custom=allow_custom_subject) or detect_subject(filename=str(title or ''), text=clean)
    safe_title = ' '.join(str(title or '').split()) or 'note'
    name = slugify(safe_title) + '.md'
    dest_dir = root_real.joinpath(*(NOTES_ROOT + (chosen,)))
    data = clean.encode('utf-8')
    digest = hashlib.sha256(data).hexdigest()
    existing = _find_verified_work_book(root_real, chosen, digest)
    if existing is not None:
        book_id, book_md_real, _meta = existing
        return {
            'ok': True,
            'reused': True,
            'book_id': book_id,
            'path': str(book_md_real),
            'relative_path': book_md_real.relative_to(root_real).as_posix(),
            'bytes': len(data),
            'sha256': digest,
            'subject': chosen,
            'kind': 'text',
        }
    try:
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = _unique_destination(dest_dir, name, digest)
        dest_real = _ensure_within(root_real, dest)
        _atomic_write_bytes(dest_real, data)
    except OSError:
        return _fail('could not store the note')
    except ValueError:
        return _fail('destination escapes the project root')
    return {
        'ok': True,
        'path': str(dest_real),
        'relative_path': dest_real.relative_to(root_real).as_posix(),
        'bytes': len(data),
        'sha256': digest,
        'subject': chosen,
        'kind': 'text',
    }
