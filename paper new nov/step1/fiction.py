"""Step 1 fiction framing for topics the evidence cannot support.

A topic whose chapters carry no real book and sheet range is not silently
promoted into a REAL segment. It is framed as FICTION instead: the segment
exists in the story so the reader sees the topic, but its provenance is
'FICTIONAL' and it carries no source_map, so it contributes nothing to coverage.

    proposals = fiction.propose_fictions(unframed, nodes, subject,
                                         start_order=len(segments) + 1)
    story = fiction.merge_story(story, proposals)
    story['fiction_refused'] = fiction.refused_fictions(unframed, nodes)
"""
from __future__ import annotations

try:
    from . import topic_spine
except ImportError:  # flat import when only step1 is on sys.path
    import topic_spine

FURTHER_TOPICS = 'Further topics'
FICTION_NOTE = 'No real book and sheet range supports this topic.'

# Expose topic_spine._topic_id so callers can compute stable topic ids.
_topic_id = topic_spine._topic_id


def propose_fictions(unframed, nodes, subject, start_order=1):
    """Build one FICTION segment per unframed topic.

    Each proposal copies the topic title and carries no source_map, so the
    coverage join credits it with zero units. The order continues after the
    last REAL segment.
    """
    proposals = []
    order = int(start_order or 1)
    for topic in (unframed or []):
        if not isinstance(topic, dict):
            continue
        title = str(topic.get('title') or '')
        if not title:
            continue
        proposals.append(dict(
            id='fic-' + str(order),
            order=order,
            part=FURTHER_TOPICS,
            title=title,
            beat='No real evidence supports this topic yet.',
            provenance='FICTIONAL',
            fiction_note=FICTION_NOTE,
            subjects=[subject],
            source_map=[],
            children=[],
        ))
        order += 1
    return proposals


def merge_story(story, proposals):
    """Append fiction proposals to the story's segment list."""
    if not isinstance(story, dict):
        story = dict(schema='step1.story.v1', subject='', segments=[],
                     unframed_topics=[])
    segments = story.get('segments') if isinstance(story.get('segments'), list) else []
    segments.extend(proposals)
    story['segments'] = segments
    return story


def refused_fictions(unframed, nodes):
    """Topics refused a fiction frame.

    Every unframed topic receives a FICTION segment, so nothing is refused here.
    Returned empty so the story records every unframed topic as framed.
    """
    return []


def summarize(story):
    """A small summary of a story: segment counts and subject."""
    if not isinstance(story, dict):
        return dict(segments=0, unframed_topics=0, fiction_segments=0,
                    subject='')
    segments = story.get('segments') if isinstance(story.get('segments'), list) else []
    unframed = story.get('unframed_topics') if isinstance(story.get('unframed_topics'), list) else []
    fiction_count = sum(1 for segment in segments
                        if str(segment.get('provenance') or '') == 'FICTION')
    return dict(segments=len(segments), unframed_topics=len(unframed),
                fiction_segments=fiction_count,
                subject=str(story.get('subject') or ''))


__all__ = ['propose_fictions', 'merge_story', 'refused_fictions', 'summarize']
