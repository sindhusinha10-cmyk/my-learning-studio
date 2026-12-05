"""Durable Step0 worker runner.

Invoked as a separate subprocess by the FastAPI backend scheduler.
Runs the conversion pipeline: inspect, backup, extract native, OCR, assemble MD.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.services.conversion import run_conversion
from app.database import SessionLocal


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python worker_runner.py <job_id> <book_id>", file=sys.stderr)
        sys.exit(1)

    job_id = sys.argv[1]
    book_id = sys.argv[2]

    db = SessionLocal()
    try:
        from app.models.base import Book
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            print(f"Book {book_id} not found", file=sys.stderr)
            sys.exit(1)

        from pathlib import Path
        source_path = Path(book.relative_path)
        if not source_path.is_absolute():
            # Resolve relative to repo root
            repo_root = Path(__file__).resolve().parent.parent.parent.parent
            source_path = repo_root / source_path

        storage = Path("backend/runtime/step0").resolve()
        storage.mkdir(parents=True, exist_ok=True)

        result = run_conversion(
            db=db,
            job_id=job_id,
            book_id=book_id,
            source_path=str(source_path),
            source_hash=book.source_stat_size and "pending" or "pending",
            engine="auto",
            language=book.language,
            workers=2,
            storage=storage,
        )
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(json.dumps({"status": "ERROR", "error": str(e)}), file=sys.stderr)
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    main()
