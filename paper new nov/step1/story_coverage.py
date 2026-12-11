"""One run over a prepared subject: story TOC, fiction frames, coverage, gates.

The plan (design/STORY-TOC-AND-COVERAGE-PLAN.md) keeps these three artifacts in
one run:

  story.json    story TOC with REAL segments and declared FICTIONAL frames
  coverage.json map from syllabus unit to story segment, the only source of the
                coverage number
  coverage.md   the table the Owner reads at the gate plus the fiction list

This module only orchestrates. story_builder groups real chapters, fiction
proposes frames for topics with no usable source, coverage_map joins syllabus
units to rows, and validator_guard runs the six gates. A subject with no
syllabus tree falls back to its own topic nodes as design scaffold units, and
that fallback is named in coverage.json so nobody mistakes it for the exam
syllabus. A subject with neither is reported as unmeasured instead of covered.

No file is invented. Segment children are skeleton node ids; coverage needs TOC
row ids, so children are translated by book, sheet range and title before the
coverage join, and any child that cannot be translated simply contributes no
row.
"""
import json
import os
import re
import tempfile
from pathlib import Path

import coverage_map
import fiction
import link_audit
import story_builder
import gap_notifications
import syllabus
import validator_guard

STORY_FILE = 'story.json'
COVERAGE_FILE = 'coverage.json'
COVERAGE_MD = 'coverage.md'
SCAFFOLD_NOTE = ('Topic nodes of this subject skeleton as design scaffold units. '
                 'This is not the exam syllabus.')


def _read_json(path):
    try:
        with Path(path).open('r', encoding='utf-8-sig') as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return None


def _atomic_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=str(path.parent),
                                         prefix=path.name + '.', suffix='.tmp', delete=False)
    try:
        with handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)
            handle.write('\n')
        os.replace(handle.name, path)
    except BaseException:
        try:
            os.unlink(handle.name)
        except OSError:
            pass
        raise


def _norm(value):
    return re.sub(r'[^a-z0-9]+', ' ', str(value or '').casefold()).strip()


def _locator_maps(node):
    items = [item for item in (node.get('source_map') or []) if isinstance(item, dict)]
    if items:
        return items
    start = node.get('sheet_start')
    end = node.get('sheet_end')
    if isinstance(start, int) and isinstance(end, int) and end >= start:
        return [dict(book_id=node.get('book_id'), sheet_start=start, sheet_end=end)]
    return []


def _row_index(nodes, rows):
    """node id -> TOC row id, matched on book, sheet range and title.

    Skeleton rows and TOC rows carry different id namespaces, so a segment
    child cannot be looked up by id. Exact key first, then the same range with
    any title, and nothing when neither matches.
    """
    exact = {}
    loose = {}
    for row in rows:
        title = _norm(row.get('title'))
        for item in _locator_maps(row):
            key = (str(item.get('book_id') or ''), item.get('sheet_start'), item.get('sheet_end'))
            loose.setdefault(key, row.get('id'))
            exact.setdefault(key + (title,), row.get('id'))
    index = {}
    for node in nodes:
        node_id = node.get('id')
        if not node_id:
            continue
        title = _norm(node.get('title'))
        for item in _locator_maps(node):
            key = (str(item.get('book_id') or ''), item.get('sheet_start'), item.get('sheet_end'))
            hit = exact.get(key + (title,)) or loose.get(key)
            if hit:
                index[str(node_id)] = hit
                break
    return index


def _coverage_segments(story, row_index):
    """Story segments with children translated from node ids to TOC row ids."""
    out = []
    for segment in story.get('segments') or []:
        copy = dict(segment)
        copy['children'] = [row_index[str(child)] for child in segment.get('children') or []
                            if str(child) in row_index]
        out.append(copy)
    return out


