"""Step 2.5 Pilot Calibration Gate (Checkpoint 1 of the text approval flow).

Before bulk Step 3 generation, the Owner calibrates the writing style on two
pilot chapters (1 narrative, 1 conceptual). This module:

1. selects those two pilot chapters deterministically from a chapters folder,
2. scores them with the AI judge (injectable; no network call in tests),
3. builds an immutable style_fingerprint.json (canonical JSON, SHA-256 bound),
4. locks the fingerprint through the store control plane (claim_lock), and
5. verifies a later fingerprint against the locked one to detect drift.

The fingerprint stays PENDING_M4_REVIEW for the Owner and Step 3 stays HELD
until the Owner accepts it. Nothing here auto-accepts a gate.

Stdlib only. Zero U+2013 and zero U+2014 in every file.
"""

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Optional

_PROJECT = Path(__file__).resolve().parent.parent
for _path in (str(_PROJECT), str(_PROJECT / 'step0')):
    if _path not in sys.path:
        sys.path.insert(0, _path)

try:
    from step0.db_store import FactoryDBStore
except ImportError:  # store not importable in isolation; injected mocks still work
    FactoryDBStore = None  # type: ignore

from step1.ai_judge import run_ai_judge as default_run_ai_judge  # noqa: E402

SCHEMA_VERSION = 'step2.pilot.v1'
STYLE_FINGERPRINT_SCHEMA = 'style.fingerprint.v1'
FINGERPRINT_FILENAME = 'style_fingerprint.json'
LOCK_RESOURCE_PREFIX = 'style_fingerprint:'

NARRATIVE_MODE_WORDS = ('narrative', 'story', 'storytelling')
CONCEPTUAL_MODE_WORDS = ('conceptual', 'analytical', 'reference', 'technical', 'theory', 'principle')
NARRATIVE_TITLE_WORDS = ('story', 'narrative', 'tale', 'episode', 'chronicle', 'account', 'journey')
CONCEPTUAL_TITLE_WORDS = ('concept', 'analysis', 'reference', 'technical', 'theory', 'principle', 'framework')


class StyleFingerprintLocked(Exception):
    """The style fingerprint is already locked; it is immutable by default.

    Carries the existing fingerprint path and SHA-256 so a caller (or the
    Owner override path) can inspect what is already locked.
    """

    def __init__(self, existing_path: str, existing_sha256: str, owner: str = ''):
        self.existing_path = existing_path
        self.existing_sha256 = existing_sha256
        self.owner = owner
        short = existing_sha256[:16] + '...' if existing_sha256 else 'unknown'
        message = 'Style fingerprint already locked at ' + str(existing_path)
        message += ' (sha256=' + short + ')'
        if owner:
            message += ' by ' + str(owner)
        super().__init__(message)


def utc_now() -> str:
    """ISO-8601 UTC timestamp with Z suffix, second precision."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def canonical_json(payload) -> str:
    """Canonical JSON: sorted keys, UTF-8, no whitespace."""
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def sha256_text(text: str) -> str:
    return hashlib.sha256(str(text).encode('utf-8')).hexdigest()


def sha256_file(path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fingerprint_sha256(fingerprint: dict) -> str:
    """SHA-256 of the fingerprint content, excluding its lock record."""
    content = {key: value for key, value in fingerprint.items() if key != 'lock'}
    return sha256_text(canonical_json(content))


def write_atomic(path, content: str) -> Path:
    """Atomic write: temp file in the same folder, then replace."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(content, encoding='utf-8')
    temp.replace(path)
    return path


def _read_chapter(path: Path) -> dict:
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def is_narrative_chapter(chapter: dict) -> bool:
    """Deterministic narrative vs conceptual classification.

    An explicit mode field wins. Otherwise the heading decides: a narrative
    word (story, narrative, tale, episode...) marks narrative; a conceptual
    word (concept, analysis, theory...) marks conceptual; a chapter with
    neither defaults to conceptual (plain explanatory prose).
    """
    mode = str(chapter.get('mode') or '').strip().lower()
    if mode in NARRATIVE_MODE_WORDS:
        return True
    if mode in CONCEPTUAL_MODE_WORDS:
        return False
    title = str(chapter.get('title') or chapter.get('heading') or '').lower()
    has_narrative = any(word in title for word in NARRATIVE_TITLE_WORDS)
    has_conceptual = any(word in title for word in CONCEPTUAL_TITLE_WORDS)
    if has_conceptual and not has_narrative:
        return False
    return has_narrative


