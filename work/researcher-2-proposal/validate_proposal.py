"""Executable proposal experiments, not app implementation or app acceptance tests.

Pure abstract policies exercise concrete counterexamples. Deliberately broken
variants show sensitivity. No app service, provider, browser or real DB is used.
"""
from pathlib import Path
import copy
import datetime
import hashlib
import json
import subprocess
import unittest

ROOT = Path(__file__).resolve().parent
E = ROOT / 'evidence'


def resolve(subject, requested, canonical, aliases):
    key = (subject, requested)
    targets = set(aliases.get(key, []))
    if key in canonical:
        targets.add(requested)
    if len(targets) > 1:
        return 'CONFLICT', None
    if not targets:
        return 'NOT_FOUND', None
    target = next(iter(targets))
    return ('READY', target) if (subject, target) in canonical else ('INVALID', None)


def releasable(criteria, runs, current, author):
    """Scope list is explicit; N/A requires its own approved applicability record."""
    for criterion in criteria:
        run = runs.get(criterion['id'])
        if not run or run['result'] != 'PASS' or not run.get('evidence'):
            return False
        if any(current.get(k) != v for k, v in run['dependencies'].items()):
            return False
        if set(run['dependencies']) != set(criterion['dependencies']):
            return False
        if criterion.get('independent') and run['actor'] == author:
            return False
    return bool(criteria)


def affected(changed, depends_on):
    result = set(changed)
    while True:
        expanded = result | {node for node, deps in depends_on.items() if result.intersection(deps)}
        if expanded == result:
            return result
        result = expanded


class RevisionModel:
    """In-memory transaction specification only; durability is not established."""
    def __init__(self):
        self.revision = 1
        self.events = []
        self.requests = {}

    def save(self, base, key, body, role='editor'):
        if role != 'editor':
            return 'FORBIDDEN'
        fingerprint = hashlib.sha256(body.encode()).hexdigest()
        if key in self.requests:
            old_hash, revision = self.requests[key]
            return revision if old_hash == fingerprint else 'CONFLICT'
        if base != self.revision:
            return 'PRECONDITION_FAILED'
        self.revision += 1
        self.events.append((self.revision, fingerprint))
        self.requests[key] = (fingerprint, self.revision)
        return self.revision


