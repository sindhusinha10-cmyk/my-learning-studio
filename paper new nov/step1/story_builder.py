"""Step 1 storytelling table of contents, built only from traced evidence.

The reader meets a subject as a story: named parts, and one segment per topic of
the spine that the extraction can actually support. This module owns the REAL
lane only. It never invents a title, a beat, a part, a range or a chapter. A
segment exists because a topic node ("topic-...") has at least one child node
whose source map names a concrete book and sheet range, and the segment copies
that evidence. The segment title is the topic title itself.

A topic with no supported child is not silently dropped and not faked into a
REAL segment. It is returned in unframed_topics, so a separate fiction module
can decide how to frame it. Nothing here may borrow that module's text.

Parts and beats are design text, so they live here as constants rather than
being generated. A caller passes them in, which keeps the builder a pure
function of its arguments and keeps every string a human wrote auditable:

    story = build_story(nodes, 'polity',
                        parts=part_map('polity'), beats=beat_map('polity'))

When parts is None every segment lands in FURTHER_TOPICS. When a topic has no
beat, the beat is a deterministic factual sentence counting the distinct books
behind the merged source map, so a fallback line never claims anything the
evidence does not show.
"""

SCHEMA_VERSION = 'step1.story.v1'
TOPIC_PREFIX = 'topic-'
FURTHER_TOPICS = 'Further topics'
FALLBACK_BEAT = 'Chapters from {n} book(s) support this topic.'
LOCATOR_FIELDS = ('book_id', 'sheet_start', 'sheet_end')
DASHES = (chr(8211), chr(8212))

# Part declarations, keyed by subject. The topic titles are the canonical
# scaffold labels, spelled exactly, because a part that misspells a topic would
# quietly send that topic to Further topics. economy declares no parts, so a
# story built for it keeps every segment in FURTHER_TOPICS.
PART_MAPS = {
    'polity': [
        {'title': 'Part I The foundations', 'topics': [
            'Historical Background and Making of the Constitution',
            'Preamble',
            'Salient Features of the Constitution',
            'Amendment of the Constitution',
            'Basic Structure Doctrine',
        ]},
        {'title': 'Part II Rights and duties', 'topics': [
            'Fundamental Rights',
            'Directive Principles of State Policy',
            'Fundamental Duties',
        ]},
        {'title': 'Part III Union and state government', 'topics': [
            'Union Executive',
            'State Executive',
            'Parliament',
            'State Legislature',
            'Supreme Court and Judiciary',
        ]},
        {'title': 'Part IV Federalism and local government', 'topics': [
            'Centre-State Relations',
            'Emergency Provisions',
            'Local Self-Government',
            'Special Provisions and Scheduled Areas',
        ]},
        {'title': 'Part V Elections, bodies and language', 'topics': [
            'Constitutional Bodies',
            'Elections and Political Parties',
            'Official Language and Constitutional Schedules',
        ]},
    ],
    # The labels are the topic titles of step1/syllabus/modern-history.json, in
    # the same order, so a segment's part is always one named part of this story.
    'modern-history': [
        {'title': 'Part I Company rule: origins and expansion', 'topics': [
            'Arrival of the European Powers and the East India Company',
            'From Commerce to Territorial Power',
            'Wars, Treaties, Alliances and Annexations',
        ]},
        {'title': 'Part II The colonial economy', 'topics': [
            'Land Revenue Systems and the Countryside',
            'Trade, Industry and the Drain of Wealth',
            'Famines and Rural Crisis',
            'Caste, Women and Social Legislation',
        ]},
        {'title': 'Part III Reform movements, the revolt and the Raj', 'topics': [
            'Religious, Social and Educational Reform',
            'The Revolt of 1857',
            'The British Raj after 1858',
        ]},
        {'title': 'Part IV Nationalism, revolution and the constitution', 'topics': [
            'The Rise of Indian Nationalism',
            'Constitutional Development from the Regulating Act to 1935',
            'Revolutionary Nationalism',
            'Communalism, Separate Electorates and the Demand for Pakistan',
        ]},
        {'title': 'Part V The Gandhian era and the ending of colonial rule', 'topics': [
            'Gandhi, Non-Cooperation and Civil Disobedience',
            'The 1930s: Provinces, Parties and Politics',
            'The Second World War and Quit India',
            'Independence and Partition',
        ]},
        {'title': 'Part VI Madhya Pradesh and the region', 'topics': [
            'Central India under Colonial Rule',
            'Tribal and Peasant Movements in the Region',
            'Madhya Pradesh in the Freedom Struggle',
            'Formation, Reorganisation and Cultural Heritage of Madhya Pradesh',
        ]},
        {'title': 'Part VII After 1947: consolidation and the recent period', 'topics': [
            'Nation Building after Independence',
        ]},
    ],
    'economy': [],
}

