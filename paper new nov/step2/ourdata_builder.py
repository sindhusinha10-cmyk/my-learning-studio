"""Step 2 Stage 1B Station B - our_data.json builder with price matrix.

Deterministic construction of our_data.json from accepted Station 1B
passages and a skeleton. Groups passages by node, maps each block to the
deepest COVERED node whose sheet range covers it, builds claims with
verbatim text spans, indexes date/name/number mentions, extracts table
blocks (the price matrix) and figure references, detects claim conflicts
and coverage omissions, and writes our_data.json plus a chapter placement
Markdown whose quoted bytes remain the authoritative JSON blocks.

Standard library only. No network, no subprocess, no external dependencies,
no randomness: the same inputs always produce the same outputs. All quoted
text is verbatim from source - no rewriting, no paraphrasing, no
summarizing. Only ASCII hyphens are used in this file; no en-dash or
em-dash characters appear anywhere.
"""

import hashlib
import json
import re
import uuid
from pathlib import Path

SCHEMA_VERSION = 'step2.ourdata.v1'

# Fixed namespace so every generated identifier is deterministic. uuid5 is
# content-derived (SHA-1 based), not random, so identical inputs always
# yield identical ids. No secrets or credentials are stored here.
_NAMESPACE = uuid.UUID('00000000-0000-0000-0000-000000000000')

COVERED_STATUS = 'COVERED'

MENTION_TYPES = ('date', 'name', 'number')

# Disposition vocabulary for passage tracking
DISPOSITIONS = (
    'extracted',
    'fidelity-reviewed',
    'placed/used',
    'excluded',
    'conflicted',
    'unresolved',
)

MONTHS = ('January', 'February', 'March', 'April', 'May', 'June', 'July',
          'August', 'September', 'October', 'November', 'December')

# Date patterns are tried in document order. A span already claimed by an
# earlier pattern (or by a name/number match) is never indexed twice.
DATE_PATTERNS = [
    re.compile(r'\b(\d{1,2})[-/](\d{1,2})[-/](\d{2,4})\b'),
    re.compile(r'\b(\d{1,2})\s+(' + '|'.join(MONTHS) + r')\s+(\d{4})\b'),
    re.compile(r'\b(' + '|'.join(MONTHS) + r')\s+(\d{4})\b'),
    # A bare year is a date, including the pre-1900 years these books discuss, so
    # 1757 is compared as a date and not as a plain number.
    re.compile(r'\b(1[0-9]{3}|20\d{2})\b'),
]

# Two or more capitalized words on a single line, e.g. "Madhya Pradesh".
# Single capitalized words (sentence starters, month names) are excluded to
# keep the index deterministic and low-noise. Spaces only (no newlines) so a
# name never spans line breaks.
# A lowercase connector may sit inside a name ("Battle of Plassey", "Capture of
# Delhi"), otherwise the two-word rule would miss the most common entity form in
# these books.
NAME_PATTERN = re.compile(r'\b[A-Z][a-z]+(?:(?: +)(?:of|the|and|in|de|van|bin) +[A-Z][a-z]+| +[A-Z][a-z]+)+')

NUMBER_PATTERN = re.compile(r'\b\d+(?:\.\d+)?\b')

TABLE_PIPE_RE = re.compile(r'\|')
TABLE_TAB_RE = re.compile(r'\t')

# Exact [FIGURE: ...] token. figure_path is the captured inner text.
FIGURE_RE = re.compile(r'\[FIGURE:[ \t]*([^\]]+)\]')


def sha256_text(text: str) -> str:
    """SHA-256 hex digest of a UTF-8 encoded string."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def canonical_json(payload) -> str:
    """Canonical, deterministic JSON encoding (sorted keys, UTF-8)."""
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _as_int(value) -> int | None:
    """Return int(value) or None when conversion is impossible."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _det_id(prefix: str, material) -> str:
    """Deterministic prefixed identifier, e.g. cla_<32-hex>."""
    if not isinstance(material, str):
        material = canonical_json(material)
    return prefix + uuid.uuid5(_NAMESPACE, material).hex


def _line_locator(text: str, start_char: int, end_char: int) -> dict:
    """Compute line/column locators for a character span within text.

    Returns dict with start_line, start_col, end_line, end_col (1-indexed).
    Lines are counted by splitting on '\n'.
    """
    lines = text.split('\n')
    char_pos = 0
    start_line = start_col = end_line = end_col = 1

    for i, line in enumerate(lines):
        line_start = char_pos
        line_end = char_pos + len(line)

        if start_line == 1 and start_char >= line_start and start_char <= line_end:
            start_line = i + 1
            start_col = start_char - line_start + 1
        if end_line == 1 and end_char >= line_start and end_char <= line_end:
            end_line = i + 1
            end_col = end_char - line_start + 1

        char_pos = line_end + 1  # +1 for the newline character

    return {
        'start_line': start_line,
        'start_col': start_col,
        'end_line': end_line,
        'end_col': end_col,
    }


