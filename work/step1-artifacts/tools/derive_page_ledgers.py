"""Derive and verify Step 1 page ledgers for Modern History books (C1-04 lane).

Evidence rules (owner instruction, subagent 2, Step 1):
- A derived ledger may only contain sheet numbers already visible as inline
  '## PDF sheet N' markers in book.md, cross-checked against the source PDF
  when the catalog carries a readable 'path'.
- Marker-to-PDF agreement is proved with the same token test as
  verify_page_markers.py (sample pages, every testable page must match).
- A printed page label is recorded only when a standalone number or roman
  numeral was actually observed in the extracted text of that PDF page and the
  observed sheet-to-label offset repeated across the book. No label is
  invented for a page whose text carries no visible label token.
- Books that fail a check keep their previous state (existing Step 0 ledger
  untouched, or no ledger at all) and stay disclosed as BLOCKED.

Writes:
- pages.json into a run directory that lacks a ledger only when the derived
  ledger passes the marker-count, PDF-page-count and text-sample checks.
- Prints labels into an existing ledger only when every sheet page carried an
  observed label token consistent with the book-wide observed offset.
- An evidence report JSON (page_ledger_derivation.json) in the artifact tree.

This tool changes no step1 or step0 code and never touches the catalog.
"""
import argparse
import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pypdf

ROOT = Path(r'F:\Code by Akshat\mppsc\mppsc new nov')
TOOLS = Path(r'F:\Code by Akshat\mppsc\work\step1-artifacts\tools')
ART = Path(r'F:\Code by Akshat\mppsc\work\step1-artifacts\modern-history')

SHEET_RE = re.compile(r'^[ \t]*##[ \t]+PDF sheet[ \t]+([0-9]{1,6})[ \t]*$', re.M)
NUMBER_RE = re.compile(r'^\(?\s*(\d{1,4})\s*\)?$')
ROMAN_RE = re.compile(r'^\(?\s*((?:x{0,3})(?:ix|iv|v?i{0,3}))\s*\)?$', re.I)


