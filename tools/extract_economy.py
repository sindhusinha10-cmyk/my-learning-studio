#!/usr/bin/env python3
"""Extract economy textbook pages into markdown dossiers.

    python3 tools/extract_economy.py            # all books
    python3 tools/extract_economy.py <slug>     # one book
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
RESOURCE = os.path.join(ROOT, 'economy', 'resource')
OUTDIR = os.path.join(ROOT, 'economy', 'research')

# slug, filename, title, author
BOOKS = [
    ('01-ramesh-singh', 'Indian Economy for Civil Services, Universities and Other Examinations by Ramesh Singh (z-lib.org).pdf',
     'Indian Economy for Civil Services', 'Ramesh Singh'),
    ('02-sanjiv-verma', 'The Indian Economy by Sanjiv Verma (z-lib.org).pdf',
     'The Indian Economy', 'Sanjiv Verma'),
    ('03-srirangam', 'Indian Economy Principles, Policies and Progress by Srirangam Sri Ram (z-lib.org).pdf',
     'Indian Economy: Principles, Policies and Progress', 'Srirangam Sri Ram'),
    ('04-sankarganesh', 'Sankarganesh - Indian Economy - Key Concepts.pdf',
     'Indian Economy: Key Concepts', 'Sankarganesh Karuppiah'),
    ('05-drishti', '1. Drishti_Indian_Economy.pdf',
     'Drishti IAS Indian Economy', 'Drishti IAS'),
    ('06-mrunal-pcb5', 'FAQ_MASTERFILE_PCB5_Mrunal_Economy.pdf',
     'Mrunal Economy FAQ Masterfile (PCB5)', 'Mrunal'),
    ('07-mrunal-pcb9', 'EF7_HDT_MicroEconomics_PCB9.pdf',
     'MicroEconomics Handout (PCB9)', 'Mrunal'),
    ('08-onlyias', 'OnlyIAS - PRAHAAR - Economy.pdf',
     'OnlyIAS PRAHAAR: Economy', 'OnlyIAS'),
    ('09-vision-ias', 'VISION IAS MAINS 365 ECONOMY 2020.pdf',
     'Vision IAS Mains 365 Economy', 'Vision IAS'),
    ('10-aks-ias', 'Indian Economy Quick Revision (for Competitive Exams) (AKS IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf',
     'AKS IAS Indian Economy Quick Revision', 'AKS IAS'),
    ('11-thorpe', 'General Studies for Civil Services Preliminary Examination Vol II Indian Polity and Economy by Edgar Thorpe, Showick Thorpe (z-lib.org).pdf',
     'Thorpe & Thorpe: Indian Polity and Economy', 'Edgar Thorpe, Showick Thorpe'),
    ('12-ncert-x', 'Economics_NCERT_Class_X__Economics_Understanding_Economic_Development_with_anno.pdf',
     'NCERT Class X: Understanding Economic Development', 'NCERT'),
('13-afreen-updated', 'Economics_Updated_Notes_by_Afreen Mam(@yoursmahboob).pdf',
     'Economics Study Notes (Afreen Mam, updated series)', 'Afreen Mam'),
    ('14-afreen', 'Economics By Afreen Ma\'am.pdf',
     'Economics (Afreen Ma\'am)', 'Afreen Mam'),
]

BAD = re.compile(r'[\u2014\u2013]')  # reported, never substituted, at build time


def clean(text):
    text = re.sub(r'[ \t]+\n', '\n', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def extract_pdf(path):
    pages = []
    errors = []
    try:
        import fitz
        doc = fitz.open(path)
        for i, page in enumerate(doc, 1):
            try:
                pages.append((i, page.get_text('text') or ''))
            except Exception as e:  # noqa: BLE001
                errors.append(f'page {i}: {e}')
        meta = doc.metadata or {}
        doc.close()
    except Exception as e:  # noqa: BLE001
        return [], [f'open: {e}'], {}
    return pages, errors, meta


def main(argv):
    want = argv[1:] if len(argv) > 1 else [b[0] for b in BOOKS]
    os.makedirs(OUTDIR, exist_ok=True)
    for slug, fname, title, author in BOOKS:
        if slug not in want:
            continue
        path = os.path.join(RESOURCE, fname)
        if not os.path.exists(path):
            print(f'  MISSING {slug}: {fname}')
            continue
        pages, errors, meta = extract_pdf(path)
        body = []
        body.append(f'# {title}')
        body.append(f'**Author**: {author}')
        body.append(f'**File**: `{fname}`')
        body.append(f'**Pages**: {len(pages)}')
        if meta.get('title'):
            body.append(f"**PDF title**: {meta.get('title')}")
        body.append('')
        body.append('## Extracted text')
        body.append('')
        for n, txt in pages:
            txt = clean(txt)
            if not txt:
                continue
            body.append(f'<!-- PAGE {n} -->')
            body.append('')
            body.append(txt)
            body.append('')
        out = '\n'.join(body)
        dest = os.path.join(OUTDIR, slug + '.md')
        with open(dest, 'w', encoding='utf-8') as fh:
            fh.write(out)
        flag = '  ERRORS ' + '; '.join(errors[:4]) if errors else ''
        print(f'  wrote {dest}  ({len(pages)} pages, {len(out):,} bytes){flag}')


if __name__ == '__main__':
    main(sys.argv)