def select_pilot_chapters(chapters_dir, narrative_count: int = 1,
                          conceptual_count: int = 1) -> tuple:
    """Pick the pilot chapters, deterministically, from chapters_dir.

    Chapter files are the *.json files of the folder, visited in sorted order.
    Returns (narrative_paths, conceptual_paths). Raises ValueError when the
    folder is missing or either kind has fewer chapters than requested; a
    pilot gate never runs on a silently incomplete sample.
    """
    chapters_dir = Path(chapters_dir)
    if not chapters_dir.is_dir():
        raise ValueError('Chapters directory does not exist: ' + str(chapters_dir))
    narrative = []
    conceptual = []
    for chapter_path in sorted(chapters_dir.glob('*.json')):
        chapter = _read_chapter(chapter_path)
        if is_narrative_chapter(chapter):
            if len(narrative) < narrative_count:
                narrative.append(chapter_path)
        elif len(conceptual) < conceptual_count:
            conceptual.append(chapter_path)
        if len(narrative) >= narrative_count and len(conceptual) >= conceptual_count:
            break
    if len(narrative) < narrative_count:
        raise ValueError('Insufficient narrative chapters: found ' + str(len(narrative))
                         + ', need ' + str(narrative_count))
    if len(conceptual) < conceptual_count:
        raise ValueError('Insufficient conceptual chapters: found ' + str(len(conceptual))
                         + ', need ' + str(conceptual_count))
    return narrative, conceptual


def score_pilot_chapters(narrative_chapters, conceptual_chapters,
                         judge_fn: Optional[Callable] = None, root=None) -> dict:
    """Score the pilot chapters with the AI judge.

    judge_fn is injectable for tests: it is called as judge_fn(root, subjects)
    and must return {subject: score}. Defaults to step1.ai_judge.run_ai_judge.
    Scores never approve anything; they only flag.
    """
    if judge_fn is None:
        judge_fn = default_run_ai_judge
    root = Path(root) if root is not None else Path.cwd()
    chapters = list(narrative_chapters) + list(conceptual_chapters)
    subjects = [Path(chapter).stem for chapter in chapters]
    judged = judge_fn(str(root), subjects)
    if not isinstance(judged, dict):
        judged = {}
    scores = {subject: judged.get(subject, {}) for subject in subjects}
    return {
        'schema_version': SCHEMA_VERSION,
        'scored_at': utc_now(),
        'narrative_chapters': [Path(chapter).stem for chapter in narrative_chapters],
        'conceptual_chapters': [Path(chapter).stem for chapter in conceptual_chapters],
        'scores': scores,
        'note': 'AI judgement can flag but never approve. Acceptance stays human.',
    }


