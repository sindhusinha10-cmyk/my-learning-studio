"""Canonical topic nodes derived from the extracted chapters themselves.

Step 1 needs a design spine: level 1 topics that name the learning goals, with the
real extracted chapters hanging under them as evidence. Two spines are visible on
this host and both are design, not source:

  - step1/canonical_topics.json, the Owner-visible organizational scaffold. Its
    status is DRAFT_ORGANIZATIONAL_SCAFFOLD_PENDING_OWNER_CONFIRMATION.
  - design/ai_toc_approval.json, the topic labels the factory pinned while it
    built the TOC. Administrative rows stay reference only.

Every deliverable topic of this subject becomes a node, so the reader-facing TOC
always shows the whole syllabus backlog. A topic starts as GAP with an empty
source_map and is promoted to COVERED only when a claimed child contributes a
concrete book and sheet range. A topic that no chapter can support also gets a
NO_SOURCE_CHAPTER design request, so the missing evidence is visible instead of
silently inflating or deflating a percentage. A chapter belongs to one topic: the
scaffold is tried first so the Owner-visible spine stays stable, and chapters
that nothing claims stay top level rows rather than being hidden. A topic copies
the concrete book and sheet ranges of its own children, so nothing is restated
from another edition. Locators come from the child row itself (a source_map list
or the sheet_start and sheet_end bounds); a row missing a bound contributes
nothing and no range is ever invented.

Pins and the scaffold are design evidence, not acceptance. The Owner gate stays
PENDING_M4_REVIEW and is_accepted_toc stays false.
"""
import json
import re
from pathlib import Path

try:
    from . import legibility
except ImportError:  # flat import when only step1 is on sys.path
    import legibility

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
ADMIN_WORDS = frozenset(('admin', 'administrative', 'draft', 'drafts', 'scratch',
                          'todo', 'unassigned', 'placeholder', 'note', 'notes',
                          'list', 'item', 'items', 'content', 'contents'))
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
# One scaffold per subject. Using the polity scaffold for every subject put 20
# polity topics at the head of the economy and modern-history skeletons, so their
# chapters were rolled up under topics from another subject. A subject without a
# scaffold file of its own gets no scaffold, and its chapters stay top level.
SCAFFOLD_FILES = {'polity': 'canonical_topics.json',
                  'modern-history': 'canonical_topics.modern-history.json',
                  'economy': 'canonical_topics.economy.json',
                  'geography': 'canonical_topics.geography.json',
                  'science': 'canonical_topics.science.json'}
PIN_FILE = Path('design') / 'ai_toc_approval.json'
MIN_SHARED_TOKENS = 1
# A topic that names a geographic scope can only be evidenced by a chapter that
# names the same scope. Without this, "Madhya Pradesh Economy and Development"
# was marked COVERED by an all-India chapter called "Development of Education"
# because the single shared word was enough; the corpus holds no Madhya Pradesh
# book, so those topics are honestly GAP.
SCOPE_GROUPS = (frozenset(('madhya', 'pradesh')),)


def _norm(value):
    return re.sub(r'[^a-z0-9]+', ' ', str(value or '').casefold()).strip()


def subtopic_tokens(topic):
    """The extra words a declared topic names as its own parts.

    A syllabus topic is often a container whose name shares no word with the
    chapters that evidence it. 'State Executive' is the clearest case: the
    library holds Governor, Chief Minister and Council of Ministers chapters,
    and none of those headings contains the word 'executive', so the topic was
    reported as an empty gap and a fictional frame was proposed for it.

    A scaffold row may therefore list its own part names in `subtopics`. Those
    words are design vocabulary, exactly like the topic title, and they are used
    only to decide which chapter belongs to which topic. They are never copied
    into a source map, never counted as evidence and never turn a topic COVERED
    on their own: the topic still needs a child that carries a real book and
    sheet range.
    """
    tokens = set()
    if isinstance(topic, dict):
        for field in ('subtopics', 'aliases', 'keywords'):
            for row in topic.get(field) or []:
                if isinstance(row, str):
                    tokens |= specific_tokens(row)
    return tokens


