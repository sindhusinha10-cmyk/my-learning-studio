"""Guarded deterministic parsing of a book's printed contents list.

Step 1 used to rebuild a rejected TOC out of whatever lines it could grab: a
numbered run in the front matter, or the first line of every page. That is how
titles such as 'Rajiv Ahir', 'New Delhi 110 058', 'Revised and Enlarged
Edition' or a bare '(v)' became chapter headings.

This module reads the publisher's own contents list instead. It finds the pages
that carry the list, splits every entry into a title and the printed page label
the typesetter printed beside it, and keeps that printed page label in its own
field. It never guesses:

- an entry whose printed page cannot be separated with certainty (a glued digit
  run such as 1857102) keeps the title text, gets printed_label None and the
  split_ambiguous flag;
- an entry whose printed page is known but whose sheet cannot be observed in
  the page ledger keeps printed_label and gets sheet_start None, so it stays a
  GAP row;
- a line that is page furniture (a running header, a roman numeral folio, an
  author name from the title page) is dropped rather than promoted.

The node level contract is explicit and shared with Step 1: a chapter is level
1 and a finer section under a chapter is level 3. A UNIT or PART line is a
division label from the printed page, not a heading, so it never becomes a
node; it only resets the printed page window of the unit it opens and numbers
the chapter rows through their 'unit' field. A printed contents list that names
only sections and no chapter keeps every row at level 1 rather than inventing a
hierarchy the page does not print.

Everything here is deterministic: same text, same result, no model call, no
network, standard library only.
"""

import re

try:
    from . import front_matter
    from . import heading_recovery
    from . import legibility
    from . import topic_dedup
except ImportError:  # pragma: no cover - direct script import path
    import front_matter
    import heading_recovery
    import legibility
    import topic_dedup

MAX_PRINTED_PAGE = 1500
MAX_REGION_ENTRIES = 2000
MAX_TITLE_CHARS = 160
MAX_TITLE_WORDS = 14
HINT_WINDOW = 6
MIN_START_ENTRIES = 5
MIN_EXTEND_ENTRIES = 3
MIN_LABEL_ENTRIES = 10
MIN_UNIT_ANCHORS = 3
MAX_AUTHOR_PAGES = 8

# Three page marker dialects exist in the extracted markdown: '## PDF sheet N',
# '## Page N' and '<!-- page N -->'. front_matter.page_texts knows the first and
# the third only, so a Page dialect volume produced an empty page map and its
# printed contents list stayed unread. This splitter accepts all three.
SHEET_RE = re.compile(
    r'^[ \t]*(?:##[ \t]+(?:PDF[ \t]+sheet|Page)|<!--[ \t]*page)[ \t]*:?[ \t]*([0-9]{1,6})'
    r'[ \t]*(?:-->)?[ \t]*$', re.M | re.I)


def page_texts(text):
    """Map PDF sheet number to its Markdown text, for every marker dialect."""
    body = str(text or '').replace('\r\n', '\n').replace('\r', '\n')
    chunks = SHEET_RE.split(body)
    pages = {}
    for index in range(1, len(chunks), 2):
        try:
            sheet = int(chunks[index])
        except (TypeError, ValueError):
            continue
        pages[sheet] = chunks[index + 1] if index + 1 < len(chunks) else ''
    return pages


OCR_BLOCK_START_RE = re.compile(r'^[ \t]{0,6}#{1,6}[ \t]*OCR additions \(possible repeats', re.I)
# The block ends at the next page marker, source marker or level one or two
# heading. Deeper headings inside the block are the repeated text itself.
OCR_BLOCK_END_RE = re.compile(r'^[ \t]{0,6}(?:#{1,2}[ \t]+\S|<!--[ \t]*(?:source|sheet))', re.I)

# Page furniture that the typesetter repeats at the top of every page.
RUNNING_HEADER_RE = re.compile(r'^(?:table[ \t]+of[ \t]+)?contents[ \t]*$', re.I)
ROMAN_FOLIO_RE = re.compile(r'^(?:[(\[]?[ivxlcdm]{1,7}[)\].]?)$', re.I)
BULLET_RE = re.compile(r'^(?:[zZ\u2022\u00b7\u25aa*])[ \t]+(?=[A-Z])')