def _scaffold_units(nodes):
    """Each subject topic node is one design scaffold unit, never the syllabus."""
    units = []
    for node in nodes:
        node_id = str(node.get('id') or '')
        if not node_id.startswith('topic-'):
            continue
        units.append(dict(unit_id=node_id, topic_id=node_id,
                          topic=str(node.get('title') or ''), subtopic=''))
    return units


def _unit_plan(subject, nodes):
    """(units, syllabus_file, note). Real syllabus first, scaffold second."""
    try:
        units, syllabus_file = coverage_map.collect_units(subject)
        if units:
            return units, syllabus_file or ('step1/syllabus/%s.json' % subject), ''
    except (FileNotFoundError, ValueError):
        pass
    units = _scaffold_units(nodes)
    if units:
        return units, 'runtime/step1/%s/skeleton.json topic nodes' % subject, SCAFFOLD_NOTE
    return [], '', 'No syllabus tree and no topic nodes exist for this subject.'


def _story_join(story, coverage):
    """Attach every syllabus unit to the story segment that holds it.

    A unit whose linked row belongs to no segment is reported as unplaced instead
    of being dropped, so the story and the coverage always add up to the same
    number of units.
    """
    rows = [row for row in (coverage.get('rows') or []) if isinstance(row, dict)]
    segments_in = [segment for segment in story.get('segments') or [] if isinstance(segment, dict)]
    # A unit whose chapter is not a child of any topic still belongs to the
    # segment that answers its own syllabus topic, and then to a segment whose
    # cited sheets contain the chapter. Both routes are stated on the row.
    by_title = {}
    for segment in segments_in:
        by_title.setdefault(_norm(segment.get('title')), str(segment.get('id') or ''))
    for row in rows:
        if str(row.get('story_segment') or ''):
            continue
        segment_id = by_title.get(_norm(row.get('topic')), '')
        if segment_id:
            row['story_segment'] = segment_id
            row['story_segment_source'] = 'syllabus_topic_title'
    for row in rows:
        if str(row.get('story_segment') or ''):
            continue
        segment_id = _segment_for_row(row, segments_in)
        if segment_id:
            row['story_segment'] = segment_id
            row['story_segment_source'] = 'sheet_range'
    # Every placed unit must say how it was placed. A unit whose linked chapter is
    # a direct child of a segment was placed by that link, and saying nothing
    # about it left the placement unexplained.
    for row in rows:
        if str(row.get('story_segment') or '') and not str(row.get('story_segment_source') or ''):
            row['story_segment_source'] = 'matched_row_children'
    by_segment = {}
    for row in rows:
        segment_id = str(row.get('story_segment') or '')
        if segment_id:
            by_segment.setdefault(segment_id, []).append(row)
    placed = set()
    segments = []
    counts = {'FULL': 0, 'PARTLY': 0, 'NONE': 0}
    for segment in story.get('segments') or []:
        units = by_segment.get(str(segment.get('id') or ''), [])
        for row in units:
            placed.add(str(row.get('unit_id') or ''))
        tally = {'FULL': 0, 'PARTLY': 0, 'NONE': 0}
        for row in units:
            word = str(row.get('verdict') or 'NONE')
            tally[word] = tally.get(word, 0) + 1
            counts[word] = counts.get(word, 0) + 1
        segments.append(dict(
            segment_id=str(segment.get('id') or ''),
            order=segment.get('order'),
            title=str(segment.get('title') or ''),
            part=str(segment.get('part') or ''),
            beat=str(segment.get('beat') or ''),
            provenance=str(segment.get('provenance') or ''),
            fiction_note=str(segment.get('fiction_note') or ''),
            source_map=[item for item in (segment.get('source_map') or []) if isinstance(item, dict)],
            units=[dict(unit_id=str(row.get('unit_id') or ''),
                        topic=str(row.get('topic') or ''),
                        subtopic=str(row.get('subtopic') or ''),
                        verdict=str(row.get('verdict') or 'NONE'),
                        verdict_reason=str(row.get('verdict_reason') or ''),
                        placed_by=str(row.get('story_segment_source') or ''))
                   for row in units],
            full=tally['FULL'], partly=tally['PARTLY'], none=tally['NONE']))
    unplaced = [dict(unit_id=str(row.get('unit_id') or ''),
                     topic=str(row.get('topic') or ''),
                     subtopic=str(row.get('subtopic') or ''),
                     verdict=str(row.get('verdict') or 'NONE'),
                     reason='no story segment holds the chapter this unit links to')
                for row in rows if str(row.get('unit_id') or '') not in placed]
    overall = {'FULL': 0, 'PARTLY': 0, 'NONE': 0}
    placed_by = {'syllabus_topic_title': 0, 'sheet_range': 0, 'matched_row_children': 0,
                 'unexplained': 0}
    for row in rows:
        word = str(row.get('verdict') or 'NONE')
        overall[word] = overall.get(word, 0) + 1
        if str(row.get('story_segment') or ''):
            key = str(row.get('story_segment_source') or '')
            placed_by[key if key in placed_by else 'unexplained'] += 1
    summary = dict(units=len(rows), full=overall['FULL'], partly=overall['PARTLY'],
                   none=overall['NONE'], segments=len(segments),
                   unplaced_units=len(unplaced), unplaced=unplaced,
                   placed_by=placed_by)
    return dict(segments=segments, summary=summary)


