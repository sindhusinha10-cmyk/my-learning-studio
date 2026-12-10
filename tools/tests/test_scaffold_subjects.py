"""Tests for tools/scaffold_subjects.py.

The scaffold must give every subject the same folder shape, write per-book
deliverables, and change nothing on a second run. These tests build a small
project in a temporary folder, so they never touch the real repository.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import scaffold_subjects  # noqa: E402


def _project(tmp_path):
    nov = tmp_path / 'mppsc new nov'
    step0 = nov / 'runtime' / 'step0'
    step0.mkdir(parents=True)
    catalog = {
        'aaa111': {
            'id': 'aaa111',
            'title': 'Polity Book',
            'path': '',
            'relative_path': 'polity/book one.pdf',
            'bytes': 10,
        },
        'bbb222': {
            'id': 'bbb222',
            'title': 'Economy Book',
            'path': '',
            'relative_path': 'economy/book two.pdf',
            'bytes': 20,
        },
    }
    (step0 / 'catalog.json').write_text(json.dumps(catalog), encoding='utf-8')
    index = {'books': [
        {'book_id': 'aaa111', 'title': 'Polity Book', 'subject': 'polity'},
    ]}
    (step0 / 'book_md_index.json').write_text(json.dumps(index), encoding='utf-8')
    (nov / 'runtime' / 'step1' / 'polity').mkdir(parents=True)
    (nov / 'runtime' / 'step1' / 'polity' / 'toc.json').write_text(
        json.dumps({'toc': [{'book_id': 'aaa111', 'title': 'One'}]}), encoding='utf-8')
    (nov / 'runtime' / 'step1' / 'polity' / 'skeleton.json').write_text(
        json.dumps({'nodes': [{'book_id': 'aaa111', 'title': 'One'}]}), encoding='utf-8')
    ledger = tmp_path / 'work' / 'subjects' / 'polity'
    ledger.mkdir(parents=True)
    (ledger / 'pipeline-state.json').write_text(
        json.dumps({'steps': {'step1': {'verdict': 'FAILED'}}}), encoding='utf-8')
    return tmp_path, nov


def test_every_subject_gets_the_same_structure(tmp_path):
    project, nov = _project(tmp_path)
    summary = scaffold_subjects.scaffold(project=project, nov=nov)
    assert summary['drift'] == 0
    for slug in ('polity', 'economy', 'other'):
        root = project / 'subjects' / slug
        assert (root / 'sources').is_dir()
        assert (root / 'reports').is_dir()
        for step in ('step0', 'step1', 'step2', 'step3', 'step4', 'step5'):
            assert (root / 'pipeline' / step).is_dir(), (slug, step)
        assert (root / 'books').is_dir()


def test_per_book_deliverables_are_written(tmp_path):
    project, nov = _project(tmp_path)
    scaffold_subjects.scaffold(project=project, nov=nov)
    book = project / 'subjects' / 'polity' / 'books' / 'aaa111'
    record = json.loads((book / 'implementation.json').read_text(encoding='utf-8'))
    assert record['subject_id'] == 'polity'
    assert record['book_id'] == 'aaa111'
    assert record['step1'] == {'toc_rows': 1, 'skeleton_nodes': 1}
    assert (book / 'user-stories.md').is_file()
    criteria = (book / 'acceptance-criteria.md').read_text(encoding='utf-8')
    assert 'AC-S1-1' in criteria
    # The ledger verdict is reported as it is; a FAILED step is not softened.
    assert 'FAILED' in criteria
    # No gate is ever accepted by the scaffold.
    assert 'not accepted by an agent' in criteria


def test_second_run_changes_nothing(tmp_path):
    project, nov = _project(tmp_path)
    first = scaffold_subjects.scaffold(project=project, nov=nov)
    assert first['written'] > 0
    stamps = {}
    for path in (project / 'subjects').rglob('*'):
        if path.is_file():
            stamps[str(path)] = (path.stat().st_mtime_ns, path.read_bytes())
    second = scaffold_subjects.scaffold(project=project, nov=nov)
    assert second['written'] == 0
    assert second['drift'] == 0
    for path in (project / 'subjects').rglob('*'):
        if path.is_file():
            assert stamps[str(path)] == (path.stat().st_mtime_ns, path.read_bytes())


def test_check_mode_leaves_a_missing_scaffold_alone(tmp_path):
    project, nov = _project(tmp_path)
    summary = scaffold_subjects.scaffold(project=project, nov=nov, check=True)
    assert summary['drift'] > 0
    assert not (project / 'subjects').exists()


def test_generated_text_has_no_en_or_em_dash(tmp_path):
    project, nov = _project(tmp_path)
    scaffold_subjects.scaffold(project=project, nov=nov)
    for path in (project / 'subjects').rglob('*'):
        if not path.is_file():
            continue
        text = path.read_text(encoding='utf-8')
        assert chr(0x2013) not in text, path
        assert chr(0x2014) not in text, path


def test_existing_subject_folder_is_kept(tmp_path):
    project, nov = _project(tmp_path)
    keep = project / 'subjects' / 'polity' / 'composite-visuals.html'
    keep.parent.mkdir(parents=True)
    keep.write_text('<html>kept</html>', encoding='utf-8')
    scaffold_subjects.scaffold(project=project, nov=nov)
    assert keep.read_text(encoding='utf-8') == '<html>kept</html>'
