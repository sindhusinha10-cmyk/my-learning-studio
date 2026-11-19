#!/usr/bin/env python3
"""Regression test: verify generator quarantine is active and fail-closed."""
import os
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parent.parent
QDIR = ROOT / 'work' / 'quarantine-legacy-scripts'

class QuarantineTests(unittest.TestCase):
    def test_legacy_scripts_removed_from_active_dirs(self):
        tools_scripts = [p.name for p in (ROOT / 'tools').glob('*.py')]
        src_scripts = [p.name for p in (ROOT / 'history' / 'book' / 'src').glob('*.py')]
        self.assertNotIn('build_modern_history_h16.py', tools_scripts)
        self.assertNotIn('build_modern_history_h17.py', tools_scripts)
        self.assertNotIn('generate_manuscript.py', src_scripts)

    def test_quarantined_scripts_raise_error_and_cannot_run(self):
        scripts = list(QDIR.glob('*.py'))
        self.assertTrue(len(scripts) >= 3, "Expected at least 3 quarantined scripts")
        for s in scripts:
            result = subprocess.run(['python', str(s)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0, f"Quarantined script {s.name} executed without error!")
            self.assertIn("QUARANTINED", result.stderr)

    def test_no_active_caller_imports_quarantined_scripts(self):
        active_dirs = [ROOT / 'tools', ROOT / 'history']
        for ad in active_dirs:
            for p in ad.glob('**/*.py'):
                if 'quarantine' in str(p):
                    continue
                text = p.read_text(encoding='utf-8')
                self.assertNotIn('build_modern_history_h16', text)
                self.assertNotIn('build_modern_history_h17', text)
                self.assertNotIn('generate_manuscript', text)

if __name__ == '__main__':
    unittest.main()
