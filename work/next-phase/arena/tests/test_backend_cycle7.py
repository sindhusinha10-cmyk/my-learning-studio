"""Frozen TD-04/TD-05 regression and adversarial tests; no provider calls."""
import asyncio
import json
import os
import unittest
from unittest.mock import patch

import pytest

try:
    from subjects.polity import app as module
except ImportError:
    # The legacy subjects/polity/app.py (port 8095) is archived. The canonical
    # server is paper new nov/step0/server.py with the studio_v2 UI, and this
    # frozen regression file targets the removed module.
    module = None

pytestmark = pytest.mark.skipif(
    module is None,
    reason="legacy subjects/polity/app.py is archived; canonical code is paper new nov/step0/server.py",
)


def payload(response):
    return json.loads(response.body)


class StageOneTests(unittest.TestCase):
    def stage(self, station):
        return payload(asyncio.run(module.api_audit_stage1(station)))

    def test_known_and_missing(self):
        known = self.stage('STATION-p1-s1')
        self.assertEqual(known['score'], 100)
        self.assertTrue(known['zero_dash_invariant'].startswith('PASSED'))
        missing = self.stage('NOT-A-REAL-STATION')
        self.assertEqual(missing['score'], 0)
        self.assertTrue(missing['breakdown']['atomic_facts_count'].startswith('MISSING'))
        self.assertEqual(missing['zero_dash_invariant'], 'NOT_APPLICABLE (no station text)')
        self.assertNotEqual(missing['status'], 'PASSED')

    def test_nested_dash_and_no_facts(self):
        fixture = {'title': 'Synthetic', 'why': 'trigger', 'how': 'mechanism',
                   'outcome': 'outcome', 'trap': 'trap', 'mp_link': 'link',
                   'facts': [], 'sketch': 'sketch', 'nested': {'text': 'bad\u2014text and \u2013'}}
        with patch.dict(module.taxonomy_data, {'ARENA-TEST': fixture}):
            result = self.stage('ARENA-TEST')
        self.assertTrue(result['breakdown']['atomic_facts_count'].startswith('MISSING'))
        self.assertIn('FAILED', result['zero_dash_invariant'])
        self.assertIn('1 em', result['zero_dash_invariant'])
        self.assertIn('1 en', result['zero_dash_invariant'])
        self.assertNotEqual(result['status'], 'PASSED')


class CatalogNamespaceTests(unittest.TestCase):
    def test_legacy_overview_and_canonical_do_not_clobber_stations(self):
        from subjects.polity.hierarchical_catalog import CHAPTERS_CATALOG, STATION_MAP, SUBTOPICS_CATALOG
        topics = {t['topic_id']: t for t in CHAPTERS_CATALOG['01A']['topics']}
        for i in range(1, 5):
            self.assertEqual(topics[f'01.{i}']['namespace'], 'legacy_whole_syllabus_overview')
        self.assertEqual(len(topics['01A.canonical']['subtopics']), 5)
        self.assertTrue(all(target in SUBTOPICS_CATALOG for target in STATION_MAP.values()))


class ModelTests(unittest.TestCase):
    def setUp(self):
        module._cached_free_models = []
        module._last_free_models_fetch = 0
        if hasattr(module, '_free_models_metadata'):
            module._free_models_metadata = {}

    def test_default_is_offline_and_honest(self):
        with patch.dict(os.environ, {'POLITY_ENABLE_MODEL_DISCOVERY': '0'}), \
             patch('urllib.request.urlopen', side_effect=AssertionError('network called')):
            result = payload(asyncio.run(module.api_free_models()))
        self.assertEqual(result['source'], 'static_fallback')
        self.assertTrue(result['fetched_at'])
        self.assertNotIn('real time', result['note'].lower())
        self.assertIn('disabled', result['note'].lower())

    def test_failed_refresh_and_cache_preserve_provenance(self):
        with patch.dict(os.environ, {'POLITY_ENABLE_MODEL_DISCOVERY': '1'}), \
             patch('urllib.request.urlopen', side_effect=OSError('offline')) as request:
            first = payload(asyncio.run(module.api_free_models()))
            second = payload(asyncio.run(module.api_free_models()))
        self.assertEqual(request.call_count, 1)
        self.assertEqual(first['source'], 'static_fallback')
        self.assertEqual(second['source'], 'static_fallback')
        self.assertEqual(first['fetched_at'], second['fetched_at'])
        self.assertNotIn('real time', first['note'].lower())
        self.assertIn('failed', first['note'].lower())

    def test_success_distinguishes_seed_from_discovery(self):
        class Response:
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def read(self):
                return json.dumps({'data': [{'id': 'test:free', 'pricing': {'prompt': '0', 'completion': '0'}, 'context_length': 10}]}).encode()
        with patch.dict(os.environ, {'POLITY_ENABLE_MODEL_DISCOVERY': '1'}), \
             patch('urllib.request.urlopen', return_value=Response()):
            result = payload(asyncio.run(module.api_free_models()))
        self.assertEqual(result['source'], 'mixed_live_and_static')
        self.assertTrue(result['fetched_at'])
        self.assertIn('test:free', [x['id'] for x in result['models']])
        self.assertIn('seed', result['note'].lower())


if __name__ == '__main__':
    unittest.main()
