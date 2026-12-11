"""Step 1 skeleton builder.

Builds the skeleton.json artifact from an extracted TOC plus an optional topic
spine. Every extracted chapter row becomes a node; declared topic nodes from the
spine become level-1 parents that claim matching chapters as children. Chapters
that no topic claims stay at level 1 as unassigned rows. A truncated or prose
heading never becomes a node: it is filtered out before the skeleton is built,
so it can never be mistaken for coverage evidence.

This module is a pure function of its inputs: given the same toc, legacy nodes,
generated_at stamp and spine it always writes the same skeleton. It never
invents a book, a sheet range, a title or a level.

    skeleton = build_skeleton(toc, legacy=legacy_nodes,
                              generated_at=stamp, spine=spine)
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

try:
    from . import legibility
except ImportError:  # flat import when only step1 is on sys.path
    import legibility

SCHEMA_VERSION = 'step1.skeleton.v1'
LEVEL_1 = 1
LEVEL_2 = 2
LEVEL_3 = 3


def _node_id(title, used):
    """Deterministic id for one node from its title."""
    slug = re.sub(r'[^a-z0-9]+', '-', str(title or '').casefold()).strip('-')[:48]
    base = 'node-' + (slug or 'unnamed')
    identifier = base
    suffix = 2
    while identifier in used:
        identifier = base + '-' + str(suffix)
        suffix += 1
    used.add(identifier)
    return identifier


def _source_map_items(row):
    """Normalise a row's locator evidence into source_map item dicts."""
    items = []
    for item in (row.get('source_map') or []):
        if isinstance(item, dict):
            book_id = str(item.get('book_id') or '').strip()
            start = item.get('sheet_start')
            end = item.get('sheet_end')
            if not book_id or start is None or end is None:
                continue
            items.append(dict(book_id=book_id,
                              sheet_start=int(start),
                              sheet_end=int(end),
                              printed_label=item.get('printed_label'),
                              md_rel=str(item.get('md_rel') or '')))
    if not items:
        start = row.get('sheet_start')
        end = row.get('sheet_end')
        book_id = str(row.get('book_id') or '').strip()
        if book_id and start is not None and end is not None:
            items.append(dict(book_id=book_id,
                              sheet_start=int(start),
                              sheet_end=int(end),
                              printed_label=None,
                              md_rel=str(row.get('md_rel') or '')))
    return items


def _toc_evidence_sha256(toc):
    """Stable sha256 over the TOC payload so the skeleton stamps its source."""
    canonical = json.dumps(toc, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canonical.encode('utf-8')).hexdigest()


def _chapter_node_from_row(row, level, parent_id, order, used_ids):
    """Build one chapter node from one TOC row at the given level.

    Returns None when the cleaned title is empty (a row that is nothing but
    PUA bullets or symbols), so the caller can skip it.
    """
    title = _clean_title(str(row.get('title') or ''))
    if not title:
        return None
    node_id = _node_id(title, used_ids)
    source_map = _source_map_items(row)
    status = 'COVERED' if source_map else 'GAP'
    return dict(id=node_id,
                parent_id=parent_id,
                level=level,
                title=title,
                order=order,
                book_id=str(row.get('book_id') or ''),
                source_map=source_map,
                status=status,
                source=str(row.get('source') or 'toc_row'))


def _topic_node(topic, order):
    """Build one level-1 topic node from one spine topic dict."""
    source_map = []
    for item in (topic.get('source_map') or []):
        if isinstance(item, dict):
            book_id = str(item.get('book_id') or '').strip()
            start = item.get('sheet_start')
            end = item.get('sheet_end')
            if book_id and start is not None and end is not None:
                source_map.append(dict(book_id=book_id,
                                       sheet_start=int(start),
                                       sheet_end=int(end),
                                       printed_label=item.get('printed_label'),
                                       md_rel=str(item.get('md_rel') or '')))
    return dict(id=str(topic.get('id') or ''),
                parent_id=None,
                level=LEVEL_1,
                title=str(topic.get('title') or ''),
                order=order,
                book_id='',
                source_map=source_map,
                status=str(topic.get('status') or 'GAP'),
                source=str(topic.get('source') or 'derived_topic'),
                kind=str(topic.get('kind') or 'CANONICAL_TOPIC'),
                design_pins=topic.get('design_pins') or [])


