import os
import sys
import fitz  # PyMuPDF
import re

RESOURCE_DIR = r"f:\Code by Akshat\mppsc\polity\resource"
VISION_DIR = r"f:\Code by Akshat\mppsc\polity\resource\vision"
OUTPUT_DIR = r"f:\Code by Akshat\mppsc\polity\work\02"
EXTRACT_FILE = os.path.join(OUTPUT_DIR, "00-extracted-facts.txt")
AUDIT_FILE = os.path.join(OUTPUT_DIR, "01-pdf-audit-report.md")

KEYWORDS = [
    "Constituent Assembly",
    "Cabinet Mission",
    "Drafting Committee",
    "Objectives Resolution",
    "Sachchidananda Sinha",
    "Rajendra Prasad",
    "Ambedkar",
    "B.N. Rau",
    "Prem Behari",
    "Beohar Rammanohar",
    "Nandalal Bose",
    "Swaraj Bill",
    "Nehru Report",
    "M.N. Roy",
    "Mountbatten Plan",
    "Indian Independence Act",
    "Devanagari",
    "Munshi-Ayyangar",
    "Universal Adult Franchise",
    "Grammar of Anarchy",
    "Article 394",
    "Article 395",
    "Central Provinces and Berar",
    "Frank Anthony",
    "Hari Singh Gour",
    "Seth Govind Das"
]

def scan_pdf(pdf_path, max_matches_per_term=3):
    matches = {}
    doc = None
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        return {"status": "error", "error": str(e), "total_pages": 0, "matches": {}}

    total_pages = len(doc)
    
    # Check if encrypted
    if doc.is_encrypted:
        doc.close()
        return {"status": "encrypted", "total_pages": total_pages, "matches": {}}

    found_count = 0
    extracted_snippets = []

    for page_num in range(total_pages):
        try:
            page = doc[page_num]
            text = page.get_text()
            if not text or len(text.strip()) < 20:
                continue
            
            # Check keywords
            for kw in KEYWORDS:
                if re.search(r'\b' + re.escape(kw) + r'\b', text, re.IGNORECASE):
                    if kw not in matches:
                        matches[kw] = []
                    if len(matches[kw]) < max_matches_per_term:
                        matches[kw].append(page_num + 1)
                    
                    # If strong chapter 2 markers, grab paragraph snippet
                    if kw in ["Cabinet Mission", "Drafting Committee", "Objectives Resolution", "Article 394", "Frank Anthony", "Hari Singh Gour"]:
                        lines = [line.strip() for line in text.split("\n") if line.strip()]
                        for i, line in enumerate(lines):
                            if re.search(r'\b' + re.escape(kw) + r'\b', line, re.IGNORECASE):
                                start = max(0, i - 2)
                                end = min(len(lines), i + 3)
                                snippet = " ".join(lines[start:end])
                                extracted_snippets.append((kw, page_num + 1, snippet))
                                break
        except Exception:
            continue

    doc.close()
    return {
        "status": "ok",
        "total_pages": total_pages,
        "matches": matches,
        "snippets": extracted_snippets[:50]
    }

def main():
    pdf_files = []
    for root, dirs, files in os.walk(RESOURCE_DIR):
        for f in files:
            if f.lower().endswith(".pdf"):
                pdf_files.append(os.path.join(root, f))
                
    print(f"Total PDFs found: {len(pdf_files)}")
    
    audit_report = ["# Resource PDFs Audit & Chapter 2 Extracted Knowledge\n"]
    audit_report.append("| PDF Name | Pages | Status | Matches Count | Key Topics Covered |")
    audit_report.append("|---|---|---|---|---|")
    
    all_facts = []

    for pdf_path in sorted(pdf_files):
        rel_name = os.path.relpath(pdf_path, RESOURCE_DIR)
        print(f"Scanning: {rel_name} ...")
        res = scan_pdf(pdf_path)
        
        status = res["status"]
        pages = res["total_pages"]
        matches = res.get("matches", {})
        match_count = sum(len(v) for v in matches.values())
        topics_str = ", ".join(list(matches.keys())[:6]) if matches else "None"
        
        audit_report.append(f"| {rel_name} | {pages} | {status} | {match_count} | {topics_str} |")
        
        if res.get("snippets"):
            all_facts.append(f"\n=======================================================\n")
            all_facts.append(f"SOURCE: {rel_name} (Total Pages: {pages})\n")
            all_facts.append(f"=======================================================\n")
            for kw, p, snip in res["snippets"]:
                all_facts.append(f"[Page {p}] Keyword: {kw}\n{snip}\n---\n")

    # Write audit report
    with open(AUDIT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(audit_report))
        
    # Write facts text file
    with open(EXTRACT_FILE, "w", encoding="utf-8") as f:
        f.write("".join(all_facts))

    print("Audit and extraction completed successfully!")

if __name__ == "__main__":
    main()
