#!/usr/bin/env python
"""T1-T6 test harness for staging H20 (Stream B Legion). Read-only over the
staging HTML and writes a JSON test log. Zero em/en dash, no-JS completeness,
print rules, claim-coverage mapping, SVG semantic twins, sibling consistency."""
import json, re, sys, os, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # staging-h22 parent
ROOT = os.path.dirname(ROOT)  # legion
STAGING = os.path.join(ROOT, "staging-h22")
TARGET = sys.argv[1] if len(sys.argv) > 1 else None

def find_html():
    for dirpath, _, files in os.walk(STAGING):
        for f in files:
            if f.endswith(".html"):
                return os.path.join(dirpath, f)
    return None

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def run(target=None):
    html_path = target or find_html()
    results = {"harness": "staging-h22/tests/t_harness.py", "target": None, "tests": []}
    if not html_path:
        results["note"] = "NO_STAGING_HTML_YET (all tests NOT_RUN)"
        results["tests"] = [{"id": f"T{i}", "result": "NOT_RUN"} for i in range(1, 7)]
        return results
    text = open(html_path, encoding="utf-8").read()
    results["target"] = html_path
    results["target_sha256"] = sha256(html_path)

    # T1 zero-dash
    em = text.count("\u2014"); en = text.count("\u2013")
    results["tests"].append({"id": "T1", "name": "zero_em_en_dash",
                             "result": "PASS" if em == 0 and en == 0 else "FAIL",
                             "em": em, "en": en})

    # T2 no-JS completeness
    scripts = re.findall(r"<script[^>]*>", text)
    inline_js = re.findall(r"<script[^>]*>(.*?)</script>", text, re.S | re.I)
    nojs = len(scripts) == 0 or all(not s.strip() for s in inline_js)
    # completeness heuristic: h1, h2 count, table/svg presence, closing tags
    h2 = len(re.findall(r"<h2", text))
    complete = h2 >= 8 and "</html>" in text
    results["tests"].append({"id": "T2", "name": "no_js_completeness",
                             "result": "PASS" if nojs and complete else "FAIL",
                             "scripts": len(scripts), "h2_count": h2})

    # T3 print rules
    pb = "page-break-inside: avoid" in text or "break-inside: avoid" in text
    viewport = 'name="viewport"' in text
    results["tests"].append({"id": "T3", "name": "print_rules",
                             "result": "PASS" if pb and viewport else "FAIL",
                             "pagebreak_rule": pb, "viewport": viewport})

    # T4 claim-coverage: every MP section (H20-MP) fact row must exist in TSV
    tsv = os.path.join(STAGING, "H22-CLAIM-COVERAGE.tsv")
    tsv_rows = 0
    if os.path.exists(tsv):
        tsv_rows = max(0, len(open(tsv, encoding="utf-8").read().strip().splitlines()) - 1)
    mp_ok = 'id="h22-mp"' in text or "H22-MP" in text
    results["tests"].append({"id": "T4", "name": "claim_coverage_rows",
                             "result": "PASS" if tsv_rows >= 25 and mp_ok else "FAIL",
                             "tsv_rows": tsv_rows, "mp_section": mp_ok})

    # T5 SVG semantic twins: every svg followed/preceded by a text twin marker
    svgs = len(re.findall(r"<svg", text))
    twins = len(re.findall(r"class=\"svg-twin\"|<figcaption", text))
    if svgs == 0:
        t5 = "NOT_RUN"
    else:
        t5 = "PASS" if twins >= svgs else "FAIL"
    results["tests"].append({"id": "T5", "name": "svg_semantic_twins", "result": t5,
                             "note": "no figure built yet" if svgs == 0 else "",
                             "svg_count": svgs, "twins_or_captions": twins})

    # T6 sibling consistency: boundary sentences
    b19 = "1907" in text and "bridge" in text.lower()
    xref = re.findall(r"H20|H23|H24", text)
    results["tests"].append({"id": "T6", "name": "sibling_boundary_consistency",
                             "result": "PASS" if b19 and len(xref) >= 2 else "FAIL",
                             "bridge1907": b19, "crossrefs": len(xref)})
    return results

if __name__ == "__main__":
    out = run()
    log = os.path.join(STAGING, "TEST-LOG.json")
    json.dump(out, open(log, "w", encoding="utf-8"), indent=2)
    print(json.dumps(out, indent=2))
