"""Honest syllabus-topic coverage for Step 1.

The syllabus tree authored next to this module names every unit a learner must be
taught. The Step 1 rows name the extracted chapters and carry the real book and
sheet ranges those chapters came from. This module joins the two and states, unit
by unit, whether a row actually evidences the unit:

  COVERED  the best eligible row title shares at least two specific tokens
  PARTIAL  exactly one specific token is shared
  GAP      nothing is shared, so the unit has no evidence on this host

Only a row with a usable source_map can evidence anything, so a row that names
the right words but carries no book and sheet range leaves the unit where it was.
Evidence items are copied from the matched row; no sheet number is ever invented.
A unit that only a story segment mentions stays a GAP row with FICTIONAL
provenance, so fiction never raises the number: topic_coverage_pct counts REAL,
evidence-backed COVERED rows only, by construction rather than by a later filter.

Tokenisation is not reimplemented here. It comes from topic_spine.specific_tokens
so the coverage map and the topic spine agree on which words can evidence a topic.
"""
import json
from pathlib import Path

try:
    import topic_spine
except ImportError:  # package import through step1.*
    from step1 import topic_spine

SCHEMA_VERSION = 'step1.coverage.v1'

STATUS_COVERED = 'COVERED'
STATUS_PARTIAL = 'PARTIAL'
STATUS_GAP = 'GAP'

PROVENANCE_REAL = 'REAL'
PROVENANCE_FICTIONAL = 'FICTIONAL'
PROVENANCE_NONE = 'NONE'

SEGMENT_PROVENANCE_FICTIONAL = 'FICTIONAL'
SEGMENT_PROVENANCE_MIXED = 'MIXED'

DASHES = (chr(8211), chr(8212))

# A unit needs two shared specific tokens to count as covered. One shared word is
# a lead worth showing to a reviewer, not proof that a chapter teaches the unit.
COVERED_MIN_SCORE = 2
PARTIAL_MIN_SCORE = 1

# Filled by the most recent map_units call so a caller can report work it asked
# for that could not be placed. Always reset at the start of every call.
last_unplaced_overrides = []
# The segments of the most recent map_units call, kept so write_coverage can name
# the fictional segments without widening the pinned coverage.json shape.
last_segments = []


def _clean(value, limit=400):
    text = ' '.join(str(value or '').split())
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text[:limit]


def _sans_dashes(text):
    """Last guard for the dash rule on generated text."""
    for dash in DASHES:
        text = text.replace(dash, '-')
    return text


def _norm(value):
    return ' '.join(str(value or '').casefold().split())


def unit_text(unit):
    """The text one syllabus unit is scored on: topic plus subtopic."""
    return ' '.join(part for part in (_clean(unit.get('topic')),
                                      _clean(unit.get('subtopic'))) if part)


def unit_tokens(unit):
    """Specific tokens of one unit, through the shared spine tokenizer."""
    return topic_spine.specific_tokens(unit_text(unit))


def _row_source_map(row):
    """Dict copies of a row's locators, or an empty list. Never invents a range."""
    items = []
    for item in row.get('source_map') or []:
        if isinstance(item, dict) and item:
            items.append(dict(item))
    return items


def _segment_provenance(segment):
    return str(segment.get('provenance') or '').upper()


def _segment_index(segments):
    """Row id to owning segment. The first segment that claims a row owns it."""
    index = {}
    for segment in segments:
        for row_id in segment.get('children') or []:
            key = str(row_id or '')
            if key and key not in index:
                index[key] = segment
    return index


def _override_matches(pattern, row):
    """An override names a row id exactly or a lower case substring of the title."""
    text = _norm(pattern)
    if not text:
        return False
    return text == _norm(row.get('id')) or text in _norm(row.get('title'))


def _segment_for_gap(unit_id, tokens, segments):
    """The segment that speaks about a unit no row evidences, or None.

    A row to segment map needs a matched row, and a GAP unit has none. So a GAP
    unit is attached to a segment only when that segment names the unit itself:
    its id equals the unit id, or its title shares the same two specific tokens
    that would have been needed to cover the unit. Anything looser would let an
    unrelated story segment claim a syllabus gap.
    """
    for segment in segments:
        if str(segment.get('id') or '') == unit_id:
            return segment
    for segment in segments:
        shared = tokens & topic_spine.specific_tokens(segment.get('title'))
        if len(shared) >= COVERED_MIN_SCORE:
            return segment
    return None


