import os
import sys
import fitz  # PyMuPDF
import re

RESOURCE_DIR = r"f:\Code by Akshat\mppsc\polity\resource"
VISION_DIR = r"f:\Code by Akshat\mppsc\polity\resource\vision"
OUTPUT_DIR = r"f:\Code by Akshat\mppsc\polity\work\03"
os.makedirs(OUTPUT_DIR, exist_ok=True)

EXTRACT_FILE = os.path.join(OUTPUT_DIR, "00-extracted-facts.txt")
AUDIT_FILE = os.path.join(OUTPUT_DIR, "01-pdf-audit-report.md")

KEYWORDS = [
    "Preamble",
    "Objectives Resolution",
    "Berubari",
    "Kesavananda Bharati",
    "42nd Amendment",
    "42nd Constitutional Amendment",
    "Socialist",
    "Secular",
    "Integrity",
    "Sovereign",
    "Democratic Republic",
    "S.R. Bommai",
    "LIC of India",
    "Beohar Rammanohar",
    "Prem Behari",
    "Nandalal Bose",
    "Article 394",
    "Article 368",
    "H.V. Kamath",
    "Hasrat Mohani",
    "K.T. Shah",
    "Brajeshwar Prasad",
    "dignity of the individual",
    "material resources",
    "Property Owners",
    "Balram Singh"
]

def scan_pdf(pdf_path, max_matches_per_term=3):
    matches = {}
    doc = None
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        return {"status": "error", "error": str(e), "total_pages": 0, "matches": {}}

    total_pages = len(doc)
    if doc.is_encrypted:
        doc.close()
        return {"status": "encrypted", "total_pages": total_pages, "matches": {}}

    extracted_snippets = []

    for page_num in range(total_pages):
        try:
            page = doc[page_num]
            text = page.get_text()
            if not text:
                continue
            for kw in KEYWORDS:
                if re.search(r'\b' + re.escape(kw) + r'\b', text, re.IGNORECASE):
                    if kw not in matches:
                        matches[kw] = []
                    if len(matches[kw]) < max_matches_per_term:
                        matches[kw].append(page_num + 1)
                        # Extract a snippet around the match
                        lines = [line.strip() for line in text.split('\n') if kw.lower() in line.lower()]
                        for line in lines[:2]:
                            extracted_snippets.append(f"[{os.path.basename(pdf_path)} | p.{page_num + 1} | Keyword: {kw}]\n  {line}\n")
        except Exception:
            continue

    doc.close()
    return {
        "status": "success",
        "total_pages": total_pages,
        "matches": matches,
        "snippets": extracted_snippets
    }

def main():
    pdf_files = []
    for root, _, files in os.walk(RESOURCE_DIR):
        for f in files:
            if f.lower().endswith(".pdf"):
                pdf_files.append(os.path.join(root, f))

    pdf_files = sorted(list(set(pdf_files)))
    print(f"Total PDFs found: {len(pdf_files)}")

    audit_lines = ["# Comprehensive Audit: Chapter 03 : The Preamble across Workspace PDFs\n\n"]
    audit_lines.append("| # | PDF Document | Total Pages | Status | Matches Found |\n")
    audit_lines.append("|---|---|---|---|---|\n")

    all_snippets = []

    for idx, pdf_path in enumerate(pdf_files, 1):
        rel_path = os.path.relpath(pdf_path, RESOURCE_DIR)
        res = scan_pdf(pdf_path)
        status = res["status"]
        pages = res["total_pages"]
        matches = res.get("matches", {})
        kw_matched = len(matches)
        
        match_summary = ", ".join([f"{k} ({len(v)}p)" for k, v in matches.items()]) if matches else "None"
        audit_lines.append(f"| {idx} | `{rel_path}` | {pages} | {status} | {kw_matched} keywords: {match_summary[:60]}... |\n")
        
        if res.get("snippets"):
            all_snippets.extend(res["snippets"])
        print(f"[{idx}/{len(pdf_files)}] {rel_path}: {kw_matched} keywords found")

    with open(AUDIT_FILE, "w", encoding="utf-8") as f:
        f.writelines(audit_lines)

    with open(EXTRACT_FILE, "w", encoding="utf-8") as f:
        f.writelines(all_snippets)

    print(f"Audit completed: {AUDIT_FILE}")
    print(f"Snippets extracted: {EXTRACT_FILE}")

if __name__ == "__main__":
    main()
