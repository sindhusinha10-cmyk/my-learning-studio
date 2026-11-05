import hashlib, fitz, glob, os, sys

files = sorted(glob.glob('economy/resource/*.pdf'))
print('Total PDFs:', len(files))
for f in files:
    h = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    try:
        doc = fitz.open(f)
        pages = len(doc)
        doc.close()
    except Exception as e:
        pages = 'ERR:' + str(e)
    print(h + ' | ' + str(pages) + ' | ' + f)
