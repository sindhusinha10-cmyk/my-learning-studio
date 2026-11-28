import json, os, datetime

wt = r"F:\wt\ocr-slides"
src = os.path.join(wt, "work", "factory", "evidence", "evidence_report.json")
with open(src, "r", encoding="utf-8") as f:
    report = json.load(f)

# Normalize to expected name/shape
report["generatedAt"] = report.get("generatedAt") or datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
report["branch"] = "arena/deepai-ocr-slides"
report.setdefault("method", {
    "renderer": "PyMuPDF (fitz/pymupdf)",
    "dpi": 150,
    "colorspace": "grayscale",
    "ocr": "rapidocr_onnxruntime RapidOCR default",
    "ompNumThreads": "1",
    "samplingRule": "All pages when total <= 6; otherwise up to 6 representative pages including first, last, and evenly spread middle pages (worker.py).",
})

json_path = os.path.join(wt, "work", "factory", "evidence", "BOOK-MAP-SCAN-SLIDES-OCR.json")
md_path = os.path.join(wt, "work", "factory", "evidence", "BOOK-MAP-SCAN-SLIDES-OCR.md")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
    f.write("\n")

# MD
lines = []
lines.append("# BOOK MAP Scan Slides OCR Evidence")
lines.append("")
lines.append("Generated: " + report.get("generatedAt",""))
lines.append("Worktree: `F:/wt/ocr-slides`")
lines.append("Branch: `arena/deepai-ocr-slides`")
lines.append("")
lines.append("## Method")
lines.append("")
m = report.get("method",{})
for k,v in m.items():
    lines.append(f"- {k}: {v}")
lines.append("")
lines.append("## Summary")
lines.append("")
s = report.get("summary",{})
lines.append(f"- Files targeted: {s.get('filesTargeted', len(report.get('files',[])))}")
lines.append(f"- Files processed: {s.get('filesProcessed','')}")
lines.append(f"- Files with errors: {s.get('filesWithErrors','')}")
lines.append(f"- Total pages in target files: {s.get('totalPagesInTargetFiles','')}")
lines.append(f"- Total pages OCRed: {s.get('totalPagesOCRed','')}")
lines.append(f"- Overall coverage: {s.get('overallCoveragePercent','')}%")
lines.append("")
lines.append("## Per-file results")
lines.append("")
for e in report.get("files", []):
    lines.append(f"### {e.get('file','')}")
    lines.append("")
    lines.append(f"- Path: `{e.get('path','')}`")
    lines.append(f"- Status: {e.get('status','')}")
    lines.append(f"- Page count: {e.get('pageCount','')}")
    lines.append(f"- Pages sampled/OCRed ({e.get('pagesSampledCount','')}): {', '.join(map(str, e.get('pagesSampled',[]))) if e.get('pagesSampled') else 'none'}")
    lines.append(f"- Coverage: {e.get('coveragePercent','')}%")
    wm = e.get("watermarkSignals", [])
    lines.append(f"- Watermark/signature signals: {', '.join(wm) if wm else 'none detected in sampled OCR text'}")
    anchors = e.get("anchors", [])
    if anchors:
        lines.append("- Readable anchors/headings/topics (sampled):")
        for a in anchors[:25]:
            lines.append(f"  - {a}")
    else:
        lines.append("- Readable anchors/headings/topics: none confidently extracted from sampled pages")
    limits = e.get("limits", [])
    if limits:
        lines.append("- Limits:")
        for lim in limits:
            lines.append(f"  - {lim}")
    notes = e.get("pageNotes", [])
    if notes:
        lines.append("- Page notes:")
        for pn in notes[:12]:
            if "error" in pn:
                lines.append(f"  - p.{pn.get('page')}: OCR error: {pn.get('error')}")
            else:
                sn = (pn.get('snippet') or '')
                lines.append(f"  - p.{pn.get('page')}: {pn.get('lineCount',0)} lines; usedOcr={pn.get('usedOcr')}; snippet: {sn}")
    lines.append("")
lines.append("## Honest limits")
lines.append("")
lines.append("- This is OCR/inspection evidence from rendered page images, not a substitute for full manual proofreading of every scanned page.")
lines.append("- Watermarks, stamps, dense backgrounds, low contrast, and decorative infographic fonts may reduce OCR accuracy.")
lines.append("- For files larger than 6 pages, representative sampling was used by workers; unsampled pages may contain topics not captured in anchors.")
lines.append("- Extracted anchors are heuristic text signals from OCR output and should be validated against source pages for critical use.")
lines.append("")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("WROTE", json_path)
print("WROTE", md_path)
