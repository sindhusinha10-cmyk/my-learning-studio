import hashlib
import json
import pathlib
import pypdf


def main() -> None:
    out = []
    src_dir = pathlib.Path("history/resource/modern")
    for p in sorted(src_dir.glob("*")):
        if p.suffix.lower() != ".pdf":
            continue
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        rec: dict = {
            "filename": p.name,
            "path": str(p).replace("\\", "/"),
            "size_bytes": p.stat().st_size,
            "sha256": h,
        }
        try:
            reader = pypdf.PdfReader(str(p))
            rec["pages"] = len(reader.pages)
            meta = reader.metadata or {}
            rec["pdf_title"] = str(meta.get("/Title", "") or "")[:120]
            samples = []
            idxs = [0, min(4, len(reader.pages) - 1), min(15, len(reader.pages) - 1), min(50, len(reader.pages) - 1)]
            seen = set()
            for idx in idxs:
                if 0 <= idx < len(reader.pages) and idx not in seen:
                    seen.add(idx)
                    txt = (reader.pages[idx].extract_text() or "").strip()
                    samples.append(
                        {
                            "pdf_index_1based": idx + 1,
                            "chars": len(txt),
                            "preview": txt[:80].replace("\n", " "),
                        }
                    )
            rec["samples"] = samples
            total_chars = sum(s["chars"] for s in samples)
            rec["readability"] = "TEXT_EXTRACTABLE" if total_chars > 200 else "SCAN_OR_WATERMARK_OCR_NEEDED"
        except Exception as e:
            rec["readability"] = "UNREADABLE_ERROR"
            rec["error"] = str(e)[:120]
        out.append(rec)

    out_dir = pathlib.Path("work/factory/evidence")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "MODERN-HISTORY-SOURCE-INSPECTION-01.json"
    out_path.write_text(
        json.dumps({"inspected_count": len(out), "sources": out}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Inspected {len(out)} PDFs -> {out_path}")
    for r in out:
        print(f"  {r['filename']} | pages={r.get('pages')} | {r['readability']}")


if __name__ == "__main__":
    main()
