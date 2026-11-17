"""One-shot published-ref observation. Never starts agents or infers acceptance."""
from pathlib import Path
import json,subprocess
ROOT=Path('work/researcher-2/knowledge-base')
ROLES=['implementor-1','auditor-1','auditor-2','auditor-3']
REQUIRED=['role','status','input_commit','scope','artifacts','checks','findings','next_actions']
STATES={'WORKING','READY_FOR_REVIEW','CHANGES_REQUESTED','BLOCKED_DEPENDENCY','COMPLETED_WITH_LIMITS'}
def validate_return(d,role):
    errors=[f'missing {k}' for k in REQUIRED if k not in d]
    if d.get('role')!=role:errors.append('role mismatch')
    if d.get('status') not in STATES:errors.append('invalid status')
    sha=d.get('input_commit','')
    if len(sha)!=40 or any(c not in '0123456789abcdef' for c in sha):errors.append('input_commit must be full lowercase SHA')
    for k in ['artifacts','checks','findings','next_actions']:
        if not isinstance(d.get(k),list):errors.append(k+' must be a list')
    if d.get('status')=='COMPLETED_WITH_LIMITS' and not d.get('artifacts'):errors.append('completion without artifacts')
    return errors

def main():
    refs=subprocess.check_output(['git','for-each-ref','--format=%(refname) %(objectname)','refs/remotes/origin'],text=True).splitlines();observations=[]
    for line in refs:
        ref,sha=line.split();paths=subprocess.check_output(['git','ls-tree','-r','--name-only',sha,'work/knowledge-base'],text=True).splitlines()
        for role in ROLES:
            selected=[p for p in paths if p.startswith('work/knowledge-base/'+role+'/')]
            o={'ref':ref,'ref_commit':sha,'role':role,'files':len(selected),'observation':'NO_PUBLISHED_FILES' if not selected else 'FILES_PRESENT_NOT_REVIEWED','agent_acknowledgment':'NOT INFERRED','acceptance':'NOT INFERRED'}
            target='work/knowledge-base/'+role+'/RETURN.json'
            if target in selected:
                try:
                    record=json.loads(subprocess.check_output(['git','show',sha+':'+target],text=True));o.update(return_record=record,record_errors=validate_return(record,role))
                except (json.JSONDecodeError,subprocess.CalledProcessError) as e:o.update(record_errors=[str(e)])
            observations.append(o)
    out=ROOT/'evidence/AGENT-RETURN-OBSERVATION.json';out.write_text(json.dumps({'method':'Local published origin refs after explicit fetch; excludes unpushed checkouts and private sessions','observed_refs':len(refs),'observations':observations,'execution':'No agent process was started or live-dispatched by this observer'},indent=2)+'\n')
    print('Observed',len(refs),'published refs;',sum(x['files']>0 for x in observations),'role/ref pairs contain files. No execution or acceptance inferred.')
if __name__=='__main__':main()
