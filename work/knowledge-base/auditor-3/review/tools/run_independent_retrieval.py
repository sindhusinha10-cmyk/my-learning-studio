"""Run Auditor 3 query expectations against the rebuilt producer pilot index."""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
RUN_ROOT = Path(os.environ["R2_KB_ROOT"])
sys.path.insert(0, str(RUN_ROOT / "tools"))
from search_local import search  # noqa: E402

QUERY_FILE = ROOT / "work/knowledge-base/auditor-3/review/RETRIEVAL-QUERY-SET.jsonl"
OUT = ROOT / "work/knowledge-base/auditor-3/review/evidence/RETRIEVAL-RESULTS.jsonl"


def main():
    records = [json.loads(line) for line in QUERY_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
    results = []
    for q in records:
        try:
            response = search(q["query"], q["topic"], limit=5)
            hits = response["hits"]
            observed = [h["evidence_id"] for h in hits]
            expected = q["expected_evidence_ids"]
            found = [x for x in expected if x in observed]
            unexpected = [x for x in observed if x not in expected]
            if not expected and not observed:
                status = "PASS"
            elif expected and len(found) < len(expected):
                status = "MISS"
            elif unexpected:
                status = "NOISY_EXTRA_HITS"
            else:
                status = "PASS"
            results.append({
                **q,
                "observed_evidence_ids": observed,
                "expected_found": found,
                "unexpected_evidence_ids": unexpected,
                "result": status,
                "method": response["method"],
                "expanded_query": response["expanded_query"],
                "fallback": response["fallback"],
                "hits": [{"evidence_id": h["evidence_id"], "topic": h["topic"], "rank": h["rank"], "statement": h["statement"], "qualifier": h["qualifier"]} for h in hits],
                "limit": "Expected IDs are a technical retrieval judgment from inspected authored pilot statements, not independent historical fact validation."
            })
        except Exception as exc:
            results.append({**q, "observed_evidence_ids": [], "expected_found": [], "result": "QUERY_ERROR", "error": f"{type(exc).__name__}: {exc}"})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in results), encoding="utf-8")
    counts = {state: sum(r["result"] == state for r in results) for state in ("PASS", "NOISY_EXTRA_HITS", "MISS", "QUERY_ERROR")}
    print(json.dumps({"queries": len(results), **counts, "out": str(OUT)}, indent=2))


if __name__ == "__main__":
    main()
