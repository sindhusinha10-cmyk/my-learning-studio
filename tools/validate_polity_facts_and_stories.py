import os
import re

def audit_polity_chapters():
    src_dir = "polity/book/src"
    files = sorted([f for f in os.listdir(src_dir) if f.endswith(".html")])
    
    print(f"Scanning {len(files)} Polity chapters for facts, current affairs, MP context, and narrative stories...")
    
    report_rows = []
    
    # Audit patterns
    re_station = re.compile(r'<section[^>]*class=["\'][^"\']*station[^"\']*["\'][^>]*id=["\']([^"\']+)["\']', re.IGNORECASE)
    re_h2 = re.compile(r'<h2[^>]*>(.*?)</h2>', re.IGNORECASE)
    re_h3 = re.compile(r'<h3[^>]*>(.*?)</h3>', re.IGNORECASE)
    re_table = re.compile(r'<table[^>]*>.*?</table>', re.DOTALL | re.IGNORECASE)
    re_svg = re.compile(r'<svg[^>]*>.*?</svg>', re.DOTALL | re.IGNORECASE)
    
    # Keywords
    kw_current = ["2024", "2025", "2026", "davinder", "1333", "bns", "bnss", "bsa", "mineral area", "106th", "nari shakti", "special reference"]
    kw_story = ["trigger", "crisis", "dilemma", "why", "origin", "breakdown", "collapse", "struggle", "controversy", "debate", "scandal"]
    kw_mp = ["madhya pradesh", "bhopal", "jabalpur", "gwalior", "indore", "pesa", "panchayat", "ladli behna", "55 districts", "sheopur", "alirajpur"]
    
    total_stations = 0
    total_words = 0
    total_svgs = 0
    total_tables = 0
    
    findings = []
    
    for idx, fname in enumerate(files, 1):
        fpath = os.path.join(src_dir, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
            
        words = len(re.findall(r'\b\w+\b', content))
        total_words += words
        
        stations = re_station.findall(content)
        total_stations += len(stations)
        
        svgs = len(re_svg.findall(content))
        total_svgs += svgs
        
        tables = len(re_table.findall(content))
        total_tables += tables
        
        content_lower = content.lower()
        
        current_hits = [k for k in kw_current if k in content_lower]
        story_hits = [k for k in kw_story if k in content_lower]
        mp_hits = [k for k in kw_mp if k in content_lower]
        
        em_count = content.count('\u2014')
        en_count = content.count('\u2013')
        
        # Check story presence
        has_story = len(story_hits) >= 2 or "demand" in content_lower
        has_current = len(current_hits) >= 1
        has_mp = len(mp_hits) >= 1
        
        status = "COMPREHENSIVE"
        notes = []
        if not has_current and idx not in [1, 2, 3, 4, 5, 6, 7, 8, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44]:
            notes.append("Check 2024-2026 legal updates")
        if not has_mp and idx not in [35, 36, 38, 40, 41]:
            notes.append("Deepen MP administrative context")
        if not has_story:
            notes.append("Strengthen causal storytelling hook")
            
        note_str = "; ".join(notes) if notes else "Full factual & narrative coverage"
        
        report_rows.append({
            "idx": idx,
            "file": fname,
            "words": words,
            "stations": len(stations),
            "svgs": svgs,
            "tables": tables,
            "current_hits": len(current_hits),
            "story_hits": len(story_hits),
            "mp_hits": len(mp_hits),
            "dashes": em_count + en_count,
            "notes": note_str
        })
        
    print(f"Total Polity Inventory: {len(files)} chapters | {total_stations} stations | {total_words} words | {total_svgs} SVGs | {total_tables} tables")
    return report_rows

if __name__ == "__main__":
    rows = audit_polity_chapters()
    for r in rows[:15]:
        print(f"[{r['idx']:02d}] {r['file']} | {r['words']} words | Stations: {r['stations']} | Current: {r['current_hits']} | Story: {r['story_hits']} | MP: {r['mp_hits']} | Status: {r['notes']}")
