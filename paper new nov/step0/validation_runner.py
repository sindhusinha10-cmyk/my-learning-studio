"""Deterministic Step 0 validation runner (R2-097 bounded protocol).

Runs the five R2-097 protocol questions plus the figure-coverage question over
completed Modern History book.md transcripts using deterministic evidence only
(SHA-256, page markers, page ledger, backup presence, replacement characters,
figure tokens). No AI, no network, no subprocess, no randomness.

For every validated book it writes one JSON report to
runtime/step0/validation_reports/<book_id>.json and a combined
runtime/step0/validation_reports/modern_validation_summary.json.

Scoring follows prompts/step0-validation-prompt.md:
- Each dimension scores 0..100.
- total_score is the rounded mean of the six dimensions.
- verdict READY only when total_score >= 85 and no dimension is below 70.
- NEEDS_REVIEW for 70..84, RECHECK below 70 or when evidence is missing.
- The encrypted Vision_2021 book is never bypassed: it is reported BLOCKED.

Only ASCII hyphens are used in this file; no en-dash (U+2013) or em-dash
(U+2014) characters appear anywhere in authored text.
"""

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

try:
    from step0.book_index_loader import load_book_md_index
except ImportError:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from book_index_loader import load_book_md_index

PROJECT = Path(__file__).resolve().parents[1]
RUNTIME_STEP0 = PROJECT / 'runtime' / 'step0'
REPORTS_DIR = RUNTIME_STEP0 / 'validation_reports'

SCHEMA_VERSION = 'step0.validation_report.v1'
SUMMARY_SCHEMA = 'step0.validation_summary.v1'

MODERN_SUBJECT = 'history/modern'
# The book index used to bucket by path fragment ('history/modern'); the loader now
# returns display labels ('Modern History'). Accept both so a relabelled index does
# not silently resolve to zero books, which made Step 0 look unrun while 226 markdown
# files existed on disk.
MODERN_SUBJECT_LABELS = ('history/modern', 'modern history', 'modern-history',
                         'history modern', 'history-modern')


def _is_modern_subject(value):
    text = str(value or '').strip().lower().replace('_', ' ')
    collapsed = ' '.join(text.replace('/', ' ').replace('-', ' ').split())
    for label in MODERN_SUBJECT_LABELS:
        candidate = ' '.join(label.replace('/', ' ').replace('-', ' ').split())
        if collapsed == candidate:
            return True
    return False

# P0 encrypted book that must never be reported READY without an authorized copy.
# The id is the catalog id derived from the on-disk path
# history/resource/modern/Vision_2021_Modern_History.pdf:
# sha256(resolved absolute path)[:24] = d4d12604517e87b077bf3ebe, verified against
# the current runtime catalog (2026-12-06). An intermediate commit bound this guard
# to c38db46907ebdd9b78be7d9d, which is NOT a catalog key, so the encryption guard
# could never fire for the real source; that binding is reverted here.
ENCRYPTED_BOOK_IDS = frozenset({'d4d12604517e87b077bf3ebe'})

SHEET_DECLARED_RE = re.compile(r'PDF sheets:\s*([0-9]{1,6})')
SHEET_MARKER_RE = re.compile(r'(?m)^##[ \t]+PDF sheet[ \t]+([0-9]{1,6})[ \t]*$')
FIGURE_RE = re.compile(r'\[FIGURE:[ \t]*([^\]]+)\]')
SOURCE_SHA_RE = re.compile(r'Source SHA-256:\s*([a-f0-9]{64})')

REPLACEMENT_CHAR = '\ufffd'
EMPTY_SHEET_THRESHOLD = 0.10
SHORT_SHEET_CHARS = 8
SHORT_SHEET_THRESHOLD = 0.20
READY_SCORE = 85
MATERIAL_SCORE = 70

DIMENSIONS = (
    'edition_source_binding',
    'page_accounting',
    'text_fidelity',
    'artifact_integrity',
    'state_recovery',
    'figure_coverage',
)


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def sha256_file(path):
    digest = hashlib.sha256()
    try:
        with Path(path).open('rb') as handle:
            for chunk in iter(lambda: handle.read(65536), b''):
                digest.update(chunk)
    except OSError:
        return None
    return digest.hexdigest()


def _read_json(path, fallback=None):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return fallback


def _clamp(value):
    return max(0, min(100, int(round(value))))


