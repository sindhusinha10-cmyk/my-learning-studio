"""Tests for deterministic heading recovery from page-marker markdown.

The corpus has two extraction dialects. The "Page N" dialect carries no
markdown headings at all, so the TOC extractor saw only page markers and
every node became a GAP. These tests pin the recovery rules that turn the
printed text back into a real chapter structure, using only lines that are
already in the source.

Only ASCII hyphens appear in this file. No en dash or em dash.
"""
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[2]
if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))

from step1 import heading_recovery as hr


class TestPageMarkers:
    def test_page_marker_sets_sheet(self):
        text = '## Page 7\nSome body text.\n'
        headings = hr.extract_headings(text)
        assert headings == []

    def test_pdf_sheet_marker_sets_sheet(self):
        text = '## PDF sheet 12\nA REAL HEADING\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['sheet'] == 12

    def test_comment_page_marker_sets_sheet(self):
        text = '<!-- page 5 -->\nA REAL HEADING\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['sheet'] == 5

    def test_comment_page_marker_is_not_a_heading(self):
        text = '<!-- page 5 -->\nSome body text.\n'
        assert hr.extract_headings(text) == []

    def test_no_text_page_is_skipped(self):
        text = '## Page 3\n[No extractable text - scanned/image page; OCR unavailable in this environment]\n'
        assert hr.extract_headings(text) == []


class TestFrontMatterDebris:
    def test_editor_is_not_a_heading(self):
        text = '## Page 1\nEDITOR\nbody text follows.\n'
        assert hr.extract_headings(text) == []

    def test_spectrum_books_is_not_a_heading(self):
        text = '## Page 1\nSPECTRUM BOOKS (P) LTD.\nbody text follows.\n'
        assert hr.extract_headings(text) == []

    def test_revised_and_enlarged_edition_is_not_a_heading(self):
        text = '## Page 1\nREVISED AND ENLARGED EDITION\nbody text follows.\n'
        assert hr.extract_headings(text) == []

    def test_new_delhi_address_is_not_a_heading(self):
        text = '## Page 1\nNEW DELHI 110 058\nbody text follows.\n'
        assert hr.extract_headings(text) == []

    def test_deepak_photostat_is_not_a_heading(self):
        text = '## Page 2\nDEEPAK PHOTOSTAT 9310521834\nbody text follows.\n'
        assert hr.extract_headings(text) == []

    def test_x_factor_notes_is_not_a_heading(self):
        text = '## Page 1\nX-FACTOR NOTES FOR UPSC MAINS 2026\nbody text follows.\n'
        assert hr.extract_headings(text) == []

    def test_real_caps_heading_still_detected(self):
        text = '## Page 1\nTHE COMPANY RULE\nbody text follows.\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'] == 'THE COMPANY RULE'


class TestSingleLetterNodes:
    def test_single_letter_a_is_not_a_heading(self):
        text = '## Page 1\nA\nbody text follows.\n'
        assert hr.extract_headings(text) == []

    def test_single_letter_j_is_not_a_heading(self):
        text = '## Page 1\nJ\nbody text follows.\n'
        assert hr.extract_headings(text) == []

    def test_mcq_options_are_not_headings(self):
        text = '## Page 1\nA B C D\nbody text follows.\n'
        assert hr.extract_headings(text) == []



class TestCapsHeadings:
    def test_simple_caps_heading(self):
        text = '## Page 5\nTHE COMPANY RULE\nbody text follows here.\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'] == 'THE COMPANY RULE'
        assert headings[0]['sheet'] == 5
        assert headings[0]['source'] == 'caps'

    def test_wrapped_caps_heading_is_joined(self):
        text = '## Page 9\nEXPERTS COMMITTEE OF THE\nCONGRESS\nWhile elections were still in progress.\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'] == 'EXPERTS COMMITTEE OF THE CONGRESS'

    def test_wrap_stops_at_sentence_end(self):
        text = '## Page 9\nSOME HEADING.\nANOTHER LINE\n'
        headings = hr.extract_headings(text)
        assert headings[0]['title'] == 'SOME HEADING.'

    def test_body_sentence_is_not_a_heading(self):
        text = '## Page 4\nThis is an ordinary body sentence in mixed case.\n'
        assert hr.extract_headings(text) == []

    def test_lowercase_line_is_not_a_heading(self):
        text = '## Page 4\nall lowercase words here\n'
        assert hr.extract_headings(text) == []


class TestChapterAndPart:
    def test_chapter_with_bare_number_and_title(self):
        text = '## Page 29\nCHAPTER\n1\nHistorical\nBackground\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'].startswith('CHAPTER 1')
        assert headings[0]['source'] == 'chapter'
        assert headings[0]['level'] == 1

    def test_chapter_with_inline_number(self):
        text = '## Page 20\nCHAPTER 5\n'
        headings = hr.extract_headings(text)
        assert headings[0]['title'].startswith('CHAPTER 5')

    def test_part_heading(self):
        text = '## Page 28\nPART I\nCONSTITUTIONAL\nFRAMEWORK\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'] == 'PART I CONSTITUTIONAL FRAMEWORK'
        assert headings[0]['level'] == 1


class TestNumberedSections:
    def test_numbered_section_heading(self):
        text = '## Page 12\n1.2 Salient Features\nbody text.\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'].startswith('1.2 Salient Features')
        assert headings[0]['source'] == 'numbered'
        assert headings[0]['level'] == 3


