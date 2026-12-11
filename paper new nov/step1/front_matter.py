"""Front matter extraction for Step 1.

Three deterministic readers plus one grounded AI reader, used only when the
Markdown body has no usable headings:

- PDF outline (bookmarks) through pypdf, when the source PDF is available.
- A printed table of contents page in the first pages of book.md, read from
  numbered list lines, with each entry located again in the page text.
- An edition or publication year observed on a title or copyright page.
- A free-model reader that may only return titles copied from the supplied
  front matter text, so an ungrounded reply is discarded.

Every returned node keeps its provenance: which reader produced it and how its
sheet range was found. Nothing is invented: a title that cannot be located keeps
sheet_start None and stays a GAP.
"""

import json
import re
from pathlib import Path

try:
    from . import topic_dedup
except ImportError:  # pragma: no cover - direct script import path
    import topic_dedup

# Same three dialects as toc_extractor.SHEET_RE. Without the '<!-- page N -->'
# comment form the page map stayed empty for whole books and every front matter
# reader reported 'no front matter' for a file that had 245 pages.
SHEET_RE = re.compile(r'^[ \t]*(?:##[ \t]+(?:PDF sheet|Page)|<!--[ \t]*page)[ \t]*:?[ \t]*([0-9]{1,6})'
                      r'[ \t]*(?:-->)?[ \t]*$', re.M | re.I)
# Decimal section numbers ('1.1.', '2.13.') are contents entries too. Requiring a
# bare integer broke every run on the first subsection line, so an outline that
# interleaves sections and subsections yielded no run at all.
NUM_LINE_RE = re.compile(r'^([ \t]{0,6})([0-9]{1,3}(?:\.[0-9]{1,3})*[.]?)[ \t]*[\.\)\-:]?'
                         r'[ \t]*(\S.*)$')
CONTENTS_HINT_RE = re.compile(r'\b(contents|table of contents|index|syllabus|chapters|lessons|topics)\b', re.I)
TRAILING_DOTS_RE = re.compile(r'[\.\s]{2,}[0-9]{1,4}\s*$')
QUESTION_TAIL_RE = re.compile(r'\?\s*$')
MAX_TITLE = 200
MAX_FRONT_PAGES = 15

# Words too common to prove that a title occurs on a page.
STOPWORDS = frozenset((
    'and', 'the', 'for', 'from', 'with', 'that', 'this', 'its', 'their', 'into',
    'part', 'chapter', 'chapters', 'page', 'study', 'notes', 'history', 'modern',
))

EDITION_PATTERNS = (
    re.compile(r'\b((?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|'
               r'revised|updated|enlarged|reprint)\s+edition)\b', re.I),
    re.compile(r'\b(edition\s*[:\-]?\s*((?:19|20)[0-9]{2}))\b', re.I),
    re.compile(r'\b(((?:19|20)[0-9]{2})\s+edition)\b', re.I),
)
COPYRIGHT_RE = re.compile(r'(?:copyright|\(c\)|\u00a9)[^0-9\n]{0,24}((?:19|20)[0-9]{2})', re.I)
YEAR_RE = re.compile(r'\b((?:19|20)[0-9]{2})\b')


def page_texts(text):
    """Map PDF sheet number to its Markdown text, split on the sheet markers.

    Line endings are normalised first: the sheet marker regex anchors on $, and a
    raw CRLF decode leaves a CR that would stop every marker from matching.
    """
    text = str(text or '').replace('\r\n', '\n').replace('\r', '\n')
    chunks = SHEET_RE.split(text)
    pages = {}
    for index in range(1, len(chunks), 2):
        try:
            sheet = int(chunks[index])
        except (TypeError, ValueError):
            continue
        pages[sheet] = chunks[index + 1] if index + 1 < len(chunks) else ''
    return pages


def clean_title(value):
    text = topic_dedup.strip_dot_leader(value)
    text = text.replace(chr(8211), '-').replace(chr(8212), '-')
    text = TRAILING_DOTS_RE.sub('', text)
    text = text.strip(' .;:-')
    return text[:MAX_TITLE]


def _number_depth(number):
    """Outline depth of a section number: '4' is 1, '4.3' is 2, '4.3.1' is 3."""
    return min(4, str(number or '').strip('.').count('.') + 1)


