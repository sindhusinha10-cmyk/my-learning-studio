import os, re
corpus = 'polity/corpus'
p = os.path.join(corpus, '01-laxmikanth.txt')
t = open(p, encoding='utf-8', errors='replace').read()
print('total chars', len(t))
# find charter act section
for kw in ['1793', '1813', '1833', '1853']:
    i = t.lower().find(kw.lower())
    print(kw, 'first at', i)
# print surrounding context for 1793
i = t.lower().find('1793')
if i != -1:
    print(t[max(0,i-200):i+2500])
PY