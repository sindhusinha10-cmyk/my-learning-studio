"""Subject-level Step 2 merge.

One Modern History book produces one our_data.json. The chapter plan, however,
is consolidated across books, so Step 3 needs one register per consolidated
node rather than 26 partial registers. This module unions the per-book records
without losing per-record provenance: every claim, placement, conflict and
omission keeps its own book_id, source id, page or sheet locator and hash.

Nothing is invented and nothing is dropped silently. A book whose our_data.json
is missing is named in the result, its nodes stay as the per-book status showed
them, and the merged payload records every input revision so Step 5 can bind to
it. Standard library only; no key is read, printed or stored.
"""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = 'step2.subject.v1'
ID_FIELDS = (
    ('placements', 'placement_id'),
    ('claims', 'claim_id'),
    ('tables', 'table_id'),
    ('figures', 'figure_id'),
    ('conflicts', 'conflict_id'),
    ('omissions', 'omission_id'),
    ('gaps', 'gap_id'),
)


class SubjectMergeError(Exception):
    """The merge cannot proceed without inventing or hiding evidence."""


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def canonical_json(payload):
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def sha256_text(text):
    return hashlib.sha256(str(text).encode('utf-8')).hexdigest()


def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def _dedupe_key(item, id_field):
    if isinstance(item, dict):
        value = item.get(id_field) or item.get('id')
        if value:
            return str(value)
    return canonical_json(item)


def _merge_list(rows, id_field):
    """Union rows, keeping the first occurrence of each stable id."""
    merged = []
    seen = set()
    for book_id, items in rows:
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict):
                continue
            entry = dict(item)
            if book_id and not entry.get('book_id'):
                entry['book_id'] = book_id
            key = _dedupe_key(entry, id_field)
            if key in seen:
                continue
            seen.add(key)
            merged.append(entry)
    return merged


def _merge_nodes(rows):
    """Union nodes by id; a node covered by any book is covered."""
    nodes = {}
    order = []
    for _book_id, items in rows:
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict) or not item.get('id'):
                continue
            node_id = str(item['id'])
            if node_id not in nodes:
                nodes[node_id] = dict(item)
                order.append(node_id)
                continue
            current = nodes[node_id]
            if item.get('status') == 'COVERED' and current.get('status') != 'COVERED':
                current['status'] = 'COVERED'
            books = set(current.get('books') or [])
            for value in item.get('books') or []:
                books.add(str(value))
            if books:
                current['books'] = sorted(books)
            for counter in ('placement_count', 'claim_count', 'conflict_count', 'omission_count'):
                if isinstance(item.get(counter), int) and isinstance(current.get(counter), int):
                    current[counter] = max(current[counter], item[counter])
    return [nodes[node_id] for node_id in order]


def _skeleton_nodes(skeleton_nodes, placements, claims, merged_nodes=None):
    """Join the accepted skeleton to the merged placements.

    The per-book register carries no node list of its own, so a merge that only
    unions the registers reports zero chapters and Step 3 has nothing to write.
    Each consolidated node is carried here with its coverage taken from the
    placements and claims that were actually recorded for it.
    """
    existing = {str(node.get('id') or ''): node for node in (merged_nodes or []) if isinstance(node, dict)}
    covered = {str(item.get('node_id')) for item in placements if item.get('node_id')}
    covered |= {str(item.get('node_id')) for item in claims if item.get('node_id')}
    books_by_node = {}
    for item in placements:
        node_id = str(item.get('node_id') or '')
        if node_id:
            books_by_node.setdefault(node_id, set()).add(str(item.get('book_id') or ''))
    rows = []
    for item in skeleton_nodes or []:
        if not isinstance(item, dict):
            continue
        node_id = str(item.get('id') or item.get('node_id') or '')
        if not node_id:
            continue
        row = dict(item)
        row['id'] = node_id
        row['status'] = 'COVERED' if node_id in covered else 'GAP'
        books = sorted(book for book in books_by_node.get(node_id, set()) if book)
        if books:
            row['books'] = books
        prior = existing.get(node_id) or {}
        for counter in ('placement_count', 'claim_count', 'conflict_count', 'omission_count'):
            if isinstance(prior.get(counter), int):
                row[counter] = prior[counter]
        rows.append(row)
    return rows


def _merge_mentions(rows):
    merged = {}
    for _book_id, item in rows:
        if not isinstance(item, dict):
            continue
        for kind in ('date', 'name', 'number'):
            bucket = merged.setdefault(kind, [])
            seen = {canonical_json(entry) for entry in bucket}
            for entry in item.get(kind) or []:
                marker = canonical_json(entry)
                if marker in seen:
                    continue
                seen.add(marker)
                bucket.append(entry)
    return merged