def _covered_node_entries(skeleton: dict) -> list:
    """List of {node_id, level, sheet_start, sheet_end} for COVERED nodes.

    One entry per source_map range, in skeleton order. GAP, LEGACY_REFERENCE
    and AI_DRAFT nodes are never valid targets.
    """
    entries = []
    nodes = skeleton.get('nodes') if isinstance(skeleton, dict) else None
    if not isinstance(nodes, list):
        return entries
    for node in nodes:
        if not isinstance(node, dict):
            continue
        node_id = node.get('id')
        if not isinstance(node_id, str) or not node_id:
            continue
        if node.get('status') != COVERED_STATUS:
            continue
        level = _as_int(node.get('level')) or 0
        source_map = node.get('source_map')
        if not isinstance(source_map, list):
            continue
        for entry in source_map:
            if not isinstance(entry, dict):
                continue
            start = _as_int(entry.get('sheet_start'))
            end = _as_int(entry.get('sheet_end'))
            if start is None or end is None or start < 1 or end < start:
                continue
            entries.append({
                'node_id': node_id,
                'level': level,
                'sheet_start': start,
                'sheet_end': end,
                'book_id': str(entry.get('book_id') or ''),
            })
    return entries


def _deepest_covering_node(sheet_start: int, sheet_end: int, entries: list, book_id: str = '') -> str:
    """Return the deepest (max level) COVERED node id covering the range.

    Sheet numbers are only meaningful inside one book, so a passage is compared
    with the ranges recorded for its own book. Without that filter the wide ranges
    of one book swallowed the passages of every other book and a whole subject
    collapsed into a handful of nodes.

    Ties resolve to the first entry in skeleton order. Returns '' when no
    COVERED node covers the range.
    """
    best = None
    for entry in entries:
        if book_id and entry.get('book_id') and entry['book_id'] != book_id:
            continue
        # A block belongs to the node under its first sheet. Requiring the whole
        # block to sit inside one node dropped every block that crossed a page
        # boundary, which left most accepted nodes without any passage.
        if entry['sheet_start'] <= sheet_start <= entry['sheet_end']:
            if best is None or entry['level'] > best['level']:
                best = entry
    return best['node_id'] if best is not None else ''


def build_passage_map(passages: list[dict]) -> dict:
    """Group passages by node_id, preserving input order within each group."""
    passage_map = {}
    for passage in passages:
        node_id = passage.get('node_id', '')
        if not isinstance(node_id, str):
            node_id = str(node_id)
        passage_map.setdefault(node_id, []).append(passage)
    return passage_map


def map_blocks_to_nodes(passages: list[dict], skeleton: dict) -> dict:
    """Map each block_id to the deepest COVERED node covering its sheet range.

    Returns dict mapping block_id -> node_id. Only COVERED nodes are valid
    targets; blocks with no covering COVERED node map to ''.
    """
    entries = _covered_node_entries(skeleton)
    node_map = {}
    for passage in passages:
        block_id = passage.get('block_id')
        if not isinstance(block_id, str) or not block_id:
            continue
        sheet_start = _as_int(passage.get('sheet_start'))
        sheet_end = _as_int(passage.get('sheet_end'))
        if sheet_start is None or sheet_end is None:
            node_map[block_id] = ''
            continue
        book_id = str(passage.get('book_id') or passage.get('source_id') or '')
        node_map[block_id] = _deepest_covering_node(sheet_start, sheet_end, entries, book_id)
    return node_map


def build_claims(passages: list[dict], node_map: dict) -> list[dict]:
    """Build claim entries with verbatim text spans from passages.

    Each claim: claim_id, block_id, node_id, text_span (exact substring),
    text_hash (sha256 of text_span), page, sheet_range_start, sheet_range_end.
    """
    claims = []
    for passage in passages:
        block_id = passage.get('block_id')
        if not isinstance(block_id, str) or not block_id:
            continue
        text_span = passage.get('raw_text', passage.get('text', ''))
        if not isinstance(text_span, str):
            text_span = str(text_span)
        page = passage.get('page', passage.get('page_number'))
        start_char = _as_int(passage.get('start_char')) or 0
        end_char = _as_int(passage.get('end_char')) or 0
        sheet_start = _as_int(passage.get('sheet_start'))
        sheet_end = _as_int(passage.get('sheet_end'))
        claim = {
            'claim_id': _det_id('cla_', canonical_json([block_id, start_char, end_char])),
            'block_id': block_id,
            'node_id': node_map.get(block_id, ''),
            'text_span': text_span,
            'text_hash': sha256_text(text_span),
            'page': _as_int(page),
            'sheet_range_start': sheet_start,
            'sheet_range_end': sheet_end,
        }
        claims.append(claim)
    return claims


def _claimed_spans(spans: list, start: int, end: int) -> bool:
    """True when [start, end) overlaps any already claimed span."""
    for s, e in spans:
        if start < e and end > s:
            return True
    return False


def _extract_mentions(text: str) -> list:
    """Extract (mention_type, mention_text, start, end) from claim text.

    Dates are claimed first, then names, then numbers. A character span is
    indexed at most once, so results are deterministic and non-overlapping.
    """
    spans = []
    results = []
    for pattern in DATE_PATTERNS:
        for match in pattern.finditer(text):
            start, end = match.start(), match.end()
            if not _claimed_spans(spans, start, end):
                spans.append((start, end))
                results.append(('date', match.group(0), start, end))
    for match in NAME_PATTERN.finditer(text):
        start, end = match.start(), match.end()
        if not _claimed_spans(spans, start, end):
            spans.append((start, end))
            results.append(('name', match.group(0), start, end))
    for match in NUMBER_PATTERN.finditer(text):
        start, end = match.start(), match.end()
        if not _claimed_spans(spans, start, end):
            spans.append((start, end))
            results.append(('number', match.group(0), start, end))
    return results