# One short factual beat per topic, under 140 characters, describing what the
# topic actually teaches. No fiction, no dialogue, no dialogue-like quotes and
# no numbers this module cannot support from the traced chapters.
BEAT_MAPS = {
    'polity': {
        'Historical Background and Making of the Constitution':
            'Company rule, Crown rule and the Constituent Assembly that wrote the Constitution.',
        'Preamble':
            'The opening statement of aims, naming the source of authority and the goals of the text.',
        'Salient Features of the Constitution':
            'What marks this Constitution out: a written federal text with parliamentary government.',
        'Amendment of the Constitution':
            'Article 368 sets the amendment procedures, and the routes differ in the majority required.',
        'Basic Structure Doctrine':
            'The doctrine that Parliament may amend the Constitution but cannot destroy its essentials.',
        'Fundamental Rights':
            'Part III guarantees rights a court can enforce, with remedies that reach the Supreme Court.',
        'Directive Principles of State Policy':
            'Part IV sets goals for government policy, which courts cannot enforce as individual rights.',
        'Fundamental Duties':
            'Part IVA lists the duties of citizens, added by amendment on a review committee report.',
        'Union Executive':
            'The President, the Council of Ministers and the Prime Minister, answerable to Parliament.',
        'State Executive':
            'The Governor, the Chief Minister and the state ministers, mirroring the Union arrangement.',
        'Parliament':
            'Lok Sabha, Rajya Sabha, law making, the budget and the committees that scrutinise spending.',
        'State Legislature':
            'State assemblies and councils, their composition, law making powers and the Governor role.',
        'Supreme Court and Judiciary':
            'The Supreme Court and High Courts, how judges are appointed and the writs they issue.',
        'Centre-State Relations':
            'Legislative, administrative and financial relations between the Union and the states.',
        'Emergency Provisions':
            'National, state and financial emergency: the grounds, the procedure and the effects.',
        'Local Self-Government':
            'Panchayats and municipal bodies, their elected tiers, functions and state finance commissions.',
        'Constitutional Bodies':
            'The Election Commission, Comptroller and Auditor General, Public Service Commissions and peers.',
        'Elections and Political Parties':
            'How elections are run, what the Election Commission does and how parties contest power.',
        'Official Language and Constitutional Schedules':
            'Language provisions, and the schedules that list states, powers and recognised languages.',
        'Special Provisions and Scheduled Areas':
            'Special provisions for scheduled areas and certain states, and their administration.',
    },
    'modern-history': {
        'Advent of Europeans and British Expansion':
            'European trading companies arrive, and the English Company wins the battles that open India.',
        'British Policies and Administrative Structure':
            'Revenue settlements, the civil service, the army and the courts that upheld colonial rule.',
        'Socio-Religious Reform Movements':
            'Reformers and associations argue over caste, womens education, widow remarriage and worship.',
        'Revolt of 1857 and Its Aftermath':
            'The uprising of sepoys and civilians, its suppression and the transfer to Crown rule.',
        'Growth of Nationalism and Early Congress':
            'Educated classes form associations, and the Congress begins with moderate petitions.',
        'Extremist Phase and Swadeshi Movement':
            'Leaders move beyond petition: boycott of foreign cloth, the Swadeshi call and the Surat split.',
        'Gandhian Phase: Non-Cooperation Movement':
            'Gandhi turns the Congress to mass action, and the movement is withdrawn after Chauri Chaura.',
        'Gandhian Phase: Civil Disobedience Movement':
            'The salt march opens civil disobedience, with no-tax campaigns and negotiated pacts.',
        'Revolutionary Movements':
            'Underground groups and armed actions against officials, in India and among emigrants abroad.',
        'World War II and Quit India Movement':
            'War measures, ministries resigning, and the Quit India resolution answered with arrests.',
        'Partition and Independence':
            'Transfer of power talks, the mission and plan that set the date, partition and independence.',
        'Post-Independence Consolidation and Reorganisation':
            'Integration of princely states, linguistic reorganisation and the early tasks of the republic.',
    },
}


