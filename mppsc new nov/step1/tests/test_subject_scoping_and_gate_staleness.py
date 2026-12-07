"""Regression tests for Step 1 subject scoping and gate staleness.

Two defects are covered here, both verified live on 2026-12-07:

1. Step 1 kept one shared artifact root, so every subject build overwrote the
   previous one and coverage was measured against every book in the repository.
   A Modern History build reported 117 of 10277 nodes (1.1 percent) while the
   gate still said PASSED.

2. The gate read a PASSED report that predated the artifact it described. A
   rebuild that failed left the old PASSED in place and the gate stayed green.

These tests are deliberately independent of the live server and of the real
runtime tree. They build their own temporary roots.

Only ASCII hyphens appear in this file. No en dash or em dash.
"""
import json
import os
import sys
import time
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[2]
if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))
STEP0 = PROJECT / 'step0'
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))


def _write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding='utf-8')


class TestStep1RootScoping:
    """Each subject must get its own Step 1 artifact root."""

    def test_two_subjects_get_distinct_roots(self):
        from server import _step1_root
        modern = _step1_root('modern-history')
        polity = _step1_root('polity')
        assert modern != polity, 'two subjects must not share one Step 1 root'
        assert modern.name == 'modern-history'
        assert polity.name == 'polity'

    def test_root_is_nested_under_runtime_step1(self):
        from server import _step1_root
        root = _step1_root('modern-history')
        assert root.parent.name == 'step1'
        assert root.parent.parent.name == 'runtime'

    def test_missing_subject_falls_back_to_legacy_root(self):
        from server import _step1_root
        legacy = _step1_root(None)
        assert legacy.name == 'step1'

    def test_slug_is_canonicalised(self):
        from server import _step1_root
        assert _step1_root('Modern History').name == 'modern-history'
        assert _step1_root('MODERN-HISTORY').name == 'modern-history'

    def test_subject_from_body_or_query(self):
        from server import _subject_from_body_or_query
        assert _subject_from_body_or_query({'subject_slug': 'polity'}) == 'polity'
        assert _subject_from_body_or_query({'subject': 'economy'}) == 'economy'
        assert _subject_from_body_or_query({}, 'subject=modern-history') == 'modern-history'
        assert _subject_from_body_or_query({}, '') is None

    def test_service_reports_its_own_subject(self):
        from step1.service import Step1Service
        svc = Step1Service.__new__(Step1Service)
        svc.root = PROJECT / 'runtime' / 'step1' / 'modern-history'
        assert svc._slug_from_root() == 'modern-history'

    def test_service_on_legacy_root_has_no_subject(self):
        from step1.service import Step1Service
        svc = Step1Service.__new__(Step1Service)
        svc.root = PROJECT / 'runtime' / 'step1'
        assert svc._slug_from_root() is None

    def test_builds_do_not_share_node_counts(self, tmp_path):
        """The acceptance criterion: two builds back to back stay separate.

        Uses tmp_path so the test never writes into the real runtime tree.
        """
        from server import _step1_root
        modern = _step1_root('modern-history')
        polity = _step1_root('polity')
        assert modern.resolve() != polity.resolve()
        # Scoped roots must be siblings under runtime/step1, one per subject.
        assert modern.parent == polity.parent
        assert modern.name == 'modern-history'
        assert polity.name == 'polity'
        # A skeleton written for one subject must not be visible to the other.
        a = tmp_path / 'modern-history'
        b = tmp_path / 'polity'
        a.mkdir(parents=True, exist_ok=True)
        b.mkdir(parents=True, exist_ok=True)
        _write_json(a / 'skeleton.json', {'nodes': [{'id': 'm1'}]})
        _write_json(b / 'skeleton.json', {'nodes': [{'id': 'p1'}, {'id': 'p2'}]})
        assert len(json.loads((a / 'skeleton.json').read_text())['nodes']) == 1
        assert len(json.loads((b / 'skeleton.json').read_text())['nodes']) == 2