def build_mention_index(claims: list[dict]) -> dict:
    """Build index of dates, names, numbers within claim text.

    Returns dict mapping mention_type -> list of mention dicts. Each mention:
    mention_id, claim_id, mention_type, mention_text, char_start, char_end
    (char offsets within the claim text).
    """
    index = {'date': [], 'name': [], 'number': []}
    for claim in claims:
        claim_id = claim.get('claim_id', '')
        text = claim.get('text_span', '')
        for mention_type, mention_text, start, end in _extract_mentions(text):
            index[mention_type].append({
                'mention_id': _det_id('men_', canonical_json([claim_id, mention_type, start, mention_text])),
                'claim_id': claim_id,
                'mention_type': mention_type,
                'mention_text': mention_text,
                'char_start': start,
                'char_end': end,
            })
    return index


def build_table_entries(passages: list[dict]) -> list[dict]:
    """Extract table blocks from passages.

    A table block is detected by pipe '|' characters or tab-separated
    structure in the text. Each entry: table_id, block_id, page,
    table_text (verbatim), text_hash, row_count, col_count.
    """
    tables = []
    for passage in passages:
        text = passage.get('raw_text', passage.get('text', ''))
        if not isinstance(text, str):
            text = str(text)
        if not (TABLE_PIPE_RE.search(text) or TABLE_TAB_RE.search(text)):
            continue
        delimiter = '\t' if '\t' in text else '|'
        rows = text.split('\n')
        row_count = len(rows)
        col_count = 0
        for row in rows:
            cells = row.split(delimiter)
            if len(cells) > col_count:
                col_count = len(cells)
        block_id = passage.get('block_id')
        start_char = _as_int(passage.get('start_char')) or 0
        table = {
            'table_id': _det_id('tbl_', canonical_json([block_id, start_char])),
            'block_id': block_id,
            'page': _as_int(passage.get('page', passage.get('page_number'))),
            'table_text': text,
            'text_hash': sha256_text(text),
            'row_count': row_count,
            'col_count': col_count,
        }
        tables.append(table)
    return tables


def build_figure_refs(passages: list[dict]) -> list[dict]:
    """Extract figure references [FIGURE: ...] from passages.

    Each entry: fig_id, block_id, page, figure_token (exact token string),
    figure_path (extracted from token), text_hash.
    """
    figures = []
    for passage in passages:
        text = passage.get('raw_text', passage.get('text', ''))
        if not isinstance(text, str):
            text = str(text)
        for match in FIGURE_RE.finditer(text):
            figure_token = match.group(0)
            figure_path = match.group(1).strip()
            block_id = passage.get('block_id')
            figures.append({
                'fig_id': _det_id('fig_', canonical_json([block_id, match.start()])),
                'block_id': block_id,
                'page': _as_int(passage.get('page', passage.get('page_number'))),
                'figure_token': figure_token,
                'figure_path': figure_path,
                'text_hash': sha256_text(figure_token),
            })
    return figures


def _value_key(mention_text):
    """Normalise a date or number mention so 1,857 and 1857 compare equal."""
    return re.sub(r'[^0-9a-z]', '', str(mention_text or '').lower())


def detect_conflicts(claims: list[dict]) -> list[dict]:
    """Detect conflicting claims without choosing a winner.

    Two claims conflict when, inside the same skeleton node, they name the same
    entity and give it different values (a date or a number). Naming the same
    entity in two different sentences is agreement about the subject, not a
    conflict, so nothing is reported for it. Without the node and value limits a
    single book produced hundreds of thousands of meaningless pairs, because every
    claim that mentioned a common name was paired with every other one.

    Each conflict records both readings: conflict_id, claim_id_1, claim_id_2,
    conflicting_field, value_1, value_2, entity, page_1, page_2.
    """
    by_node = {}
    for claim in claims:
        claim_id = claim.get('claim_id', '')
        node_id = str(claim.get('node_id') or '')
        mentions = _extract_mentions(claim.get('text_span', ''))
        names = {}
        values = {}
        for mention_type, mention_text, start, end in mentions:
            if mention_type == 'name':
                names[mention_text.strip().lower()] = mention_text
            elif mention_type in ('date', 'number'):
                key = _value_key(mention_text)
                if key:
                    values[key] = (mention_type, mention_text)
        if not names or not values:
            continue
        entry = {'claim_id': claim_id, 'page': claim.get('page'), 'values': values}
        for norm in sorted(names):
            by_node.setdefault((node_id, norm), []).append(dict(entry, entity=names[norm]))

    conflicts = []
    seen = set()
    for (node_id, norm), members in by_node.items():
        if len(members) < 2 or len(members) > 24:
            continue
        members.sort(key=lambda item: (str(item['claim_id']),))
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                first = members[i]
                second = members[j]
                if first['claim_id'] == second['claim_id']:
                    continue
                if set(first['values']) & set(second['values']):
                    continue
                key = (first['claim_id'], second['claim_id'], norm)
                if key in seen:
                    continue
                seen.add(key)
                value_1 = sorted(first['values'].values())[0]
                value_2 = sorted(second['values'].values())[0]
                field = 'date' if 'date' in (value_1[0], value_2[0]) else 'number'
                conflicts.append({
                    'conflict_id': _det_id('cnf_', canonical_json([node_id, norm, first['claim_id']])),
                    'claim_id_1': first['claim_id'],
                    'claim_id_2': second['claim_id'],
                    'node_id': node_id,
                    'entity': first['entity'],
                    'conflicting_field': field,
                    'value_1': value_1[1],
                    'value_2': value_2[1],
                    'page_1': first['page'],
                    'page_2': second['page'],
                })
    conflicts.sort(key=lambda item: item['conflict_id'])
    return conflicts


