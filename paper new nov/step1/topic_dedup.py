"""One canonical entry per topic and subtopic in a subject TOC.

A subject TOC is extracted book by book, so the same topic arrives once per
book that teaches it ("Introduction", "Judiciary", "Salient Features"). Left
alone, the table of contents shows the same topic many times and a reader
cannot tell one chapter from its copies.

This module merges those copies into one canonical entry per
(subject, parent topic, normalized title), and keeps every locator it merged:
the canonical row carries a `sources` list of book and sheet ranges, and the
canonical skeleton node carries the union of its source ranges. No range is
dropped and no range is invented.

Titles are compared after normalization: case, whitespace, leading numbering
("1.", "Chapter 2:", "(a)") and punctuation are removed, so "1. Introduction"
and "introduction" are the same topic. Nothing else is folded: a title that
differs by a real word stays a separate entry.
"""
import re
try:
    from . import legibility
except ImportError:
    import legibility

try:
    from . import heading_text
except ImportError:  # flat import when only step1 is on sys.path
    import heading_text

_TOKEN = re.compile(r'[^a-z0-9]+')
# Leading labels a printed heading carries before its real words: a chapter word,
# then a number, roman numeral or single letter, and the marker after it. The
# marker is required, so a word that merely starts with a letter keeps its first
# letter and "Salient Features" is never read as "alient eatures".
_LEADING = re.compile(
    r'^(?:(?:chapter|part|unit|section|topic|module|block|paper)\s+)?\(?'
    r'(?:[0-9]+(?:\.[0-9]+)*|[ivxlc]{1,5}|[a-z])\s*[\.\)\]:\-]\s*')
_LEADING_BARE = re.compile(
    r'^(?:chapter|part|unit|section|topic|module|block|paper)\s+[0-9]+(?:\.[0-9]+)*\s+')
# A number that is followed by a preposition belongs to the title, not to the
# numbering: "Chapter 1 of Modern One" and "Chapter 2 of Modern One" are two
# different chapters. Such a title keeps its number in the comparison form.
_PREPOSITIONS = frozenset(('of', 'in', 'on', 'for', 'to', 'with', 'by', 'from',
                           'at', 'under', 'over', 'after', 'before', 'during',
                           'since', 'about', 'into', 'within'))
_ARTICLES = frozenset(('the', 'a', 'an'))
DASHES = (chr(8211), chr(8212))
SKIP_SOURCES = ('legacy', 'derived_topic', 'ai_draft')
# A printed contents line ends in a dot leader: a run of underscores or dots
# that carries the eye to the printed page number. The leader is typesetting,
# not part of the title, and leaving it on the title broke deduplication:
# 'Trade ____' and 'Trade' were kept as two different topics. A page number
# glued after the leader is removed with it.
#
# The pattern has no nested quantifier on purpose. A first attempt grouped a
# repeated run ('(?:\s*[_.]{2,}\s*)+'), which backtracks exponentially on one
# long underscore run and hung the polity rebuild on the book that prints them.
# This form is one greedy character class, so the cost stays linear.
DOT_LEADER_RE = re.compile(r'[_.]{2,}[ \t]*(?:[0-9]{1,4})?$')


def _strip_label(text):
    """Remove one leading number or label and its marker, when that is safe."""
    for pattern in (_LEADING, _LEADING_BARE):
        candidate = pattern.sub('', text, count=1)
        if candidate == text:
            continue
        first = candidate.split(' ', 1)[0] if candidate.strip() else ''
        if not first or first in _PREPOSITIONS:
            return text
        return candidate
    return text


def strip_dot_leader(value):
    """One title with any trailing underscore or dot leader removed.

    This is the single rule for every title a Step 1 artifact stores or
    compares: the TOC extractor, the skeleton builder, the printed contents
    reader and the deduplication key all call it, so the four can never
    disagree about what the title of a heading is.
    """
    text = legibility.normalize_heading(value)
    previous = None
    while previous != text:
        previous = text
        # The leader and any page number printed after it, then any remaining
        # trailing dots or underscores, so an odd length run leaves nothing.
        text = DOT_LEADER_RE.sub('', text).strip().rstrip('_. ').strip()
    return text