def _first_override_row(patterns, rows):
    """First row in toc_rows order that an override names and that has evidence."""
    for row in rows:
        if not _row_source_map(row):
            continue
        for pattern in patterns:
            if _override_matches(pattern, row):
                return row
    return None


def _natural_row(tokens, prepared):
    """Best scoring eligible row, ties to the earlier row in toc_rows order.

    A row that does not share the scope the unit names is not eligible: without
    this, "Madhya Pradesh Economy and Development" was covered by an all India
    chapter titled "Development of Education" on one shared word.
    """
    best_row = None
    best_score = 0
    for row, row_tokens, source_map in prepared:
        if not source_map:
            continue
        if not topic_spine.scope_satisfied(tokens, row_tokens):
            continue
        score = len(tokens & row_tokens)
        if score > best_score:
            best_row, best_score = row, score
    return best_row, best_score


def _sheet(value):
    """A 1-based sheet number, or None. A missing bound is never guessed."""
    if value is None or isinstance(value, bool):
        return None
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if number >= 1 else None


def normalise_toc_rows(rows):
    """Copy Step 1 rows, rebuilding source_map from book_id and sheet bounds.

    The extracted TOC rows on this host carry book_id, sheet_start and sheet_end
    and no source_map list, so a caller that wants real evidence converts them
    once with this helper. map_units itself stays strict and treats an empty
    source_map as no evidence at all; this only fills the list from bounds the row
    actually carries, and a row missing a bound or running backwards keeps an
    empty source_map rather than gaining an invented range.
    """
    prepared = []
    for row in rows or []:
        if not isinstance(row, dict):
            continue
        copy = dict(row)
        items = _row_source_map(copy)
        if not items:
            start = _sheet(copy.get('sheet_start'))
            end = _sheet(copy.get('sheet_end'))
            if start is not None and end is not None and end >= start:
                items = [dict(book_id=str(copy.get('book_id') or ''),
                              sheet_start=start, sheet_end=end)]
        copy['source_map'] = items
        prepared.append(copy)
    return prepared