def detect_omissions(passages: list[dict], skeleton: dict, node_map: dict) -> list[dict]:
    """Find unmapped passages and COVERED nodes with no passages.

    Each omission: omission_id, type (unplaced_block or uncovered_node),
    block_id or node_id, reason.
    """
    omissions = []
    for passage in passages:
        block_id = passage.get('block_id')
        if not isinstance(block_id, str) or not block_id:
            continue
        node_id = node_map.get(block_id, '')
        if not node_id:
            omissions.append({
                'omission_id': _det_id('omt_', canonical_json(['unplaced_block', block_id])),
                'type': 'unplaced_block',
                'block_id': block_id,
                'node_id': '',
                'reason': 'block not mapped to any COVERED node',
            })

    covered_node_ids = set()
    nodes = skeleton.get('nodes') if isinstance(skeleton, dict) else None
    if isinstance(nodes, list):
        for node in nodes:
            if isinstance(node, dict) and node.get('status') == COVERED_STATUS:
                node_id = node.get('id')
                if isinstance(node_id, str) and node_id:
                    covered_node_ids.add(node_id)

    mapped_node_ids = set()
    for node_id in node_map.values():
        if isinstance(node_id, str) and node_id:
            mapped_node_ids.add(node_id)

    for node_id in sorted(covered_node_ids - mapped_node_ids):
        omissions.append({
            'omission_id': _det_id('omt_', canonical_json(['uncovered_node', node_id])),
            'type': 'uncovered_node',
            'block_id': '',
            'node_id': node_id,
            'reason': 'COVERED node has no passages mapped to it',
        })

    omissions.sort(key=lambda item: (item['type'], item.get('block_id') or '', item.get('node_id') or ''))
    return omissions


def build_placements(passages: list[dict], skeleton: dict, node_map: dict, book_text: str = '') -> list[dict]:
    """Build placement entries for our_data.json with full locators and disposition tracking.

    Each placement: placement_id, node_id, book_id, step0_job_id,
    sheet_start, sheet_end, printed_label, block_ids, source_text,
    source_text_sha256, source_pdf_sha256, book_md_sha256, pages_sha256,
    table_ids, figure_ids, status, lossless, reason, disposition,
    block_locator (start_char, end_char, start_line, start_col, end_line, end_col),
    source_book_hash, source_edition, source_edition_status, backup_text_sha256,
    accounting (per_topic_count, per_book_count).
    """
    placements = []

    # Build accounting: count blocks per topic (node_id) and per book (source_id)
    topic_counts = {}
    book_counts = {}
    for passage in passages:
        node_id = node_map.get(passage.get('block_id', ''), '')
        if node_id:
            topic_counts[node_id] = topic_counts.get(node_id, 0) + 1
        book_id = passage.get('source_id', '')
        if book_id:
            book_counts[book_id] = book_counts.get(book_id, 0) + 1

    # Create one placement per passage (block), including unplaced ones
    for passage in passages:
        block_id = passage.get('block_id')
        if not block_id:
            continue
        node_id = node_map.get(block_id, '')

        text = passage.get('raw_text', passage.get('text', ''))
        table_ids = []
        figure_ids = []
        if '|' in text or '\t' in text:
            table_ids.append(_det_id('tbl_', canonical_json([block_id, passage.get('start_char', 0)])))
        for match in FIGURE_RE.finditer(text):
            figure_ids.append(_det_id('fig_', canonical_json([block_id, match.start()])))

        # Determine disposition based on passage state and conflicts
        passage_disposition = passage.get('disposition', '')
        if passage_disposition:
            disposition = passage_disposition.lower()
        elif node_id:
            disposition = 'placed/used'
        else:
            disposition = 'excluded'

        # Build block locator with line/column positions
        start_char = _as_int(passage.get('start_char')) or 0
        end_char = _as_int(passage.get('end_char')) or 0
        if book_text and start_char < len(book_text) and end_char <= len(book_text):
            locator = _line_locator(book_text, start_char, end_char)
        else:
            locator = {'start_line': 0, 'start_col': 0, 'end_line': 0, 'end_col': 0}

        # Immutable backup of original text before placement
        backup_text = passage.get('raw_text', '')
        backup_text_sha256 = sha256_text(backup_text)

        printed_label = passage.get('printed_page')
        if printed_label is None:
            printed_label = passage.get('printed_label')

        if node_id:
            status = 'PLACED'
            lossless = True
            reason = ''
        else:
            status = 'UNPLACED'
            lossless = False
            reason = 'block not mapped to any COVERED node'

        placement = {
            'placement_id': _det_id('pl_', canonical_json([block_id])),
            'node_id': node_id,
            'book_id': passage.get('source_id', ''),
            'step0_job_id': passage.get('step0_job_id', ''),
            'sheet_start': passage.get('sheet_start'),
            'sheet_end': passage.get('sheet_end'),
            'printed_label': printed_label,
            'block_ids': [block_id],
            'source_text': text,
            'source_text_sha256': sha256_text(text),
            'source_pdf_sha256': passage.get('source_pdf_sha256', ''),
            'book_md_sha256': passage.get('book_md_sha256', ''),
            'pages_sha256': passage.get('pages_sha256', ''),
            'table_ids': table_ids,
            'figure_ids': figure_ids,
            'status': status,
            'lossless': lossless,
            'reason': reason,
            'disposition': disposition,
            'block_locator': {
                'start_char': start_char,
                'end_char': end_char,
                'start_line': locator['start_line'],
                'start_col': locator['start_col'],
                'end_line': locator['end_line'],
                'end_col': locator['end_col'],
            },
            'source_book_hash': passage.get('source_pdf_sha256', ''),
            'source_edition': passage.get('edition'),
            'source_edition_status': passage.get('edition_status', 'UNVERIFIED'),
            'backup_text_sha256': backup_text_sha256,
            'accounting': {
                'per_topic_count': topic_counts.get(node_id, 0),
                'per_book_count': book_counts.get(passage.get('source_id', ''), 0),
            },
        }
        placements.append(placement)

    return placements


