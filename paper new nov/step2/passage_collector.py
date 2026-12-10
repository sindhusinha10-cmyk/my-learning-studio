"""Step 2 Stage 1A Station A - Passage Collector.

Deterministic passage extraction from an accepted Station 1 handoff directory.
Reads book.md and pages.json, splits the book into page-level verbatim
blocks matched to accepted COVERED skeleton nodes, and writes passages.jsonl.

Standard library only. No network, no subprocess, no external dependencies,
no randomness: the same inputs always produce the same outputs. All passage
text is extracted verbatim - no normalization, no case folding, no dash
conversion - so Devanagari, negation, digits and source hyphens survive
exactly. Table blocks are never split into cells because splits happen only
at page boundaries.

Only ASCII hyphens are used in this file; no en-dash (U+2013) or em-dash
(U+2014) characters appear anywhere.
"""

import hashlib
import json
import re
from pathlib import Path

SCHEMA_VERSION = 'step2.passage.v1'

ACCEPTED_STATUS = 'ACCEPTED_M4'

STATION_FILES = ('acceptance.json', 'skeleton.json', 'manifest.json', 'toc.json')

# PDF sheet markers emitted by Step 0, e.g. "## PDF sheet 3".
SHEET_MARKER_RE = re.compile(r'^[ \t]*##[ \t]+PDF sheet[ \t]+([0-9]{1,6})[ \t]*$', re.MULTILINE)

# Structural markers to record but not include in raw_text
SOURCE_COMMENT_RE = re.compile(r'<!-- source:[a-f0-9]{64} sheet:[0-9]+ -->')
ANCHOR_RE = re.compile(r'<a id="sheet-[0-9]+"></a>')


def sha256_bytes(data: bytes) -> str:
    """SHA-256 hex digest of raw bytes."""
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    """SHA-256 hex digest of a UTF-8 encoded string."""
    return sha256_bytes(text.encode('utf-8'))


def canonical_json(payload) -> str:
    """Canonical, deterministic JSON encoding (sorted keys, UTF-8)."""
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _read_text(path: Path) -> str:
    return Path(path).read_text(encoding='utf-8')


def _read_json(path: Path):
    return json.loads(_read_text(path))


def _block_id(node_id: str, page_number: int, start_char: int, end_char: int) -> str:
    """Deterministic block id in blk_<32-hex> form (uuid4_hex-shaped).

    Derived from content identifiers only, so identical inputs always yield
    the same id. No random generator is used.
    """
    material = canonical_json([str(node_id), int(page_number), int(start_char), int(end_char)])
    return 'blk_' + sha256_bytes(material.encode('utf-8'))[:32]


def find_accepted_station(root: Path) -> Path:
    """Find and validate the accepted Station 1 handoff directory.

    Searches root/accepted/ for station directories containing
    acceptance.json, skeleton.json, manifest.json and toc.json. A station is
    valid when acceptance_status equals ACCEPTED_M4, is_accepted_toc is true,
    and the skeleton_sha256 / toc_sha256 recorded in acceptance.json match
    the hashed files on disk.

    Returns the first valid station directory path (directory name order).
    Raises FileNotFoundError when no accepted station directory exists and
    ValueError when stations exist but none passes validation.
    """
    root_path = Path(root)
    accepted_root = root_path / 'accepted'
    candidates = []
    if accepted_root.is_dir():
        for entry in sorted(accepted_root.iterdir(), key=lambda item: item.name):
            if entry.is_dir():
                candidates.append(entry)

    if not candidates:
        raise FileNotFoundError(
            'No accepted Station 1 handoff directory found under ' + str(accepted_root)
        )

    failures = []
    for station in candidates:
        reason = _validate_station(station)
        if reason is None:
            return station
        failures.append(station.name + ': ' + reason)

    raise ValueError(
        'No accepted Station 1 handoff directory passes validation under '
        + str(accepted_root)
        + '. Failures: '
        + '; '.join(failures)
    )