# Four page extraction shapes, tried in order. A leader of two or more dots or
# spaces, then a colon glued to the digits, then a closing bracket glued to the
# digits (a two column list prints '2. Lord Cornwallis (1786-1793)15'), then
# digits glued to a word.
DOT_LEADER_RE = re.compile(r'[. ]{2,}([0-9]{1,4})$')
COLON_GLUED_RE = re.compile(r':([0-9]{1,4})$')
PAREN_TAIL_RE = re.compile(r'\)[ \t]*([0-9]{1,4})$')
GLUED_RE = re.compile(r'(?<=[A-Za-z])([0-9]{2,})$')
SPACE_TAIL_RE = re.compile(r'[ \t]([0-9]{1,4})$')
AMBIGUOUS_TAIL_RE = re.compile(r'([0-9]{4,})$')

# The printed list spells its divisions in more than one case ('UNIT 1' and
# 'Unit I'), so the marker tests are case insensitive. A numbered chapter line
# ('12. British India After 1858') is a chapter too, while a dotted section
# number ('1.1') is not, because the dot is not followed by a space.
DIVISION_RE = re.compile(r'^(?:UNIT|PART)[ \t]+(?:[0-9]{1,3}|[IVXLC]{1,7})$', re.I)
CHAPTER_RE = re.compile(r'^(?:Chapter|CHAPTER)[ \t]+[0-9]{1,3}$', re.I)
CHAPTER_NUMBER_RE = re.compile(r'^[0-9]{1,3}[.)][ \t]+[^0-9]')

# Words that leave a printed title hanging, so the next printed line is the
# rest of the same title.
CONTINUATION_TAIL = frozenset((
    'a', 'an', 'and', 'as', 'at', 'by', 'for', 'from', 'in', 'into', 'nor', 'of',
    'on', 'or', 'the', 'to', 'with', 'versus', 'via', 'against', 'between',
    'among', 'over', 'under', 'during', 'within', 'without', 'upon', 'after',
    'before', 'through', 'across', 'per', 'towards',
))
CONTINUATION_HEAD = frozenset((
    'and', 'or', 'of', 'in', 'into', 'to', 'for', 'with', 'the', 'a', 'an',
    'on', 'at', 'by', 'from', 'as',
))
SENTENCE_END = ('.', ';', ':', ',')

# Front matter that is not a chapter: an author credit, an edition statement, a
# publisher label, a city address, a PIN code or a month with a year.
FRONT_MATTER_RE = re.compile(
    r'(?:'
    r'\b(?:editor|editors|author|authors|revised|enlarged|edition|editions|reprint|'
    r'published|publisher|publishers|printed|compiled|copyright)\b'
    r'|\bby\b'
    r'|\bnew[ \t]+delhi\b|\bjanakpuri\b|\bpin[ \t]*code\b'
    r'|\b[0-9]{3}[ \t]?[0-9]{3}\b'
    r'|\b(?:january|february|march|april|may|june|july|august|september|october|'
    r'november|december)[,]?[ \t]+(?:17|18|19|20)[0-9]{2}\b'
    r'|\b(?:books?|publishers?|publications?|press|printers?|enterprises?|'
    r'pvt|private|ltd|limited)\b'
    r'|(?<![A-Za-z])[A-Z]\.[ \t]*[A-Z]'
    r')', re.I)

# A credit line follows one of these words on the title page.
AUTHOR_CUE_RE = re.compile(
    r'^(?:by|with[ \t]+contributions[ \t]+from|contributions[ \t]+by|'
    r'editor|editors|author|authors)[ \t:]*$', re.I)


def _norm(value):
    return re.sub(r'[^a-z0-9]+', ' ', str(value or '').casefold()).strip()


def _clean_title(value):
    # The dot leader that carries the eye to the printed page number is not
    # part of the title, and it is removed before the page number is split off.
    text = legibility.normalize_heading(topic_dedup.strip_dot_leader(value))
    text = BULLET_RE.sub('', text)
    text = text.replace(chr(8211), '-').replace(chr(8212), '-')
    return text.strip(' .;:-')[:MAX_TITLE_CHARS]


def _letters(text):
    return sum(1 for char in text if char.isalpha())


