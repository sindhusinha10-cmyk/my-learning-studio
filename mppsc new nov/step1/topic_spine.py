"""Canonical topic nodes derived from the extracted chapters themselves.

Step 1 needs a design spine: level 1 topics that name the learning goals, with the
real extracted chapters hanging under them as evidence. Two spines are visible on
this host and both are design, not source:

  - step1/canonical_topics.json, the Owner-visible organizational scaffold. Its
    status is DRAFT_ORGANIZATIONAL_SCAFFOLD_PENDING_OWNER_CONFIRMATION.
  - design/ai_toc_approval.json, the topic labels the factory pinned while it
    built the TOC. Administrative rows stay reference only.

A pinned topic is kept as a node only when it is a deliverable topic of this
subject and at least one real extracted chapter shares a specific title token
with it. A topic that no chapter can support is reported as a design request and
never becomes a node, so the backlog is visible instead of silently inflating or
deflating a percentage. A chapter belongs to one topic: the scaffold is tried
first so the Owner-visible spine stays stable, and chapters that nothing claims
stay top level rows rather than being hidden. A topic copies the concrete book
and sheet ranges of its own children, so nothing is restated from another edition.

Pins and the scaffold are design evidence, not acceptance. The Owner gate stays
PENDING_M4_REVIEW and is_accepted_toc stays false.
"""
import json
import re
from pathlib import Path

SCHEMA_VERSION = 'step1.topic_spine.v1'
DASHES = (chr(8211), chr(8212))

# Words too generic to evidence a topic on their own, plus the vocabulary that
# appears in nearly every chapter title of this corpus.
STOP_TOKENS = frozenset((
    'the', 'and', 'for', 'with', 'from', 'into', 'onto', 'upon', 'that', 'this',
    'these', 'those', 'were', 'been', 'being', 'over', 'under', 'after', 'before',
    'during', 'since', 'when', 'where', 'which', 'what', 'how', 'why', 'than',
    'then', 'not', 'but', 'all', 'any', 'each', 'one', 'two', 'his', 'her',
    'our', 'their', 'there', 'here', 'about', 'above', 'below', 'through',
    'between', 'while', 'because', 'against', 'toward', 'towards', 'across',
    'along', 'among', 'per', 'via', 'also', 'only', 'india', 'indian',
    'min', 'max', 'part', 'chapter', 'misc', 'miscellaneous', 'general',
    'features', 'aspects', 'introduction', 'overview', 'basics',
))
ADMIN_KINDS = frozenset(('admin', 'administrative', 'draft', 'scratch', 'todo',
                          'misc', 'unassigned', 'placeholder'))
ADMIN_WORDS = frozenset(('admin', 'administrative', 'draft', 'scratch', 'todo',
                          'unassigned', 'placeholder'))
# Topic families owned by another subject. Their pins are ordinary design
# requests, not part of this subject's spine.
FOREIGN_FAMILIES = (
    ('polity', 'administration', 'constitution', 'governance', 'budget', 'panchayat',
     'legislature', 'judiciary', 'bureaucracy'),
    ('economy', 'economic', 'gdp', 'fiscal', 'monetary', 'banking', 'taxation',
     'agriculture', 'industry', 'infrastructure', 'scheme', 'schemes', 'budget'),
    ('geography', 'monsoon', 'rivers', 'climate', 'soil', 'forest', 'rainfall',
     'minerals', 'topography'),
)
MODULE_DIR = Path(__file__).resolve().parent
SCAFFOLD = MODULE_DIR / 'canonical_topics.json'
PIN_FILE = Path('design') / 'ai_toc_approval.json'
MIN_SHARED_TOKENS = 1


def _norm(value):
    return re.sub(r'[^a-z0-9]+', ' ', str(value or '').casefold()).strip()


def specific_tokens(title):
    """Lower case word tokens that can actually evidence a topic."""
    return {token for token in _norm(title).split()
            if len(token) >= 3 and token not in STOP_TOKENS}


def shared_specific(left, right):
    return specific_tokens(left) & specific_tokens(right)


def _clean(value, limit=400):
    text = ' '.join(str(value or '').split())
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text[:limit]


def _read_json(path):
    try:
        with Path(path).open('r', encoding='utf-8-sig') as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return None


