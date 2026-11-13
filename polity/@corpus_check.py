import os, re
corpus = 'polity/corpus'
files = sorted(os.listdir(corpus))
print('corpus files:', files)
for f in files:
    p = os.path.join(corpus, f)
    t = open(p, encoding='utf-8', errors='replace').read()
    hits = []
    for kw in ['Charter Act', 'Charter of 1793', 'Charter of 1813', 'Charter of 1833', 'Charter of 1853', '1853 Act', 'Regulating Act', 'Pitt', 'Diwani', 'Dual Government', 'Fort William', 'Supreme Court', 'Board of Control', 'Macaulay']:
        if kw.lower() in t.lower():
            hits.append(kw)
    if hits:
        print(f, '->', len(t), 'chars; keywords:', hits)
PY