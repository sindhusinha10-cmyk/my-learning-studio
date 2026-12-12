"""Tests for the Step 2.5 Pilot Calibration Gate.

No network and no real LLM call: the judge is always injected or patched.
The store is a MagicMock; its public lock API (claim_lock, release_lock,
list_active_locks) is stubbed, never a real database.

Zero U+2013 and zero U+2014 in this file.
"""

import json
import re
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from step2 import pilot_calibration as pc

DASHES = (chr(8211), chr(8212))


def write_chapter(root: Path, chapter_id: str, title: str, mode: str = '', **extra) -> Path:
    chapter = {'chapter_id': chapter_id, 'title': title, 'mode': mode, **extra}
    path = root / (chapter_id + '.json')
    path.write_text(json.dumps(chapter), encoding='utf-8')
    return path


def fake_judge(root, subjects):
    return {subject: {'overall': 'PASS', 'score': 0.9, 'root_seen': str(root)}
            for subject in subjects}


def mock_store(acquired=True, locks=None, conflict_owner=''):
    store = MagicMock()
    store.claim_lock.return_value = {'acquired': acquired, 'owner_agent': conflict_owner}
    store.release_lock.return_value = {'released': True}
    store.list_active_locks.return_value = locks or []
    return store


def sample_fingerprint(**overrides):
    fingerprint = {
        'schema': pc.STYLE_FINGERPRINT_SCHEMA,
        'subject_slug': 'polity',
        'style_pack_id': 'history_connect_alif_laila',
        'storytelling_mode': 'documentary',
        'depth_level': 'standard',
        'glossary_register': True,
        'visual_cadence': '250-400 words per visual anchor',
        'pilot_chapters': [
            {'chapter_id': 'ch-story', 'mode': 'narrative', 'title': 'Story', 'sha256': 'a' * 64},
            {'chapter_id': 'ch-analysis', 'mode': 'conceptual', 'title': 'Analysis', 'sha256': 'b' * 64},
        ],
        'narrative_scores': {'ch-story': {'overall': 'PASS'}},
        'conceptual_scores': {'ch-analysis': {'overall': 'PASS'}},
        'prompt_version': '1.0',
        'rubric_version': '1.0',
        'acceptance_status': 'PENDING_M4_REVIEW',
        'step3_status': 'HELD_STEP3',
        'created_at': '2026-12-11T00:00:00Z',
    }
    fingerprint.update(overrides)
    return fingerprint


class TestSelectPilotChapters:
    def test_selects_one_narrative_one_conceptual(self, tmp_path):
        write_chapter(tmp_path, 'a-story', 'The Story of India', mode='narrative')
        write_chapter(tmp_path, 'b-analysis', 'Conceptual Analysis', mode='conceptual')
        write_chapter(tmp_path, 'c-tale', 'Another Tale', mode='narrative')

        narrative, conceptual = pc.select_pilot_chapters(tmp_path)

        assert [path.stem for path in narrative] == ['a-story']
        assert [path.stem for path in conceptual] == ['b-analysis']

    def test_classifies_by_title_when_mode_missing(self, tmp_path):
        write_chapter(tmp_path, 'a-journey', 'A Journey Through Time')
        write_chapter(tmp_path, 'b-principles', 'Principles of Polity')
        write_chapter(tmp_path, 'c-theory', 'Theory of Everything')

        narrative, conceptual = pc.select_pilot_chapters(tmp_path)

        assert [path.stem for path in narrative] == ['a-journey']
        assert [path.stem for path in conceptual] == ['b-principles']

    def test_plain_heading_defaults_to_conceptual(self, tmp_path):
        write_chapter(tmp_path, 'a-plain', 'Fundamental Rights')
        assert pc.is_narrative_chapter({'title': 'Fundamental Rights'}) is False

    def test_explicit_mode_wins_over_title(self, tmp_path):
        assert pc.is_narrative_chapter({'mode': 'narrative', 'title': 'Concept Analysis'}) is True
        assert pc.is_narrative_chapter({'mode': 'conceptual', 'title': 'The Great Story'}) is False

    def test_deterministic_across_calls(self, tmp_path):
        write_chapter(tmp_path, 'a-story', 'Story One', mode='narrative')
        write_chapter(tmp_path, 'b-story', 'Story Two', mode='narrative')
        write_chapter(tmp_path, 'c-analysis', 'Analysis', mode='conceptual')
        first = pc.select_pilot_chapters(tmp_path)
        second = pc.select_pilot_chapters(tmp_path)
        assert first == second

    def test_raises_on_insufficient_narrative(self, tmp_path):
        write_chapter(tmp_path, 'a-analysis', 'Analysis', mode='conceptual')
        try:
            pc.select_pilot_chapters(tmp_path)
        except ValueError as error:
            assert 'Insufficient narrative chapters' in str(error)
        else:
            raise AssertionError('expected ValueError')

    def test_raises_on_insufficient_conceptual(self, tmp_path):
        write_chapter(tmp_path, 'a-story', 'Story', mode='narrative')
        try:
            pc.select_pilot_chapters(tmp_path)
        except ValueError as error:
            assert 'Insufficient conceptual chapters' in str(error)
        else:
            raise AssertionError('expected ValueError')

    def test_raises_on_missing_directory(self, tmp_path):
        try:
            pc.select_pilot_chapters(tmp_path / 'missing')
        except ValueError as error:
            assert 'does not exist' in str(error)
        else:
            raise AssertionError('expected ValueError')


