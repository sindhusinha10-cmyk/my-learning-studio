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

try:
    import legibility
except ImportError:  # package import through step1.*
    from step1 import legibility

SCHEMA_VERSION = 'step1.coverage.v1'

STATUS_COVERED = 'COVERED'
STATUS_PARTIAL = 'PARTIAL'
STATUS_GAP = 'GAP'
CONFIRMED_STATUS = 'CONFIRMED'
DRAFT_STATUS = 'DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION'
# A row whose heading could not be separated from a twin refuses credit (A-004).
STATUS_AMBIGUOUS = 'AMBIGUOUS_HEADING'
# A row whose only sighting is too far from its computed sheet refuses credit too:
# an unconfirmed locator is not evidence of where the chapter is.
STATUS_UNCONFIRMED = 'UNCONFIRMED_LOCATOR'
# A row whose heading a reader cannot read refuses credit as well (A-007). The
# detector lives in step1/legibility.py and is re-applied here, so a row that
# arrives still marked COVERED cannot earn coverage with an unreadable title.
STATUS_UNLEGIBLE = legibility.UNLEGIBLE_STATUS
REFUSED_STATUSES = (STATUS_AMBIGUOUS, STATUS_UNCONFIRMED, STATUS_UNLEGIBLE)

# How the syllabus part check ended for one unit. The check compares the part the
# unit belongs to against the part the linked row sits under. A row with no parent
# heading has no part to compare, so the check does not run and says so, instead of
# quietly borrowing the chapter title as if it were a part.
PART_MATCHED = 'MATCHED'
PART_CONFLICT = 'CONFLICT'
PART_NO_ROW_PART = 'ROW_HAS_NO_PART'
PART_NO_UNIT_PART = 'UNIT_HAS_NO_PART'

PROVENANCE_REAL = 'REAL'
PROVENANCE_FICTIONAL = 'FICTIONAL'
PROVENANCE_NONE = 'NONE'

SEGMENT_PROVENANCE_FICTIONAL = 'FICTIONAL'
SEGMENT_PROVENANCE_MIXED = 'MIXED'

# A link says what a reader may trust about the chapter a unit is credited to. A
# title match can prove that a chapter shares words with a unit and that a real
# locator exists. It cannot prove that the chapter teaches the unit, so the two
# text fields stay NOT_MEASURED until someone actually reads the linked passage.
LINK_LOCATOR_PRESENT = 'PRESENT'
LINK_LOCATOR_MISSING = 'MISSING'
LINK_SCOPE_SATISFIED = 'SATISFIED'
LINK_SCOPE_REFUSED = 'REFUSED'
LINK_SCOPE_NONE = 'NONE'
TEXT_NOT_MEASURED = 'NOT_MEASURED'
TEXT_READ = 'READ'
TEXT_NO_MD_FILE = 'NO_MD_FILE'
TEXT_NO_SHEETS = 'NO_SHEETS'
TEXT_NO_LINK = 'NO_LINK'
WORD_ALL_PRESENT = 'ALL_UNIT_WORDS_IN_LINKED_RANGE'
WORD_SOME_MISSING = 'SOME_UNIT_WORDS_MISSING'
TEXT_UNAVAILABLE = (TEXT_NO_MD_FILE, TEXT_NO_SHEETS)

DASHES = (chr(8211), chr(8212))

# A unit needs two shared specific tokens to count as covered. One shared word is
# a lead worth showing to a reviewer, not proof that a chapter teaches the unit.
COVERED_MIN_SCORE = 2
PARTIAL_MIN_SCORE = 1

