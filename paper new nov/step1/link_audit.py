"""Read the linked sheets so a coverage row can say what the source actually holds.

coverage_map proves two things about a row: the matched chapter title shares specific
words with the syllabus unit, and a real book and sheet range stands behind it. It
cannot say whether those linked pages contain the unit at all, so every row left on this
host reported its linked text as NOT_MEASURED. The Owner asked, for the partial rows
especially, whether the coverage is properly linked and whether it is complete. This
module answers the part that can be answered from the bytes on disk: it opens the
extracted markdown for the linked sheet range, tokenizes it with the same tokenizer the
coverage map uses, and reports how many of the unit's own words appear in that passage.

The measure is word presence, not a judgement about teaching. A row where every unit
word appears in the linked sheets is a row whose link is confirmed at the word level.
It is not proof that the subtopic is explained, and nothing here claims that. A row
where a unit word is absent is a lead for a reviewer. A row whose book or sheets could
not be read keeps its own status instead of reporting zero matches, because a failed
read is not evidence of absence.

A plain singular or plural of a unit word counts as that word, because a heading that
says "Rights" and a page that says "right" are the same subject. No stemming, no
synonym and no other linguistic licence is taken.

Sheets are physical PDF indices, not printed page labels, and the extracted markdown
marks them with headers, so a range is resolved by header and never by counting lines.
"""
import threading

try:
    import contents_parser
    import coverage_map
    import topic_spine
except ImportError:  # package import through step1.*
    from step1 import contents_parser, coverage_map, topic_spine

from pathlib import Path

SCHEMA_VERSION = 'step1.link_audit.v1'

# One parsed markdown file per book id is kept for the life of the process. A subject
# with 136 books would otherwise reopen and retokenize the same file for every unit
# that cites it.
_SHEET_CACHE = {}
_CACHE_LOCK = threading.Lock()


def md_dir():
    """The directory of extracted markdown, named by book id."""
    return Path(__file__).resolve().parent.parent / 'book_md'


def clear_cache():
    """Drop the parsed book text. A test or a re-run after a repair calls this."""
    with _CACHE_LOCK:
        _SHEET_CACHE.clear()


def _find_book_md(book_id):
    nov_dir = Path(__file__).resolve().parent.parent
    repo_root = nov_dir.parent
    candidates = [
        md_dir() / ('%s.md' % book_id),
        nov_dir / 'runtime' / 'step2' / 'books' / str(book_id) / 'book.md',
        repo_root / 'work' / 'subjects' / 'current_affairs' / 'current' / str(book_id) / 'book.md',
    ]
    ws = repo_root / 'work' / 'subjects'
    if ws.is_dir():
        candidates.extend(sorted(ws.glob('*/books/%s/book.md' % book_id)))
    for cand in candidates:
        if cand.is_file():
            return cand
    return None


def _read_markdown(book_id, reader=None):
    """The raw extracted markdown for one book id, or None when it cannot be read."""
    def _default_read(bid):
        path = _find_book_md(bid)
        return path.read_text(encoding='utf-8-sig', errors='replace') if path else None
    read = reader or _default_read
    try:
        return read(book_id)
    except OSError:
        return None


def _sheets_for(book_id, reader=None):
    """{sheet number: text} for one book, parsed once, or None when unreadable."""
    key = str(book_id or '')
    if not key:
        return None
    with _CACHE_LOCK:
        if key in _SHEET_CACHE:
            return _SHEET_CACHE[key]
    raw = _read_markdown(key, reader)
    parsed = contents_parser.page_texts(raw) if raw else None
    with _CACHE_LOCK:
        _SHEET_CACHE[key] = parsed
    return parsed


def linked_text(book_id, sheet_start, sheet_end, reader=None):
    """The text of one sheet range and whether it could be read at all.

    Returns (text, status). A range with no usable bound is not measured rather than
    treated as empty, and a missing file is reported as missing instead of as no match.
    """
    start = coverage_map._sheet(sheet_start)
    end = coverage_map._sheet(sheet_end)
    if start is None or end is None or end < start:
        return '', coverage_map.TEXT_NO_SHEETS
    sheets = _sheets_for(book_id, reader)
    if sheets is None:
        return '', coverage_map.TEXT_NO_MD_FILE
    parts = [sheets[number] for number in range(start, end + 1) if number in sheets]
    if not parts:
        return '', coverage_map.TEXT_NO_SHEETS
    return '\n'.join(parts), coverage_map.TEXT_READ


def _forms(token):
    """The two spellings a word check must treat as one word.

    A syllabus heading says "Rights" and a chapter page says "right". Reporting that as
    an absent word would call a working link broken for a grammar reason, so a plain
    singular or plural of the same token is accepted. Nothing else is: no stemming, no
    synonym and no case trick beyond the tokenizer already applying.
    """
    if token.endswith('s'):
        return {token, token[:-1]}
    return {token, token + 's'}