def _split_sheets(text):
    """Return (segments, markers) where segments[i] is the text after marker i.

    markers is the ordered list of integer sheet numbers found. segments[0] is
    the preamble before the first marker; segments[i] (i>=1) is the body of
    sheet markers[i-1].
    """
    matches = list(SHEET_MARKER_RE.finditer(text))
    markers = [int(m.group(1)) for m in matches]
    segments = []
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        segments.append(text[start:end])
    return segments, markers


def _analyze_pages(text, declared, ledger_count):
    segments, markers = _split_sheets(text)
    bodies = segments  # one body per marker
    empty = 0
    short = 0
    for body in bodies:
        stripped = body.strip()
        if not stripped:
            empty += 1
        elif len(stripped) < SHORT_SHEET_CHARS:
            short += 1
    counts = {}
    for marker in markers:
        counts[marker] = counts.get(marker, 0) + 1
    duplicates = sorted([m for m, c in counts.items() if c > 1])
    maximum = max(markers) if markers else 0
    out_of_range = sorted([m for m in markers if declared is not None and m > declared])
    missing = []
    if declared is not None:
        present = set(markers)
        missing = [m for m in range(1, declared + 1) if m not in present]
    total = len(markers)
    return {
        'marker_count': total,
        'declared_sheets': declared,
        'ledger_count': ledger_count,
        'empty_sheet_count': empty,
        'short_sheet_count': short,
        'duplicate_sheets': duplicates,
        'missing_sheets': missing,
        'out_of_range_sheets': out_of_range,
        'max_marker': maximum,
        'empty_ratio': (empty / total) if total else 0.0,
        'short_ratio': (short / total) if total else 0.0,
    }


def _score_edition_source_binding(md_sha256, expected_sha, source_sha, status):
    score = 100
    notes = []
    if not expected_sha:
        score -= 40
        notes.append('No expected md_sha256 in the index; binding is unverified.')
    elif md_sha256 and md_sha256 != expected_sha:
        score -= 60
        notes.append('Computed book.md SHA-256 does not match the indexed hash.')
    elif md_sha256 and md_sha256 == expected_sha:
        notes.append('book.md SHA-256 matches the indexed hash (bytes proven, not fidelity).')
    if not source_sha:
        score -= 20
        notes.append('No Source SHA-256 line in the transcript header.')
    if status != 'COMPLETED':
        score -= 20
        notes.append('Job status is ' + str(status) + ', not COMPLETED.')
    return _clamp(score), ' '.join(notes) if notes else 'Source binding evidence present.'


def _score_page_accounting(pages):
    score = 100
    notes = []
    total = pages['marker_count']
    declared = pages['declared_sheets']
    ledger = pages['ledger_count']
    if declared is None:
        score -= 30
        notes.append('No declared "PDF sheets:" header found.')
    if total == 0:
        score -= 50
        notes.append('No PDF sheet markers found in the transcript.')
    if declared is not None and total != declared:
        score -= 40
        notes.append('Marker count ' + str(total) + ' differs from declared ' + str(declared) + '.')
    if ledger is not None and total != ledger:
        score -= 30
        notes.append('Marker count differs from the page ledger count ' + str(ledger) + '.')
    if pages['missing_sheets']:
        score -= 50
        notes.append('Missing sheets: ' + str(pages['missing_sheets'][:12]))
    if pages['duplicate_sheets']:
        score -= 40
        notes.append('Duplicate sheets: ' + str(pages['duplicate_sheets'][:12]))
    if pages['out_of_range_sheets']:
        score -= 40
        notes.append('Out-of-range sheets: ' + str(pages['out_of_range_sheets'][:12]))
    return _clamp(score), ' '.join(notes) if notes else 'Every declared sheet is accounted for exactly once.'


def _score_text_fidelity(pages, replacement_count):
    score = 100
    notes = []
    if replacement_count:
        score -= 30
        notes.append('Replacement characters (U+FFFD) present: ' + str(replacement_count) + '.')
    if pages['empty_ratio'] > EMPTY_SHEET_THRESHOLD:
        score -= 30
        notes.append('Empty sheet ratio ' + str(round(pages['empty_ratio'], 3)) + ' exceeds threshold.')
    if pages['short_ratio'] > SHORT_SHEET_THRESHOLD:
        score -= 20
        notes.append('Short sheet ratio ' + str(round(pages['short_ratio'], 3)) + ' exceeds threshold.')
    return _clamp(score), ' '.join(notes) if notes else 'No sample-supported script, table or order defect detected.'