# Filled by the most recent map_units call so a caller can report work it asked
# for that could not be placed. Always reset at the start of every call.
last_unplaced_overrides = []
# Status and title of the syllabus tree the last collect_units call loaded, so the
# written report can say what the percentage is a percentage of.
last_syllabus_meta = {}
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
    """First row in toc_rows order that an override names and that has evidence.

    An override is a human placement, not a licence to skip the refusal rules: a
    row whose heading is ambiguous, whose only sighting was too far away, or
    whose heading a reader cannot read, is skipped here exactly as the scored
    path skips it.
    """
    for row in rows:
        if not _row_source_map(row):
            continue
        if str(row.get('status') or '') in REFUSED_STATUSES:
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
        if str(row.get('status') or '') in REFUSED_STATUSES:
            # A heading the section path cannot tell apart from a twin, whose
            # only sighting was far from the computed sheet, or that a reader
            # cannot read, names no confirmed chapter, so it evidences nothing.
            continue
        scope_tokens = row_tokens
        if row.get('chapter_title') or row.get('part_title') or row.get('book_title'):
            scope_tokens = (
                row_tokens
                | topic_spine.specific_tokens(row.get('chapter_title'))
                | topic_spine.specific_tokens(row.get('part_title'))
                | topic_spine.specific_tokens(row.get('book_title'))
            )
        if not topic_spine.scope_satisfied(tokens, scope_tokens):
            continue
        score = len(tokens & row_tokens)
        if score > best_score:
            best_row, best_score = row, score
    return best_row, best_score


def _link_info(unit_tokens, matched, evidence, tokens_by_row):
    """How sound the link between one unit and its matched chapter actually is.

    The Owner asked, for every partial row, whether the coverage is properly linked
    and whether it is complete. These fields answer the first question with what can
    be proved from the data: does the row carry a real locator, which specific words
    were shared, and does the chapter stay inside the scope the unit names. The
    second question is answered by NOT_MEASURED, because no code here has read the
    linked passage, and a shared word in a title is not proof that a chapter teaches
    a subtopic.
    """
    if matched is None:
        return dict(locator=LINK_LOCATOR_MISSING, shared_tokens=[], shared_count=0,
                    scope=LINK_SCOPE_NONE, text_checked=TEXT_NOT_MEASURED,
                    fully_covered=TEXT_NOT_MEASURED, tokens_total=0,
                    tokens_found_count=0, text_match_pct=None)
    row_tokens = tokens_by_row.get(str(matched.get('id') or ''), set())
    shared = unit_tokens & row_tokens
    return dict(
        locator=LINK_LOCATOR_PRESENT if evidence else LINK_LOCATOR_MISSING,
        shared_tokens=sorted(shared),
        shared_count=len(shared),
        scope=(LINK_SCOPE_SATISFIED
               if topic_spine.scope_satisfied(unit_tokens, row_tokens)
               else LINK_SCOPE_REFUSED),
        text_checked=TEXT_NOT_MEASURED,
        fully_covered=TEXT_NOT_MEASURED,
        tokens_total=len(unit_tokens),
        tokens_found_count=0,
        text_match_pct=None,
    )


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
        # A canonical row lists every locator its merged copies carried. Each
        # locator is matched on its own book and sheet range, so one topic that
        # several books teach can be evidenced from any of them, and the stored
        # row stays one entry per topic.
        sources = [item for item in (copy.get('sources') or []) if isinstance(item, dict)]
        if sources:
            items = [dict(book_id=str(item.get('book_id') or ''),
                          sheet_start=_sheet(item.get('sheet_start')),
                          sheet_end=_sheet(item.get('sheet_end')))
                     for item in sources]
            items = [item for item in items
                     if item['book_id'] and item['sheet_start'] is not None
                     and item['sheet_end'] is not None
                     and item['sheet_end'] >= item['sheet_start']]
        copy['source_map'] = items
        prepared.append(copy)
    return prepared


def part_labels(tree):
    """Unit id to the title of the part it belongs to, for one loaded tree."""
    part_of = {}
    if not isinstance(tree, dict):
        return part_of
    for part in tree.get('parts') or []:
        title = ' '.join(str(part.get('title') or '').split())
        for topic in part.get('topics') or []:
            topic_id = str(topic.get('id') or '').strip()
            if topic_id:
                part_of.setdefault(topic_id, title)
            for subtopic in topic.get('subtopics') or []:
                unit_id = str(subtopic.get('id') or '').strip()
                if unit_id:
                    part_of[unit_id] = title
    return part_of


