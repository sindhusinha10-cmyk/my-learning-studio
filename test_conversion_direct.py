import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "mppsc new nov" / "backend"))

import json
from pathlib import Path as Path2

from app.database import SessionLocal
from app.models.base import Base, Book
from app.services.conversion import run_conversion

# Create tables
Base.metadata.create_all(bind=__import__('app.database', fromlist=['engine']).engine)

db = SessionLocal()
try:
    # Get or create book
    book = db.query(Book).filter(Book.id == "MH-SYLLABUS-001").first()
    if not book:
        book = Book(
            id="MH-SYLLABUS-001",
            title="Modern History Syllabus",
            subject="history",
            edition="1",
            language="eng",
            relative_path="history/resource/modern/2.ModernHistory-syllabus (1).pdf",
            root="F:/Code by Akshat/mppsc-kilo",
            bytes=331552,
            page_count=15,
            source_stat_size=331552,
            source_stat_mtime_ns=0,
            missing=False,
        )
        db.add(book)
        db.commit()
    
    print(f"Book: {book.id} - {book.title}")
    print(f"Source path: {book.relative_path}")
    
    # Run conversion
    source_path = Path2("F:/Code by Akshat/mppsc-kilo/history/resource/modern/2.ModernHistory-syllabus (1).pdf").resolve()
    storage = Path2("backend/runtime/step0").resolve()
    
    result = run_conversion(
        db=db,
        job_id="MH-SYLLABUS-001-CONV-001",
        book_id="MH-SYLLABUS-001",
        source_path=str(source_path),
        source_hash="pending",
        engine="auto",
        language="eng",
        workers=2,
        storage=storage,
    )
    print(f"\nConversion result: {result}")
finally:
    db.close()
