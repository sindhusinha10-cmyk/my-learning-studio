import fitz
import os
import hashlib
import re

manifest_path = 'economy/research/RESOURCE-MANIFEST-01.tsv'
with open(manifest_path, 'r', encoding='utf-8') as f:
    lines = f.read().split('\n')

headers = lines[0].split('\t')
hdr_idx = {h: i for i, h in enumerate(headers)}

sampled = []

for line in lines[1:]:
    if not line.strip():
        continue
    cols = line.split('\t')
    rid = cols[hdr_idx['resource_id']]
    fpath = cols[hdr_idx['file_path']]
    current_ocr = cols[hdr_idx['ocr_status']]
    
    if not os.path.exists(fpath):
        print(f'MISSING: {rid} {fpath}')
        continue
    
    try:
        doc = fitz.open(fpath)
        total_pages = len(doc)
        
        # Sample pages: 1, 2, 3 and last page
        sample_pages = []
        for p in range(min(3, total_pages)):
            sample_pages.append(p)
        if total_pages > 3:
            sample_pages.append(total_pages - 1)
        
        page_results = []
        has_text_layer = False
        for p in sample_pages:
            page = doc[p]
            text = page.get_text('text').strip()
            if text:
                has_text_layer = True
                sample_text = text[:100].replace('\n', ' ').replace('\r', '')
                page_results.append(f'p{p+1}:TEXT_LAYER_FOUND("{sample_text}")')
            else:
                images = len(page.get_images())
                page_results.append(f'p{p+1}:IMAGE_ONLY({images}images)')
        
        doc.close()
        
        if has_text_layer:
            ocr_state = 'TEXT_LAYER'
        elif any('IMAGE_ONLY' in r for r in page_results):
            ocr_state = 'IMAGE_BASED_NEEDS_OCR'
        else:
            ocr_state = 'UNKNOWN'
        
        sample_str = '; '.join(page_results)
        print(f'{rid}: ocr_state={ocr_state} | {sample_str}')
        
        cols[hdr_idx['ocr_status']] = ocr_state
        cols[hdr_idx['ocr_sample_pages']] = sample_str
        sampled.append(cols)
        
    except Exception as e:
        print(f'{rid}: ERROR opening file: {e}')
        cols[hdr_idx['ocr_status']] = 'ERROR'
        cols[hdr_idx['ocr_sample_pages']] = f'ERROR:{e}'
        sampled.append(cols)

# Rewrite manifest
out_lines = [headers]  # headers is a list of column names
out_lines.extend(sampled)

with open(manifest_path, 'w', encoding='utf-8') as f:
    for line in out_lines:
        if isinstance(line, list):
            f.write('\t'.join(line) + '\n')
        else:
            f.write(line + '\n')

print(f'\nTotal rows processed: {len(sampled)}')
print('Manifest rewritten with measured OCR states.')
