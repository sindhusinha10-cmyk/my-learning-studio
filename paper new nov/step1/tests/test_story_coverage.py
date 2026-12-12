"""One-run story and coverage stage: artifacts written together, gates attached."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import story_coverage

DASHES = (chr(8211), chr(8212))


def write_subject(tmp, nodes, rows):
    (tmp / 'toc.json').write_text(json.dumps({'toc': rows}), encoding='utf-8')
    (tmp / 'skeleton.json').write_text(json.dumps({'nodes': nodes}), encoding='utf-8')


def topic(node_id, title, order):
    return dict(id=node_id, parent_id=None, level=1, title=title, order=order,
                status='GAP', source_map=[])


def child(node_id, parent_id, title, book, start, end):
    return dict(id=node_id, parent_id=parent_id, level=2, title=title, book_id=book,
                sheet_start=start, sheet_end=end,
                source_map=[dict(book_id=book, sheet_start=start, sheet_end=end)])


def row(row_id, title, book, start, end):
    return dict(id=row_id, title=title, book_id=book, sheet_start=start, sheet_end=end)


def test_stage_writes_three_artifacts_and_six_gates(tmp_path):
    nodes = [topic('topic-fundamental-rights', 'Fundamental Rights', 0),
             topic('topic-preamble', 'Preamble', 1),
             child('node-a', 'topic-fundamental-rights', 'Fundamental Rights and Remedies',
                   'book-p', 10, 30),
             child('node-b', 'topic-preamble', 'The Preamble of the Constitution',
                   'book-p', 31, 40)]
    rows = [row('toc-a', 'Fundamental Rights and Remedies', 'book-p', 10, 30),
            row('toc-b', 'The Preamble of the Constitution', 'book-p', 31, 40)]
    write_subject(tmp_path, nodes, rows)
    result = story_coverage.run(tmp_path, 'polity')
    for name in ('story.json', 'coverage.json', 'coverage.md'):
        assert (tmp_path / name).exists()
    assert result['coverage']['totals']['units'] > 0
    check_ids = [check['check'] for check in result['gates']['checks']]
    assert check_ids == ['G-STORY-1', 'G-STORY-2', 'G-COV-1', 'G-COV-2', 'G-COV-3', 'G-COV-4']
    for path in (tmp_path / 'story.json', tmp_path / 'coverage.json', tmp_path / 'coverage.md'):
        text = path.read_text(encoding='utf-8')
        for dash in DASHES:
            assert dash not in text


def test_unframed_topic_gets_a_fictional_frame_and_failed_floor(tmp_path):
    nodes = [topic('topic-preamble', 'Preamble', 0)]
    rows = [row('toc-a', 'Fundamental Rights and Remedies', 'book-p', 10, 30)]
    write_subject(tmp_path, nodes, rows)
    result = story_coverage.run(tmp_path, 'economy')
    story = json.loads((tmp_path / 'story.json').read_text(encoding='utf-8'))
    fictions = [segment for segment in story['segments']
                if segment.get('provenance') == 'FICTIONAL']
    assert fictions and fictions[0]['fiction_note']
    assert result['coverage']['totals']['covered_real'] == 0
    assert result['gates']['ok'] is False


def test_children_are_translated_from_node_ids_to_row_ids(tmp_path):
    nodes = [topic('topic-fundamental-rights', 'Fundamental Rights', 0),
             child('node-a', 'topic-fundamental-rights', 'Fundamental Rights and Remedies',
                   'book-p', 10, 30)]
    rows = [row('toc-a', 'Fundamental Rights and Remedies', 'book-p', 10, 30)]
    write_subject(tmp_path, nodes, rows)
    story_coverage.run(tmp_path, 'polity')
    coverage = json.loads((tmp_path / 'coverage.json').read_text(encoding='utf-8'))
    covered = [r for r in coverage['rows'] if r['status'] == 'COVERED']
    assert covered
    assert covered[0]['story_segment'] == 'seg-1'
    # Every placed unit says how it was placed. A unit whose chapter is a direct
    # child of the segment is placed by that link, and says so.
    assert covered[0]['story_segment_source'] == 'matched_row_children'
    assert result_source_ok(tmp_path) == 0
    assert covered[0]['evidence'] == [dict(book_id='book-p', sheet_start=10, sheet_end=30)]
    # One run audits the link as well: this fixture book is not in the real book_md
    # directory, so the honest answer is that the text could not be read, not silence.
    assert covered[0]['link']['text_checked'] == 'NO_MD_FILE'
    assert covered[0]['link']['fully_covered'] == 'NOT_MEASURED'
    assert coverage['totals']['text_checked_units'] == 0


def result_source_ok(tmp_path):
    """Number of placed units that name no placement route."""
    story = json.loads((tmp_path / 'story.json').read_text(encoding='utf-8'))
    unexplained = 0
    for segment in story.get('coverage_by_segment') or []:
        for unit in segment.get('units') or []:
            if not unit.get('placed_by'):
                unexplained += 1
    return unexplained


def test_unknown_subject_without_units_reports_unmeasured(tmp_path):
    nodes = [child('node-a', 'topic-x', 'Loose chapter', 'book-p', 10, 30)]
    rows = [row('toc-a', 'Loose chapter', 'book-p', 10, 30)]
    write_subject(tmp_path, nodes, rows)
    # A slug with no registered syllabus tree and no topic node in the skeleton.
    # Geography has a tree now, so a slug that is not registered at all stands
    # for the unmeasured case.
    result = story_coverage.run(tmp_path, 'no-such-subject')
    # The run still writes an explicit empty coverage record (an honest
    # disclosure) instead of returning None: no syllabus tree and no topic
    # nodes means zero units, not silence.
    coverage = result['coverage']
    assert coverage is not None
    assert coverage['syllabus'] is None
    assert coverage['totals']['units'] == 0
    assert coverage['rows'] == []
    assert 'not' in result['units_note'].lower() or result['units_note']
    # A subject with no story segment and no topic node has an empty
    # denominator, so the story gates report NOT_RUN instead of a pass.
    assert result['gates']['ok'] is False
    assert result['gates']['checks']
    assert all(check['state'] == 'NOT_RUN' for check in result['gates']['checks'])
    # The coverage record is disclosed, but it carries no mapped unit.
    written = json.loads((tmp_path / 'coverage.json').read_text(encoding='utf-8'))
    assert written['rows'] == []


def test_run_is_deterministic(tmp_path):
    nodes = [topic('topic-fundamental-rights', 'Fundamental Rights', 0),
             child('node-a', 'topic-fundamental-rights', 'Fundamental Rights and Remedies',
                   'book-p', 10, 30)]
    rows = [row('toc-a', 'Fundamental Rights and Remedies', 'book-p', 10, 30)]
    one, two = tmp_path / 'one', tmp_path / 'two'
    one.mkdir()
    two.mkdir()
    write_subject(one, nodes, rows)
    write_subject(two, nodes, rows)
    story_coverage.run(one, 'polity')
    story_coverage.run(two, 'polity')
    for name in ('story.json', 'coverage.json', 'coverage.md'):
        assert (one / name).read_text(encoding='utf-8') == (two / name).read_text(encoding='utf-8')