def _segment_for_row(row, segments):
    """The segment whose cited sheets contain this row's own chapter range."""
    for item in row.get('evidence') or []:
        if not isinstance(item, dict):
            continue
        book = str(item.get('book_id') or '')
        start = item.get('sheet_start')
        end = item.get('sheet_end')
        if not book or start is None or end is None:
            continue
        for segment in segments:
            for cited in segment.get('source_map') or []:
                if not isinstance(cited, dict):
                    continue
                if str(cited.get('book_id') or '') != book:
                    continue
                low = cited.get('sheet_start')
                high = cited.get('sheet_end')
                if low is None or high is None:
                    continue
                if int(start) >= int(low) and int(end) <= int(high):
                    return str(segment.get('id') or '')
    return ''


def story_only_gates(story):
    """G-STORY-1 and G-COV-4 when a subject has no coverage artifact yet.

    A subject with no segment and no topic node has nothing for the check to
    look at, so it reports NOT_RUN with the reason instead of a pass on an empty
    denominator.
    """
    checks = []
    problems = validator_guard.check_story_gates(story)
    evidence = validator_guard.check_segment_evidence(story)
    segments = story.get('segments') or []
    empty = not segments and not (story.get('topics') or [])
    reason = getattr(validator_guard, 'EMPTY_STORY_REASON', 'NOT_RUN: nothing to check')
    checks.append(dict(check='G-STORY-1', ok=(False if empty else not problems),
                       state='NOT_RUN' if empty else ('PASS' if not problems else 'FAIL'),
                       detail=(reason + '; ' if empty else '')
                       + ('; '.join(problems) or '%d segment(s) carry provenance' % len(segments))))
    checks.append(dict(check='G-COV-4', ok=(False if empty else not evidence),
                       state='NOT_RUN' if empty else ('PASS' if not evidence else 'FAIL'),
                       detail=(reason + '; ' if empty else '')
                       + ('; '.join(evidence) or 'every REAL segment carries a source range')))
    return dict(ok=bool(not empty and not problems and not evidence), checks=checks,
                story_empty=empty)


