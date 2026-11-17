"""Intake a committed package into a role-owned namespace without branch switching.
Default is dry-run. --materialize writes immutable inputs plus a separate run copy.
No acknowledgment, agent execution, audit or acceptance is inferred from intake.
"""
import argparse,hashlib,io,json,os,shlex,shutil,subprocess,tarfile
from pathlib import Path,PurePosixPath
PREFIX='work/researcher-2/knowledge-base/'
ROLES=['implementor-1','auditor-1','auditor-2','auditor-3']
def archive_files(blob):
    files={}
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        for m in tar.getmembers():
            if m.isdir():continue
            if not m.isfile() or not m.name.startswith(PREFIX):raise ValueError('Unsafe or unexpected archive entry')
            rel=PurePosixPath(m.name[len(PREFIX):])
            if rel.is_absolute() or '..' in rel.parts or not rel.parts:raise ValueError('Unsafe archive path')
            files[str(rel)]=tar.extractfile(m).read()
    if not files:raise ValueError('Empty package')
    return files

def intake(ref,role,materialize=False,test_root=None):
    if role not in ROLES:raise ValueError('Unknown role')
    sha=subprocess.check_output(['git','rev-parse','--verify',ref+'^{commit}'],text=True).strip()
    files=archive_files(subprocess.check_output(['git','archive',sha,'--',PREFIX.rstrip('/')]))
    base=Path('work/knowledge-base')/role
    if test_root:
        base=Path(test_root)
        if not base.resolve().is_relative_to(Path('.cache').resolve()):raise ValueError('Test root must be inside .cache')
    snapshot=base/'inputs'/('r2-'+sha[:12]);run=base/'runs'/('baseline-'+sha[:12]);cache=Path('.cache/knowledge-base')/role/sha[:12]
    hashes={name:hashlib.sha256(data).hexdigest() for name,data in files.items()}
    result={'role':role,'input_commit':sha,'files':len(files),'snapshot':str(snapshot),'run_root':str(run),'cache_root':str(cache),'state':'DRY_RUN_NO_FILES_WRITTEN','acknowledgment':'NOT INFERRED','source_producer':'Researcher2; copied records are not the receiving agents original research'}
    if not materialize:return result
    # Preflight every snapshot path before any write. Never overwrite changed input.
    for name,data in files.items():
        p=snapshot/name
        if p.exists() and (not p.is_file() or p.read_bytes()!=data):raise ValueError('Snapshot conflict: '+str(p))
        if p.is_symlink() or any(parent.is_symlink() for parent in p.parents):raise ValueError('Symlink destination rejected')
    for name,data in files.items():
        p=snapshot/name;p.parent.mkdir(parents=True,exist_ok=True)
        if not p.exists():p.write_bytes(data)
    if run.is_symlink():raise ValueError('Symlink run destination rejected')
    created=not run.exists()
    if created:shutil.copytree(snapshot,run)
    cache.mkdir(parents=True,exist_ok=True)
    result.update(state='INPUTS_MATERIALIZED_NO_AGENT_ACK',run_created=created)
    base.mkdir(parents=True,exist_ok=True)
    (base/'INTAKE-MANIFEST.json').write_text(json.dumps({**result,'input_hashes':hashes},indent=2)+'\n')
    env='export R2_KB_ROOT='+shlex.quote(str(run))+'\nexport R2_KB_CACHE='+shlex.quote(str(cache))+'\n'
    (base/'RUN-ENV.sh').write_text(env)
    return result

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--role',required=True,choices=ROLES);ap.add_argument('--ref',default='origin/arena/0bc8aeb1-mp');ap.add_argument('--materialize',action='store_true');ap.add_argument('--test-root');a=ap.parse_args()
    try:r=intake(a.ref,a.role,a.materialize,a.test_root)
    except (ValueError,subprocess.CalledProcessError) as e:print(json.dumps({'state':'INTAKE_FAILED','error':str(e)}));return 1
    print(json.dumps(r,indent=2));return 0
if __name__=='__main__':raise SystemExit(main())