def map_units(units, toc_rows, segments=None, overrides=None, subject='',
              syllabus_file=''):
    """Join syllabus units to Step 1 rows and return the coverage record.

    units: syllabus units from step1/syllabus.py iter_units, each with unit_id,
    topic_id, topic and subtopic.
    toc_rows: Step 1 rows with title, id and source_map.
    segments: optional story segments with id, title, source_map and children row
    ids, plus an optional provenance and fiction_note used by the report.
    overrides: unit_id to a list of row ids or title substrings, for a placement a
    human decided that the token score does not reproduce.
    """
    units = [unit for unit in units or [] if isinstance(unit, dict)]
    rows_in = [row for row in toc_rows or [] if isinstance(row, dict)]
    segments = [segment for segment in segments or [] if isinstance(segment, dict)]
    overrides = overrides or {}

    global last_unplaced_overrides, last_segments
    last_unplaced_overrides = []
    last_segments = [dict(segment) for segment in segments]
    segment_owner = _segment_index(segments)
    prepared = [(row, topic_spine.specific_tokens(row.get('title')),
                 _row_source_map(row)) for row in rows_in]

    rows = []
    for unit in units:
        unit_id = str(unit.get('unit_id') or '')
        tokens = unit_tokens(unit)
        matched = None
        status = STATUS_GAP

        patterns = overrides.get(unit_id)
        if patterns:
            # An override is an explicit placement, so it wins over the score and
            # decides the status itself: COVERED when the override row shares any
            # specific token with the unit text, PARTIAL otherwise. A row is never
            # covered merely because someone asked for it.
            matched = _first_override_row(patterns, rows_in)
            if matched is None:
                last_unplaced_overrides.append(unit_id)
            else:
                shared = tokens & topic_spine.specific_tokens(matched.get('title'))
                status = STATUS_COVERED if shared else STATUS_PARTIAL
        else:
            matched, score = _natural_row(tokens, prepared)
            if score >= COVERED_MIN_SCORE:
                status = STATUS_COVERED
            elif score >= PARTIAL_MIN_SCORE:
                status = STATUS_PARTIAL
            else:
                matched = None

        evidence = _row_source_map(matched) if matched is not None else []
        if not evidence:
            # Without a locator the row cannot stand behind any status.
            matched = None
            status = STATUS_GAP

        if matched is not None:
            segment = segment_owner.get(str(matched.get('id') or ''))
        elif status == STATUS_GAP:
            segment = _segment_for_gap(unit_id, tokens, segments)
        else:
            segment = None
        if matched is not None and evidence:
            provenance = PROVENANCE_REAL
        elif segment is not None and _segment_provenance(segment) in (
                SEGMENT_PROVENANCE_FICTIONAL, SEGMENT_PROVENANCE_MIXED):
            # Nothing real evidences the unit, but a story segment touches it. It
            # is reported as fiction so the gap stays visible and countable.
            provenance = PROVENANCE_FICTIONAL
        else:
            provenance = PROVENANCE_NONE

        rows.append(dict(
            unit_id=unit_id,
            topic_id=str(unit.get('topic_id') or ''),
            topic=_clean(unit.get('topic')),
            subtopic=_clean(unit.get('subtopic')),
            story_segment=str(segment.get('id') or '') if segment else '',
            story_title=_clean(segment.get('title')) if segment else '',
            matched_row_id=str(matched.get('id') or '') if matched is not None else '',
            matched_row_title=_clean(matched.get('title')) if matched is not None else '',
            evidence=evidence,
            status=status,
            provenance=provenance,
            counts_as_coverage=bool(status == STATUS_COVERED
                                    and provenance == PROVENANCE_REAL
                                    and evidence),
        ))

    return dict(
        schema=SCHEMA_VERSION,
        subject=_clean(subject, 80),
        syllabus=dict(file=str(syllabus_file or ''), units=len(units)),
        rows=rows,
        totals=compute_totals(rows, segments),
    )


def compute_totals(rows, segments=None):
    """Totals for one coverage record. Percentages count REAL COVERED rows only."""
    rows = [row for row in rows or [] if isinstance(row, dict)]
    segments = [segment for segment in segments or [] if isinstance(segment, dict)]
    units = len(rows)
    covered_real = sum(1 for row in rows if row.get('counts_as_coverage'))
    partial = sum(1 for row in rows if row.get('status') == STATUS_PARTIAL)
    gap = sum(1 for row in rows if row.get('status') == STATUS_GAP)
    fiction_segments = sum(1 for segment in segments
                           if _segment_provenance(segment) == SEGMENT_PROVENANCE_FICTIONAL)
    return dict(
        units=units,
        covered_real=covered_real,
        partial=partial,
        gap=gap,
        topic_coverage_pct=round(100.0 * covered_real / units, 1) if units else 0.0,
        fiction_segments=fiction_segments,
        segments=len(segments),
    )


def _evidence_cell(evidence):
    if not evidence:
        return 'none'
    parts = []
    for item in evidence:
        book = str(item.get('book_id') or '').strip() or 'unknown'
        start = item.get('sheet_start')
        end = item.get('sheet_end')
        if start is None or end is None:
            parts.append(book)
        else:
            parts.append('%s %s-%s' % (book, start, end))
    return _sans_dashes('; '.join(parts)).replace('|', r'\|')


def _cell(value):
    return _sans_dashes(_clean(value)).replace('|', r'\|') or 'none'


def _depth_line(rows):
    """How many distinct chapters and books stand behind the covered units.

    A percentage alone hides whether the covered units rest on one chapter or on
    a wide library, so the Owner reads the depth next to the number.
    """
    covered = [row for row in rows if isinstance(row, dict) and row.get('counts_as_coverage')]
    chapters = {str(row.get('matched_row_id') or '') for row in covered}
    chapters.discard('')
    books = set()
    for row in covered:
        for item in row.get('evidence') or []:
            if isinstance(item, dict) and item.get('book_id'):
                books.add(str(item['book_id']))
    return ('covered units rest on %d distinct chapter(s) from %d distinct book(s)'
            % (len(chapters), len(books)))


