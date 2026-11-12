import os

REPORT_PATH = "economy/audit/AUDITOR2-STUDYIQ-UPSC-CRUX-FORENSIC-GAP-REPORT.md"

# Ensure directory exists
os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)

with open("scratch/studyiq_page_by_page_extracted.md", "r", encoding="utf-8") as fp:
    raw_extracted = fp.read()

# Let's inspect length and write the comprehensive report
print("Extracted length:", len(raw_extracted))

