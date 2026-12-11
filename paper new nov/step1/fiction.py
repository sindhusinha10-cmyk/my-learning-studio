"""Fiction frames for the Step 1 story TOC, and the ledger that refuses them.

The story TOC may use invented language only in one segment title and one bridge
line, and only where no book in the library covers the topic at all. This module
proposes exactly that frame, and only after a ledger check of the skeleton shows
that the topic has no usable source range. A topic whose children already carry a
concrete book locator is refused, because it is not a real gap and a fictional
frame there would misstate what the library holds.

Nothing here writes coverage. A proposal keeps an empty source_map and its row
counters stay zero, so no fiction frame can be read as evidence. The fiction note
says in plain words that the title and the beat are written by the pipeline.

Inputs are caller data only: no file is read, no network or model is called, and
every return value is a fresh structure, so the same inputs always give the same
proposals.
"""
import re

DASHES = (chr(8211), chr(8212))
FICTIONAL = 'FICTIONAL'
DEFAULT_PART = 'Fiction frames'
TITLE_TEMPLATE = 'A frame without a source: {title}'
BEAT_TEMPLATE = ('No book in this library covers {title}; this frame is an invented '
                 'bridge and carries no coverage.')
FICTION_NOTE = ('Fictional frame. No source chapter exists in the library for this topic. '
                'The title and beat are written by the pipeline, not taken from a book. '
                'Nothing in this frame counts as coverage.')
SEGMENT_PREFIX = 'seg-f'


def _text(value, limit=400):
    """Single spaced text with no en dash or em dash, or an empty string."""
    text = ' '.join(str(value or '').split())
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text[:limit]


def _norm(value):
    return re.sub(r'[^a-z0-9]+', ' ', str(value or '').casefold()).strip()


def _sheet(value):
    """A 1-based sheet number, or None. A missing bound is never guessed."""
    if value is None or isinstance(value, bool):
        return None
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if number >= 1 else None


def _entry_locator(item):
    """One usable locator from a source map entry, or None.

    A usable locator names the book and says where inside it the passage sits: a
    forward sheet range, or a markdown reference. A label without either is not
    evidence.
    """
    if not isinstance(item, dict) or not item:
        return None
    book = _text(item.get('book_id'), 120)
    if not book:
        return None
    start = _sheet(item.get('sheet_start'))
    end = _sheet(item.get('sheet_end'))
    if start is not None and end is not None and end >= start:
        return dict(book_id=book, sheet_start=start, sheet_end=end)
    md_rel = _text(item.get('md_rel'), 300)
    if md_rel:
        return dict(book_id=book, md_rel=md_rel)
    return None


def usable_locators(row):
    """The real locators of one node, or an empty list.

    Extraction sometimes passes a source_map list and sometimes only the two
    sheet bounds, so the range is rebuilt from the bounds when the list is empty.
    """
    items = []
    raw = row.get('source_map')
    if isinstance(raw, list):
        for item in raw:
            locator = _entry_locator(item)
            if locator is not None:
                items.append(locator)
    if items:
        return items
    start = _sheet(row.get('sheet_start'))
    end = _sheet(row.get('sheet_end'))
    if start is None or end is None or end < start:
        return []
    return [dict(book_id=_text(row.get('book_id'), 120), sheet_start=start, sheet_end=end)]


def _nodes(skeleton_nodes):
    """Plain list of node dicts from a list or a full skeleton payload."""
    raw = skeleton_nodes.get('nodes') if isinstance(skeleton_nodes, dict) else skeleton_nodes
    if not isinstance(raw, (list, tuple)):
        return []
    return [node for node in raw if isinstance(node, dict)]


def _word_boundary_slug(title, max_len=64):
    raw = re.sub(r'[^a-z0-9]+', '-', _norm(title)).strip('-')
    if len(raw) <= max_len:
        return raw or 'unnamed'
    cut = raw[:max_len]
    if '-' in cut:
        cut = cut.rsplit('-', 1)[0]
    return cut.strip('-') or raw[:max_len]


def _topic_id(topic):
    identifier = _text(
        topic.get('id') or topic.get('slug') or topic.get('topic_id') or topic.get('node_id'),
        120,
    )
    if identifier:
        return identifier if identifier.startswith('topic-') else 'topic-' + identifier
    return 'topic-' + _word_boundary_slug(topic.get('title'))


