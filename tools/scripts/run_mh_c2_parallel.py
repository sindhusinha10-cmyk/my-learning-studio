import concurrent.futures
import hashlib
import json
import pathlib
import re
import shutil
import sys

sys.path.insert(0, "tools")
import free_model_router as fmr  # noqa: E402


# Assign distinct primary providers/models across chapters for parallel throughput
CHAPTER_PROVIDER_POOL = [
    ("gemini", "gemini-3.8-flash"),
    ("openrouter", "nvidia/nemotron-3-ultra-550b-a55b:free"),
    ("gemini", "gemini-3.8-flash"),
    ("openrouter", "baidu/ernie-5.5-flash-preview:free"),
    ("openrouter", "google/gemma-4-26b-a4b-it:free"),
]


def strip_html_text(html_path: pathlib.Path, max_chars: int = 12000) -> str:
    raw = html_path.read_text(encoding="utf-8", errors="ignore")
    body = re.sub(r"<style.*?</style>", " ", raw, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", body)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:max_chars]


def process_chapter(idx: int, ch: dict) -> dict:
    cid = ch["id"].upper()
    out_dir = pathlib.Path("data/modern-history/our-data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{cid.lower()}.json"
    if out_file.exists():
        existing = json.loads(out_file.read_text(encoding="utf-8"))
        return {"chapter": cid, "route": "cached_existing", "claims": len(existing.get("claims", [])), "file": str(out_file)}
    title = ch["title"]
    existing_file = pathlib.Path(ch["existing_file"])
    prose_sample = strip_html_text(existing_file) if existing_file.exists() else ""

    provider, model = CHAPTER_PROVIDER_POOL[idx % len(CHAPTER_PROVIDER_POOL)]
    r = fmr.FreeModelRouter(max_retries=1)

    prompt = (
        f"Extract structured 'Our Data' (Checkpoint 2) for Modern History chapter {cid}: {title}.\n"
        f"Mapped Spectrum 2020 chapters: {json.dumps(ch.get('spectrum_2020_chapters', []))}\n"
        f"Subtopics: {json.dumps(ch.get('subtopics', []))}\n"
        f"Existing manuscript text from {existing_file.as_posix()}:\n{prose_sample}\n\n"
        'Return ONLY valid JSON with keys: "chapter_id", "title", "claims" (list of objects with id, fact, date, actors, qualifications, source_hint), '
        '"entities" (list of key people/acts/places), and "missing_gaps_for_c3" (list of missing MP/current-affairs/primary-source items).'
    )

    try:
        res = r.call_by_provider(provider, model, prompt, max_tokens=8192, data_class="internal")
        parsed = r.validate_structured_output(
            res.get("content", ""),
            expect_json=True,
            required_keys=["chapter_id", "title", "claims", "entities"],
        )
        used_route = f"{provider}/{model}"
    except Exception:
        # Automatic failover to verified research role chain
        res = r.call_role(
            "research",
            prompt,
            max_tokens=8192,
            data_class="internal",
            job_id=f"mh-c2-{cid}-01",
            expect_json=True,
            required_keys=["chapter_id", "title", "claims", "entities"],
        )
        parsed = res["parsed_json"]
        used_route = f"{res['provider']}/{res['model']} (failover)"

    out_dir = pathlib.Path("data/modern-history/our-data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{cid.lower()}.json"
    out_file.write_text(json.dumps(parsed, indent=2, ensure_ascii=False), encoding="utf-8")
    return {"chapter": cid, "route": used_route, "claims": len(parsed.get("claims", [])), "file": str(out_file)}


def main() -> None:
    c1 = json.loads(pathlib.Path("data/modern-history/C1-MASTER-TOPIC-MAP.json").read_text(encoding="utf-8"))
    chapters = c1["chapters"]

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futs = [pool.submit(process_chapter, i, ch) for i, ch in enumerate(chapters)]
        for fut in concurrent.futures.as_completed(futs):
            try:
                r = fut.result()
                results.append(r)
                print(f"C2_DONE {r['chapter']} | {r['route']} | claims={r['claims']}")
            except Exception as e:
                print(f"C2_ERR: {str(e)[:180]}")

    # Freeze Our Data Backup + SHA256 manifest
    src_dir = pathlib.Path("data/modern-history/our-data")
    bak_dir = pathlib.Path("data/modern-history/our-data-backup")
    bak_dir.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for p in sorted(src_dir.glob("*.json")):
        dst = bak_dir / p.name
        shutil.copy2(p, dst)
        manifest[p.name] = hashlib.sha256(dst.read_bytes()).hexdigest()
    (bak_dir / "BACKUP-MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"C2_BACKUP_FROZEN: {len(manifest)} files")


if __name__ == "__main__":
    main()
