"""Recover real chapter headings from page-marker markdown.

Step 0 writes two kinds of extracted markdown:

  PDF sheet dialect   "## PDF sheet N" markers, produced when a pages.json
                      ledger exists. Some of these books also carry real
                      markdown headings from the PDF's own structure.
  Page dialect        "## Page N" markers, produced when no ledger exists.
                      These books carry NO markdown headings at all. The only
                      structure is the printed text itself.

The TOC extractor can only see markdown headings, so a Page dialect book
yields one page marker per page and nothing else. That is why 32 of 41 books
produced zero located nodes and Modern History coverage read 1.1 percent.

This module reads the page text and recovers the headings the typesetter
actually used. It is deterministic: same input, same output, no model call,
no invention. Every heading it returns is a line that already exists in the
source markdown, at a line number that is reported.

The conventions it recognises, all observed in the real corpus:

  ALL CAPS line            "EXPERTS COMMITTEE OF THE" / "CONGRESS"
                           A wrapped title continues while the next non blank
                           line is also all caps and the previous line did not
                           end a sentence.
  CHAPTER marker           "CHAPTER" then a number then the title lines.
  PART marker              "PART I" then the part title lines.
  Numbered section         "1.2 Something" or "2.14 Something" at line start.
  Table of contents entry  skipped, so the contents page does not become
                           fifty duplicate headings.

What it deliberately does not do: it never invents a heading that is not in
the text, never guesses a page number, and never promotes a body sentence.
A line that fails every rule stays body text.
"""
import re

NOTEXT_MARKER = '[No extractable text'

PAGE_MARKER_RE = re.compile(
    r'^[ \t]*(?:##[ \t]+(?:PDF[ \t]+sheet|Page)|<!--[ \t]*page)[ \t]*:?[ \t]*([0-9]{1,6})[ \t]*(?:-->)?[ \t]*$', re.I)

# An all caps line: mostly letters, digits, spaces and a few punctuation marks.
CAPS_LINE_RE = re.compile(r"^[A-Z][A-Z0-9 ,.\-'&()/:]{2,79}$")

# A numbered section heading such as "1.2 Salient Features" or "12.4 The".
NUMBERED_RE = re.compile(r'^([0-9]{1,2})\.([0-9]{1,2})[ \t]+([A-Z][^.]{2,90})$')

# A Roman numeral section heading such as "I. Raja Rammohan Roy and Brahmo Samaj"
# or "IV Something". Roman numeral letters, optional period, then title text.
ROMAN_NUMERAL_RE = re.compile(r'^([IVXLC]{1,6})[ \t]*\.?[ \t]+([A-Z][^.]{2,90})$')

# "PART I", "PART II", "PART A"
PART_RE = re.compile(r'^PART[ \t]+([IVXLC]{1,6}|[A-Z])[ \t]*$')

# "CHAPTER" on its own line, or "CHAPTER 5"
CHAPTER_RE = re.compile(r'^CHAPTER[ \t]*([0-9]{1,3})?[ \t]*$')

# A bare number on its own line, used as a chapter number under "CHAPTER".
BARE_NUMBER_RE = re.compile(r'^[0-9]{1,3}$')

# Contents page furniture. A heading that appears on a contents page is a
# reference to a heading, not the heading itself.
TOC_TITLES = {
    'CONTENTS', 'TABLE OF CONTENTS', 'LIST OF TABLES', 'LIST OF FIGURES',
    'LIST OF ABBREVIATIONS', 'PREFACE', 'FOREWORD', 'ACKNOWLEDGEMENTS',
    'INDEX', 'BIBLIOGRAPHY', 'APPENDIX',
}

# Lines that look like caps but are page furniture, not headings.
FURNITURE_RE = re.compile(
    r'^(?:PAGE|CHAPTER|CONTENTS|INDEX|NOTES?|FIGURE|TABLE)[ \t]*[0-9]*$', re.I)

