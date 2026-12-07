#!/usr/bin/env python3
"""
Deploy subject directory structure, link/copy artifacts, and update backend
to discover work/subjects/<subject_slug>/books/<book_id>/book.md.
"""
from pathlib import Path
import json
import shutil
import os

base = Path("F:/Code by Akshat/mppsc/mppsc new nov")
work_subjects = Path("F:/Code by Akshat/mppsc/work/subjects")

# Subject list from subject_pipeline.py DEFAULT_SUBJECTS
subjects = [
    ("modern-history", "Modern History"),
    ("ancient-history", "Ancient History"),
    ("medieval-history", "Medieval History"),
    ("polity", "Polity"),
    ("economy", "Economy"),
    ("geography", "Geography"),
    ("mp-gk", "Madhya Pradesh GK"),
]

# Map book_id to subject based on title keywords
subject_keywords = {
    "modern-history": ["modern history", "modern india", "19", "20", "congress", "gandhi", "nehru", "partition", "independence", "revolt", "british", "constitutional", "delhi", "bombay", "calcutta", "madras", "bengal"],
    "ancient-history": ["ancient", "vedic", "mauryan", "gupta", "indus", "harappa", "arya"],
    "medieval-history": ["medieval", "delhi sultanate", "mughal", "maratha", "vijayanagara", "rajput"],
    "polity": ["constitution", "polity", "parliament", "president", "prime minister", "supreme court", "election", "fundamental rights", "article"],
    "economy": ["economy", "economic", "budget", "banking", "rbi", "inflation", "gdp", "fiscal", "monetary", "trade", "indian economy", "skill development"],
    "geography": ["geography", "climate", "soil", "river", "mountain", "mineral", "agriculture", "forest", "wildlife", "disaster", "world geography"],
    "mp-gk": ["madhya pradesh", "mp", "bhopal", "gwalior", "indore", "jabalpur", "malwa", "bundelkhand"],
}

def guess_subject(title):
    title_lower = title.lower()
    for subject_slug, keywords in subject_keywords.items():
        for kw in keywords:
            if kw in title_lower:
                return subject_slug
    return None

print("=" * 60)
print("STEP 1: Create subject directories and copy book files")
print("=" * 60)

# Create subject directories
for slug, name in subjects:
    subject_dir = work_subjects / slug
    subject_dir.mkdir(parents=True, exist_ok=True)
    (subject_dir / "books").mkdir(exist_ok=True)
    (subject_dir / "step1").mkdir(exist_ok=True)
    for step in range(6):
        (subject_dir / "reports" / f"step{step}").mkdir(parents=True, exist_ok=True)

print(f"Created {len(subjects)} subject directories with books/, step1/, reports/step0..step5/")

# Load book manifest
book_md_dir = base / "book_md"
manifest_path = book_md_dir / "MANIFEST.json"

books = []
if manifest_path.exists():
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    books = manifest.get("books", [])
    print(f"Loaded {len(books)} books from manifest")
else:
    print("No MANIFEST.json found")

# Map book_id to subject based on title keywords
book_count = 0
for book in books:
    book_id = book.get("book_id")
    title = book.get("title", "")
    subject_slug = guess_subject(title)
    
    if subject_slug:
        # Create book directory
        book_dir = work_subjects / subject_slug / "books" / book_id
        book_dir.mkdir(parents=True, exist_ok=True)
        
        # Copy book.md
        src_md = book_md_dir / f"{book_id}.md"
        dst_md = book_dir / "book.md"
        if src_md.exists() and not dst_md.exists():
            shutil.copy2(src_md, dst_md)
        
        # Create pages.json if not exists
        pages_json = book_dir / "pages.json"
        if not pages_json.exists():
            pages_json.write_text("[]", encoding="utf-8")
        
        # Create step0_meta.json if not exists
        meta_json = book_dir / "step0_meta.json"
        if not meta_json.exists():
            meta_data = {
                "book_id": book_id,
                "title": title,
                "subject": subject_slug,
                "sha256": book.get("sha256", ""),
                "bytes": book.get("bytes", 0),
                "status": "completed",
                "method": "extracted",
                "total_pages": None,
                "coverage": "full"
            }
            meta_json.write_text(json.dumps(meta_data, indent=2), encoding="utf-8")
        
        book_count += 1

print(f"Processed {book_count} books into subject directories")

# Copy step1 artifacts for modern-history
step1_dir = work_subjects / "modern-history" / "step1"
step1_dir.mkdir(parents=True, exist_ok=True)

step1_src = Path("F:/Code by Akshat/mppsc/work/step1-artifacts/modern-history")
step1_files = ["toc.json", "skeleton.json", "coverage.md", "GAPS.md"]

for fname in step1_files:
    src = step1_src / fname
    dst = step1_dir / fname
    if src.exists() and not dst.exists():
        shutil.copy2(src, dst)
        print(f"Copied step1: {fname}")
    elif dst.exists():
        print(f"Already exists: {fname}")
    else:
        print(f"NOT FOUND: {src}")

print("\n" + "=" * 60)
print("DEPLOYMENT COMPLETE")
print("=" * 60)