def _topic_title(topic, identifier):
    return _text(topic.get('title') or topic.get('name') or identifier, 200) or identifier


def _ledger(topic_id, nodes):
    """Child row count and how many of those children carry a usable locator."""
    rows = [node for node in nodes if node.get('parent_id') == topic_id]
    evidenced = sum(1 for node in rows if usable_locators(node))
    return dict(topic_rows=len(rows), rows_with_evidence=evidenced, checked=True)


def _refusal(ledger):
    if ledger['rows_with_evidence'] > 0:
        return ('topic has %d child rows and %d of them carry a usable source '
                'locator; a real source exists, so a fictional frame is refused'
                % (ledger['topic_rows'], ledger['rows_with_evidence']))
    return ('parent topic itself carries a usable source locator; the gap is not real, '
            'so a fictional frame is refused')


def _walk(topics, skeleton_nodes):
    """Yield (topic, identifier, ledger, refused) in caller order, deduplicated."""
    nodes = _nodes(skeleton_nodes)
    seen = set()
    for topic in topics or []:
        if not isinstance(topic, dict):
            continue
        identifier = _topic_id(topic)
        if identifier in seen:
            continue
        seen.add(identifier)
        ledger = _ledger(identifier, nodes)
        refused = ledger['rows_with_evidence'] > 0 or bool(usable_locators(topic))
        yield topic, identifier, ledger, refused


def propose_fictions(unframed_topics, skeleton_nodes, subject, part=DEFAULT_PART,
                     start_order=1):
    """One FICTIONAL frame per unframed topic whose ledger shows no evidence.

    Orders start at start_order and count only accepted proposals, so the segment
    ids seg-f<order> stay unique and never collide with a real seg-<order> id.
    """
    try:
        order = int(start_order)
    except (TypeError, ValueError):
        order = 1
    if order < 1:
        order = 1
    part_text = _text(part, 200) or DEFAULT_PART
    subject_text = _text(subject, 80)
    proposals = []
    for topic, identifier, ledger, refused in _walk(unframed_topics, skeleton_nodes):
        if refused:
            continue
        title = TITLE_TEMPLATE.format(title=_topic_title(topic, identifier))
        beat = BEAT_TEMPLATE.format(title=_topic_title(topic, identifier))
        proposals.append(dict(
            segment_id=SEGMENT_PREFIX + str(order),
            order=order,
            part=part_text,
            topic_id=identifier,
            title=_text(title, 300),
            beat=_text(beat, 400),
            provenance=FICTIONAL,
            fiction_note=FICTION_NOTE,
            subjects=[subject_text],
            source_map=[],
            children=[],
            ledger=dict(ledger),
        ))
        order += 1
    return proposals


def refused_fictions(unframed_topics, skeleton_nodes):
    """Topics that carry evidence and therefore may never be framed as fiction."""
    refused = []
    for _topic, identifier, ledger, is_refused in _walk(unframed_topics, skeleton_nodes):
        if not is_refused:
            continue
        refused.append(dict(topic_id=identifier, reason=_refusal(ledger)))
    return refused


def merge_story(story, proposals):
    """Append proposals after the real segments, renumbered from the story length.

    The input story and the proposals are never mutated. After the real segments
    end, each appended frame takes the next order and the matching seg-f id.
    """
    base = dict(story or {})
    segments = [dict(segment) for segment in (base.get('segments') or [])
                if isinstance(segment, dict)]
    appended = []
    for proposal in proposals or []:
        if not isinstance(proposal, dict):
            continue
        frame = dict(proposal)
        frame['order'] = len(segments) + 1
        frame['segment_id'] = SEGMENT_PREFIX + str(frame['order'])
        frame['id'] = frame['segment_id']
        appended.append(frame)
        segments.append(frame)
    base['segments'] = segments
    return base


def summarize(story):
    """Segment totals by provenance. Fiction is counted, never credited."""
    segments = [segment for segment in ((story or {}).get('segments') or [])
                if isinstance(segment, dict)]
    counts = {'REAL': 0, 'MIXED': 0, 'FICTIONAL': 0}
    for segment in segments:
        provenance = str(segment.get('provenance') or '').strip().upper()
        if provenance in counts:
            counts[provenance] += 1
    return dict(segments=len(segments), real=counts['REAL'], mixed=counts['MIXED'],
                fictional=counts['FICTIONAL'])