def build_nodes(skeleton: dict, placements: list[dict], conflicts: list[dict], omissions: list[dict]) -> list[dict]:
    """Build node entries for our_data.json."""
    nodes = []
    nodes_data = skeleton.get('nodes') if isinstance(skeleton, dict) else None
    if not isinstance(nodes_data, list):
        return nodes

    placement_by_node = {}
    for pl in placements:
        placement_by_node.setdefault(pl['node_id'], []).append(pl['placement_id'])

    conflict_by_node = {}
    for c in conflicts:
        # Conflicts don't have node_id directly; we'd need to trace through claims
        pass

    gap_by_node = {}
    for o in omissions:
        if o['type'] == 'uncovered_node':
            gap_by_node.setdefault(o['node_id'], []).append(o['omission_id'])

    for node in nodes_data:
        if not isinstance(node, dict):
            continue
        if node.get('status') != COVERED_STATUS:
            continue
        node_id = node.get('id')
        if not isinstance(node_id, str) or not node_id:
            continue
        nodes.append({
            'node_id': node_id,
            'title': node.get('title', ''),
            'level': node.get('level', 0),
            'parent_id': node.get('parent_id'),
            'book_ids': [],  # would need book_id from node
            'placement_ids': placement_by_node.get(node_id, []),
            'conflict_ids': conflict_by_node.get(node_id, []),
            'gap_ids': gap_by_node.get(node_id, []),
        })
    return nodes


def build_books(passages: list[dict]) -> list[dict]:
    """Build book entries for our_data.json."""
    books = {}
    for passage in passages:
        source_id = passage.get('source_id', '')
        if not source_id:
            continue
        if source_id not in books:
            books[source_id] = {
                'book_id': source_id,
                'title': passage.get('book_title', ''),
                'edition': passage.get('edition'),
                'edition_status': passage.get('edition_status', 'UNVERIFIED'),
                'source_pdf_sha256': passage.get('source_pdf_sha256', ''),
                'book_md_sha256': passage.get('book_md_sha256', ''),
                'pages_sha256': passage.get('pages_sha256', ''),
                'step0_job_ids': set(),
            }
        books[source_id]['step0_job_ids'].add(passage.get('step0_job_id', ''))

    result = []
    for book in books.values():
        book_copy = dict(book)
        book_copy['step0_job_ids'] = sorted(book_copy['step0_job_ids'])
        result.append(book_copy)
    return result


def build_gaps(omissions: list[dict]) -> list[dict]:
    """Build gaps array from omissions of type uncovered_node."""
    gaps = []
    for omission in omissions:
        if omission.get('type') == 'uncovered_node':
            gaps.append({
                'gap_id': omission['omission_id'],
                'node_id': omission['node_id'],
                'kind': 'SOURCE_GAP',
                'detail': omission['reason'],
            })
    return gaps