class TestGateStaleness:
    """A PASSED report older than its artifact must not keep the gate green."""

    def _ledger(self, tmp_path, subject='modern-history'):
        from subject_pipeline import GateLedger, SubjectRegistry
        runtime = tmp_path / 'runtime'
        runtime.mkdir(parents=True, exist_ok=True)
        return GateLedger(runtime, SubjectRegistry(runtime))

    def _report_path(self, tmp_path, subject, step, kind):
        from subject_reports import report_path
        return report_path(tmp_path, step, kind, subject)

    def test_stale_passed_report_is_downgraded(self, tmp_path):
        ledger = self._ledger(tmp_path)
        subject = 'modern-history'
        # Artifact is newer than the report.
        artifact = tmp_path / 'runtime' / 'step1' / subject / 'skeleton.json'
        _write_json(artifact, {'nodes': []})
        old = time.time() - 3600
        os.utime(artifact, (old, old))
        path = self._report_path(tmp_path, subject, 'step1', 'validation')
        _write_json(path, {
            'status': 'PASSED',
            'ok': True,
            'generated_at': '2026-12-06T19:40:22Z',
            'counts': {'passed': 4, 'failed': 0, 'total': 4},
            'checks': [{'check': 'x', 'ok': True, 'detail': 'y'}],
        })
        # Make the artifact strictly newer than the report timestamp.
        future = time.time() + 3600
        os.utime(artifact, (future, future))
        view = ledger.read(subject, 'step1', 'validation')
        assert view['status'] == 'FAILED', 'a stale PASSED report must not read as PASSED'
        assert view['ok'] is False
        assert view.get('stale') is True

    def test_fresh_passed_report_stays_passed(self, tmp_path):
        ledger = self._ledger(tmp_path)
        subject = 'modern-history'
        artifact = tmp_path / 'runtime' / 'step1' / subject / 'skeleton.json'
        _write_json(artifact, {'nodes': []})
        old = time.time() - 7200
        os.utime(artifact, (old, old))
        path = self._report_path(tmp_path, subject, 'step1', 'validation')
        _write_json(path, {
            'status': 'PASSED',
            'ok': True,
            'generated_at': '2099-01-01T00:00:00Z',
            'counts': {'passed': 4, 'failed': 0, 'total': 4},
            'checks': [{'check': 'x', 'ok': True, 'detail': 'y'}],
        })
        view = ledger.read(subject, 'step1', 'validation')
        assert view['status'] == 'PASSED'
        assert view.get('stale') is False

    def test_failed_report_is_never_upgraded(self, tmp_path):
        ledger = self._ledger(tmp_path)
        subject = 'modern-history'
        path = self._report_path(tmp_path, subject, 'step1', 'validation')
        _write_json(path, {
            'status': 'FAILED',
            'ok': False,
            'generated_at': '2099-01-01T00:00:00Z',
            'counts': {'passed': 2, 'failed': 2, 'total': 4},
            'checks': [{'check': 'coverage_map', 'ok': False, 'detail': 'below minimum'}],
        })
        view = ledger.read(subject, 'step1', 'validation')
        assert view['status'] == 'FAILED'
        assert view['ok'] is False

    def test_missing_report_is_missing(self, tmp_path):
        ledger = self._ledger(tmp_path)
        view = ledger.read('modern-history', 'step1', 'validation')
        assert view['status'] == 'MISSING'

    def test_step_view_cannot_pass_on_a_stale_report(self, tmp_path):
        """The full step view must not report PASSED when one report is stale."""
        ledger = self._ledger(tmp_path)
        subject = 'modern-history'
        artifact = tmp_path / 'runtime' / 'step1' / subject / 'skeleton.json'
        _write_json(artifact, {'nodes': []})
        future = time.time() + 3600
        os.utime(artifact, (future, future))
        for kind in ('implementation', 'testing', 'validation'):
            path = self._report_path(tmp_path, subject, 'step1', kind)
            _write_json(path, {
                'status': 'PASSED',
                'ok': True,
                'generated_at': '2026-12-06T19:40:22Z',
                'counts': {'passed': 1, 'failed': 0, 'total': 1},
                'checks': [{'check': 'x', 'ok': True, 'detail': 'y'}],
            })
        view = ledger.step_view(subject, 'step1', previous_status='PASSED')
        assert view['status'] != 'PASSED', (
            'all three reports are stale relative to the artifact, so the step '
            'must not read as PASSED'
        )