def norm_title(value):
    """Compare-only form of a title: case, numbering and punctuation removed."""
    text = strip_dot_leader(heading_text.clean_heading(value)).casefold()
    previous = None
    while previous != text:
        previous = text
        text = _strip_label(text)
    text = _TOKEN.sub(' ', text)
    words = text.split()
    if words and words[0] in _ARTICLES:
        words = words[1:]
    text = ' '.join(words)
    if text:
        return text
    # A title of only digits or punctuation has no words to compare. Its raw
    # cleaned form still separates it from a titled row and still merges it with
    # an identical copy.
    return ' '.join(str(value or '').split()).casefold()


def _clean(value, limit=400):
    text = strip_dot_leader(heading_text.clean_heading(value))
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text[:limit]


def _range_key(item):
    return (str(item.get('book_id') or ''), item.get('sheet_start'), item.get('sheet_end'))


def _sources_of(row):
    """Every locator a row or node carries, as one list of book and range items."""
    out = []
    for item in row.get('sources') or []:
        if isinstance(item, dict) and _range_key(item)[0]:
            out.append(dict(item))
    if not out:
        book = str(row.get('book_id') or '')
        start = row.get('sheet_start')
        end = row.get('sheet_end')
        if book and isinstance(start, int) and isinstance(end, int) and end >= start:
            out.append(dict(book_id=book, sheet_start=start, sheet_end=end,
                            printed_label=row.get('printed_label')))
    return out


def _merge_sources(existing, incoming):
    """Union two locator lists, one entry per book and sheet range."""
    kept = {}
    merged = []
    for item in list(existing or []) + list(incoming or []):
        if not isinstance(item, dict):
            continue
        key = _range_key(item)
        if not key[0]:
            continue
        anchor = kept.get(key)
        if anchor is None:
            entry = dict(item)
            kept[key] = entry
            merged.append(entry)
            continue
        for name, value in item.items():
            if value not in (None, '', []) and not anchor.get(name):
                anchor[name] = value
    return merged


def _row_parent(row):
    """The parent heading a row sits under, as a normalized title.

    A top level row has no parent heading: its own title is the chapter and it
    is not compared against another top level row's title through a borrowed
    parent. A child row is compared under its chapter title.
    """
    level = row.get('level')
    try:
        level = int(level)
    except (TypeError, ValueError):
        level = 1
    if level <= 1:
        return ''
    chapter = _clean(row.get('chapter_title'), 400)
    if not chapter or norm_title(chapter) == norm_title(row.get('title')):
        return ''
    return norm_title(chapter)


def row_key(row):
    """(subject part, parent topic, normalized title) for one TOC row.

    A row with no parent heading has no parent topic to merge under. Two books
    that each open with "Introduction" keep their own entry, because the two
    chapters are different pages of different books and the pinned rule is that
    a title alone does not make them the same chapter. Within one book the
    repeat still merges.
    """
    parent = _row_parent(row)
    key = (norm_title(row.get('part_title')), parent, norm_title(row.get('title')))
    if not parent:
        key = key + (str(row.get('book_id') or ''),)
    return key