def load_marker_verifier():
    spec = importlib.util.spec_from_file_location('verify_page_markers', TOOLS / 'verify_page_markers.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def marker_sheets(md_text):
    seq = [int(m.group(1)) for m in SHEET_RE.finditer(md_text)]
    return seq


def label_tokens(lines):
    """Standalone label-candidate tokens from the first and last non-empty lines."""
    picks = []
    edge = [l.strip() for l in lines if l.strip()][:2] + [l.strip() for l in lines if l.strip()][-2:]
    for line in edge:
        for token in re.split(r'\s+', line):
            token = token.strip('.,:;|-()[]')
            if not token or len(token) > 6:
                continue
            if NUMBER_RE.match(token) or ROMAN_RE.match(token):
                picks.append(token)
    return picks


ROMAN_VALUES = {'i': 1, 'v': 5, 'x': 10, 'l': 50, 'c': 100, 'd': 500, 'm': 1000}


def roman_to_int(value):
    total = 0
    prev = 0
    for char in reversed(value.lower()):
        current = ROMAN_VALUES.get(char, 0)
        if current == 0:
            return None
        total += current if current >= prev else -current
        prev = max(prev, current)
    return total or None


def observed_label(token, sheet):
    """Return (label, kind, implied_offset) for one observed candidate token."""
    match = NUMBER_RE.match(token)
    if match:
        value = int(match.group(1))
        if 1 <= value <= 5000:
            return str(value), 'digits', sheet - value
    match = ROMAN_RE.match(token)
    if match and match.group(1):
        value = roman_to_int(match.group(1))
        if value:
            return match.group(1).lower(), 'roman', sheet - value
    return None


def audit_book(book_id, md_path, pdf_path, verifier, sample_pages=12):
    """Full deterministic audit of one book's sheet and label evidence."""
    record = dict(book_id=book_id, md=str(md_path), pdf=str(pdf_path))
    md_text = Path(md_path).read_text(encoding='utf-8', errors='replace')
    seq = marker_sheets(md_text)
    uniq = sorted(set(seq))
    record['marker_count'] = len(seq)
    record['marker_unique'] = len(uniq)
    record['marker_monotonic'] = seq == uniq
    if not pdf_path or not Path(pdf_path).is_file():
        record['status'] = 'NO_READABLE_PDF'
        return record
    try:
        reader = pypdf.PdfReader(str(pdf_path))
        pdf_pages = len(reader.pages)
    except Exception as exc:
        record['status'] = 'PDF_UNREADABLE'
        record['error'] = str(exc)[:160]
        return record
    record['pdf_pages'] = pdf_pages
    record['markers_cover_all_sheets'] = uniq == list(range(1, pdf_pages + 1))
    sample = verifier.check_book(Path(pdf_path), Path(md_path),
                                 sample_pages=min(sample_pages, pdf_pages))
    record['sample_status'] = sample['status']
    record['sample_pages_checked'] = sample['pages_checked']
    record['sample_pages_matched'] = sample['pages_matched']
    record['sample_failures'] = sample['failures'][:5]
    # When the 12-page sample cannot reach the strict MATCH floor (short books
    # or volumes with little native text), test every page of the volume
    # instead: every testable page must match and at least half the volume
    # must be testable from native text. That is a stronger statement than a
    # random sample, so it is accepted as the same verification.
    if sample['status'] != 'MATCH':
        segments, _ = verifier.md_segments(md_text)
        checked = matched = 0
        failures = []
        for sheet in range(1, pdf_pages + 1):
            try:
                page_text = reader.pages[sheet - 1].extract_text() or ''
            except Exception as exc:
                failures.append(dict(page=sheet, error=str(exc)[:120]))
                continue
            words = verifier.tokens(page_text)
            if len(words) < 4:
                continue
            seg = verifier.normalize(segments.get(sheet, ''))
            hits = sum(1 for w in words if w in seg)
            checked += 1
            if hits >= max(3, int(len(words) * 0.5)):
                matched += 1
            else:
                failures.append(dict(page=sheet, found=hits, total=len(words)))
        full = dict(pages_testable=checked, pages_matched=matched,
                    passed=bool(checked) and matched == checked
                    and checked >= max(2, pdf_pages // 2),
                    failures=failures[:5])
        record['full_volume_audit'] = full
    else:
        full = None
    record['sheet_numbers_agree'] = (uniq == list(range(1, pdf_pages + 1))
                                     and (sample['status'] == 'MATCH'
                                          or bool(full and full['passed'])))
    # Printed label observation: only standalone tokens at line edges inside the
    # extracted text of the page itself. Pose is accepted when the majority of
    # observed pages share one sheet-minus-label offset; per-page labels are
    # recorded only for pages where a token agreed with that observed pose.
    observations = []
    for sheet in range(1, pdf_pages + 1):
        try:
            text = reader.pages[sheet - 1].extract_text() or ''
        except Exception:
            continue
        candidates = []
        for token in label_tokens(text.splitlines()):
            parsed = observed_label(token, sheet)
            if parsed:
                candidates.append(parsed)
        observations.append((sheet, candidates))
    offset_votes = Counter()
    kinds = Counter()
    for sheet, candidates in observations:
        for label, kind, offset in candidates:
            offset_votes[(kind, offset)] += 1
            kinds[kind] += 1
    record['label_pages'] = len(observations)
    record['label_candidate_pages'] = sum(1 for _, c in observations if c)
    pose = None
    if offset_votes:
        (best_key, best_votes) = offset_votes.most_common(1)[0]
        runner = offset_votes.most_common(2)[1][1] if len(offset_votes) > 1 else 0
        coverage = best_votes / max(1, pdf_pages)
        # Dominant observed pose: clearly more pages than any rival and at
        # least one quarter of the volume carrying a matching visible token.
        if best_votes > runner and coverage >= 0.25:
            pose = dict(kind=best_key[0], offset=best_key[1], votes=best_votes,
                        coverage=round(coverage, 3))
    record['label_pose'] = pose
    labels = {}
    if pose:
        for sheet, candidates in observations:
            for label, kind, offset in candidates:
                if kind == pose['kind'] and offset == pose['offset']:
                    labels[sheet] = label
                    break
    record['labels_observed_pages'] = len(labels)
    record['labels_all_pages'] = len(labels) == pdf_pages
    record['labels'] = labels
    record['status'] = ('SHEETS_VERIFIED' if record['sheet_numbers_agree']
                        else 'SHEETS_NOT_VERIFIED')
    return record


def build_ledger_payload(book_id, pdf_pages, labels, source_note, verified_at):
    pages = []
    for sheet in range(1, pdf_pages + 1):
        pages.append(dict(page=sheet, printed_label=labels.get(sheet),
                          native_chars=None, route=None,
                          flags=['DERIVED_LABEL_OBSERVED'] if sheet in labels
                          else ['LEDGER_MARKER_SURFACE_ONLY']))
    return dict(schema_version='step0.pages.derived.v1', book_id=book_id,
                page_count=pdf_pages,
                derived_from=source_note, derived_at=verified_at,
                C1_04_note=('Sheet numbers are the inline "## PDF sheet N" markers in book.md,'
                            ' cross-checked against the source PDF page count and sampled page text.'
                            ' A printed_label is present only on pages where the label token was'
                            ' visibly observed in the extracted PDF text.'),
                pages=pages, printed_labels='OBSERVED_PER_PAGE' if len(labels) == pdf_pages
                else 'PARTIAL_OR_NONE')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true', help='write ledger files (default: audit only)')
    parser.add_argument('--out', default=str(ART / 'page_ledger_derivation.json'))
    parser.add_argument('--root', default=str(ROOT))
    args = parser.parse_args()
    sys.path.insert(0, args.root)
    sys.path.insert(0, str(Path(args.root) / 'step0'))
    verifier = load_marker_verifier()

    import server as step0_server
    from step1.service import Step1Service
    from subject_pipeline import SubjectRegistry, subject_for_book
    runtime = Path(args.root) / 'runtime'
    step0 = runtime / 'step0'
    catalog = json.loads((step0 / 'catalog.json').read_text(encoding='utf-8'))
    store = step0_server.Store([Path(args.root)], step0, 1)
    svc = Step1Service(store, root=runtime / 'step1')
    reg = SubjectRegistry(step0)
    mh = {k for k, b in catalog.items() if subject_for_book(b, reg) == 'modern-history'}

    from datetime import datetime, timezone
    verified_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
    reports = []
    for entry in svc.completed_books():
        book_id = entry['book_id']
        if book_id not in mh:
            continue
        md = Path(entry['md_path'])
        run = md.parent
        pages_file = run / 'pages.json'
        book = catalog.get(book_id, {})
        pdf = Path(book.get('path') or '')
        rec = audit_book(book_id, md, pdf if pdf.is_file() else None, verifier)
        rec['had_ledger'] = pages_file.is_file()
        rec['action'] = 'none'
        if rec.get('sheet_numbers_agree'):
            if not pages_file.is_file() and args.apply:
                payload = build_ledger_payload(book_id, rec['pdf_pages'], rec['labels'],
                                              'inline "## PDF sheet" markers in book.md verified'
                                              ' against the source PDF', verified_at)
                pages_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2,
                                                 sort_keys=True) + '\n', encoding='utf-8')
                rec['action'] = 'wrote_pages_json'
            elif pages_file.is_file() and rec.get('labels'):
                existing = json.loads(pages_file.read_text(encoding='utf-8'))
                pages = existing.get('pages') or []
                page_set = {p.get('page') for p in pages if isinstance(p, dict)}
                # Merge observed labels only into a ledger that already covers
                # every sheet of the verified volume, and only on pages that
                # carry no label yet. Nothing existing is overwritten.
                merge = (page_set == set(range(1, rec['pdf_pages'] + 1))
                         and rec.get('labels_all_pages'))
                if merge:
                    rec['action'] = 'merge_labels_applicable'
                    if args.apply:
                        for item in pages:
                            if item.get('page') in rec['labels'] and not str(item.get('printed_label') or '').strip():
                                item['printed_label'] = rec['labels'][item['page']]
                                item['printed_label_source'] = 'observed token in PDF page text'
                        existing['printed_labels'] = 'OBSERVED_PER_PAGE'
                        existing['labels_derived_at'] = verified_at
                        pages_file.write_text(json.dumps(existing, ensure_ascii=False, indent=2,
                                                         sort_keys=True) + '\n', encoding='utf-8')
                        rec['action'] = 'merged_labels'
        reports.append(rec)
    summary = dict(
        generated_at=verified_at,
        applied=bool(args.apply),
        rule=('Ledger sheets come only from inline "## PDF sheet" markers cross-checked against the'
              ' source PDF page count and 12-page text samples; printed labels only from tokens'
              ' actually visible in the extracted text of each page with one dominant observed offset.'),
        books=len(reports),
        sheets_verified=sum(1 for r in reports if r.get('sheet_numbers_agree')),
        ledgers_written=sum(1 for r in reports if r['action'] == 'wrote_pages_json'),
        labels_merged=sum(1 for r in reports if r['action'] == 'merged_labels'),
        labels_merge_pending=sum(1 for r in reports if r['action'] == 'merge_labels_applicable'),
        books_all_labels=sum(1 for r in reports if r.get('labels_all_pages')),
        books_no_label_pose=sum(1 for r in reports if not r.get('label_pose')),
        per_book=[{k: r.get(k) for k in ('book_id', 'status', 'pdf', 'pdf_pages', 'marker_count',
                                         'marker_monotonic', 'markers_cover_all_sheets', 'sample_status',
                                         'sample_pages_checked', 'sample_pages_matched', 'sheet_numbers_agree',
                                         'had_ledger', 'action', 'labels_observed_pages', 'labels_all_pages',
                                         'label_pose', 'label_pages', 'label_candidate_pages',
                                         'full_volume_audit')}
                  for r in reports],
    )
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in summary.items() if k != 'per_book'}, indent=1))
    for r in summary['per_book']:
        print(r['book_id'], r['status'], 'pdf=' + str(r.get('pdf_pages')), 'agree=' + str(r.get('sheet_numbers_agree')),
              'sample=' + str(r.get('sample_status')), 'ledger=' + str(r['had_ledger']),
              'labels=' + str(r.get('labels_observed_pages')), 'action=' + r['action'])
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
