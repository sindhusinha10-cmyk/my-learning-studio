"""Run isolated checks on pinned repository functions. Never modify POC/app/book files.

No server or provider calls. The endpoint dependency stubs test returned logic only.
"""
import ast
import asyncio
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
POC = 'b69456e5c3ab0e722416813fdb0be55f37a33a0d'
APP = '45b9cfa98a92e5ea42790c8e084391fe6ce874a1'


def read(sha, path):
    return subprocess.check_output(['git', 'show', f'{sha}:{path}'], text=True)


def run():
    tree = ast.parse(read(POC, 'poc/learning-studio/test_poc.py'))
    validator = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'validate')
    env = {}
    exec(compile(ast.Module(body=[validator], type_ignores=[]), 'pinned-poc-validator', 'exec'), env)
    data = json.loads(read(POC, 'poc/learning-studio/data.json'))
    junk = {k: '?' for k in ['id', 'chapter', 'topic', 'leaf', 'prompt', 'takeaway', 'bridge']}
    junk.update(headings=['?'], questions=[['?', '?']], evidence=[['?', '?', '?', 'PENDING']], beats=['?'], nodes=['?'] * 4)
    extra = dict(data[0])
    extra['nodes'] = extra['nodes'] + ['An additional necessary decision']
    results = {
        'method': 'Isolated execution of pinned validator function, not a run of POC tests or writes to POC.',
        'poc_commit': POC,
        'junk_packet_accepted': env['validate'](junk),
        'otherwise_original_packet_with_fifth_node_accepted': env['validate'](extra),
        'case_shapes': [dict({k: len(c[k]) for k in ['questions', 'headings', 'beats', 'nodes', 'evidence']}, id=c['id']) for c in data],
    }
    functions = []
    for node in ast.parse(read(APP, 'subjects/polity/app.py')).body:
        if isinstance(node, ast.AsyncFunctionDef) and node.name in ['api_audit_stage1', 'api_audit_stage2']:
            node.decorator_list = []
            functions.append(node)
    context = {
        'Query': lambda default: default,
        'taxonomy_data': {},
        'CURRENT_AFFAIRS_REGISTRY': [{'station': 'Historical', 'label': 'ISOLATED TEST FIXTURE, NOT CURRENT EVIDENCE'}],
        'JSONResponse': lambda content: content,
    }
    exec(compile(ast.Module(body=functions, type_ignores=[]), 'pinned-app-audit-functions', 'exec'), context)
    results.update(
        app_commit=APP,
        api_method='Extracted functions with local dependency stubs; no server, providers or network calls. This tests returned logic, not endpoint deployment.',
        unknown_station_stage1=asyncio.run(context['api_audit_stage1']('MISSING')),
        unknown_station_stage2=asyncio.run(context['api_audit_stage2']('MISSING')),
    )
    assert results['junk_packet_accepted'] is True, 'Pinned failure changed: inspect rather than silently update expectations.'
    assert results['otherwise_original_packet_with_fifth_node_accepted'] is False
    assert results['unknown_station_stage1']['status'] == 'NEEDS_REVISION'
    assert results['unknown_station_stage2']['score'] == 98
    assert results['unknown_station_stage2']['status'] == 'PASSED'
    return results


if __name__ == '__main__':
    result = run()
    target = HERE / 'evidence' / 'adversarial-results.json'
    target.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'observations_reproduced': True, 'output': str(target), 'scope': result['api_method']}, indent=2))
