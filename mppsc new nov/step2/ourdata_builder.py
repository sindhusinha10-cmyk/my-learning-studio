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

SCHEMA_VERSION = 'step2.ourdata_builder.v1'

# Fixed namespace so every generated identifier is deterministic. uuid5 is
# content-derived (SHA-1 based), not random, so identical inputs always
# yield identical ids. No secrets or credentials are stored here.
_NAMESPACE = uuid.UUID('00000000-0000-0000-0000-000000000000')

COVERED_STATUS = 'COVERED'

MENTION_TYPES = ('date', 'name', 'number')

MONTHS = ('January', 'February', 'March', 'April', 'May', 'June', 'July',
          'August', 'September', 'October', 'November', 'December')

# Date patterns are tried in document order. A span already claimed by an
# earlier pattern (or by a name/number match) is never indexed twice.
DATE_PATTERNS = [
    re.compile(r'\b(\d{1,2})[-/](\d{1,2})[-/](\d{2,4})\b'),
    re.compile(r'\b(\d{1,2})\s+(' + '|'.join(MONTHS) + r')\s+(\d{4})\b'),
    re.compile(r'\b(' + '|'.join(MONTHS) + r')\s+(\d{4})\b'),
    re.compile(r'\b(19\d{2}|20\d{2})\b'),
]

# Two or more capitalized words on a single line, e.g. "Madhya Pradesh".
# Single capitalized words (sentence starters, month names) are excluded to
# keep the index deterministic and low-noise. Spaces only (no newlines) so a
# name never spans line breaks.
NAME_PATTERN = re.compile(r'\b[A-Z][a-z]+(?: +[A-Z][a-z]+)+')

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


def _as_int(value) -> int:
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
            })
    return entries


def _deepest_covering_node(sheet_start: int, sheet_end: int, entries: list) -> str:
    """Return the deepest (max level) COVERED node id covering the range.

    Ties resolve to the first entry in skeleton order. Returns '' when no
    COVERED node covers the range.
    """
    best = None
    for entry in entries:
        if entry['sheet_start'] <= sheet_start and sheet_end <= entry['sheet_end']:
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
        node_map[block_id] = _deepest_covering_node(sheet_start, sheet_end, entries)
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
        text_span = passage.get('text', '')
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
        text = passage.get('text', '')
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
        text = passage.get('text', '')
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


def detect_conflicts(claims: list[dict]) -> list[dict]:
    """Detect conflicting claims without choosing a winner.

    Two claims conflict when they mention the same entity (same normalized
    mention text) but have different text_hash values. Each conflict records
    both readings: conflict_id, claim_id_1, claim_id_2, conflicting_field,
    value_1, value_2, page_1, page_2.
    """
    groups = {}
    for claim in claims:
        claim_id = claim.get('claim_id', '')
        text_hash = claim.get('text_hash')
        page = claim.get('page')
        for mention_type, mention_text, start, end in _extract_mentions(claim.get('text_span', '')):
            norm = mention_text.strip().lower()
            key = (mention_type, norm)
            groups.setdefault(key, []).append({
                'claim_id': claim_id,
                'mention_text': mention_text,
                'text_hash': text_hash,
                'page': page,
                'char_start': start,
            })

    conflicts = []
    for key, members in groups.items():
        members.sort(key=lambda item: (str(item['claim_id']), item['char_start']))
        mention_type = key[0]
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                first = members[i]
                second = members[j]
                if first['text_hash'] == second['text_hash']:
                    continue
                conflicts.append({
                    'conflict_id': _det_id('cnf_', canonical_json([key, first['claim_id'], second['claim_id']])),
                    'claim_id_1': first['claim_id'],
                    'claim_id_2': second['claim_id'],
                    'conflicting_field': mention_type,
                    'value_1': first['mention_text'],
                    'value_2': second['mention_text'],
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


def build_ourdata(passages: list[dict], skeleton: dict, output_path: Path) -> dict:
    """Main orchestrator: build all sections and write our_data.json.

    Returns dict with counts: total_claims, total_mentions, total_tables,
    total_figures, total_conflicts, total_omissions.
    """
    passage_map = build_passage_map(passages)
    node_map = map_blocks_to_nodes(passages, skeleton)
    claims = build_claims(passages, node_map)
    mentions = build_mention_index(claims)
    tables = build_table_entries(passages)
    figures = build_figure_refs(passages)
    conflicts = detect_conflicts(claims)
    omissions = detect_omissions(passages, skeleton, node_map)

    total_mentions = sum(len(index_list) for index_list in mentions.values())

    our_data = {
        'schema_version': SCHEMA_VERSION,
        'passage_map': {
            node_id: [passage.get('block_id') for passage in passage_list]
            for node_id, passage_list in passage_map.items()
        },
        'node_map': node_map,
        'claims': claims,
        'mentions': mentions,
        'tables': tables,
        'figures': figures,
        'conflicts': conflicts,
        'omissions': omissions,
        'counts': {
            'total_claims': len(claims),
            'total_mentions': total_mentions,
            'total_tables': len(tables),
            'total_figures': len(figures),
            'total_conflicts': len(conflicts),
            'total_omissions': len(omissions),
        },
    }

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(canonical_json(our_data) + '\n', encoding='utf-8', newline='\n')

    return {
        'total_claims': len(claims),
        'total_mentions': total_mentions,
        'total_tables': len(tables),
        'total_figures': len(figures),
        'total_conflicts': len(conflicts),
        'total_omissions': len(omissions),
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