class TestScorePilotChapters:
    def test_scores_with_injected_judge_only(self, tmp_path):
        narrative = [write_chapter(tmp_path, 'ch-story', 'Story', mode='narrative')]
        conceptual = [write_chapter(tmp_path, 'ch-analysis', 'Analysis', mode='conceptual')]
        calls = []

        def judge(root, subjects):
            calls.append((root, list(subjects)))
            return fake_judge(root, subjects)

        result = pc.score_pilot_chapters(narrative, conceptual, judge_fn=judge, root=tmp_path)

        assert calls == [(str(tmp_path), ['ch-story', 'ch-analysis'])]
        assert result['schema_version'] == pc.SCHEMA_VERSION
        assert result['narrative_chapters'] == ['ch-story']
        assert result['conceptual_chapters'] == ['ch-analysis']
        assert result['scores']['ch-story']['overall'] == 'PASS'
        assert result['scores']['ch-analysis']['overall'] == 'PASS'
        assert 'never approve' in result['note']
        assert re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$', result['scored_at'])

    def test_missing_score_is_empty_not_invented(self, tmp_path):
        narrative = [tmp_path / 'ch-story.json']
        conceptual = [tmp_path / 'ch-analysis.json']
        result = pc.score_pilot_chapters(
            narrative, conceptual, judge_fn=lambda root, subjects: {'ch-story': {'overall': 'PASS'}})
        assert result['scores']['ch-story'] == {'overall': 'PASS'}
        assert result['scores']['ch-analysis'] == {}

    def test_default_judge_is_the_step1_ai_judge_when_patched(self, tmp_path):
        narrative = [tmp_path / 'ch-story.json']
        conceptual = [tmp_path / 'ch-analysis.json']
        with patch.object(pc, 'default_run_ai_judge', return_value={'ch-story': {}, 'ch-analysis': {}}) as judge:
            pc.score_pilot_chapters(narrative, conceptual, root=tmp_path)
        judge.assert_called_once()


