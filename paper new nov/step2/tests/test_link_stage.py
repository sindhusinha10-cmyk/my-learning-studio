"""Step 2a link stage: deterministic, gate held, no prose and no dashes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import link_stage

DASHES = (chr(8211), chr(8212))


def write_step1(project, subject, accepted=True, rows=None, coverage_rows=None):
    root = project / 'runtime' / 'step1' / subject
    root.mkdir(parents=True, exist_ok=True)
    toc = dict(books=[dict(book_id='book-p', title='Indian Polity Notes')],
               toc=rows if rows is not None else [
                   dict(id='toc-a', title='Fundamental Rights', book_id='book-p',
                        sheet_start=10, sheet_end=30),
                   dict(id='toc-b', title='Emergency Provisions',
                        source_map=[dict(book_id='book-p', sheet_start=40, sheet_end=55)]),
                   dict(id='toc-c', title='Madhya Pradesh Polity'),
               ])
    skeleton = dict(acceptance_status='ACCEPTED_M4' if accepted else 'PENDING_M4_REVIEW',
                    is_accepted_toc=bool(accepted), nodes=[])
    coverage = dict(schema='step1.coverage.v1', rows=coverage_rows if coverage_rows is not None else [
        dict(unit_id='t-1-s1', matched_row_id='toc-a', status='COVERED'),
        dict(unit_id='t-2-s1', matched_row_id='toc-a', status='COVERED'),
        dict(unit_id='t-3-s1', matched_row_id='toc-b', status='COVERED'),
    ])
    (root / 'toc.json').write_text(json.dumps(toc), encoding='utf-8')
    (root / 'skeleton.json').write_text(json.dumps(skeleton), encoding='utf-8')
    (root / 'coverage.json').write_text(json.dumps(coverage), encoding='utf-8')
    return root


def test_link_builds_one_row_per_toc_row_and_keeps_locators(tmp_path):
    write_step1(tmp_path, 'polity')
    payload = link_stage.build_link(tmp_path, 'polity')
    assert payload['schema'] == 'step2.link.v1'
    assert len(payload['rows']) == 3
    first = payload['rows'][0]
    assert first['row_id'] == 'toc-a'
    assert first['book_title'] == 'Indian Polity Notes'
    assert first['status'] == 'LINKED'
    assert first['sheet_start'] == 10 and first['sheet_end'] == 30
    assert payload['rows'][1]['locators'] == [dict(book_id='book-p', sheet_start=40, sheet_end=55)]
    assert payload['totals']['rows'] == 3
    assert payload['totals']['linked'] == 2
    assert payload['totals']['unlinked'] == 1
    assert payload['totals']['covered_units'] == 3


def test_unlinked_row_is_disclosed_not_dropped(tmp_path):
    write_step1(tmp_path, 'polity')
    payload = link_stage.build_link(tmp_path, 'polity')
    unlinked = [row for row in payload['rows'] if row['status'] == 'UNLINKED']
    assert len(unlinked) == 1
    assert unlinked[0]['title'] == 'Madhya Pradesh Polity'
    assert unlinked[0]['locators'] == []


def test_step1_not_accepted_holds_step2(tmp_path):
    write_step1(tmp_path, 'polity', accepted=False)
    try:
        link_stage.build_link(tmp_path, 'polity')
    except link_stage.LinkGateError as error:
        assert 'not accepted' in str(error)
        assert 'PENDING_M4_REVIEW' in str(error)
    else:
        raise AssertionError('link stage ran on an unaccepted Step 1 TOC')
    assert not link_stage.link_path(tmp_path, 'polity').exists()


def test_write_is_repeatable_and_lands_under_runtime_step2(tmp_path):
    write_step1(tmp_path, 'polity')
    first = link_stage.run(tmp_path, 'polity')
    path = Path(first['path'])
    assert path == tmp_path / 'runtime' / 'step2' / 'polity' / 'link.json'
    before = path.read_text(encoding='utf-8')
    link_stage.run(tmp_path, 'polity')
    after = path.read_text(encoding='utf-8')
    assert before == after
    payload = json.loads(after)
    assert payload['step1']['toc_sha256'] == link_stage._sha256_file(
        tmp_path / 'runtime' / 'step1' / 'polity' / 'toc.json')
    assert payload['step1']['acceptance_status'] == 'ACCEPTED_M4'


def test_output_carries_no_dash(tmp_path):
    write_step1(tmp_path, 'polity')
    result = link_stage.run(tmp_path, 'polity')
    text = Path(result['path']).read_text(encoding='utf-8')
    assert not any(dash in text for dash in DASHES)


def test_module_source_carries_no_dash():
    text = Path(link_stage.__file__).read_text(encoding='utf-8')
    assert not any(dash in text for dash in DASHES)


def test_cli_returns_two_when_held(tmp_path):
    write_step1(tmp_path, 'polity', accepted=False)
    code = link_stage.main(['--project', str(tmp_path), '--subject', 'polity'])
    assert code == 2
