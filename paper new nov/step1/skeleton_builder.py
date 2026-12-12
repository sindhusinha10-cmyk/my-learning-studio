"""Deterministic Step 1 skeleton builder. Legacy outline is reference only."""
import hashlib
import json
import os
from pathlib import Path
import re
from datetime import datetime, timezone

try:
    from . import heading_text
    from . import legibility
    from . import topic_dedup
except ImportError:  # flat import when only step1 is on sys.path
    import heading_text
    import legibility
    import topic_dedup

SCHEMA_VERSION = 'step1.skeleton.v1'
ACCEPTANCE_STATUS = 'PENDING_M4_REVIEW'
AI_PREFIX = '[AI_SKELETON_DRAFT_UNVERIFIED]'
AI_SYSTEM = ('Return one JSON object with a nodes array. Each node needs title and optional level. '
             'Do not claim coverage. Unsupported structure will be ignored.')
DASHES = (chr(8211), chr(8212))
UNLEGIBLE = legibility.UNLEGIBLE_STATUS


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def canonical_json(payload):
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def _atomic_text(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(text, encoding='utf-8')
    os.replace(temp, path)


def _atomic_json(path, payload):
    _atomic_text(path, json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + '\n')


def _clean(value, limit=500):
    text = topic_dedup.strip_dot_leader(value)
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text[:limit]


def _norm(value):
    return re.sub(r'[^a-z0-9]+', ' ', str(value or '').lower()).strip()


def _int_sheet(value):
    if value is None or isinstance(value, bool):
        return None
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if number >= 1 else None


def _node_id(book_id, parent_id, title, level):
    material = canonical_json([book_id, parent_id, _norm(title), int(level)])
    return 'node-' + sha256_bytes(material.encode('utf-8'))[:16]


def _toc_items(toc):
    if not isinstance(toc, dict):
        raise ValueError('toc must be an object')
    raw = toc.get('toc')
    if raw is None:
        raw = toc.get('items', [])
    if not isinstance(raw, list):
        raise ValueError('toc.toc must be a list')
    books = toc.get('books') if isinstance(toc.get('books'), list) else []
    book_map = {str(book.get('book_id')): book for book in books if isinstance(book, dict)}
    rows = []
    seen = set()
    for index, item in enumerate(raw):
        if not isinstance(item, dict):
            raise ValueError('toc item must be an object')
        identifier = str(item.get('id') or '')
        if identifier and identifier in seen:
            raise ValueError('duplicate TOC item id: ' + identifier)
        seen.add(identifier)
        book_id = _clean(item.get('book_id'), 120)
        title = _clean(item.get('title'), 400)
        if not book_id or not title:
            raise ValueError('toc item needs book_id and title')
        try:
            level = int(item.get('level'))
        except (TypeError, ValueError):
            raise ValueError('toc item level must be an integer')
        if level < 1 or level > 4:
            raise ValueError('toc item level must be 1..4')
        start = _int_sheet(item.get('sheet_start'))
        end = _int_sheet(item.get('sheet_end'))
        if start is not None and end is not None and end < start:
            raise ValueError('sheet_end must not be before sheet_start')
        book = book_map.get(book_id, {})
        md_rel = _clean(book.get('md_rel') or item.get('md_rel'), 300)
        rows.append(dict(index=index, identifier=identifier, book_id=book_id, title=title, level=level,
                         start=start, end=end, printed=item.get('printed_label'), md_rel=md_rel,
                         source=item.get('source') or 'toc'))
    rows.sort(key=lambda row: (row['book_id'], row['start'] is None, row['start'] or 0, row['index']))
    return rows, books


def _source_map(row):
    if row['start'] is None or row['end'] is None:
        return []
    return [dict(book_id=row['book_id'], sheet_start=row['start'], sheet_end=row['end'],
                 printed_label=row['printed'], md_rel=row['md_rel'])]


def _merge_maps(existing, incoming):
    seen = {canonical_json(item) for item in existing}
    for item in incoming:
        marker = canonical_json(item)
        if marker not in seen:
            existing.append(item)
            seen.add(marker)
    return existing


def _build_toc_nodes(rows):
    # Group rows by book_id to process each book's TOC separately
    from collections import defaultdict
    rows_by_book = defaultdict(list)
    for row in rows:
        rows_by_book[row['book_id']].append(row)
    
    all_nodes = []
    by_key = {}
    
    for book_id, book_rows in rows_by_book.items():
        nodes = []
        stack = []
        for row in book_rows:
            if legibility.is_truncated_or_prose_heading(row['title']):
                # A truncated sentence fragment ending on 'the', 'of', 'and', etc.
                # is the first line of a body sentence cut off by the page, not
                # a chapter heading. Dropping it here keeps it out of the skeleton
                # so it can never be mistaken for coverage.
                continue
            while stack and stack[-1]['level'] >= row['level']:
                stack.pop()
            parent = stack[-1] if stack else None
            parent_id = parent['node']['id'] if parent else ''
            key = (row['book_id'], parent_id, _norm(row['title']), row['level'])
            incoming = _source_map(row)
            if key in by_key:
                node = by_key[key]
                _merge_maps(node['source_map'], incoming)
                if incoming:
                    node['status'] = 'COVERED'
            else:
                node = dict(id=_node_id(row['book_id'], parent_id, row['title'], row['level']),
                            parent_id=parent_id or None, level=row['level'], title=row['title'],
                            order=0, book_id=row['book_id'], source_map=incoming,
                            status='COVERED' if incoming else 'GAP', source=row['source'])
                nodes.append(node)
                by_key[key] = node
            stack.append(dict(level=row['level'], node=node))
        all_nodes.extend(nodes)
    return all_nodes


def _legacy_nodes(legacy, start_order):
    nodes = []
    refs = []
    if legacy is None:
        return nodes, refs
    if not isinstance(legacy, (list, tuple)):
        raise ValueError('legacy must be a list')
    for index, entry in enumerate(legacy):
        if not isinstance(entry, dict):
            continue
        source_file = _clean(entry.get('source_file') or entry.get('source') or 'legacy-outline', 300)
        item = entry.get('item')
        if isinstance(item, dict):
            title = _clean(item.get('title') or item.get('chapter') or item.get('name') or item.get('item'), 400)
            raw_level = item.get('level', 1)
        else:
            title = _clean(item or entry.get('title') or entry.get('chapter') or '', 400)
            raw_level = entry.get('level', 1)
        if not title:
            continue
        try:
            level = int(raw_level)
        except (TypeError, ValueError):
            level = 1
        level = min(4, max(1, level))
        identifier = 'legacy-' + sha256_bytes(canonical_json([source_file, index, title]).encode('utf-8'))[:16]
        nodes.append(dict(id=identifier, parent_id=None, level=level, title=title, order=start_order + len(nodes),
                          book_id=_clean(entry.get('book_id'), 120), source_map=[], status='LEGACY_REFERENCE',
                          source='legacy', legacy_refs=[dict(source_file=source_file, is_accepted=False)]))
        if source_file not in [ref['source_file'] for ref in refs]:
            refs.append(dict(source_file=source_file, is_accepted=False))
    return nodes, refs


def _ai_nodes(router, toc):
    if router is None:
        return [], dict(kind='AI_DRAFT_UNAVAILABLE', detail='No AI router was supplied; deterministic skeleton is unchanged.')
    books = []
    for book in (toc.get('books') or []):
        if isinstance(book, dict):
            books.append(dict(book_id=book.get('book_id'), title=book.get('title'), pages_total=book.get('pages_total')))
    prompt = ('Return a candidate hierarchy for this book as JSON {"nodes":[{"title":"...","level":1}]}. '
              'This is an unverified draft, not a table of contents. Books: ' + canonical_json(books))
    try:
        try:
            reply = router(prompt, system=AI_SYSTEM)
        except TypeError:
            reply = router(prompt)
    except Exception:
        return [], dict(kind='AI_DRAFT_UNAVAILABLE', detail='The AI router failed; deterministic skeleton is unchanged.')
    text = reply.get('text') if isinstance(reply, dict) else reply
    if isinstance(reply, dict) and reply.get('status') not in (None, 'ok'):
        return [], dict(kind='AI_DRAFT_UNAVAILABLE', detail='The AI router did not return a completion.')
    if not isinstance(text, str) or not text.strip():
        return [], dict(kind='AI_DRAFT_UNAVAILABLE', detail='The AI router returned no usable text.')
    match = re.search(r'\{.*\}', text, re.S)
    if not match:
        return [], dict(kind='AI_DRAFT_UNAVAILABLE', detail='The AI reply contained no JSON object.')
    try:
        payload = json.loads(match.group(0))
    except ValueError:
        return [], dict(kind='AI_DRAFT_UNAVAILABLE', detail='The AI reply was not valid JSON.')
    raw = payload.get('nodes') if isinstance(payload, dict) else None
    if not isinstance(raw, list):
        return [], dict(kind='AI_DRAFT_UNAVAILABLE', detail='The AI reply had no nodes list.')
    nodes = []
    for index, item in enumerate(raw[:80]):
        if not isinstance(item, dict):
            continue
        title = _clean(item.get('title'), 380)
        if not title:
            continue
        if not title.startswith(AI_PREFIX):
            title = AI_PREFIX + ' ' + title
        try:
            level = int(item.get('level', 1))
        except (TypeError, ValueError):
            level = 1
        level = min(4, max(1, level))
        nodes.append(dict(id='ai-' + sha256_bytes(canonical_json([index, title, level]).encode('utf-8'))[:16],
                          parent_id=None, level=level, title=title, order=index + 1, book_id='', source_map=[],
                          status='AI_DRAFT', source='ai_draft', ai_label=True))
    if not nodes:
        return [], dict(kind='AI_DRAFT_UNAVAILABLE', detail='The AI reply produced no usable nodes.')
    return nodes, None


def _mark_unlegible(nodes):
    """Refuse every node whose title a reader cannot read (A-007).

    The node keeps the book id and the offending codepoints, loses its coverage
    status, and is counted so the caller can disclose it. Returns how many nodes
    were refused.
    """
    marked = 0
    for node in nodes:
        if legibility.mark_row(node) is not None:
            marked += 1
    return marked


def _validate_nodes(nodes):
    ids = {}
    for node in nodes:
        identifier = node.get('id')
        if not isinstance(identifier, str) or not identifier:
            raise ValueError('every node needs a stable id')
        if identifier in ids:
            raise ValueError('duplicate node id: ' + identifier)
        ids[identifier] = node
    for node in nodes:
        parent = node.get('parent_id')
        if parent is None:
            continue
        if parent not in ids:
            raise ValueError('node parent is missing: ' + str(parent))
        seen = {node['id']}
        cursor = parent
        while cursor is not None:
            if cursor in seen:
                raise ValueError('node hierarchy contains a cycle')
            seen.add(cursor)
            cursor = ids[cursor].get('parent_id')
    return nodes


def _normalise_orders(nodes):
    counters = {}
    for node in nodes:
        parent = node.get('parent_id') or ''
        counters[parent] = counters.get(parent, 0) + 1
        node['order'] = counters[parent]
    return nodes


def _coverage(nodes, books, toc):
    covered = [node for node in nodes if node['status'] == 'COVERED' and node['source_map']]
    gaps = [node for node in nodes if node['status'] == 'GAP']
    legacy = [node for node in nodes if node['status'] == 'LEGACY_REFERENCE']
    ai = [node for node in nodes if node['status'] == 'AI_DRAFT']
    unlegible = [node for node in nodes if node['status'] == UNLEGIBLE]
    maps = [item for node in nodes for item in node.get('source_map', [])]
    sheets = set()
    for item in maps:
        for number in range(int(item['sheet_start']), int(item['sheet_end']) + 1):
            sheets.add((item['book_id'], number))
    pages_total = 0
    for book in books:
        if isinstance(book, dict):
            try:
                pages_total += int(book.get('pages_total') or 0)
            except (TypeError, ValueError):
                pass
    return dict(nodes_total=len(nodes), nodes_covered=len(covered), nodes_gap=len(gaps),
                nodes_legacy=len(legacy), nodes_ai_draft=len(ai), nodes_unlegible=len(unlegible),
                source_maps=len(maps),
                sheets_mapped=len(sheets), pages_total=pages_total,
                nodes_coverage=dict(numerator=len(covered), denominator=len(nodes)),
                sheets_coverage=dict(numerator=len(sheets), denominator=pages_total),
                is_accepted_toc=False)


# Locators are merged as one entry per book and sheet range, so a topic never
# restates the same range and never drops a verified one.
def _range_key(item):
    return (str(item.get('book_id') or ''), item.get('sheet_start'), item.get('sheet_end'))


def _merge_range_maps(existing, incoming):
    """Merge locator entries, keeping one entry per book and sheet range.

    The spine derives its own copy of a child range from sheet bounds while the
    TOC node carries the richer printed label and markdown file, so a duplicate
    range enriches the kept entry instead of appearing twice.
    """
    kept = {}
    merged = []
    for item in existing:
        if not isinstance(item, dict) or not item:
            continue
        entry = dict(item)
        kept[_range_key(entry)] = entry
        merged.append(entry)
    for item in incoming:
        if not isinstance(item, dict) or not item:
            continue
        anchor = kept.get(_range_key(item))
        if anchor is None:
            entry = dict(item)
            kept[_range_key(entry)] = entry
            merged.append(entry)
            continue
        for name, value in item.items():
            if value not in (None, '') and not anchor.get(name):
                anchor[name] = value
    return merged


def _apply_topic_spine(nodes, spine):
    """Re-parent the extracted chapters under the derived topic spine.

    A claimed child hands its real source range to its topic, so a topic is
    COVERED exactly when at least one child carries a concrete book and sheet
    range. Returns the spine nodes in order. Chapters that no pin claims keep
    their own top level row, so a design spine never hides real extracted
    evidence.
    """
    by_key = {}
    for node in nodes:
        if node.get('source') in ('legacy', 'derived_topic'):
            continue
        by_key.setdefault(_norm(node.get('title')), []).append(node)
    topics = []
    for topic in spine.get('topics') or []:
        copy = dict(topic)
        copy['source_map'] = _merge_range_maps([], copy.get('source_map') or [])
        # The status is re-derived from the merged ranges below, so a topic is
        # never reported covered without locators and never loses the locators
        # it already carried.
        copy['status'] = 'GAP'
        topics.append(copy)
    claimed = set()
    for topic in topics:
        for child in (spine.get('children') or {}).get(topic['id']) or []:
            for node in by_key.get(_norm(child.get('title')), []):
                if node['id'] in claimed or node.get('source') == 'legacy':
                    continue
                if str(node.get('status') or '') == UNLEGIBLE:
                    # A-007: an unreadable child is never claimed and never
                    # hands its range to a topic, so a topic cannot be reported
                    # covered on the strength of a heading nobody can read.
                    continue
                node['parent_id'] = topic['id']
                node['level'] = 2
                node['spine'] = 'derived_topic'
                claimed.add(node['id'])
                topic['source_map'] = _merge_range_maps(topic['source_map'], node.get('source_map') or [])
        # A source range without a surviving child node is not coverage, but a
        # range the spine already verified is never discarded either.
        if topic['source_map']:
            topic['status'] = 'COVERED'
    ordered = []
    for topic in topics:
        topic['order'] = len(ordered)
        ordered.append(topic)
    return ordered


def _recompute_levels(nodes):
    """Recompute every node's level from its parent_id chain.

    When _apply_topic_spine promotes a child under a topic (level 1 -> 2), the
    child's own descendants must shift down one level as well. Walking each
    node's parent_id chain to the root gives the correct depth regardless of
    re-parenting order.
    """
    by_id = {n['id']: n for n in nodes if isinstance(n.get('id'), str)}
    for node in nodes:
        level = 1
        cursor = node.get('parent_id')
        while cursor:
            parent = by_id.get(cursor)
            if not parent:
                break
            level += 1
            cursor = parent.get('parent_id')
        node['level'] = level


_STOP_TOKENS = frozenset((
    'the', 'and', 'for', 'with', 'from', 'into', 'onto', 'upon', 'that', 'this',
    'these', 'those', 'were', 'been', 'being', 'over', 'under', 'after', 'before',
    'during', 'since', 'when', 'where', 'which', 'what', 'how', 'why', 'than',
    'then', 'not', 'but', 'all', 'any', 'each', 'one', 'two', 'its', 'his', 'her',
    'our', 'their', 'there', 'here', 'about', 'above', 'below', 'through',
    'between', 'while', 'because', 'against', 'toward', 'towards', 'across',
    'along', 'among', 'per', 'via', 'also', 'only', 'india', 'indian',
))


def _specific_tokens(title):
    return {t for t in _norm(title).split() if len(t) >= 3 and t not in _STOP_TOKENS}


# Tokens too generic to evidence a legacy topic on their own. A legacy
# canonical topic is promoted to COVERED only when a real source-mapped child
# heading shares at least two tokens outside this set with the topic title.
def _map_subtopics_to_topics(toc_nodes, legacy_nodes):
    """Map extracted book chapters as Level 2 subtopics under Level 1 canonical topics.

    A canonical topic is promoted from LEGACY_REFERENCE to COVERED only when at
    least one attached child has a concrete source range and its heading shares
    two or more specific (non stopword) title tokens with the topic. Weak
    one-token collisions (for example 'fort' under a Bose/INA topic) never
    fabricate coverage; those topics remain visible references and are
    disclosed as LEGACY_UNRESOLVED gaps by build_skeleton.
    """
    if not legacy_nodes:
        return toc_nodes
    topic_tokens = []
    for topic in legacy_nodes:
        topic['level'] = 1
        topic['parent_id'] = None
        toks = {t for t in _norm(topic.get('title')).split() if len(t) >= 3}
        topic_tokens.append((topic, toks))

    children_by_topic = {topic['id']: [] for topic in legacy_nodes}
    unmatched = []
    for node in toc_nodes:
        if str(node.get('status') or '') == UNLEGIBLE:
            # A-007: an unreadable node stays visible and unparented. It never
            # hands its range to a canonical topic and never promotes one.
            unmatched.append(node)
            continue
        ntoks = {t for t in _norm(node.get('title')).split() if len(t) >= 3}
        best_topic = None
        best_score = 0
        for topic, ttoks in topic_tokens:
            score = len(ntoks & ttoks)
            if score > best_score:
                best_score = score
                best_topic = topic
        if best_topic is not None and best_score > 0:
            node['parent_id'] = best_topic['id']
            node['level'] = 2
            children_by_topic[best_topic['id']].append(node)
            best_topic['source_map'] = _merge_maps(
                best_topic.get('source_map') or [],
                node.get('source_map') or [],
            )
            if node.get('source_map'):
                shared_specific = _specific_tokens(best_topic['title']) & _specific_tokens(node['title'])
                if len(shared_specific) >= 2:
                    best_topic['_legacy_evidence'] = True
        else:
            unmatched.append(node)

    for topic in legacy_nodes:
        if topic.pop('_legacy_evidence', False) and topic['status'] == 'LEGACY_REFERENCE' and topic['source_map']:
            topic['status'] = 'COVERED'

    ordered = []
    for topic in legacy_nodes:
        ordered.append(topic)
        ordered.extend(children_by_topic.get(topic['id'], []))
    ordered.extend(unmatched)
    return ordered


def build_skeleton(toc, legacy=None, generated_at=None, include_ai=False, router=None,
                   spine=None):
    rows, books = _toc_items(toc)
    nodes = _build_toc_nodes(rows)
    # A-007: refuse unreadable headings before any spine or legacy pass can
    # claim them, hand their range to a topic or promote a topic on them.
    _mark_unlegible(nodes)
    legacy_nodes, legacy_refs = _legacy_nodes(legacy, len(nodes))
    # The derived topic spine names learning goals and owns the real chapters as
    # its children. While it is present the legacy outline stays declared
    # reference only: it carries no book and no sheet, so it cannot be coverage
    # and it must not compete for the same children.
    spine_nodes = []
    if spine and spine.get('topics'):
        spine_nodes = _apply_topic_spine(nodes, spine)
        # Promoting a child under a topic shifts its level down; recompute all
        # levels from the parent_id chain so descendants shift too.
        _recompute_levels(spine_nodes + nodes)
    elif legacy_nodes:
        nodes = _map_subtopics_to_topics(nodes, legacy_nodes)
    ai_gap = None
    if include_ai:
        ai_nodes, ai_gap = _ai_nodes(router, toc)
        nodes.extend(ai_nodes)
    if spine_nodes:
        _mark_unlegible(spine_nodes)
        nodes = spine_nodes + nodes
    # The same topic arrives once per book, so nodes that share a parent heading
    # and a normalized title are one canonical node with every source range
    # merged. Children of a merged copy move to the canonical node, so no child
    # loses its parent.
    nodes, __dedupe = topic_dedup.dedupe_nodes(nodes)
    _validate_nodes(nodes)
    for node in nodes:
        # A stored title keeps its words but not its typesetting: a PUA bullet
        # and a ligature are removed here as well as in the extractor, because a
        # node can also arrive from the legacy outline or an AI draft.
        title = heading_text.clean_heading(node.get('title'))
        for dash in DASHES:
            title = title.replace(dash, '-')
        node['title'] = title
        if node['status'] != 'COVERED':
            node['source_map'] = []
        # C1-06: every node carries an explicit kind so source-derived topics
        # stay distinct from gap candidates, canonical topics and AI drafts.
        if node.get('status') == UNLEGIBLE:
            node['kind'] = UNLEGIBLE
        elif node.get('source') == 'legacy':
            node['kind'] = 'CANONICAL_TOPIC' if node['status'] == 'COVERED' else 'LEGACY_REFERENCE'
        elif node.get('source') == 'derived_topic':
            node['kind'] = 'CANONICAL_TOPIC' if node['status'] == 'COVERED' else 'GAP_CANDIDATE'
        elif node.get('source') == 'ai_draft':
            node['kind'] = 'AI_DRAFT'
        elif node['status'] == 'GAP':
            node['kind'] = 'GAP_CANDIDATE'
        else:
            node['kind'] = 'SOURCE_DERIVED'
    _normalise_orders(nodes)
    gaps = []
    for node in nodes:
        if node['status'] == 'GAP':
            gaps.append(dict(id='gap-' + node['id'][5:], kind='GAP', node_id=node['id'],
                             book_id=node.get('book_id') or '', sheet=None,
                             detail='No concrete source range for: ' + node['title']))
    if ai_gap:
        gaps.append(dict(id='gap-ai-draft', kind=ai_gap['kind'], node_id=None, book_id='', sheet=None,
                         detail=ai_gap['detail']))
    # Honest disclosure for every unreadable heading (A-007). The node stays
    # visible, the refusal names the book and the codepoints, and no reader can
    # mistake it for coverage.
    for node in nodes:
        if node['status'] == UNLEGIBLE:
            gaps.append(dict(id='gap-' + node['id'][5:], kind=UNLEGIBLE, node_id=node['id'],
                             book_id=node.get('unlegible_book_id') or node.get('book_id') or '',
                             sheet=None,
                             detail='Unreadable heading kept, not coverage: '
                                    + str(node.get('unlegible_reason') or 'no reason recorded')))
    # Honest disclosure for every legacy reference that stayed unresolved: no
    # built book.md heading with a concrete range matched it with two or more
    # specific title tokens. These nodes are visible and are not coverage.
    for node in nodes:
        if node['status'] == 'LEGACY_REFERENCE':
            gaps.append(dict(id='gap-' + node['id'][5:], kind='LEGACY_UNRESOLVED', node_id=node['id'],
                             book_id=node.get('book_id') or '', sheet=None,
                             detail='Legacy reference kept, not coverage: no built book.md heading with a '
                                    'concrete book and sheet range shares two or more specific title tokens '
                                    'with: ' + node['title']))
    coverage = _coverage(nodes, books, toc)
    payload = dict(schema_version=SCHEMA_VERSION, generated_at=generated_at or utc_now(),
                   acceptance_status=ACCEPTANCE_STATUS, is_accepted_toc=False,
                   toc_evidence_sha256=str(toc.get('evidence_sha256') or ''),
                   nodes=nodes, coverage=coverage, gaps=gaps, legacy_refs=legacy_refs)
    payload['evidence_sha256'] = sha256_bytes(canonical_json(payload).encode('utf-8'))
    return payload


def _coverage_markdown(skeleton):
    coverage = skeleton.get('coverage') or {}
    lines = ['# Step 1 coverage', '', 'Status: PENDING_M4_REVIEW. This is not an accepted table of contents.', '',
             '| Measure | Value |', '| --- | --- |']
    for key in ('nodes_total', 'nodes_covered', 'nodes_gap', 'nodes_legacy', 'nodes_ai_draft',
                'nodes_unlegible', 'source_maps', 'sheets_mapped', 'pages_total'):
        lines.append('| ' + key + ' | ' + str(coverage.get(key, 0)) + ' |')
    lines.extend(['', 'Every COVERED node has a concrete book and sheet range. GAP, LEGACY_REFERENCE and UNLEGIBLE_TEXT nodes are visible and are not coverage.', ''])
    return '\n'.join(lines)


def _gaps_markdown(skeleton):
    lines = ['# Step 1 gaps', '', 'Status: PENDING_M4_REVIEW. No gap is hidden or auto-filled.', '']
    gaps = skeleton.get('gaps') or []
    if not gaps:
        lines.append('No node gaps were recorded.')
    for gap in gaps:
        lines.append('- [' + str(gap.get('kind') or 'GAP') + '] ' + str(gap.get('detail') or ''))
    lines.append('')
    return '\n'.join(lines)


def write_export(skeleton, out_dir, toc=None):
    if not isinstance(skeleton, dict):
        raise ValueError('skeleton must be an object')
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    skeleton_json = out / 'skeleton.json'
    coverage_md = out / 'coverage.md'
    gaps_md = out / 'GAPS.md'
    _atomic_json(skeleton_json, skeleton)
    _atomic_text(coverage_md, _coverage_markdown(skeleton))
    _atomic_text(gaps_md, _gaps_markdown(skeleton))
    files = []
    for path in (skeleton_json, coverage_md, gaps_md):
        data = path.read_bytes()
        files.append(dict(name=path.name, sha256=sha256_bytes(data), bytes=len(data)))
    manifest = dict(schema_version=SCHEMA_VERSION, generated_at=skeleton.get('generated_at'),
                    acceptance_status=ACCEPTANCE_STATUS, is_accepted_toc=False,
                    node_count=len(skeleton.get('nodes') or []), gap_count=len(skeleton.get('gaps') or []),
                    coverage=skeleton.get('coverage') or {}, files=files,
                    toc_evidence_sha256=skeleton.get('toc_evidence_sha256') or '')
    if isinstance(toc, dict):
        manifest['toc_schema_version'] = toc.get('schema_version')
        manifest['toc_evidence_sha256'] = toc.get('evidence_sha256') or manifest['toc_evidence_sha256']
    _atomic_json(out / 'manifest.json', manifest)
    manifest_bytes = (out / 'manifest.json').read_bytes()
    files.append(dict(name='manifest.json', sha256=sha256_bytes(manifest_bytes), bytes=len(manifest_bytes)))
    return dict(export_dir=out.name, acceptance_status=ACCEPTANCE_STATUS, is_accepted_toc=False,
                files=files, manifest=manifest)