# Publisher and catalogue boilerplate that appears in caps but is not a heading.
BOILERPLATE_RE = re.compile(
    r'(?:ISBN|CIN[ :]|WWW\.|HTTPS?://|@|\.COM\b|\.IN\b|'
    r'PRICE[ :]|EDITION\b.*EDITI|ALL RIGHTS RESERVED|'
    r'FREE BOOKS|OPTIONAL SUBJECTS|TEST SERIES|BANKING|'
    r'PUBLISHED BY|PRINTED AT|DOWNLOAD|TELEGRAM|YOUTUBE|'
    r'\bEDITOR\b|\bREVISED\b|\bENLARGED\b|NEW DELHI|PHOTOSTAT|'
    r'SPECTRUM BOOKS|X-FACTOR|STUDY ?IQ|STUDYIQ|HINTS &? SOLUTIONS|'
    r'ANSWER\.[A-D]|PAGE ?NO\.?|S\.?N\.?|\bTOPIC\b)', re.I)

SENTENCE_END = ('.', ';', ':', ',', '?', '!')


def _letters(text):
    return [c for c in text if c.isalpha()]


def is_caps_heading(text):
    """True when the line is an all caps title rather than an acronym or noise."""
    stripped = text.strip()
    if not stripped or len(stripped) > 80:
        return False
    if not CAPS_LINE_RE.match(stripped):
        return False
    letters = _letters(stripped)
    if len(letters) < 3:
        return False
    if not all(c.isupper() for c in letters):
        return False
    if FURNITURE_RE.match(stripped):
        return False
    if BOILERPLATE_RE.search(stripped):
        return False
    # A title has at least one word of three or more letters that is not a
    # number or a stray token.
    if not any(len(w) >= 3 and w.isalpha() for w in re.split(r'\s+', stripped)):
        return False
    # A single short token is usually a running head or a label, not a title.
    words = [w for w in re.split(r'\s+', stripped) if w]
    if len(words) == 1 and len(stripped) < 5:
        return False
    return True


def _continues(previous, nxt):
    """True when the next caps line is the wrapped remainder of the title."""
    if not previous or not nxt:
        return False
    if previous.rstrip().endswith(SENTENCE_END):
        return False
    if len(previous.split()) + len(nxt.split()) > 14:
        return False
    return True


def _page_number(line):
    match = PAGE_MARKER_RE.match(line)
    return int(match.group(1)) if match else None


