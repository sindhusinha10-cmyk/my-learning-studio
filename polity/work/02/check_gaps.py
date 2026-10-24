import re

file_path = r"f:\Code by Akshat\mppsc\polity\02-making-of-constitution.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Let's inspect what is missing from prompt 02:
# 1. Borrowed features 5-pillar matrix and detailed systemic explanation
# 2. Comprehensive MP-Specific Integration Panel (MP-1 to MP-8: CP & Berar 17, Gwalior 4, Frank Anthony, Beohar Rammanohar Sinha, Dr Hari Singh Gour, Seth Govind Das, integration dates, Hindi legal terms)
# 3. Genesis Table (1895 to 1950 across 12 milestone rows)
# 4. Provisions Table (Articles 393, 394, 395, original 368)
# 5. Judgments Dossier (In re Berubari Union 1960, Kesavananda Bharati 1973, State of Punjab v. Sat Pal Dang 1969)
# 6. Assembly Debates (Adult franchise controversy, Hindi vs Urdu/English Munshi-Ayyangar formula, Granville Austin's oligarchy analysis, Ambedkar's grammar of anarchy speech on 25 Nov 1949)
# 7. Complete PYQ Register (UPSC Prelims/Mains 2013-2025, MPPSC Prelims/Mains 1990-2025)
# 8. 6-part PSC Drill (True/False, Matching, Chronology, Assertion-Reason, MP-specific MCQs, Mains skeletons)
# 9. Clean styling, SVG diagrams (Borrowed features matrix, Assembly arithmetic, Drafting Committee network, MP delegate footprint)

print("Ready to synthesize comprehensive chapter 2")