def _ignored_title(title):
    """toc_extractor already owns the list of unusable heading shapes."""
    try:
        from . import toc_extractor
    except ImportError:  # pragma: no cover - direct script import path
        import toc_extractor
    return toc_extractor._ignored_title(title)


def strip_ocr_blocks(text):
    """Remove every OCR addition block and keep a map to the original lines.

    Returns (clean_text, line_map). line_map[i] is the 1-based line number in
    the original text of cleaned line i, so any later finding stays traceable
    to the raw file.
    """
    lines = str(text or '').replace('\r\n', '\n').replace('\r', '\n').splitlines()
    kept = []
    line_map = []
    skipping = False
    for number, line in enumerate(lines, 1):
        if skipping:
            if OCR_BLOCK_END_RE.match(line):
                skipping = False
            else:
                continue
        if OCR_BLOCK_START_RE.match(line):
            skipping = True
            continue
        kept.append(line)
        line_map.append(number)
    return '\n'.join(kept), line_map


def split_entry_line(line):
    """Split one printed contents line into its title and printed page label.

    The four extraction shapes are tried in the order the module docstring
    lists. A glued run of four or more digits is never cut: the whole line
    stays as the title, the page is None and split_ambiguous marks it.
    """
    text = BULLET_RE.sub('', ' '.join(str(line or '').split()))
    if not text:
        return None
    if not _letters(text):
        return dict(title=text, printed_page=None,
                    split_ambiguous=bool(re.fullmatch(r'[0-9]{4,}', text)),
                    method='no_letters')
    match = DOT_LEADER_RE.search(text)
    if match:
        title = _clean_title(text[:match.start()])
        return dict(title=title, printed_page=int(match.group(1)),
                    split_ambiguous=False, method='leader') if title else None
    match = COLON_GLUED_RE.search(text)
    if match:
        title = _clean_title(text[:match.start()])
        return dict(title=title, printed_page=int(match.group(1)),
                    split_ambiguous=False, method='colon_glued') if title else None
    match = PAREN_TAIL_RE.search(text)
    if match:
        title = _clean_title(text[:match.start() + 1])
        if title and _letters(title) >= 2:
            return dict(title=title, printed_page=int(match.group(1)),
                        split_ambiguous=False, method='bracket_glued')
    match = GLUED_RE.search(text)
    if match:
        digits = match.group(1)
        if len(digits) >= 4:
            return dict(title=_clean_title(text), printed_page=None,
                        split_ambiguous=True, method='glued_ambiguous')
        return dict(title=_clean_title(text[:match.start()]), printed_page=int(digits),
                    split_ambiguous=False, method='glued')
    match = SPACE_TAIL_RE.search(text)
    if match:
        title = _clean_title(text[:match.start()])
        if title and _letters(title) >= 2:
            return dict(title=title, printed_page=int(match.group(1)),
                        split_ambiguous=False, method='space_tail')
    match = AMBIGUOUS_TAIL_RE.search(text)
    if match:
        return dict(title=_clean_title(text), printed_page=None,
                    split_ambiguous=True, method='ambiguous_tail')
    return dict(title=_clean_title(text), printed_page=None,
                split_ambiguous=False, method='none')


def author_names(page_map):
    """Names printed under a credit cue on the front pages of this book.

    A title page prints 'by' or 'Editor' and then a person. Those names are not
    chapters even when they look exactly like a two word title, so they are
    collected from the book itself rather than from a hardcoded list.
    """
    names = set()
    for page in sorted(page_map)[:MAX_AUTHOR_PAGES]:
        cue = False
        for raw in str(page_map[page]).splitlines():
            text = ' '.join(raw.split())
            if not text:
                cue = False
                continue
            if AUTHOR_CUE_RE.match(text):
                cue = True
                continue
            if not cue:
                continue
            words = text.split()
            if len(words) > 4 or _letters(text) < 3:
                cue = False
                continue
            if FRONT_MATTER_RE.search(text) and not re.search(r'(?<![A-Za-z])[A-Z]\.[ \t]*[A-Z]', text):
                cue = False
                continue
            names.add(_norm(text))
    return names