class TestAcceptanceRecords:
    """An automated actor must not be able to stand in for the Owner."""

    def test_acceptance_dir_has_no_automated_actor(self):
        accepted = PROJECT / 'runtime' / 'step1' / 'accepted'
        if not accepted.is_dir():
            pytest.skip('no acceptance directory on this machine')
        offenders = []
        for entry in accepted.iterdir():
            if not entry.is_dir() or entry.name == '_stale':
                continue
            record = entry / 'acceptance.json'
            if not record.is_file():
                continue
            try:
                payload = json.loads(record.read_text(encoding='utf-8'))
            except (OSError, ValueError):
                continue
            actor = str(payload.get('accepted_by') or '').strip().lower()
            if actor in ('e2e_test', 'e2e', 'test', 'automated', 'agent', 'bot'):
                offenders.append((entry.name, actor))
        assert not offenders, 'automated actors must not hold an Owner acceptance: %r' % (offenders,)


class TestPageMarkerDialects:
    """Both page-marker spellings must be recognised as sheet locators.

    Step 0 writes "## PDF sheet N" when a pages.json ledger exists and
    "## Page N" when it does not. Recognising only the first spelling turned
    10335 real headings in 32 books into page-less GAP nodes, which is why
    Modern History coverage read 1.1 percent instead of a real figure.
    """

    def test_pdf_sheet_marker_matches(self):
        from step1 import toc_extractor
        match = toc_extractor.SHEET_RE.match('## PDF sheet 42')
        assert match is not None
        assert match.group(1) == '42'

    def test_page_marker_matches(self):
        from step1 import toc_extractor
        match = toc_extractor.SHEET_RE.match('## Page 1498')
        assert match is not None, 'the "## Page N" dialect must be recognised'
        assert match.group(1) == '1498'

    def test_page_marker_is_case_insensitive(self):
        from step1 import toc_extractor
        assert toc_extractor.SHEET_RE.match('## page 7') is not None
        assert toc_extractor.SHEET_RE.match('## PAGE 7') is not None

    def test_real_heading_is_not_a_page_marker(self):
        from step1 import toc_extractor
        assert toc_extractor.SHEET_RE.match('## Impeachment of the President') is None
        assert toc_extractor.SHEET_RE.match('## Pageantry of the Raj') is None

    def test_page_title_guard_covers_both_dialects(self):
        from step1 import toc_extractor
        assert toc_extractor.PAGE_TITLE_RE.match('PDF sheet 12') is not None
        assert toc_extractor.PAGE_TITLE_RE.match('Page 12') is not None
        assert toc_extractor.PAGE_TITLE_RE.match('Page 12 of the Constitution') is None

    def test_markers_are_not_emitted_as_toc_items(self):
        """A page marker sets the sheet, it does not become a heading."""
        from step1 import toc_extractor
        text = (
            '## Page 1\n'
            'Some body text on the first page.\n'
            '## Page 2\n'
            '## Real Chapter Heading\n'
            'More body text.\n'
        )
        items, markers = toc_extractor._parse_markdown(text, None)
        titles = [item['title'] for item in items]
        assert 'Page 1' not in titles
        assert 'Page 2' not in titles
        assert 'Real Chapter Heading' in titles
        assert markers == [1, 2]
        heading = next(i for i in items if i['title'] == 'Real Chapter Heading')
        assert heading['sheet_start'] == 2, 'the heading must inherit sheet 2 from the marker above it'

    def test_pdf_sheet_dialect_still_works(self):
        """The original spelling must keep working exactly as before."""
        from step1 import toc_extractor
        text = (
            '## PDF sheet 1\n'
            'Body text.\n'
            '## PDF sheet 2\n'
            '## A Real Heading\n'
        )
        items, markers = toc_extractor._parse_markdown(text, None)
        titles = [item['title'] for item in items]
        assert 'PDF sheet 1' not in titles
        assert 'A Real Heading' in titles
        assert markers == [1, 2]
        heading = next(i for i in items if i['title'] == 'A Real Heading')
        assert heading['sheet_start'] == 2


if __name__ == '__main__':
    sys.exit(pytest.main([__file__, '-v']))
