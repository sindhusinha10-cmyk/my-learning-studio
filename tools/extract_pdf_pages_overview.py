import fitz
import os
import re

folder = "economy/studyiq upsc economics crux"
files = sorted([f for f in os.listdir(folder) if f.endswith(".pdf")])

pdf_details = {}

for f in files:
    doc = fitz.open(os.path.join(folder, f))
    pages_list = []
    for p_num in range(len(doc)):
        text = doc[p_num].get_text()
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        # Get major topic / header
        headers = []
        for line in lines:
            if len(line) < 60 and (line.isupper() or line.istitle() or line.endswith(":") or line.startswith(("#", "•", "1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9."))):
                headers.append(line)
        pages_list.append({
            "page": p_num + 1,
            "raw_text": text,
            "lines": lines,
            "headers": headers[:6]
        })
    pdf_details[f] = pages_list

print("Loaded all 16 PDFs into memory.")

# Let's inspect each PDF's main sections and page titles
for f, pages in pdf_details.items():
    print(f"\n==================== {f} ({len(pages)} pages) ====================")
    for p in pages:
        p_num = p["page"]
        h_str = " | ".join(p["headers"][:3]) if p["headers"] else "No explicit header"
        # First 100 chars
        snippet = " ".join(p["lines"][:4]) if p["lines"] else "Empty"
        snippet = snippet[:100]
        print(f"Page {p_num:2d}: [{h_str[:60]}] -> {snippet}")

