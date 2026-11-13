import re
import subprocess
import os

c = open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8').read()
scripts = re.findall(r'<script>(.*?)</script>', c, re.DOTALL)
print(f'Found {len(scripts)} script block(s)')

for i, s in enumerate(scripts):
    fname = f'scripts/temp_script_{i}.js'
    open(fname, 'w', encoding='utf-8').write(s)
    res = subprocess.run(['node', '--check', fname], capture_output=True, text=True)
    if res.returncode == 0:
        print(f'Script {i}: JS syntax is 100% VALID!')
    else:
        print(f'Script {i} ERROR:\n', res.stderr)
    if os.path.exists(fname):
        os.remove(fname)

