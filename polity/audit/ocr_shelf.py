#!/usr/bin/env python3
"""OCR the volumes on the shelf that have no text layer, page by page, resumable.

Planner tool, 31 October 2026. Three volumes have no text layer at all and are
therefore unreadable and uncitable: Basu 248 pages, Basu 513 pages, Vision
Governance 2021 98 pages. This script renders each page with pymupdf and reads
it with RapidOCR, appending one line per page so a killed run resumes where it
stopped.

    python3 polity/audit/ocr_shelf.py --pdf "polity/resource/....pdf" --out /tmp/ocr/basu248.txt

Each output line is JSON: {"page": n, "text": "..."}. A page already present is
skipped on the next run, so the command may be repeated safely.

OCR text locates a passage. It never becomes a citation: the citation stays the
printed page of the volume, and a sentence whose only reading is OCR carries
"to verify" until a human eye reads the page.
"""
import argparse
import json
import os
import sys
import time

import numpy as np
import pymupdf
from rapidocr_onnxruntime import RapidOCR


def done_pages(path):
    seen = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                try:
                    seen.add(json.loads(line)["page"])
                except Exception:
                    continue
    return seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dpi", type=int, default=150)
    ap.add_argument("--first", type=int, default=1)
    ap.add_argument("--last", type=int, default=0, help="0 means the last page")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    seen = done_pages(args.out)
    doc = pymupdf.open(args.pdf)
    last = args.last or len(doc)
    ocr = RapidOCR()
    started = time.time()
    wrote = 0
    with open(args.out, "a", encoding="utf-8") as fh:
        for n in range(args.first, last + 1):
            if n in seen:
                continue
            page = doc[n - 1]
            pix = page.get_pixmap(dpi=args.dpi)
            img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
            if img.shape[2] == 4:
                img = img[:, :, :3]
            try:
                res, _ = ocr(img)
            except Exception as exc:  # a single bad page must not stop a run
                res = []
                print(f"page {n} failed: {exc}", flush=True)
            text = " ".join(r[1] for r in (res or []))
            fh.write(json.dumps({"page": n, "text": text}) + "\n")
            fh.flush()
            wrote += 1
            if wrote % 10 == 0:
                rate = (time.time() - started) / wrote
                print(f"{wrote} pages, {rate:.1f}s each, at page {n} of {last}", flush=True)
            if args.limit and wrote >= args.limit:
                break
    print(f"done: {wrote} pages written to {args.out}")


if __name__ == "__main__":
    main()
