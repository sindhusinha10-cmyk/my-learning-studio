"""Step 1 syllabus tree: the declared denominator a coverage count divides by."""
import copy
import json
import sys
from pathlib import Path

import pytest

# step1/ provides the flat modules, step1's parent makes the `step1` package
# importable. Both are needed because pytest.ini pins pythonpath=step1 relative
# to the project root, which only resolves when pytest is started from there.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1 import syllabus as syl

STEP1 = Path(__file__).resolve().parents[1]

TOPIC_TITLES = [
    'Historical Background and Making of the Constitution',
    'Preamble',
    'Salient Features of the Constitution',
    'Fundamental Rights',
    'Directive Principles of State Policy',
    'Fundamental Duties',
    'Amendment of the Constitution',
    'Basic Structure Doctrine',
    'Union Executive',
    'State Executive',
    'Parliament',
    'State Legislature',
    'Supreme Court and Judiciary',
    'Centre-State Relations',
    'Emergency Provisions',
    'Local Self-Government',
    'Constitutional Bodies',
    'Elections and Political Parties',
    'Special Provisions and Scheduled Areas',
    'Official Language and Constitutional Schedules',
]


def real_tree():
    return syl.load_syllabus('polity')


def all_topics(tree):
    return [topic for part in tree['parts'] for topic in part['topics']]


def all_ids(tree):
    ids = []
    for part in tree['parts']:
        ids.append(part['id'])
        for topic in part['topics']:
            ids.append(topic['id'])
            ids.extend(sub['id'] for sub in topic['subtopics'])
    return ids


def test_real_polity_file_loads_with_the_exact_schema_and_status():
    tree = real_tree()
    assert tree['schema'] == 'step1.syllabus.v1'
    assert tree['subject'] == 'polity'
    assert tree['status'] == 'DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION'
    assert tree['title'] and tree['source']


def test_real_polity_file_declares_the_twenty_syllabus_topics_in_order():
    tree = real_tree()
    topics = all_topics(tree)
    assert len(topics) == 20
    assert [topic['title'] for topic in topics] == TOPIC_TITLES
    assert [topic['id'] for topic in topics] == ['t-%d' % n for n in range(1, 21)]
    assert 4 <= len(tree['parts']) <= 6
    for topic in topics:
        assert 2 <= len(topic['subtopics']) <= 6


def test_ids_are_unique_and_subtopic_ids_belong_to_their_topic():
    tree = real_tree()
    ids = all_ids(tree)
    assert len(ids) == len(set(ids))
    for topic in all_topics(tree):
        for index, subtopic in enumerate(topic['subtopics'], start=1):
            assert subtopic['id'] == '%s-s%d' % (topic['id'], index)
            assert subtopic['id'].startswith(topic['id'] + '-')


def test_unit_count_is_a_plausible_denominator():
    tree = real_tree()
    total = syl.unit_count(tree)
    assert total == sum(len(topic['subtopics']) for topic in all_topics(tree))
    assert 60 <= total <= 120


def test_every_unit_carries_its_topic_and_subtopic_text():
    tree = real_tree()
    units = syl.iter_units(tree)
    assert len(units) == syl.unit_count(tree)
    for unit in units:
        assert set(unit) == {'unit_id', 'topic_id', 'topic', 'subtopic'}
        assert unit['topic'] in TOPIC_TITLES
        assert unit['subtopic'].strip()
        assert unit['unit_id'].startswith(unit['topic_id'] + '-')
    assert len({unit['unit_id'] for unit in units}) == len(units)


def test_fundamental_rights_keeps_its_standard_heading_set():
    tree = real_tree()
    topic = {topic['title']: topic for topic in all_topics(tree)}['Fundamental Rights']
    assert [sub['title'] for sub in topic['subtopics']] == [
        'Right to Equality', 'Right to Freedom', 'Right against Exploitation',
        'Right to Freedom of Religion', 'Cultural and Educational Rights',
        'Right to Constitutional Remedies']


def test_topic_without_subtopics_still_yields_one_unit():
    tree = copy.deepcopy(real_tree())
    tree['parts'][0]['topics'][0]['subtopics'] = []
    units = [unit for unit in syl.iter_units(tree) if unit['topic_id'] == 't-1']
    assert units == [dict(unit_id='t-1', topic_id='t-1', topic=TOPIC_TITLES[0],
                          subtopic='')]
    assert syl.unit_count(tree) == syl.unit_count(real_tree()) - 5


def test_duplicate_id_is_refused():
    tree = copy.deepcopy(real_tree())
    tree['parts'][0]['topics'][1]['subtopics'][0]['id'] = 't-1-s1'
    with pytest.raises(ValueError, match='duplicate id'):
        syl.validate_syllabus(tree)


def test_topic_without_a_title_is_refused():
    tree = copy.deepcopy(real_tree())
    tree['parts'][0]['topics'][2]['title'] = '   '
    with pytest.raises(ValueError):
        syl.validate_syllabus(tree)


def test_schema_mismatch_is_refused():
    tree = copy.deepcopy(real_tree())
    tree['schema'] = 'step1.syllabus.v0'
    with pytest.raises(ValueError, match='schema mismatch'):
        syl.validate_syllabus(tree)


def test_unregistered_subject_raises_file_not_found(tmp_path):
    # 'geography' is registered now (step1/syllabus/geography.json), so a slug
    # that has no registered tree stands for the refusal.
    with pytest.raises(FileNotFoundError):
        syl.load_syllabus('no-such-subject')


def test_missing_file_under_an_explicit_root_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        syl.load_syllabus('polity', root=tmp_path)


def test_loader_reads_an_explicit_root(tmp_path):
    payload = json.loads((STEP1 / 'syllabus' / 'polity.json').read_text(encoding='utf-8'))
    (tmp_path / 'polity.json').write_text(json.dumps(payload), encoding='utf-8')
    tree = syl.load_syllabus('polity', root=tmp_path)
    assert syl.unit_count(tree) == syl.unit_count(payload)


def test_real_json_text_contains_no_en_or_em_dash():
    text = (STEP1 / 'syllabus' / 'polity.json').read_text(encoding='utf-8')
    for dash in ('\u2013', '\u2014'):
        assert dash not in text
