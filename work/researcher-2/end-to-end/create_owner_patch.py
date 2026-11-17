"""Produce a reviewable patch from the tested archive; never apply to owned paths.
Requires the disposable .cache/r2-runtime archive used during this execution.
"""
from pathlib import Path
import subprocess, difflib
ROOT=Path('work/researcher-2/end-to-end')
PIN='5c81319f8b5c05d36b35656a113706e41740b5c4'
files={
 'webapp/src/app/researcher-2/page.tsx':ROOT/'binding/index-page.tsx',
 'webapp/src/app/researcher-2/[subject]/page.tsx':ROOT/'binding/topic-page.tsx',
 'webapp/src/app/researcher-2/r2.css':ROOT/'binding/r2.css',
 'webapp/src/lib/researcher2Lessons.json':ROOT/'binding/lessons.json',
 'webapp/src/components/SubjectDetail.tsx':Path('.cache/r2-runtime/webapp/src/components/SubjectDetail.tsx'),
}
patch=''
for target,source in files.items():
 result=subprocess.run(['git','show',f'{PIN}:{target}'],capture_output=True,text=True)
 old=result.stdout if result.returncode==0 else ''
 patch+=''.join(difflib.unified_diff(old.splitlines(keepends=True),source.read_text().splitlines(keepends=True),fromfile='a/'+target if old else '/dev/null',tofile='b/'+target))
(ROOT/'binding/OWNER-APPLY.patch').write_text(patch)
print('Wrote five-file additive owner patch; no canonical app paths changed.')