def _tokens(title):
    # Some extracted contents lines attach the printed page label to the final
    # word (for example, "The Cold War353"). Separate that suffix before
    # matching the heading against body text; the suffix is not part of its title.
    text = re.sub(r'(?<=[A-Za-z])([0-9]{2,4})$', '', str(title or ''))
    words = re.split(r'[^A-Za-z0-9]+', text.lower())
    return [word for word in words if len(word) >= 4 and word not in STOPWORDS]


def _page_forms(page):
    lowered = ' '.join(str(page or '').lower().split())
    tokens = set(re.split(r'[^a-z0-9]+', lowered))
    return lowered, tokens


def _front_page_numbers(page_map):
    total = max(page_map) if page_map else 0
    limit = max(3, min(MAX_FRONT_PAGES, max(1, total // 8)))
    return [page for page in sorted(page_map) if page <= limit]


CONTENTS_LABELS = frozenset(('contents', 'content', 'table of contents',
                            'chapters', 'lessons', 'topics'))
PLATE_MAX = 90


def _numbered_run(lines):
    """Longest run of consecutive numbered lines, with indentation kept."""
    best = []
    current = []
    for line in lines:
        match = NUM_LINE_RE.match(line)
        if not match:
            current = []
            continue
        indent, _number, rest = match.groups()
        title = clean_title(rest)
        if len(title) < 4 or QUESTION_TAIL_RE.search(title):
            current = []
            continue
        if len(_tokens(title)) < 2:
            current = []
            continue
        depth = _number_depth(match.group(2))
        if depth == 1 and len(indent.expandtabs(4)) >= 2:
            depth = 2
        current.append({'title': title, 'level': min(4, depth)})
        if len(current) > len(best):
            best = list(current)
    return best


def _is_all_caps_plate(title):
    """A bare all-capital section plate such as 'INDIA IN 18TH CENTURY'.

    Two to eight words, mostly capital letters and digits, no sentence
    punctuation. The running-header banner of the printer is excluded by the
    contents-label proximity rule in outline_entries, not by this test.
    """
    words = str(title or '').split()
    if not 2 <= len(words) <= 8 or len(title) > PLATE_MAX:
        return False
    letters = sum(1 for char in title if char.isalpha())
    if letters < 6 or letters < len(title) * 0.6:
        return False
    caps = sum(1 for char in title if char.isalpha() and char.isupper())
    if caps < letters:
        return False
    if any(word.lower() in STOPWORDS or len(word) <= 2 for word in words[:-1]) \
            and sum(1 for word in words if len(word) >= 4) < 2:
        return False
    return True


def outline_entries(page_map):
    """Structured contents blocks that sit at a chapter opening, not up front.

    Study-note volumes often carry no separate TOC page. Instead every chapter
    opens with a contents block: an all-capital chapter plate, a 'Contents'
    label, then dotted and undotted numbered section lines, and the body then
    repeats those titles as its own numbered heading lines. These are real
    headings in the file; the front-pages-only printed reader cannot see them
    because the blocks appear deep in the volume. A plate is taken only within
    a few lines of a 'Contents' label, so running banners are not mistaken for
    chapters. Occurrences merge across the contents listing and the body
    heading lines. Titles are copied verbatim from the lines.

    Anchoring: a node starts on a page where its title heads the page text (a
    candidate in the opening lines of a page that is not itself a dense
    listing), which is where the body heading sits; a title that is only ever
    listed falls back to its first listing page. The end hint is the last
    sheet where the title actually appears; ranges are never extended past an
    observed page. Dotted section numbers (1.1, 2.13) give their own outline
    depth; when the volume carries chapter plates, numbered sections step one
    level below them.

    Returns (nodes, plate_sheets).
    """
    occurrences = {}
    candidate_counts = {}
    plate_titles = set()
    for page in sorted(page_map):
        raw_lines = page_map[page].splitlines()
        lines = []
        for line in raw_lines:
            line = line.strip()
            if not line or line.startswith(('<', '#', '[FIGURE')):
                continue
            lines.append(line)
        label_rows = [row for row, line in enumerate(lines)
                      if clean_title(line).lower() in CONTENTS_LABELS]
        found = 0
        for row, line in enumerate(lines):
            if row in label_rows:
                continue
            match = NUM_LINE_RE.match(line)
            if match and _looks_like_heading(match.group(3)):
                found += 1
                title = clean_title(match.group(3))
                key = 'num|' + match.group(2) + '|' + title.lower()
                record = occurrences.setdefault(key, dict(title=title, number=match.group(2),
                                                          sheets=[], rows=[], order=(page, row)))
                if page not in record['sheets']:
                    record['sheets'].append(page)
                record['rows'].append((page, row))
                continue
            text = clean_title(line)
            if not text or not _is_all_caps_plate(text):
                continue
            if not any(abs(row - label) <= 3 for label in label_rows):
                continue
            plate_titles.add(text.lower())
            key = 'plate|' + text.lower()
            record = occurrences.setdefault(key, dict(title=text, number='', sheets=[], rows=[],
                                                      order=(page, row)))
            if page not in record['sheets']:
                record['sheets'].append(page)
            record['rows'].append((page, row))
        candidate_counts[page] = found
    # A page carrying four or more numbered heading lines is a listing, not a
    # body heading page.
    dense = {page for page, count in candidate_counts.items() if count >= 4}
    plate_sheets = set()
    entries = []
    for key, record in occurrences.items():
        body = [page for page, row in record['rows'] if row <= 3 and page not in dense]
        if key.startswith('plate|'):
            plate_sheets.update(body or record['sheets'])
        depth = _number_depth(record['number']) if record['number'] else 1
        if record['number'] and plate_titles:
            depth += 1
        anchor = body or record['sheets']
        entries.append(dict(title=record['title'], level=min(4, depth), number=record['number'],
                            first=min(anchor), last=max(record['sheets']),
                            order=(min(anchor), record['order'][1])))
    if len(entries) < 3:
        return [], []
    nodes = []
    for row in sorted(entries, key=lambda item: item['order']):
        nodes.append({'title': row['title'], 'level': row['level'], 'sheet_start': row['first'],
                      'sheet_end_hint': row['last'], 'source': 'contents_block',
                      'location_method': 'contents_block_and_body_heading', 'location_score': 1.0})
    return nodes, sorted(plate_sheets)


def printed_toc_entries(page_map):
    """Numbered contents lines from the front matter, best page first.

    A run needs five numbered lines, or three when the page also says
    contents, index, syllabus, chapters, lessons or topics. That keeps a
    question list or a numbered set of notes from being read as a contents page.
    """
    best = {'entries': [], 'pages': [], 'score': 0}
    for page in _front_page_numbers(page_map):
        body = page_map[page]
        run = _numbered_run(body.splitlines())
        if len(run) < 3:
            continue
        hinted = bool(CONTENTS_HINT_RE.search(body))
        if len(run) < 5 and not hinted:
            continue
        score = len(run) + (3 if hinted else 0)
        if score > best['score']:
            best = {'entries': run, 'pages': [page], 'score': score}
        elif score == best['score'] and best['pages'] and page not in best['pages']:
            best['pages'].append(page)
    entries = []
    seen = set()
    for page in best['pages'] or []:
        for entry in _numbered_run(page_map[page].splitlines()):
            key = entry['title'].lower()
            if key in seen:
                continue
            seen.add(key)
            entries.append(dict(entry))
    return entries, sorted(best['pages'])


def locate_title(title, page_map, after_page=0):
    """First page after after_page that repeats enough of the title.

    Returns (sheet, overlap) or (None, 0.0). The overlap is the share of the
    title's distinctive words found on that page, so the match is evidence and
    not a guess. The search starts after the printed contents run, but it still
    needs the whole body: a floor tied to the front-matter window made every
    title longer than that window unlocatable, which turned an entire listed
    contents page into GAP rows and hid that the volume had a real TOC.
    """
    tokens = set(_tokens(title))
    if not tokens:
        return None, 0.0
    phrase = ' '.join(str(title or '').lower().split())
    total = max(page_map) if page_map else 0
    if after_page < total // 8:
        after_page = total // 8
    best = (None, 0.0)
    # An exact title can occur in a printed contents page. Search the body
    # window first so a table-of-contents mention is not mistaken for the
    # chapter itself. If a body timeline is printed on the same sheet as the
    # contents, accept only a repeated exact title occurrence on that sheet.
    exact = ' '.join(phrase.split())
    for page in sorted(page_map):
        if page <= after_page:
            continue
        lowered, page_tokens = _page_forms(page_map[page])
        overlap = len(tokens & page_tokens) / float(len(tokens))
        if exact and len(exact) >= 12 and exact in lowered:
            overlap = 1.0
        if overlap >= 0.6 and overlap > best[1]:
            best = (page, round(overlap, 3))
            if overlap == 1.0:
                break
    if exact and len(exact) >= 12:
        for page in sorted(page_map):
            if page > after_page:
                break
            lowered, _page_tokens = _page_forms(page_map[page])
            if lowered.count(exact) >= 2:
                return page, 1.0
    return best


def _outline_walk(items, depth, out, reader):
    for item in items:
        if isinstance(item, list):
            _outline_walk(item, depth + 1, out, reader)
            continue
        try:
            index = reader.get_destination_page_number(item)
        except Exception:
            index = None
        # pypdf reports a zero-based page index; the ledger counts PDF sheets from 1.
        sheet = index + 1 if isinstance(index, int) and index >= 0 else None
        title = clean_title(getattr(item, 'title', '') or '')
        if sheet is not None and title:
            out.append({'title': title, 'level': min(4, max(1, depth)), 'sheet_start': sheet,
                        'source': 'pdf_outline', 'location_method': 'pdf_outline_destination',
                        'location_score': 1.0})


def pdf_outline_entries(pdf_path, page_map):
    """Bookmark entries of the source PDF, mapped to the page ledger.

    Returns (entries, note). A missing pypdf, a missing PDF or a PDF without
    bookmarks returns no entries and an honest note.
    """
    if not pdf_path:
        return [], 'no source PDF path recorded'
    path = Path(pdf_path)
    if not path.is_file():
        return [], 'source PDF not found'
    try:
        from pypdf import PdfReader
    except Exception:
        return [], 'pypdf is not installed'
    try:
        reader = PdfReader(str(path))
        try:
            outline = reader.outline
        except Exception:
            outline = []
        raw = []
        if isinstance(outline, list) and outline:
            _outline_walk(outline, 1, raw, reader)
    except Exception:
        return [], 'PDF outline could not be read'
    total = max(page_map) if page_map else 0
    entries = []
    dropped = 0
    seen = set()
    for item in raw:
        sheet = item['sheet_start']
        key = (item['title'].lower(), sheet)
        if not total or sheet > total or key in seen:
            dropped += 1
            continue
        seen.add(key)
        entries.append(item)
    note = 'bookmarks read: ' + str(len(entries))
    if dropped:
        note += '; outside the page ledger or repeated: ' + str(dropped)
    return entries, note


def edition_evidence(page_map):
    """Edition or publication year observed on a title or copyright page.

    Returns {edition, year, status, evidence, sheet}. status is OBSERVED when an
    edition phrase or copyright year was read, ABSENT_IN_TEXT otherwise. The
    value is never guessed from a filename.
    """
    for page in _front_page_numbers(page_map)[:8]:
        body = page_map[page]
        for pattern in EDITION_PATTERNS:
            match = pattern.search(body)
            if not match:
                continue
            phrase = clean_title(match.group(1))
            year = None
            window = body[max(0, match.start() - 80):match.end() + 80]
            year_match = YEAR_RE.search(window)
            if year_match:
                year = year_match.group(1)
            return dict(edition=phrase or None, year=year, status='OBSERVED',
                        evidence=_snippet(body, match.start(), match.end()), sheet=page)
        match = COPYRIGHT_RE.search(body)
        if match:
            year = match.group(1)
            return dict(edition='copyright year ' + year, year=year, status='OBSERVED',
                        evidence=_snippet(body, match.start(), match.end()), sheet=page)
    return dict(edition=None, year=None, status='ABSENT_IN_TEXT',
                evidence='no edition or copyright year on the title or copyright pages', sheet=None)


def _snippet(body, start, end):
    text = ' '.join(str(body[max(0, start - 40):min(len(body), end + 40)]).split())
    return text[:200]


def _grounded(title, page_map):
    """Return the first page that carries the title, or None when unsupported."""
    sheet, score = locate_title(title, page_map, after_page=0)
    if sheet is not None:
        return sheet, score
    tokens = set(_tokens(title))
    if not tokens:
        return None, 0.0
    for page in sorted(page_map):
        _lowered, page_tokens = _page_forms(page_map[page])
        if len(tokens & page_tokens) / float(len(tokens)) >= 0.6:
            return page, round(len(tokens & page_tokens) / float(len(tokens)), 3)
    return None, 0.0


HEADING_MAX_CHARS = 70
HEADING_ARTICLES = frozenset((
    'a', 'an', 'and', 'as', 'at', 'by', 'for', 'from', 'in', 'into', 'of', 'on', 'or',
    'the', 'to', 'with', 'its', 'is', 'are',
))


def _looks_like_heading(line):
    raw = ' '.join(str(line or '').split())
    # Sentence punctuation is checked before cleaning, because clean_title strips
    # a trailing full stop and would let a sentence look like a heading.
    if not raw or raw[-1] in '.,?!:;':
        return False
    text = clean_title(raw)
    if len(text) < 4 or len(text) > HEADING_MAX_CHARS:
        return False
    words = text.split()
    if not 2 <= len(words) <= 10:
        return False
    letters = sum(1 for char in text if char.isalpha())
    if letters < max(4, len(text) * 0.55):
        return False
    if re.search(r'[0-9]{3,}', text):
        return False
    if text.lower().startswith(('ocr additions', 'figure', 'source')):
        return False
    stripped = re.sub(r'^[0-9]{1,3}[.)]\s*', '', text)
    if stripped == stripped.upper() and sum(1 for c in stripped if c.isalpha()) >= 4:
        return True
    # A slide heading is title case; a sentence fragment from OCR is not. Article
    # and preposition words are neutral, and eighty percent of the content words
    # must be capitalised before the line is trusted as a heading.
    content = [word for word in stripped.split()
               if word.lower().strip('.,:;') not in HEADING_ARTICLES]
    if not content:
        return False
    capitalised = sum(1 for word in content if word[:1].isupper())
    return capitalised / len(content) >= 0.8


def page_heading_entries(page_map):
    """Slide-style headings: the first usable line of each page.

    These notes have no printed contents page and no bookmarks, so the only real
    structure in the source is the heading line that opens a page. Each node is
    anchored to the sheet where that line actually appears, a line repeated on
    three or more pages is treated as a running header and skipped, and a book
    with fewer than two distinct headings produces nothing.
    """
    candidates = []
    counts = {}
    for page in sorted(page_map):
        lines = [line.strip() for line in page_map[page].splitlines() if line.strip()]
        title = None
        # Only the first content line can open a page; looking further down would
        # turn a bullet on a later line into a heading it is not.
        for line in lines[:4]:
            if line.startswith(('<', '<!--', '[FIGURE', '#')):
                continue
            if _looks_like_heading(line):
                title = clean_title(line)
            break
        if not title:
            continue
        counts[title.lower()] = counts.get(title.lower(), 0) + 1
        candidates.append((page, title))
    entries = []
    seen = set()
    for page, title in candidates:
        key = title.lower()
        if key in seen or counts.get(key, 0) >= 3:
            continue
        seen.add(key)
        entries.append({'title': title, 'level': 1, 'sheet_start': page, 'source': 'page_heading',
                        'location_method': 'page_first_line', 'location_score': 1.0})
    if len(entries) < 2:
        return [], len(entries)
    return entries, len(entries)


AI_SYSTEM = ('You read only the supplied front matter text. Return one JSON object with a nodes array. '
             'Copy every title literally from that text and never invent a chapter. '
             'A node is {"title": "...", "level": 1}. Omit the text when it holds no contents list.')


def ai_entries(router, page_map, pages_total):
    """Free-model reading of the front matter, kept only when grounded.

    The reply may only name titles that appear in the text. Each surviving title
    is located again deterministically, so the model never supplies a page
    range. Returns (entries, note).
    """
    if router is None:
        return [], 'no AI router supplied'
    pages = _front_page_numbers(page_map) or sorted(page_map)[:3]
    excerpt = ''
    for page in pages:
        excerpt += '[PDF sheet ' + str(page) + ']\n' + page_map[page][:2500] + '\n'
    if len(excerpt) < 200:
        return [], 'front matter text is too short to read'
    prompt = ('Front matter of a book follows. Return {"nodes": [{"title": "...", "level": 1}]} '
              'for the chapters it lists, at most 40 nodes. Titles must be copied from the text. '
              'Answer with JSON only.\n\n' + excerpt[:5000])
    try:
        try:
            reply = router(prompt, system=AI_SYSTEM)
        except TypeError:
            reply = router(prompt)
    except Exception:
        return [], 'the AI router failed'
    if isinstance(reply, dict) and reply.get('status') not in (None, 'ok'):
        return [], 'the AI router returned no completion'
    text = reply.get('text') if isinstance(reply, dict) else reply
    if not isinstance(text, str) or not text.strip():
        return [], 'the AI router returned no usable text'
    match = re.search(r'\{.*\}', text, re.S)
    if not match:
        return [], 'the AI reply held no JSON object'
    try:
        payload = json.loads(match.group(0))
    except ValueError:
        return [], 'the AI reply was not valid JSON'
    raw = payload.get('nodes') if isinstance(payload, dict) else None
    if not isinstance(raw, list):
        return [], 'the AI reply held no nodes list'
    entries = []
    dropped = 0
    seen = set()
    for item in raw[:80]:
        if not isinstance(item, dict):
            dropped += 1
            continue
        title = clean_title(item.get('title'))
        if len(title) < 4 or title.lower() in seen:
            dropped += 1
            continue
        sheet, score = _grounded(title, page_map)
        if sheet is None:
            dropped += 1
            continue
        try:
            level = int(item.get('level', 1))
        except (TypeError, ValueError):
            level = 1
        seen.add(title.lower())
        entries.append({'title': title, 'level': min(4, max(1, level)), 'sheet_start': sheet,
                        'source': 'ai_grounded', 'location_method': 'body_text_match',
                        'location_score': score})
    if not entries:
        return [], 'no AI title was found in the book text'
    note = 'grounded AI titles: ' + str(len(entries))
    if dropped:
        note += '; ungrounded and dropped: ' + str(dropped)
    return entries, note


def extract(text, page_map, pdf_path=None, router=None):
    """Front matter nodes for a book whose Markdown has no usable headings.

    Order: PDF outline, printed contents page, then a grounded free-model read.
    The printed page is preferred over bookmarks only when the outline is empty,
    because bookmarks are the publisher's own page map.
    """
    result = {'items': [], 'method': 'none', 'notes': [], 'front_pages': []}
    if not page_map:
        return result
    outline, outline_note = pdf_outline_entries(pdf_path, page_map)
    result['notes'].append('outline: ' + outline_note)
    if outline:
        result['items'] = outline
        result['method'] = 'pdf_outline'
        return result

    entries, front_pages = printed_toc_entries(page_map)
    result['front_pages'] = front_pages
    result['notes'].append('printed contents pages: ' + (', '.join(str(p) for p in front_pages) or 'none'))
    blocks, plate_sheets = outline_entries(page_map)
    result['notes'].append('contents block lines: ' + str(len(blocks))
                           + '; chapter plates at sheets: '
                           + (', '.join(str(p) for p in plate_sheets) or 'none'))
    # A chapter-plate book repeats its contents block at every chapter opening,
    # so the front-pages-only printed reader sees chapter one only and the rest
    # of the volume would be lost: in that shape the merged chapter blocks win.
    # Without chapter plates the front printed TOC stays preferred when found.
    prefer_blocks = bool(blocks) and (not entries or len(plate_sheets) >= 3)
    if entries and not prefer_blocks:
        last_front = max(front_pages) if front_pages else 0
        located = []
        missing = 0
        for entry in entries:
            sheet, score = locate_title(entry['title'], page_map, after_page=last_front)
            row = dict(entry)
            row['sheet_start'] = sheet
            row['source'] = 'front_matter'
            row['location_method'] = 'body_text_match' if sheet is not None else 'unlocated'
            row['location_score'] = score
            if sheet is None:
                missing += 1
            located.append(row)
        result['items'] = located
        result['method'] = 'printed_contents'
        result['notes'].append('contents entries: ' + str(len(located)) + '; unlocated: ' + str(missing))
        return result

    if blocks:
        result['items'] = blocks
        result['method'] = 'contents_block'
        return result

    ai_rows, ai_note = ai_entries(router, page_map, max(page_map))
    result['notes'].append('ai: ' + ai_note)
    if ai_rows:
        result['items'] = ai_rows
        result['method'] = 'ai_grounded'
        return result

    heading_rows, heading_count = page_heading_entries(page_map)
    result['notes'].append('page headings: ' + str(heading_count))
    if heading_rows:
        result['items'] = heading_rows
        result['method'] = 'page_headings'
    return result
