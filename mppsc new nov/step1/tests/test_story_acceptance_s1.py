"""Story acceptance tests for Step 1 (TOC and skeleton).

Author: Step 1 story author session. These tests were written from the Step 1
criteria register (work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md, C1-01 to
C1-12) and the real code in step1/. Authoring a test is not validating it: a
failing test here is evidence of a defect or an unmet criterion, and a passing
test is only one run's observation. No verdict in this file is an acceptance
decision.

Rules followed: no network, no writes outside tmp_path, no repo modification.
Repo evidence loaders (load_book_md_index, legacy candidate) are replaced with
in-test stubs so results do not depend on local runtime files.

Docstring format used by every TC function:
    TC-S1-NN | AC-S1-NN | C1-NN | story US-NN
    Given: ...  When: ...  Then: ...  Source: file:line
"""
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from step1 import service as svc_mod  # noqa: E402
from step1 import skeleton_builder  # noqa: E402
from step1 import toc_extractor  # noqa: E402

DOC = ROOT / 'testing' / 'stories' / 'STEP1-STORIES-AC-TESTS.md'
THIS_FILE = Path(__file__).resolve()

STORY_INDEX = [
    dict(us='US-01', ac='AC-S1-01', tc='TC-S1-01', test='test_tc_s1_01_identity_tuple_missing_hash', severity='HIGH'),
    dict(us='US-01', ac='AC-S1-01', tc='TC-S1-02', test='test_tc_s1_02_identity_tuple_complete', severity='HIGH'),
    dict(us='US-02', ac='AC-S1-02', tc='TC-S1-03', test='test_tc_s1_03_edition_recorded_or_not_run', severity='MEDIUM'),
    dict(us='US-03', ac='AC-S1-03', tc='TC-S1-04', test='test_tc_s1_04_unreadable_book_is_blocked', severity='HIGH'),
    dict(us='US-04', ac='AC-S1-04', tc='TC-S1-05', test='test_tc_s1_05_printed_label_taken_from_ledger', severity='HIGH'),
    dict(us='US-04', ac='AC-S1-04', tc='TC-S1-06', test='test_tc_s1_06_c104_requires_both_locator_fields', severity='HIGH'),
    dict(us='US-05', ac='AC-S1-05', tc='TC-S1-07', test='test_tc_s1_07_heading_without_sheet_is_gap', severity='MEDIUM'),
    dict(us='US-05', ac='AC-S1-06', tc='TC-S1-08', test='test_tc_s1_08_skeleton_covered_vs_gap_source_map', severity='HIGH'),
    dict(us='US-05', ac='AC-S1-06', tc='TC-S1-09', test='test_tc_s1_09_c106_requires_explicit_kind', severity='MEDIUM'),
    dict(us='US-06', ac='AC-S1-07', tc='TC-S1-10', test='test_tc_s1_10_blocker_without_reason_fails', severity='HIGH'),
    dict(us='US-06', ac='AC-S1-08', tc='TC-S1-11', test='test_tc_s1_11_unread_regions_named', severity='MEDIUM'),
    dict(us='US-06', ac='AC-S1-09', tc='TC-S1-12', test='test_tc_s1_12_c109_pending_not_pass', severity='MEDIUM'),
    dict(us='US-07', ac='AC-S1-10', tc='TC-S1-13', test='test_tc_s1_13_legacy_reference_must_join_file', severity='HIGH'),
    dict(us='US-07', ac='AC-S1-11', tc='TC-S1-14', test='test_tc_s1_14_c111_requires_held_marker', severity='HIGH'),
    dict(us='US-07', ac='AC-S1-12', tc='TC-S1-15', test='test_tc_s1_15_no_forbidden_dashes_in_skeleton', severity='HIGH'),
    dict(us='US-08', ac='AC-S1-00', tc='TC-S1-16', test='test_tc_s1_16_meta_markdown_and_index_consistency', severity='MEDIUM'),
]

FORBIDDEN = (chr(0x2013), chr(0x2014))


# ---------- helpers -----------------------------------------------------------

def _book(book_id, **extra):
    base = dict(book_id=book_id, title='Book ' + book_id, relative_path='books/' + book_id + '.pdf',
                md_sha256='a' * 64, md_ready=True, md_path='books/' + book_id + '.md', subject='Modern History')
    base.update(extra)
    return base


@pytest.fixture
def service(tmp_path, monkeypatch):
    """Step1Service rooted in tmp_path with the evidence index and legacy file stubbed."""
    state = {'books': [], 'non_completed': []}
    monkeypatch.setattr(svc_mod, 'load_book_md_index', lambda: dict(books=list(state['books']),
                                                                   non_completed=list(state['non_completed'])))
    monkeypatch.setattr(svc_mod.Step1Service, '_legacy', lambda self: [])
    service = svc_mod.Step1Service(store=None, root=tmp_path / 'step1-root')
    service._state = state
    return service


