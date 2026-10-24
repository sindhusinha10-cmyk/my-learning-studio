import pypdf
import os
import glob

pdf_files = glob.glob('polity/resource/**/*.pdf', recursive=True)
pdf_files += [f for f in glob.glob('polity/resource/*.pdf')]
pdf_files = sorted(list(set(pdf_files)))

keywords = [
    'Constituent Assembly', 'Cabinet Mission', 'Drafting Committee',
    'Ambedkar', 'Sachchidananda Sinha', 'Rajendra Prasad',
    'B.N. Rau', 'BN Rau', 'Objectives Resolution', 'Mountbatten Plan',
    'Prem Behari', 'Article 394', 'Article 395', 'Munshi-Ayyangar',
    'Beohar Rammanohar Sinha', 'Frank Anthony', 'Hari Singh Gour'
]

print(f"Total PDFs found: {len(pdf_files)}")

results = []
for p in pdf_files:
    name = os.path.basename(p)
    try:
        reader = pypdf.PdfReader(p)
        if reader.is_encrypted:
            results.append((name, len(reader.pages), 'ENCRYPTED', []))
            continue
        
        matches = 0
        matched_kws = set()
        for idx in range(len(reader.pages)):
            txt = reader.pages[idx].extract_text() or ''
            for kw in keywords:
                if kw.lower() in txt.lower():
                    matches += 1
                    matched_kws.add(kw)
        results.append((name, len(reader.pages), matches, list(matched_kws)))
    except Exception as e:
        results.append((name, 0, f'ERROR: {e}', []))

with open('polity/work/02/pdf_full_audit.md', 'w', encoding='utf-8') as out:
    out.write('# Complete PDF Audit Report for Chapter 02\n\n')
    out.write('| PDF Name | Total Pages | Chapter 2 Matches | Status | Keywords Detected |\n')
    out.write('|---|---|---|---|---|\n')
    for name, pages, matches, kws in results:
        status = 'ENCRYPTED' if matches == 'ENCRYPTED' else ('ACTIVE' if isinstance(matches, int) and matches > 0 else 'UNMATCHED')
        out.write(f"| {name} | {pages} | {matches} | {status} | {', '.join(kws[:5])} |\n")

print("Audit complete! Results written to polity/work/02/pdf_full_audit.md")