def _merge_books(rows):
    merged = []
    seen = set()
    for _book_id, items in rows:
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict):
                continue
            book_id = str(item.get('book_id') or '')
            if book_id and book_id in seen:
                continue
            if book_id:
                seen.add(book_id)
            merged.append(dict(item))
    return merged


def merge_books(book_ids, books_dir, acceptance=None, nodes=None, subject=None):
    """Merge the our_data.json registers of book_ids into one subject register.

    Returns the merged payload. Raises SubjectMergeError when no book has a
    register, because an empty merge is not evidence of complete coverage.

    subject names the subject the merged register belongs to. It defaults to
    modern-history for the original single-subject caller; a caller that passes
    a slug gets that slug stamped on the register instead of a misattribution.
    """
    books_dir = Path(books_dir)
    if not isinstance(book_ids, (list, tuple)) or not book_ids:
        raise SubjectMergeError('book_ids must be a non-empty list')
    sources = []
    missing = []
    loaded = []
    for book_id in book_ids:
        data = read_json(books_dir / str(book_id) / 'our_data.json')
        if not isinstance(data, dict):
            missing.append(str(book_id))
            continue
        loaded.append((str(book_id), data))
        sources.append(dict(book_id=str(book_id), evidence_sha256=str(data.get('evidence_sha256') or ''),
                            claims=len(data.get('claims') or []),
                            placements=len(data.get('placements') or []),
                            status=str(data.get('acceptance_status') or '')))
    if not loaded:
        raise SubjectMergeError('No book has an our_data.json register; run Step 2 build first.')

    def rows_for(field):
        return [(book_id, data.get(field)) for book_id, data in loaded]

    payload = {
        'schema_version': SCHEMA_VERSION,
        'generated_at': utc_now(),
        'subject': str(subject) if subject else 'modern-history',
        'book_ids': [book_id for book_id, _data in loaded],
        'missing_book_ids': missing,
        'merged_from': sources,
        'acceptance_status': 'PENDING_M4_REVIEW',
        'is_accepted': False,
        'independent_acceptance': 'PENDING',
        'owner_acceptance': 'PENDING',
        'step3_status': 'HELD_STEP3',
        'step1': dict((acceptance or {}).get('step1') or {}),
        'books': _merge_books(rows_for('books')),
        'nodes': _merge_nodes(rows_for('nodes')),
        'placements': _merge_list(rows_for('placements'), 'placement_id'),
        'claims': _merge_list(rows_for('claims'), 'claim_id'),
        'tables': _merge_list(rows_for('tables'), 'table_id'),
        'figures': _merge_list(rows_for('figures'), 'figure_id'),
        'conflicts': _merge_list(rows_for('conflicts'), 'conflict_id'),
        'omissions': _merge_list(rows_for('omissions'), 'omission_id'),
        'gaps': _merge_list(rows_for('gaps'), 'gap_id'),
        'mention_index': _merge_mentions(rows_for('mention_index')),
        'validation': {'producer': 'NOT_RUN', 'non_author': 'PENDING', 'improvement_critic': 'PENDING'},
    }
    if not payload['step1']:
        # Fall back to the Step 1 hashes recorded by the individual books.
        for _book_id, data in loaded:
            if isinstance(data.get('step1'), dict) and data['step1']:
                payload['step1'] = dict(data['step1'])
                break
    if nodes:
        payload['nodes'] = _skeleton_nodes(nodes, payload['placements'], payload['claims'],
                                           _merge_nodes(rows_for('nodes')))
    payload['counts'] = {
        'total_books': len(payload['book_ids']),
        'total_books_missing': len(missing),
        'total_claims': len(payload['claims']),
        'total_mentions': sum(len(items) for items in payload['mention_index'].values()),
        'total_tables': len(payload['tables']),
        'total_figures': len(payload['figures']),
        'total_conflicts': len(payload['conflicts']),
        'total_omissions': len(payload['omissions']),
        'total_placements': len(payload['placements']),
        'total_nodes': len(payload['nodes']),
        'nodes_covered': len([node for node in payload['nodes'] if node.get('status') == 'COVERED']),
    }
    payload['evidence_sha256'] = sha256_text(canonical_json(payload))
    return payload


def write_subject(payload, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(canonical_json(payload) + '\n', encoding='utf-8')
    temp.replace(path)
    return path