def dedupe_rows(rows):
    """Merge duplicate TOC rows into one canonical row per key.

    Returns (rows, stats). The canonical row keeps its own identity and its
    first located book and range, and lists every merged locator in `sources`.
    A merged row whose copies carry a located range is COVERED; a key with no
    located copy stays GAP and does not gain a range.
    """
    kept = {}
    order = []
    stats = dict(input_rows=0, output_rows=0, merged_rows=0, groups=0)
    for row in rows or []:
        if not isinstance(row, dict):
            continue
        stats['input_rows'] += 1
        key = row_key(row)
        anchor = kept.get(key)
        if anchor is None:
            copy = dict(row)
            copy['sources'] = _merge_sources([], _sources_of(row))
            copy['merged_row_ids'] = []
            copy['merged_rows'] = 1
            kept[key] = copy
            order.append(copy)
            continue
        anchor['merged_row_ids'].append(str(row.get('id') or ''))
        anchor['sources'] = _merge_sources(anchor.get('sources'), _sources_of(row))
        anchor['merged_rows'] = int(anchor.get('merged_rows') or 1) + 1
        stats['merged_rows'] += 1
    for row in order:
        row.pop('merged_row_ids', None)
        sources = row.get('sources') or []
        if sources and row.get('status') != 'GAP':
            primary = sources[0]
            row['book_id'] = primary.get('book_id') or row.get('book_id')
            row['sheet_start'] = primary.get('sheet_start')
            row['sheet_end'] = primary.get('sheet_end')
            if primary.get('printed_label') is not None:
                row['printed_label'] = primary.get('printed_label')
            row['source_count'] = len(sources)
        elif row.get('status') != 'GAP':
            row['source_count'] = 0
    stats['output_rows'] = len(order)
    stats['groups'] = sum(1 for row in order if int(row.get('merged_rows') or 1) > 1)
    return order, stats


def _depth(node, by_id):
    """How many ancestors a node has, so parents are compared before children."""
    depth = 0
    seen = {str(node.get('id'))}
    cursor = str(node.get('parent_id') or '')
    while cursor and cursor in by_id and cursor not in seen and depth < 8:
        seen.add(cursor)
        depth += 1
        cursor = str(by_id[cursor].get('parent_id') or '')
    return depth


def _node_parent_key(node, by_id, resolved):
    parent_id = node.get('parent_id')
    if not parent_id:
        return ''
    parent = by_id.get(str(parent_id))
    if not parent:
        return ''
    parent_id = resolved.get(str(parent_id), str(parent_id))
    parent = by_id.get(parent_id) or parent
    return norm_title(parent.get('title'))


def dedupe_nodes(nodes):
    """Merge duplicate skeleton nodes and re-parent the children of the copies.

    Only source-derived nodes merge. Canonical scaffold topics, legacy
    references and AI drafts keep their own identity. Returns (nodes, stats).
    """
    by_id = {str(node.get('id') or ''): node for node in nodes or []
             if isinstance(node, dict) and node.get('id')}
    stats = dict(input_nodes=len(by_id), output_nodes=len(by_id), merged_nodes=0, reparented=0)
    resolved = {}
    kept = {}
    order = []
    # Parents first, so a child is compared under a parent that is already canonical.
    remaining = [node for node in (nodes or []) if isinstance(node, dict) and node.get('id')]
    for node in remaining:
        source = str(node.get('source') or '')
        if source in SKIP_SOURCES:
            order.append(node)
            continue
        parent_key = _node_parent_key(node, by_id, resolved)
        key = (parent_key, norm_title(node.get('title')), node.get('level'))
        if not parent_key:
            # Same rule as a TOC row: a top level node with no parent topic is
            # one chapter in one book, so it merges only with a repeat of itself
            # inside the same book. Document order is kept.
            key = key + (str(node.get('book_id') or ''),)
        anchor = kept.get(key)
        if anchor is None:
            kept[key] = node
            order.append(node)
            continue
        anchor['source_map'] = _merge_sources(anchor.get('source_map'), node.get('source_map'))
        if anchor['source_map']:
            anchor['status'] = 'COVERED'
        anchor['merged_nodes'] = int(anchor.get('merged_nodes') or 1) + 1
        resolved[str(node['id'])] = str(anchor['id'])
        stats['merged_nodes'] += 1
    for node in order:
        parent_id = str(node.get('parent_id') or '')
        if parent_id and parent_id in resolved:
            node['parent_id'] = resolved[parent_id]
            stats['reparented'] += 1
    stats['output_nodes'] = len(order)
    return order, stats
