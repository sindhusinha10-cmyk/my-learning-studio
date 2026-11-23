import os

subjects = ['polity', 'history', 'economy', 'geography', 'language']
for s in subjects:
    path = 'f:/Code by Akshat/mppsc/subjects/' + s + '/poc/' + s + '.md'
    with open(path, 'r', encoding='utf-8') as f:
        c = f.read()
    # Replace em-dash and en-dash with double hyphen
    c = c.replace('\u2014', '--').replace('\u2013', '--')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(c)
    print('Fixed:', s)
print('Done all files')