#!/usr/bin/env python3
"""Hybrid 5-Squad Parallel Runner for Modern History (MH-01 to MH-20).

Executes Step 1 (C1: Complete Book & Topic Source Mapping across ALL selected books)
or Step 2 (C2: Our Data + Backup) across all 20 Modern History chapters in parallel
using verified free API routes from tools/free_model_router.py.
"""

import argparse
import concurrent.futures
import json
import pathlib
import sys
import pypdf

sys.path.insert(0, "tools")
import free_model_router as fmr  # noqa: E402

SQUADS = {
    1: [
        ("MH-01", "Historiography, Sources & Advent of Europeans", "history/book/16-advent-europeans-expansion-v2.html"),
        ("MH-02", "Decline of Mughals, 18th Century Regional Polities & Early MP States", "history/book/16-advent-europeans-expansion-v2.html"),
        ("MH-03", "British Conquest of Bengal, Mysore & the Marathas", "history/book/16-advent-europeans-expansion-v2.html"),
        ("MH-04", "Expansionist Machinery & Economic Transformation (1773-1856)", "history/book/16-advent-europeans-expansion-v2.html"),
    ],
    2: [
        ("MH-05", "Pre-1857 People's Resistance & Early Uprisings", "history/book/17-great-revolt-1857.html"),
        ("MH-06", "The Great Revolt of 1857: Pan-India & MP Epicenters", "history/book/17-great-revolt-1857.html"),
        ("MH-07", "The 1858 Settlement & Crown Administrative Evolution (1858-1905)", "history/book/17-great-revolt-1857.html"),
        ("MH-08", "Socio-Religious & Cultural Reform Movements (19th Century)", "history/book/18-socio-religious-reform-movements.html"),
    ],
    3: [
        ("MH-09", "Birth of Indian Nationalism & the Moderate Phase (1885-1905)", "history/book/19-early-nationalism-inc.html"),
        ("MH-10", "Militant Nationalism, Swadeshi Movement & Morley-Minto (1905-1909)", "history/book/19-early-nationalism-inc.html"),
        ("MH-11", "First Phase Revolutionary Activities & Home Rule League (1907-1918)", "history/book/21-revolutionary-movements.html"),
        ("MH-12", "Emergence of Gandhi, Montford 1919 & Khilafat-Non-Cooperation", "history/book/20-gandhian-era-mass-movements.html"),
    ],
    4: [
        ("MH-13", "Simon Commission, Poorna Swaraj & Civil Disobedience (1927-1934)", "history/book/20-gandhian-era-mass-movements.html"),
        ("MH-14", "GOI Act 1935, Congress Ministries & the Tripuri Crisis (1935-1939)", "history/book/20-gandhian-era-mass-movements.html"),
        ("MH-15", "Second Phase Revolutionaries, Left, Peasant, Tribal & Labour Movements", "history/book/22-peasant-tribal-trade-union.html"),
        ("MH-16", "World War II, Cripps Mission, Quit India 1942 & Parallel Governments", "history/book/20-gandhian-era-mass-movements.html"),
    ],
    5: [
        ("MH-17", "Subhas Chandra Bose, Azad Hind Fauj (INA), Red Fort Trials & RIN Mutiny", "history/book/23-subhas-bose-ina-final-surge.html"),
        ("MH-18", "Post-War Transfers, Cabinet Mission, Partition, Independence & Integration", "history/book/24-partition-independence-integration.html"),
        ("MH-19", "Evolution of Indian Press, Education, Civil Services & Judiciary", "history/book/18-socio-religious-reform-movements.html"),
        ("MH-20", "Madhya Pradesh & Subaltern Freedom Fighters Master Chronicle (1818-1956)", "history/book/26-tribal-and-regional-freedom-fighters-of-mp.html"),
    ],
}

MODEL_POOL = [
    ("gemini", "gemini-3.8-flash"),
    ("openrouter", "nvidia/nemotron-3-ultra-550b-a55b:free"),
    ("openrouter", "baidu/ernie-5.5-flash-preview:free"),
    ("openrouter", "google/gemma-4-31b-it:free"),
]