def _validate_station(station: Path):
    """Return None if the station is valid, otherwise a descriptive reason."""
    missing = [name for name in STATION_FILES if not (station / name).is_file()]
    if missing:
        return 'missing files: ' + ', '.join(missing)
    try:
        acceptance = _read_json(station / 'acceptance.json')
    except (ValueError, OSError) as exc:
        return 'acceptance.json is unreadable: ' + str(exc)
    if not isinstance(acceptance, dict):
        return 'acceptance.json must contain a JSON object'
    if acceptance.get('acceptance_status') != ACCEPTED_STATUS:
        return ('acceptance_status is ' + str(acceptance.get('acceptance_status'))
                + ', expected ' + ACCEPTED_STATUS)
    if acceptance.get('is_accepted_toc') is not True:
        return 'is_accepted_toc is not true'
    expected_skeleton = acceptance.get('skeleton_sha256')
    expected_toc = acceptance.get('toc_sha256')
    if not isinstance(expected_skeleton, str) or not expected_skeleton:
        return 'acceptance.json does not record skeleton_sha256'
    if not isinstance(expected_toc, str) or not expected_toc:
        return 'acceptance.json does not record toc_sha256'
    try:
        actual_skeleton = sha256_bytes((station / 'skeleton.json').read_bytes())
        actual_toc = sha256_bytes((station / 'toc.json').read_bytes())
    except OSError as exc:
        return 'cannot hash station files: ' + str(exc)
    if actual_skeleton != expected_skeleton:
        return ('skeleton hash mismatch: recorded ' + expected_skeleton + ', actual ' + actual_skeleton)
    if actual_toc != expected_toc:
        return ('toc hash mismatch: recorded ' + expected_toc + ', actual ' + actual_toc)
    return None


def load_skeleton(station_dir: Path) -> dict:
    """Load and return skeleton.json from a station directory."""
    station = Path(station_dir)
    skeleton_path = station / 'skeleton.json'
    if not skeleton_path.is_file():
        raise FileNotFoundError('skeleton.json not found in station directory: ' + str(station))
    try:
        skeleton = _read_json(skeleton_path)
    except ValueError as exc:
        raise ValueError('skeleton.json is not valid JSON: ' + str(exc))
    if not isinstance(skeleton, dict):
        raise ValueError('skeleton.json must contain a JSON object')
    return skeleton


def _iter_page_segments(text: str):
    """Split book text into page segments at "## PDF sheet N" markers.

    Each segment is a dict with sheet (int), start_char and end_char (end
    exclusive). Segments partition the whole text with no gaps or overlaps so
    their concatenation reconstructs the source exactly. Text before the
    first marker is absorbed into the first page segment.
    """
    matches = list(SHEET_MARKER_RE.finditer(text))
    segments = []
    if not matches:
        segments.append({'sheet': 1, 'start_char': 0, 'end_char': len(text)})
        return segments
    for index, match in enumerate(matches):
        sheet = int(match.group(1))
        start = match.start()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        if index == 0 and start > 0:
            start = 0
        segments.append({'sheet': sheet, 'start_char': start, 'end_char': end})
    return segments


def _load_pages(pages_json_path: Path):
    """Load the page ledger from pages.json, sorted by page number."""
    payload = _read_json(pages_json_path)
    if isinstance(payload, dict):
        raw = payload.get('pages')
        if raw is None and isinstance(payload.get('ledger'), list):
            raw = payload.get('ledger')
    else:
        raw = payload
    if not isinstance(raw, list):
        raise ValueError('pages.json must contain a pages list')
    pages = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        try:
            page = int(item.get('page'))
        except (TypeError, ValueError):
            continue
        if page < 1:
            continue
        pages.append({
            'page': page,
            'printed_label': item.get('printed_label'),
            'sheet_start': item.get('sheet_start'),
            'sheet_end': item.get('sheet_end'),
            'native_chars': item.get('native_chars'),
        })
    pages.sort(key=lambda item: item['page'])
    return pages