def map_units(units, toc_rows, segments=None, overrides=None, subject='',
              syllabus_file='', part_rule=True, generated_at=''):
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
    # A-007: the legibility rule is re-applied at the credit point, so a row that
    # arrives with any status but an unreadable title can never be matched and
    # can never be credited. The caller's rows are copied, never mutated.
    rows_in = []
    for row in toc_rows or []:
        if not isinstance(row, dict):
            continue
        copy = dict(row)
        legibility.mark_row(copy)
        rows_in.append(copy)
    segments = [segment for segment in segments or [] if isinstance(segment, dict)]
    overrides = overrides or {}

    global last_unplaced_overrides, last_segments
    last_unplaced_overrides = []
    last_segments = [dict(segment) for segment in segments]
    tree_status = str(last_syllabus_meta.get('status') or '')
    segment_owner = _segment_index(segments)
    prepared = [(row, topic_spine.specific_tokens(row.get('title')),
                 _row_source_map(row)) for row in rows_in]
    tokens_by_row = {str(row.get('id') or ''): row_tokens
                     for row, row_tokens, _ in prepared}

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

        # A unit whose syllabus part names a different scope than the row's own
        # part does not count as COVERED. The link stays visible as PARTIAL, so
        # the Owner sees what was credited and what was not. The comparison uses
        # the row's part only: a top-level chapter has no parent part, and using
        # its own title as a part would pretend the check had run.
        part_conflict = False
        part_check = PART_NO_UNIT_PART
        if not part_rule or tree_status != CONFIRMED_STATUS:
            # The comparison is turned off for one measurement on purpose, so the
            # report can show what the rule itself costs. The row says so.
            # A draft tree may inform layout and must not refuse a unit, so the
            # rule also stays off unless the loaded tree is CONFIRMED.
            part_check = 'RULE_OFF'
        elif matched is not None and status == STATUS_COVERED:
            part_tokens = topic_spine.specific_tokens(unit.get('part'))
            path_tokens = topic_spine.specific_tokens(matched.get('part_title'))
            if not part_tokens:
                part_check = PART_NO_UNIT_PART
            elif not path_tokens:
                part_check = PART_NO_ROW_PART
            elif not (part_tokens & path_tokens):
                part_conflict = True
                part_check = PART_CONFLICT
                status = STATUS_PARTIAL
            else:
                part_check = PART_MATCHED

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
            link=_link_info(tokens, matched, evidence, tokens_by_row),
            status=status,
            part_conflict=part_conflict,
            part_check=part_check,
            provenance=provenance,
            counts_as_coverage=bool(status == STATUS_COVERED
                                    and provenance == PROVENANCE_REAL
                                    and evidence
                                    and not part_conflict),
        ))

    return dict(
        schema=SCHEMA_VERSION,
        subject=_clean(subject, 80),
        syllabus=dict(file=str(syllabus_file or ''), units=len(units),
                      status=str(last_syllabus_meta.get('status') or ''),
                      title=_clean(last_syllabus_meta.get('title')),
                      exam_id=str(last_syllabus_meta.get('exam_id') or ''),
                      exam_title=_clean(last_syllabus_meta.get('exam_title')),
                      exam_date=str(last_syllabus_meta.get('exam_date') or ''),
                      exam_url=str(last_syllabus_meta.get('exam_url') or ''),
                      content_sha256=str(last_syllabus_meta.get('content_sha256') or ''),
                      paper_title=_clean(last_syllabus_meta.get('paper_title'))),
        rows=rows,
        totals=compute_totals(rows, segments),
        # The stamp is the build time of the TOC and skeleton this record
        # describes. Artifact freshness compares all three, so a coverage record
        # without a stamp is a real defect. It sits last so the pinned shape of
        # the earlier fields is unchanged.
        generated_at=str(generated_at or '').strip(),
    )


