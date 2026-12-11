"""Declared syllabus tree for one subject: the denominator a coverage count needs.

Step 1 reports how much of a subject is covered, and a percentage is only
meaningful against a declared list of what the exam asks for. The MPPSC syllabus
category is broad, so each subject file expands it into the standard textbook
chapter tree that readers and authors both recognise: parts, topics and
subtopics. The tree is design, not evidence; the file carries a status of
DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION until the Owner confirms or replaces
it, and no source claim is attached to a syllabus heading.

One subtopic is one unit of coverage, so iter_units flattens the tree into a
stable list and unit_count gives the total the Step 1 reports divide by. A tree
that fails validation is refused rather than silently counted: a duplicate id
would make two units indistinguishable in a report, and a topic without a title
cannot be shown to a reader. Ids are read exactly as written, so nothing is
renumbered here on the way in.

The module uses the standard library only and reads local files, so loading the
same file twice returns the same tree.
"""
import json
from pathlib import Path

SCHEMA = 'step1.syllabus.v1'
SYLLABUS_DIR = Path(__file__).resolve().parent / 'syllabus'
SUBJECT_FILES = {'polity': 'polity.json',
                 'modern-history': 'modern-history.json',
                 'economy': 'economy.json',
                 'geography': 'geography.json',
                 'science': 'science.json'}
REQUIRED_KEYS = ('schema', 'subject', 'title', 'source', 'status', 'parts')
DASHES = (chr(8211), chr(8212))


def syllabus_path(subject, root=None):
    """Path of the tree file for a subject. Unregistered subjects are refused."""
    key = str(subject or '').strip().casefold()
    name = SUBJECT_FILES.get(key)
    if not name:
        raise FileNotFoundError(
            'no syllabus file is registered for subject %r' % (subject,))
    base = SYLLABUS_DIR if root is None else Path(root)
    return base / name


def _text(value):
    return str(value if value is not None else '').strip()


def _require_title(owner, identifier, field):
    if not _text(owner.get('title')):
        raise ValueError('%s %r has no %s' % (field, identifier, 'title'))


def validate_syllabus(tree):
    """Check one tree against step1.syllabus.v1 and return it unchanged.

    Raises ValueError on a schema mismatch, a missing structural field, an id
    that appears twice anywhere in the file, or a topic without a title.
    """
    if not isinstance(tree, dict):
        raise ValueError('syllabus tree must be a JSON object')
    if tree.get('schema') != SCHEMA:
        raise ValueError('schema mismatch: expected %r, found %r'
                         % (SCHEMA, tree.get('schema')))
    for key in REQUIRED_KEYS:
        if key not in tree:
            raise ValueError('syllabus tree is missing the %r key' % (key,))
    for key in ('subject', 'title', 'status'):
        if not _text(tree.get(key)):
            raise ValueError('syllabus tree has an empty %r' % (key,))
    parts = tree.get('parts')
    if not isinstance(parts, list):
        raise ValueError("'parts' must be a list")

    seen = set()
    for part in parts:
        if not isinstance(part, dict):
            raise ValueError('every part must be an object')
        part_id = _text(part.get('id'))
        if not part_id:
            raise ValueError('a part has no id')
        _require_title(part, part_id, 'part')
        topics = part.get('topics')
        if not isinstance(topics, list):
            raise ValueError("part %r must hold a list of topics" % (part_id,))
        for topic in topics:
            if not isinstance(topic, dict):
                raise ValueError('every topic must be an object')
            topic_id = _text(topic.get('id'))
            if not topic_id:
                raise ValueError('a topic in part %r has no id' % (part_id,))
            _require_title(topic, topic_id, 'topic')
            subtopics = topic.get('subtopics', [])
            if not isinstance(subtopics, list):
                raise ValueError("topic %r must hold a list of subtopics" % (topic_id,))
            for subtopic in subtopics:
                if not isinstance(subtopic, dict):
                    raise ValueError('every subtopic must be an object')
                sub_id = _text(subtopic.get('id'))
                if not sub_id:
                    raise ValueError('a subtopic of %r has no id' % (topic_id,))
                _require_title(subtopic, sub_id, 'subtopic')

    for identifier in _all_ids(tree):
        if identifier in seen:
            raise ValueError('duplicate id %r in syllabus tree' % (identifier,))
        seen.add(identifier)

    for part in parts:
        for topic in part['topics']:
            topic_id = _text(topic['id'])
            for subtopic in topic.get('subtopics') or []:
                if not _text(subtopic['id']).startswith(topic_id + '-'):
                    raise ValueError('subtopic id %r does not belong to topic %r'
                                     % (_text(subtopic['id']), topic_id))
    return tree


