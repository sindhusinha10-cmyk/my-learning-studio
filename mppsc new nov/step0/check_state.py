import json
from pathlib import Path

root = Path('C:/Users/AkshatSinha/Documents/avd/mppsc avd')
work_dir = root / 'work' / 'subjects'

subjects = ['modern-history', 'polity', 'economy', 'ancient-history', 'medieval-history', 'language', 'exam', 'other']

for subj in subjects:
    ps_path = work_dir / subj / 'pipeline-state.json'
    if ps_path.exists():
        ps = json.loads(ps_path.read_text(encoding='utf-8'))
        steps = ps.get('steps', {})
        s0 = steps.get('step0', {})
        s1 = steps.get('step1', {})
        print(f'{subj}: step0={s0.get("verdict","N/A")}({s0.get("acceptance","?")}) | step1={s1.get("verdict","N/A")}({s1.get("acceptance","?")})')
    else:
        print(f'{subj}: no pipeline-state.json')
