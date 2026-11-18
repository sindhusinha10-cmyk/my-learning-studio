#!/usr/bin/env python3
"""Cross-subject census: run the post-fix coverage_check detectors per
serving layer using ledger/CROSS-SUBJECT-MANIFEST.tsv. Read-only.
Production layers carry no data-claim tokens, no claims ledger, and no
bytes-bound review directories, so the review set is empty by fact and
NO_REVIEW is expected to fire for every chapter. Findings beyond 200 in a
layer are stopped and summarized by class per lead guidance."""
import csv, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import coverage_check as cc

ROOT = Path("F:/Code by Akshat/mppsc deepai")
MAN = ROOT / "work/factory/subarchitect-coverage/ledger/CROSS-SUBJECT-MANIFEST.tsv"
rows = list(csv.DictReader(MAN.open(encoding="utf-8"), delimiter="\t"))
layers = ["economy/book/src", "history/book/src", "language/english/book/src"]
out = []
for layer in layers:
    pages = sorted((ROOT / layer).glob("*.html"))
    lrows = [r for r in rows if r["layer"] == layer]
    manifest = [{"chapter_id": r["chapter_id"], "filename": r["filename"]} for r in lrows]
    approved = {r["filename"] for r in lrows if r["row_source"] == "INV"}
    findings = []
    cc.find_unsupported_claims(pages, {}, findings, ROOT)
    cc.find_missing_chapters(
        [{"chapter_id": r["chapter_id"], "filename": r["filename"]}
         for r in lrows if r["row_source"] == "INV"], pages, findings)
    groups = {}
    for p in pages:
        groups.setdefault(cc.chapter_prefix(p.name), []).append(p)
    for prefix, files in sorted(groups.items()):
        if len(files) > 1:
            unapproved = [f.name for f in files
                          if f.name not in approved and not any(
                              r["filename"] == f.name and r["row_source"] == "INV"
                              for r in lrows)]
            if unapproved:
                findings.append(("dir", "DUPLICATE_CHAPTER",
                                 prefix + ": inventory-approved family has "
                                 "extra legacy files " + ", ".join(sorted(unapproved))))
    cc.find_broken_links(pages, findings)
    cc.find_visuals_without_twin(pages, findings)
    cc.find_chapters_without_review(pages, [], findings)
    cls = Counter(f[1] for f in findings)
    print("#### LAYER", layer, "pages", len(pages), "manifest_rows", len(lrows))
    print("#### CLASS COUNTS", dict(cls), "TOTAL", len(findings))
    for f in findings:
        print("\t".join(str(x) for x in f))