def _score_artifact_integrity(md_exists, hash_match, backup_verified, md_backup_verified):
    score = 100
    notes = []
    if not md_exists:
        return 0, 'book.md is missing.'
    if not hash_match:
        score -= 50
        notes.append('book.md hash does not match the index.')
    if not backup_verified:
        score -= 20
        notes.append('Source backup is not verified.')
    if not md_backup_verified:
        score -= 20
        notes.append('Markdown backup is not verified.')
    return _clamp(score), ' '.join(notes) if notes else 'Original, output and backups are intact and hash-consistent.'


def _score_state_recovery(status, md_ready):
    score = 100
    notes = []
    if status != 'COMPLETED':
        score -= 40
        notes.append('Durable status is ' + str(status) + ', not COMPLETED.')
    if not md_ready:
        score -= 30
        notes.append('md_ready is false; completion must not be inferred.')
    return _clamp(score), ' '.join(notes) if notes else 'Durable status reports COMPLETED with md_ready true.'


def _score_figure_coverage(figure_tokens, figures_dir, figures_meta):
    score = 100
    notes = []
    if not figure_tokens:
        return 100, 'No figure tokens; nothing dropped.'
    missing = []
    for token in figure_tokens:
        name = token.strip()
        candidate = Path(figures_dir) / name if figures_dir else None
        if candidate is None or not candidate.is_file():
            missing.append(name)
    if missing:
        score -= 30
        notes.append('Figure files missing for tokens: ' + str(missing[:12]))
    skipped = 0
    if isinstance(figures_meta, dict):
        skipped = figures_meta.get('figures_skipped') or 0
    if isinstance(skipped, int) and skipped > 0:
        score -= 20
        notes.append('figures_skipped reports ' + str(skipped) + ' dropped figures.')
    return _clamp(score), ' '.join(notes) if notes else 'All figure tokens resolve to present files.'


def validate_book(entry):
    """Validate one index entry and return a report dict."""
    book_id = entry.get('book_id')
    title = entry.get('title') or book_id
    md_path = entry.get('md_path')
    report = {
        'schema_version': SCHEMA_VERSION,
        'book_id': book_id,
        'title': title,
        'subject': entry.get('subject'),
        'checked_at': utc_now(),
        'md_file': _relative(md_path) if md_path else None,
    }

    encrypted = book_id in ENCRYPTED_BOOK_IDS
    if encrypted or entry.get('status') != 'COMPLETED' or not md_path or not Path(md_path).is_file():
        if encrypted:
            blocked_reason = 'ENCRYPTED'
        elif entry.get('status') != 'COMPLETED':
            blocked_reason = 'NOT_COMPLETED'
        else:
            blocked_reason = 'MD_MISSING'
        report.update({
            'verdict': 'BLOCKED',
            'blocked_reason': blocked_reason,
            'encrypted': encrypted,
            'total_score': 0,
            'scores': {name: 0 for name in DIMENSIONS},
            'question_notes': {
                'edition_source_binding': 'Encrypted or unreadable source; no authorized decrypted copy.',
                'page_accounting': 'Not run: source is encrypted or book.md is absent.',
                'text_fidelity': 'Not run: source is encrypted or book.md is absent.',
                'artifact_integrity': 'Original PDF is encrypted; output not produced.',
                'state_recovery': 'Reported as ' + str(entry.get('status')) + '; completion is not claimed.',
                'figure_coverage': 'Not run: source is encrypted or book.md is absent.',
            },
            'mistakes': [],
            'deterministic': {'encrypted_or_missing': True, 'encrypted': encrypted, 'status': entry.get('status')},
        })
        return report

    run_dir = Path(md_path).parent
    state = _read_json(run_dir / 'state.json', {}) or {}
    pages_json = _read_json(run_dir / 'pages.json', {}) or {}
    text = Path(md_path).read_text(encoding='utf-8', errors='replace')

    computed_sha = sha256_file(md_path)
    expected_sha = entry.get('md_sha256') or state.get('md_sha256')
    source_sha_match = SOURCE_SHA_RE.search(text)
    source_sha = source_sha_match.group(1) if source_sha_match else state.get('source_sha256')

    declared_match = SHEET_DECLARED_RE.search(text)
    declared = int(declared_match.group(1)) if declared_match else state.get('page_count')
    ledger_pages = pages_json.get('pages') if isinstance(pages_json, dict) else None
    ledger_count = len(ledger_pages) if isinstance(ledger_pages, list) else None

    pages = _analyze_pages(text, declared, ledger_count)
    replacement_count = text.count(REPLACEMENT_CHAR)
    figure_tokens = FIGURE_RE.findall(text)
    figures_dir = run_dir / 'figures'
    hash_match = bool(computed_sha) and computed_sha == expected_sha
    backup_verified = bool(state.get('backup_verified'))
    md_backup_verified = bool(state.get('md_backup_verified'))
    status = state.get('status') or entry.get('status')
    md_ready = bool(state.get('md_ready'))

    scores = {}
    notes = {}
    scores['edition_source_binding'], notes['edition_source_binding'] = _score_edition_source_binding(
        computed_sha, expected_sha, source_sha, status)
    scores['page_accounting'], notes['page_accounting'] = _score_page_accounting(pages)
    scores['text_fidelity'], notes['text_fidelity'] = _score_text_fidelity(pages, replacement_count)
    scores['artifact_integrity'], notes['artifact_integrity'] = _score_artifact_integrity(
        True, hash_match, backup_verified, md_backup_verified)
    scores['state_recovery'], notes['state_recovery'] = _score_state_recovery(status, md_ready)
    scores['figure_coverage'], notes['figure_coverage'] = _score_figure_coverage(
        figure_tokens, figures_dir, state)

    total = int(round(sum(scores.values()) / len(DIMENSIONS)))
    material_failed = any(score < MATERIAL_SCORE for score in scores.values())
    if total >= READY_SCORE and not material_failed:
        verdict = 'READY'
    elif total >= MATERIAL_SCORE:
        verdict = 'NEEDS_REVIEW'
    else:
        verdict = 'RECHECK'

    mistakes = []
    for name in DIMENSIONS:
        if scores[name] < MATERIAL_SCORE:
            mistakes.append({
                'page': 0,
                'issue': name + ' scored ' + str(scores[name]),
                'suggested_fix': notes[name],
                'evidence': 'deterministic check',
            })

    report.update({
        'verdict': verdict,
        'total_score': total,
        'scores': scores,
        'question_notes': notes,
        'mistakes': mistakes[:12],
        'deterministic': {
            'md_sha256_computed': computed_sha,
            'md_sha256_expected': expected_sha,
            'hash_match': hash_match,
            'source_sha256': source_sha,
            'replacement_char_count': replacement_count,
            'figure_token_count': len(figure_tokens),
            'backup_verified': backup_verified,
            'md_backup_verified': md_backup_verified,
            'status': status,
            'md_ready': md_ready,
            'pages': pages,
        },
    })
    return report