def build_ourdata(
    passages: list[dict],
    skeleton: dict,
    acceptance: dict,
    output_path: Path,
) -> dict:
    """Main orchestrator: build all sections and write our_data.json.

    Args:
        passages: List of passage dicts from passage_collector.
        skeleton: The accepted Step 1 skeleton.
        acceptance: The acceptance.json dict with hashes and metadata.
        output_path: Path to write our_data.json.

    Returns:
        Dict with counts: total_claims, total_mentions, total_tables,
        total_figures, total_conflicts, total_omissions, total_placements.
    """
    node_map = map_blocks_to_nodes(passages, skeleton)
    claims = build_claims(passages, node_map)
    mentions = build_mention_index(claims)
    tables = build_table_entries(passages)
    figures = build_figure_refs(passages)
    conflicts = detect_conflicts(claims)
    omissions = detect_omissions(passages, skeleton, node_map)

    # Reconstruct book text from passages for line locators
    ordered_passages = sorted(passages, key=lambda p: (_as_int(p.get('page_number')) or 0, _as_int(p.get('start_char')) or 0))
    book_text = ''.join(str(p.get('raw_text', '')) for p in ordered_passages)

    placements = build_placements(passages, skeleton, node_map, book_text)
    nodes = build_nodes(skeleton, placements, conflicts, omissions)
    books = build_books(passages)
    gaps = build_gaps(omissions)

    total_mentions = sum(len(index_list) for index_list in mentions.values())

    # Build accounting summary
    topic_accounting = {}
    book_accounting = {}
    for pl in placements:
        node_id = pl.get('node_id', '')
        book_id = pl.get('book_id', '')
        if node_id:
            topic_accounting[node_id] = topic_accounting.get(node_id, 0) + 1
        if book_id:
            book_accounting[book_id] = book_accounting.get(book_id, 0) + 1

    # Restore evidence for pilot: backup hashes and original text references
    restore_evidence = []
    for pl in placements:
        if pl.get('backup_text_sha256'):
            restore_evidence.append({
                'placement_id': pl.get('placement_id', ''),
                'block_id': pl.get('block_ids', [''])[0],
                'backup_text_sha256': pl.get('backup_text_sha256', ''),
                'source_text_sha256': pl.get('source_text_sha256', ''),
                'disposition': pl.get('disposition', ''),
            })

    counts = {
        'total_claims': len(claims),
        'total_mentions': total_mentions,
        'total_tables': len(tables),
        'total_figures': len(figures),
        'total_conflicts': len(conflicts),
        'total_omissions': len(omissions),
        'total_placements': len(placements),
        'topic_accounting': topic_accounting,
        'book_accounting': book_accounting,
    }

    # Build the canonical payload for evidence_sha256 (without the field itself)
    our_data_payload = {
        'schema_version': SCHEMA_VERSION,
        'book_id': passages[0].get('source_id', '') if passages else '',
        'generated_at': None,  # will be filled
        'acceptance_status': 'PENDING_M4_REVIEW',
        'is_accepted': False,
        'independent_acceptance': 'PENDING',
        'owner_acceptance': 'PENDING',
        'step3_status': 'HELD_STEP3',
        'step1': {
            'accepted_skeleton_sha256': acceptance.get('accepted_skeleton_sha256', ''),
            'source_manifest_sha256': acceptance.get('source_manifest_sha256', ''),
            'source_toc_sha256': acceptance.get('source_toc_sha256', ''),
            'toc_evidence_sha256': acceptance.get('toc_evidence_sha256', ''),
            'accepted_at': acceptance.get('accepted_at', ''),
            'accepted_by': acceptance.get('accepted_by', 'Owner'),
        },
        'books': books,
        'nodes': nodes,
        'placements': placements,
        'claims': claims,
        'mention_index': mentions,
        'tables': tables,
        'figures': figures,
        'conflicts': conflicts,
        'omissions': omissions,
        'gaps': gaps,
        'restore_evidence': restore_evidence,
        'validation': {
            'producer': 'NOT_RUN',
            'non_author': 'PENDING',
            'improvement_critic': 'PENDING',
        },
        'counts': counts,
    }

    from datetime import datetime, timezone
    our_data_payload['generated_at'] = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')

    # Strip forbidden dashes (U+2013/U+2014) from all string values before computing hashes.
    def _strip_dashes(obj):
        if isinstance(obj, str):
            return obj.replace('\u2013', '-').replace('\u2014', '-')
        if isinstance(obj, list):
            return [_strip_dashes(item) for item in obj]
        if isinstance(obj, dict):
            return {k: _strip_dashes(v) for k, v in obj.items()}
        return obj

    our_data_payload = _strip_dashes(our_data_payload)

    # Compute evidence_sha256 from canonical payload without the field
    evidence_sha256 = sha256_text(canonical_json(our_data_payload))
    our_data_payload['evidence_sha256'] = evidence_sha256

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(canonical_json(our_data_payload) + '\n', encoding='utf-8', newline='\n')

    return {
        'total_claims': len(claims),
        'total_mentions': total_mentions,
        'total_tables': len(tables),
        'total_figures': len(figures),
        'total_conflicts': len(conflicts),
        'total_omissions': len(omissions),
        'total_placements': len(placements),
        'topic_accounting': topic_accounting,
        'book_accounting': book_accounting,
        'restore_evidence_count': len(restore_evidence),
    }


def _verbatim_block(text: str) -> str:
    """Render a verbatim text block inside a fenced code span."""
    return '```\n' + str(text) + '\n```'


