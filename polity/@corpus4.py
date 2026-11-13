import os
corpus = 'polity/corpus'
p = os.path.join(corpus, '01-laxmikanth.txt')
t = open(p, encoding='utf-8', errors='replace').read()
out = open('polity/@corpus4_out.txt', 'w', encoding='utf-8')
i = t.lower().find('charter act of 1793')
j = t.lower().find('THE CROWN RULE')
out.write('=== CHARTER ACTS SECTION (1793-1858) ===\n')
out.write(t[i:j])
out.close()
print('done')
