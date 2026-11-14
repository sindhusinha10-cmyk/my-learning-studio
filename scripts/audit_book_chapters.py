import os
import re

chapters = [
    ("01a-trading-company.html", "The Trading Company (1600-1757)"),
    ("01b-company-rule.html", "Company Rule & Parliamentary Control (1765-1853)"),
    ("01c-crown-and-transfer.html", "Crown Rule & Devolution (1858-1947)"),
    ("02-making-of-constitution.html", "Making of the Constitution (1946-1950)"),
    ("05-union-and-territory.html", "Union and its Territory (Articles 1-4)"),
    ("06-citizenship.html", "Citizenship (Articles 5-11 & CAA)"),
    ("07-fundamental-rights.html", "Fundamental Rights (Articles 12-35)"),
    ("12-union-executive.html", "The Union Executive (President, VP, PM, Council)"),
    ("13-union-legislature.html", "The Union Legislature (Parliament & Lawmaking)"),
    ("14-state-executive.html", "State Executive (Governor, CM, Advocate General)"),
    ("15-state-legislature.html", "State Legislature (Vidhan Sabha & MP Assembly)"),
    ("16-supreme-court.html", "The Supreme Court of India"),
    ("17-high-courts.html", "High Courts & MP High Court Jabalpur"),
    ("18-emergency-provisions.html", "Emergency Provisions (Articles 352, 356, 360)"),
    ("19-centre-state-relations.html", "Centre-State Relations (7th Sched, GST Council)"),
    ("21-local-government.html", "Local Government & PESA (73rd, 74th, MP Rules)"),
    ("23-constitutional-bodies.html", "Constitutional Bodies (ECI, CAG, UPSC, MPPSC)"),
    ("24-non-constitutional-bodies.html", "Non-Constitutional Bodies (NITI, Lokpal, CVC)"),
    ("26-elections-reforms.html", "Elections, RPA & Electoral Reforms"),
    ("28-exam-laboratories.html", "MPPSC Examination Laboratories & Model Bank")
]

results = []

for fn, title in chapters:
    path = os.path.join('polity/book', fn)
    if not os.path.exists(path):
        results.append({"file": fn, "title": title, "exists": False})
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Metrics
    word_count = len(re.findall(r'\b\w+\b', content))
    svgs = len(re.findall(r'<svg', content))
    imgs = len(re.findall(r'<img', content))
    mp_mentions = len(re.findall(r'\b(Madhya Pradesh|MP|Jabalpur|Indore|Bhopal|Gwalior)\b', content, re.IGNORECASE))
    traps = len(re.findall(r'\b(Exam Trap|Trap|Common Pitfall)\b', content, re.IGNORECASE))
    has_storytelling = any(w in content.lower() for w in ['crisis', 'catalyst', 'drama', 'standoff', 'famine', 'boycott', 'confrontation', 'impasse'])

    results.append({
        "file": fn,
        "title": title,
        "exists": True,
        "words": word_count,
        "svgs": svgs,
        "imgs": imgs,
        "mp": mp_mentions,
        "traps": traps,
        "storytelling": has_storytelling
    })

print(f"{'File':<32} | {'Words':<6} | {'SVGs':<4} | {'IMGs':<4} | {'MP':<4} | {'Traps':<5} | Status")
print("-" * 80)
for r in results:
    if not r['exists']:
        print(f"{r['file']:<32} | MISSING")
    else:
        status = "RICH" if r['svgs'] >= 8 else ("ADEQUATE" if r['svgs'] >= 3 else "NEEDS EXPANSION")
        print(f"{r['file']:<32} | {r['words']:<6} | {r['svgs']:<4} | {r['imgs']:<4} | {r['mp']:<4} | {r['traps']:<5} | {status}")