class TestBuildStyleFingerprint:
    def _inputs(self, tmp_path):
        narrative = [write_chapter(tmp_path, 'ch-story', 'The Great Story', mode='narrative')]
        conceptual = [write_chapter(tmp_path, 'ch-analysis', 'Deep Analysis', mode='conceptual')]
        scores = {
            'schema_version': pc.SCHEMA_VERSION,
            'scored_at': '2026-12-11T00:00:00Z',
            'narrative_chapters': ['ch-story'],
            'conceptual_chapters': ['ch-analysis'],
            'scores': {'ch-story': {'overall': 'PASS'}, 'ch-analysis': {'overall': 'PASS'}},
        }
        return narrative, conceptual, scores

    def test_builds_all_documented_fields(self, tmp_path):
        narrative, conceptual, scores = self._inputs(tmp_path)
        fingerprint = pc.build_style_fingerprint(
            'polity', 'history_connect_alif_laila', scores, narrative, conceptual)

        assert fingerprint['schema'] == pc.STYLE_FINGERPRINT_SCHEMA
        assert fingerprint['subject_slug'] == 'polity'
        assert fingerprint['style_pack_id'] == 'history_connect_alif_laila'
        assert fingerprint['storytelling_mode'] == 'documentary'
        assert fingerprint['depth_level'] == 'standard'
        assert fingerprint['glossary_register'] is True
        assert fingerprint['visual_cadence']
        assert fingerprint['prompt_version'] == '1.0'
        assert fingerprint['rubric_version'] == '1.0'
        assert fingerprint['acceptance_status'] == 'PENDING_M4_REVIEW'
        assert fingerprint['step3_status'] == 'HELD_STEP3'
        assert re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$', fingerprint['created_at'])
        modes = [chapter['mode'] for chapter in fingerprint['pilot_chapters']]
        assert modes == ['narrative', 'conceptual']
        assert fingerprint['pilot_chapters'][0]['sha256'] == pc.sha256_file(narrative[0])
        assert fingerprint['pilot_chapters'][1]['sha256'] == pc.sha256_file(conceptual[0])
        assert fingerprint['narrative_scores']['ch-story']['overall'] == 'PASS'
        assert fingerprint['conceptual_scores']['ch-analysis']['overall'] == 'PASS'

    def test_veritasium_pack_sets_deep_depth(self, tmp_path):
        narrative, conceptual, scores = self._inputs(tmp_path)
        fingerprint = pc.build_style_fingerprint(
            'science', 'veritasium_misconception_first', scores, narrative, conceptual)
        assert fingerprint['depth_level'] == 'deep'
        assert fingerprint['storytelling_mode'] == 'mixed'

    def test_canonical_output_is_deterministic_and_dash_free(self, tmp_path):
        narrative, conceptual, scores = self._inputs(tmp_path)
        fingerprint = pc.build_style_fingerprint('polity', 'pack', scores, narrative, conceptual)
        text = pc.canonical_json(fingerprint)
        assert text == pc.canonical_json(fingerprint)
        assert not any(dash in text for dash in DASHES)