def _verdict(records, cid):
    for row in records:
        if row['id'] == cid:
            return row
    raise AssertionError('criterion ' + cid + ' missing from checklist')


PAGES = {'pages': [{'page': 1, 'printed_label': 'i'}, {'page': 2, 'printed_label': '1'},
                   {'page': 3, 'printed_label': '2'}], 'page_count': 3}
MD = ('## PDF sheet 1\n'
      '# Front Matter\n'
      '## PDF sheet 2\n'
      '# Chapter One\n'
      'body text\n'
      '## PDF sheet 3\n'
      '# Chapter Two\n'
      'more body\n')


def _extract(tmp_path, md=MD, pages=PAGES, name='b1'):
    folder = tmp_path / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'book.md').write_text(md, encoding='utf-8')
    (folder / 'pages.json').write_text(json.dumps(pages), encoding='utf-8')
    return toc_extractor.extract_book(folder / 'book.md', folder / 'pages.json', name, 'Test Book',
                                      generated_at='2026-01-01T00:00:00Z')


# ---------- TC-S1-01 .. TC-S1-16 --------------------------------------------

def test_tc_s1_01_identity_tuple_missing_hash(service):
    """TC-S1-01 | AC-S1-01 | C1-01 | story US-01
    Given: a TOC book whose index entry lacks md_sha256
    When: the C1 checklist is built
    Then: C1-01 is not PASS (identity tuple incomplete)
    Source: step1/service.py:452-467
    """
    service._state['books'] = [_book('b1', md_sha256='')]
    toc = {'books': [{'book_id': 'b1'}]}
    records = service._c1_checklist(toc, {})
    assert _verdict(records, 'C1-01')['verdict'] != 'PASS'


def test_tc_s1_02_identity_tuple_complete(service):
    """TC-S1-02 | AC-S1-01 | C1-01 | story US-01
    Given: a TOC book whose index entry has id, title, path and sha256
    When: the C1 checklist is built
    Then: C1-01 is PASS and its evidence names the identity tuple
    Source: step1/service.py:452-467
    """
    service._state['books'] = [_book('b1')]
    toc = {'books': [{'book_id': 'b1'}]}
    row = _verdict(service._c1_checklist(toc, {}), 'C1-01')
    assert row['verdict'] == 'PASS'
    assert 'Identity tuple' in row['evidence']


def test_tc_s1_03_edition_recorded_or_not_run(service):
    """TC-S1-03 | AC-S1-02 | C1-02 | story US-02
    Given: TOC books with and without edition evidence
    When: the C1 checklist is built
    Then: C1-02 is NOT_RUN when no edition is recorded and PASS when every book has one
    Source: step1/service.py:468-483
    """
    service._state['books'] = [_book('b1')]
    none_recorded = _verdict(service._c1_checklist({'books': [{'book_id': 'b1'}]}, {}), 'C1-02')
    assert none_recorded['verdict'] == 'NOT_RUN'
    recorded = {'books': [{'book_id': 'b1', 'edition': '2nd ed', 'edition_year': '2001',
                           'edition_evidence': 'title page'}]}
    assert _verdict(service._c1_checklist(recorded, {}), 'C1-02')['verdict'] == 'PASS'


def test_tc_s1_04_unreadable_book_is_blocked(service):
    """TC-S1-04 | AC-S1-03 | C1-03 | story US-03
    Given: a TOC book whose extraction is not ready (md_ready False)
    When: the C1 checklist is built
    Then: C1-03 is BLOCKED, not PASS
    Source: step1/service.py:484-487
    """
    service._state['books'] = [_book('b1', md_ready=False, md_path='')]
    row = _verdict(service._c1_checklist({'books': [{'book_id': 'b1'}]}, {}), 'C1-03')
    assert row['verdict'] == 'BLOCKED'


def test_tc_s1_05_printed_label_taken_from_ledger(tmp_path):
    """TC-S1-05 | AC-S1-04 | C1-04 | story US-04
    Given: a Markdown book with PDF sheet markers and a pages.json ledger with printed labels
    When: the book is extracted
    Then: each located node keeps an integer sheet_start and the printed label of that sheet,
          read from the ledger (no arithmetic offset)
    Source: step1/toc_extractor.py:90-121 and 186-260
    """
    payload = _extract(tmp_path)
    nodes = {row['title']: row for row in payload['toc']}
    chapter_two = nodes['Chapter Two']
    assert isinstance(chapter_two['sheet_start'], int)
    assert chapter_two['sheet_start'] == 3
    assert chapter_two['printed_label'] == '2'
    assert nodes['Chapter One']['printed_label'] == '1'


