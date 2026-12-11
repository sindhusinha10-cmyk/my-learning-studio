"""Give every TOC row its parent path and an observed location (A-004).

A Step 1 row used to name a chapter title and a sheet, and nothing else. Two
different places in a book can hold the same heading string, so a citation
could be credited to the wrong chapter. This module adds the readable chain
(part, chapter, section path) to every row and records what actually proves the
sheet:

  observed_body_heading  a line in the book markdown reads exactly as the row
                         title, and that line sits on the row's sheet. The line
                         number and the found text go into locator_evidence.
  contents_offset        no such line was found, so the sheet stays the number
                         derived from the printed contents list. The contents
                         line is recorded instead, and the row keeps saying the
                         location is computed rather than seen.
  AMBIGUOUS_HEADING      the same title was found at more than one place and the
                         section path cannot separate them, so the row refuses
                         coverage credit. Refusing is the honest outcome here.
  UNCONFIRMED_LOCATOR    the title was seen once, but too far from the computed
                         sheet to adopt. The sighting is kept as evidence, the
                         computed sheet stays, and the row refuses coverage
                         credit: a locator nobody could confirm is not paid for.
  UNLEGIBLE_TEXT         the title is not readable text (A-007). The row records
                         the offending codepoints and the book id, is never
                         matched to a body heading, and refuses coverage credit.
                         A heading a reader cannot read is not evidence of
                         anything.

An observed heading always outranks a computed offset: a row whose only body
heading sits on a different sheet adopts that sheet, and the previous computed
sheet is kept in the evidence so the change can be audited.

Standard library only. No model call, no network, deterministic.
"""

import re

try:
    from . import legibility
except ImportError:  # flat import when only step1 is on sys.path
    import legibility

OBSERVED = 'observed_body_heading'
CONTENTS = 'contents_offset'
AMBIGUOUS = 'AMBIGUOUS_HEADING'
UNCONFIRMED = 'UNCONFIRMED_LOCATOR'
UNLEGIBLE = legibility.UNLEGIBLE_STATUS
UNLOCATED = 'unlocated'
FULL_VOLUME = 'full_volume_binding'

MAX_TITLE_CHARS = 160
MAX_TITLE_WORDS = 14
# A computed sheet may be corrected by an observed heading only inside this many
# sheets. A heading named far from the computed place is kept as evidence and
# never moves the row, because a body line can name a heading anywhere.
ADOPT_WINDOW = 5

# The three page marker dialects the extracted markdown uses.
SHEET_RE = re.compile(
    r'^[ \t]*(?:##[ \t]+(?:PDF[ \t]+sheet|Page)|<!--[ \t]*page)[ \t]*:?[ \t]*([0-9]{1,6})'
    r'[ \t]*(?:-->)?[ \t]*$', re.M | re.I)

# A leading contents number ('7. ', '7.1. ', '12) ') is not part of the title a
# body heading prints, so it is removed for the secondary lookup only.
NUMBER_PREFIX_RE = re.compile(r'^[0-9]{1,3}(?:\.[0-9]{1,3}){0,3}[.)]?[ \t]+')


def normalise(value):
    """Comparable form of a heading: lowercase words, no punctuation."""
    return re.sub(r'[^a-z0-9]+', ' ', str(value or '').casefold()).strip()


def _without_number(value):
    text = str(value or '').strip()
    stripped = NUMBER_PREFIX_RE.sub('', text).strip()
    return stripped or text


def line_sheets(text):
    """Sheet number for every line of the markdown, 1-based line numbers."""
    sheets = {}
    current = None
    for number, line in enumerate(str(text or '').splitlines(), start=1):
        match = SHEET_RE.match(line)
        if match:
            try:
                current = int(match.group(1))
            except (TypeError, ValueError):
                current = None
            sheets[number] = current
            continue
        sheets[number] = current
    return sheets


