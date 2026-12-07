"""Deterministic Step 1 TOC extraction from Step 0 Markdown and page ledgers."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from datetime import datetime, timezone

try:
    from . import front_matter
    from . import heading_recovery
except ImportError:
    import front_matter
    import heading_recovery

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
    r'^[ \t]*(?:##[ \t]+(?:PDF[ \t]+sheet|Page)|<!--[ \t]*page)[ \t]+([0-9]{1,6})'
    r'[ \t]*(?:-->)?[ \t]*$', re.M | re.I)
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
TRAILING_INCOMPLETE_RE = re.compile(
    r'\b(and|or|the|of|in|to|for|with|by|from|on|at)\s*$',
    re.I,
)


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
    text = ' '.join(str(value or '').split())
    text = text.replace('**', '').replace('__', '').strip()
    text = text.replace(chr(8211), '-').replace(chr(8212), '-')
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
    return False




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
        if index + 1 < len(lines) and SETEXT_RE.match(lines[index + 1]) and line.strip():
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
    if degenerate:
        front = front_matter.extract(text, page_map, pdf_path=pdf_path, router=router)
        origin = front['method']
        if front['items']:
            items = [dict(title=row['title'], level=int(row.get('level') or 1),
                          sheet_start=row.get('sheet_start'), source=row.get('source') or origin,
                          source_comment=None, line=0,
                          sheet_end_hint=row.get('sheet_end_hint'),
                          location_method=row.get('location_method'),
                          location_score=row.get('location_score')) for row in front['items']]
        else:
            # Front matter found nothing; try recovering headings from page text
            recovered = heading_recovery.extract_headings(text)
            if recovered:
                items = [dict(title=row['title'], level=int(row.get('level') or 1),
                              sheet_start=row.get('sheet'), source='heading_recovery',
                              source_comment=None, line=row.get('line', 0)) for row in recovered]
                origin = 'heading_recovery'
            elif text.strip() and (pages_total or markers):
                # No contents page could be read and the body carries no readable
                # headings. Represent the book as one honest full-volume region
                # instead of a page-less GAP node. The range is the whole extracted
                # volume; no page number is invented and printed labels stay
                # unobserved.
                items = [dict(title=_title(title), level=1,
                              sheet_start=min(markers) if markers else 1,
                              source='book_binding', source_comment=None, line=0,
                              whole_book=True, location_method='full_volume_binding')]
                origin = 'book_binding'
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
        printed = None
        if start is not None:
            printed = pages.get(start, {}).get('printed_label')
        toc.append(dict(id=identifier, book_id=book_id, title=item['title'], level=int(item['level']),
                        sheet_start=start, sheet_end=end, printed_label=printed,
                        source=item['source'], source_comment=item.get('source_comment'), status=status,
                        location_method=item.get('location_method') or 'markdown_heading',
                        location_score=item.get('location_score'),
                        whole_book=bool(item.get('whole_book'))))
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
    book = dict(book_id=book_id, title=_title(title), md_sha256=sha256_bytes(md_bytes),
                pages_sha256=sha256_file(pages_path) if pages_path.is_file() else '',
                pages_total=pages_total, sheets_mapped=len(covered_sheets),
                headings_found=len(toc), nodes_located=len(located),
                unparsed_page_count=max(0, pages_total - len(covered_sheets)),
                toc_origin=origin, front_matter_pages=list((front or {}).get('front_pages') or []),
                toc_notes=list((front or {}).get('notes') or []),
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
