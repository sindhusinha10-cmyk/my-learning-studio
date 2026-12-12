"""Semantic validation gates for Step 1.

Step 1 validation was measured on 2026-12-09 as structural only: 356 collected
tests and nine named deterministic checks, every one of them about shape. A
skeleton whose 86 polity headings were mojibake passed every check, because
nothing asked whether a reader could read them.

These tests pin the semantic gates that close that hole. Each test in the
"closes" group fails against the tree as it was before the gate existed, and
passes only when the gate refuses the defect. A happy path test alone proves
nothing, so every gate here has a refusing case.

No network, no writes outside tmp_path, no runtime artifacts are read: the
evidence index, the legacy candidate and the syllabus/report directories are
replaced with in-test seams.

Only ASCII hyphens appear in this file. No en dash or em dash.
"""
import json
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[2]
STEP1 = Path(__file__).resolve().parents[1]
for _path in (str(PROJECT), str(STEP1)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from step1 import legibility  # noqa: E402
from step1 import service as svc_mod  # noqa: E402

# A real unreadable heading, copied from the quarantined polity book.
GARBLED = '\u00ac\u2044U \u00f7\u00ca\u2044U\u00c3 \u2211\u00a7\u00ca'
CLEAN = 'Historical Background and Making of the Constitution'
BOOK = 'b' * 24
BAD_BOOK = 'c' * 24

EXISTING_CHECKS = (
    'toc_nodes_exist', 'toc_nodes_complete', 'skeleton_nodes_exist', 'skeleton_nodes_complete',
    'duplicate_node_ids', 'p0_blockers', 'gap_coverage', 'coverage_map', 'forbidden_dashes',
)

NEW_CHECKS = (
    'unreadable_headings', 'not_usable_book_rows', 'promoted_body_headings',
    'artifact_freshness', 'syllabus_provenance', 'duplicate_titles',
)


def _check(report, name):
    for row in report['checks']:
        if row.get('check') == name:
            return row
    raise AssertionError('check ' + name + ' is absent from the validation report')


def _names(report):
    return [row.get('check') for row in report['checks']]


def _row(row_id, title, book_id=BOOK, status='COVERED'):
    return dict(id=row_id, book_id=book_id, title=title, level=1, status=status,
                sheet_start=1, sheet_end=2, source='toc')


def _node(node_id, title, book_id=BOOK, status='COVERED'):
    return dict(id=node_id, book_id=book_id, title=title, level=1, kind='SOURCE_DERIVED',
                status=status, source_map=[dict(book_id=book_id, sheet_start=1, sheet_end=2)])


def _toc(rows, books=None):
    return dict(schema_version='step1.toc.v1', generated_at='2026-12-09T00:00:00Z',
                books=books if books is not None else [dict(book_id=BOOK, title='Test Book')],
                toc=rows, sheets=[], gaps=[])


def _skeleton(nodes, **extra):
    payload = dict(schema_version='step1.skeleton.v1', generated_at='2026-12-09T00:00:00Z',
                   nodes=nodes,
                   coverage=dict(nodes_total=len(nodes), nodes_covered=len(nodes)),
                   gaps=[])
    payload.update(extra)
    return payload


def _write(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')


class _Store:
    """A store with a storage root, so the quarantine state files are readable."""

    def __init__(self, storage):
        self.storage = str(storage)
        self.catalog = {}
        self.jobs = {}

    def read(self, path, fallback=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return fallback

    def secrets_snapshot(self):
        return {}


@pytest.fixture
def service(tmp_path, monkeypatch):
    state = {'books': [], 'non_completed': []}
    monkeypatch.setattr(svc_mod, 'load_book_md_index',
                        lambda: dict(books=list(state['books']),
                                     non_completed=list(state['non_completed'])))
    monkeypatch.setattr(svc_mod.Step1Service, '_legacy', lambda self: [])
    svc = svc_mod.Step1Service(store=None, root=tmp_path / 'step1-root')
    svc._state = state
    # Seams so the gate reads this test's files, never the repository's.
    svc._syllabus_dir = lambda: tmp_path / 'syllabus'
    svc._subject_reports_dir = lambda: tmp_path / 'reports'
    svc._tracked_report_files = lambda base: sorted(p for p in Path(base).rglob('*') if p.is_file())
    return svc


def _index_book(book_id=BOOK, **extra):
    base = dict(book_id=book_id, title='Test Book', relative_path='books/' + book_id + '.pdf',
                md_ready=True, md_path='books/' + book_id + '.md', md_sha256='a' * 64,
                subject='Modern History')
    base.update(extra)
    return base


# ---------- the gate that must close: unreadable headings --------------------

def test_unreadable_heading_fails_the_validation_gate(service):
    toc = _toc([_row('r1', CLEAN), _row('r2', GARBLED)])
    skeleton = _skeleton([_node('n1', CLEAN), _node('n2', GARBLED)])
    report = service._validate_deterministic(toc, skeleton)
    check = _check(report, 'unreadable_headings')
    assert check['ok'] is False
    assert report['ok'] is False
    # The evidence names the count and the book the unreadable headings came from.
    assert '1 TOC row(s)' in check['detail']
    assert '1 skeleton node(s)' in check['detail']
    assert BOOK in check['detail']


def test_readable_headings_pass_the_unreadable_gate(service):
    toc = _toc([_row('r1', CLEAN)])
    skeleton = _skeleton([_node('n1', CLEAN)])
    check = _check(service._validate_deterministic(toc, skeleton), 'unreadable_headings')
    assert check['ok'] is True
    assert '0' in check['detail']


def test_one_stray_glyph_is_not_an_unreadable_heading(service):
    toc = _toc([_row('r1', 'Chapter 1 \u2044 Introduction')])
    skeleton = _skeleton([_node('n1', 'Chapter 1 \u2044 Introduction')])
    check = _check(service._validate_deterministic(toc, skeleton), 'unreadable_headings')
    assert check['ok'] is True
    assert legibility.is_unlegible('Chapter 1 \u2044 Introduction') is False


# ---------- the gate that must close: NOT_USABLE sources ---------------------

def test_row_from_not_usable_book_fails_even_when_the_detector_passes(service):
    books = [dict(book_id=BOOK, title='Test Book'),
             dict(book_id=BAD_BOOK, title='Broken Book', usable=False,
                  quarantine=dict(decision='NOT_USABLE'))]
    toc = _toc([_row('r1', CLEAN, book_id=BAD_BOOK)], books=books)
    skeleton = _skeleton([_node('n1', CLEAN, book_id=BAD_BOOK)])
    report = service._validate_deterministic(toc, skeleton)
    check = _check(report, 'not_usable_book_rows')
    assert check['ok'] is False
    assert report['ok'] is False
    assert BAD_BOOK in check['detail']
    assert '1 TOC row(s)' in check['detail']
    # The detector did not catch this heading; the book level refusal did.
    assert legibility.is_unlegible(CLEAN) is False


def test_quarantine_state_file_refuses_the_book(service, tmp_path):
    storage = tmp_path / 'runtime' / 'step0'
    _write(storage / 'runs' / BAD_BOOK / 'state.json',
           dict(book_id=BAD_BOOK, status='NOT_USABLE', usable=False))
    service.store = _Store(storage)
    toc = _toc([_row('r1', CLEAN, book_id=BAD_BOOK)],
               books=[dict(book_id=BAD_BOOK, title='Broken Book')])
    skeleton = _skeleton([_node('n1', CLEAN, book_id=BAD_BOOK)])
    check = _check(service._validate_deterministic(toc, skeleton), 'not_usable_book_rows')
    assert check['ok'] is False
    assert BAD_BOOK in check['detail']


def test_a_usable_book_with_clean_rows_does_not_fail(service):
    toc = _toc([_row('r1', CLEAN)])
    skeleton = _skeleton([_node('n1', CLEAN)])
    check = _check(service._validate_deterministic(toc, skeleton), 'not_usable_book_rows')
    assert check['ok'] is True


# ---------- the gate that must close: headings that are not headings ---------

def _book_md(tmp_path, body):
    path = tmp_path / 'book_md' / (BOOK + '.md')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding='utf-8')
    return path


def test_titles_promoted_from_body_text_fail(service, tmp_path):
    md = _book_md(tmp_path, '# Test Book\n'
                            '## Page 1\n'
                            'It ratified the membership of the Commonwealth\n'
                            '## Page 2\n'
                            'The Constituent Assembly met in December 1946\n')
    books = [dict(book_id=BOOK, title='Test Book', md_path=str(md))]
    toc = _toc([_row('r1', 'It ratified the membership of the Commonwealth'),
                _row('r2', 'The Constituent Assembly met in December 1946')], books=books)
    skeleton = _skeleton([_node('n1', 'It ratified the membership of the Commonwealth')])
    report = service._validate_deterministic(toc, skeleton)
    check = _check(report, 'promoted_body_headings')
    assert check['ok'] is False
    assert report['ok'] is False
    assert '3 heading line(s)' in check['detail']
    assert '2 page marker(s)' in check['detail']
    assert BOOK in check['detail']


def test_real_headings_are_not_reported_as_promoted(service, tmp_path):
    md = _book_md(tmp_path, '# Test Book\n'
                            '## Page 1\n'
                            '# Chapter One\n'
                            'body text\n'
                            '## Page 2\n'
                            '# Chapter Two\n'
                            'body text\n')
    books = [dict(book_id=BOOK, title='Test Book', md_path=str(md))]
    toc = _toc([_row('r1', 'Chapter One'), _row('r2', 'Chapter Two')], books=books)
    skeleton = _skeleton([_node('n1', 'Chapter One')])
    check = _check(service._validate_deterministic(toc, skeleton), 'promoted_body_headings')
    assert check['ok'] is True


# ---------- the gate that must close: artifact freshness ---------------------

def _artifacts(service, toc_stamp, skeleton_stamp, coverage_stamp):
    root = service.root
    toc = _toc([_row('r1', CLEAN)])
    toc['generated_at'] = toc_stamp
    skeleton = _skeleton([_node('n1', CLEAN)])
    skeleton['generated_at'] = skeleton_stamp
    _write(root / 'toc.json', toc)
    _write(root / 'skeleton.json', skeleton)
    coverage = dict(schema='step1.coverage.v1', subject='test', rows=[], totals={})
    if coverage_stamp is not None:
        coverage['generated_at'] = coverage_stamp
    _write(root / 'coverage.json', coverage)
    return toc, skeleton


def test_stamps_that_disagree_fail(service):
    toc, skeleton = _artifacts(service, '2026-12-09T00:00:00Z', '2026-12-09T01:00:00Z',
                               '2026-12-09T00:00:00Z')
    check = _check(service._validate_deterministic(toc, skeleton), 'artifact_freshness')
    assert check['ok'] is False
    assert '2026-12-09T01:00:00Z' in check['detail']


def test_a_missing_coverage_stamp_fails(service):
    toc, skeleton = _artifacts(service, '2026-12-09T00:00:00Z', '2026-12-09T00:00:00Z', None)
    check = _check(service._validate_deterministic(toc, skeleton), 'artifact_freshness')
    assert check['ok'] is False
    assert 'coverage.json' in check['detail']


def _cite(service, tmp_path, stamp, name='REPORT.md'):
    """A committed report that cites the written toc.json by its content hash."""
    import hashlib
    reports = tmp_path / 'reports' / 'step1'
    reports.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256((service.root / 'toc.json').read_bytes()).hexdigest()
    (reports / name).write_text('Run at ' + stamp + '.\nArtifact sha256: ' + digest + '\n',
                                encoding='utf-8')
    return reports / name


def test_an_artifact_older_than_the_report_that_cites_it_fails(service, tmp_path):
    toc, skeleton = _artifacts(service, '2026-12-09T00:00:00Z', '2026-12-09T00:00:00Z',
                               '2026-12-09T00:00:00Z')
    _cite(service, tmp_path, '2026-12-10T09:00:00Z')
    check = _check(service._validate_deterministic(toc, skeleton), 'artifact_freshness')
    assert check['ok'] is False
    assert 'REPORT.md' in check['detail']
    assert '2026-12-10T09:00:00Z' in check['detail']


def test_agreeing_fresh_artifacts_pass(service, tmp_path):
    toc, skeleton = _artifacts(service, '2026-12-09T00:00:00Z', '2026-12-09T00:00:00Z',
                               '2026-12-09T00:00:00Z')
    _cite(service, tmp_path, '2026-12-08T09:00:00Z')
    check = _check(service._validate_deterministic(toc, skeleton), 'artifact_freshness')
    assert check['ok'] is True
    assert '2026-12-09T00:00:00Z' in check['detail']


# ---------- the gate that must close: syllabus provenance --------------------

def _syllabus(tmp_path, name, payload):
    path = tmp_path / 'syllabus' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
    return path


def test_a_syllabus_file_without_provenance_fails(service, tmp_path):
    _syllabus(tmp_path, 'complete.json', dict(
        exam_id='mppsc-2026', title='State Service Examination 2026', exam_date='2026-01-05',
        exam_url='https://example.invalid/syllabus.pdf', content_sha256='d' * 64, parts=[]))
    _syllabus(tmp_path, 'bare.json', dict(schema='x', subject='polity', title='Polity tree', parts=[]))
    check = _check(service._validate_deterministic(_toc([]), _skeleton([])),
                   'syllabus_provenance')
    assert check['ok'] is False
    assert 'bare.json' in check['detail']
    assert 'exam_id' in check['detail']


def test_syllabus_files_with_full_provenance_pass(service, tmp_path):
    _syllabus(tmp_path, 'complete.json', dict(
        exam_id='mppsc-2026', title='State Service Examination 2026', exam_date='2026-01-05',
        exam_url='https://example.invalid/syllabus.pdf', content_sha256='d' * 64, parts=[]))
    check = _check(service._validate_deterministic(_toc([]), _skeleton([])),
                   'syllabus_provenance')
    assert check['ok'] is True


# ---------- duplicate titles: reported, and honestly labelled ----------------

def test_duplicate_titles_are_reported_with_count_and_offenders(service):
    rows = [_row('r1', '1. Introduction', book_id=BOOK),
            _row('r2', '1. Introduction', book_id=BAD_BOOK),
            _row('r3', '1. Introduction', book_id=BOOK)]
    books = [dict(book_id=BOOK, title='Test Book'), dict(book_id=BAD_BOOK, title='Other Book')]
    check = _check(service._validate_deterministic(_toc(rows, books=books), _skeleton([])),
                   'duplicate_titles')
    assert check['severity'] == 'warn'
    assert '3' in check['detail']
    assert '1. introduction' in check['detail']


def test_distinct_titles_report_no_duplicates(service):
    rows = [_row('r1', 'Chapter One'), _row('r2', 'Chapter Two')]
    check = _check(service._validate_deterministic(_toc(rows), _skeleton([])), 'duplicate_titles')
    assert check['severity'] == 'warn'
    assert '0' in check['detail']


# ---------- C1-03 must mean what it says -------------------------------------

def test_c103_fails_when_a_heading_in_scope_is_unreadable(service):
    service._state['books'] = [_index_book()]
    toc = _toc([_row('r1', CLEAN), _row('r2', GARBLED)])
    skeleton = _skeleton([_node('n1', GARBLED)])
    record = _record(service._c1_checklist(toc, skeleton), 'C1-03')
    assert record['verdict'] == 'FAIL'
    assert '2' in record['evidence']
    assert BOOK in record['evidence']


def test_c103_passes_when_every_heading_in_scope_reads(service):
    service._state['books'] = [_index_book()]
    toc = _toc([_row('r1', CLEAN)])
    skeleton = _skeleton([_node('n1', CLEAN)])
    record = _record(service._c1_checklist(toc, skeleton), 'C1-03')
    assert record['verdict'] == 'PASS'
    assert '0' in record['evidence']


def test_extraction_exists_keeps_its_own_criterion(service):
    service._state['books'] = [_index_book(md_ready=False, md_path='', md_sha256='')]
    records = service._c1_checklist({'books': [{'book_id': BOOK}]}, {})
    blocked = _record(records, 'C1-03')
    assert blocked['verdict'] == 'BLOCKED'
    extraction = _record(records, 'C1-13')
    assert extraction['verdict'] == 'BLOCKED'
    service._state['books'] = [_index_book()]
    ready = _record(service._c1_checklist({'books': [{'book_id': BOOK}]}, {}), 'C1-13')
    assert ready['verdict'] == 'PASS'


def _record(records, cid):
    for row in records:
        if row['id'] == cid:
            return row
    raise AssertionError('criterion ' + cid + ' missing from the checklist')


# ---------- the existing structural checks are untouched ---------------------

def test_the_existing_named_checks_still_run_first_and_unchanged(service):
    report = service._validate_deterministic(_toc([_row('r1', CLEAN)]),
                                             _skeleton([_node('n1', CLEAN)]))
    names = _names(report)
    present = [name for name in EXISTING_CHECKS if name in names]
    # Nothing was renamed or reordered, and no semantic check was inserted ahead
    # of a structural one.
    assert names[:len(present)] == present
    assert 'skeleton_nodes_complete' in present
    assert 'coverage_map' in present
    assert 'forbidden_dashes' in present
    # toc_nodes_exist is emitted only when the TOC carries no node at all.
    assert 'toc_nodes_exist' not in names
    empty = service._validate_deterministic({'books': []}, {'nodes': []})
    assert _check(empty, 'toc_nodes_exist')['ok'] is False
    for name in NEW_CHECKS:
        assert name in names[len(present):]


# ---------- promoted body headings: what is not body text -------------------

def _headingless_book(tmp_path, origin=None):
    md = _book_md(tmp_path, '# Test Book\n'
                            '## Page 1\n'
                            'Table of Contents\n'
                            '1. Issues Related to the Constitution 3\n')
    book = dict(book_id=BOOK, title='Test Book', md_path=str(md))
    if origin:
        book['toc_origin'] = origin
    return book


def test_printed_contents_row_is_not_a_promoted_body_heading(service, tmp_path):
    books = [_headingless_book(tmp_path, origin='printed_contents')]
    row = _row('r1', 'Issues Related to the Constitution')
    row['source'] = 'printed_contents'
    toc = _toc([row], books=books)
    skeleton = _skeleton([_node('n1', 'Test Book')])
    check = _check(service._validate_deterministic(toc, skeleton), 'promoted_body_headings')
    assert check['ok'] is True
    assert 'printed contents rows' in check['detail']


def test_canonical_topic_node_is_not_a_promoted_body_heading(service, tmp_path):
    books = [_headingless_book(tmp_path)]
    node = _node('topic-preamble', 'Preamble')
    node['source'] = 'derived_topic'
    node['kind'] = 'CANONICAL_TOPIC'
    toc = _toc([], books=books)
    check = _check(service._validate_deterministic(toc, _skeleton([node])),
                   'promoted_body_headings')
    assert check['ok'] is True
    assert 'design topic nodes' in check['detail']


def test_page_heading_fallback_is_declared_in_the_book_record(service, tmp_path):
    books = [_headingless_book(tmp_path, origin='page_headings')]
    row = _row('r1', 'Issues Related to the Constitution')
    row['source'] = 'page_heading'
    toc = _toc([row], books=books)
    check = _check(service._validate_deterministic(toc, _skeleton([_node('n1', 'Test Book')])),
                   'promoted_body_headings')
    assert check['ok'] is True
    assert 'page_heading (declared fallback)' in check['detail']


def test_merged_page_heading_node_uses_the_fallback_declared_by_its_origin_book(service, tmp_path):
    # A merged node is sourced from two books. The origin book declares the
    # page-heading fallback; the second book is headingless and does not.
    # The node is still a disclosed fallback, not a promotion.
    books = [_headingless_book(tmp_path), dict(book_id=BAD_BOOK, title='Origin Book',
                                               toc_origin='page_headings')]
    node = _node('n1', 'Regional Rural Banks', book_id=BOOK)
    node['source'] = 'page_heading'
    node['source_map'] = [dict(book_id=BOOK, sheet_start=1, sheet_end=1),
                          dict(book_id=BAD_BOOK, sheet_start=2, sheet_end=2)]
    check = _check(service._validate_deterministic(_toc([], books=books), _skeleton([node])),
                   'promoted_body_headings')
    assert check['ok'] is True


def test_an_undeclared_row_in_a_headingless_book_still_fails(service, tmp_path):
    books = [_headingless_book(tmp_path)]
    row = _row('r1', 'Issues Related to the Constitution')
    row['source'] = 'setext'
    toc = _toc([row], books=books)
    check = _check(service._validate_deterministic(toc, _skeleton([_node('n1', 'Test Book')])),
                   'promoted_body_headings')
    assert check['ok'] is False
    assert BOOK in check['detail']
