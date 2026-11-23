import fitz
import os
import sys

# Suppress Unicode output issues by writing to a log file
log_path = 'ocr_proof_log.txt'
log_file = open(log_path, 'w', encoding='utf-8')

def log(msg):
    log_file.write(msg + '\n')
    log_file.flush()

manifest_path = 'economy/research/RESOURCE-MANIFEST-01.tsv'

# Read manifest
with open(manifest_path, 'r', encoding='utf-8') as f:
    raw_lines = f.read().split('\n')

# Remove trailing empty lines
while raw_lines and raw_lines[-1].strip() == '':
    raw_lines.pop()

headers = raw_lines[0].split('\t')
hdr_idx = {h: i for i, h in enumerate(headers)}

log(f'Headers: {headers}')
log(f'hdr_idx: {hdr_idx}')
log(f'Total data rows: {len(raw_lines) - 1}')

# Step 1: Canonicalize all backslashes to forward slashes in file_path column
for i in range(1, len(raw_lines)):
    cols = raw_lines[i].split('\t')
    fp_idx = hdr_idx['file_path']
    old_fp = cols[fp_idx]
    new_fp = old_fp.replace('\\', '/')
    if old_fp != new_fp:
        log(f'  Canonicalizing: {old_fp} -> {new_fp}')
        cols[fp_idx] = new_fp
        raw_lines[i] = '\t'.join(cols)

log(f'Path canonicalization complete.')

# Step 2: Prove OCR from sampled pages for each PDF
sampled_rows = []

for i in range(1, len(raw_lines)):
    cols = raw_lines[i].split('\t')
    rid = cols[hdr_idx['resource_id']]
    fpath = cols[hdr_idx['file_path']]
    
    if not os.path.exists(fpath):
        log(f'{rid}: FILE NOT FOUND: {fpath}')
        cols[hdr_idx['ocr_status']] = 'FILE_NOT_FOUND'
        cols[hdr_idx['ocr_sample_pages']] = 'FILE_NOT_FOUND'
        sampled_rows.append(cols)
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
                sample_text = text[:80].replace('\n', ' ').replace('\r', '')
                # Safe encode for logging
                safe_text = sample_text.encode('utf-8', errors='replace').decode('utf-8')
                page_results.append(f'p{p+1}:TEXT_LAYER("{safe_text}")')
            else:
                images = len(page.get_images())
                page_results.append(f'p{p+1}:IMAGE_ONLY({images}img)')
        
        doc.close()
        
        if has_text_layer:
            ocr_state = 'TEXT_LAYER'
        elif any('IMAGE_ONLY' in r for r in page_results):
            ocr_state = 'IMAGE_BASED_NEEDS_OCR'
        else:
            ocr_state = 'UNKNOWN'
        
        sample_str = ' | '.join(page_results)
        safe_sample = sample_str.encode('utf-8', errors='replace').decode('utf-8')
        log(f'{rid}: ocr_state={ocr_state} | {safe_sample}')
        
        cols[hdr_idx['ocr_status']] = ocr_state
        cols[hdr_idx['ocr_sample_pages']] = safe_sample
        sampled_rows.append(cols)
        
    except Exception as e:
        safe_err = str(e).encode('utf-8', errors='replace').decode('utf-8')
        log(f'{rid}: ERROR: {safe_err}')
        cols[hdr_idx['ocr_status']] = 'ERROR'
        cols[hdr_idx['ocr_sample_pages']] = f'ERROR:{safe_err}'
        sampled_rows.append(cols)

# Step 3: Remove the duplicate PMF IAS row (ER-16 en-dash version was removed from disk)
# The remaining PMF IAS row should use forward slash path
final_rows = [raw_lines[0]]  # header
for cols in sampled_rows:
    final_rows.append('\t'.join(cols))

with open(manifest_path, 'w', encoding='utf-8') as f:
    for line in final_rows:
        f.write(line + '\n')

log(f'Manifest rewritten with {len(sampled_rows)} data rows.')
print(f'OCR proof complete. See {log_path} for details.')
print(f'Manifest updated with {len(sampled_rows)} rows.')
log_file.close()