def load_design_topics(root):
    """Every declared topic label visible on this host, scaffold first."""
    root = Path(root)
    declared = []
    seen = set()

    scaffold = _read_json(root / SCAFFOLD) or {}
    scaffold_status = str(scaffold.get('status') or '')
    for row in scaffold.get('topics') or []:
        if not isinstance(row, dict):
            continue
        title = _clean(row.get('title'))
        if not title or _norm(title) in seen:
            continue
        seen.add(_norm(title))
        declared.append(dict(title=title, kind=_clean(row.get('kind'), 60),
                             family=_clean(row.get('family'), 40),
                             approval=scaffold_status, evidence_file=SCAFFOLD.as_posix(),
                             proposal_id='', origin='scaffold'))

    pins = _read_json(root / PIN_FILE) or _read_json(MODULE_DIR.parent / PIN_FILE) or {}
    approval = str(pins.get('approval_by') or '')
    for row in pins.get('approvals') or []:
        if not isinstance(row, dict):
            continue
        title = _clean(row.get('title') or row.get('chapter'))
        if not title or _norm(title) in seen:
            continue
        seen.add(_norm(title))
        declared.append(dict(title=title, kind=_clean(row.get('kind'), 60),
                             family=_clean(row.get('family'), 40),
                             approval=approval, evidence_file=PIN_FILE.as_posix(),
                             proposal_id=_clean(row.get('id'), 80), origin='pin'))
    return declared


def split_design_topics(declared):
    """Split declared topics into (this subject, other subject, administrative)."""
    here, foreign, admin = [], [], []
    for topic in declared:
        words = set(_norm(topic.get('title')).split())
        if _norm(topic.get('kind')) in ADMIN_KINDS or (words & ADMIN_WORDS):
            admin.append(topic)
            continue
        family = _norm(topic.get('family'))
        if any(token in words for token in _foreign_tokens(family)):
            foreign.append(topic)
        else:
            here.append(topic)
    return here, foreign, admin


def _foreign_tokens(family):
    for group in FOREIGN_FAMILIES:
        if family and family in group:
            return set(group)
    out = set()
    for group in FOREIGN_FAMILIES:
        out |= set(group)
    return out


def derive_topic_spine(chapters, declared=None, root=None):
    """Roll extracted chapters up under declared topic labels.

    chapters: iterable of dicts with title, book_id and source_map. The mapping is
    written back onto those dicts as parent_id and level.
    """
    if declared is None:
        declared = load_design_topics(root or Path('.'))
    here, foreign, admin = split_design_topics(declared)
    chapters = [chapter for chapter in chapters if isinstance(chapter, dict)]

    owner = {}
    topics = []
    children = {}
    requests = []
    for index, topic in enumerate(here):
        tokens = specific_tokens(topic['title'])
        matches = []
        for position, chapter in enumerate(chapters):
            shared = tokens & specific_tokens(chapter.get('title'))
            if shared:
                matches.append((len(shared), -position, position))
        if not matches:
            requests.append(dict(title=topic['title'], kind='NO_SOURCE_CHAPTER',
                                  evidence_file=topic.get('evidence_file') or '',
                                  approval=topic.get('approval') or '',
                                  requested='Find or build a source chapter for this topic.'))
            continue
        matches.sort(key=lambda row: (-row[0], row[1]))
        identifier = 'topic-' + re.sub(r'[^a-z0-9]+', '-', topic['title'].casefold()).strip('-')[:48]
        node = dict(id=identifier, parent_id=None, level=1, title=topic['title'],
                    order=len(topics), book_id='', source_map=[], status='GAP',
                    source='derived_topic', kind='CANONICAL_TOPIC',
                    design_pins=[dict(title=topic['title'],
                                      approval=topic.get('approval') or '',
                                      evidence_file=topic.get('evidence_file') or '',
                                      proposal_id=topic.get('proposal_id') or '',
                                      origin=topic.get('origin') or '')])
        topics.append(node)
        children[identifier] = []
        for _score, _negative_position, position in matches:
            if position in owner:
                continue
            owner[position] = identifier
            children[identifier].append(chapters[position])

    unassigned = []
    for position, chapter in enumerate(chapters):
        identifier = owner.get(position)
        if identifier is None:
            unassigned.append(chapter)
            continue
        chapter['parent_id'] = identifier
        chapter['level'] = 2
        chapter['spine'] = 'derived_topic'

    by_id = {node['id']: node for node in topics}
    for identifier, members in children.items():
        node = by_id[identifier]
        for chapter in members:
            for item in chapter.get('source_map') or []:
                if item not in node['source_map']:
                    node['source_map'].append(item)
        if node['source_map']:
            node['status'] = 'COVERED'

    return dict(schema_version=SCHEMA_VERSION, topics=topics, children=children,
                unassigned=unassigned, design_requests=requests,
                declared_total=len(declared), declared_this_subject=len(here),
                declared_foreign_subject=len(foreign), declared_administrative=len(admin))
