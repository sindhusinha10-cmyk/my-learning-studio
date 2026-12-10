"""One-off migration: copy md_ready book.md files from gitignored runtime into
the tracked directory 'paper new nov/book_md/', write MANIFEST.json, back up and
re-point book_md_index.json. Run from workspace root."""
import json
import hashlib
import shutil
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
INDEX_PATH = ROOT / "paper new nov" / "runtime" / "step0" / "book_md_index.json"
BACKUP_PATH = ROOT / "paper new nov" / "runtime" / "step0" / "book_md_index.backup.json"
CATALOG_PATH = ROOT / "paper new nov" / "runtime" / "step0" / "catalog.json"
DEST_DIR = ROOT / "paper new nov" / "book_md"

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    idx = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

    # Backup old index before any mutation
    if not BACKUP_PATH.exists():
        shutil.copy2(INDEX_PATH, BACKUP_PATH)
    else:
        raise SystemExit("backup already exists, refusing to overwrite: " + str(BACKUP_PATH))

    DEST_DIR.mkdir(exist_ok=True)

    copied = 0
    skipped = []
    manifest_books = []
    total_bytes = 0

    for b in idx["books"]:
        if not b.get("md_ready"):
            continue
        book_id = b["book_id"]
        src = Path(b["md_path"])
        dest = DEST_DIR / (book_id + ".md")
        if not src.is_file():
            skipped.append({"book_id": book_id, "reason": "source md_path missing",
                            "md_path": str(src)})
            print("SKIP missing:", book_id, src)
            continue
        shutil.copyfile(src, dest)  # binary exact copy
        actual_sha = sha256_file(dest)
        size = dest.stat().st_size
        total_bytes += size
        copied += 1
        rel = "paper new nov/book_md/" + book_id + ".md"
        title = catalog.get(book_id, {}).get("title") or b.get("title")
        manifest_books.append({
            "book_id": book_id,
            "title": title,
            "source_md_path": str(src),
            "tracked_path": rel,
            "sha256": actual_sha,
            "bytes": size,
        })
        # re-point index
        b["md_path"] = str(dest)
        b["md_sha256"] = actual_sha

    manifest = {
        "summary": {
            "count": copied,
            "skipped_count": len(skipped),
            "total_bytes": total_bytes,
            "copied_at": datetime.now(timezone.utc).isoformat(),
        },
        "skipped": skipped,
        "books": manifest_books,
    }
    (DEST_DIR / "MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    INDEX_PATH.write_text(
        json.dumps(idx, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(json.dumps({"copied": copied, "skipped": len(skipped),
                      "total_bytes": total_bytes}, indent=1))

if __name__ == "__main__":
    main()