#!/usr/bin/env python3
"""OCR the shelf files that have no text layer.

Eleven files in `polity/resource/` cannot be read by a text parser. Four of them
(the Vision Polity Parts 1 to 4) are encrypted with a user password that was
never supplied, so nothing can be done. The rest are page images, and images can
be read.

    python3 tools/ocr_shelf.py            # run every window below
    python3 tools/ocr_shelf.py --status   # what is already cached

Each book gets a page window instead of the whole file, because the question is
coverage of chapter 1, and chapter 1 of every polity book sits in its first
forty pages. Output lands in `polity/work/01/ocr/<slug>.txt`, one line per
recognised block, with the page number at the start of the page, so a later
audit can cite a page.

Requires, outside the repository:

    pip install --target /tmp/vp pymupdf rapidocr-onnxruntime opencv-python-headless
    PYTHONPATH=/tmp/vp python3 tools/ocr_shelf.py
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
POL = os.path.join(HERE, '..', 'polity')
RES = os.path.join(POL, 'resource')
OUT = os.path.join(POL, 'work', '01', 'ocr')

# slug, file name, first page, last page (1 based, inclusive)
WINDOWS = [
    # Basu and Pandey open Chapter 1 on page 1 of their scans, so the window is
    # the chapter itself. The four below are sampled to establish whether they
    # carry the content at all before more time is spent on them.
    ('dd-basu-248', 'Introduction to the Constitution of India by D D Basu (z-lib.org).pdf', 1, 22),
    ('jn-pandey', 'JN Pandey - constitution (JN Pandey) (Z-Library).pdf', 1, 16),
    ('khan-sir', 'Khan sir_Polity.pdf', 1, 8),
    ('raj-holkar', 'M.Laxmikant Polity Notes By Raj holkar.pdf', 1, 8),
    ('handwritten', '7. Polity complete Hand Written.pdf', 1, 8),
    ('vision-governance', 'Polity  Governance 2021 in English (Vision IAS) (Vision IAS) (Z-Library).pdf', 1, 5),
]


def slug_path(slug):
    return os.path.join(OUT, slug + '.txt')


def status():
    for slug, name, a, b in WINDOWS:
        p = slug_path(slug)
        have = os.path.getsize(p) if os.path.exists(p) else 0
        print(f'{slug:20s} pages {a:3d}-{b:3d}  cached {have:7d} bytes  {name[:44]}')


def run():
    import pymupdf
    from rapidocr_onnxruntime import RapidOCR
    os.makedirs(OUT, exist_ok=True)
    engine = RapidOCR()
    for slug, name, a, b in WINDOWS:
        src = os.path.join(RES, name)
        dst = slug_path(slug)
        if not os.path.exists(src):
            print('missing', name, flush=True)
            continue
        done = set()
        if os.path.exists(dst):
            for line in open(dst, encoding='utf-8'):
                if line.startswith('=== page '):
                    done.add(int(line.split()[2]))
        doc = pymupdf.open(src)
        mode = 'a' if done else 'w'
        with open(dst, mode, encoding='utf-8') as fh:
            for n in range(a, min(b, doc.page_count) + 1):
                if n in done:
                    continue
                t0 = time.time()
                doc[n - 1].get_pixmap(dpi=120).save('/tmp/_ocr.png')
                out, _ = engine('/tmp/_ocr.png')
                words = ' '.join(x[1] for x in out) if out else ''
                fh.write(f'=== page {n}\n{words}\n')
                fh.flush()
                print(f'{slug} p{n} {len(words)}ch {time.time() - t0:.0f}s', flush=True)
        doc.close()
    print('done', flush=True)


if __name__ == '__main__':
    if '--status' in sys.argv:
        status()
    else:
        run()