def title_is_acceptable(title, names=None):
    """True when a printed line may stand as a TOC title.

    names is the set from author_names(); a title that repeats a credit line is
    front matter, not a chapter.
    """
    text = _clean_title(title)
    if len(text) < 2 or len(text) > MAX_TITLE_CHARS:
        return False
    if len(text.split()) > MAX_TITLE_WORDS:
        return False
    if _letters(text) < 2:
        return False
    if ROMAN_FOLIO_RE.match(text):
        return False
    if _ignored_title(text):
        return False
    if FRONT_MATTER_RE.search(text):
        return False
    if names and _norm(text) in names:
        return False
    return True


def _page_rows(page_map, page):
    return str(page_map.get(page) or '').splitlines()


def _page_profile(page_map, page):
    """(numbered entries, other text lines) of one page.

    A printed contents page is dominated by numbered entries. Body prose that
    happens to contain the word 'index' is not, and the ratio is what separates
    the two shapes.
    """
    entries = 0
    other = 0
    for raw in _page_rows(page_map, page):
        text = BULLET_RE.sub('', ' '.join(raw.split()))
        if not text or RUNNING_HEADER_RE.match(text) or ROMAN_FOLIO_RE.match(text):
            continue
        split = split_entry_line(text)
        if split and split['printed_page'] is not None and _letters(split['title']) >= 3:
            entries += 1
        else:
            other += 1
    return entries, other


def _hint_rows(page_map, page):
    """The first HINT_WINDOW non-empty lines of one page.

    Extracted pages usually open with one to three blank lines (a bare ' ' is a
    blank line too) before the repeated banner, the folio and the printed list
    label. A window counted in raw lines therefore spends itself on the blanks
    and the furniture and never reaches the label, so Vision's per-chapter
    contents plates were invisible and their printed page numbers were lost.
    The window counts text lines instead.
    """
    rows = []
    for raw in _page_rows(page_map, page):
        if not str(raw or '').strip():
            continue
        rows.append(raw)
        if len(rows) >= HINT_WINDOW:
            break
    return rows


def _has_hint(page_map, page):
    rows = _hint_rows(page_map, page)
    for raw in rows:
        if front_matter.CONTENTS_HINT_RE.search(raw or ''):
            return True
    return False


def _has_contents_label(page_map, page):
    """True when the opening lines name the list itself, not just a hint word.

    A two column contents page prints 'CONTENTS' as a plate and then a title
    column and a page column, so most rows leave a page-less title fragment and
    the numbered-entry ratio stays below one half. The label is stronger
    evidence than the ratio, and a body page that merely carries the word
    'index' or 'topics' in a sentence is not a label on its own line.
    """
    for raw in _hint_rows(page_map, page):
        text = ' '.join(str(raw or '').split())
        if RUNNING_HEADER_RE.match(text):
            return True
    return False


def contents_regions(page_map):
    """Pages that print a contents list, with their raw lines kept in order.

    A region opens on a page whose first lines carry a contents hint and that
    prints at least five numbered entries, and grows while the following page
    repeats the hint and still prints three or more entries. At least half of
    the text lines must be numbered entries, so a body page that merely carries
    the word 'index' cannot open a region. A page that prints the word
    'Contents' on a line of its own may open a region with a lower entry share,
    because a two column list leaves most rows as page-less title fragments
    while still printing many numbered entries. The 'Contents' label is kept as
    ordinary text: one region line still stands for one page row, and
    parse_entry_lines needs to see the label to close the plate heading that
    precedes it.
    """
    regions = []
    pages = sorted(page_map)
    index = 0
    while index < len(pages):
        page = pages[index]
        entries, other = _page_profile(page_map, page)
        share = entries / float(entries + other) if (entries + other) else 0.0
        labelled = _has_contents_label(page_map, page)
        opens = (entries >= MIN_START_ENTRIES and entries >= 0.5 * (entries + other))
        if not opens and labelled and entries >= MIN_LABEL_ENTRIES:
            # A clearly labelled list still has to carry many numbered entries;
            # a chapter plate with five sections, or one stray page number on a
            # body page, is not the book's printed contents list.
            opens = share >= 0.2
        if not _has_hint(page_map, page) or not opens:
            index += 1
            continue
        region_pages = [page]
        cursor = index + 1
        while cursor < len(pages):
            following = pages[cursor]
            if following != region_pages[-1] + 1:
                break
            if not _has_hint(page_map, following) and not labelled:
                break
            more, rest = _page_profile(page_map, following)
            # A list opened by a page that prints the 'Contents' label keeps
            # running over pages that carry no repeated hint (Grover's pages
            # drop it after the first sheet), because the printed label on the
            # first page already identifies the list. Its rows are still half
            # title fragments, so the share floor is a little lower there.
            floor = 0.3 if labelled else 0.4
            if more < MIN_EXTEND_ENTRIES or more < floor * (more + rest):
                break
            region_pages.append(following)
            cursor += 1
        lines = []
        rows = []
        for member in region_pages:
            for row, raw in enumerate(_page_rows(page_map, member)):
                text = ' '.join((raw or '').split())
                lines.append(text)
                rows.append((member, row))
        regions.append(dict(start_page=region_pages[0], end_page=region_pages[-1],
                            pages=list(region_pages), lines=lines, rows=rows))
        index = cursor
    return regions


