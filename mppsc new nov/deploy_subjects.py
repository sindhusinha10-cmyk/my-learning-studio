#!/usr/bin/env python3
"""Deploy subject directory structure for Kilo subagents."""

from pathlib import Path
import json
import shutil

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

# Create subject directories
for slug, name in subjects:
    subject_dir = work_subjects / slug
    subject_dir.mkdir(parents=True, exist_ok=True)
    (subject_dir / "books").mkdir(exist_ok=True)
    print(f"Created: subjects/{slug}/")

print(f"\nCreated {len(subjects)} subject directories")

# Load book manifest to get book_id -> title mappings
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
subject_keywords = {
    "modern-history": ["modern history", "modern india", "19", "20", "congress", "gandhi", "nehru", "partition", "independence", "revolt", "british", "constitutional"],
    "ancient-history": ["ancient", "vedic", "mauryan", "gupta", "indus", "harappa", "arya"],
    "medieval-history": ["medieval", "delhi sultanate", "mughal", "maratha", "vijayanagara", "rajput"],
    "polity": ["constitution", "polity", "parliament", "president", "prime minister", "supreme court", "election", "fundamental rights"],
    "economy": ["economy", "economic", "budget", "banking", "rbi", "inflation", "gdp", "fiscal", "monetary", "trade"],
    "geography": ["geography", "climate", "soil", "river", "mountain", "mineral", "agriculture", "forest", "wildlife", "disaster"],
    "mp-gk": ["madhya pradesh", "mp", "bhopal", "gwalior", "indore", "jabalpur", "malwa", "bundelkhand"],
}

def guess_subject(title):
    title_lower = title.lower()
    for subject_slug, keywords in subject_keywords.items():
        for kw in keywords:
            if kw in title_lower:
                return subject_slug
    return None

print("\n=== Book-to-Subject Mapping ===")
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