class ProposalChecks(unittest.TestCase):
    def test_01_exact_identity_and_subject_boundary(self):
        canonical = {('polity', 'a136'), ('polity', '01B')}
        aliases = {('polity', 'SL'): ['a136'], ('polity', 'ambiguous'): ['a136', '01B']}
        for requested, expected in [('a136', ('READY','a136')), ('SL', ('READY','a136')), ('unknown', ('NOT_FOUND',None)), ('ambiguous', ('CONFLICT',None))]:
            self.assertEqual(resolve('polity', requested, canonical, aliases), expected)
        self.assertEqual(resolve('history', 'SL', canonical, aliases), ('NOT_FOUND',None))
        self.assertEqual(resolve('polity', 'a-136', canonical, aliases), ('NOT_FOUND',None))
        self.assertEqual(resolve('polity', 'a136', canonical, {('polity','a136'): ['01B']}), ('CONFLICT',None))

    def test_02_required_runs_versions_evidence_independence(self):
        criteria = [{'id':'legal','dependencies':['C2','S1'],'independent':True}]
        current = {'C2':'c2','S1':'s1'}
        good = {'legal':{'result':'PASS','dependencies':current.copy(),'evidence':'inspection-record','actor':'reviewer'}}
        self.assertTrue(releasable(criteria,good,current,'author'))
        for status in ['FAIL','BLOCKED','NOT_RUN','NOT_APPLICABLE','STALE']:
            bad = copy.deepcopy(good); bad['legal']['result'] = status
            self.assertFalse(releasable(criteria,bad,current,'author'))
        self.assertFalse(releasable(criteria,{},current,'author'))
        for field,value in [('evidence',''),('actor','author'),('dependencies',{'C2':'old','S1':'s1'}),('dependencies',{'C2':'c2'})]:
            bad = copy.deepcopy(good); bad['legal'][field] = value
            self.assertFalse(releasable(criteria,bad,current,'author'))
        self.assertFalse(releasable([],{},current,'author'))

    def test_03_transitive_invalidation_with_cross_reference_cycle(self):
        graph = {'C2':['S1'],'H3':['C2'],'V3':['H3'],'review':['V3'],'unrelated':['S2'],'xrefA':['xrefB'],'xrefB':['xrefA']}
        self.assertEqual(affected({'S1'},graph), {'S1','C2','H3','V3','review'})
        self.assertEqual(affected({'xrefA'},graph), {'xrefA','xrefB'})

    def test_04_conflict_retry_and_role_policy(self):
        model = RevisionModel()
        self.assertEqual(model.save(1,'request1','body'),2)
        self.assertEqual(model.save(1,'request2','other'),'PRECONDITION_FAILED')
        self.assertEqual(model.save(1,'request1','body'),2)
        self.assertEqual(len(model.events),1)
        self.assertEqual(model.save(2,'request1','changed'),'CONFLICT')
        self.assertEqual(model.save(2,'request3','body','reader'),'FORBIDDEN')
        self.assertEqual(model.revision,2)

    def test_05_partial_batch_not_blanket_success(self):
        attempts = {'I1':{'state':'PRODUCED','hash':'abc','prompt_revision':'p4'},'I2':{'state':'FAILED','reason':'quota'},'I3':{'state':'NOT_RUN'}}
        produced = [i for i,a in attempts.items() if a['state']=='PRODUCED' and a.get('hash')]
        self.assertEqual(produced,['I1'])
        self.assertFalse(all(a['state']=='PRODUCED' for a in attempts.values()))
        self.assertNotEqual(attempts['I1']['prompt_revision'],'p5')
        self.assertTrue(attempts['I2']['reason'])

    def test_06_source_pins(self):
        for row in json.loads((E/'baseline.json').read_text())['files']:
            with self.subTest(path=row['path']):
                data = subprocess.check_output(['git','show',row['commit']+':'+row['path']])
                self.assertEqual(hashlib.sha256(data).hexdigest(),row['sha256'])

    def test_07_path_preservation_and_branch(self):
        self.assertEqual(subprocess.check_output(['git','branch','--show-current'],text=True).strip(),'arena/0bc8aeb1-mp')
        changed = subprocess.check_output(['git','diff','32ffcf2f0e7a25d9c4e816b6c0c26ff801c72140','--name-only'],text=True).splitlines()
        untracked = subprocess.check_output(['git','ls-files','--others','--exclude-standard'],text=True).splitlines()
        self.assertTrue(all(p.startswith('work/researcher-2-proposal/') for p in changed + untracked),changed + untracked)

    def test_08_requirement_trace_and_punctuation(self):
        req = (ROOT/'01-BASELINE-AND-REQUIREMENTS.md').read_text()
        tests = (ROOT/'04-VALIDATION-AND-DECISIONS.md').read_text()
        for n in range(1,14):
            self.assertIn(f'| R{n:02} |',req)
            self.assertIn(f'| A{n:02} |',tests)
        for p in ROOT.glob('*.md'):
            self.assertNotIn(chr(0x2014),p.read_text(),str(p))
            self.assertNotIn(chr(0x2013),p.read_text(),str(p))


def mutations():
    """Observed checks on broken policies, not claims about actual app execution."""
    canonical = {('polity','a136')}
    cases = []
    correct = resolve('polity','missing',canonical,{})
    broken = ('READY',next(iter(canonical))[1])
    cases.append({'mutation':'unknown ID replaced with first item','expected':list(correct),'mutant_actual':list(broken),'detected':correct!=broken})
    c=[{'id':'legal','dependencies':['C2'],'independent':True}]
    runs={'legal':{'result':'PASS','dependencies':{'C2':'old'},'evidence':'record','actor':'reviewer'}}
    correct=releasable(c,runs,{'C2':'new'},'author')
    broken=all(r['result']=='PASS' for r in runs.values())
    cases.append({'mutation':'ignore dependency versions','expected':correct,'mutant_actual':broken,'detected':correct!=broken})
    correct=affected({'S1'},{'C2':['S1'],'H3':['C2'],'review':['H3']})
    broken={'S1','C2'}
    cases.append({'mutation':'invalidate only direct dependents','expected':sorted(correct),'mutant_actual':sorted(broken),'detected':correct!=broken})
    model=RevisionModel()
    model.save(1,'first','new content')
    correct=model.save(1,'second','stale content')
    # Broken variant replaces the caller's base with current revision.
    broken=model.save(model.revision,'second','stale content')
    cases.append({'mutation':'ignore caller base revision on stale save','expected':correct,'mutant_actual':broken,'detected':correct!=broken})
    return cases


if __name__ == '__main__':
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ProposalChecks))
    mutants=mutations()
    report={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':'python work/researcher-2-proposal/validate_proposal.py','tests_run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'mutations':mutants,'result':'PASS' if result.wasSuccessful() and all(m['detected'] for m in mutants) else 'FAIL','scope':'Abstract proposal policy experiments, selected source hashes, document trace presence and path preservation only. NOT app runtime, persistence, security, content, learner or browser acceptance.'}
    (E/'proposal-checks.json').write_text(json.dumps(report,indent=2)+'\n')
    raise SystemExit(report['result']!='PASS')