def _division_kind(title):
    text = ' '.join(str(title or '').split())
    if DIVISION_RE.match(text):
        return 'unit'
    if CHAPTER_RE.match(text):
        return 'chapter'
    return None


def _numbered_chapter_cue(title):
    """True when a printed entry carries its own chapter number or label."""
    text = ' '.join(str(title or '').split())
    if not text:
        return False
    return bool(CHAPTER_NUMBER_RE.match(text) or CHAPTER_RE.match(text))


def _entry_is_chapter(title):
    """True when a printed entry names a chapter, not a section under one.

    Three printed shapes count: the numbered chapter line ('12. British India
    After 1858'), a chapter label ('Chapter 8') and an all capital chapter
    title, which is how the publisher distinguishes chapters from their
    sentence case sections. Nothing else is promoted to a chapter.
    """
    text = ' '.join(str(title or '').split())
    if not text:
        return False
    if CHAPTER_NUMBER_RE.match(text):
        return True
    if CHAPTER_RE.match(text):
        return True
    return heading_recovery.is_caps_heading(text)


def _level(kind, chapter_seen):
    """The node level contract: chapter is 1, a finer section is 3."""
    if kind == 'chapter':
        return 1
    return 1 if not chapter_seen else 3


def _fragment_ok(text):
    return (2 <= len(text.split()) <= 6 and _letters(text) >= 4
            and not re.search(r'[0-9]', text) and ':' not in text
            and '(' not in text and ')' not in text
            and not text.endswith(SENTENCE_END))


def _ends_incomplete(title):
    """True when the printed line visibly stops in the middle of a title."""
    words = ' '.join(str(title or '').split()).split()
    if not words:
        return False
    last = words[-1].strip('.,;:()[]"').lower()
    return last in CONTINUATION_TAIL or words[-1].endswith(('-', '/'))


def _repeated_furniture(lines, origins):
    """Page-less lines that the typesetter repeats on more than one page.

    A contents region that runs over several pages prints its banner and
    address row again at the top of every continuation page, and a continued
    plate prints no second 'Contents' label. Those repeats are page furniture,
    never the first half of a wrapped title, and reading the repetition from
    the region itself needs no list of publisher or city names. A genuine
    wrapped title occurs once, so only a line seen on two different pages of
    the same region is excluded.
    """
    if not origins:
        return frozenset()
    pages = {}
    for position, raw in enumerate(lines):
        text = BULLET_RE.sub('', ' '.join(str(raw or '').split()))
        if not text or RUNNING_HEADER_RE.match(text) or ROMAN_FOLIO_RE.match(text):
            continue
        split = split_entry_line(text)
        if split and (split['printed_page'] is not None or split['split_ambiguous']):
            continue
        origin = origins[position] if position < len(origins) else None
        page = origin[0] if origin else None
        pages.setdefault(_norm(text), set()).add(page)
    return frozenset(key for key, seen in pages.items() if len(seen) > 1)


