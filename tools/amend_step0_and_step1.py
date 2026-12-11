"""Incremental Step 0 amend + Step 1 rebuild for a single subject.

Processes only new or modified books (by SHA-256) in Step 0, preserves
unchanged/off-host book records in toc.json, extracts TOC rows only for
added/updated books, rebuilds skeleton.json, story.json, coverage.json,
coverage.md, and runs Step 1 validation without ever accepting Owner gates.

Usage:
    python3 tools/amend_step0_and_step1.py --subject modern-history
"""

import argparse
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
NOV = PROJECT / 'paper new nov'


def _utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def _read_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return default


def _atomic_write_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile(
        'w', encoding='utf-8', dir=str(path.parent),
        prefix=path.name + '.', suffix='.tmp', delete=False,
    )
    try:
        with handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)
            handle.write('\n')
        os.replace(handle.name, path)
    except BaseException:
        try:
            os.unlink(handle.name)
        except OSError:
            pass
        raise


def _legacy(subject, project_root, nov_root):
    names = {
        'polity': 'canonical_topics.json',
        'modern-history': 'canonical_topics.modern-history.json',
        'economy': 'canonical_topics.economy.json',
        'geography': 'canonical_topics.geography.json',
        'science': 'canonical_topics.science.json',
    }
    name = names.get(str(subject or '').strip().casefold())
    if not name:
        return []
    for path in (Path(project_root) / 'step1' / name, Path(nov_root) / 'step1' / name):
        payload = _read_json(path)
        if not isinstance(payload, dict):
            continue
        raw = payload.get('chapters') or payload.get('nodes') or []
        if isinstance(raw, list):
            return [
                dict(source_file=path.name, item=item, is_accepted=False)
                for item in raw if isinstance(item, dict)
            ]
    return []


def _quarantine(nov_root, book_id):
    state = _read_json(Path(nov_root) / 'runtime' / 'step2' / 'books' / str(book_id) / 'state.json')
    if not isinstance(state, dict):
        return None
    quarantine = state.get('quarantine')
    if state.get('usable') is False or str(state.get('status') or '') == 'NOT_USABLE':
        return quarantine if isinstance(quarantine, dict) else dict(decision='NOT_USABLE')
    return None


class _EmptyStore:
    jobs = {}
    catalog = {}


def _merge_toc(existing_toc, new_toc, replace_ids, generated_at, toc_extractor, topic_dedup):
    replace_set = {str(bid) for bid in replace_ids if bid}
    books = [
        b for b in (existing_toc.get('books') or [])
        if isinstance(b, dict) and str(b.get('book_id') or '') not in replace_set
    ]
    rows = [
        r for r in (existing_toc.get('toc') or [])
        if isinstance(r, dict) and str(r.get('book_id') or '') not in replace_set
    ]
    sheets = [
        s for s in (existing_toc.get('sheets') or [])
        if isinstance(s, dict) and str(s.get('book_id') or '') not in replace_set
    ]
    gaps = [
        g for g in (existing_toc.get('gaps') or [])
        if isinstance(g, dict) and str(g.get('book_id') or '') not in replace_set
    ]
    refused = [
        rf for rf in (existing_toc.get('refused') or [])
        if isinstance(rf, dict) and str(rf.get('book_id') or '') not in replace_set
    ]

    books.extend(new_toc.get('books') or [])
    rows.extend(new_toc.get('toc') or [])
    sheets.extend(new_toc.get('sheets') or [])
    gaps.extend(new_toc.get('gaps') or [])
    refused.extend(new_toc.get('refused') or [])

    books.sort(key=lambda item: str(item.get('book_id') or ''))
    deduped_rows, dedupe_meta = topic_dedup.dedupe_rows(rows)

    merged = {
        'schema_version': toc_extractor.SCHEMA_VERSION,
        'generated_at': generated_at,
        'books': books,
        'toc': deduped_rows,
        'sheets': sheets,
        'gaps': gaps,
        'refused': refused,
        'dedupe': dedupe_meta,
    }
    merged['evidence_sha256'] = toc_extractor.sha256_bytes(
        toc_extractor.canonical_json(merged).encode('utf-8')
    )
    return merged