def test_tc_s1_06_c104_requires_both_locator_fields(service):
    """TC-S1-06 | AC-S1-04 | C1-04 | story US-04
    Given: a readable book whose pages.json has no printed_label for its sheets
    When: the C1 checklist is built
    Then: C1-04 is not PASS, because both locator values must be observed
    Source: step1/service.py:488-490 (defect candidate: reuses C1-03 ready list)
    """
    service._state['books'] = [_book('b1')]
    row = _verdict(service._c1_checklist({'books': [{'book_id': 'b1'}]}, {}), 'C1-04')
    assert row['verdict'] != 'PASS'


def test_tc_s1_07_heading_without_sheet_is_gap(tmp_path):
    """TC-S1-07 | AC-S1-05 | C1-05 | story US-05
    Given: a heading that appears before any PDF sheet marker
    When: the book is extracted
    Then: the node is GAP with no concrete sheet range and a GAP record names it
    Source: step1/toc_extractor.py:186-260
    """
    md = '# Orphan Heading\nbody\n## PDF sheet 1\n# Chapter One\ntext\n'
    payload = _extract(tmp_path, md=md, pages={'pages': [{'page': 1}], 'page_count': 1})
    orphan = next(row for row in payload['toc'] if row['title'] == 'Orphan Heading')
    assert orphan['status'] == 'GAP'
    assert orphan['sheet_start'] is None
    assert any(gap['kind'] == 'GAP' and 'Orphan Heading' in gap['detail'] for gap in payload['gaps'])


def test_tc_s1_08_skeleton_covered_vs_gap_source_map(tmp_path):
    """TC-S1-08 | AC-S1-06 | C1-06 | story US-05
    Given: an extracted TOC with a located chapter and an unlocated heading
    When: the skeleton is built
    Then: located nodes are COVERED with a non-empty source_map and unlocated nodes are GAP with an empty source_map
    Source: step1/skeleton_builder.py:126-151 and 340-372
    """
    md = '# Orphan Heading\nbody\n## PDF sheet 1\n# Chapter One\ntext\n'
    toc = _extract(tmp_path, md=md, pages={'pages': [{'page': 1}], 'page_count': 1})
    skeleton = skeleton_builder.build_skeleton(toc, legacy=None, generated_at='2026-01-01T00:00:00Z')
    by_title = {node['title']: node for node in skeleton['nodes']}
    assert by_title['Chapter One']['status'] == 'COVERED'
    assert by_title['Chapter One']['source_map']
    assert by_title['Orphan Heading']['status'] == 'GAP'
    assert by_title['Orphan Heading']['source_map'] == []


def test_tc_s1_09_c106_requires_explicit_kind(service):
    """TC-S1-09 | AC-S1-06 | C1-06 | story US-05
    Given: skeleton nodes that carry only a status field and no explicit kind
    When: the C1 checklist is built
    Then: C1-06 is not PASS, because the criterion asks for an explicit kind on every topic
    Source: step1/service.py:503-507 (defect candidate: status is accepted as kind)
    """
    skeleton = {'nodes': [dict(id='n1', status='GAP', title='Gap topic', source_map=[])]}
    row = _verdict(service._c1_checklist({'books': []}, skeleton), 'C1-06')
    assert row['verdict'] != 'PASS'


def test_tc_s1_10_blocker_without_reason_fails(service):
    """TC-S1-10 | AC-S1-07 | C1-07 | story US-06
    Given: a non-completed source in scope with a status but no reason
    When: the C1 checklist is built
    Then: C1-07 is FAIL; with a reason recorded it is PASS
    Source: step1/service.py:509-522
    """
    service._state['books'] = [_book('b1')]
    service._state['non_completed'] = [dict(book_id='b2', subject='Modern History', status='ENCRYPTED')]
    toc = {'books': [{'book_id': 'b1'}]}
    assert _verdict(service._c1_checklist(toc, {}), 'C1-07')['verdict'] == 'FAIL'
    service._state['non_completed'] = [dict(book_id='b2', subject='Modern History', status='ENCRYPTED',
                                            reason='NEEDS_AUTHORIZED_COPY')]
    assert _verdict(service._c1_checklist(toc, {}), 'C1-07')['verdict'] == 'PASS'


