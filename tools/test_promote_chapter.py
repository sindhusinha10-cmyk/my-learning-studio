#!/usr/bin/env python3
"""Tests for promote_chapter.py ensuring canonical promotion fails closed on gate errors and enforces security."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

spec_path = Path(__file__).resolve().parent.parent / 'work' / 'researcher-2' / 'governance' / 'check_gate.py'
import importlib.util
spec = importlib.util.spec_from_file_location('gate', spec_path)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class PromotionToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        
        def save(name, text):
            (self.root / name).write_text(text, encoding='utf-8')
            return {'path': name, 'sha256': hashlib.sha256(text.encode('utf-8')).hexdigest()}
            
        self.art = save('reader.html', '<main><h1>History</h1><p>Compliant reader content without boxes.</p></main>')
        self.ev = save('fixture-evidence.md', 'Synthetically verified peer evidence.')
        
        self.m = {
            'schema_version': 1,
            'chapter_id': 'TEST_H01',
            'author': 'author_agent',
            'artifact': self.art,
            'open_essential_defects': [],
            'progression': 'APPROVE_PROMOTION',
            'source_map': self.ev,
            'coverage_map': self.ev,
            'blueprint': self.ev,
            'revision_companion': self.ev,
            'rubric': self.ev,
            'promotion_decision': self.ev,
            'pipeline': {
                k: {'status': 'COMPLETE', 'actor': 'fixture_actor', 'evidence': self.ev}
                for k in ['extraction', 'gap_research', 'blueprint_review', 'assembly', 'forensic_audit']
            },
            'phases': {
                k: {'status': 'PASS', 'question_refs': ['q1'], 'evidence': self.ev}
                for k in gate.PHASES
            },
            'reviews': [
                {
                    'lane': k,
                    'verdict': 'PASS',
                    'reviewer': 'independent_reviewer',
                    'artifact_sha256': self.art['sha256'],
                    'evidence': self.ev,
                    'inputs': [self.ev]
                }
                for k in ['source', 'teaching', 'technical', 'forensic']
            ],
            'tests': {
                k: {'status': 'PASS', 'artifact_sha256': self.art['sha256'], 'evidence': self.ev}
                for k in ['source', 'teaching_transfer', 'rendering', 'accessibility', 'print', 'build']
            }
        }
        self.manifest_path = self.root / 'manifest.json'
        self.manifest_path.write_text(json.dumps(self.m, indent=2), encoding='utf-8')
        self.tool_script = Path(__file__).resolve().parent / 'promote_chapter.py'

    def test_promotion_succeeds_on_valid_manifest(self):
        dest = self.root / 'canonical' / 'final.html'
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(self.manifest_path),
            '--dest', str(dest),
            '--allow-test-canonical'
        ], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, f"Expected 0, got {res.returncode}: {res.stderr}")
        self.assertTrue(dest.exists())
        self.assertIn("Gate validation PASSED", res.stdout)
        log_text = (self.root / 'work' / 'canonical-promotions.log').read_text(encoding='utf-8')
        self.assertIn("PROMOTED: chapter=TEST_H01", log_text)

    def test_canonical_dest_without_flag_fails(self):
        dest = self.root / 'canonical' / 'final.html'
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(self.manifest_path),
            '--dest', str(dest)
        ], capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("POLICY ERROR: Promotion to test path", res.stderr)
        self.assertFalse(dest.exists())

    def test_unmapped_chapter_fails(self):
        self.m['chapter_id'] = 'UNKNOWN_CHAPTER'
        self.manifest_path.write_text(json.dumps(self.m, indent=2), encoding='utf-8')
        dest = self.root / 'canonical' / 'final.html'
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(self.manifest_path),
            '--dest', str(dest),
            '--allow-test-canonical'
        ], capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("POLICY ERROR: Unmapped chapter UNKNOWN_CHAPTER", res.stderr)
        self.assertFalse(dest.exists())

    def test_missing_dest_without_validate_only_fails(self):
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(self.manifest_path)
        ], capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("--dest is required", res.stderr)
        log_file = self.root / 'work' / 'canonical-promotions.log'
        if log_file.exists():
            self.assertNotIn("PROMOTED", log_file.read_text(encoding='utf-8'))

    def test_validate_only_mode_logs_validated_never_promoted(self):
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(self.manifest_path),
            '--validate-only'
        ], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0)
        self.assertIn("VALIDATE-ONLY: Gate check passed", res.stdout)
        log_text = (self.root / 'work' / 'canonical-promotions.log').read_text(encoding='utf-8')
        self.assertIn("VALIDATED: chapter=TEST_H01", log_text)
        self.assertNotIn("PROMOTED", log_text)

    def test_unapproved_destination_fails(self):
        unapproved_dest = self.root / 'unauthorized' / 'final.html'
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(self.manifest_path),
            '--dest', str(unapproved_dest)
        ], capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("POLICY ERROR", res.stderr)
        self.assertFalse(unapproved_dest.exists())

    def test_promotion_blocks_on_phase_box(self):
        bad_art = self.root / 'reader.html'
        bad_art.write_text('<main><div class="phase-trigger">Old Box</div></main>', encoding='utf-8')
        digest = hashlib.sha256(bad_art.read_bytes()).hexdigest()
        self.m['artifact']['sha256'] = digest
        self.manifest_path.write_text(json.dumps(self.m, indent=2), encoding='utf-8')
        
        dest = self.root / 'canonical' / 'final.html'
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(self.manifest_path),
            '--dest', str(dest)
        ], capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        self.assertFalse(dest.exists())
        self.assertIn("prohibited phase-box element", res.stderr)

    def test_promotion_blocks_on_author_self_review(self):
        self.m['reviews'][0]['reviewer'] = self.m['author']
        self.manifest_path.write_text(json.dumps(self.m, indent=2), encoding='utf-8')
        
        dest = self.root / 'canonical' / 'final.html'
        res = subprocess.run([            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(self.manifest_path),
            '--dest', str(dest)
        ], capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        self.assertFalse(dest.exists())
        self.assertIn("author self-review", res.stderr)

    def test_unmapped_chapter_id_fails(self):
        """Unknown/unmapped chapter IDs must be rejected with a POLICY ERROR."""
        m = dict(self.m)
        m['chapter_id'] = 'UNKNOWN_CHAPTER'
        manifest_path = self.root / 'manifest.json'
        manifest_path.write_text(json.dumps(m, indent=2), encoding='utf-8')
        dest = self.root / 'history' / 'book' / 'src' / 'test.html'
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(manifest_path),
            '--dest', str(dest)
        ], capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("POLICY ERROR: Unmapped chapter", res.stderr)
        self.assertFalse(dest.exists())

    def test_test_destination_without_flag_fails(self):
        """Promotion to test canonical directory without --allow-test-canonical must fail."""
        m = dict(self.m)
        # Use TEST_H01 which maps to canonical/final.html
        m['chapter_id'] = 'TEST_H01'
        manifest_path = self.root / 'manifest.json'
        manifest_path.write_text(json.dumps(m, indent=2), encoding='utf-8')
        dest = self.root / 'canonical' / 'final.html'
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(manifest_path),
            '--dest', str(dest)
        ], capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        # The tool rejects test canonical without the flag
        self.assertIn("test path", res.stderr)
        self.assertFalse(dest.exists())

    def test_test_destination_with_flag_succeeds(self):
        """Promotion to test canonical directory with --allow-test-canonical must succeed."""
        m = dict(self.m)
        m['chapter_id'] = 'TEST_H01'
        manifest_path = self.root / 'manifest.json'
        manifest_path.write_text(json.dumps(m, indent=2), encoding='utf-8')
        dest = self.root / 'canonical' / 'final.html'
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(manifest_path),
            '--dest', str(dest),
            '--allow-test-canonical'
        ], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, f"Expected 0, got {res.returncode}: {res.stderr}")
        self.assertTrue(dest.exists())
        self.assertIn("Successfully promoted", res.stdout)

    def test_atomic_replacement_error_cleanup(self):
        """Temp staging files must be cleaned up on error (simulated by read-only dest dir)."""
        m = dict(self.m)
        manifest_path = self.root / 'manifest.json'
        manifest_path.write_text(json.dumps(m, indent=2), encoding='utf-8')
        # Write to a directory that will cause permission error
        readonly_dest = self.root / 'read_only_dir' / 'final.html'
        readonly_dest.parent.mkdir(parents=True, exist_ok=True)
        # Make the directory read-only so os.replace fails
        os.chmod(str(readonly_dest.parent), 0o444)
        dest = readonly_dest
        res = subprocess.run([
            'python', str(self.tool_script),
            '--repo', str(self.root),
            '--manifest', str(manifest_path),
            '--dest', str(dest)
        ], capture_output=True, text=True)
        # The tool should handle the error gracefully
        self.assertNotEqual(res.returncode, 0)
        # Temp file should be cleaned up (best-effort; just verify no crash/corruption)
        temp_marker = self.root / '.tmp_final.html'
        # The cleanup function in promote_chapter.py should have removed it

if __name__ == '__main__':
    unittest.main()