def part_map(subject):
    """The declared parts for a subject, or an empty list when none are written."""
    rows = PART_MAPS.get(_subject_key(subject)) or []
    return [dict(title=row['title'], topics=list(row['topics'])) for row in rows]


def beat_map(subject):
    """The written beats for a subject, or an empty dict when none are written."""
    return dict(BEAT_MAPS.get(_subject_key(subject)) or {})


def _subject_key(subject):
    return _key(subject)


def _key(value):
    """Whitespace and case insensitive comparison key, used only for lookups."""
    return ' '.join(str(value or '').split()).casefold()


def _clean(value, limit=400):
    text = ' '.join(str(value or '').split())
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text[:limit]


def _sheet_value(value):
    """A 1-based sheet number, or None. Never guesses a missing bound."""
    if value is None or isinstance(value, bool):
        return None
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if number >= 1 else None


def _locator(item):
    """One (book_id, sheet_start, sheet_end) locator, or None.

    A locator without a book, without a bound, or with a backwards range cannot
    point a reader at a sheet, so it is refused rather than repaired.
    """
    if not isinstance(item, dict) or not item:
        return None
    book_id = _clean(item.get('book_id'), 120)
    start = _sheet_value(item.get('sheet_start'))
    end = _sheet_value(item.get('sheet_end'))
    if not book_id or start is None or end is None or end < start:
        return None
    return dict(book_id=book_id, sheet_start=start, sheet_end=end)


def child_source_map(node):
    """The real sheet ranges of one child node, or an empty list.

    Extraction passes some rows with a source_map list and others with separate
    sheet_start and sheet_end fields, so both shapes are read. Every returned
    item carries exactly book_id, sheet_start and sheet_end: the story shape
    does not restate printed labels or file paths it did not verify.
    """
    if not isinstance(node, dict):
        return []
    found = []
    for item in node.get('source_map') or []:
        locator = _locator(item)
        if locator is not None and locator not in found:
            found.append(locator)
    if found:
        return found
    locator = _locator(dict(book_id=node.get('book_id'),
                            sheet_start=node.get('sheet_start'),
                            sheet_end=node.get('sheet_end')))
    return [locator] if locator is not None else []


def _merge_source_maps(maps):
    """Union of locators, deduplicated and ordered by book then first sheet."""
    merged = {}
    for items in maps:
        for item in items:
            identity = (item['book_id'], item['sheet_start'], item['sheet_end'])
            merged.setdefault(identity, dict(item))
    ordered = [merged[key] for key in sorted(merged)]
    return [dict(book_id=item['book_id'], sheet_start=item['sheet_start'],
                 sheet_end=item['sheet_end']) for item in ordered]


def _part_lookup(parts):
    """Topic key to part title, from a list of part rows or a title->topics map."""
    if not parts:
        return {}
    if isinstance(parts, dict):
        rows = [dict(title=name, topics=list(titles or ()))
                for name, titles in parts.items()]
    elif isinstance(parts, (list, tuple)):
        rows = [row for row in parts if isinstance(row, dict)]
    else:
        rows = []
    lookup = {}
    for row in rows:
        name = _clean(row.get('title'), 160)
        if not name:
            continue
        for topic in row.get('topics') or ():
            key = _key(topic)
            if key:
                lookup.setdefault(key, name)
    return lookup