def build_style_fingerprint(subject_slug: str, style_pack_id: str, pilot_scores: dict,
                            narrative_chapters, conceptual_chapters,
                            prompt_version: str = '1.0', rubric_version: str = '1.0') -> dict:
    """Build the calibration fingerprint from the scored pilot chapters.

    Fields: storytelling_mode, depth_level, glossary_register, visual_cadence,
    pilot_chapters (id, mode, title, sha256), prompt_version, rubric_version,
    created_at, plus the Owner gate vocabulary (PENDING_M4_REVIEW, HELD_STEP3).
    """
    pilot_chapters = []
    for mode, paths in (('narrative', narrative_chapters),
                        ('conceptual', conceptual_chapters)):
        for chapter_path in paths:
            chapter_path = Path(chapter_path)
            chapter = _read_chapter(chapter_path)
            pilot_chapters.append({
                'chapter_id': chapter_path.stem,
                'mode': mode,
                'title': str(chapter.get('title') or chapter_path.stem),
                'sha256': sha256_file(chapter_path),
            })
    scores = pilot_scores.get('scores') if isinstance(pilot_scores, dict) else {}
    scores = scores if isinstance(scores, dict) else {}
    narrative_scores = {cid: scores.get(cid, {})
                        for cid in (pilot_scores.get('narrative_chapters') or [])}
    conceptual_scores = {cid: scores.get(cid, {})
                         for cid in (pilot_scores.get('conceptual_chapters') or [])}
    return {
        'schema': STYLE_FINGERPRINT_SCHEMA,
        'subject_slug': str(subject_slug),
        'style_pack_id': str(style_pack_id),
        'storytelling_mode': 'documentary' if style_pack_id == 'history_connect_alif_laila' else 'mixed',
        'depth_level': 'deep' if style_pack_id == 'veritasium_misconception_first' else 'standard',
        'glossary_register': True,
        'visual_cadence': '250-400 words per visual anchor',
        'pilot_chapters': pilot_chapters,
        'narrative_scores': narrative_scores,
        'conceptual_scores': conceptual_scores,
        'prompt_version': str(prompt_version),
        'rubric_version': str(rubric_version),
        'acceptance_status': 'PENDING_M4_REVIEW',
        'step3_status': 'HELD_STEP3',
        'created_at': utc_now(),
    }


def _fingerprint_path(runtime_root, subject_slug: str) -> Path:
    return Path(runtime_root) / 'step2' / str(subject_slug) / FINGERPRINT_FILENAME


def lock_style_fingerprint(store, subject_slug: str, fingerprint: dict,
                           owner: str = 'owner', ttl_seconds: int = 86400,
                           runtime_root=None, override: bool = False) -> str:
    """Lock the fingerprint through the store and write it once.

    The fingerprint file is immutable by default: a second lock attempt raises
    StyleFingerprintLocked carrying the existing path and SHA-256. The Owner
    override is the explicit override=True argument; it is never automatic.

    The store lock (claim_lock on resource 'style_fingerprint:<slug>') is held
    only while writing and is released afterwards; the written file plus its
    lock record is what stays immutable.

    Returns the fingerprint path as a string.
    """
    runtime_root = Path(runtime_root) if runtime_root is not None else Path('runtime')
    path = _fingerprint_path(runtime_root, subject_slug)
    if path.is_file() and not override:
        raise StyleFingerprintLocked(str(path), sha256_file(path))
    resource_id = LOCK_RESOURCE_PREFIX + str(subject_slug)
    lock = store.claim_lock(resource_id=resource_id, owner_agent=owner,
                            ttl_seconds=int(ttl_seconds), lock_kind='resource',
                            subject_slug=str(subject_slug), step='step2')
    if not isinstance(lock, dict) or not lock.get('acquired'):
        existing_sha = sha256_file(path) if path.is_file() else fingerprint_sha256(fingerprint)
        conflict_owner = str((lock or {}).get('owner_agent') or '') if isinstance(lock, dict) else ''
        raise StyleFingerprintLocked(str(path), existing_sha, owner=conflict_owner)
    try:
        content_sha = fingerprint_sha256(fingerprint)
        payload = {key: value for key, value in fingerprint.items() if key != 'lock'}
        payload['lock'] = {
            'resource_id': resource_id,
            'owner': str(owner),
            'acquired_at': utc_now(),
            'sha256': content_sha,
        }
        write_atomic(path, canonical_json(payload) + '\n')
    finally:
        store.release_lock(resource_id, owner)
    return str(path)