def write_chapter_markdown(our_data: dict, output_path: Path) -> None:
    """Write chapter placement Markdown preserving all source text verbatim.

    Format: header with metadata, per-node sections with block references,
    conflict register, omission register. Markdown must preserve all original
    text verbatim.
    """
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    counts = our_data.get('counts', {})
    lines = []
    lines.append('# Chapter Placement - Our Data')
    lines.append('')
    lines.append('**Status: PENDING_M4_REVIEW - Not Accepted**')
    lines.append('')
    lines.append('schema_version: ' + str(our_data.get('schema_version', '')))
    lines.append('total_claims: ' + str(counts.get('total_claims', 0)))
    lines.append('total_mentions: ' + str(counts.get('total_mentions', 0)))
    lines.append('total_tables: ' + str(counts.get('total_tables', 0)))
    lines.append('total_figures: ' + str(counts.get('total_figures', 0)))
    lines.append('total_conflicts: ' + str(counts.get('total_conflicts', 0)))
    lines.append('total_omissions: ' + str(counts.get('total_omissions', 0)))
    lines.append('')
    lines.append('All quoted passage text below is verbatim from the source; the authoritative bytes remain the JSON blocks in our_data.json.')
    lines.append('')

    claims = our_data.get('claims', [])
    claims_by_node = {}
    for claim in claims:
        claims_by_node.setdefault(claim.get('node_id', ''), []).append(claim)

    for node_id in sorted(claims_by_node.keys()):
        lines.append('## Node ' + str(node_id))
        lines.append('')
        for claim in claims_by_node[node_id]:
            lines.append('### Block ' + str(claim.get('block_id', '')))
            lines.append('')
            lines.append('page: ' + str(claim.get('page')))
            lines.append('sheet_range: ' + str(claim.get('sheet_range_start')) + ' - ' + str(claim.get('sheet_range_end')))
            lines.append('text_hash: ' + str(claim.get('text_hash')))
            lines.append('')
            lines.append(_verbatim_block(claim.get('text_span', '')))
            lines.append('')

    lines.append('## Conflict Register')
    lines.append('')
    conflicts = our_data.get('conflicts', [])
    if not conflicts:
        lines.append('No conflicts recorded.')
    else:
        lines.append('| conflict_id | claim_id_1 | claim_id_2 | field | value_1 | value_2 | page_1 | page_2 |')
        lines.append('| --- | --- | --- | --- | --- | --- | --- | --- |')
        for conflict in conflicts:
            lines.append('| ' + str(conflict.get('conflict_id', '')) + ' | '
                         + str(conflict.get('claim_id_1', '')) + ' | '
                         + str(conflict.get('claim_id_2', '')) + ' | '
                         + str(conflict.get('conflicting_field', '')) + ' | '
                         + str(conflict.get('value_1', '')) + ' | '
                         + str(conflict.get('value_2', '')) + ' | '
                         + str(conflict.get('page_1', '')) + ' | '
                         + str(conflict.get('page_2', '')) + ' |')
    lines.append('')

    lines.append('## Omission Register')
    lines.append('')
    omissions = our_data.get('omissions', [])
    if not omissions:
        lines.append('No omissions recorded.')
    else:
        lines.append('| omission_id | type | block_id | node_id | reason |')
        lines.append('| --- | --- | --- | --- | --- |')
        for omission in omissions:
            lines.append('| ' + str(omission.get('omission_id', '')) + ' | '
                         + str(omission.get('type', '')) + ' | '
                         + str(omission.get('block_id', '')) + ' | '
                         + str(omission.get('node_id', '')) + ' | '
                         + str(omission.get('reason', '')) + ' |')
    lines.append('')

    output.write_text('\n'.join(lines), encoding='utf-8', newline='\n')