def _clean_title(title):
    """Strip leading PUA bullets/symbols and NFKC ligatures from a heading."""
    text = str(title or '')
    import unicodedata
    text = unicodedata.normalize('NFKC', text)
    # Strip leading non-alphanumeric runes (PUA bullets, Wingdings, dots, etc.)
    text = re.sub(r'^[^a-zA-Z0-9]+', '', text)
    return text.strip()


def _row_key(row):
    """Key for matching a TOC row to a spine child: book_id + sheet range + title."""
    return (str(row.get('book_id') or '').strip(),
            row.get('sheet_start'), row.get('sheet_end'),
            _clean_title(row.get('title')).casefold())


def _child_key(child):
    """Key for matching a spine child to a TOC row."""
    return (str(child.get('book_id') or '').strip(),
            child.get('sheet_start'), child.get('sheet_end'),
            _clean_title(child.get('title')).casefold())


def build_skeleton(toc, legacy=None, generated_at=None, spine=None):
    """Build one subject's skeleton.json payload.

    Parameters
    ----------
    toc : dict
        Output of toc_extractor.build_toc; its 'toc' list supplies the chapter
        rows and its 'evidence_sha256' stamps the artifact.
    legacy : list of dict | None
        Pre-existing scaffold nodes (from _legacy in run_step1_subject.py) that
        are carried through unchanged.
    generated_at : str | None
        ISO-8601 UTC stamp. Defaults to toc['generated_at'].
    spine : dict | None
        Output of topic_spine.derive_topic_spine; its 'topics' supply level-1
        parent nodes and its 'children' map supplies their claimed children.
        Rows in 'unassigned' become level-1 nodes with no parent.

    Returns
    -------
    dict
        The skeleton.json payload, ready to write to disk.
    """
    toc = toc or {}
    rows = toc.get('toc') if isinstance(toc.get('toc'), list) else []
    generated_at = generated_at or toc.get('generated_at') or ''
    spine = spine or {}

    used_ids = set()
    nodes = []
    # toc_row_id -> skeleton node id, so deeper TOC rows can find their parent.
    row_to_node = {}

    # Legacy scaffold nodes are carried through unchanged, first so their ids
    # are reserved and no rebuilt node collides with them. A legacy node must
    # already look like a skeleton node (id, title, level); the _legacy() helper
    # in run_step1_subject.py wraps canonical topics in a different shape and
    # those wrapped rows are skipped here.
    for node in (legacy or []):
        if not isinstance(node, dict):
            continue
        if not node.get('id') or not node.get('title') or node.get('level') is None:
            continue
        node_id = str(node.get('id') or '')
        if node_id:
            used_ids.add(node_id)
        nodes.append(dict(node))

    # Level-1 topic nodes from the spine, each claiming its children.
    topics = spine.get('topics') if isinstance(spine.get('topics'), list) else []
    children = spine.get('children') if isinstance(spine.get('children'), dict) else {}
    for order, topic in enumerate(topics):
        if not isinstance(topic, dict):
            continue
        topic_id = str(topic.get('id') or '')
        if not topic_id:
            continue
        used_ids.add(topic_id)
        node = _topic_node(topic, order)
        node['order'] = len(nodes)
        nodes.append(node)
        topic_children = children.get(topic_id) if isinstance(children, dict) else None
        if not isinstance(topic_children, list):
            topic_children = []
        for child in topic_children:
            if not isinstance(child, dict):
                continue
            child['parent_id'] = topic_id
            child['level'] = LEVEL_2
            # Match the spine child to its TOC row by book_id + sheet range + title.
            key = _child_key(child)
            source_row = None
            for row in rows:
                if isinstance(row, dict) and _row_key(row) == key:
                    source_row = row
                    break
            if source_row is not None:
                child['source'] = source_row.get('source')
            child_node = _chapter_node_from_row(child, LEVEL_2, topic_id,
                                                len(nodes), used_ids)
            if child_node is None:
                continue
            if source_row is not None:
                child_node['source_map'] = _source_map_items(source_row)
                child_node['status'] = 'COVERED' if child_node['source_map'] else 'GAP'
                row_to_node[str(source_row.get('id') or '')] = child_node['id']
            nodes.append(child_node)

    # Unassigned chapters stay level 1 with no parent.
    unassigned = spine.get('unassigned') if isinstance(spine.get('unassigned'), list) else []
    for chapter in unassigned:
        if not isinstance(chapter, dict):
            continue
        title = _clean_title(str(chapter.get('title') or ''))
        if not title:
            continue
        if legibility.is_truncated_or_prose_heading(title):
            continue
        source_row = None
        for row in rows:
            if isinstance(row, dict) and _row_key(row) == _row_key(chapter):
                source_row = row
                break
        if source_row is not None:
            chapter['source'] = source_row.get('source')
        node = _chapter_node_from_row(chapter, LEVEL_1, None,
                                      len(nodes), used_ids)
        if node is None:
            continue
        nodes.append(node)

    # Remaining TOC rows: drop truncated fragments, then attach deeper rows to
    # their parent (matched by parent_id -> source row -> skeleton node id).
    claimed_titles = set()
    for node in nodes:
        if node.get('level') == LEVEL_2:
            claimed_titles.add(str(node.get('title') or ''))
    for row in rows:
        if not isinstance(row, dict):
            continue
        title = _clean_title(str(row.get('title') or ''))
        if not title:
            continue
        if legibility.is_truncated_or_prose_heading(title):
            continue
        if title in claimed_titles:
            continue
        row_id = str(row.get('id') or '')
        row_level = int(row.get('level') or 1)
        row_parent_id = str(row.get('parent_id') or '')
        # If this row's parent is a source row we already turned into a node,
        # attach this row as a child of that node (one level deeper).
        parent_node_id = row_to_node.get(row_parent_id) if row_parent_id else None
        if parent_node_id:
            node_level = LEVEL_3
        else:
            node_level = row_level if row_level in (LEVEL_1, LEVEL_2) else LEVEL_2
        node = _chapter_node_from_row(row, node_level, parent_node_id,
                                      len(nodes), used_ids)
        if node is None:
            continue
        nodes.append(node)
        if row_id:
            row_to_node[row_id] = node['id']

    covered = sum(1 for node in nodes if str(node.get('status') or '') == 'COVERED')
    gap = sum(1 for node in nodes if str(node.get('status') or '') == 'GAP')
    sheets_mapped = 0
    source_maps = 0
    for node in nodes:
        for item in (node.get('source_map') or []):
            if isinstance(item, dict):
                source_maps += 1
                if item.get('sheet_start') is not None and item.get('sheet_end') is not None:
                    sheets_mapped += 1
    pages_total = sum(1 for node in nodes
                      for item in (node.get('source_map') or [])
                      if isinstance(item, dict)
                      and item.get('sheet_start') is not None
                      and item.get('sheet_end') is not None
                      for _ in range(int(item['sheet_end']) - int(item['sheet_start']) + 1))
    payload = dict(schema_version=SCHEMA_VERSION,
                   generated_at=generated_at,
                   acceptance_status='PENDING_M4_REVIEW',
                   is_accepted_toc=False,
                   toc_evidence_sha256=_toc_evidence_sha256(toc),
                   nodes=nodes,
                   coverage=dict(nodes_total=len(nodes),
                                 nodes_covered=covered,
                                 nodes_gap=gap,
                                 nodes_ai_draft=0,
                                 nodes_legacy=sum(1 for node in nodes
                                                   if str(node.get('source') or '') == 'legacy'),
                                 nodes_coverage=dict(denominator=len(nodes), numerator=covered),
                                 pages_total=pages_total,
                                 sheets_coverage=dict(denominator=pages_total, numerator=sheets_mapped),
                                 sheets_mapped=sheets_mapped,
                                 source_maps=source_maps))
    return payload


__all__ = ['build_skeleton']