def _all_ids(tree):
    for part in tree.get('parts') or []:
        yield _text(part.get('id'))
        for topic in part.get('topics') or []:
            yield _text(topic.get('id'))
            for subtopic in topic.get('subtopics') or []:
                yield _text(subtopic.get('id'))


def load_syllabus(subject, root=None):
    """Read and validate the tree file for a subject.

    Raises FileNotFoundError when the subject has no registered file and
    ValueError when the file exists but does not validate.
    """
    path = syllabus_path(subject, root)
    if not path.is_file():
        raise FileNotFoundError('syllabus file not found: %s' % (path.as_posix(),))
    with path.open('r', encoding='utf-8-sig') as handle:
        try:
            tree = json.load(handle)
        except ValueError as error:
            raise ValueError('syllabus file is not valid JSON: %s (%s)'
                             % (path.as_posix(), error))
    return validate_syllabus(tree)


def load_syllabus_file(path):
    """Read and validate one tree by its own path.

    A subject has one registered file, but a comparison needs a second tree beside
    it (for example a cut that follows the printed exam syllabus). This reader
    applies the same schema checks as load_syllabus and adds no other rule.
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError('syllabus file not found: %s' % (path.as_posix(),))
    with path.open('r', encoding='utf-8-sig') as handle:
        try:
            tree = json.load(handle)
        except ValueError as error:
            raise ValueError('syllabus file is not valid JSON: %s (%s)'
                             % (path.as_posix(), error))
    return validate_syllabus(tree)


def exam_syllabus_path(subject, exam_id, root=None):
    """Path of an exam-keyed official structure file for one subject."""
    key = str(subject or '').strip().casefold()
    exam = str(exam_id or '').strip().casefold()
    if key not in SUBJECT_FILES or not exam:
        raise FileNotFoundError('no exam syllabus file is registered for %r / %r'
                                % (subject, exam_id))
    base = SYLLABUS_DIR if root is None else Path(root)
    return base / key / ('%s.json' % exam)


def load_exam_syllabus(subject, exam_id, root=None):
    """Read and validate one exam-keyed tree. Missing files are refused."""
    path = exam_syllabus_path(subject, exam_id, root)
    if not path.is_file():
        raise FileNotFoundError('exam syllabus file not found: %s' % (path.as_posix(),))
    with path.open('r', encoding='utf-8-sig') as handle:
        try:
            tree = json.load(handle)
        except ValueError as error:
            raise ValueError('exam syllabus file is not valid JSON: %s (%s)'
                             % (path.as_posix(), error))
    tree = validate_syllabus(tree)
    expected = str(exam_id or '').strip().casefold()
    actual = str(tree.get('exam_id') or '').strip().casefold()
    if expected and actual != expected:
        raise ValueError('exam syllabus file is for %r, not %r' % (actual, expected))
    return tree


def iter_units(tree):
    """Flatten the tree into coverage units, one per subtopic, in file order.

    A topic that holds no subtopics still contributes one unit with an empty
    subtopic text, so a declared topic can never vanish from a report by
    accident.
    """
    units = []
    for part in tree.get('parts') or []:
        for topic in part.get('topics') or []:
            topic_id = _text(topic.get('id'))
            topic_title = _text(topic.get('title'))
            subtopics = topic.get('subtopics') or []
            if not subtopics:
                units.append(dict(unit_id=topic_id, topic_id=topic_id,
                                  topic=topic_title, subtopic=''))
                continue
            for subtopic in subtopics:
                units.append(dict(unit_id=_text(subtopic.get('id')),
                                  topic_id=topic_id, topic=topic_title,
                                  subtopic=_text(subtopic.get('title'))))
    return units


def unit_count(tree):
    """Number of coverage units the tree declares."""
    return len(iter_units(tree))