def observations(text):
    """Heading-shaped lines of one book, indexed by their normalised text.

    A line qualifies when it is short enough to be a heading rather than prose.
    The index is by exact normalised text, so a line of body prose almost never
    matches a row title by accident.
    """
    index = {}
    sheets = line_sheets(text)
    for number, line in enumerate(str(text or '').splitlines(), start=1):
        body = line.strip()
        if not body or body.startswith('#') and not body.startswith('## '):
            continue
        if len(body) > MAX_TITLE_CHARS or len(body.split()) > MAX_TITLE_WORDS:
            continue
        key = normalise(body)
        if not key:
            continue
        index.setdefault(key, []).append(dict(line=number, sheet=sheets.get(number),
                                              text=body))
    return index


def _hits(index, title):
    hits = list(index.get(normalise(title)) or [])
    if hits:
        return hits, 'title'
    stripped = _without_number(title)
    if normalise(stripped) == normalise(title):
        return [], 'title'
    return list(index.get(normalise(stripped)) or []), 'title_without_number'


def _sheet(value):
    if value is None or isinstance(value, bool):
        return None
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if number >= 1 else None


def _ancestry(rows):
    """Fill part_title, chapter_title and section_path from the row levels.

    A row with no parent heading is its own chapter: that is a definition, not a
    claim about the book. Its part stays empty because the book printed no parent
    heading, and the empty string says exactly that. Before, such a row carried
    no chapter title either, so nothing explained its path.
    """
    stack = []
    for row in rows:
        try:
            level = int(row.get('level') or 1)
        except (TypeError, ValueError):
            level = 1
        while stack and stack[-1][0] >= level:
            stack.pop()
        parents = [title for _, title in stack]
        title = str(row.get('title') or '')
        row['part_title'] = parents[0] if parents else ''
        row['chapter_title'] = parents[-1] if parents else title
        row['section_path'] = ' > '.join(parents + [title])
        stack.append((level, title))


def _mark_duplicate_paths(rows):
    """Rows that share a title and a path inside one book cannot be told apart."""
    seen = {}
    for row in rows:
        key = (normalise(row.get('title')), normalise(row.get('section_path')))
        seen.setdefault(key, []).append(row)
    marked = 0
    for key, group in seen.items():
        if not key[0] or len(group) < 2:
            continue
        for row in group:
            if str(row.get('status') or '') == UNLEGIBLE:
                # An unreadable heading is already refused for a stronger reason.
                # Overwriting it with AMBIGUOUS_HEADING would hide the real one.
                continue
            row['status'] = AMBIGUOUS
            row['ambiguous_reason'] = ('same title and same section path on more than one row '
                                       'of this book')
            marked += 1
    return marked


def _mark_unlegible(rows):
    """Refuse every row whose title a reader cannot read (A-007).

    This runs before any body-heading matching, so an unreadable row is never
    matched to a line in the book, never adopts a sheet and never keeps an
    observed locator. The refusal is written on the row itself (status, the
    offending codepoints, the book id) so it cannot be silent, and it is counted
    in the report the caller discloses.
    """
    marked = 0
    for row in rows:
        if str(row.get('status') or '') == UNLEGIBLE:
            marked += 1
            continue
        detail = legibility.mark_row(row)
        if detail is None:
            continue
        row['locator_evidence'] = dict(kind=UNLEGIBLE,
                                       sheet=_sheet(row.get('sheet_start')),
                                       printed_label=row.get('printed_label'),
                                       codepoints=detail['codepoints'],
                                       offending_count=detail['offending_count'],
                                       book_id=detail['book_id'])
        row['location_method'] = UNLEGIBLE
        marked += 1
    return marked


def _rerange(rows, pages_total):
    """Recompute sheet_end from the next row, with the original bounding rule."""
    for position, row in enumerate(rows):
        start = _sheet(row.get('sheet_start'))
        if start is None:
            row['sheet_end'] = None
            continue
        end = None
        for later in rows[position + 1:]:
            later_start = _sheet(later.get('sheet_start'))
            if later_start is None:
                continue
            try:
                later_level = int(later.get('level') or 1)
            except (TypeError, ValueError):
                later_level = 1
            try:
                level = int(row.get('level') or 1)
            except (TypeError, ValueError):
                level = 1
            if later_level <= level:
                end = max(start, later_start - 1)
                break
        if end is None:
            end = max(start, pages_total or start)
        row['sheet_end'] = end


