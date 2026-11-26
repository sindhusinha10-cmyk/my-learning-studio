import json
import pathlib
import re
import pypdf


def extract_toc_pages(pdf_path: pathlib.Path, max_scan: int = 30) -> list[dict]:
    reader = pypdf.PdfReader(str(pdf_path))
    pages = []
    for i in range(min(max_scan, len(reader.pages))):
        txt = (reader.pages[i].extract_text() or "").strip()
        if "CONTENTS" in txt.upper() or re.search(r"\b(CHAPTER|UNIT|THEME|LESSON)\s+\d+", txt, re.I):
            pages.append({"pdf_page": i + 1, "text": txt})
    return pages


def extract_existing_book_reuse() -> dict:
    book_dir = pathlib.Path("history/book")
    files = sorted(
        {
            p
            for p in list(book_dir.glob("1[6-9]-*.html")) + list(book_dir.glob("2[0-6]-*.html"))
        }
    )
    chapters = []
    for p in files:
        t = p.read_text(encoding="utf-8", errors="ignore")
        h1 = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<h1[^>]*>(.*?)</h1>", t, re.S)]
        h2s = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<h2[^>]*>(.*?)</h2>", t, re.S)]
        imgs = re.findall(r'<img[^>]+src="([^"]+)"', t)
        svgs = len(re.findall(r"<svg\b", t))
        phases = len(re.findall(r'class="phase\b', t))
        traps = len(re.findall(r"phase-trap", t))
        chapters.append(
            {
                "file": str(p).replace("\\", "/"),
                "title": h1[0] if h1 else p.stem,
                "h2_headings": h2s,
                "svg_count": svgs,
                "img_srcs": imgs,
                "phase_boxes_to_strip": phases,
                "trap_boxes_to_strip": traps,
            }
        )

    img_repo = sorted(
        str(p).replace("\\", "/")
        for p in pathlib.Path("image repo").rglob("*.jpg")
    )
    return {"chapters": chapters, "image_repo_jpgs": img_repo}


def main() -> None:
    out_dir = pathlib.Path("data/modern-history/c1-maps")
    out_dir.mkdir(parents=True, exist_ok=True)

    books = [
        ("spectrum_2020", pathlib.Path("history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf"), 30),
        ("spectrum_2017", pathlib.Path("history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf"), 30),
        ("banerjee_dube", pathlib.Path("history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf"), 20),
        ("tn_class12", pathlib.Path("history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf"), 10),
    ]
    toc_dump = {}
    for key, path, scan_n in books:
        if path.exists():
            toc_dump[key] = {
                "file": str(path).replace("\\", "/"),
                "toc_pages": extract_toc_pages(path, scan_n),
            }
            print(f"{key}: {len(toc_dump[key]['toc_pages'])} TOC pages extracted")

    (out_dir / "RAW-TOC-DUMP.json").write_text(
        json.dumps(toc_dump, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    reuse = extract_existing_book_reuse()
    (out_dir / "EXISTING-BOOK-REUSE-MAP.json").write_text(
        json.dumps(reuse, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Existing chapters mapped: {len(reuse['chapters'])}, image repo JPGs: {len(reuse['image_repo_jpgs'])}")


if __name__ == "__main__":
    main()