def load_multi_book_context() -> str:
    """Summarize TOCs/headings across ALL available Modern History books."""
    lines = []
    raw_toc_path = pathlib.Path("data/modern-history/c1-maps/RAW-TOC-DUMP.json")
    if raw_toc_path.exists():
        raw = json.loads(raw_toc_path.read_text(encoding="utf-8"))
        for bkey, bval in raw.items():
            txt = " | ".join(p["text"][:350].replace("\n", " ") for p in bval.get("toc_pages", [])[:8])
            lines.append(f"[{bkey} ({bval.get('file')})]: {txt[:1800]}")

    for extra_pdf in [
        "history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf",
        "history/resource/modern/Udaan_Modern_History_2021.pdf",
        "history/resource/modern/2.ModernHistory-syllabus (1).pdf",
        "history/resource/modern/7.ModeratePhase1858-1905.pdf",
        "history/resource/modern/13.reformers.pdf",
        "history/resource/modern/14.TheRevoltof1857.pdf",
    ]:
        p = pathlib.Path(extra_pdf)
        if p.exists():
            try:
                rdr = pypdf.PdfReader(str(p))
                sample = " ".join((rdr.pages[i].extract_text() or "")[:400] for i in range(min(3, len(rdr.pages))))
                lines.append(f"[{p.name} ({len(rdr.pages)}p)]: {sample[:600].replace(chr(10), ' ')}")
            except Exception:
                pass
    ncert_map = pathlib.Path("work/factory/evidence/BOOK-MAP-NCERT-CLASS12-PART3-MODERN.md")
    if ncert_map.exists():
        lines.append("[NCERT Class 12 Part 3 (OCR needed for body)]: " + ncert_map.read_text(encoding="utf-8")[:600])
    return "\n".join(lines)[:14000]


def run_c1_chapter(idx: int, squad_id: int, chapter_tuple: tuple[str, str, str], book_ctx: str) -> dict:
    cid, title, legacy_file = chapter_tuple
    out_dir = pathlib.Path(f"data/modern-history/v2/{cid.lower()}")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "c1-source-map.json"
    if out_file.exists():
        return {"chapter": cid, "status": "CACHED", "file": str(out_file)}

    provider, model = MODEL_POOL[idx % len(MODEL_POOL)]
    r = fmr.FreeModelRouter(max_retries=1)
    prompt = (
        f"You are Squad {squad_id} executing Step 1 (C1: Complete Book & Topic Source Mapping) for {cid}: {title}.\n"
        f"Legacy draft path: {legacy_file}\n"
        f"Available Source Corpus TOCs:\n{book_ctx}\n\n"
        'Return ONLY valid JSON with keys: "chapter_id", "title", "squad", "legacy_file", '
        '"book_mappings" (object mapping spectrum_2020, spectrum_2017, banerjee_dube, tn_class12, ncert_part3, extra_notes to exact chapter titles/page hints or OCR_PENDING), '
        '"subtopics" (list of all subtopics to cover completely), "ocr_dependencies" (list of scanned/slide PDFs needed), and "c1_status" ("MAPPED_FOR_REVIEW").'
    )
    try:
        res = r.call_by_provider(provider, model, prompt, max_tokens=4096, data_class="internal")
        parsed = r.validate_structured_output(
            res.get("content", ""),
            expect_json=True,
            required_keys=["chapter_id", "title", "book_mappings", "subtopics"],
        )
        route = f"{provider}/{model}"
    except Exception:
        res = r.call_role(
            "research",
            prompt,
            max_tokens=4096,
            data_class="internal",
            job_id=f"mh-v2-c1-{cid.lower()}",
            expect_json=True,
            required_keys=["chapter_id", "title", "book_mappings", "subtopics"],
        )
        parsed = res["parsed_json"]
        route = f"{res['provider']}/{res['model']} (failover)"

    out_file.write_text(json.dumps(parsed, indent=2, ensure_ascii=False), encoding="utf-8")
    return {"chapter": cid, "status": "OK", "route": route, "subtopics": len(parsed.get("subtopics", [])), "file": str(out_file)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Hybrid 5-Squad Modern History Swarm Runner")
    parser.add_argument("--squad", default="all", help="Squad number 1-5 or 'all'")
    parser.add_argument("--workers", type=int, default=4, help="Parallel worker count")
    parser.add_argument("--dry-run", action="store_true", help="Print squad assignments without calling APIs")
    args = parser.parse_args()

    selected = list(SQUADS.keys()) if args.squad == "all" else [int(args.squad)]
    tasks = [(sid, ch) for sid in selected for ch in SQUADS[sid]]

    if args.dry_run:
        for sid, (cid, title, legacy) in tasks:
            print(f"Squad {sid} | {cid}: {title} | reuse={legacy}")
        return 0

    book_ctx = load_multi_book_context()
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(run_c1_chapter, i, sid, ch, book_ctx) for i, (sid, ch) in enumerate(tasks)]
        for fut in concurrent.futures.as_completed(futs):
            try:
                print(json.dumps(fut.result()))
            except Exception as exc:
                print(f"ERROR: {str(exc)[:180]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