def link_totals(rows):
    """The four link counters, kept apart so an audit can refresh them alone.

    compute_totals needs the story segments as well, and a caller that only audits
    the links must not have to supply segments to avoid zeroing the segment counts.
    """
    rows = [row for row in rows or [] if isinstance(row, dict)]
    links = [row.get('link') for row in rows if isinstance(row.get('link'), dict)]
    return dict(
        link_scope_refused=sum(1 for link in links
                               if link.get('scope') == LINK_SCOPE_REFUSED),
        link_locator_missing=sum(1 for link in links
                                 if link.get('locator') == LINK_LOCATOR_MISSING),
        text_checked_units=sum(1 for link in links if link.get('text_checked') == TEXT_READ),
        text_unavailable_units=sum(1 for link in links
                                   if link.get('text_checked') in TEXT_UNAVAILABLE),
        word_complete_units=sum(1 for link in links
                                if link.get('fully_covered') == WORD_ALL_PRESENT),
        word_absent_units=sum(1 for link in links
                              if link.get('text_checked') == TEXT_READ
                              and not link.get('tokens_found_count')),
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
    totals = dict(
        units=units,
        covered_real=covered_real,
        partial=partial,
        gap=gap,
        topic_coverage_pct=round(100.0 * covered_real / units, 1) if units else 0.0,
        fiction_segments=fiction_segments,
        segments=len(segments),
        # How many units escaped the part check because the linked row printed no
        # parent part. This is visible on purpose: a check that did not run is not
        # a check that passed.
        part_conflict_units=sum(1 for row in rows if row.get('part_conflict')),
        part_unchecked_units=sum(1 for row in rows
                                 if row.get('part_check') == PART_NO_ROW_PART),
    )
    totals.update(link_totals(rows))
    return totals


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


def _link_sentence(row):
    """One row's link stated in words a reader can act on."""
    link = row.get('link') if isinstance(row.get('link'), dict) else {}
    if not link:
        return 'link fields were not recorded for this row'
    if link.get('locator') == LINK_LOCATOR_MISSING:
        return 'no real book and sheet range, so nothing to read'
    words = ', '.join(link.get('shared_tokens') or []) or 'none'
    first = (row.get('evidence') or [{}])[0]
    parts = 'sheets %s-%s' % (first.get('sheet_start'), first.get('sheet_end'))
    scope = ('' if link.get('scope') != LINK_SCOPE_REFUSED
             else '; the chapter is outside the scope this unit names')
    if link.get('text_checked') == TEXT_READ:
        return ('shared word(s): %s; locator %s%s; %s of %s unit word(s) found in the '
                'linked sheets (%s percent), which is a word check and not a judgement '
                'that the unit is taught in full' % (
                    words, parts, scope, link.get('tokens_found_count', 0),
                    link.get('tokens_total', 0), link.get('text_match_pct')))
    return ('shared word(s): %s; locator %s%s; linked text %s, so whether the unit is '
            'taught in full is %s' % (words, parts, scope,
                                      link.get('text_checked'), link.get('fully_covered')))


def _render_link_section(rows, totals):
    """State plainly what the link fields do and do not prove."""
    units = totals.get('units', 0)
    checked = totals.get('text_checked_units', 0)
    lines = ['', '## Link quality', '',
             '%d of %d unit(s) had the linked sheets actually read on this host. Of those, '
             '%d unit(s) have every one of their own words present in the linked text, %d '
             'have some words missing, and %d have none at all, which means the cited pages '
             'do not carry the unit even though a chapter title matched it.'
             % (checked, units, totals.get('word_complete_units', 0),
                checked - totals.get('word_complete_units', 0) - totals.get('word_absent_units', 0),
                totals.get('word_absent_units', 0)),
             'That is a word presence check: it is not a judgement that a chapter teaches '
             'the subtopic in full, and no row in this report claims that. A COVERED row '
             'means a named chapter shares the unit words and carries a real book and sheet '
             'range. That is the whole claim.',
             '',
             '- chapter outside the scope the unit names: %d' % totals.get('link_scope_refused', 0),
             '- no real book and sheet range: %d' % totals.get('link_locator_missing', 0),
             '- linked text actually read: %d' % checked,
             '- linked text not available to read: %d' % totals.get('text_unavailable_units', 0),
             '- every unit word present in the linked text: %d' % totals.get('word_complete_units', 0),
             '- linked text read but no unit word present: %d' % totals.get('word_absent_units', 0),
             '']
    partial = [row for row in rows if isinstance(row, dict)
               and row.get('status') == STATUS_PARTIAL]
    if partial:
        lines.extend([
            '| Topic | Subtopic | Matched chapter | How sound the link is |',
            '| --- | --- | --- | --- |'])
        for row in partial:
            lines.append('| %s | %s | %s | %s |' % (
                _cell(row.get('topic')), _cell(row.get('subtopic')),
                _cell(row.get('matched_row_title')), _cell(_link_sentence(row))))
        lines.append('')
    else:
        lines.extend(['No partial row.', ''])
    return lines


def _syllabus_caveat(coverage):
    """Plain words on what the percentage measures, printed next to the number.

    A reader who quotes the percentage must see in the same place which tree it
    measures and what that tree's status is, or a later quote will call a draft
    tree the official syllabus. The wording is generated from the loaded tree,
    so it cannot drift from the run that produced the number.
    """
    syllabus = coverage.get('syllabus') if isinstance(coverage.get('syllabus'), dict) else {}
    status = str(syllabus.get('status') or '')
    title = _clean(syllabus.get('title')) or 'the syllabus tree this run loaded'
    file_name = str(syllabus.get('file') or 'the subject syllabus file')
    if status == CONFIRMED_STATUS:
        text = ('What this percentage measures: coverage of %s (%s, status %s), '
                'a confirmed official printed structure loaded for this subject. '
                'Read it per tagged paper and per exam, never merged with another '
                'exam or paper into one percentage.'
                % (title, file_name, status))
    elif status == DRAFT_STATUS:
        text = ('What this percentage measures: coverage of %s (%s, status %s). '
                'It is a tree authored in this project, not a confirmed official '
                'printed structure. Do not quote it as official syllabus coverage.'
                % (title, file_name, status))
    else:
        text = ('What this percentage measures: coverage of %s (%s, status %s). '
                'No confirmed status was recorded for this tree, so do not quote '
                'it as official printed syllabus coverage.'
                % (title, file_name, status or 'no status recorded'))
    return text


def _render_markdown(coverage, segments):
    totals = coverage.get('totals') or {}
    lines = ['# Step 1 syllabus coverage: %s' % (_clean(coverage.get('subject')) or 'subject'),
             '',
             'The coverage percentage counts only rows carrying REAL evidence; '
             'a partial row or a fictional segment never raises it.',
             '',
             _syllabus_caveat(coverage),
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
    lines.extend(_render_link_section(coverage.get('rows') or [], totals))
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
    """Thin bridge to the sibling syllabus loader: (units, syllabus_file).

    Every unit also carries the title of the part it belongs to, because the
    part is what a row's section path is checked against (A-004). The tree
    walk stays in syllabus.iter_units; only the part label is added here.
    """
    module = _syllabus_module()
    if module is None:
        return [], ''
    tree = module.load_syllabus(subject)
    units = list(module.iter_units(tree))
    part_of = part_labels(tree)
    for unit in units:
        unit['part'] = part_of.get(str(unit.get('unit_id') or ''), '')
    global last_syllabus_meta
    last_syllabus_meta = syllabus_meta(tree)
    return units, _syllabus_file(module, subject, tree)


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


def syllabus_meta(tree):
    """Status and title of a loaded tree, for the report and the coverage record."""
    if not isinstance(tree, dict):
        return {}
    return dict(status=' '.join(str(tree.get('status') or '').split()),
                title=' '.join(str(tree.get('title') or '').split()),
                exam_id=' '.join(str(tree.get('exam_id') or '').split()),
                exam_title=' '.join(str(tree.get('exam_title') or '').split()),
                exam_date=' '.join(str(tree.get('exam_date') or '').split()),
                exam_url=str(tree.get('exam_url') or tree.get('source') or ''),
                content_sha256=str(tree.get('content_sha256') or ''),
                paper_title=' '.join(str(tree.get('paper_title') or '').split()))