def _can_continue(entry, text):
    """True when a page-less line is the printed remainder of entry's title."""
    title = entry['title']
    if entry.get('printed_page') is None or entry.get('continued_lines', 0) >= 2:
        return False
    if title.endswith(SENTENCE_END):
        return False
    if ':' in text or '(' in text or ')' in text or re.search(r'[0-9]', text):
        return False
    if len(title.split()) + len(text.split()) > MAX_TITLE_WORDS:
        return False
    if _letters(text) < 3:
        return False
    head = text.split()[0].strip('.,;:()[]"').lower()
    tail = title.split()[-1].strip('.,;:()[]"').lower() if title.split() else ''
    if tail in CONTINUATION_TAIL or tail.endswith('-') or tail.endswith('/'):
        return True
    if head in CONTINUATION_HEAD:
        return True
    if heading_recovery.is_caps_heading(title) and heading_recovery.is_caps_heading(text):
        return True
    return False


def parse_entry_lines(lines, origins=None):
    """Entries of one printed contents block, with the guards applied.

    Guards: the printed page must fall in 1..1500, the pages of one unit must
    never step backwards (a new UNIT or PART resets the counter), a wrapped
    line is joined only when the title is visibly unfinished, and a block never
    yields more than 2000 entries.

    A UNIT or PART line is a division label: it opens a new unit, resets the
    monotonic page window and numbers the chapter rows after it through their
    'unit' field. It is never emitted as a node and never glued onto a title.
    A 'Chapter N' label prefixes the title that follows it, because that title
    is the chapter itself. Chapters are level 1 and finer sections level 3; a
    list that prints no chapter cue at all stays flat at level 1. Where the list
    numbers its chapters, an unnumbered all caps row beside them is the printed
    name of a unit (Spectrum prints 'Unit I' then 'SOURCES AND APPROACHES'), so
    it stays division context and is never emitted as a node.
    """
    numbered_chapters = False
    for raw in lines:
        text = BULLET_RE.sub('', ' '.join(str(raw or '').split()))
        if not text:
            continue
        scan = split_entry_line(text)
        if _numbered_chapter_cue(scan['title'] if scan else text):
            numbered_chapters = True
            break
    entries = []
    furniture = _repeated_furniture(lines, origins)
    pending_prefix = None
    pending_chapter = None
    open_index = None
    unit = 0
    last_page = {}
    chapter_seen = False
    for position, raw in enumerate(lines):
        text = BULLET_RE.sub('', ' '.join(str(raw or '').split()))
        origin = origins[position] if origins and position < len(origins) else None
        if not text or RUNNING_HEADER_RE.match(text) or ROMAN_FOLIO_RE.match(text):
            # A printed contents label ends the plate heading. Everything
            # printed above it (a city banner, the address line, a 'Student
            # notes' line, the unnumbered theme title of the chapter) is page
            # furniture, so it is never held as the wrapped first line of the
            # entry that follows the label.
            if text and RUNNING_HEADER_RE.match(text):
                pending_prefix = None
            open_index = None
            continue
        # A division line such as 'UNIT 1' or 'Part II' is a label, not a
        # title with page 1. It is tested before any page is split off.
        marker_kind = _division_kind(text)
        if marker_kind:
            if marker_kind == 'unit':
                unit += 1
                chapter_seen = False
                pending_chapter = None
            else:
                pending_chapter = text
            pending_prefix = None
            open_index = None
            continue
        split = split_entry_line(text)
        page = split['printed_page'] if split else None
        ambiguous = bool(split and split['split_ambiguous'])
        if page is not None and not 1 <= page <= MAX_PRINTED_PAGE:
            # Not a printed page label: an out of range number is part of the
            # title, and no page is invented for it.
            page = None
            ambiguous = True
            split = dict(title=_clean_title(text), printed_page=None,
                         split_ambiguous=True, method='out_of_range')
        kind = _division_kind(split['title'] if split else text)
        if page is None and not ambiguous:
            if open_index is not None and _can_continue(entries[open_index], text):
                entries[open_index]['title'] = _clean_title(entries[open_index]['title'] + ' ' + text)
                entries[open_index]['continued_lines'] = entries[open_index].get('continued_lines', 0) + 1
                continue
            previous = entries[open_index] if open_index is not None else None
            finished = bool(previous) and previous['title'].endswith(SENTENCE_END)
            if _fragment_ok(text) and not finished and _norm(text) not in furniture:
                pending_prefix = text
            open_index = None
            continue
        title = split['title'] if split else text
        if ambiguous and page is None:
            title = _clean_title(text)
        if pending_prefix:
            pending_kind = _division_kind(pending_prefix)
            if pending_kind and kind and pending_kind != kind:
                # The held fragment names a different structure than this line,
                # so it is not a prefix for it.
                pending_prefix = None
            else:
                kind = pending_kind or kind
                title = _clean_title(pending_prefix + ': ' + title)
                pending_prefix = None
        if pending_chapter and kind is None:
            title = _clean_title(pending_chapter + ': ' + title)
            kind = 'chapter'
        pending_chapter = None
        if (numbered_chapters and kind is None and not _numbered_chapter_cue(title)
                and heading_recovery.is_caps_heading(title)):
            # The printed name of a division, not a chapter of the list.
            open_index = None
            continue
        if not title_is_acceptable(title) and not _ends_incomplete(title):
            open_index = None
            continue
        if kind == 'chapter' or _entry_is_chapter(title):
            kind = 'chapter'
            chapter_seen = True
        if page is not None:
            seen = last_page.get(unit)
            if seen is not None and page < seen:
                # A contents list never walks backwards inside one unit.
                open_index = None
                continue
            last_page[unit] = page
        if len(entries) >= MAX_REGION_ENTRIES:
            break
        entries.append(dict(title=title, printed_page=page, split_ambiguous=ambiguous,
                            level=_level(kind, chapter_seen), kind=kind,
                            unit=unit, origin=origin, method=split['method'] if split else 'none'))
        open_index = len(entries) - 1 if page is not None and not ambiguous else None
    # A list that never prints a chapter cue is a flat list, not one chapter
    # with every other row demoted to a section.
    if not any(entry['kind'] == 'chapter' for entry in entries):
        for entry in entries:
            entry['level'] = 1
    # A title that is still visibly unfinished was never completed on the
    # printed page, so it is dropped rather than shown as a broken heading.
    return [entry for entry in entries if not _ends_incomplete(entry['title'])]


