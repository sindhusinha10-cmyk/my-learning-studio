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

SHEET_RE = re.compile(r'^[ \t]*##[ \t]+PDF sheet[ \t]+([0-9]{1,6})[ \t]*$', re.M)
NUM_LINE_RE = re.compile(r'^([ \t]{0,6})([0-9]{1,3})[ \t]*[\.\)\-:][ \t]*(\S.*)$')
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
    text = ' '.join(str(value or '').split())
    text = text.replace(chr(8211), '-').replace(chr(8212), '-')
    text = TRAILING_DOTS_RE.sub('', text)
    text = text.strip(' .;:-')
    return text[:MAX_TITLE]


def _tokens(title):
    words = re.split(r'[^A-Za-z0-9]+', str(title or '').lower())
    return [word for word in words if len(word) >= 4 and word not in STOPWORDS]


def _page_forms(page):
    lowered = ' '.join(str(page or '').lower().split())
    tokens = set(re.split(r'[^a-z0-9]+', lowered))
    return lowered, tokens


def _front_page_numbers(page_map):
    total = max(page_map) if page_map else 0
    limit = max(3, min(MAX_FRONT_PAGES, max(1, total // 8)))
    return [page for page in sorted(page_map) if page <= limit]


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
        current.append({'title': title, 'level': 2 if len(indent.expandtabs(4)) >= 2 else 1})
        if len(current) > len(best):
            best = list(current)
    return best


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
    not a guess.
    """
    tokens = set(_tokens(title))
    if not tokens:
        return None, 0.0
    phrase = ' '.join(str(title or '').lower().split())
    best = (None, 0.0)
    for page in sorted(page_map):
        if page <= after_page:
            continue
        lowered, page_tokens = _page_forms(page_map[page])
        overlap = len(tokens & page_tokens) / float(len(tokens))
        if phrase and len(phrase) >= 12 and phrase in lowered:
            overlap = 1.0
        if overlap >= 0.6 and overlap > best[1]:
            best = (page, round(overlap, 3))
            if overlap == 1.0:
                break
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
    if entries:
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
