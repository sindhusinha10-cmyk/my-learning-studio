import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
STEP0 = ROOT / 'step0'
sys.path.insert(0, str(STEP0))
spec = importlib.util.spec_from_file_location('step0_server', STEP0 / 'server.py')
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)


def test_prompt_template_has_five_questions_and_figure_coverage():
    text = (ROOT / 'prompts' / 'step0-validation-prompt.md').read_text(encoding='utf-8')
    for marker in ('edition_source_binding', 'page_accounting', 'text_fidelity',
                   'artifact_integrity', 'state_recovery', 'figure_coverage'):
        assert marker in text
    assert 'Return one JSON object only' in text
    assert chr(8211) not in text and chr(8212) not in text


def test_parse_review_accepts_six_scores_and_notes():
    payload = {
        'scores': {name: 80 for name in server.AI_REVIEW_PARAMS},
        'summary': 'bounded evidence only',
        'question_notes': {name: 'note for ' + name for name in server.AI_REVIEW_PARAMS},
        'mistakes': [{'page': 4, 'issue': 'short page', 'suggested_fix': 'inspect', 'evidence': 'page 4'}]
    }
    scores, summary, mistakes, notes = server.parse_review('```json\n' + json.dumps(payload) + '\n```')
    assert scores == payload['scores']
    assert summary == 'bounded evidence only'
    assert mistakes[0]['page'] == 4
    assert notes['text_fidelity'] == 'note for text_fidelity'


def test_parse_review_rejects_missing_score():
    payload = {'scores': {'text_fidelity': 80}, 'summary': 'bad'}
    assert server.parse_review(json.dumps(payload)) == (None, '', [], {})


def test_prompt_template_is_used_by_review():
    assert server.AI_REVIEW_PROMPT.name == 'step0-validation-prompt.md'
    assert server.AI_REVIEW_PROMPT.is_file()