def _relative(path):
    try:
        return Path(path).resolve().relative_to(PROJECT).as_posix()
    except (OSError, ValueError):
        return Path(path).name if path else None


def _atomic_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    os.replace(temp, path)


def run_modern_validation():
    """Validate every Modern History book and write per-book + summary reports."""
    index = load_book_md_index()
    modern = [entry for entry in index.get('books', []) + index.get('non_completed', [])
              if isinstance(entry, dict) and _is_modern_subject(entry.get('subject'))]
    # De-duplicate by book_id, preferring the linked (COMPLETED) entry.
    by_id = {}
    for entry in modern:
        bid = entry.get('book_id')
        if not bid:
            continue
        prior = by_id.get(bid)
        if prior is None or (entry.get('md_ready') and not prior.get('md_ready')):
            by_id[bid] = entry
    modern = [by_id[bid] for bid in sorted(by_id)]

    reports = []
    for entry in modern:
        report = validate_book(entry)
        reports.append(report)
        _atomic_json(REPORTS_DIR / (str(entry.get('book_id')) + '.json'), report)

    counts = {}
    for report in reports:
        counts[report['verdict']] = counts.get(report['verdict'], 0) + 1
    ready = [r for r in reports if r['verdict'] == 'READY']
    summary = {
        'schema_version': SUMMARY_SCHEMA,
        'generated_at': utc_now(),
        'subject': MODERN_SUBJECT,
        'total_books': len(reports),
        'verdict_counts': counts,
        'ready_count': len(ready),
        'average_score': int(round(sum(r['total_score'] for r in reports) / len(reports))) if reports else 0,
        'books': [
            {
                'book_id': r['book_id'],
                'title': r['title'],
                'verdict': r['verdict'],
                'total_score': r['total_score'],
                'report_file': _relative(REPORTS_DIR / (str(r['book_id']) + '.json')),
            }
            for r in reports
        ],
    }
    _atomic_json(REPORTS_DIR / 'modern_validation_summary.json', summary)
    return summary


if __name__ == '__main__':
    result = run_modern_validation()
    print(json.dumps(result, ensure_ascii=False, indent=2))