def _median(values):
    ordered = sorted(values)
    if not ordered:
        return None
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return int(round((ordered[middle - 1] + ordered[middle]) / 2.0))


def _anchor_tokens(title):
    """Distinctive words of a title, by the rule front_matter already uses."""
    text = re.sub(r'(?<=[A-Za-z])([0-9]{2,4})$', '', str(title or ''))
    words = re.split(r'[^A-Za-z0-9]+', text.lower())
    return [word for word in words if len(word) >= 4 and word not in front_matter.STOPWORDS]


def _text_index(page_map, after_page):
    """Body pages after the contents region, tokenised once for every lookup."""
    index = []
    for page in sorted(page_map):
        if page <= after_page:
            continue
        lowered = ' '.join(str(page_map[page]).lower().split())
        index.append((page, lowered, set(re.split(r'[^a-z0-9]+', lowered))))
    return index


def _anchor(title, index, page_map, after_page):
    """First body page that repeats enough of the title, and the overlap.

    The overlap rule is the one front_matter.locate_title applies. This reader
    keeps its own scan because locate_title forces a floor of pages_total // 8,
    which pushes every early chapter of a long volume to the wrong sheet.
    """
    tokens = set(_anchor_tokens(title))
    if not tokens:
        return None, 0.0
    phrase = ' '.join(str(title or '').lower().split())
    best = (None, 0.0)
    for page, lowered, page_tokens in index:
        overlap = len(tokens & page_tokens) / float(len(tokens))
        if len(phrase) >= 12 and phrase in lowered:
            overlap = 1.0
        if overlap >= 0.6 and overlap > best[1]:
            best = (page, round(overlap, 3))
            if overlap == 1.0:
                break
    if best[0] is not None:
        return best
    try:
        return front_matter.locate_title(title, page_map, after_page=after_page)
    except Exception:
        return None, 0.0


