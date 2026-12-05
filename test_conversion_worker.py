import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))

from app.database import SessionLocal
from app.models.base import Book, Job
from app.services.conversion import run_conversion

db = SessionLocal()
try:
    job = db.query(Job).filter(Job.id == "c6c4af4f788059fbf315eeb447154135636013aeacdd78109680d860a9253402").first()
    if not job:
        print("Job not found")
    else:
        print(f"Job: {job.id} - {job.kind} - {job.state}")
        print(f"Book: {job.book_id}")
        print(f"Source: {job.source}")
        print(f"Run dir: {job.run_dir}")
        print(f"Storage: {job.storage}")
        
        book = db.query(Book).filter(Book.id == job.book_id).first()
        if book:
            print(f"Book source path: {book.relative_path}")
            
            source_path = Path("F:/Code by Akshat/mppsc-kilo/history/resource/modern/2.ModernHistory-syllabus (1).pdf").resolve()
            storage = Path("backend/runtime/step0").resolve()
            
            print(f"Running conversion...")
            result = run_conversion(
                db=db,
                job_id=job.id,
                book_id=job.book_id,
                source_path=str(source_path),
                source_hash="pending",
                engine="auto",
                language="eng",
                workers=2,
                storage=storage,
            )
            print(f"Result: {result}")
finally:
    db.close()