def topic_match_tokens(topic):
    """Every word that can attach a chapter to this topic."""
    return specific_tokens(topic.get('title')) | subtopic_tokens(topic)


def specific_tokens(title):
    """Lower case word tokens that can actually evidence a topic."""
    return {token for token in _norm(title).split()
            if len(token) >= 3 and token not in STOP_TOKENS}


def shared_specific(left, right):
    return specific_tokens(left) & specific_tokens(right)


def scope_satisfied(topic_tokens, chapter_tokens):
    """True unless the topic names a scope the chapter does not share."""
    for group in SCOPE_GROUPS:
        if group <= topic_tokens and not group <= chapter_tokens:
            return False
    return True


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


def _load_subtopics_map(root=None):
    """Title -> subtopics mapping from the canonical topics scaffold.

    Declared topic rows passed to derive_topic_spine may omit `subtopics`
    (the test scaffold strips them). This helper reloads the scaffold file
    so container topics such as 'State Executive' can still claim their part
    chapters ('Governor', 'Chief Minister', ...) through subtopic tokens.
    """
    base = Path(root) if root is not None else MODULE_DIR
    path = None
    for candidate in (base / 'step1' / 'canonical_topics.json', base / 'canonical_topics.json'):
        if candidate.is_file():
            path = candidate
            break
    if path is None:
        return {}
    data = _read_json(path)
    if not isinstance(data, dict):
        return {}
    result = {}
    for topic in data.get('topics') or []:
        if isinstance(topic, dict) and topic.get('title'):
            result[topic['title']] = topic.get('subtopics') or []
    return result


def scaffold_path(subject=None, root=None):
    """The scaffold file for one subject, or None when it declares none.

    Only the subject's own file is read. Falling back to another subject's
    scaffold is what put polity topics into the economy and history spines.
    """
    key = str(subject or '').strip().casefold()
    # No subject given keeps the original default: the polity scaffold file that
    # load_design_topics has always read from this directory.
    name = SCAFFOLD_FILES.get(key) if key else SCAFFOLD.name
    if not name:
        return None
    base = Path(root) if root is not None else MODULE_DIR
    for candidate in (base / 'step1' / name, base / name):
        if candidate.is_file():
            return candidate
    return base / 'step1' / name if (base / 'step1').is_dir() else base / name


