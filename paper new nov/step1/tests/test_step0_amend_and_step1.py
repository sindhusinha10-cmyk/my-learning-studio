"""Regression tests for incremental Step 0 amend and Step 1 rebuild."""

import json
import sys
import tempfile
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
STEP1_DIR = TESTS_DIR.parent
NOV_ROOT = STEP1_DIR.parent
REPO_ROOT = NOV_ROOT.parent

for p in (str(REPO_ROOT / 'tools'), str(NOV_ROOT / 'step0'), str(STEP1_DIR), str(NOV_ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

import book_index_loader
import amend_step0_and_step1


def test_amend_subject_books_incremental_and_idempotent():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov = repo / 'paper new nov'
        idx_path = nov / 'runtime' / 'step0' / 'book_md_index.json'
        idx_path.parent.mkdir(parents=True, exist_ok=True)
        idx_path.write_text(json.dumps({
            'schema_version': 'step0.book_md_index.v1',
            'books': [{'book_id': 'offhost_eco_1', 'subject': 'economy', 'title': 'Offhost Eco', 'md_ready': True, 'md_sha256': 'abc'}],
            'non_completed': [],
        }), encoding='utf-8')

        bdir = repo / 'work' / 'subjects' / 'polity' / 'books' / 'pol_test_01'
        bdir.mkdir(parents=True)
        bmd = bdir / 'book.md'
        bmd.write_text(
            "# Constitutional Amendment\n\n<!-- page: 1 -->\n\n## Article 368 Procedure\n\nParliamentary procedure details.\n",
            encoding='utf-8',
        )

        r1 = book_index_loader.amend_subject_books('polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r1['ok'] is True
        assert r1['added'] == ['pol_test_01']
        assert r1['updated'] == []
        assert r1['pages_repaired'] == 1
        assert r1['total_index_books'] == 2
        assert (bdir / 'pages.json').is_file()

        r2 = book_index_loader.amend_subject_books('polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r2['added'] == []
        assert r2['updated'] == []
        assert r2['unchanged'] == ['pol_test_01']

        bmd.write_text(
            "# Constitutional Amendment\n\n<!-- page: 1 -->\n\n## Article 368 Procedure\n\nUpdated text with Basic Structure doctrine.\n",
            encoding='utf-8',
        )
        r3 = book_index_loader.amend_subject_books('polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r3['added'] == []
        assert r3['updated'] == ['pol_test_01']


def test_amend_step0_and_step1_preserves_offhost_and_never_auto_accepts():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov = repo / 'paper new nov'
        idx_path = nov / 'runtime' / 'step0' / 'book_md_index.json'
        idx_path.parent.mkdir(parents=True, exist_ok=True)
        idx_path.write_text(json.dumps({
            'schema_version': 'step0.book_md_index.v1',
            'books': [{'book_id': 'offhost_mh_1', 'subject': 'modern-history', 'title': 'Offhost MH', 'md_ready': True, 'md_sha256': 'def'}],
            'non_completed': [],
        }), encoding='utf-8')

        s1_dir = nov / 'runtime' / 'step1' / 'modern-history'
        s1_dir.mkdir(parents=True)
        (s1_dir / 'toc.json').write_text(json.dumps({
            'schema_version': 'step1.toc.v1',
            'generated_at': '2026-12-01T00:00:00Z',
            'books': [{'book_id': 'offhost_mh_1', 'title': 'Offhost MH', 'pages_total': 10}],
            'toc': [{'id': 'row-off-1', 'book_id': 'offhost_mh_1', 'title': 'Revolt of 1857', 'level': 1, 'sheet_start': 1, 'sheet_end': 5, 'status': 'CONFIRMED'}],
            'sheets': [],
            'gaps': [],
            'refused': [],
        }), encoding='utf-8')

        bdir = repo / 'work' / 'subjects' / 'modern-history' / 'books' / 'mh_test_01'
        bdir.mkdir(parents=True)
        (bdir / 'book.md').write_text(
            "# Bundela Rebellion 1842\n\n<!-- page: 1 -->\n\n## Bundela Uprising in Sagar and Narhut\n\nMadhukar Shah and Jawahar Singh Bundela led the 1842 uprising.\n",
            encoding='utf-8',
        )

        # Copy canonical_topics and syllabus so story_coverage can run
        import shutil
        shutil.copytree(NOV_ROOT / 'step1' / 'syllabus', nov / 'step1' / 'syllabus')
        for fn in ('canonical_topics.modern-history.json',):
            shutil.copy2(NOV_ROOT / 'step1' / fn, nov / 'step1' / fn)

        res = amend_step0_and_step1.amend_step0_and_step1(
            'modern-history', repo_root=repo, nov_root=nov, index_path=idx_path, run_step1=True, validate=False
        )
        assert res['ok'] is True
        assert res['step1']['extracted_books'] == ['mh_test_01']
        assert res['step1']['preserved_books'] == 1
        assert res['step1']['books_in_toc'] == 2
        assert res['step1']['is_accepted_toc'] is False
        assert res['step1']['acceptance_status'] == 'PENDING_M4_REVIEW'


def test_gap_notifications_general_technical_and_psc():
    import gap_notifications

    # 1. Technical subject with missing chapter
    tech_cov = {
        'syllabus': {'title': 'Distributed Systems Engineering'},
        'totals': {'units': 10, 'covered_real': 8, 'partial': 1, 'gap': 1, 'topic_coverage_pct': 80.0},
        'rows': [
            {'topic': 'Consensus Protocols', 'subtopic': 'Raft Leader Election', 'status': 'GAP'},
            {'topic': 'Storage Engines', 'subtopic': 'LSM-Tree Compaction', 'status': 'PARTIAL'},
        ],
    }
    n_tech = gap_notifications.build_gap_notification('distributed-systems', tech_cov)
    assert n_tech['has_gaps'] is True
    assert n_tech['blocking'] is False
    assert n_tech['domain_type'] == 'technical'
    assert 'Raft Leader Election' in n_tech['assisted_research_prompt']
    assert 'amend_step0_and_step1.py --subject distributed-systems' in n_tech['assisted_research_prompt']

    # 2. Non-technical general subject with no gaps
    gen_cov = {
        'syllabus': {'title': 'World Literature'},
        'totals': {'units': 5, 'covered_real': 5, 'partial': 0, 'gap': 0, 'topic_coverage_pct': 100.0},
        'rows': [],
    }
    n_gen = gap_notifications.build_gap_notification('world-literature', gen_cov)
    assert n_gen['has_gaps'] is False
    assert n_gen['blocking'] is False
    assert n_gen['domain_type'] == 'general'
    assert n_gen['assisted_research_prompt'] == ''

    # 3. PSC subject with regional gaps
    psc_cov = {
        'syllabus': {'title': 'MPPSC Economy'},
        'totals': {'units': 10, 'covered_real': 9, 'partial': 0, 'gap': 1, 'topic_coverage_pct': 90.0},
        'rows': [
            {'topic': 'Agriculture in Madhya Pradesh', 'subtopic': 'Cropping Pattern', 'status': 'GAP'},
        ],
    }
    n_psc = gap_notifications.build_gap_notification('economy', psc_cov)
    assert n_psc['has_gaps'] is True
    assert n_psc['blocking'] is False
    assert n_psc['domain_type'] == 'exam_psc'
    assert 'completely fine' in n_psc['user_message']