def annotate(rows, text='', pages_total=None):
    """Add the path and the locator evidence to one book's TOC rows.

    rows: the book's TOC rows, in reading order. Mutated in place.
    text: the book markdown, used to observe the headings.
    pages_total: the page ledger count, used only to bound the last range.
    Returns a small report of what changed, for the caller to disclose.
    """
    rows = [row for row in rows or [] if isinstance(row, dict)]
    report = dict(rows=len(rows), observed=0, adopted=0, elsewhere=0, unconfirmed=0,
                  ambiguous=0, contents=0, unlocated=0, reranged=0, unlegible=0)
    if not rows:
        return report
    index = observations(text)
    _ancestry(rows)
    # A-007: refuse unreadable headings before anything can match or credit them.
    report['unlegible'] = _mark_unlegible(rows)
    for row in rows:
        if str(row.get('status') or '') == UNLEGIBLE:
            # Never matched: an unreadable heading names no chapter, so no body
            # line may be adopted for it and no observed locator may be recorded.
            continue
        if row.get('whole_book'):
            row['locator_evidence'] = dict(kind=FULL_VOLUME,
                                           sheet=_sheet(row.get('sheet_start')))
            continue
        hits, matched_by = _hits(index, row.get('title'))
        sheet = _sheet(row.get('sheet_start'))
        same = [hit for hit in hits if sheet is not None and hit.get('sheet') == sheet]
        if same:
            hit = same[0]
            row['locator_evidence'] = dict(kind=OBSERVED, heading_text=hit['text'],
                                           line=hit['line'], sheet=sheet,
                                           matched_by=matched_by, previous_sheet=None)
            row['location_method'] = OBSERVED
            report['observed'] += 1
            continue
        if len(hits) == 1 and hits[0].get('sheet') is not None and sheet is not None \
                and abs(hits[0]['sheet'] - sheet) <= ADOPT_WINDOW:
            hit = hits[0]
            row['locator_evidence'] = dict(kind=OBSERVED, heading_text=hit['text'],
                                           line=hit['line'], sheet=hit['sheet'],
                                           matched_by=matched_by, previous_sheet=sheet)
            row['location_method'] = OBSERVED
            row['sheet_start'] = hit['sheet']
            report['adopted'] += 1
            report['reranged'] += 1
            continue
        if len(hits) == 1 and hits[0].get('sheet') is not None:
            # Seen once, but too far from the computed place to move the row. The
            # sighting is recorded so a reviewer can judge it, and the row refuses
            # coverage credit: the computed sheet was never confirmed.
            hit = hits[0]
            row['locator_evidence'] = dict(kind='heading_seen_elsewhere', heading_text=hit['text'],
                                           line=hit['line'], sheet=sheet,
                                           seen_sheet=hit['sheet'], matched_by=matched_by)
            row['status'] = UNCONFIRMED
            row['ambiguous_reason'] = ('the only sighting of this heading is on sheet %s, more than '
                                       '%d sheets from the computed sheet %s'
                                       % (hit['sheet'], ADOPT_WINDOW, sheet))
            report['elsewhere'] += 1
            report['unconfirmed'] += 1
            continue
        if len(hits) > 1:
            sheets = sorted({hit['sheet'] for hit in hits if hit.get('sheet') is not None})
            row['locator_evidence'] = dict(kind='ambiguous_body_heading',
                                           heading_text=hits[0]['text'],
                                           line=hits[0]['line'], sheet=sheet,
                                           sheets=sheets, previous_sheet=None)
            row['location_method'] = 'ambiguous_body_heading'
            row['status'] = AMBIGUOUS
            row['ambiguous_reason'] = ('the same heading appears on sheets %s and the section '
                                       'path cannot separate them' % ', '.join(str(s) for s in sheets))
            report['ambiguous'] += 1
            continue
        method = str(row.get('location_method') or '')
        row['locator_evidence'] = dict(kind=method or UNLOCATED,
                                       printed_label=row.get('printed_label'),
                                       sheet=sheet)
        if sheet is None:
            report['unlocated'] += 1
        else:
            report['contents'] += 1
    report['ambiguous'] += _mark_duplicate_paths(rows)
    if report['reranged']:
        _rerange(rows, pages_total)
    return report
