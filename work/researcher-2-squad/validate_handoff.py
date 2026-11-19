"""Reproducible scoped handoff checks, not app or academic acceptance."""
import ast
import datetime
from fractions import Fraction
import hashlib
import json
import operator
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parent
E = ROOT / 'evidence'
DATA = json.loads((E / 'draft-inventory.json').read_text())


def source(path):
    return subprocess.check_output(['git', 'show', DATA['source_commit'] + ':' + path], text=True)


def mla_value(population, elected_members):
    if population < 0 or elected_members <= 0:
        raise ValueError('Invalid illustrative inputs')
    quotient = Fraction(population, elected_members)
    thousands = quotient // 1000
    return thousands + int(quotient - thousands * 1000 >= 500)


def mp_value(assigned_assembly_votes, elected_mps):
    if assigned_assembly_votes < 0 or elected_mps <= 0:
        raise ValueError('Invalid illustrative inputs')
    quotient = Fraction(assigned_assembly_votes, elected_mps)
    whole = quotient.numerator // quotient.denominator
    return whole + int(quotient - whole > Fraction(1, 2))


def evaluate_arithmetic(expression):
    operations = {ast.Mult: operator.mul, ast.Div: operator.truediv}
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return Fraction(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            return operations[type(node.op)](visit(node.left), visit(node.right))
        raise ValueError('Only literal multiplication/division permitted')
    return visit(ast.parse(expression, mode='eval').body)


class HandoffChecks(unittest.TestCase):
    def test_pinned_draft_hashes(self):
        for row in DATA['files']:
            with self.subTest(path=row['path']):
                self.assertEqual(hashlib.sha256(source(row['path']).encode()).hexdigest(), row['sha256'])

    def test_chapter_routes_cover_actual_inventory_without_duplicate_ids(self):
        expected = {r['chapter_id'] for r in DATA['files'] if r['kind'] == 'chapter'}
        text = (ROOT / '01-CHAPTER-COGNITIVE-ROUTES.md').read_text()
        ids = re.findall(r'^\| ([0-9]+[A-Z]?) \|', text, re.M)
        self.assertEqual(set(ids), expected)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), 34)
        # This proves inventory coverage only, not pedagogical adequacy.

    def test_observed_poc_truncation_signal_reproduced(self):
        drafts = [r for r in DATA['files'] if r['kind'] == 'poc']
        self.assertEqual(len(drafts), 10)
        for row in drafts:
            text = source(row['path'])
            self.assertEqual(len(text.split()), 550)
            self.assertEqual(len(text.splitlines()), 1)
        # Deliberately descriptive of these inputs, never an acceptance quota.
        self.assertIn('credit quality and sectoral', source('subjects/economy/poc/rbi-repo-crr-slr-tools.md')[-200:])

    def test_observed_01a_semantic_collision(self):
        base = 'subjects/polity/01-blueprints/canonical/part-01/ch-01a/'
        master = source(base + '00-chapter-master-blueprint.md')
        dossier2 = source(base + 'subtopics/subtopic-01A.2.md').splitlines()[0]
        dossier4 = source(base + 'subtopics/subtopic-01A.4.md').splitlines()[0]
        self.assertIn('Subtopic Atom 01A.2: The Farrukhsiyar Farman', master)
        self.assertIn('Surat Foothold, Swally, and the Roe Embassy', dossier2)
        self.assertNotIn('Farrukhsiyar', dossier2)
        self.assertIn('Farrukhsiyar', dossier4)
        # Reproduces an unresolved source-version collision; does not invent an alias.

    def test_original_vote_formula_defect_reproduced_from_actual_source(self):
        path = 'subjects/polity/01-blueprints/canonical/part-05/ch-12/00-chapter-master-blueprint.md'
        match = re.search(r'MLA vote value formula \(([^)]+)\)', source(path))
        self.assertIsNotNone(match)
        expression = match.group(1).replace('State Population', '100000000').replace('Total MLAs', '200')
        observed = evaluate_arithmetic(expression)
        self.assertEqual(observed, 500000000)
        self.assertEqual(mla_value(100000000, 200), 500)
        self.assertNotEqual(observed, mla_value(100000000, 200))
        self.assertEqual(observed / mla_value(100000000, 200), 1000000)

    def test_distinct_rounding_boundaries_and_invalid_inputs(self):
        self.assertEqual(mla_value(14990, 10), 1)  # quotient 1499
        self.assertEqual(mla_value(15000, 10), 2)  # quotient 1500
        self.assertEqual(mp_value(5, 2), 2)        # exactly half is disregarded
        self.assertEqual(mp_value(51, 20), 3)     # greater than half rounds up
        for function in [mla_value, mp_value]:
            with self.assertRaises(ValueError):
                function(100, 0)

    def test_branch_paths_and_authored_zero_dash(self):
        branch = subprocess.check_output(['git', 'branch', '--show-current'], text=True).strip()
        self.assertEqual(branch, 'arena/0bc8aeb1-mp')
        tracked = subprocess.check_output(['git','diff','d1ef4aada101d13eac9e4ddb78768741ac98ec90','--name-only'],text=True).splitlines()
        untracked = subprocess.check_output(['git','ls-files','--others','--exclude-standard'],text=True).splitlines()
        self.assertTrue(all(p.startswith('work/researcher-2-squad/') for p in tracked + untracked), tracked + untracked)
        for p in ROOT.rglob('*'):
            if p.suffix in {'.md', '.json', '.py'}:
                text = p.read_text()
                self.assertNotIn(chr(0x2014), text, str(p))
                self.assertNotIn(chr(0x2013), text, str(p))


if __name__ == '__main__':
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(HandoffChecks))
    report = {
        'timestamp_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'command': 'python work/researcher-2-squad/validate_handoff.py',
        'source_commit': DATA['source_commit'],
        'tests_run': result.testsRun,
        'failures': len(result.failures),
        'errors': len(result.errors),
        'result': 'PASS' if result.wasSuccessful() else 'FAIL',
        'scope': '44 pinned hashes, 34 chapter route IDs, observed POC defect signals, actual-source formula counterexample, synthetic rounding boundaries, fixed branch/path preservation and zero-dash hygiene only. NOT content acceptance, repaired app validation, browser, independent review or learner evidence.',
        'known_defects_remain_in_input': True,
        'not_run': ['corrected squad revision checks', 'browser/keyboard/print', 'real election inputs', 'official source authentication/current law', 'learner transfer', 'full app regression']
    }
    (E / 'handoff-checks.json').write_text(json.dumps(report, indent=2) + '\n')
    raise SystemExit(not result.wasSuccessful())