class TestLockStyleFingerprint:
    def test_claims_lock_writes_once_and_releases(self, tmp_path):
        store = mock_store()
        fingerprint = sample_fingerprint()

        path = pc.lock_style_fingerprint(store, 'polity', fingerprint, runtime_root=tmp_path)

        expected = tmp_path / 'step2' / 'polity' / 'style_fingerprint.json'
        assert Path(path) == expected
        assert expected.is_file()
        store.claim_lock.assert_called_once()
        kwargs = store.claim_lock.call_args.kwargs
        assert kwargs['resource_id'] == 'style_fingerprint:polity'
        assert kwargs['owner_agent'] == 'owner'
        store.release_lock.assert_called_once_with('style_fingerprint:polity', 'owner')
        written = json.loads(expected.read_text(encoding='utf-8'))
        assert written['lock']['sha256'] == pc.fingerprint_sha256(fingerprint)
        assert written['acceptance_status'] == 'PENDING_M4_REVIEW'

    def test_second_lock_raises_with_existing_path_and_sha(self, tmp_path):
        store = mock_store()
        fingerprint = sample_fingerprint()
        path = pc.lock_style_fingerprint(store, 'polity', fingerprint, runtime_root=tmp_path)
        existing_sha = pc.sha256_file(path)

        try:
            pc.lock_style_fingerprint(store, 'polity', sample_fingerprint(), runtime_root=tmp_path)
        except pc.StyleFingerprintLocked as error:
            assert error.existing_path == path
            assert error.existing_sha256 == existing_sha
        else:
            raise AssertionError('a locked fingerprint must stay immutable')

    def test_owner_override_replaces_the_locked_file(self, tmp_path):
        store = mock_store()
        first = pc.lock_style_fingerprint(store, 'polity', sample_fingerprint(), runtime_root=tmp_path)
        changed = sample_fingerprint(style_pack_id='bookstawa_micro_frame')

        pc.lock_style_fingerprint(store, 'polity', changed, runtime_root=tmp_path, override=True)

        written = json.loads(Path(first).read_text(encoding='utf-8'))
        assert written['style_pack_id'] == 'bookstawa_micro_frame'
        assert written['lock']['sha256'] == pc.fingerprint_sha256(changed)

    def test_lock_conflict_raises_with_conflict_owner(self, tmp_path):
        store = mock_store(acquired=False, conflict_owner='other_owner')
        fingerprint = sample_fingerprint()

        try:
            pc.lock_style_fingerprint(store, 'polity', fingerprint, runtime_root=tmp_path)
        except pc.StyleFingerprintLocked as error:
            assert error.owner == 'other_owner'
            assert error.existing_sha256 == pc.fingerprint_sha256(fingerprint)
        else:
            raise AssertionError('expected StyleFingerprintLocked on lock conflict')
        store.release_lock.assert_not_called()

    def test_no_dash_in_written_fingerprint(self, tmp_path):
        store = mock_store()
        path = pc.lock_style_fingerprint(store, 'polity', sample_fingerprint(), runtime_root=tmp_path)
        text = Path(path).read_text(encoding='utf-8')
        assert not any(dash in text for dash in DASHES)


class TestVerifyAgainstLock:
    def _lock(self, tmp_path, fingerprint):
        store = mock_store()
        return pc.lock_style_fingerprint(store, 'polity', fingerprint, runtime_root=tmp_path)

    def test_no_drift_when_content_matches(self, tmp_path):
        fingerprint = sample_fingerprint()
        self._lock(tmp_path, fingerprint)
        store = mock_store(locks=[{'resource_id': 'style_fingerprint:polity', 'owner_agent': 'owner'}])

        result = pc.verify_against_lock(store, 'polity', fingerprint, runtime_root=tmp_path)

        assert result['drift'] is False
        assert result['locked_sha256'] == pc.fingerprint_sha256(fingerprint)
        assert result['current_sha256'] == result['locked_sha256']
        assert result['locked_by'] == ['owner']
        assert result['details'] == {}

    def test_detects_drift_and_names_changed_fields(self, tmp_path):
        self._lock(tmp_path, sample_fingerprint())
        changed = sample_fingerprint(style_pack_id='veritasium_misconception_first')

        result = pc.verify_against_lock(mock_store(), 'polity', changed, runtime_root=tmp_path)

        assert result['drift'] is True
        assert result['locked_sha256'] != result['current_sha256']
        assert 'style_pack_id' in result['details']['changed_fields']

    def test_no_locked_file_is_drift(self, tmp_path):
        result = pc.verify_against_lock(mock_store(), 'polity', sample_fingerprint(), runtime_root=tmp_path)
        assert result['drift'] is True
        assert result['locked_sha256'] == ''
        assert result['details'] == {'error': 'NO_LOCKED_FINGERPRINT'}

    def test_lock_record_does_not_count_as_drift(self, tmp_path):
        fingerprint = sample_fingerprint()
        path = self._lock(tmp_path, fingerprint)
        loaded = json.loads(Path(path).read_text(encoding='utf-8'))

        result = pc.verify_against_lock(mock_store(), 'polity', loaded, runtime_root=tmp_path)

        assert result['drift'] is False


