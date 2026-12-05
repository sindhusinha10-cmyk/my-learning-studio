import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "mppsc new nov" / "backend"))

import json
from pathlib import Path as Path2

from app.database import SessionLocal
from app.models.base import Base, Book
from app.services.conversion import _inspect_pdf, capabilities

# Print capabilities
caps = capabilities()
print("Capabilities:", json.dumps(caps, indent=2))

# Inspect PDF
db = SessionLocal()
try:
    book = db.query(Book).filter(Book.id == "MH-SYLLABUS-001").first()
    if not book:
        print("Book not found!")
    else:
        print(f"Book: {book.id} - {book.title}")
        
        source_path = Path2("F:/Code by Akshat/mppsc-kilo/history/resource/modern/2.ModernHistory-syllabus (1).pdf").resolve()
        run_dir = Path2("backend/runtime/step0/test_run").resolve()
        run_dir.mkdir(parents=True, exist_ok=True)
        
        def update_state(**values):
            print(f"  Update: {values}")
        
        pages = _inspect_pdf(source_path, run_dir, update_state)
        
        print(f"\nInspection complete: {len(pages)} pages")
        for p in pages:
            print(f"  Page {p['page']}: route={p['route']}, method={p.get('text_method','?')}, chars={p['native_chars']}, reason={p['reason'][:60]}...")
finally:
    db.close()
