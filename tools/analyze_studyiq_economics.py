import fitz
import os
import json

folder = "economy/studyiq upsc economics crux"
files = sorted([f for f in os.listdir(folder) if f.endswith(".pdf")])

summary = {}

for f in files:
    doc = fitz.open(os.path.join(folder, f))
    page_data = []
    print(f"Processing {f} ({len(doc)} pages)...")
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        # Extract headings (short lines or capitalized lines)
        headings = [l for l in lines[:10] if len(l) < 80 and not l.isdigit()]
        first_few_lines = lines[:12]
        page_data.append({
            "page": page_num + 1,
            "line_count": len(lines),
            "char_count": len(text),
            "headings": headings[:4],
            "sample_snippet": " ".join(first_few_lines[:6])
        })
    summary[f] = {
        "total_pages": len(doc),
        "pages": page_data
    }

# Save summary to scratch
os.makedirs("scratch", exist_ok=True)
with open("scratch/studyiq_economics_summary.json", "w", encoding="utf-8") as fp:
    json.dump(summary, fp, indent=2)

print("Summary saved to scratch/studyiq_economics_summary.json successfully!")

