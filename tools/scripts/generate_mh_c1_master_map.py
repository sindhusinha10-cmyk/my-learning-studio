import json
import pathlib
import sys

sys.path.insert(0, "tools")
import free_model_router as fmr  # noqa: E402


def main() -> None:
    toc = json.loads(pathlib.Path("data/modern-history/c1-maps/RAW-TOC-DUMP.json").read_text(encoding="utf-8"))
    reuse = json.loads(pathlib.Path("data/modern-history/c1-maps/EXISTING-BOOK-REUSE-MAP.json").read_text(encoding="utf-8"))

    spec_toc = "\n".join(p["text"][:700] for p in toc["spectrum_2020"]["toc_pages"][:18])[:10000]
    r = fmr.FreeModelRouter(max_retries=1)

    target_chapters = [
        ("H16", "history/book/16-advent-europeans-expansion-v2.html"),
        ("H17", "history/book/17-great-revolt-1857.html"),
        ("H18", "history/book/18-socio-religious-reform-movements.html"),
        ("H19", "history/book/19-early-nationalism-inc.html"),
        ("H20", "history/book/20-gandhian-era-mass-movements.html"),
        ("H21", "history/book/21-revolutionary-movements.html"),
        ("H22", "history/book/22-peasant-tribal-trade-union.html"),
        ("H23", "history/book/23-subhas-bose-ina-final-surge.html"),
        ("H24", "history/book/24-partition-independence-integration.html"),
        ("H26", "history/book/26-tribal-and-regional-freedom-fighters-of-mp.html"),
    ]
    by_file = {c["file"]: c for c in reuse["chapters"]}
    mapped = []

    for cid, fpath in target_chapters:
        cinfo = by_file.get(fpath, {"file": fpath, "title": cid, "h2_headings": []})
        prompt = (
            f"Map Modern History chapter {cid} ({cinfo['title']}) for Step 1 (C1).\n"
            f"Existing headings in {fpath}: {json.dumps(cinfo['h2_headings'], ensure_ascii=False)}\n"
            f"Spectrum 2020 TOC excerpt:\n{spec_toc}\n\n"
            'Return ONLY valid JSON with keys: "id", "title", "existing_file", '
            '"spectrum_2020_chapters" (list of strings), "subtopics" (list of strings), "c1_gaps" (list of strings).'
        )
        res = r.call_role(
            "research",
            prompt,
            max_tokens=4096,
            data_class="internal",
            job_id=f"mh-c1-{cid}-01",
            expect_json=True,
            required_keys=["id", "title", "spectrum_2020_chapters", "subtopics"],
        )
        mapped.append(res["parsed_json"])
        print(f"Mapped {cid} via {res['provider']}/{res['model']}")

    out_path = pathlib.Path("data/modern-history/C1-MASTER-TOPIC-MAP.json")
    out_path.write_text(json.dumps({"chapters": mapped}, indent=2, ensure_ascii=False), encoding="utf-8")
    print("C1_MAP_OK: total chapters=", len(mapped))


if __name__ == "__main__":
    main()
