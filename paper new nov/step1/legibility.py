"""One legibility detector, one home (A-007).

A heading is refused when a reader cannot read it. The rule is deliberately
small and deterministic so the pipeline and any later screen can never disagree
about which headings are unreadable:

  a heading fails when it contains two or more characters that are
    - in the Unicode private use area U+E000 to U+F8FF, or
    - U+FFFD (the replacement character), or
    - in the Mac Roman mojibake set U+2211 U+25CA U+2044 U+2DC U+201A U+0152
      U+0178 U+0192 U+02C7, or
    - in the legacy Devanagari font set listed in LEGACY_FONT_CODEPOINTS.

The Mac Roman set is the measured signature of a PDF text layer extracted
through a broken or absent ToUnicode CMap. U+F8FF (Apple logo) exists only in
the Mac Roman family, which is why a Hindi book extracted through it produced
193,520 junk characters and zero Devanagari.

The legacy Devanagari set is a second, different failure. A Hindi book set in
KrutiDev or a related non-Unicode font carries real bytes, and a text layer that
reads those bytes as Latin text returns strings such as '¬⁄U ÷Ê⁄UÃ ∑§Ê'. The
2026-12-10 polity TOC carried 148 such headings. The books we build now are
English, so this detector does not convert or re-decode anything: a heading in
the legacy font signature is refused as unreadable text. One stray glyph of the
family (a single bullet, a single copyright sign) is decoration and still
passes, because the rule needs two characters before it refuses.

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

# The measured signature of a legacy Devanagari font read as Latin text. Every
# character here is a Latin, punctuation or symbol codepoint that the font uses
# as a glyph slot for a Devanagari character, and none of them is a letter an
# English heading needs in runs of two or more.
LEGACY_FONT_CODEPOINTS = frozenset((
    0x00A1,  # INVERTED EXCLAMATION MARK
    0x00A4,  # CURRENCY SIGN
    0x00A7,  # SECTION SIGN
    0x00A9,  # COPYRIGHT SIGN
    0x00AA,  # FEMININE ORDINAL INDICATOR
    0x00AC,  # NOT SIGN
    0x00B8,  # CEDILLA
    0x00C1,  # LATIN CAPITAL LETTER A WITH ACUTE
    0x00C8,  # LATIN CAPITAL LETTER E WITH GRAVE
    0x00CA,  # LATIN CAPITAL LETTER E WITH CIRCUMFLEX
    0x00D2,  # LATIN CAPITAL LETTER O WITH GRAVE
    0x00E3,  # LATIN SMALL LETTER A WITH TILDE
    0x00E8,  # LATIN SMALL LETTER E WITH GRAVE
    0x00F7,  # DIVISION SIGN
    0x00FF,  # LATIN SMALL LETTER Y WITH DIAERESIS
    0x0152,  # LATIN CAPITAL LIGATURE OE
    0x0178,  # LATIN CAPITAL LETTER Y WITH DIAERESIS
    0x0192,  # LATIN SMALL LETTER F WITH HOOK
    0x02C6,  # MODIFIER LETTER CIRCUMFLEX ACCENT
    0x02C7,  # CARON
    0x02DC,  # SMALL TILDE
    0x201A,  # SINGLE LOW-9 QUOTATION MARK
    0x2022,  # BULLET
    0x2039,  # SINGLE LEFT-POINTING ANGLE QUOTATION MARK
    0x203A,  # SINGLE RIGHT-POINTING ANGLE QUOTATION MARK
    0x2044,  # FRACTION SLASH
    0x2122,  # TRADE MARK SIGN
    0x2211,  # N-ARY SUMMATION
    0x221E,  # INFINITY
    0x25CA,  # LOZENGE
    0xFB01,  # LATIN SMALL LIGATURE FI
    0xFB02,  # LATIN SMALL LIGATURE FL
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
    return point in MOJIBAKE_CODEPOINTS or point in LEGACY_FONT_CODEPOINTS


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


# ---------------------------------------------------------------------------
# Step 1 TOC Heading Normalizer, Truncation/Prose Rejection & Dedup Helpers
# ---------------------------------------------------------------------------
import re as _re
import unicodedata as _unicodedata

_LIGATURE_FIRST = 0xFB00
_LIGATURE_LAST = 0xFB06
_PUA_RE = _re.compile(r"[\uE000-\uF8FF]+")
_TRAILING_STOPWORD_RE = _re.compile(
    r"\b(?:and|or|the|of|in|to|for|with|by|from|on|at|as|into|upon)\s*$",
    _re.IGNORECASE,
)
_BODY_PROSE_PATTERNS = (
    _re.compile(r"\bestablished\b.*\bin\s*$", _re.IGNORECASE),
    _re.compile(r"^himself\s+is\s+the\b", _re.IGNORECASE),
    _re.compile(r"\bwas\s+founded\s+in\s*$", _re.IGNORECASE),
)
_LEADING_NUM_RE = _re.compile(
    r"^(?:(?:chapter|unit|part|section)\s+\d+[:.\-]?\s+|\d+(?:\.\d+)*\.?\s+)",
    _re.IGNORECASE,
)


def has_pua_or_ligature(text):
    """True when text contains any PUA glyph (U+E000..U+F8FF) or Latin ligature (U+FB00..U+FB06)."""
    for ch in str(text or ""):
        cp = ord(ch)
        if PRIVATE_USE_FIRST <= cp <= PRIVATE_USE_LAST:
            return True
        if _LIGATURE_FIRST <= cp <= _LIGATURE_LAST:
            return True
    return False


def normalize_heading(text):
    """Normalize NFKC ligatures (e.g. ffi -> ffi), strip PUA Wingdings bullets, and clean whitespace."""
    s = str(text or "")
    s = _PUA_RE.sub(" ", s)
    s = _unicodedata.normalize("NFKC", s)
    s = s.replace("\u2014", " - ").replace("\u2013", "-")
    s = _re.sub(r"\s+", " ", s).strip()
    s = _re.sub(r"\s*\*+\s*$", "", s).strip()
    return s


def is_truncated_or_prose_heading(text):
    """True when a heading is a comma-truncated fragment, trailing stopword, or incomplete body sentence."""
    s = normalize_heading(text)
    if not s:
        return True
    if s.endswith(","):
        return True
    if _TRAILING_STOPWORD_RE.search(s):
        return True
    for pat in _BODY_PROSE_PATTERNS:
        if pat.search(s):
            return True
    return False


def join_multiline_comma_headings(rows):
    """Join consecutive rows where a multi-line chapter title ended with a trailing comma."""
    joined = []
    i = 0
    items = list(rows or [])
    while i < len(items):
        cur = dict(items[i]) if isinstance(items[i], dict) else items[i]
        if isinstance(cur, dict):
            title = normalize_heading(cur.get("title"))
            while title.endswith(",") and i + 1 < len(items) and isinstance(items[i + 1], dict):
                nxt = items[i + 1]
                same_book = str(cur.get("book_id") or "") == str(nxt.get("book_id") or "")
                same_level = cur.get("level") == nxt.get("level")
                nxt_title = normalize_heading(nxt.get("title"))
                if same_book and same_level and nxt_title and not _LEADING_NUM_RE.match(nxt_title):
                    title = f"{title} {nxt_title}".strip()
                    i += 1
                else:
                    break
            cur["title"] = title
        joined.append(cur)
        i += 1
    return joined


def _strip_heading_number(title):
    return _LEADING_NUM_RE.sub("", normalize_heading(title)).strip().casefold()


def dedup_numbered_headings(rows):
    """Deduplicate near-duplicate numbered vs unnumbered headings (e.g. 'Delhi Manifesto' vs '14.4. Delhi Manifesto')."""
    kept = []
    index_by_key = {}
    for row in rows or []:
        if not isinstance(row, dict):
            kept.append(row)
            continue
        item = dict(row)
        item["title"] = normalize_heading(item.get("title"))
        key = (str(item.get("book_id") or ""), _strip_heading_number(item["title"]))
        if not key[1]:
            continue
        if key in index_by_key:
            prev_idx = index_by_key[key]
            prev = kept[prev_idx]
            # Prefer the cleaner unnumbered title if both refer to the same topic, merging source_map
            prev_numbered = bool(_LEADING_NUM_RE.match(prev.get("title", "")))
            cur_numbered = bool(_LEADING_NUM_RE.match(item.get("title", "")))
            if (prev_numbered and cur_numbered
                    and normalize_heading(prev.get("title", "")).casefold()
                    != normalize_heading(item.get("title", "")).casefold()):
                # Two distinct numbered chapters ('Chapter 1 of X' vs 'Chapter 2
                # of X') share a stripped key but are not near duplicates. Only
                # a numbered/un-numbered pair of the same topic is merged; a
                # second numbered row keeps its own identity so a chapter is
                # never silently dropped.
                kept.append(item)
                continue
            merged_map = list(prev.get("source_map") or [])
            for sm in item.get("source_map") or []:
                if sm not in merged_map:
                    merged_map.append(sm)
            if prev_numbered and not cur_numbered:
                item["source_map"] = merged_map
                kept[prev_idx] = item
            else:
                prev["source_map"] = merged_map
        else:
            index_by_key[key] = len(kept)
            kept.append(item)
    return kept
