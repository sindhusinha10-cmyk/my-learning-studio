"""Merge Step 1 current-affairs candidate slots into a built skeleton.

These slots come from a research pass and are NOT verified content. Each node is
added with status GAP and kind CURRENT_AFFAIRS_SLOT so it competes in the gap
ledger instead of pretending to be covered source material. Nothing here can
mark a node COVERED and nothing here accepts the Owner TOC gate.
"""
import hashlib
import json
from collections import Counter
from pathlib import Path

SCHEMA_KIND = 'CURRENT_AFFAIRS_SLOT'


def _canonical(payload):
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def _slug(text, fallback):
    keep = [ch.lower() if ch.isalnum() else '-' for ch in str(text or '')]
    slug = ''.join(keep).strip('-')
    while '--' in slug:
        slug = slug.replace('--', '-')
    slug = slug[:48].strip('-')
    return slug or fallback


def _verification(proposal):
    evidence = proposal.get('evidence') or []
    if not isinstance(evidence, list):
        evidence = [evidence]
    kinds = [str((item or {}).get('type') or '') for item in evidence]
    concrete = [item for item in evidence
                if isinstance(item, dict) and str(item.get('url') or '').startswith('http')]
    if concrete and 'web_search' not in kinds:
        return 'DATED_SOURCE_NAMED'
    if concrete:
        return 'PARTIAL_SOURCE_NAMED'
    return 'UNVERIFIED_SNIPPET'


def inject(skeleton, proposals, books, toc):
    nodes = list(skeleton.get('nodes') or [])
    by_id = {node.get('id'): node for node in nodes}
    title_index = {}
    for node in nodes:
        title_index.setdefault(str(node.get('title') or '').strip().lower(), node)
    existing_titles = {str(node.get('title') or '').strip().lower() for node in nodes}
    added = []
    skipped = []
    for proposal in proposals:
        title = str(proposal.get('title') or '').strip()
        if not title or title.lower() in existing_titles:
            skipped.append({'title': title, 'reason': 'title already present'})
            continue
        parent_id = proposal.get('parent_id') or None
        if parent_id and parent_id not in by_id:
            parent = title_index.get(str(proposal.get('parent_title') or '').strip().lower())
            parent_id = parent.get('id') if parent else None
        parent = by_id.get(parent_id) if parent_id else None
        level = int(parent.get('level') or 1) + 1 if parent else 1
        identifier = 'node-ca-' + _slug(proposal.get('id') or title, 'slot')
        suffix = 1
        base = identifier
        while identifier in by_id:
            suffix += 1
            identifier = base + '-' + str(suffix)
        node = {
            'id': identifier,
            'book_id': '',
            'parent_id': parent_id,
            'level': level,
            'title': title,
            'status': 'GAP',
            'kind': SCHEMA_KIND,
            'source': 'current_affairs_candidate',
            'source_map': [],
            'order': 0,
            'verification_status': _verification(proposal),
            'candidate_date': proposal.get('date'),
            'candidate_confidence': proposal.get('confidence'),
            'candidate_rationale': proposal.get('rationale'),
            'candidate_evidence': proposal.get('evidence') or [],
        }
        nodes.append(node)
        by_id[identifier] = node
        existing_titles.add(title.lower())
        added.append(identifier)
    if not added:
        return skeleton, {'added': [], 'skipped': skipped}
    counters = {}
    for node in nodes:
        key = node.get('parent_id') or ''
        counters[key] = counters.get(key, 0) + 1
        node['order'] = counters[key]
    gaps = []
    for node in nodes:
        if node.get('status') == 'GAP':
            gaps.append(dict(id='gap-' + str(node['id'])[5:], kind='GAP', node_id=node['id'],
                             book_id=node.get('book_id') or '', sheet=None,
                             detail=str(node.get('title') or '') + ': no concrete source range'))
    # Preserve the builder's LEGACY_UNRESOLVED disclosures, but only for nodes
    # that are still LEGACY_REFERENCE after the merge; a promoted topic's record
    # must not survive as stale evidence.
    live_status = {node.get('id'): node.get('status') for node in nodes}
    for gap in (skeleton.get('gaps') or []):
        if gap.get('kind') == 'LEGACY_UNRESOLVED' and live_status.get(gap.get('node_id')) == 'LEGACY_REFERENCE':
            gaps.append(gap)
    books_list = books if isinstance(books, list) else []
    toc_rows = (toc or {}).get('toc') or []
    coverage = {'nodes_total': len(nodes),
                'nodes_covered': len([n for n in nodes if n.get('status') == 'COVERED']),
                'nodes_gap': len([n for n in nodes if n.get('status') == 'GAP']),
                'nodes_legacy': len([n for n in nodes if n.get('status') == 'LEGACY_REFERENCE']),
                'nodes_ai_draft': len([n for n in nodes if n.get('status') == 'AI_DRAFT']),
                'source_maps': sum(len(n.get('source_map') or []) for n in nodes),
                'sheets_mapped': len({(row.get('book_id'), row.get('sheet_start')) for row in toc_rows
                                      if row.get('sheet_start') is not None}),
                'books_total': len(books_list)}
    covered = coverage['nodes_covered']
    total = coverage['nodes_total'] or 1
    coverage['coverage_percent'] = round(100.0 * covered / total, 1)
    skeleton['nodes'] = nodes
    skeleton['gaps'] = gaps
    skeleton['coverage'] = coverage
    skeleton['candidate_layer'] = {'kind': SCHEMA_KIND, 'count': len(added),
                                   'source': 'current-affairs-candidates.json',
                                   'accepted': False,
                                   'note': 'unverified research slots, pending architect merge'
                                   }
    payload = dict(skeleton)
    payload.pop('evidence_sha256', None)
    skeleton['evidence_sha256'] = hashlib.sha256(_canonical(payload).encode('utf-8')).hexdigest()
    return skeleton, {'added': added, 'skipped': skipped, 'coverage': coverage}


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--skeleton', required=True)
    parser.add_argument('--candidates', required=True)
    parser.add_argument('--toc')
    parser.add_argument('--out')
    args = parser.parse_args()
    skeleton = json.loads(Path(args.skeleton).read_text(encoding='utf-8'))
    payload = json.loads(Path(args.candidates).read_text(encoding='utf-8-sig'))
    toc = json.loads(Path(args.toc).read_text(encoding='utf-8')) if args.toc else {}
    merged, report = inject(skeleton, payload.get('proposals') or [], [], toc)
    target = Path(args.out or args.skeleton)
    target.write_text(json.dumps(merged, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'added': len(report['added']), 'skipped': len(report['skipped']),
                      'coverage': report.get('coverage')}, ensure_ascii=True))


if __name__ == '__main__':
    main()
