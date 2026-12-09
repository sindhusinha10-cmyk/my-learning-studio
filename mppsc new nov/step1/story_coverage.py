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


def story_only_gates(story):
    """G-STORY-1 and G-COV-4 when a subject has no coverage artifact yet."""
    checks = []
    problems = validator_guard.check_story_gates(story)
    evidence = validator_guard.check_segment_evidence(story)
    checks.append(dict(check='G-STORY-1', ok=not problems,
                       detail='; '.join(problems) or '%d segment(s) carry provenance' % len(story.get('segments') or [])))
    checks.append(dict(check='G-COV-4', ok=not evidence,
                       detail='; '.join(evidence) or 'every REAL segment carries a source range'))
    return dict(ok=not problems and not evidence, checks=checks)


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
        result['gates'] = story_only_gates(story)
        return result

    translated = _coverage_segments(story, _row_index(nodes, rows))
    prepared_rows = coverage_map.normalise_toc_rows(rows)
    coverage = coverage_map.map_units(units, prepared_rows, segments=translated,
                                      subject=subject, syllabus_file=syllabus_file)
    # Read the linked sheets before the artifact is written, so a row that is credited
    # to a chapter states whether that chapter's own pages carry the unit words. The
    # audit cannot raise the coverage percentage and does not try to.
    link_audit.audit_coverage(coverage)
    paths = coverage_map.write_coverage(root, coverage, segments=translated)
    md_text = Path(paths[1]).read_text(encoding='utf-8')
    gates = validator_guard.run_story_coverage_gates(story, coverage, md_text, minimum=90.0)
    result.update(coverage=coverage, coverage_paths=[str(path) for path in paths],
                  gates=gates,
                  unplaced_overrides=list(getattr(coverage_map, 'last_unplaced_overrides', []) or []))
    return result
