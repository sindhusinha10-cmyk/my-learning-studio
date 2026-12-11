"""Deterministic Step 1 TOC extraction from Step 0 Markdown and page ledgers."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from datetime import datetime, timezone

try:
    from . import contents_parser
    from . import front_matter
    from . import heading_text
    from . import legibility
    from . import section_path
    from . import topic_dedup
except ImportError:
    import contents_parser
    import front_matter
    import heading_text
    import legibility
    import section_path
    import topic_dedup

SCHEMA_VERSION = 'step1.toc.v1'
# Three page-marker dialects exist in the extracted markdown. The Step 0
# runs that carry a pages.json ledger write "## PDF sheet N". The runs that were
# extracted without a ledger write "## Page N" instead. A third writer emitted
# the marker as an HTML comment, "<!-- page N -->", with no ATX heading at all.
# Recognising only the first spelling silently turned 10335 real headings in 32
# books into page-less GAP nodes, which is why coverage read 1.1 percent; the
# comment dialect made an entire Vision IAS volume look like a heading-less book
# because its single wrapper heading survived filtering and no front matter page
# map could be built. All three spellings name the same thing: the integer PDF
# sheet the following text came from.
SHEET_RE = re.compile(
    r'^[ \t]*(?:##[ \t]+(?:PDF[ \t]+sheet|Page)[ \t]+|<!--[ \t]*page[ \t]*:?[ \t]*|\[[ \t]*Page[ \t]+)'
    r'([0-9]{1,6})[ \t]*(?:-->|\])?[ \t]*$', re.M | re.I)
ATX_RE = re.compile(r'^[ \t]{0,3}(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$')
SETEXT_RE = re.compile(r'^[ \t]{0,3}(=+|-+)[ \t]*$')
SOURCE_RE = re.compile(r'<!--\s*(?:source|sheet)\s*:\s*(.*?)\s*-->', re.I)
PAGE_TITLE_RE = re.compile(r'^(?:PDF[ \t]+sheet|Page)[ \t]+[0-9]{1,6}$', re.I)
TITLE_MAX = 400
IGNORED_PREFIXES = (
    'ocr additions',
    'table of content',
    'list of contents',
    'credits for illustrations',
)
IGNORED_EXACT = {
    'untitled',
    '000',
    'fm',
    'part iii',
    'part ii',
    'part iv',
    'a b c d',
    'table of content',
    'table of contents',
    'list of contents',
    'appendices',
    'appendix',
    'credits for illustrations',
}
# A heading that ends on a function word is a sentence cut off by the page, not
# a chapter name. Four such rows reached the accepted polity skeleton from one
# book's contents block: 'Supremacy of the', 'The Ashok Mehta Committee and',
# 'Effect on the Centre-state Relations While a proclamation of' and 'Himself is
# the chairman of the Business Advisory Committee, the'. The original list held
# only prepositions and conjunctions, so the copulas and articles that end most
# truncated sentences ('is', 'are', 'was', 'a', 'an', 'that', 'which') passed
# through. Punctuation is deliberately not a signal: this corpus also prints
# real chapter names that wrap onto a second line and keep their comma, such as
# 'Chapter 17: Emergence of Swarajists, Socialist Ideas,'.
TRAILING_INCOMPLETE_RE = re.compile(
    r'\b(?:and|or|the|of|in|to|for|with|by|from|on|at'
    r'|as|is|are|was|were|that|which|a|an)\s*$',
    re.I,
)

# Front matter that is not a chapter: an editor credit, an edition statement, a
# publisher label, a city address or a PIN code. A line that matches is debris,
# not a heading, whatever source it arrived through.
FRONT_MATTER_DEBRIS_RE = re.compile(
    r'(?:\beditor\b|\brevised\b|\benlarged\b|\bedition\b|new delhi|'
    r'photostat|spectrum books|pvt|private|ltd|limited|'
    r'\b[0-9]{3}[ \t]?[0-9]{3}\b|janakpuri)', re.I)

# Rows that name the page rather than a chapter. A publisher's own contents
# list can carry a chapter genuinely called 'Contents' or 'Index', so the two
# printed sources are never subjected to the label rules.
STRUCTURAL_TITLES = frozenset({
    'contents',
    'table of content',
    'table of contents',
    'front matter',
    'index',
    'cover',
})
STRUCTURAL_LABELS = frozenset({
    'fm', 'i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x',
})
PRINTED_SOURCES = frozenset({'printed_contents', 'contents_block'})
LABEL_SOURCES = frozenset({'page_heading', 'pdf_outline', 'front_matter'})
CREDIT_SOURCES = frozenset({'front_matter', 'pdf_outline'})
SENTENCE_SOURCES = frozenset({'heading', 'setext', 'page_heading', 'pdf_outline'})
# A book credit line such as 'Spectrum by Rajiv Ahir'. It names an author, not
# a section, and it only ever arrives through the front matter or bookmark
# readers, so a printed chapter that merely contains 'by' is untouched.
CREDIT_LINE_RE = re.compile(r'^.{1,60}\bby\b\s+[A-Z][A-Za-z.]+(?: [A-Z][A-Za-z.]+)+$')
MONTH_YEAR_RE = re.compile(
    r'^(?:January|February|March|April|May|June|July|August|September|October|November|December)'
    r'\s+[0-9]{4}\.?$')
SENTENCE_LABEL_MAX_WORDS = 8
PROSE_MAX_WORDS = 12
NOISE_TITLE_LIMIT = 100


_SENTENCE_STARTERS = ('the ', 'a ', 'an ', 'this ', 'that ', 'it ', 'he ', 'she ',
                      'they ', 'we ', 'you ', 'i ')
_SENTENCE_PREDICATES = frozenset({
    'is', 'are', 'was', 'were', 'be', 'been', 'being', 'has', 'have', 'had',
    'do', 'does', 'did', 'can', 'could', 'will', 'would', 'shall', 'should',
    'may', 'might', 'must', 'means', 'refers', 'states', 'says', 'tells',
    'reads', 'includes', 'covers', 'deals', 'relates', 'concerns', 'provides',
    'defines', 'denotes', 'known', 'called', 'named', 'appointed', 'elected',
    'formed', 'created', 'established', 'founded', 'adopted', 'passed',
    'born', 'died', 'came', 'went', 'took', 'made', 'set', 'put',
})


def _is_body_prose(title):
    """True when a heading reads like a line of running body text.

    Real chapter titles are capitalised noun phrases. Body-text fragments caught
    as ATX/setext headings often start mid-sentence or read like a sentence.
    """
    words = title.split()
    if not words:
        return False
    first = words[0]
    if first and first[0].islower():
        return True
    low = title.lower()
    for starter in _SENTENCE_STARTERS:
        if low.startswith(starter) and len(words) > 3:
            second = words[1].lower() if len(words) > 1 else ''
            if second in _SENTENCE_PREDICATES:
                return True
            break
    if ', ' in title and len(words) > 10:
        return True
    if ' and ' in low and len(words) > 10:
        idx = low.find(' and ')
        if idx > 0 and len(low) - idx - len(' and ') > 6:
            return True
    return False


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def canonical_json(payload):
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def atomic_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    os.replace(temp, path)


def write_toc(toc, path):
    atomic_json(path, toc)


def read_json(path, fallback=None):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return fallback


def _title(value):
    # PUA bullets and ligatures are typesetting, not part of the name, so they
    # are removed before any other rule sees the heading.
    text = ' '.join(heading_text.clean_heading(value).split())
    # A printed contents line ends in a dot leader that carries the eye to the
    # page number: '9. MISCELLANEOUS __________________'. The leader belongs to
    # the typesetter, not to the chapter, and it is removed first so the whole
    # run goes, odd or even. Leaving it on broke deduplication.
    text = legibility.normalize_heading(topic_dedup.strip_dot_leader(text))
    text = text.replace('**', '').replace('__', '').strip()
    text = text.replace(chr(8211), '-').replace(chr(8212), '-')
    # Strip a printed page number the typesetter glued to the end of a title
    # (for example 'The Portuguese in India 22'). Page numbers are 1-3 digits;
    # a four digit run is a year and stays. A real chapter number such as
    # 'Chapter 2' is left alone because 'chapter' heads the exclusion list.
    match = re.search(r' ([0-9]{1,3})$', text)
    if match:
        head = text[:match.start()].strip()
        if len(head) >= 3:
            before = head.split()[-1].lower() if head.split() else ''
            if before not in ('chapter', 'part', 'section', 'unit', 'lesson'):
                text = head
    return text[:TITLE_MAX] or '(untitled)'


def _page_ledger(pages_payload):
    if isinstance(pages_payload, dict):
        raw = pages_payload.get('pages')
        if raw is None and isinstance(pages_payload.get('ledger'), list):
            raw = pages_payload.get('ledger')
    else:
        raw = pages_payload
    records = {}
    if isinstance(raw, list):
        for index, item in enumerate(raw, 1):
            if not isinstance(item, dict):
                continue
            try:
                page = int(item.get('page', index))
            except (TypeError, ValueError):
                page = index
            if page < 1:
                continue
            records[page] = dict(page=page, printed_label=item.get('printed_label'),
                                  native_chars=item.get('native_chars'), route=item.get('route'),
                                  flags=list(item.get('flags') or []) if isinstance(item.get('flags'), list) else [])
    total = max(records) if records else 0
    if isinstance(pages_payload, dict):
        try:
            declared = int(pages_payload.get('page_count') or pages_payload.get('pages_total') or 0)
            total = max(total, declared)
        except (TypeError, ValueError):
            pass
    for page in range(1, total + 1):
        records.setdefault(page, dict(page=page, printed_label=None, native_chars=None, route=None, flags=[]))
    return records, total


def _ignored_title(title):
    clean = ' '.join(str(title or '').split())
    if len(clean) <= 1:
        return True
    if re.fullmatch(r'[\d\W_]+', clean):
        return True
    low = clean.lower()
    if low in IGNORED_EXACT or any(low.startswith(prefix) for prefix in IGNORED_PREFIXES):
        return True
    if TRAILING_INCOMPLETE_RE.search(clean):
        return True
    if FRONT_MATTER_DEBRIS_RE.search(clean):
        return True
    return False


def _normalised_label(value):
    return ' '.join(str(value or '').lower().split())


def _row_is_noise(item):
    """True when an assembled row is page furniture, a credit line or prose.

    Every test is a generic text rule; no book id or known title is listed. The
    printed sources (a publisher's own contents list and a chapter contents
    block) keep their rows: a genuine chapter can be named 'Contents', 'Index'
    or contain the word 'by', and dropping such a row would erase real
    structure.

    A truncated sentence fragment is the one exception, and it applies to every
    source including the printed ones. A contents block prints the heading as
    the page broke it, so a line ending on 'the' or 'and' is the first line of a
    wrapped body sentence, not a chapter. Those rows were reaching the accepted
    skeleton from a book whose contents block lists running prose.
    """
    title = ' '.join(str(item.get('title') or '').split())
    source = str(item.get('source') or '')
    label = _normalised_label(title)
    if TRAILING_INCOMPLETE_RE.search(title):
        return True
    if source not in PRINTED_SOURCES and label in STRUCTURAL_TITLES:
        return True
    if source in LABEL_SOURCES and label in STRUCTURAL_LABELS:
        return True
    if source in CREDIT_SOURCES:
        credit = title.strip(' \t.,;:()[]{}"\'')
        if CREDIT_LINE_RE.match(credit):
            return True
    if len(title) > NOISE_TITLE_LIMIT:
        return True
    if source in SENTENCE_SOURCES:
        if MONTH_YEAR_RE.match(title):
            return True
        words = title.split()
        if title.endswith('.') and len(words) > SENTENCE_LABEL_MAX_WORDS:
            return True
        # A page first line or markdown heading this long is running prose that
        # was caught as a heading, never a section name.
        if len(words) > PROSE_MAX_WORDS:
            return True
        if _is_body_prose(title):
            return True
    return False


def _sanitise_items(items):
    """Join comma-split headings, drop noise/truncated prose rows, and dedup numbered siblings."""
    joined = legibility.join_multiline_comma_headings(items)
    kept = [
        item for item in joined
        if not _row_is_noise(item)
        and not legibility.is_truncated_or_prose_heading(item.get('title'))
    ]
    deduped = legibility.dedup_numbered_headings(kept)
    return deduped, len(items) - len(deduped)




GENERIC_CHAPTER_RE = re.compile(r'^Modern India Chapter\s+(\d+)$', re.I)


def _enrich_generic_chapters(items):
    """Give bare chapter headings a descriptive subtitle taken from their own body.

    A heading such as 'Modern India Chapter 2' carries no meaning for a reader or
    for the review packet. The first real subsection under it in the same book is
    descriptive content, so it becomes the subtitle. Nothing is invented: when the
    book offers no subsection, the heading is left exactly as found.
    """
    for index, item in enumerate(items):
        title = ' '.join(str(item.get('title') or '').split())
        match = GENERIC_CHAPTER_RE.match(title)
        if not match:
            continue
        level = int(item.get('level') or 1)
        for following in items[index + 1:]:
            if int(following.get('level') or 1) <= level:
                break
            candidate = ' '.join(str(following.get('title') or '').split())
            if not candidate or GENERIC_CHAPTER_RE.match(candidate) or _ignored_title(candidate):
                continue
            if 3 <= len(candidate) <= 120:
                item['title'] = f'{title}: {candidate}'
            break
    return items

def _setext_underline_is_heading(text, underline):
    """True when a setext underline is long enough to mark a heading.

    A PDF to Markdown converter also writes a short run of dashes under a cell or a
    label that it has no heading for. Those runs are separator rules: "Continuing"
    over a single hyphen is a table rule, not a chapter. A real setext underline is
    at least three characters and at least half as long as the text above it, which
    is the shape a converter writes for a heading.
    """
    run = str(underline or '').strip()
    body = str(text or '').strip()
    if len(run) < 3 or not body:
        return False
    return len(run) * 2 >= len(body)


def _parse_markdown(text, pages):
    lines = text.splitlines()
    items = []
    markers = []
    current_sheet = None
    current_comment = None
    index = 0
    while index < len(lines):
        line = lines[index]
        marker = SHEET_RE.match(line)
        if marker:
            current_sheet = int(marker.group(1))
            markers.append(current_sheet)
            current_comment = None
            index += 1
            continue
        source = SOURCE_RE.search(line)
        if source:
            current_comment = _title(source.group(1))
            index += 1
            continue
        atx = ATX_RE.match(line)
        setext = None
        if atx:
            title = _title(atx.group(2))
            if PAGE_TITLE_RE.match(title) or _ignored_title(title):
                index += 1
                continue
            items.append(dict(title=title, level=min(4, len(atx.group(1))), sheet_start=current_sheet,
                              source='heading', source_comment=current_comment, line=index + 1))
            current_comment = None
            index += 1
            continue
        if (index + 1 < len(lines) and SETEXT_RE.match(lines[index + 1]) and line.strip()
                and _setext_underline_is_heading(line, lines[index + 1])):
            previous = items[-1] if items else None
            if not (previous and previous['line'] == index and previous['source'] == 'setext'):
                title = _title(line)
                if not PAGE_TITLE_RE.match(title) and not _ignored_title(title):
                    level = 1 if '=' in lines[index + 1] else 2
                    items.append(dict(title=title, level=level, sheet_start=current_sheet, source='setext',
                                      source_comment=current_comment, line=index + 1))
                    current_comment = None
                    index += 2
                    continue
        index += 1
    markers = sorted(set(markers))
    return items, markers


def _plate_key(value):
    return re.sub(r'[^a-z0-9]+', ' ', str(value or '').casefold()).strip()


# A numbered row of a chapter contents plate: '1. Social Legislation' or
# '2.1 Peasant Uprisings'. The closing punctuation and page label are optional
# because some plates repeat headings that carry no printed page.
_SECTION_LINE_RE = re.compile(r'^[0-9]{1,3}(?:\.[0-9]{1,3})?[.)]?[ \t]+\S')


def _named_by_front_list(plate_title, front_titles):
    """True when the front contents list already names this printed title."""
    key = _plate_key(plate_title)
    if len(key) < 4:
        return False
    for title in front_titles:
        other = _plate_key(title)
        if not other:
            continue
        if key == other:
            return True
        if len(other) >= 6 and other in key:
            return True
        if len(key) >= 6 and key in other:
            return True
    return False


def _chapter_plate_sheets(page_map, front_pages, front_titles):
    """Sheets that open a chapter with a contents plate of its own.

    A chapter opening prints the chapter title, then a 'Contents' label on a
    later line, then the numbered section rows. The lines above the label are
    page furniture (a running banner), so the plate title is the line directly
    above the label. A repeated running header prints 'Contents' as the first
    text line of a page, which is page furniture and never a plate. Pages of
    the front contents region are the list itself, not plates. A plate that
    only repeats a chapter the front list already names adds no structure, so
    it is not counted: a genuine front list is never dropped because a chapter
    repeats one of its titles.
    """
    listed = set(front_pages or ())
    after = max(listed) if listed else 0
    plates = []
    for page in sorted(page_map):
        if page <= after or page in listed:
            continue
        rows = [' '.join(str(raw or '').split()) for raw in str(page_map[page] or '').splitlines()]
        rows = [row for row in rows if row]
        label = None
        for index, row in enumerate(rows):
            if index == 0:
                continue
            if contents_parser.RUNNING_HEADER_RE.match(row):
                label = index
                break
        if label is None:
            continue
        numbered = 0
        for row in rows[label + 1:]:
            split = contents_parser.split_entry_line(row)
            if (split and split['printed_page'] is not None) or _SECTION_LINE_RE.match(row):
                numbered += 1
        if numbered < 2:
            continue
        if _named_by_front_list(rows[label - 1], front_titles):
            continue
        plates.append(page)
    return plates


def _printed_label(item, sheet, pages):
    """The printed page label a reader can actually observe for one row.

    The printed contents reader parsed the label from the list itself and it is
    copied unchanged. A row from a contents block has no parsed label, so the
    only other observed value is the page ledger's own printed_label for the
    anchored sheet. When neither exists the row stays null; a number is never
    derived from the sheet index or from the title.
    """
    value = item.get('printed_label')
    if value is not None:
        return value
    record = pages.get(sheet) if sheet is not None else None
    return (record or {}).get('printed_label')


def extract_book(md_path, pages_path, book_id, title, generated_at=None, pdf_path=None, router=None):
    md_path = Path(md_path)
    pages_path = Path(pages_path)
    blockers = []
    if not md_path.is_file():
        blockers.append('book.md is missing')
    if not pages_path.is_file():
        blockers.append('pages.json is missing')
    md_bytes = md_path.read_bytes() if md_path.is_file() else b''
    text = md_bytes.decode('utf-8', errors='replace')
    pages_payload = read_json(pages_path, {}) if pages_path.is_file() else {}
    pages, pages_total = _page_ledger(pages_payload)
    ledger_present = pages_total > 0 or bool(pages)
    items, markers = _parse_markdown(text, pages)
    # A ledger file can exist and hold zero pages: work/subjects keeps such an
    # empty placeholder for books whose extraction never wrote a ledger. The
    # inline sheet markers are then the only page evidence in the file, so the
    # page count comes from them and the note below says so. No page number is
    # invented, and the missing ledger stays a blocker.
    pages_from_markers = False
    if not ledger_present and markers:
        pages_total = max(markers)
        pages = {page: dict(page=page, printed_label=None, native_chars=None,
                            route='sheet_marker', flags=['PAGE_COUNT_FROM_SHEET_MARKERS'])
                 for page in range(1, pages_total + 1)}
        pages_from_markers = True
    # The Step 0 markdown writer opens every book.md with an unmarked wrapper
    # heading that merely repeats the file title before the first '## PDF sheet'
    # marker. It is document framing, not a chapter: keeping it turns the book
    # title of every mapped book into a page-less GAP row.
    def _norm_title(value):
        return re.sub(r'[^a-z0-9]+', ' ', str(value or '').casefold()).strip()

    def _is_wrapper(heading):
        # The unmarked wrapper heading repeats the file title. Sanitisers append
        # words such as 'unlocked' to that title, so an equality test let the
        # wrapper survive and hid the fact that the book had no other heading.
        # A whole-word prefix in either direction is the same repetition.
        text = _norm_title(heading)
        if not text:
            return False
        for key in wrapper_keys:
            if not key:
                continue
            if text == key or text.startswith(key + ' ') or key.startswith(text + ' '):
                return True
        return False

    wrapper_keys = {_norm_title(title), _norm_title(Path(md_path).stem)}
    first_marked = next((idx for idx, item in enumerate(items) if item['sheet_start'] is not None), None)
    if first_marked:
        items = [item for idx, item in enumerate(items)
                 if not (idx < first_marked and item['sheet_start'] is None
                         and _is_wrapper(item['title']))]
    elif markers:
        # Every remaining heading sits before the first page marker, so it is
        # document framing, not a chapter. Drop only the wrapper repeats; any
        # other unmarked heading keeps its GAP row and its title untouched.
        items = [item for item in items
                 if not (item['sheet_start'] is None and _is_wrapper(item['title']))]
    if md_path.is_file() and not ledger_present and not markers:
        blockers.append('No pages.json ledger and no inline PDF sheet markers: headings are left'
                        ' without page locators and become GAP rows; no page number is invented.')
    # A heading that merely repeats the book title is document framing, not a
    # chapter, wherever it appears in the file. Drop it so the book is never its
    # own topic.
    book_norm = _norm_title(title)
    items = [item for item in items
             if not (book_norm and _norm_title(item['title']) == book_norm)]
    items = _enrich_generic_chapters(items)
    page_map = front_matter.page_texts(text)
    # A book whose only heading repeats its own title, or that has no heading at
    # all, carries no readable structure. Read its front matter instead of
    # degrading the whole book to one title node.
    def _norm(value):
        return re.sub(r'[^a-z0-9]+', ' ', str(value or '').lower()).strip()

    degenerate = (not items) or (len(items) == 1 and items[0].get('sheet_start') is None
                                 and _norm(items[0].get('title')) == _norm(title))
    front = None
    origin = 'headings'
    # The publisher's own printed contents list is the best structure evidence
    # any book here has, and it carries the printed page label of every entry.
    # It is read before the heading and front matter paths, because a book whose
    # only markdown headings are OCR debris is not degenerate by count while its
    # printed list is complete. A volume that prints a Contents-labelled plate
    # at a chapter opening further on keeps the block reader instead: those
    # plates name chapters the front list does not, and the blocks then cover
    # the whole book.
    contents = contents_parser.extract_contents(text, page_map)
    contents_skip = None
    if contents['items']:
        chapter_plates = _chapter_plate_sheets(
            page_map, contents.get('front_pages'),
            [row.get('title') for row in contents['items']])
        if len(chapter_plates) >= 2:
            # A volume whose chapters open with their own contents plates is
            # read through the block reader instead. A repeated 'Contents'
            # running header and a plate that repeats a chapter the front list
            # already names are not counted, so a real front list stays used.
            contents_skip = ('printed contents list skipped: chapter contents plates at sheets '
                             + ', '.join(str(page) for page in chapter_plates)
                             + ' open chapters the front list does not name')
            contents = None
    if contents and contents['items']:
        items = [dict(title=row['title'], level=int(row.get('level') or 1),
                      sheet_start=row.get('sheet_start'), source='printed_contents',
                      source_comment=None, line=row.get('source_line') or 0,
                      printed_label=row.get('printed_label'),
                      location_method=row.get('location_method'),
                      location_score=row.get('location_score')) for row in contents['items']]
        origin = 'printed_contents'
        front = contents
    elif degenerate:
        front_matter_result = front_matter.extract(text, page_map, pdf_path=pdf_path, router=router)
        if front_matter_result['items']:
            front = front_matter_result
            origin = front['method']
            items = [dict(title=row['title'], level=int(row.get('level') or 1),
                          sheet_start=row.get('sheet_start'), source=row.get('source') or origin,
                          source_comment=None, line=0,
                          sheet_end_hint=row.get('sheet_end_hint'),
                          printed_label=row.get('printed_label'),
                          location_method=row.get('location_method'),
                          location_score=row.get('location_score')) for row in front['items']]
        else:
            # No printed contents list and no front matter structure could be
            # read. The first line of a page is page furniture, not a chapter
            # list: collecting those lines turned a slide deck or a two page
            # infographic into a fabricated chapter tree, which the Owner
            # rejected. The volume is bound as one honest full-volume region
            # instead, and the blocker states that no structure is claimed.
            front = front_matter_result
            if text.strip() and (pages_total or markers):
                items = [dict(title=_title(title), level=1,
                              sheet_start=min(markers) if markers else 1,
                              source='book_binding', source_comment=None, line=0,
                              whole_book=True, location_method='full_volume_binding')]
                origin = 'book_binding'
                blockers.append('No printed contents list or readable chapter headings were found'
                                ' in this volume; it is bound as one region and no chapter'
                                ' structure is claimed.')
            else:
                origin = front['method']
    items, dropped_rows = _sanitise_items(items)
    if not items and text.strip() and (pages_total or markers):
        # Every assembled row was page furniture, a credit line or prose. The
        # book keeps one honest region and the blocker says why no chapter is
        # claimed, instead of an empty table of contents.
        items = [dict(title=_title(title), level=1,
                      sheet_start=min(markers) if markers else 1,
                      source='book_binding', source_comment=None, line=0,
                      whole_book=True, location_method='full_volume_binding')]
        origin = 'book_binding'
        blockers.append('No readable chapter heading survived in this volume; it is bound as'
                        ' one region and no chapter structure is claimed.')
    if origin == 'page_headings':
        blockers.append('No printed contents page was found in the front matter; chapter nodes come'
                        ' from the first heading line of each page, so a section listed away from a'
                        ' page opening may be missed.')
    edition = front_matter.edition_evidence(page_map)
    if not items and not blockers:
        items.append(dict(title=_title(title), level=1,
                          sheet_start=(min(markers) if markers else 1) if (pages_total or markers) else None,
                          source='book_binding', source_comment=None, line=0,
                          whole_book=bool(pages_total or markers),
                          location_method='full_volume_binding' if (pages_total or markers) else None))
    for marker in markers:
        if not ledger_present:
            # Without a page ledger the marker lines are themselves the only
            # visible page evidence; the missing ledger is already a blocker and
            # the three-book marker verification authorizes their use.
            continue
        if marker > pages_total:
            blockers.append('PDF sheet ' + str(marker) + ' is outside the page ledger')
        elif marker not in pages:
            blockers.append('PDF sheet ' + str(marker) + ' is missing from the page ledger')
    last_marker = max(markers) if markers else 0
    toc = []
    for position, item in enumerate(items):
        identifier = 'toc-' + hashlib.sha256(canonical_json([book_id, position, item['title'], item['level'],
                                                             item['sheet_start']]).encode('utf-8')).hexdigest()[:16]
        start = item['sheet_start']
        end = start
        if start is not None and item.get('whole_book'):
            end = max(start, pages_total if ledger_present else (last_marker or start))
        elif start is not None:
            hint = item.get('sheet_end_hint')
            for later in items[position + 1:]:
                if later['sheet_start'] is not None and later['level'] <= item['level']:
                    end = max(start, later['sheet_start'] - 1)
                    break
            else:
                end = max(start, (pages_total or last_marker) or start)
            if hint is not None:
                # A contents block names the span its own lines cover: the last
                # sheet where the title actually appears. The node extends to
                # whichever bound is larger, and never past an observed page.
                cap = pages_total or last_marker
                end = max(end, min(int(hint), cap) if cap else int(hint))
            if ledger_present and (start > pages_total or end > pages_total):
                blockers.append('Heading ' + item['title'] + ' maps outside the page ledger')
                start = None
                end = None
        status = 'COVERED' if start is not None and end is not None else 'GAP'
        printed = _printed_label(item, start, pages)
        toc.append(dict(id=identifier, book_id=book_id, title=item['title'], level=int(item['level']),
                        sheet_start=start, sheet_end=end, printed_label=printed,
                        source=item['source'], source_comment=item.get('source_comment'), status=status,
                        location_method=item.get('location_method') or 'markdown_heading',
                        location_score=item.get('location_score'),
                        whole_book=bool(item.get('whole_book'))))
    # A-004: every row carries its readable chain (part, chapter, section path)
    # and what actually proves its sheet. An observed body heading outranks the
    # number derived from the printed contents list, and a repeated heading the
    # path cannot separate is marked AMBIGUOUS_HEADING and refuses coverage.
    section_report = section_path.annotate(toc, text, pages_total)
    headings_by_sheet = {}
    covered_sheets = set()
    for item in toc:
        if item['sheet_start'] is None:
            continue
        for sheet in range(item['sheet_start'], item['sheet_end'] + 1):
            headings_by_sheet.setdefault(sheet, []).append(item['id'])
            covered_sheets.add(sheet)
    sheets = []
    page_text = _page_char_counts(text)
    for page in sorted(pages):
        record = pages[page]
        sheets.append(dict(book_id=book_id, sheet=page, printed_label=record.get('printed_label'),
                           heading_ids=headings_by_sheet.get(page, []), char_count=page_text.get(page, 0)))
    gaps = []
    for item in toc:
        if item['status'] == 'GAP':
            gaps.append(dict(id='gap-' + item['id'][4:], kind='GAP', book_id=book_id,
                             sheet=item['sheet_start'], detail='Heading has no concrete page range: ' + item['title']))
    for blocker in blockers:
        gaps.append(dict(id='gap-' + hashlib.sha256(blocker.encode('utf-8')).hexdigest()[:12], kind='BLOCKER',
                         book_id=book_id, sheet=None, detail=blocker))
    located = [item for item in toc if item['status'] == 'COVERED']
    # Which printed page labels were actually observed is disclosed on the book
    # record: a row whose label stays null never had one to read, and no number
    # is inferred from the sheet index.
    labelled = sum(1 for item in toc if item.get('printed_label') is not None)
    notes = list((front or {}).get('notes') or [])
    if contents_skip:
        notes.append(contents_skip)
    if dropped_rows:
        notes.append('non chapter rows dropped before the TOC: ' + str(dropped_rows)
                     + ' (structural labels, book credits, prose fragments or over long text)')
    notes.append('printed page labels observed: ' + str(labelled) + ' of ' + str(len(toc))
                 + ' rows; the rest are left null because no printed label was observable')
    if pages_from_markers:
        notes.append('page count taken from the inline sheet markers (' + str(pages_total)
                     + ' sheets); the page ledger is empty or missing, so no printed label,'
                     ' route or OCR record comes from a ledger')
    notes.append('section paths: ' + str(section_report['rows']) + ' rows carry a path; '
                 'locator observed at a body heading: ' + str(section_report['observed'])
                 + '; sheet adopted from an observed heading: ' + str(section_report['adopted'])
                 + '; still computed from the contents list: ' + str(section_report['contents'])
                 + '; unlocated: ' + str(section_report['unlocated'])
                 + '; ambiguous headings: ' + str(section_report['ambiguous']))
    if section_report.get('elsewhere'):
        notes.append('headings seen away from the computed sheet, kept as evidence only: '
                     + str(section_report['elsewhere']))
    book = dict(book_id=book_id, title=_title(title), md_sha256=sha256_bytes(md_bytes),
                section_path=dict(section_report),
                pages_sha256=sha256_file(pages_path) if pages_path.is_file() else '',
                pages_total=pages_total, sheets_mapped=len(covered_sheets),
                headings_found=len(toc), nodes_located=len(located),
                unparsed_page_count=max(0, pages_total - len(covered_sheets)),
                toc_origin=origin, front_matter_pages=list((front or {}).get('front_pages') or []),
                toc_notes=notes,
                edition=edition.get('edition'), edition_year=edition.get('year'),
                edition_status=edition.get('status'), edition_evidence=edition.get('evidence'),
                edition_sheet=edition.get('sheet'), blockers=blockers)
    payload = dict(schema_version=SCHEMA_VERSION, generated_at=generated_at or utc_now(),
                   books=[book], toc=toc, sheets=sheets, gaps=gaps)
    payload['evidence_sha256'] = sha256_bytes(canonical_json(payload).encode('utf-8'))
    return payload


def _page_char_counts(text):
    chunks = SHEET_RE.split(text)
    counts = {}
    for index in range(1, len(chunks), 2):
        try:
            page = int(chunks[index])
        except (TypeError, ValueError):
            continue
        counts[page] = len(chunks[index + 1]) if index + 1 < len(chunks) else 0
    return counts


def build_toc(books, generated_at=None, router=None):
    generated = generated_at or utc_now()
    output = dict(schema_version=SCHEMA_VERSION, generated_at=generated, books=[], toc=[], sheets=[], gaps=[])
    for spec in sorted((item for item in books if isinstance(item, dict)), key=lambda item: str(item.get('book_id') or '')):
        book_id = str(spec.get('book_id') or '').strip()
        if not book_id:
            continue
        result = extract_book(spec.get('md_path'), spec.get('pages_path'), book_id,
                              spec.get('title') or book_id, generated_at=generated,
                              pdf_path=spec.get('pdf_path'), router=router)
        for book in result['books']:
            book['md_rel'] = str(spec.get('md_rel') or '')
            book['relative_path'] = str(spec.get('relative_path') or '')
        output['books'].extend(result['books'])
        output['toc'].extend(result['toc'])
        output['sheets'].extend(result['sheets'])
        output['gaps'].extend(result['gaps'])
    # A heading that no reader can read is not admitted to the TOC. Since the
    # books being built are English, a heading in a legacy Devanagari font
    # signature (see step1/legibility.py) is refused at this point instead of
    # being carried into toc.json, where it would be unreadable for every later
    # step and for the Owner. The refusal is kept as evidence without the junk
    # text: the codepoints, the count and the book stay in output['refused'],
    # and each book record counts its own refused headings.
    kept_rows = []
    refused = []
    refused_by_book = {}
    for row in output['toc']:
        if str(row.get('status') or '') != legibility.UNLEGIBLE_STATUS:
            kept_rows.append(row)
            continue
        refused.append(dict(id=row.get('id'), book_id=row.get('book_id'),
                            sheet=row.get('sheet_start'),
                            codepoints=list(row.get('unlegible_codepoints') or []),
                            offending_count=row.get('unlegible_offending_count'),
                            reason=row.get('unlegible_reason') or 'unreadable heading'))
        book_id = str(row.get('book_id') or '')
        refused_by_book[book_id] = refused_by_book.get(book_id, 0) + 1
    output['toc'] = kept_rows
    for book in output['books']:
        count = refused_by_book.get(str(book.get('book_id') or ''), 0)
        if count:
            book['refused_unreadable_headings'] = count
            notes = book.get('toc_notes')
            if isinstance(notes, list):
                notes.append('refused unreadable headings before the TOC: ' + str(count)
                             + ' (legacy font signature; codepoints in the refused list)')
    output['refused'] = refused
    # Each book contributes its own copy of a topic, so the subject table of
    # contents is merged into one canonical entry per (part, parent, title) with
    # every locator kept in `sources`. A rebuild must not re-emit the copies.
    output['toc'], output['dedupe'] = topic_dedup.dedupe_rows(output['toc'])
    output['evidence_sha256'] = sha256_bytes(canonical_json(output).encode('utf-8'))
    return output


def main():
    parser = argparse.ArgumentParser(description='Extract one deterministic Step 1 TOC JSON.')
    parser.add_argument('--md', required=True)
    parser.add_argument('--pages', required=True)
    parser.add_argument('--book-id', required=True)
    parser.add_argument('--title', default='')
    parser.add_argument('--out', required=True)
    parser.add_argument('--fixed-time')
    args = parser.parse_args()
    result = extract_book(args.md, args.pages, args.book_id, args.title or args.book_id,
                          generated_at=args.fixed_time or utc_now())
    write_toc(result, args.out)
    print(json.dumps(dict(items=len(result['toc']), sheets=len(result['sheets']), gaps=len(result['gaps']))))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