def verify_against_lock(store, subject_slug: str, current_fingerprint: dict,
                        runtime_root=None) -> dict:
    """Compare current_fingerprint with the locked fingerprint (drift detection).

    Returns {drift, locked_sha256, current_sha256, locked_by, details}. Drift is
    True when the locked file is missing or unreadable, or when the content
    hash no longer matches; details then names the changed fields.
    """
    runtime_root = Path(runtime_root) if runtime_root is not None else Path('runtime')
    path = _fingerprint_path(runtime_root, subject_slug)
    resource_id = LOCK_RESOURCE_PREFIX + str(subject_slug)
    current_sha = fingerprint_sha256(current_fingerprint)
    try:
        locks = store.list_active_locks(subject_slug) if store is not None else []
        locks = locks if isinstance(locks, list) else []
    except Exception:
        locks = []
    locked_by = sorted({str(item.get('owner_agent')) for item in locks
                        if isinstance(item, dict) and item.get('resource_id') == resource_id
                        and item.get('owner_agent')})
    if not path.is_file():
        return {'drift': True, 'locked_sha256': '', 'current_sha256': current_sha,
                'locked_by': locked_by, 'details': {'error': 'NO_LOCKED_FINGERPRINT'}}
    try:
        locked_data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {'drift': True, 'locked_sha256': '', 'current_sha256': current_sha,
                'locked_by': locked_by, 'details': {'error': 'LOCKED_FINGERPRINT_UNREADABLE'}}
    if not isinstance(locked_data, dict):
        return {'drift': True, 'locked_sha256': '', 'current_sha256': current_sha,
                'locked_by': locked_by, 'details': {'error': 'LOCKED_FINGERPRINT_UNREADABLE'}}
    locked_sha = str((locked_data.get('lock') or {}).get('sha256') or '')
    locked_content = {key: value for key, value in locked_data.items() if key != 'lock'}
    drift = locked_sha != current_sha
    details = {}
    if drift:
        details = {
            'changed_fields': sorted(key for key in set(locked_content) | set(current_fingerprint)
                                     if locked_content.get(key) != current_fingerprint.get(key)),
        }
    return {'drift': drift, 'locked_sha256': locked_sha, 'current_sha256': current_sha,
            'locked_by': locked_by, 'details': details}


def main(argv: list) -> int:
    """CLI: select pilots, score, build fingerprint, lock (or dry run).

    Exit codes: 0 success, 1 invalid input, 2 fingerprint already locked.
    """
    parser = argparse.ArgumentParser(description='Step 2.5 Pilot Calibration Gate')
    parser.add_argument('--subject', required=True, help='Subject slug, e.g. polity')
    parser.add_argument('--chapters-dir', default=None, help='Folder of chapter JSON files')
    parser.add_argument('--style-pack', default='history_connect_alif_laila', help='Style pack id')
    parser.add_argument('--documents-dir', default=None, help='Deprecated alias for --chapters-dir')
    parser.add_argument('--runtime-root', default=None, help='Runtime root (default: ./runtime)')
    parser.add_argument('--narrative-count', type=int, default=1)
    parser.add_argument('--conceptual-count', type=int, default=1)
    parser.add_argument('--prompt-version', default='1.0')
    parser.add_argument('--rubric-version', default='1.0')
    parser.add_argument('--override', action='store_true',
                        help='Owner override: replace an existing locked fingerprint')
    parser.add_argument('--dry-run', action='store_true', help='Build without locking')
    args = parser.parse_args(argv)

    chapters_dir = Path(args.chapters_dir or args.documents_dir or '')
    try:
        narrative, conceptual = select_pilot_chapters(
            chapters_dir, narrative_count=args.narrative_count,
            conceptual_count=args.conceptual_count)
    except ValueError as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1
    print('Selected narrative: ' + str([path.stem for path in narrative]))
    print('Selected conceptual: ' + str([path.stem for path in conceptual]))

    pilot_scores = score_pilot_chapters(narrative, conceptual)
    fingerprint = build_style_fingerprint(
        args.subject, args.style_pack, pilot_scores, narrative, conceptual,
        prompt_version=args.prompt_version, rubric_version=args.rubric_version)

    if args.dry_run:
        print('DRY RUN: fingerprint built (not locked)')
        print(canonical_json(fingerprint))
        return 0

    if FactoryDBStore is None:
        print('ERROR: factory store is not importable in this environment', file=sys.stderr)
        return 1
    store = FactoryDBStore()
    try:
        path = lock_style_fingerprint(store, args.subject, fingerprint,
                                      runtime_root=args.runtime_root,
                                      override=args.override)
    except StyleFingerprintLocked as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 2
    print('Locked style fingerprint at: ' + path)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
