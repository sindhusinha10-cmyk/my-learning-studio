import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))

from app.database import SessionLocal
from app.models.base import Book

db = SessionLocal()
books = db.query(Book).all()
print(f"Books: {len(books)}")
for b in books:
    print(f"  {b.id}: {b.title} ({b.subject})")
    print(f"    source_stat_size: {b.source_stat_size}, source_stat_mtime_ns: {b.source_stat_mtime_ns}")
db.close()