def locate_entries(entries, page_map, after_page):
    """Give every entry a sheet, or leave it a GAP when no page is observed.

    Each entry with a printed page is first looked up in the body text. A unit
    that yields three or more anchors gets a median offset from printed page to
    sheet, which is then used for its rows that had no text anchor of their
    own. Rows outside the page ledger keep printed_label and sheet_start None.
    """
    total_pages = max(page_map) if page_map else 0
    index = _text_index(page_map, after_page)
    anchors = {}
    for row, entry in enumerate(entries):
        entry['sheet_start'] = None
        entry['location_method'] = 'unlocated'
        entry['location_score'] = 0.0
        if not entry.get('printed_page'):
            continue
        sheet, score = _anchor(entry['title'], index, page_map, after_page)
        if sheet is None:
            continue
        entry['text_sheet'] = sheet
        entry['location_score'] = score
        anchors.setdefault(entry['unit'], []).append(row)
        entry['anchor_offset'] = sheet - int(entry['printed_page'])
    offsets = {}
    for unit, rows in anchors.items():
        if len(rows) >= MIN_UNIT_ANCHORS:
            offsets[unit] = _median([entries[row]['anchor_offset'] for row in rows])
    for entry in entries:
        unit = entry['unit']
        if entry.get('printed_page') is None:
            continue
        # A page this entry's own title was observed on outranks a number
        # derived from the unit's median offset. The offset was overwriting the
        # observed sheet for every row in a unit that had three anchors, which is
        # how a computed locator was reported as if it were seen (A-004).
        if entry.get('text_sheet') is not None:
            entry['sheet_start'] = entry['text_sheet']
            entry['location_method'] = 'body_text_match'
            continue
        if unit in offsets:
            sheet = int(entry['printed_page']) + offsets[unit]
            if 1 <= sheet <= total_pages:
                entry['sheet_start'] = sheet
                entry['location_method'] = 'contents_offset'
                entry['location_score'] = round(
                    len(anchors.get(unit, [])) / float(max(1, _unit_total(entries, unit))), 3)
    return entries


def _unit_total(entries, unit):
    return sum(1 for entry in entries if entry['unit'] == unit)


def extract_contents(text, page_map=None):
    """Contents nodes of a book whose front matter prints a contents list.

    Returns the same shape as front_matter.extract so the caller can treat the
    two readers alike: items, method, notes and front_pages. method is
    'printed_contents' when a region was read and 'none' otherwise, in which
    case the caller keeps its existing fallback path.
    """
    result = dict(items=[], method='none', notes=[], front_pages=[])
    cleaned, line_map = strip_ocr_blocks(text)
    removed = max(0, len(str(text or '').splitlines()) - len(line_map))
    result['notes'].append('ocr addition lines removed: ' + str(removed))
    pages = page_texts(cleaned) or (page_map or {})
    if not pages:
        return result
    names = author_names(pages)
    result['notes'].append('front matter credit names excluded: ' + str(len(names)))
    regions = contents_regions(pages)
    result['notes'].append('printed contents regions: ' + str(len(regions)))
    if not regions:
        return result
    starts = _cleaned_offsets(cleaned)
    items = []
    for region in regions:
        entries = parse_entry_lines(region['lines'], region['rows'])
        entries = [entry for entry in entries if title_is_acceptable(entry['title'], names)]
        locate_entries(entries, pages, after_page=region['end_page'])
        for entry in entries:
            origin = entry.get('origin')
            source_line = None
            if origin:
                page, row = origin
                start = starts.get(page)
                if start is not None and start + row < len(line_map):
                    source_line = line_map[start + row]
            items.append(dict(title=entry['title'], level=int(entry['level']),
                              sheet_start=entry['sheet_start'],
                              sheet_end_hint=None,
                              printed_label=entry['printed_page'],
                              split_ambiguous=bool(entry['split_ambiguous']),
                              source='printed_contents',
                              location_method=entry['location_method'],
                              location_score=entry['location_score'],
                              source_line=source_line))
    if not items:
        return result
    result['items'] = items
    result['method'] = 'printed_contents'
    result['front_pages'] = sorted({page for region in regions for page in region['pages']})
    located = sum(1 for item in items if item['sheet_start'] is not None)
    result['notes'].append('contents entries: ' + str(len(items))
                           + '; located: ' + str(located)
                           + '; unlocated: ' + str(len(items) - located))
    ambiguous = sum(1 for item in items if item['split_ambiguous'])
    result['notes'].append('ambiguous printed pages: ' + str(ambiguous))
    return result


def _cleaned_offsets(cleaned):
    """Map sheet number to its 0-based line index in the cleaned text."""
    offsets = {}
    for index, line in enumerate(cleaned.splitlines()):
        match = SHEET_RE.match(line)
        if match:
            offsets[int(match.group(1))] = index + 1
    return offsets