def _render_markdown(coverage, segments):
    totals = coverage.get('totals') or {}
    lines = ['# Step 1 syllabus coverage: %s' % (_clean(coverage.get('subject')) or 'subject'),
             '',
             'The coverage percentage counts only rows carrying REAL evidence; '
             'a partial row or a fictional segment never raises it.',
             '',
             'units: %s' % totals.get('units', 0),
             'covered_real: %s' % totals.get('covered_real', 0),
             'partial: %s' % totals.get('partial', 0),
             'gap: %s' % totals.get('gap', 0),
             'topic_coverage_pct: %s' % totals.get('topic_coverage_pct', 0.0),
             '',
             _depth_line(coverage.get('rows') or []),
             'A covered unit means a named chapter in the library shares the unit '
             'words and carries a real source range. It does not mean the unit is '
             'taught in full, and one chapter can stand behind several units.',
             '',
             '| Topic | Subtopic | Segment | Status | Matched chapter | Evidence | Provenance |',
             '| --- | --- | --- | --- | --- | --- | --- |']
    for row in coverage.get('rows') or []:
        lines.append('| %s | %s | %s | %s | %s | %s | %s |' % (
            _cell(row.get('topic')),
            _cell(row.get('subtopic')),
            _cell(row.get('story_segment')),
            _cell(row.get('status')),
            _cell(row.get('matched_row_title')),
            _evidence_cell(row.get('evidence')),
            _cell(row.get('provenance')),
        ))
    lines.extend(['', '## Fictional segments', ''])
    fiction = [segment for segment in segments
               if _segment_provenance(segment) in (SEGMENT_PROVENANCE_FICTIONAL,
                                                   SEGMENT_PROVENANCE_MIXED)]
    if fiction:
        for segment in fiction:
            note = _sans_dashes(_clean(segment.get('fiction_note')))
            lines.append('- %s: %s' % (_cell(segment.get('id')), note or 'no note given'))
    else:
        lines.append('None.')
    lines.append('')
    return '\n'.join(lines)


def write_coverage(directory, coverage, segments=None):
    """Write coverage.json and coverage.md, returning both paths.

    segments defaults to the segments of the most recent map_units call, so the
    pinned coverage.json shape stays as contracted while the report can still name
    the fictional segments the caller passed in.
    """
    target = Path(directory)
    target.mkdir(parents=True, exist_ok=True)
    if segments is None:
        segments = last_segments
    segments = [segment for segment in segments or [] if isinstance(segment, dict)]

    json_path = target / 'coverage.json'
    payload = json.dumps(coverage, indent=2, sort_keys=False, ensure_ascii=False)
    json_path.write_text(_sans_dashes(payload) + '\n', encoding='utf-8')

    md_path = target / 'coverage.md'
    md_path.write_text(_sans_dashes(_render_markdown(coverage, segments)), encoding='utf-8')
    return json_path, md_path


def _syllabus_module():
    """The sibling syllabus module when this host has it, else None."""
    try:
        import syllabus
    except ImportError:
        try:
            from step1 import syllabus
        except ImportError:
            return None
    return syllabus


def collect_units(subject):
    """Thin bridge to the sibling syllabus loader: (units, syllabus_file)."""
    module = _syllabus_module()
    if module is None:
        return [], ''
    tree = module.load_syllabus(subject)
    return list(module.iter_units(tree)), _syllabus_file(module, subject, tree)


def _syllabus_file(module, subject, tree):
    """The tree path as recorded in coverage.json, relative to the project root.

    The sibling module owns the file locations, so the path is asked from it
    rather than guessed; a tree that carries its own path wins, then the module
    resolver, and no path is invented when neither answers.
    """
    if isinstance(tree, dict):
        for key in ('file', 'syllabus_file', 'path'):
            if tree.get(key):
                return str(tree[key])
    resolver = getattr(module, 'syllabus_path', None)
    if not callable(resolver):
        return ''
    try:
        resolved = Path(resolver(subject)).resolve()
        module_dir = Path(getattr(module, '__file__')).resolve().parent
        return 'step1/' + resolved.relative_to(module_dir).as_posix()
    except (OSError, ValueError):
        return ''