def load_design_topics(root, subject=None):
    """Every declared topic label visible on this host, scaffold first."""
    root = Path(root)
    declared = []
    seen = set()

    path = scaffold_path(subject, root)
    scaffold = _read_json(path) if path is not None else {}
    scaffold = scaffold if isinstance(scaffold, dict) else {}
    scaffold_status = str(scaffold.get('status') or '')
    for row in scaffold.get('topics') or []:
        if not isinstance(row, dict):
            continue
        title = _clean(row.get('title'))
        if not title or _norm(title) in seen:
            continue
        seen.add(_norm(title))
        declared.append(dict(title=title, id=_clean(row.get('id') or row.get('slug'), 80),
                             kind=_clean(row.get('kind'), 60),
                             family=_clean(row.get('family'), 40),
                             subtopics=[_clean(item, 120) for item in row.get('subtopics') or []
                                        if isinstance(item, str) and _clean(item, 120)],
                             aliases=[_clean(item, 120) for item in row.get('aliases') or []
                                      if isinstance(item, str) and _clean(item, 120)],
                             keywords=[_clean(item, 120) for item in row.get('keywords') or []
                                       if isinstance(item, str) and _clean(item, 120)],
                             approval=scaffold_status,
                             evidence_file=path.as_posix() if path is not None else '',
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


def is_administrative(topic):
    """True only for a row that declares an admin kind or names nothing else.

    A real syllabus topic such as 'British Policies and Administrative Structure'
    contains administrative vocabulary but is a teaching topic, so the bare word
    list is not enough on its own.
    """
    if _norm(topic.get('kind')) in ADMIN_KINDS:
        return True
    tokens = specific_tokens(topic.get('title'))
    return bool(tokens) and tokens <= ADMIN_WORDS


def split_design_topics(declared):
    """Split declared topics into (this subject, other subject, administrative).

    A foreign family is only recognised when the row declares it: a missing
    family is not evidence that another subject owns the topic, and the
    Owner-visible scaffold is this subject's own syllabus list.
    """
    here, foreign, admin = [], [], []
    for topic in declared:
        words = set(_norm(topic.get('title')).split())
        if is_administrative(topic):
            admin.append(topic)
            continue
        family = _norm(topic.get('family'))
        if family and any(token in words for token in _foreign_tokens(family)):
            foreign.append(topic)
        else:
            here.append(topic)
    return here, foreign, admin


def _foreign_tokens(family):
    """Vocabulary of the foreign family the row actually names, if any."""
    for group in FOREIGN_FAMILIES:
        if family and family in group:
            return set(group)
    return set()


def _sheet_value(value):
    """A 1-based sheet number, or None. Never guesses a missing bound."""
    if value is None or isinstance(value, bool):
        return None
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if number >= 1 else None


def chapter_source_map(chapter):
    """The real locators of one chapter row, or an empty list.

    Extraction passes rows with separate sheet_start and sheet_end fields and no
    source_map list, so the range is rebuilt from those two bounds. A row that is
    missing a bound, or whose range runs backwards, contributes nothing.
    """
    items = []
    for item in chapter.get('source_map') or []:
        if isinstance(item, dict) and item:
            items.append(dict(item))
    if items:
        return items
    start = _sheet_value(chapter.get('sheet_start'))
    end = _sheet_value(chapter.get('sheet_end'))
    if start is None or end is None or end < start:
        return []
    return [dict(book_id=_clean(chapter.get('book_id'), 120), sheet_start=start, sheet_end=end)]


def _topic_id(topic, used=None):
    """Stable identifier for one declared topic.

    `topic` may be a bare title string (backward compatibility) or a full topic
    dict. When it is a dict, an explicit `id` field wins, so a scaffold row such
    as 'Formation, Reorganisation and Cultural Heritage of Madhya Pradesh' keeps
    its declared id 'topic-mp-formation-reorganisation-cultural-heritage'
    instead of a truncated 48-character slug. Otherwise the title is slugged,
    deduplicated against `used`, and truncated to 48 characters.
    """
    if used is None:
        used = set()
    if isinstance(topic, str):
        explicit_id = ''
        title = topic
    else:
        explicit_id = str(topic.get('id') or '').strip()
        title = topic.get('title') or ''
    raw_explicit = str(explicit_id or '').strip()
    if raw_explicit:
        base = raw_explicit if raw_explicit.startswith('topic-') else ('topic-' + raw_explicit)
    else:
        raw = re.sub(r'[^a-z0-9]+', '-', str(title or '').casefold()).strip('-')
        if len(raw) <= 48:
            slug = raw
        else:
            cut = raw[:48]
            slug = (cut.rsplit('-', 1)[0] if '-' in cut else cut).strip('-') or cut
        base = 'topic-' + (slug or 'unnamed')
    identifier = base
    suffix = 2
    while identifier in used:
        identifier = base + '-' + str(suffix)
        suffix += 1
    used.add(identifier)
    return identifier


def _design_request(topic):
    return dict(title=topic['title'], kind='NO_SOURCE_CHAPTER',
                evidence_file=topic.get('evidence_file') or '',
                approval=topic.get('approval') or '',
                requested='Find or build a source chapter for this topic.')


def derive_topic_spine(chapters, declared=None, root=None, subject=None):
    """Roll extracted chapters up under declared topic labels.

    Every declared topic of this subject becomes a level 1 node. It starts as GAP
    with an empty source_map and becomes COVERED only when a claimed child brings
    a concrete book and sheet range, so a topic is never empty in the TOC and is
    never marked covered without evidence.

    chapters: iterable of dicts with title, book_id and either source_map or
    sheet_start and sheet_end. The mapping is written back onto those dicts as
    parent_id and level.
    """
    if declared is None:
        declared = load_design_topics(root or Path('.'), subject=subject)
    here, foreign, admin = split_design_topics(declared)
    chapters = [chapter for chapter in chapters if isinstance(chapter, dict)]
    # A-007: a chapter whose heading a reader cannot read is not a chapter. It is
    # dropped from the spine before any topic can claim it, so a topic can never
    # be promoted to COVERED on the strength of an unreadable heading.
    chapters = [chapter for chapter in chapters
                if not legibility.is_unlegible(chapter.get('title'))]

    topics = []
    topic_design = []
    requests = []
    used_ids = set()
    subtopics_map = _load_subtopics_map(root)
    for topic in here:
        if not topic.get('subtopics'):
            topic['subtopics'] = subtopics_map.get(topic['title'], [])
        identifier = _topic_id(topic, used_ids)
        node = dict(id=identifier, parent_id=None, level=1, title=topic['title'],
                    order=len(topics), book_id='', source_map=[], status='GAP',
                    source='derived_topic', kind='CANONICAL_TOPIC',
                    design_pins=[dict(title=topic['title'],
                                      subtopics=list(topic.get('subtopics') or []),
                                      approval=topic.get('approval') or '',
                                      evidence_file=topic.get('evidence_file') or '',
                                      proposal_id=topic.get('proposal_id') or '',
                                      origin=topic.get('origin') or '')])
        topics.append(node)
        topic_design.append(topic)

    # One global pass over every (topic, chapter) pair that shares a specific
    # token, ranked by how many tokens are shared. Walking the topics in declared
    # order instead let an early topic with a single weak token take a chapter a
    # later topic matched on several tokens, and that stronger topic was then
    # reported as a gap. The ranking breaks ties by declared topic order and then
    # by chapter position, so the same inputs always give the same spine.
    #
    # A topic matches on its own title words and on the part names the scaffold
    # declares for it, so a container topic such as 'State Executive' can claim
    # the Governor and Chief Minister chapters that evidence it.
    candidates = []
    for topic_index, topic in enumerate(topic_design):
        tokens = topic_match_tokens(topic)
        for position, chapter in enumerate(chapters):
            chapter_tokens = specific_tokens(chapter.get('title'))
            if not scope_satisfied(tokens, chapter_tokens):
                continue
            shared_count = len(tokens & chapter_tokens)
            if shared_count >= MIN_SHARED_TOKENS:
                candidates.append((shared_count, topic_index, position))
    candidates.sort(key=lambda row: (-row[0], row[1], row[2]))

    owner = {}
    for _shared_count, topic_index, position in candidates:
        if position in owner:
            continue
        owner[position] = topics[topic_index]['id']

    children = {node['id']: [] for node in topics}
    for position, chapter in enumerate(chapters):
        identifier = owner.get(position)
        if identifier is not None:
            children[identifier].append(chapter)

    unassigned = []
    for position, chapter in enumerate(chapters):
        identifier = owner.get(position)
        if identifier is None:
            unassigned.append(chapter)
            continue
        chapter['parent_id'] = identifier
        chapter['level'] = 2
        chapter['spine'] = 'derived_topic'

    for node, topic in zip(topics, topic_design):
        members = children[node['id']]
        for chapter in members:
            for item in chapter_source_map(chapter):
                if item not in node['source_map']:
                    node['source_map'].append(item)
        if node['source_map']:
            node['status'] = 'COVERED'
        if not members:
            requests.append(_design_request(topic))

    return dict(schema_version=SCHEMA_VERSION, topics=topics, children=children,
                unassigned=unassigned, design_requests=requests,
                declared_total=len(declared), declared_this_subject=len(here),
                declared_foreign_subject=len(foreign), declared_administrative=len(admin))
