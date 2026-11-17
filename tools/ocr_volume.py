#!/usr/bin/env python3
"""ocr_volume.py , turn an image only volume into searchable text, page by page.

Some volumes in `polity/resource/` have no text layer at all: the pages are scans.
They cannot be searched, so a claim that rests on one of them cannot be checked
against it. This script renders each page and reads it with an OCR model, writing
one line marked `=== page N ===` before the text of that page, and flushing after
every page so that a run cut short still leaves usable text.

    python3 tools/ocr_volume.py polity/resource/<file>.pdf polity/corpus/ocr-<slug>.txt
    python3 tools/ocr_volume.py <pdf> <out> --dpi 200 --pages 1-40

It resumes: pages already marked in the output file are skipped. OCR misreads
letters; the text is a search aid and a page finder, never a quotation. A verbatim
block must still be read off the page image, and the blocks say so.
"""

import argparse
import os
import sys

import numpy as np
import pymupdf
from rapidocr_onnxruntime import RapidOCR


def done_pages(out):
    if not os.path.exists(out):
        return set()
    seen = set()
    with open(out, encoding="utf-8") as f:
        for line in f:
            if line.startswith("=== page "):
                try:
                    seen.add(int(line.split()[2]))
                except (IndexError, ValueError):
                    pass
    return seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("out")
    ap.add_argument("--dpi", type=int, default=160)
    ap.add_argument("--pages", default="")
    a = ap.parse_args()

    first, last = 1, None
    if a.pages:
        lo, _, hi = a.pages.partition("-")
        first = int(lo)
        last = int(hi) if hi else first

    seen = done_pages(a.out)
    doc = pymupdf.open(a.pdf)
    ocr = RapidOCR()
    last = last or doc.page_count

    with open(a.out, "a", encoding="utf-8") as out:
        for n in range(first, min(last, doc.page_count) + 1):
            if n in seen:
                continue
            pix = doc[n - 1].get_pixmap(dpi=a.dpi)
            img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
                pix.height, pix.width, pix.n)
            result, _ = ocr(img)
            text = " ".join(x[1] for x in (result or []))
            out.write("=== page %d ===\n%s\n" % (n, text))
            out.flush()
            print("page %d of %d: %d chars" % (n, doc.page_count, len(text)), flush=True)
    print("done")


if __name__ == "__main__":
    sys.exit(main())
