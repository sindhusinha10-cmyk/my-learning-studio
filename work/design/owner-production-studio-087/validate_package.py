"""Validate document integrity/traceability, not architectural or content acceptance."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent

def main():
    requirements = json.loads((ROOT / 'requirements.json').read_text())
    design = (ROOT / 'DESIGN-REQUIREMENTS-AND-APPROACHES.md').read_text()
    ids = [r['id'] for r in requirements]
    assert len(ids) == 113 and len(set(ids)) == 113
    assert len(design.splitlines()) >= 2000
    assert re.findall(r'^### (R\d{3}):', design, re.M) == ids
    assert len(re.findall(r'^### T\d{3}:', design, re.M)) == len(ids)
    for r in requirements:
        assert all(isinstance(v, str) and v.strip() for v in r.values())
        assert r['behavior'] in design and r['evidence'] in design
        assert r['failure'] in design and r['test'] in design
    assert len({r['behavior'] for r in requirements}) == len(ids)
    assert len({r['test'] for r in requirements}) == len(ids)
    for filename in ['KILO-START-PROMPT.md', 'MODERN-HISTORY-STEP1-PROMPT.md', 'CHIEF-MAIL.md']:
        s = (ROOT / filename).read_text()
        assert 'Step 1' in s and 'Owner' in s
    review = json.loads((ROOT / 'MAIL-REVIEW.json').read_text())
    assert review['message_count'] == len(review['messages']) == 126
    assert len({r['id'] for r in review['messages']}) == 126
    hashes = {}
    for p in sorted(ROOT.iterdir()):
        if not p.is_file() or p.name in ('MANIFEST.json', 'TRANSPORT.json'):
            continue
        data = p.read_bytes()
        text = data.decode('utf-8')
        assert '\u2013' not in text and '\u2014' not in text, p.name
        hashes[p.name] = dict(bytes=len(data), lines=len(text.splitlines()), sha256=hashlib.sha256(data).hexdigest())
    result = dict(status='DOCUMENT_CHECKS_PASS_NOT_INDEPENDENT_ACCEPTANCE', requirements=len(ids), scenarios=len(ids), design_lines=len(design.splitlines()), files=hashes, limitations=['No actual AI worker invoked.', 'No source PDF fidelity or independent architecture review performed.', 'Mailbox inventory is coordination triage, not acceptance of referenced artifacts.'])
    (ROOT / 'MANIFEST.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'files'}, indent=2))

if __name__ == '__main__':
    main()
