"""Phase 1 Control Plane, Migration, MCP/CLI, Hooks, LLM Runtime & PDF Normalizer Tests."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
STEP0_DIR = REPO_ROOT / 'paper new nov' / 'step0'
MCP_DIR = REPO_ROOT / 'tools' / 'mcp'
TOOLS_DIR = REPO_ROOT / 'tools'
HOOKS_DIR = REPO_ROOT / '.studio' / 'hooks'
# The hooks package may also live under studio/hooks (the checked-in lane);
# include both so the MCP import resolves whichever copy is present.
ALT_HOOKS_DIR = REPO_ROOT / 'studio' / 'hooks'

for d in (STEP0_DIR, MCP_DIR, TOOLS_DIR, HOOKS_DIR, ALT_HOOKS_DIR):
    if str(d) not in sys.path:
        sys.path.insert(0, str(d))

from db_store import FactoryDBStore  # noqa: E402
from learning_studio_mcp import LearningStudioMCP  # noqa: E402
from llm_runtime import (  # noqa: E402
    ProviderCooldownScheduler,
    build_provenance_stamp,
    heal_json_output,
    heal_truncated_html,
    pack_context_budget,
)
from migrate_legacy_to_db import run_migration  # noqa: E402
from pdf_normalizer import build_book_profile, normalize_extracted_pages  # noqa: E402
from pre_tool_use import inspect_write  # noqa: E402


class TestPhase1ControlPlane(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'work' / 'subjects' / 'economy').mkdir(parents=True, exist_ok=True)
        (self.root / '.studio').mkdir(parents=True, exist_ok=True)
        (self.root / '.studio' / 'NORTH-STAR.md').write_text('# North Star\n', encoding='utf-8')
        self.db_path = self.root / 'runtime' / 'factory.db'
        self.store = FactoryDBStore(repo_root=self.root, sqlite_path=self.db_path)
        self.store.upsert_subject('economy', label='Indian Economy', domain_profile='exam_psc')

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_active_locks_race_and_release(self) -> None:
        r1 = self.store.claim_lock('book:economy:step3:ch04', owner_agent='kilo', ttl_seconds=600)
        self.assertTrue(r1['acquired'])
        r2 = self.store.claim_lock('book:economy:step3:ch04', owner_agent='aniket', ttl_seconds=600)
        self.assertFalse(r2['acquired'])
        self.assertTrue(r2['conflict'])
        self.assertEqual(r2['owner_agent'], 'kilo')
        rel = self.store.release_lock('book:economy:step3:ch04', owner_agent='kilo')
        self.assertTrue(rel['released'])
        r3 = self.store.claim_lock('book:economy:step3:ch04', owner_agent='aniket', ttl_seconds=600)
        self.assertTrue(r3['acquired'])

    def test_suggestions_lifecycle_and_series_repos(self) -> None:
        sug = self.store.record_suggestion('economy', 'step2', 'orphan_cluster', {'cluster': 'DPI', 'count': 14})
        self.assertEqual(sug['status'], 'OPEN')
        listed = self.store.list_suggestions(subject_slug='economy', status='OPEN')
        self.assertEqual(len(listed), 1)
        applied = self.store.resolve_suggestion(sug['id'], 'apply')
        self.assertEqual(applied['status'], 'APPLIED')

        updated = self.store.update_subject_series_and_repos(
            'economy',
            series_id='ancient-india-programming-comics',
            code_repo_links=[{'name': 'SGK-Tech', 'path': 'shared_inputs/code_repos/SGK-Tech', 'read_only': True}],
        )
        self.assertEqual(updated['series_id'], 'ancient-india-programming-comics')
        self.assertEqual(len(updated['code_repo_links']), 1)

    def test_human_locked_protection_and_media_disclosure(self) -> None:
        self.store.save_chapter_checkpoint('economy', 'step3', 'ch01', status='DONE', human_locked=True, approval_state='APPROVED')
        with self.assertRaises(PermissionError):
            self.store.save_chapter_checkpoint('economy', 'step3', 'ch01', status='DONE', human_locked=False)
        with self.assertRaises(ValueError):
            self.store.upsert_media_asset('a1', 'economy', 'AI_GENERATED_IMAGINATION', disclosure_text='')
        ok = self.store.upsert_media_asset(
            'a1', 'economy', 'AI_GENERATED_IMAGINATION',
            disclosure_text='AI-Generated Illustration (Fictional visual reconstruction; not a real photograph).',
        )
        self.assertEqual(ok['source_type'], 'AI_GENERATED_IMAGINATION')

    def test_pre_tool_use_guardrails(self) -> None:
        self.assertFalse(inspect_write('work/subjects/economy/ch01.html', 'Bad \u2014 dash')['allowed'])
        self.assertFalse(inspect_write('work/subjects/economy/ch01.html', '<div class="phase-trigger">x</div>')['allowed'])
        self.assertFalse(inspect_write('runtime/step3/chapters/ch01.html', '<p>ok</p>')['allowed'])
        self.assertFalse(inspect_write('work/subjects/economy/toc.json', '{"is_accepted_toc": true}')['allowed'])
        self.assertFalse(inspect_write('config.py', 'URL = "postgresql://user:pass@host/db"')['allowed'])
        self.assertTrue(inspect_write('work/subjects/economy/step3/ch01.html', '<p>Clean ASCII - prose</p>')['allowed'])

    def test_mcp_and_studio_cli_parity(self) -> None:
        mcp = LearningStudioMCP(repo_root=self.root, sqlite_path=self.db_path)
        brief = mcp.get_mission_brief(mode='book', subject='economy')
        self.assertEqual(brief['mode'], 'book')
        cli_res = subprocess.run(
            [
                sys.executable, str(TOOLS_DIR / 'studio_cli.py'),
                '--repo-root', str(self.root), '--sqlite-path', str(self.db_path),
                'record-suggestion', '--subject', 'economy', '--step', 'step3',
                '--category', 'visual_anchor', '--payload-json', '{"beat": 3}',
            ],
            capture_output=True, text=True, check=True,
        )
        out = json.loads(cli_res.stdout)
        self.assertEqual(out['status'], 'OPEN')
        self.assertEqual(out['category'], 'visual_anchor')

    def test_migrate_legacy_to_db_dry_run_and_apply(self) -> None:
        idx = self.root / 'work' / 'subjects' / 'economy' / 'book_md_index.json'
        idx.write_text(json.dumps({
            'books': [{'book_id': 'eco_01', 'title': 'Economy Core', 'source_type': 'pdf', 'pages_count': 210}]
        }), encoding='utf-8')
        dry = run_migration(repo_root=self.root, sqlite_path=self.db_path, dry_run=True)
        self.assertEqual(dry['books_found'], 1)
        applied = run_migration(repo_root=self.root, sqlite_path=self.db_path, dry_run=False)
        self.assertTrue(applied['parity_ok'])
        self.assertEqual(applied['books_migrated'], 1)

    def test_llm_runtime_and_pdf_normalizer(self) -> None:
        packed = pack_context_budget([
            {'name': 'claims', 'priority': 1, 'text': 'A' * 300, 'required': True},
            {'name': 'extra', 'priority': 5, 'text': 'B' * 500, 'required': False},
        ], max_chars=400)
        self.assertIn('extra', packed['dropped'])
        parsed, jmeta = heal_json_output('```json\n{"a": 1,}\n```')
        self.assertEqual(parsed['a'], 1)
        self.assertTrue(jmeta['healed'])
        html, hmeta = heal_truncated_html('<section><p>Hello')
        self.assertTrue(hmeta['truncated_detected'])
        self.assertTrue(html.endswith('</p></section>'))
        stamp = build_provenance_stamp('p2', 'r3', 'model-x', 'hash1')
        self.assertEqual(stamp['prompt_version'], 'p2')

        sched = ProviderCooldownScheduler({'strong': 2, 'fast': 5})
        sched.record_429('strong', base_cooldown_sec=60, now=1000.0)
        self.assertEqual(sched.pick_available(['strong', 'fast'], now=1010.0), 'fast')

        norm = normalize_extracted_pages([
            'Header Line\nconsti-\ntution\nFooter',
            'Header Line\npage two\nFooter',
            'Header Line\npage three\nFooter',
        ])
        self.assertIn('constitution', norm['text'])
        self.assertNotIn('Header Line', norm['text'])
        prof = build_book_profile('tech_go', domain_profile='technical', series_id='s1')
        self.assertTrue(prof['gates']['code_snippet_runner'])
        self.assertFalse(prof['gates']['pyq_transfer_test'])


if __name__ == '__main__':
    unittest.main()