def run(root, subject):
    """Build and write story.json, coverage.json and coverage.md for one subject."""
    root = Path(root)
    toc = _read_json(root / 'toc.json') or {}
    skeleton = _read_json(root / 'skeleton.json') or {}
    rows = toc.get('toc') if isinstance(toc.get('toc'), list) else []
    nodes = skeleton.get('nodes') if isinstance(skeleton.get('nodes'), list) else []

    story = story_builder.build_story(nodes, subject,
                                      parts=story_builder.part_map(subject),
                                      beats=story_builder.beat_map(subject))
    unframed = story.get('unframed_topics') or []
    proposals = fiction.propose_fictions(unframed, nodes, subject,
                                         start_order=len(story.get('segments') or []) + 1)
    story = fiction.merge_story(story, proposals)
    story['fiction_refused'] = fiction.refused_fictions(unframed, nodes)
    _atomic_json(root / STORY_FILE, story)

    units, syllabus_file, units_note = _unit_plan(subject, nodes)
    result = dict(subject=subject, story_path=str(root / STORY_FILE),
                  story=fiction.summarize(story), units_source=syllabus_file,
                  units_note=units_note, coverage=None, coverage_paths=[], gates=None,
                  unplaced_overrides=[])
    if not units:
        empty_cov = dict(
            schema='step1.coverage.v1',
            subject=subject,
            syllabus=syllabus_file or None,
            rows=[],
            totals=dict(units=0, covered_real=0, partial=0, gap=0, topic_coverage_pct=None),
            generated_at=str(skeleton.get('generated_at') or ''),
            units_note=units_note,
            story=dict(segments=len(story.get('segments') or [])),
        )
        notice = gap_notifications.build_gap_notification(subject, empty_cov)
        empty_cov['gap_notification'] = notice
        _atomic_json(root / 'gap_notification.json', notice)
        _atomic_json(root / 'coverage.json', empty_cov)
        (root / 'coverage.md').write_text(
            f"# Step 1 syllabus coverage: {subject}\n\n{units_note}\n",
            encoding='utf-8',
        )
        result['coverage'] = empty_cov
        result['coverage_paths'] = [str(root / 'coverage.json'), str(root / 'coverage.md')]
        result['gates'] = story_only_gates(story)
        return result

    translated = _coverage_segments(story, _row_index(nodes, rows))
    book_titles = {
        str(b.get('book_id') or ''): str(b.get('title') or '')
        for b in (toc.get('books') or []) if isinstance(b, dict) and b.get('book_id')
    }
    prepared_rows = coverage_map.normalise_toc_rows(rows)
    for pr in prepared_rows:
        bt = book_titles.get(str(pr.get('book_id') or ''))
        if bt and not pr.get('book_title'):
            pr['book_title'] = bt
    # The coverage record describes this build of the TOC and skeleton, so it
    # carries the same stamp as those two artifacts. Artifact freshness compares
    # the three stamps, and a missing stamp on coverage.json is a real defect.
    coverage = coverage_map.map_units(units, prepared_rows, segments=translated,
                                      subject=subject, syllabus_file=syllabus_file,
                                      generated_at=str(skeleton.get('generated_at') or ''))
    # Read the linked sheets before the artifact is written, so a row that is credited
    # to a chapter states whether that chapter's own pages carry the unit words. The
    # audit cannot raise the coverage percentage and does not try to.
    link_audit.audit_coverage(coverage)
    # Join the story and the coverage at Step 1: each segment lists the syllabus
    # units it answers, with the three-word verdict, and every unit says which
    # segment holds it. The coverage number is not touched by this join.
    join = _story_join(story, coverage)
    coverage['story'] = join['summary']
    story['coverage_by_segment'] = join['segments']
    story['coverage_summary'] = join['summary']
    notice = gap_notifications.build_gap_notification(subject, coverage)
    coverage['gap_notification'] = notice
    _atomic_json(root / 'gap_notification.json', notice)
    _atomic_json(root / STORY_FILE, story)
    paths = coverage_map.write_coverage(root, coverage, segments=translated)
    md_text = Path(paths[1]).read_text(encoding='utf-8')
    gates = validator_guard.run_story_coverage_gates(story, coverage, md_text, minimum=90.0)
    result.update(coverage=coverage, coverage_paths=[str(path) for path in paths],
                  gates=gates, story_join=join['summary'],
                  unplaced_overrides=list(getattr(coverage_map, 'last_unplaced_overrides', []) or []))
    return result