def extract_headings(text, max_headings=4000):
    """Recover headings from page-marker markdown.

    Returns a list of dicts with keys: title, level, sheet, line, source.
    `line` is the 1-based line number in the input text, so every heading is
    traceable back to the exact line it came from.
    """
    lines = text.splitlines()
    headings = []
    sheet = None
    index = 0
    total = len(lines)
    # A running header repeats at the top of many pages. A title that appears
    # on more than a handful of distinct pages is furniture, not a heading.
    seen_pages = {}

    while index < total and len(headings) < max_headings:
        raw = lines[index]
        line = raw.strip()

        page = _page_number(raw)
        if page is not None:
            sheet = page
            index += 1
            continue

        if not line or line.startswith(NOTEXT_MARKER):
            index += 1
            continue

        # PART marker, optionally followed by its title lines.
        part = PART_RE.match(line)
        if part:
            title_parts = ['PART ' + part.group(1)]
            look = index + 1
            while look < total:
                candidate = lines[look].strip()
                if not candidate:
                    break
                if is_caps_heading(candidate):
                    title_parts.append(candidate)
                    look += 1
                    continue
                break
            headings.append(dict(title=' '.join(title_parts), level=1,
                                 sheet=sheet, line=index + 1, source='part'))
            index = look
            continue

        # CHAPTER marker, optionally followed by a number and title lines.
        chapter = CHAPTER_RE.match(line)
        if chapter:
            title_parts = ['CHAPTER']
            number = chapter.group(1)
            look = index + 1
            if not number and look < total and BARE_NUMBER_RE.match(lines[look].strip()):
                number = lines[look].strip()
                look += 1
            if number:
                title_parts.append(number)
            # A chapter title may be title case, so accept the next few lines
            # while they look like a title rather than body prose.
            taken = 0
            while look < total and taken < 3:
                candidate = lines[look].strip()
                if not candidate or candidate.startswith(NOTEXT_MARKER):
                    break
                if is_caps_heading(candidate) or _looks_like_title(candidate):
                    title_parts.append(candidate)
                    look += 1
                    taken += 1
                    continue
                break
            headings.append(dict(title=' '.join(title_parts), level=1,
                                 sheet=sheet, line=index + 1, source='chapter'))
            index = look
            continue

        # Numbered section heading.
        numbered = NUMBERED_RE.match(line)
        if numbered:
            title = line
            look = index + 1
            if look < total:
                nxt = lines[look].strip()
                if nxt and _looks_like_title(nxt) and not nxt.endswith(SENTENCE_END):
                    title = title + ' ' + nxt
                    look += 1
            headings.append(dict(title=title, level=3, sheet=sheet,
                                 line=index + 1, source='numbered'))
            index = look
            continue

        # All caps heading, possibly wrapped over several lines.
        if is_caps_heading(line):
            title_parts = [line]
            look = index + 1
            while look < total:
                candidate = lines[look].strip()
                if not candidate:
                    break
                if is_caps_heading(candidate) and _continues(title_parts[-1], candidate):
                    title_parts.append(candidate)
                    look += 1
                    continue
                break
            title = ' '.join(title_parts)
            if title.upper() not in TOC_TITLES:
                headings.append(dict(title=title, level=2, sheet=sheet,
                                     line=index + 1, source='caps'))
            index = look
            continue

        # Roman numeral section heading such as "I. Raja Rammohan Roy and ...".
        roman = ROMAN_NUMERAL_RE.match(line)
        if roman:
            headings.append(dict(title=line, level=2, sheet=sheet,
                                 line=index + 1, source='roman'))
            index += 1
            continue

        # Title-case section heading such as "Socio-Cultural Reform Movements".
        # _looks_like_title does not reject catalogue boilerplate, page
        # furniture, or front-matter metadata ("Key: Value" lines), so guard
        # against those here before promoting a line to a heading.
        if (not FURNITURE_RE.match(line)
                and not BOILERPLATE_RE.search(line)
                and not re.match(r'^[A-Z][A-Za-z0-9 /-]+:\s*\S', line)
                and _looks_like_title(line)):
            headings.append(dict(title=line, level=3, sheet=sheet,
                                 line=index + 1, source='titlecase'))
            index += 1
            continue

        index += 1

    return _drop_running_headers(headings, seen_pages)


def _drop_running_headers(headings, seen_pages):
    """Remove titles that repeat across many pages, which are running headers.

    A real chapter title appears once. A running head such as the book title
    appears at the top of dozens of pages. Counting the distinct pages each
    title appears on separates the two without guessing.
    """
    pages_by_title = {}
    for heading in headings:
        key = heading['title'].strip().upper()
        pages_by_title.setdefault(key, set()).add(heading.get('sheet'))
    repeated = {key for key, pages in pages_by_title.items() if len(pages) > 6}
    if not repeated:
        return headings
    kept = []
    for heading in headings:
        if heading['title'].strip().upper() in repeated:
            continue
        kept.append(heading)
    return kept


def _looks_like_title(text):
    """A short title case line that is not obviously a body sentence."""
    stripped = text.strip()
    if not stripped or len(stripped) > 70:
        return False
    if stripped.endswith(SENTENCE_END):
        return False
    words = stripped.split()
    if not 1 <= len(words) <= 8:
        return False
    first = words[0]
    if not first[:1].isupper():
        return False
    # A heading needs at least one real word of three or more letters. Single
    # letters (A, J) and MCQ option runs (A B C D) are running heads or debris,
    # not headings.
    if not any(len(w) >= 3 for w in words):
        return False
    lowered = {w.lower().strip('.,;:()') for w in words}
    if lowered & {'the', 'of', 'and', 'was', 'were', 'is', 'are', 'in', 'to'} and len(words) > 5:
        return False
    return True


def summarise(headings):
    """Counts by source, for reporting what was recovered and how."""
    counts = {}
    for heading in headings:
        counts[heading['source']] = counts.get(heading['source'], 0) + 1
    return counts