def _node_sheet_ranges(skeleton: dict):
    """Ordered list of {node_id, sheet_start, sheet_end} for COVERED nodes."""
    ranges = []
    nodes = skeleton.get('nodes')
    if not isinstance(nodes, list):
        return ranges
    for node in nodes:
        if not isinstance(node, dict):
            continue
        if node.get('status') != 'COVERED':
            continue
        node_id = node.get('id')
        if not isinstance(node_id, str) or not node_id:
            continue
        source_map = node.get('source_map')
        if not isinstance(source_map, list):
            continue
        for entry in source_map:
            if not isinstance(entry, dict):
                continue
            try:
                start = int(entry.get('sheet_start'))
                end = int(entry.get('sheet_end'))
            except (TypeError, ValueError):
                continue
            if start is None or end is None or start < 1 or end < start:
                continue
            ranges.append({'node_id': node_id, 'sheet_start': start, 'sheet_end': end})
    return ranges


def _match_node(sheet: int, ranges):
    for item in ranges:
        if item['sheet_start'] <= sheet <= item['sheet_end']:
            return item
    return {'node_id': '', 'sheet_start': sheet, 'sheet_end': sheet}


def _extract_structural_lines(text: str) -> list[dict]:
    """Extract structural lines (sheet markers, source comments, anchors) for ledger."""
    structural = []
    for match in SHEET_MARKER_RE.finditer(text):
        structural.append({
            'type': 'sheet_marker',
            'text': match.group(0),
            'start_char': match.start(),
            'end_char': match.end(),
            'sheet': int(match.group(1)),
        })
    for match in SOURCE_COMMENT_RE.finditer(text):
        structural.append({
            'type': 'source_comment',
            'text': match.group(0),
            'start_char': match.start(),
            'end_char': match.end(),
        })
    for match in ANCHOR_RE.finditer(text):
        structural.append({
            'type': 'anchor',
            'text': match.group(0),
            'start_char': match.start(),
            'end_char': match.end(),
        })
    structural.sort(key=lambda item: item['start_char'])
    return structural


def extract_passages(
    skeleton: dict,
    book_md_path: Path,
    pages_json_path: Path,
    source_id: str,
    step0_job_id: str,
    book_title: str,
    edition: str | None,
    edition_status: str,
    source_pdf_sha256: str,
    book_md_sha256: str,
    pages_sha256: str,
) -> list[dict]:
    """Extract verbatim page-level passages from book.md matched to skeleton nodes.

    Each passage dict has: block_id, source_id, step0_job_id, book_title,
    edition, edition_status, source_pdf_sha256, book_md_sha256, pages_sha256,
    pdf_sheet, printed_page, order_index, kind, extraction_method, char_start,
    char_end, raw_text, raw_text_sha256, disposition, reason, node_id,
    sheet_start, sheet_end, page_number, page_text_sha256.

    The list is sorted by page_number then start_char. All text is verbatim:
    raw_text equals book_text[start_char:end_char] exactly.
    """
    if not isinstance(skeleton, dict):
        raise ValueError('skeleton must be a JSON object')
    book_path = Path(book_md_path)
    if not book_path.is_file():
        raise FileNotFoundError('book.md not found: ' + str(book_path))
    text = _read_text(book_path)
    pages = _load_pages(pages_json_path)
    known_pages = {item['page'] for item in pages}
    ranges = _node_sheet_ranges(skeleton)
    segments = _iter_page_segments(text)
    structural_ledger = _extract_structural_lines(text)

    passages = []
    order_index = 0
    # Build page_number -> printed_label lookup from pages ledger
    page_printed = {item['page']: item.get('printed_label') for item in pages}
    for segment in segments:
        sheet = segment['sheet']
        if sheet in known_pages:
            page_number = sheet
        elif pages:
            page_number = pages[0]['page']
        else:
            page_number = sheet
        matched = _match_node(sheet, ranges)
        start_char = segment['start_char']
        end_char = segment['end_char']
        raw_text = text[start_char:end_char]
        page_text_sha256 = sha256_text(raw_text)

        kind = 'paragraph'
        if raw_text.strip().startswith('#'):
            kind = 'heading'
        elif raw_text.strip().startswith('- ') or raw_text.strip().startswith('* '):
            kind = 'list_item'
        elif '|' in raw_text and raw_text.count('|') >= 2:
            kind = 'table_block'
        elif '[FIGURE:' in raw_text:
            kind = 'figure_ref'

        disposition = 'PLACED' if matched['node_id'] else 'EXCLUDED_WITH_REASON'
        reason = '' if matched['node_id'] else 'no covering COVERED node'

        passages.append({
            'block_id': _block_id(matched['node_id'] or 'unplaced', page_number, start_char, end_char),
            'source_id': source_id,
            'step0_job_id': step0_job_id,
            'book_title': book_title,
            'edition': edition,
            'edition_status': edition_status,
            'source_pdf_sha256': source_pdf_sha256,
            'book_md_sha256': book_md_sha256,
            'pages_sha256': pages_sha256,
            'pdf_sheet': sheet,
            'printed_page': page_printed.get(page_number),
            'order_index': order_index,
            'kind': kind,
            'extraction_method': 'markdown-sheet-range-v1',
            'start_char': start_char,
            'end_char': end_char,
            'char_start': start_char,
            'char_end': end_char,
            'raw_text': raw_text,
            'raw_text_sha256': sha256_text(raw_text),
            'disposition': disposition,
            'reason': reason,
            'node_id': matched['node_id'],
            'sheet_start': matched['sheet_start'],
            'sheet_end': matched['sheet_end'],
            'page_number': page_number,
            'page_text_sha256': page_text_sha256,
        })
        order_index += 1

    passages.sort(key=lambda item: (item['page_number'], item['char_start']))
    return passages