def amend_step0_and_step1(
    subject,
    repo_root=None,
    nov_root=None,
    index_path=None,
    run_step1=True,
    validate=True,
):
    subj = str(subject or '').strip().lower()
    if not subj:
        return {'ok': False, 'error': 'subject is required'}

    repo = Path(repo_root) if repo_root else PROJECT
    nov = Path(nov_root) if nov_root else (repo / 'paper new nov')

    for p in (str(nov), str(nov / 'step0'), str(nov / 'step1')):
        if p not in sys.path:
            sys.path.insert(0, p)

    import book_index_loader
    step0_report = book_index_loader.amend_subject_books(
        subj, repo_root=repo, nov_root=nov, index_path=index_path
    )
    if not step0_report.get('ok'):
        return step0_report

    if not run_step1:
        return {'ok': True, 'subject': subj, 'step0': step0_report}

    import toc_extractor
    import skeleton_builder
    import story_coverage
    import topic_spine
    import topic_dedup
    import validator_guard
    from step1.service import Step1Service

    step1_root = nov / 'runtime' / 'step1' / subj
    step1_root.mkdir(parents=True, exist_ok=True)
    toc_path = step1_root / 'toc.json'
    existing_toc = _read_json(toc_path, None)
    if not isinstance(existing_toc, dict):
        existing_toc = {
            'schema_version': toc_extractor.SCHEMA_VERSION,
            'generated_at': _utc_now(),
            'books': [],
            'toc': [],
            'sheets': [],
            'gaps': [],
            'refused': [],
        }

    existing_book_ids = {
        str(b.get('book_id')) for b in (existing_toc.get('books') or [])
        if isinstance(b, dict) and b.get('book_id')
    }
    changed_ids = set(step0_report.get('changed_book_ids') or [])
    deleted_ids = [str(b) for b in (step0_report.get('deleted') or []) if b]

    specs_to_extract = []
    for entry in (step0_report.get('entries') or []):
        bid = str(entry.get('book_id') or '').strip()
        if not bid:
            continue
        if bid in changed_ids or bid not in existing_book_ids:
            raw_md_path = str(entry.get('md_path') or '')
            md_path = Path(raw_md_path)
            if not md_path.is_absolute():
                md_path = repo / md_path
            if not md_path.is_file():
                continue
            pages_path = md_path.with_name('pages.json')
            try:
                md_rel = md_path.resolve().relative_to(repo.resolve()).as_posix()
            except ValueError:
                md_rel = md_path.as_posix()
            specs_to_extract.append({
                'book_id': bid,
                'title': str(entry.get('title') or bid),
                'md_path': str(md_path),
                'pages_path': str(pages_path),
                'md_rel': md_rel,
                'relative_path': str(entry.get('relative_path') or ''),
            })

    now = _utc_now()
    extracted_ids = [s['book_id'] for s in specs_to_extract]
    if specs_to_extract:
        new_toc = toc_extractor.build_toc(specs_to_extract, generated_at=now)
        for b in new_toc.get('books') or []:
            b.setdefault('md_status', 'COMPLETED')
            decision = _quarantine(nov, b.get('book_id'))
            if decision is not None:
                b['usable'] = False
                b['quarantine'] = decision
        merged_toc = _merge_toc(
            existing_toc, new_toc, extracted_ids, now, toc_extractor, topic_dedup
        )
        if deleted_ids:
            ds = set(deleted_ids)
            for key in ('books', 'toc', 'sheets', 'gaps', 'refused'):
                merged_toc[key] = [r for r in (merged_toc.get(key) or [])
                                   if str(r.get('book_id') or '') not in ds]
        _atomic_write_json(toc_path, merged_toc)
    elif deleted_ids:
        ds = set(deleted_ids)
        merged_toc = dict(existing_toc)
        for key in ('books', 'toc', 'sheets', 'gaps', 'refused'):
            merged_toc[key] = [r for r in (merged_toc.get(key) or [])
                               if str(r.get('book_id') or '') not in ds]
        merged_toc['generated_at'] = now
        _atomic_write_json(toc_path, merged_toc)
    else:
        merged_toc = existing_toc
        if not toc_path.is_file():
            _atomic_write_json(toc_path, merged_toc)

    rows_for_spine = [
        dict(
            title=item.get('title'),
            book_id=item.get('book_id'),
            sheet_start=item.get('sheet_start'),
            sheet_end=item.get('sheet_end'),
        )
        for item in (merged_toc.get('toc') or [])
        if isinstance(item, dict)
        and item.get('book_id')
        and item.get('title')
        and int(item.get('level') or 0) == 1
        and not item.get('whole_book')
    ]
    spine = None
    try:
        spine = topic_spine.derive_topic_spine(rows_for_spine, root=nov, subject=subj)
    except Exception:
        spine = None

    skeleton = skeleton_builder.build_skeleton(
        merged_toc,
        legacy=_legacy(subj, repo, nov),
        generated_at=merged_toc.get('generated_at') or now,
        spine=spine,
    )
    skeleton['acceptance_status'] = 'PENDING_M4_REVIEW'
    skeleton['is_accepted_toc'] = False
    skeleton['step2_status'] = 'HELD'
    skeleton['step3_status'] = 'HELD_STEP3'
    skeleton['holds'] = ['HELD_STEP2', 'HELD_STEP3']
    _atomic_write_json(step1_root / 'skeleton.json', skeleton)

    cov_result = story_coverage.run(step1_root, subj)
    coverage = cov_result.get('coverage') or {}
    totals = coverage.get('totals') or {}
    story = cov_result.get('story') or {}

    validation_summary = None
    if validate:
        svc = Step1Service(_EmptyStore(), root=step1_root)
        report = svc.validate()
        toc_rows = merged_toc.get('toc') or []
        skel_nodes = skeleton.get('nodes') or []
        extra_checks = validator_guard.step1_legibility_gates(toc_rows, skel_nodes)
        existing_names = {c.get('check') for c in (report.get('checks') or []) if isinstance(c, dict)}
        for chk in extra_checks:
            if chk['check'] not in existing_names:
                report.setdefault('checks', []).append(chk)
        if skel_nodes or toc_rows:
            report['ok'] = all(
                bool(c.get('ok')) for c in (report.get('checks') or []) if isinstance(c, dict)
            )
            report['state'] = 'PASS' if report.get('ok') else 'FAIL'
        else:
            report['ok'] = None
            report['state'] = 'NO_EVIDENCE'
        report['subject'] = subj
        report['evidence_root'] = str(step1_root)
        _atomic_write_json(step1_root / 'latest_step1_validation.json', report)
        checks = [c for c in (report.get('checks') or []) if isinstance(c, dict)]
        failed = [c.get('check') for c in checks if not c.get('ok')]
        validation_summary = {
            'state': report.get('state'),
            'ok': report.get('ok'),
            'passed_checks': len(checks) - len(failed),
            'total_checks': len(checks),
            'failed_checks': failed,
        }

    all_toc_rows = merged_toc.get('toc') or []
    return {
        'ok': True,
        'subject': subj,
        'step0': {
            'discovered': step0_report.get('discovered', 0),
            'added': step0_report.get('added', []),
            'updated': step0_report.get('updated', []),
            'unchanged': step0_report.get('unchanged', []),
            'pages_repaired': step0_report.get('pages_repaired', 0),
            'total_index_books': step0_report.get('total_index_books', 0),
        },
        'step1': {
            'extracted_books': extracted_ids,
            'preserved_books': len(existing_book_ids - set(extracted_ids)),
            'books_in_toc': len(merged_toc.get('books') or []),
            'toc_rows': len(all_toc_rows),
            'ambiguous_rows': sum(1 for r in all_toc_rows if r.get('status') == 'AMBIGUOUS_HEADING'),
            'unconfirmed_rows': sum(1 for r in all_toc_rows if r.get('status') == 'UNCONFIRMED_LOCATOR'),
            'unlegible_rows': sum(1 for r in all_toc_rows if r.get('status') == 'UNLEGIBLE_TEXT'),
            'skeleton_nodes': len(skeleton.get('nodes') or []),
            'is_accepted_toc': skeleton.get('is_accepted_toc'),
            'acceptance_status': skeleton.get('acceptance_status'),
            'units': totals.get('units'),
            'covered_real': totals.get('covered_real'),
            'partial': totals.get('partial'),
            'gap': totals.get('gap'),
            'topic_coverage_pct': totals.get('topic_coverage_pct'),
            'segments': story.get('segments'),
            'fictional_segments': story.get('fictional_segments'),
            'units_note': cov_result.get('units_note'),
        },
        'validation': validation_summary,
        'gap_notification': (coverage.get('gap_notification') or _read_json(step1_root / 'gap_notification.json', None)),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description='Incrementally amend Step 0 + rebuild Step 1 for one subject.')
    parser.add_argument('--subject', required=True, help='Subject slug, e.g. modern-history, polity, economy, current_affairs')
    parser.add_argument('--no-step1', action='store_true', help='Only amend Step 0 book_md_index.json')
    parser.add_argument('--no-validate', action='store_true', help='Skip Step 1 validation snapshot')
    args = parser.parse_args(argv)
    report = amend_step0_and_step1(
        args.subject,
        run_step1=not args.no_step1,
        validate=not args.no_validate,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report.get('ok') else 1


if __name__ == '__main__':
    raise SystemExit(main())