class TestRomanNumeralHeadings:
    def test_roman_numeral_heading_with_period(self):
        text = '## Page 10\nI. Raja Rammohan Roy and Brahmo Samaj\nbody text follows.\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'] == 'I. Raja Rammohan Roy and Brahmo Samaj'
        assert headings[0]['sheet'] == 10
        assert headings[0]['source'] == 'roman'
        assert headings[0]['level'] == 2

    def test_roman_numeral_heading_without_period(self):
        text = '## Page 11\nIV Socio-Religious Reform\nbody text follows.\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'] == 'IV Socio-Religious Reform'
        assert headings[0]['source'] == 'roman'
        assert headings[0]['level'] == 2

    def test_roman_numeral_body_sentence_is_not_a_heading(self):
        text = '## Page 12\nI saw the reforms spread across the province.\n'
        assert hr.extract_headings(text) == []


class TestTitleCaseHeadings:
    def test_title_case_section_heading(self):
        text = '## Page 15\nSocio-Cultural Reform Movements\nbody text follows.\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'] == 'Socio-Cultural Reform Movements'
        assert headings[0]['sheet'] == 15
        assert headings[0]['source'] == 'titlecase'
        assert headings[0]['level'] == 3

    def test_short_title_case_heading(self):
        text = '## Page 16\nThe Revolt\nbody text.\n'
        headings = hr.extract_headings(text)
        assert len(headings) == 1
        assert headings[0]['title'] == 'The Revolt'
        assert headings[0]['source'] == 'titlecase'

    def test_title_case_ending_in_period_is_not_a_heading(self):
        text = '## Page 17\nSocio-Cultural Reform Movements.\nbody text.\n'
        assert hr.extract_headings(text) == []

    def test_body_sentence_is_not_title_case_heading(self):
        text = '## Page 18\nThe reforms were introduced by the government in the year.\n'
        assert hr.extract_headings(text) == []


class TestBoilerplateRejection:
    def test_isbn_is_rejected(self):
        text = '## Page 2\nISBN-13: 978-93-6444-767-6\n'
        assert hr.extract_headings(text) == []

    def test_publisher_advert_is_rejected(self):
        text = '## Page 46\nFREE BOOKS, NOTES & VIDEOS FOR CIVILSERVICES\n'
        assert hr.extract_headings(text) == []

    def test_url_is_rejected(self):
        text = '## Page 3\nWWW.EXAMPLE.COM\n'
        assert hr.extract_headings(text) == []


class TestRunningHeaders:
    def test_title_repeated_across_many_pages_is_dropped(self):
        parts = []
        for page in range(1, 12):
            parts.append('## Page %d' % page)
            parts.append('INDIAN POLITY BY M LAXMIKANTH')
            parts.append('body text on this page.')
        parts.append('## Page 12')
        parts.append('A GENUINE CHAPTER TITLE')
        headings = hr.extract_headings('\n'.join(parts))
        titles = [h['title'] for h in headings]
        assert 'INDIAN POLITY BY M LAXMIKANTH' not in titles
        assert 'A GENUINE CHAPTER TITLE' in titles

    def test_title_on_a_few_pages_is_kept(self):
        parts = []
        for page in range(1, 4):
            parts.append('## Page %d' % page)
            parts.append('A SHORT RUN HEADING')
        headings = hr.extract_headings('\n'.join(parts))
        assert any(h['title'] == 'A SHORT RUN HEADING' for h in headings)


class TestTraceability:
    def test_every_heading_reports_its_source_line(self):
        text = '## Page 1\n\nA REAL HEADING\n\nbody\n'
        headings = hr.extract_headings(text)
        assert headings
        line = headings[0]['line']
        assert text.splitlines()[line - 1].strip() == 'A REAL HEADING'

    def test_no_heading_is_invented(self):
        """Every returned title must appear in the source text."""
        text = (
            '## Page 1\n'
            'PART I\n'
            'CONSTITUTIONAL FRAMEWORK\n'
            '## Page 2\n'
            'CHAPTER\n'
            '1\n'
            'Historical\n'
            'Background\n'
            '## Page 3\n'
            '1.2 Salient Features\n'
        )
        source = text.upper()
        for heading in hr.extract_headings(text):
            for word in heading['title'].upper().split():
                assert word in source, 'invented word: %r' % (word,)

    def test_summarise_counts_by_source(self):
        text = '## Page 1\nPART I\n## Page 2\nA REAL HEADING\n'
        counts = hr.summarise(hr.extract_headings(text))
        assert counts.get('part') == 1
        assert counts.get('caps') == 1


class TestRealCorpus:
    """Guard against regressions on the actual books, when they are present."""

    def _book_md(self, book_id):
        runs = PROJECT / 'runtime' / 'step0' / 'runs' / book_id
        if not runs.is_dir():
            return None
        for sub in runs.iterdir():
            candidate = sub / 'book.md'
            if candidate.is_file():
                return candidate
        return None

    def test_laxmikanth_yields_real_chapters(self):
        path = self._book_md('b0f854cccbcfcca76ced0a5f')
        if path is None:
            pytest.skip('corpus not present on this machine')
        text = path.read_text(encoding='utf-8', errors='replace')
        headings = hr.extract_headings(text)
        assert len(headings) > 100, 'a 1646 page book must yield real structure'
        titles = ' '.join(h['title'] for h in headings).upper()
        assert 'CHAPTER' in titles
        assert 'PART' in titles
        # Every heading must carry a real sheet number, not a guess.
        assert all(h['sheet'] is not None for h in headings)

    def test_scanned_book_yields_nothing_rather_than_invention(self):
        path = self._book_md('058e211a44e013c064e64ede')
        if path is None:
            pytest.skip('corpus not present on this machine')
        text = path.read_text(encoding='utf-8', errors='replace')
        headings = hr.extract_headings(text)
        assert headings == [], 'a scanned book has no text, so it must yield no headings'


if __name__ == '__main__':
    sys.exit(pytest.main([__file__, '-v']))