def _beat_for(beats, title):
    """The written beat for a title, or an empty string.

    beats is a topic-title to beat map. A blank or non-text beat is treated as
    absent so a cleared cell falls back instead of leaving an empty segment line.
    """
    if not beats:
        return ''
    direct = beats.get(title)
    if isinstance(direct, str) and direct.strip():
        return _clean(direct)
    key = _key(title)
    for name, value in beats.items():
        if _key(name) == key and isinstance(value, str) and value.strip():
            return _clean(value)
    return ''


def _fallback_beat(book_count):
    return FALLBACK_BEAT.format(n=book_count)


def _nodes_of(skeleton_nodes):
    """The node list of a skeleton payload, a bare list or any iterable."""
    if isinstance(skeleton_nodes, dict):
        rows = skeleton_nodes.get('nodes') or []
    else:
        rows = list(skeleton_nodes or [])
    return [row for row in rows if isinstance(row, dict)]


def _children_by_parent(nodes):
    children = {}
    for position, node in enumerate(nodes):
        parent = node.get('parent_id')
        if isinstance(parent, str) and parent:
            children.setdefault(parent, []).append((position, node))
    return children


def _ordered_topics(nodes):
    """Topic nodes in declared order, then input order, with no duplicates.

    The spine writes an order field, so that field decides the sequence. A topic
    that carries no order keeps its place in the input instead of being pushed
    to the front or dropped, which keeps two runs on the same input identical.
    """
    topics = []
    seen = set()
    for position, node in enumerate(nodes):
        identifier = node.get('id')
        if not isinstance(identifier, str) or not identifier.startswith(TOPIC_PREFIX):
            continue
        if identifier in seen:
            continue
        seen.add(identifier)
        order = _sheet_value(node.get('order'))
        if order is None:
            try:
                order = int(node.get('order'))
            except (TypeError, ValueError):
                order = None
        topics.append((0 if order is not None else 1,
                       0 if order is None else order, position, node))
    topics.sort(key=lambda row: (row[0], row[1], row[2]))
    return [row[3] for row in topics]


def build_story(skeleton_nodes, subject, parts=None, beats=None):
    """Build the storytelling TOC from a Step 1 skeleton.

    skeleton_nodes: the skeleton payload ({"nodes": [...]}) or a bare node list.
    subject: the subject slug carried on every segment, for example "polity".
    parts: part rows, each {"title": ..., "topics": [topic titles]}. A topic no
        part declares goes to FURTHER_TOPICS. None means every segment is
        FURTHER_TOPICS, so parts are never guessed from the subject.
    beats: topic title to one factual line. A missing or blank beat falls back
        to the deterministic book count sentence.

    Only a topic with at least one child that carries a real book and sheet
    range becomes a REAL segment. Every other topic is reported in
    unframed_topics and nothing is invented in its place. The input nodes are
    not modified.
    """
    nodes = _nodes_of(skeleton_nodes)
    children = _children_by_parent(nodes)
    parts_by_topic = _part_lookup(parts)
    segments = []
    unframed = []

    for topic in _ordered_topics(nodes):
        identifier = topic['id']
        title = _clean(topic.get('title'), 300)
        supported = []
        maps = []
        for _position, child in children.get(identifier, []):
            ranges = child_source_map(child)
            if not ranges:
                continue
            supported.append(child)
            maps.append(ranges)
        if not supported:
            unframed.append(dict(topic_id=identifier, title=title))
            continue

        merged = _merge_source_maps(maps)
        books = {item['book_id'] for item in merged}
        order = len(segments) + 1
        beat = _beat_for(beats, title) or _fallback_beat(len(books))
        child_ids = [_clean(child.get('id'), 200) for child in supported]
        segments.append(dict(
            id='seg-' + str(order),
            order=order,
            part=parts_by_topic.get(_key(title)) or FURTHER_TOPICS,
            title=title,
            beat=beat,
            provenance='REAL',
            fiction_note='',
            subjects=[subject],
            source_map=merged,
            children=child_ids,
        ))

    return dict(schema=SCHEMA_VERSION, subject=subject, segments=segments,
                unframed_topics=unframed)
