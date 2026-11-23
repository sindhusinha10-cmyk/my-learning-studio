"""Checkpoint-plan integrity only, not book/provider/backup acceptance."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]
PKG=ROOT/'work/design/book-production-049'
C=json.loads((PKG/'CHECKPOINTS.json').read_text())

class BookPlanTests(unittest.TestCase):
    def test_owner_sequence_is_linked_and_unexecuted(self):
        self.assertTrue(C['owner_sequence_preserved'])
        for i,cp in enumerate(C['checkpoints']):
            self.assertEqual(cp['id'],f'C{i}')
            self.assertEqual(cp['dependencies'],[f'C{i-1}'] if i else [])
            self.assertEqual(cp['state'],'PROPOSED_NOT_EXECUTED')
            self.assertTrue(cp['checkpoint_is_not_new_phase'])
            self.assertGreaterEqual(len(cp['required_outputs']),2)
        self.assertEqual(len(C['checkpoints']),11)

    def test_two_backups_not_one_overwritten_snapshot(self):
        self.assertEqual(C['backup_pairs'],[
            {'working':'Our Data','backup':'Our Data Backup','checkpoint':'C2'},
            {'working':'Complete Data','backup':'Complete Data Backup','checkpoint':'C5'}])
        text=(PKG/'BOOK-PRODUCTION-PLAN-R2-049.md').read_text()
        self.assertIn('Never restore over the working data',text)
        self.assertIn('Keep the first backup intact',text)

    def test_no_invented_model_availability(self):
        m=json.loads((PKG/'MODEL-CAPABILITY-MATRIX.json').read_text())
        self.assertEqual(m['two_distinct_Chief_replies'],'NOT_OBSERVED')
        for route in m['routes']:
            self.assertEqual(route['availability'],'UNKNOWN')
            self.assertEqual(route['free_or_authorised_credit'],'UNKNOWN')
            self.assertIsNone(route['model_id'])
            self.assertFalse(route['automatic_dispatch_allowed'])
        self.assertEqual({r['to'] for r in m['requests']},{'chief','coordinator'})

    def test_scene_packs_and_svg_rule(self):
        p=C['image_policy']
        self.assertTrue(p['explanatory_rasters_inside_svg'])
        self.assertEqual(p['standalone_scene_jobs_per_prompt_pack_max'],20)
        self.assertIn('NOT_A_FIXED_QUOTA',p['total_scene_count'])
        text=(PKG/'BOOK-PRODUCTION-PLAN-R2-049.md').read_text()
        for term in ('each scene is generated','Every explanatory raster image','sequence needs an equivalent whole-story arc'):
            self.assertIn(term.lower(),text.lower())

    def test_templates_are_not_receipts_and_docs_dash_clean(self):
        t=json.loads((PKG/'RECORD-TEMPLATES.json').read_text())
        for template in t['templates'].values():
            self.assertEqual(set(template['required_fields']),set(template['values']))
            self.assertTrue(all(v is None for v in template['values'].values()))
        for p in PKG.glob('*.md'):
            self.assertNotIn('\u2013',p.read_text())
            self.assertNotIn('\u2014',p.read_text())

    def test_package_manifest(self):
        m=json.loads((PKG/'PACKAGE-MANIFEST.json').read_text())
        for path,sha in m['files'].items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),sha)

if __name__=='__main__':
    unittest.main()
