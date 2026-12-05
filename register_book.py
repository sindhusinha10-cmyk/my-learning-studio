import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "mppsc new nov" / "backend"))

from app.database import SessionLocal, engine
from app.models.base import Base, Book
from app.services.catalog import scan_roots

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()
try:
    # Check if book already exists
    existing = db.query(Book).filter(Book.title.like("%ModernHistory-syllabus%")).first()
    if existing:
        print(f"Book already exists: {existing.id} - {existing.title}")
    else:
        # Register a Modern History book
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
        print(f"Registered book: {book.id} - {book.title}")
    
    # List all books
    books = db.query(Book).all()
    print(f"\nTotal books: {len(books)}")
    for b in books:
        print(f"  {b.id}: {b.title} ({b.subject}) - {b.relative_path}")
finally:
    db.close()