class TestHelpers:
    def test_canonical_json_sorted_no_whitespace(self):
        assert pc.canonical_json({'z': 1, 'a': 2, 'm': [3, 4]}) == '{"a":2,"m":[3,4],"z":1}'

    def test_sha256_text_matches_hashlib(self):
        import hashlib
        assert pc.sha256_text('hello') == hashlib.sha256(b'hello').hexdigest()
        assert pc.sha256_text('hello') == pc.sha256_text('hello')

    def test_write_atomic_creates_file(self, tmp_path):
        target = pc.write_atomic(tmp_path / 'nested' / 'out.json', '{"ok":true}')
        assert target.read_text(encoding='utf-8') == '{"ok":true}'

    def test_fingerprint_sha256_ignores_lock_record(self):
        fingerprint = sample_fingerprint()
        with_lock = dict(fingerprint, lock={'sha256': 'x'})
        assert pc.fingerprint_sha256(fingerprint) == pc.fingerprint_sha256(with_lock)

    def test_utc_now_format(self):
        assert re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$', pc.utc_now())


class TestMainCli:
    def test_dry_run_returns_zero_and_needs_no_store(self, tmp_path):
        write_chapter(tmp_path, 'ch-story', 'Story', mode='narrative')
        write_chapter(tmp_path, 'ch-analysis', 'Analysis', mode='conceptual')
        with patch.object(pc, 'default_run_ai_judge', return_value={}):
            with patch.object(pc, 'FactoryDBStore') as store_cls:
                code = pc.main(['--subject', 'polity', '--chapters-dir', str(tmp_path), '--dry-run'])
        assert code == 0
        store_cls.assert_not_called()

    def test_documents_dir_alias_is_accepted(self, tmp_path):
        write_chapter(tmp_path, 'ch-story', 'Story', mode='narrative')
        write_chapter(tmp_path, 'ch-analysis', 'Analysis', mode='conceptual')
        with patch.object(pc, 'default_run_ai_judge', return_value={}):
            code = pc.main(['--subject', 'polity', '--documents-dir', str(tmp_path), '--dry-run'])
        assert code == 0

    def test_missing_chapters_dir_returns_one(self, tmp_path):
        code = pc.main(['--subject', 'polity', '--chapters-dir', str(tmp_path / 'missing'), '--dry-run'])
        assert code == 1

    def test_lock_then_success_writes_under_runtime_root(self, tmp_path):
        write_chapter(tmp_path, 'ch-story', 'Story', mode='narrative')
        write_chapter(tmp_path, 'ch-analysis', 'Analysis', mode='conceptual')
        with patch.object(pc, 'default_run_ai_judge', return_value={}):
            with patch.object(pc, 'FactoryDBStore', return_value=mock_store()):
                code = pc.main(['--subject', 'polity', '--chapters-dir', str(tmp_path),
                                '--runtime-root', str(tmp_path / 'runtime')])
        assert code == 0
        assert (tmp_path / 'runtime' / 'step2' / 'polity' / 'style_fingerprint.json').is_file()

    def test_already_locked_returns_two(self, tmp_path):
        write_chapter(tmp_path, 'ch-story', 'Story', mode='narrative')
        write_chapter(tmp_path, 'ch-analysis', 'Analysis', mode='conceptual')
        runtime = tmp_path / 'runtime'
        target = runtime / 'step2' / 'polity' / 'style_fingerprint.json'
        target.parent.mkdir(parents=True)
        target.write_text('{"locked":true}', encoding='utf-8')
        with patch.object(pc, 'default_run_ai_judge', return_value={}):
            with patch.object(pc, 'FactoryDBStore', return_value=mock_store()):
                code = pc.main(['--subject', 'polity', '--chapters-dir', str(tmp_path),
                                '--runtime-root', str(runtime)])
        assert code == 2


class TestNoDashes:
    def test_module_source_has_no_dashes(self):
        text = Path(pc.__file__).read_text(encoding='utf-8')
        assert not any(dash in text for dash in DASHES)

    def test_test_source_has_no_dashes(self):
        text = Path(__file__).read_text(encoding='utf-8')
        assert not any(dash in text for dash in DASHES)