def build_passage_map(passages: list) -> dict:
    """Group passages by node_id, preserving input order within each group."""
    passage_map = {}
    for passage in passages:
        node_id = passage.get('node_id', '')
        if not isinstance(node_id, str):
            node_id = str(node_id)
        passage_map.setdefault(node_id, []).append(passage)
    return passage_map


def write_passages_jsonl(passages: list, output_path: Path) -> None:
    """Write passages as JSONL: one deterministic JSON object per line."""
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('w', encoding='utf-8', newline='\n') as handle:
        for passage in passages:
            handle.write(canonical_json(passage) + '\n')


def verify_reconstruction(passages: list, book_md_path: Path) -> tuple[bool, str]:
    """Reconstruct book text from passages and compare to the source.

    Passages are ordered by page_number then start_char and their raw_text
    fields are concatenated to reconstruct the source exactly.
    Returns (True, reconstruction_sha256) only when the reconstruction is an
    exact match of book.md. Returns (False, reconstruction_sha256) otherwise.
    """
    book_path = Path(book_md_path)
    source = _read_text(book_path) if book_path.is_file() else ''
    ordered = sorted(passages, key=lambda item: (int(item.get('page_number', 0)),
                                                  int(item.get('start_char', 0))))
    reconstructed = ''.join(str(item.get('raw_text', '')) for item in ordered)
    reconstruction_sha256 = sha256_text(reconstructed)
    return reconstructed == source, reconstruction_sha256


def collect_passages(
    station_dir: Path,
    book_md_path: Path,
    pages_json_path: Path,
    output_path: Path,
    source_id: str,
    step0_job_id: str,
    book_title: str,
    edition: str | None,
    edition_status: str,
    source_pdf_sha256: str,
    book_md_sha256: str,
    pages_sha256: str,
) -> dict:
    """Main orchestrator for Station 1A.

    Loads the accepted station skeleton, extracts passages, builds the
    node_id passage map, writes passages.jsonl and verifies reconstruction.
    Returns {total_passages, nodes_covered, bytes_processed,
    reconstruction_verified, reconstruction_sha256, structural_ledger}.
    """
    station = Path(station_dir)
    skeleton = load_skeleton(station)
    passages = extract_passages(
        skeleton,
        book_md_path,
        pages_json_path,
        source_id,
        step0_job_id,
        book_title,
        edition,
        edition_status,
        source_pdf_sha256,
        book_md_sha256,
        pages_sha256,
    )
    passage_map = build_passage_map(passages)
    write_passages_jsonl(passages, output_path)
    verified, reconstruction_sha256 = verify_reconstruction(passages, book_md_path)
    book_text = _read_text(book_md_path)
    structural_ledger = _extract_structural_lines(book_text)
    return {
        'total_passages': len(passages),
        'nodes_covered': len([key for key in passage_map if key]),
        'bytes_processed': len(book_text.encode('utf-8')),
        'reconstruction_verified': bool(verified),
        'reconstruction_sha256': reconstruction_sha256,
        'structural_ledger': structural_ledger,
    }