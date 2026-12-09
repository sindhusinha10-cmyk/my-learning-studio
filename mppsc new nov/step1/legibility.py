"""One legibility detector, one home (A-007).

A heading is refused when a reader cannot read it. The rule is deliberately
small and deterministic so the pipeline and any later screen can never disagree
about which headings are unreadable:

  a heading fails when it contains two or more characters that are
    - in the Unicode private use area U+E000 to U+F8FF, or
    - U+FFFD (the replacement character), or
    - in the Mac Roman mojibake set U+2211 U+25CA U+2044 U+2DC U+201A U+0152
      U+0178 U+0192 U+02C7.

That set is the measured signature of a PDF text layer extracted through a
broken or absent ToUnicode CMap. U+F8FF (Apple logo) exists only in the Mac
Roman family, which is why a Hindi book extracted through it produced 193,520
junk characters and zero Devanagari.

The rule is a heuristic. It catches broken text layers and decorative glyphs.
It does not prove that a heading is meaningful, and it can pass a heading that
is real but useless. It never attempts to repair or re-decode anything: an
unreadable heading is refused, not guessed at.

Standard library only. No model call, no network, no file access, deterministic.
"""


UNLEGIBLE_STATUS = 'UNLEGIBLE_TEXT'

PRIVATE_USE_FIRST = 0xE000
PRIVATE_USE_LAST = 0xF8FF
REPLACEMENT = 0xFFFD

# The measured mojibake signature of the broken Mac Roman text layer.
MOJIBAKE_CODEPOINTS = frozenset((
    0x2211,  # N-ARY SUMMATION
    0x25CA,  # LOZENGE
    0x2044,  # FRACTION SLASH
    0x02DC,  # SMALL TILDE
    0x201A,  # SINGLE LOW-9 QUOTATION MARK
    0x0152,  # LATIN CAPITAL LIGATURE OE
    0x0178,  # LATIN CAPITAL LETTER Y WITH DIAERESIS
    0x0192,  # LATIN SMALL LETTER F WITH HOOK
    0x02C7,  # CARON
))

# One stray glyph is decoration; two or more is a broken text layer.
MIN_OFFENDING_CHARS = 2


def is_offending(char):
    """True when one character is evidence of a broken text layer."""
    try:
        point = ord(char)
    except TypeError:
        return False
    if PRIVATE_USE_FIRST <= point <= PRIVATE_USE_LAST:
        return True
    if point == REPLACEMENT:
        return True
    return point in MOJIBAKE_CODEPOINTS


def offending_codepoints(text):
    """Every offending codepoint in `text`, in first-seen order, duplicates kept."""
    return [ord(char) for char in str(text or '') if is_offending(char)]


def count_offending(text):
    """How many characters of `text` are evidence of a broken text layer."""
    return len(offending_codepoints(text))


def is_unlegible(text):
    """True when a reader cannot read this heading. This is the whole rule."""
    return count_offending(text) >= MIN_OFFENDING_CHARS


def format_codepoint(point):
    """U+XXXX form of one codepoint, used in the recorded reason."""
    try:
        return 'U+%04X' % int(point)
    except (TypeError, ValueError):
        return 'U+????'


def source_book_ids(row):
    """Every book id a row or node actually cites, in first-seen order.

    A consolidated row carries an empty book_id and names its books in
    source_map and source_books instead, so the book id of an unreadable
    heading is read from wherever the row really keeps it. Nothing is invented:
    a row that names no book returns an empty list.
    """
    if not isinstance(row, dict):
        return []
    found = []
    direct = str(row.get('book_id') or '').strip()
    if direct:
        found.append(direct)
    for key in ('source_map', 'source_books'):
        for item in row.get(key) or []:
            if not isinstance(item, dict):
                continue
            book_id = str(item.get('book_id') or '').strip()
            if book_id and book_id not in found:
                found.append(book_id)
    return found


def unlegible_detail(text, row=None, book_id=None):
    """The recorded refusal for an unreadable heading, or None when it reads.

    Returns a dict with status, codepoints (sorted unique, as U+XXXX strings),
    offending_count, book_id (the primary cited book, or an empty string) and
    book_ids (every cited book). The reason is generated from the measurement
    so it cannot drift from the detector that produced it.
    """
    points = offending_codepoints(text)
    if len(points) < MIN_OFFENDING_CHARS:
        return None
    books = source_book_ids(row) if row is not None else []
    if book_id:
        primary = str(book_id)
        if primary not in books:
            books = [primary] + books
    else:
        primary = books[0] if books else ''
    unique = sorted(set(points))
    return dict(
        status=UNLEGIBLE_STATUS,
        codepoints=[format_codepoint(point) for point in unique],
        offending_count=len(points),
        book_id=primary,
        book_ids=list(books),
        reason=('heading is not readable text: %d character(s) from the broken text layer '
                'signature %s; source book %s'
                % (len(points), ' '.join(format_codepoint(point) for point in unique),
                   primary or 'not recorded')),
    )


def mark_row(row, book_id=None):
    """Stamp one TOC row or skeleton node in place when its title is unreadable.

    Returns the recorded detail, or None when the title reads. The previous
    status is kept in `previous_status` so nothing that was already known about
    the row is erased by the refusal.
    """
    if not isinstance(row, dict):
        return None
    detail = unlegible_detail(row.get('title'), row=row, book_id=book_id)
    if detail is None:
        return None
    if 'previous_status' not in row:
        row['previous_status'] = str(row.get('status') or '')
    row['status'] = UNLEGIBLE_STATUS
    row['unlegible_reason'] = detail['reason']
    row['unlegible_codepoints'] = detail['codepoints']
    row['unlegible_offending_count'] = detail['offending_count']
    row['unlegible_book_id'] = detail['book_id']
    row['unlegible_book_ids'] = detail['book_ids']
    return detail
