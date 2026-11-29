import json,glob,os
tot=0
for p in sorted(glob.glob('data/modern-history/our-data/*.json')):
    d=json.load(open(p,encoding='utf-8'))
    n=None
    if isinstance(d,dict):
        for k in ('claims','topics','items','data'):
            if isinstance(d.get(k),list): n=len(d[k]); break
    elif isinstance(d,list): n=len(d)
    print(os.path.basename(p), n)
    if n: tot+=n
print('TOTAL', tot)
m=json.load(open('data/modern-history/our-data-backup/BACKUP-MANIFEST-V2.json',encoding='utf-8'))
print('manifest top keys', list(m)[:10])