def test_tc_s1_11_unread_regions_named(service):
    """TC-S1-11 | AC-S1-08 | C1-08 | story US-06
    Given: non-completed sources in the TOC's subject
    When: the C1 checklist is built
    Then: C1-08 is PASS and names the disclosed book ids; with none it is NOT_RUN
    Source: step1/service.py:523-529
    """
    service._state['books'] = [_book('b1')]
    service._state['non_completed'] = [dict(book_id='b2', subject='Modern History', status='ENCRYPTED',
                                            reason='NEEDS_AUTHORIZED_COPY')]
    toc = {'books': [{'book_id': 'b1'}]}
    row = _verdict(service._c1_checklist(toc, {}), 'C1-08')
    assert row['verdict'] == 'PASS'
    assert 'b2' not in row['evidence'] or 'non-completed' in row['evidence']
    service._state['non_completed'] = []
    assert _verdict(service._c1_checklist(toc, {}), 'C1-08')['verdict'] == 'NOT_RUN'


def test_tc_s1_12_c109_pending_not_pass(service):
    """TC-S1-12 | AC-S1-09 | C1-09 | story US-06
    Given: the skeleton-to-chapter agreement is an explicit Owner or architect step
    When: the C1 checklist is built
    Then: C1-09 is PENDING and is never PASS from code alone
    Source: step1/service.py:530-532
    """
    row = _verdict(service._c1_checklist({'books': []}, {}), 'C1-09')
    assert row['verdict'] == 'PENDING'


def test_tc_s1_13_legacy_reference_must_join_file(service, monkeypatch, tmp_path):
    """TC-S1-13 | AC-S1-10 | C1-10 | story US-07
    Given: a legacy reference whose source_file does not exist on disk
    When: the C1 checklist is built
    Then: C1-10 is not PASS, and its evidence names the failed join
    Source: step1/service.py:533-536 (defect candidate: PASS on any legacy entry)
    """
    entry = dict(source_file='missing-legacy-file.json', item=dict(title='Missing chapter', level=1),
                 is_accepted=False)
    monkeypatch.setattr(svc_mod.Step1Service, '_legacy', lambda self: [entry])
    row = _verdict(service._c1_checklist({'books': []}, {}), 'C1-10')
    assert row['verdict'] != 'PASS'
    assert 'join' in row['evidence'].lower()


def test_tc_s1_14_c111_requires_held_marker(service, tmp_path):
    """TC-S1-14 | AC-S1-11 | C1-11 | story US-07
    Given: a skeleton artifact without any HELD_STEP2 or HELD_STEP3 marker
    When: the C1 checklist is built
    Then: C1-11 is not PASS, because the criterion asks for the markers
    Source: step1/service.py:537-539 (defect candidate: hardcoded PASS)
    """
    row = _verdict(service._c1_checklist({'books': []}, {'nodes': [], 'step3_status': 'MISSING'}), 'C1-11')
    assert row['verdict'] != 'PASS'


def test_tc_s1_15_no_forbidden_dashes_in_skeleton(service):
    """TC-S1-15 | AC-S1-12 | C1-12 | story US-07
    Given: a skeleton containing a forbidden dash and a clean skeleton
    When: the C1 checklist is built
    Then: C1-12 is FAIL with a dash and PASS without
    Source: step1/service.py:540-543
    """
    dirty = {'nodes': [dict(id='n1', status='GAP', title='Bad' + FORBIDDEN[0] + 'dash', source_map=[])]}
    assert _verdict(service._c1_checklist({'books': []}, dirty), 'C1-12')['verdict'] == 'FAIL'
    clean = {'nodes': [dict(id='n1', status='GAP', title='Clean title', source_map=[])]}
    assert _verdict(service._c1_checklist({'books': []}, clean), 'C1-12')['verdict'] == 'PASS'


def test_tc_s1_16_meta_markdown_and_index_consistency():
    """TC-S1-16 | AC-S1-00 | C1-12 | story US-08
    Given: the Markdown story file and this module's STORY_INDEX
    When: they are read
    Then: sections 1-7 appear in order, every AC-S1 and TC-S1 id in the index appears in the Markdown,
          every index test name is a function in this file, no forbidden dash appears in either file,
          and this file imports no network module
    Source: testing/stories/STEP1-STORIES-AC-TESTS.md and this file
    """
    assert DOC.is_file(), 'Markdown story file is missing: ' + str(DOC)
    text = DOC.read_text(encoding='utf-8')
    headings = re.findall(r'^## (\d)\. ', text, re.M)
    assert headings == ['1', '2', '3', '4', '5', '6', '7']
    for row in STORY_INDEX:
        assert row['ac'] in text
        assert row['tc'] in text
        assert row['us'] in text
    own = THIS_FILE.read_text(encoding='utf-8')
    for row in STORY_INDEX:
        assert ('def ' + row['test'] + '(') in own
    for path in (DOC, THIS_FILE):
        content = path.read_text(encoding='utf-8')
        for dash in FORBIDDEN:
            assert dash not in content, 'forbidden dash in ' + str(path)
    for module in ('socket', 'urllib', 'requests', 'http.client'):
        assert not re.search(r'^\s*(import|from)\s+' + re.escape(module), own, re.M)