def _found_tokens(tokens, text_tokens):
    """Which unit words appear in the linked passage, allowing a plain plural."""
    return {token for token in tokens if _forms(token) & text_tokens}


def audit_row(row, reader=None):
    """Fill one coverage row's link fields from the linked text, in place."""
    link = row.get('link')
    if not isinstance(link, dict):
        return None
    evidence = [item for item in (row.get('evidence') or []) if isinstance(item, dict)]
    if not evidence:
        link['text_checked'] = coverage_map.TEXT_NO_LINK
        link['fully_covered'] = coverage_map.TEXT_NOT_MEASURED
        link['tokens_found'] = []
        link['tokens_found_count'] = 0
        link['text_match_pct'] = None
        return link

    tokens = coverage_map.unit_tokens(row)
    text = ''
    statuses = []
    for item in evidence:
        part, status = linked_text(item.get('book_id'), item.get('sheet_start'),
                                   item.get('sheet_end'), reader)
        statuses.append(status)
        if part:
            text = '%s\n%s' % (text, part) if text else part
    if coverage_map.TEXT_READ in statuses:
        link['text_checked'] = coverage_map.TEXT_READ
    elif coverage_map.TEXT_NO_MD_FILE in statuses:
        link['text_checked'] = coverage_map.TEXT_NO_MD_FILE
    else:
        link['text_checked'] = coverage_map.TEXT_NO_SHEETS

    link['tokens_total'] = len(tokens)
    if link['text_checked'] != coverage_map.TEXT_READ:
        link['fully_covered'] = coverage_map.TEXT_NOT_MEASURED
        link['tokens_found'] = []
        link['tokens_found_count'] = 0
        link['text_match_pct'] = None
        return link

    found = _found_tokens(tokens, topic_spine.specific_tokens(text))
    link['tokens_found'] = sorted(found)
    link['tokens_found_count'] = len(found)
    link['tokens_missing'] = sorted(tokens - found)
    link['text_match_pct'] = round(100.0 * len(found) / len(tokens), 1) if tokens else None
    if tokens and len(found) == len(tokens):
        link['fully_covered'] = coverage_map.WORD_ALL_PRESENT
    else:
        link['fully_covered'] = coverage_map.WORD_SOME_MISSING
    return link


VERDICT_FULL = 'FULL'
VERDICT_PARTLY = 'PARTLY'
VERDICT_NONE = 'NONE'


def verdict(row):
    """One of three honest words for a syllabus unit, and the reason for it.

    FULL means the unit is credited as covered and every one of its own words was
    found in the linked sheets. PARTLY means it is credited or linked but a word
    is missing, or the syllabus part disagrees with the chapter's own path. NONE
    means nothing real holds it up. A title match alone is never FULL.
    """
    link = row.get('link') if isinstance(row.get('link'), dict) else {}
    status = str(row.get('status') or '')
    if row.get('counts_as_coverage') and link.get('fully_covered') == coverage_map.WORD_ALL_PRESENT:
        return VERDICT_FULL, 'every unit word found in the linked sheets'
    if row.get('part_conflict'):
        return VERDICT_PARTLY, 'the syllabus part does not match the chapter section path'
    if row.get('counts_as_coverage'):
        return VERDICT_PARTLY, 'credited, but some unit words are missing from the linked sheets'
    if status == coverage_map.STATUS_PARTIAL and link.get('locator') == coverage_map.LINK_LOCATOR_PRESENT:
        return VERDICT_PARTLY, 'a chapter is linked, but the title match is not proof it teaches the unit'
    if link.get('text_checked') in coverage_map.TEXT_UNAVAILABLE:
        return VERDICT_NONE, 'the linked source text could not be read'
    return VERDICT_NONE, 'no real chapter is linked to this unit'


def audit_coverage(coverage, reader=None):
    """Audit every row of one coverage record and refresh the link totals.

    The record is returned with its rows audited and its link counters recomputed. The
    coverage percentage, the segment counts and every other total are left exactly as
    they were: reading a chapter cannot raise a coverage number.
    """
    if not isinstance(coverage, dict):
        return coverage
    rows = [row for row in (coverage.get('rows') or []) if isinstance(row, dict)]
    for row in rows:
        audit_row(row, reader)
        row['verdict'], row['verdict_reason'] = verdict(row)
    totals = dict(coverage.get('totals') or {})
    totals.update(coverage_map.link_totals(rows))
    coverage['totals'] = totals
    coverage['link_audit'] = dict(schema=SCHEMA_VERSION,
                                  md_dir=str(md_dir().name),
                                  audited_units=len(rows))
    return coverage