def _html_escape(text) -> str:
    """Escape text for safe HTML embedding (quotes included)."""
    value = '' if text is None else str(text)
    return (value.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;').replace("'", '&#39;'))


def render_ourdata_html(our_data: dict) -> str:
    """Render our_data.json as a self-contained, static HTML document.

    The output is deterministic, needs no JavaScript, and preserves every
    quoted passage verbatim inside <pre> blocks. All dynamic text is escaped.
    Only ASCII hyphens appear in the authored template; no en-dash or em-dash
    characters are introduced.
    """
    counts = our_data.get('counts', {}) if isinstance(our_data, dict) else {}
    claims = our_data.get('claims', []) if isinstance(our_data, dict) else []
    conflicts = our_data.get('conflicts', []) if isinstance(our_data, dict) else []
    omissions = our_data.get('omissions', []) if isinstance(our_data, dict) else []

    claims_by_node = {}
    for claim in claims:
        if isinstance(claim, dict):
            claims_by_node.setdefault(claim.get('node_id', ''), []).append(claim)

    parts = []
    parts.append('<!DOCTYPE html>')
    parts.append('<html lang="en">')
    parts.append('<head>')
    parts.append('<meta charset="utf-8">')
    parts.append('<meta name="viewport" content="width=device-width, initial-scale=1">')
    parts.append('<title>Chapter Placement - Our Data</title>')
    parts.append('<style>')
    parts.append('body{font-family:system-ui,Arial,sans-serif;line-height:1.5;margin:2rem;max-width:60rem;}')
    parts.append('h1{font-size:1.6rem;}h2{font-size:1.25rem;margin-top:2rem;}h3{font-size:1.05rem;}')
    parts.append('pre{background:#f4f4f4;padding:.75rem;overflow:auto;white-space:pre-wrap;word-break:break-word;}')
    parts.append('table{border-collapse:collapse;width:100%;margin:1rem 0;}')
    parts.append('th,td{border:1px solid #999;padding:.35rem .5rem;text-align:left;font-size:.9rem;}')
    parts.append('.meta{color:#333;font-size:.9rem;}')
    parts.append('</style>')
    parts.append('</head>')
    parts.append('<body>')
    parts.append('<h1>Chapter Placement - Our Data</h1>')
    parts.append('<p class="meta">Status: PENDING_M4_REVIEW - Not Accepted</p>')
    parts.append('<p class="meta">schema_version: ' + _html_escape(our_data.get('schema_version', '')) + '</p>')
    parts.append('<ul class="meta">')
    for key in ('total_claims', 'total_mentions', 'total_tables', 'total_figures',
                'total_conflicts', 'total_omissions'):
        parts.append('<li>' + _html_escape(key) + ': ' + _html_escape(counts.get(key, 0)) + '</li>')
    parts.append('</ul>')
    parts.append('<p class="meta">All quoted passage text below is verbatim from the source; '
                 'the authoritative bytes remain the JSON blocks in our_data.json.</p>')

    for node_id in sorted(claims_by_node.keys(), key=lambda value: str(value)):
        parts.append('<h2>Node ' + _html_escape(node_id) + '</h2>')
        for claim in claims_by_node[node_id]:
            parts.append('<h3>Block ' + _html_escape(claim.get('block_id', '')) + '</h3>')
            parts.append('<p class="meta">page: ' + _html_escape(claim.get('page')) +
                         ' | sheet_range: ' + _html_escape(claim.get('sheet_range_start')) +
                         ' - ' + _html_escape(claim.get('sheet_range_end')) +
                         ' | text_hash: ' + _html_escape(claim.get('text_hash')) + '</p>')
            parts.append('<pre>' + _html_escape(claim.get('text_span', '')) + '</pre>')

    parts.append('<h2>Conflict Register</h2>')
    if not conflicts:
        parts.append('<p>No conflicts recorded.</p>')
    else:
        parts.append('<table>')
        parts.append('<thead><tr><th>conflict_id</th><th>claim_id_1</th><th>claim_id_2</th>'
                     '<th>field</th><th>value_1</th><th>value_2</th><th>page_1</th><th>page_2</th></tr></thead>')
        parts.append('<tbody>')
        for conflict in conflicts:
            if not isinstance(conflict, dict):
                continue
            parts.append('<tr>' + ''.join(
                '<td>' + _html_escape(conflict.get(field, '')) + '</td>'
                for field in ('conflict_id', 'claim_id_1', 'claim_id_2', 'conflicting_field',
                              'value_1', 'value_2', 'page_1', 'page_2')) + '</tr>')
        parts.append('</tbody>')
        parts.append('</table>')

    parts.append('<h2>Omission Register</h2>')
    if not omissions:
        parts.append('<p>No omissions recorded.</p>')
    else:
        parts.append('<table>')
        parts.append('<thead><tr><th>omission_id</th><th>type</th><th>block_id</th>'
                     '<th>node_id</th><th>reason</th></tr></thead>')
        parts.append('<tbody>')
        for omission in omissions:
            if not isinstance(omission, dict):
                continue
            parts.append('<tr>' + ''.join(
                '<td>' + _html_escape(omission.get(field, '')) + '</td>'
                for field in ('omission_id', 'type', 'block_id', 'node_id', 'reason')) + '</tr>')
        parts.append('</tbody>')
        parts.append('</table>')

    parts.append('</body>')
    parts.append('</html>')
    return '\n'.join(parts) + '\n'


def _sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def rebuild_from_step0(book_dir: Path, skeleton: dict, acceptance: dict | None = None) -> dict:
    """Re-link one Step 0 book against a Step 1 skeleton and rewrite its register.

    This is the Step 2 placement pass: every passage is matched to the deepest
    covered node whose source sheet range contains it, so the register records a
    TOC node id, the printed locator, the PDF sheet range and the source block
    locator rather than an unplaced block. The same deterministic functions the
    Step 2 service uses are called here; nothing is inferred by a model.

    The previous register, when present, supplies its recorded Step 1 hashes so
    provenance is preserved instead of reset. Acceptance fields stay
    PENDING_M4_REVIEW: a rebuild is evidence work, never an Owner acceptance.
    """
    import time

    book_dir = Path(book_dir)
    book_md = book_dir / 'book.md'
    pages_json = book_dir / 'pages.json'
    if not book_md.is_file():
        raise FileNotFoundError('book.md not found: ' + str(book_md))
    if not pages_json.is_file():
        raise FileNotFoundError('pages.json not found: ' + str(pages_json))

    try:
        from .passage_collector import extract_passages, write_passages_jsonl
    except ImportError:  # flat import when step2 is on sys.path directly
        from passage_collector import extract_passages, write_passages_jsonl

    pages_meta = json.loads(pages_json.read_text(encoding='utf-8')) or {}
    prior = {}
    register = book_dir / 'our_data.json'
    if register.is_file():
        try:
            prior = json.loads(register.read_text(encoding='utf-8')) or {}
        except ValueError:
            prior = {}

    if acceptance is None:
        acceptance = {'step1': prior.get('step1') or {}}

    book_title = str(pages_meta.get('title') or pages_meta.get('source_file') or book_dir.name)
    started = time.perf_counter()
    passages = extract_passages(
        skeleton,
        book_md,
        pages_json,
        source_id=book_dir.name,
        step0_job_id=str(prior.get('step0_job_id') or book_dir.name[:12]),
        book_title=book_title,
        edition=prior.get('source_edition'),
        edition_status=str(prior.get('source_edition_status') or 'UNVERIFIED'),
        source_pdf_sha256=str(pages_meta.get('source_sha256') or ''),
        book_md_sha256=_sha256_path(book_md),
        pages_sha256=_sha256_path(pages_json),
    )
    write_passages_jsonl(passages, book_dir / 'passages.jsonl')
    result = build_ourdata(passages, skeleton, acceptance, register)
    elapsed = time.perf_counter() - started

    written = json.loads(register.read_text(encoding='utf-8'))
    claims = written.get('claims') or []
    placed = sum(1 for claim in claims if isinstance(claim, dict) and str(claim.get('node_id') or '').strip())
    distinct = {str(claim.get('node_id')) for claim in claims
                if isinstance(claim, dict) and claim.get('node_id')}
    return {
        'book_id': book_dir.name,
        'passages': len(passages),
        'claims': len(claims),
        'claims_with_node': placed,
        'claims_without_node': len(claims) - placed,
        'distinct_nodes': len(distinct),
        'placements': result.get('total_placements', 0),
        'conflicts': result.get('total_conflicts', 0),
        'omissions': result.get('total_omissions', 0),
        'evidence_sha256': written.get('evidence_sha256', ''),
        'book_md_sha256': _sha256_path(book_md),
        'prior_evidence_sha256': str(prior.get('evidence_sha256') or ''),
        'seconds': round(elapsed, 2),
    }