"""Offline regression reproductions for Chief router 8afe06ad.
Usage: python THIS_FILE /path/to/reviewed/free_model_router.py
No credential loading or HTTP is permitted by this harness.
Assertions document observed defects, not acceptance tests for repaired code.
"""
import importlib.util
import json
import pathlib
import sys
import tempfile
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('reviewed_router', sys.argv[1])
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
results = []
with tempfile.TemporaryDirectory() as tmp:
    root = pathlib.Path(tmp)
    with patch.object(m.FreeModelRouter, '_load_credentials'), patch.object(m.FreeModelRouter, '_http_json', side_effect=AssertionError('NETWORK_FORBIDDEN')):
        r = m.FreeModelRouter(checkpoint_dir=root/'ckpt', log_file=root/'log.jsonl')
        r.checkpoint_dir.mkdir()
        (r.checkpoint_dir/'existing.json').write_text(json.dumps({'provider':'openrouter','content':'old output'}))
        cached = r.call_role('research', 'DIFFERENT INPUT', job_id='existing', data_class='restricted_source', expect_json=True, required_keys=['citations'])
        assert cached['content'] == 'old output' and cached['provider'] == 'openrouter'
        results.append('REPRODUCED: cache bypasses changed input, data-class permission and structured-output validation')
        (root/'outside.json').write_text(json.dumps({'content':'outside checkpoint directory'}))
        assert r.call_role('research', 'x', job_id='../outside')['content'] == 'outside checkpoint directory'
        results.append('REPRODUCED: unchecked job ID reads outside checkpoint directory')
        with patch.object(r, 'call_by_provider', return_value={'provider':'gemini','model':'fixture','content':''}):
            assert r.call_role('research','x')['content'] == ''
        results.append('REPRODUCED: empty content accepted as successful output without JSON mode')
        r.openrouter_keys = ['SYNTHETIC_FIXTURE_ONLY']
        with patch.object(r, '_http_json', return_value=({'choices':[{'message':{'content':'ok'}}]},{})):
            r.call_openrouter('vendor/paid:free-suffix-not-exact', 'x')
        results.append('REPRODUCED: substring free check accepts non-suffix model ID')
print(json.dumps({'reviewed_commit':'8afe06ad','mode':'OFFLINE_NO_CREDENTIALS_NO_NETWORK','observations':results}, indent=2))
