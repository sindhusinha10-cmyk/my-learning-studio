import fitz
import os

manifest_path = 'economy/research/RESOURCE-MANIFEST-01.tsv'
toc_path = 'economy/research/BOOK-TOC-COVERAGE-LEDGER-01.tsv'

# Read manifest to get OCR status and file paths
with open(manifest_path, 'r', encoding='utf-8') as f:
    m_lines = f.read().split('\n')
m_headers = m_lines[0].split('\t')
m_hdr = {h: i for i, h in enumerate(m_headers)}

# Build OCR status map from manifest
ocr_map = {}
for line in m_lines[1:]:
    if not line.strip():
        continue
    cols = line.split('\t')
    rid = cols[m_hdr['resource_id']]
    ocr_map[rid] = cols[m_hdr['ocr_status']]

# Read TOC ledger
with open(toc_path, 'r', encoding='utf-8') as f:
    t_lines = f.read().split('\n')
# Remove trailing empty lines
while t_lines and t_lines[-1].strip() == '':
    t_lines.pop()
t_headers = t_lines[0].split('\t')
t_hdr = {h: i for i, h in enumerate(t_headers)}

# Map resource_id to book info from manifest
book_info = {}
for line in m_lines[1:]:
    if not line.strip():
        continue
    cols = line.split('\t')
    rid = cols[m_hdr['resource_id']]
    book_info[rid] = {
        'title': cols[m_hdr['title']],
        'author': cols[m_hdr['author']],
        'publisher': cols[m_hdr['publisher']],
        'path': cols[m_hdr['file_path']],
        'sha256': cols[m_hdr['file_sha256']],
        'page_count': cols[m_hdr['page_count']],
        'ocr_status': cols[m_hdr['ocr_status']],
    }

# Extract TOC from each PDF
def extract_toc(fpath, max_pages=5):
    """Extract table of contents from first few pages of a PDF."""
    try:
        doc = fitz.open(fpath)
        toc_entries = []
        for p in range(min(max_pages, len(doc))):
            page = doc[p]
            text = page.get_text('text')
            lines = text.split('\n')
            for line in lines:
                line = line.strip()
                # Look for chapter-like patterns
                if line and len(line) < 100:
                    # Skip headers/footers
                    if any(skip in line.lower() for skip in ['download', 'handout', 'unacademy', 'aksias.com', 'onlyias', 'visionias', 'drishti', 'mrunal']):
                        continue
                    # Look for chapter patterns
                    if any(kw in line.lower() for kw in ['chapter', 'unit', 'part', 'section', 'contents', 'index']):
                        toc_entries.append(f'p{p+1}:{line[:80]}')
        doc.close()
        return toc_entries
    except Exception as e:
        return [f'ERROR:{e}']

# Update each TOC ledger row
updated_rows = [t_lines[0]]  # header
NUM_COLS = len(t_headers)

for i in range(1, len(t_lines)):
    if not t_lines[i].strip():
        updated_rows.append(t_lines[i])
        continue
    
    cols = t_lines[i].split('\t')
    # Pad to full column count
    while len(cols) < NUM_COLS:
        cols.append('')
    
    rid = cols[t_hdr['resource_id']]
    
    if rid in book_info:
        bi = book_info[rid]
        
        # Update file_path to forward slash canonical
        cols[t_hdr['file_path']] = bi['path'].replace('\\', '/')
        cols[t_hdr['file_sha256']] = bi['sha256']
        cols[t_hdr['book_title']] = bi['title']
        cols[t_hdr['author']] = bi['author']
        # TOC ledger has no publisher column - skip
        cols[t_hdr['book_pages']] = bi['page_count']
        cols[t_hdr['ocr_status']] = bi['ocr_status']
        
        # Extract TOC if text layer exists
        if bi['ocr_status'] == 'TEXT_LAYER' and os.path.exists(bi['path']):
            toc_entries = extract_toc(bi['path'])
            if toc_entries:
                cols[t_hdr['notes']] = f'TOC extracted: {" | ".join(toc_entries[:5])}'
            else:
                cols[t_hdr['notes']] = 'TOC: no chapter patterns found in first 5 pages'
        elif bi['ocr_status'] == 'IMAGE_BASED_NEEDS_OCR':
            cols[t_hdr['notes']] = 'TOC: image-based PDF, requires OCR before chapter mapping'
        else:
            cols[t_hdr['notes']] = f'TOC: {bi["ocr_status"]}, extraction pending'
        
        # Set auditor_status to PENDING (not yet accepted)
        cols[t_hdr['auditor_status']] = 'PENDING'
        
        # Set conflicts_or_gaps based on OCR status
        if bi['ocr_status'] == 'IMAGE_BASED_NEEDS_OCR':
            cols[t_hdr['conflicts_or_gaps']] = 'Image-based PDF, OCR required before TOC extraction'
        else:
            cols[t_hdr['conflicts_or_gaps']] = 'Text layer present, TOC extraction pending'
    
    updated_rows.append('\t'.join(cols))

with open(toc_path, 'w', encoding='utf-8') as f:
    for line in updated_rows:
        f.write(line + '\n')

print(f'TOC ledger updated with {len(updated_rows)-1} data rows.')
print('OCR statuses from manifest have been applied.')
print('TOC extraction performed for text-layer PDFs.')
