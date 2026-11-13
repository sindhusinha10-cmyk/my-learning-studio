import os
corpus = 'polity/corpus'
p = os.path.join(corpus, '01-laxmikanth.txt')
t = open(p, encoding='utf-8', errors='replace').read()
out = open('polity/@corpus3_out.txt', 'w', encoding='utf-8')
out.write('total chars: ' + str(len(t)) + '\n')
for kw in ['1793', '1813', '1833', '1853']:
    i = t.lower().find(kw.lower())
    out.write('first ' + kw + ' at ' + str(i) + '\n')
    out.write('--- context ---\n')
    out.write(t[max(0,i-100):i+2200] + '\n')
out.close()
print('done')
import os
corpus = 'polity/corpus'
p = os.path.join(corpus, '01-laxmikanth.txt')
t = open(p, encoding='utf-8', errors='replace').read()
print('total chars', len(t))
i = t.lower().find('1793')
print('--- 1793 context ---')
print(t[max(0,i-100):i+2200])
