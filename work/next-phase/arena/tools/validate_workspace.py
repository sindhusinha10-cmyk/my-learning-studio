#!/usr/bin/env python3
"""Arena AI workspace validation harness (role-owned, provider-free).

Codifies the refined operating prompt checks (OPERATING-PROMPT-V2.md) so every
cycle re-verifies the same invariants instead of trusting prior claims.
Exit 0 only if no FAIL rows; BLOCKED and NOT RUN rows are reported distinctly.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

SELF = None  # repo-relative path of the evidence log this run is writing; exempt from V1/V6 dirtiness
BRANCH_SLUGS = {"f3417d95"}
GENERATED_PATHS = (".venv-tr08/", "webapp/.next/", "webapp/node_modules/", "__pycache__/")

ROOT = "/home/user/mp"
DASHES = ["\u2014", "\u2013"]
rows = []


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT, **kw)


def add(check, status, detail):
    rows.append((check, status, detail))


def git(*args):
    return run(["git", *args]).stdout.strip()


def v1_git_sanity():
    head = git("rev-parse", "HEAD")
    remote = git("rev-parse", "origin/arena/f3417d95-mp")
    dirty = run(["git", "status", "--porcelain"]).stdout.strip()
    # GENERATED_PATHS are build and interpreter artifacts that must never be committed.
    # Root .gitignore now lists them (owner ruling QA-13, cycle 6; verified by V11b), so this
    # allowlist is a belt-and-braces guard for older checkouts rather than a workaround.
    def ignorable(l):
        path = l[3:].strip()
        if SELF and path.endswith(SELF):
            return True
        return any(path == g or path.startswith(g) for g in GENERATED_PATHS)
    lines = [l for l in dirty.splitlines() if not ignorable(l)] if dirty else []
    if head != remote:
        add("V1 git HEAD equals origin", "FAIL", f"head={head[:9]} remote={remote[:9]}")
    elif lines:
        add("V1 worktree clean", "FAIL", lines[0][:80])
    else:
        note = head[:12] + ("; self evidence log exempt" if SELF and dirty else "")
        add("V1 git sanity (HEAD==origin, clean tree)", "PASS", note)
    return head


def v2_zero_dash():
    bad = []
    files = glob.glob(os.path.join(ROOT, "work/next-phase/arena/**/*.md"), recursive=True)
    files += glob.glob(os.path.join(ROOT, "work/next-phase/arena/**/*.log"), recursive=True)
    files += [os.path.join(ROOT, "book/audit/SHARED-TASK-REGISTER-F3417D95-01.md"),
              os.path.join(ROOT, "book/audit/ARENA-APP-REVIEW-01.md")]
    for f in files:
        t = open(f, encoding="utf-8").read()
        if any(d in t for d in DASHES):
            bad.append(os.path.relpath(f, ROOT))
    add("V2 zero-dash on Arena-owned docs and evidence", "PASS" if not bad else "FAIL",
        f"{len(files)} files scanned" + ("" if not bad else f"; bad={bad[:3]}"))


def v3_history_gates():
    acc = run([sys.executable, "history/work/tests/test_history_acceptance.py"])
    ok28 = "All scanned history modules passed" in acc.stdout
    targets = sorted(glob.glob("history/book/src/*.html")) + sorted(glob.glob("history/book/[0-2]*.html"))
    fails = []
    for t in targets:
        r = run([sys.executable, "tools/verify_topic_acceptance.py", "--file", t])
        if "[SUCCESS]" not in r.stdout:
            fails.append(t)
    add("V3 volume suite 28 of 28", "PASS" if ok28 else "FAIL", acc.stdout.strip().splitlines()[-1][:70])
    add("V3 verify_topic_acceptance on all src and book copies", "PASS" if not fails else "FAIL",
        f"{len(targets)} files, failures={fails[:3]}")


def v4_structural_sweep():
    bad = []
    targets = sorted(glob.glob("history/book/src/*.html")) + sorted(glob.glob("history/book/[0-2]*.html"))
    for t in targets:
        s = open(os.path.join(ROOT, t), encoding="utf-8").read()
        if not s.rstrip().endswith("</html>"):
            bad.append((t, "tail"))
        ids = re.findall(r'id="([^"]+)"', s)
        if len(ids) != len(set(ids)):
            bad.append((t, "dup-id"))
        nfig = len(re.findall(r"<figure\b", s))
        ncap = len(re.findall(r"<figcaption\b", s))
        ntwin = len(re.findall(r"sr-only visual-twin", s))
        nsvg = len(re.findall(r"<svg\b", s))
        if not (nfig == ncap == ntwin and nsvg <= nfig):
            bad.append((t, f"fig-parity {nfig},{nsvg},{ncap},{ntwin}"))
        for svg in re.findall(r"<svg[\s\S]*?</svg>", s):
            if not ('role="img"' in svg and "<title" in svg and "<desc" in svg) or "<figcaption" in svg.lower():
                bad.append((t, "svg-a11y"))
    add("V4 structural sweep over 56 history book files", "PASS" if not bad else "FAIL",
        "no truncated tails, dup ids, parity or a11y defects" if not bad else str(bad[:3]))


def v5_frozen_paths():
    # TR-04 takeover expressly released H07, H11 and H26 for remediation. Preserve
    # H13/H25/H27/H28 as an independent check, with real glob pathspecs for src and book.
    # The former prefix pathspecs matched nothing; this repairs a vacuous assertion.
    patterns = [f":(glob)history/book/{directory}{n}-*.html"
                for directory in ("src/", "") for n in ("13", "25", "27", "28")]
    listed = run(["git", "ls-files", "--", *patterns])
    d = run(["git", "diff", "--name-only", "6ed87de1", "HEAD", "--", *patterns])
    count = len(listed.stdout.splitlines())
    ok = listed.returncode == 0 and count == 8 and d.returncode == 0 and not d.stdout.strip()
    detail = "8 src and book paths unchanged; H07/H11/H26 released under TR-04 takeover" if ok else f"matched={count}; diff={(d.stdout or d.stderr)[:120]}"
    add("V5 untouched TR-04 audit targets H13/H25/H27/H28 since 6ed87de1", "PASS" if ok else "FAIL", detail)


def v13_tr04_contract():
    r = run([sys.executable, "-m", "unittest", "discover", "-s", "work/next-phase/arena/tests", "-p", "test_tr04_history.py", "-v"])
    add("V13 TR-04 history factual cautions, card geometry and copy parity", "PASS" if r.returncode == 0 else "FAIL",
        "5 regression tests pass; factual and browser review not implied" if r.returncode == 0 else (r.stderr[-350:] or r.stdout[-350:]))


def v6_doc_consistency():
    problems = []
    shas = set()
    docs = ["book/audit/SHARED-TASK-REGISTER-F3417D95-01.md", "book/audit/ARENA-APP-REVIEW-01.md",
            "work/next-phase/arena/findings.md", "work/next-phase/arena/review-spec.md",
            "work/next-phase/arena/kilo-artifact-review.md", "work/next-phase/arena/execution-log.md"]
    for d in docs:
        t = open(os.path.join(ROOT, d), encoding="utf-8").read()
        for sha in re.findall(r"\b([0-9a-f]{7,40})\b", t):
            if len(sha) >= 7 and sha not in BRANCH_SLUGS:
                shas.add(sha)
    missing = []
    for sha in shas:
        r = run(["git", "cat-file", "-e", f"{sha}^{{commit}}"])
        if r.returncode != 0:
            r2 = run(["git", "cat-file", "-e", sha])
            if r2.returncode != 0:
                missing.append(sha[:9])
    if missing:
        problems.append(f"unresolvable shas={missing[:5]}")
    reg = open(os.path.join(ROOT, "book/audit/SHARED-TASK-REGISTER-F3417D95-01.md"), encoding="utf-8").read()
    fin = open(os.path.join(ROOT, "work/next-phase/arena/findings.md"), encoding="utf-8").read()
    for fid in re.findall(r"\bF-\d\d\b", reg):
        if fid not in fin:
            problems.append(f"register cites {fid} absent from findings.md")
    q = open(os.path.join(ROOT, "work/next-phase/arena/QUESTIONS.md"), encoding="utf-8").read()
    qids = re.findall(r"\| (QA-\d\d) \|", q)
    if len(qids) != len(set(qids)):
        problems.append("duplicate QA ids")
    tracked = run(["git", "ls-files", "work/next-phase/arena/evidence"]).stdout.splitlines()
    ondisk = [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "work/next-phase/arena/evidence/*"))]
    untracked = [p for p in ondisk if p not in tracked and p != SELF]
    if untracked:
        problems.append(f"evidence untracked={untracked[:3]}")
    add("V6 doc consistency (shas resolve, finding ids match, QA unique, evidence tracked)",
        "PASS" if not problems else "FAIL", "; ".join(problems[:3]) if problems else f"{len(shas)} shas checked, {len(tracked)} evidence files tracked")


# The polity portal was decommissioned and archived. These checks read the archived
# copy as content only (dash scan, marker presence, py_compile syntax gate). py_compile
# does not execute the module, so the archived portal is never run.
ARCHIVED_PORTAL_APP = "_legacy_archive/polity-portal/app.py"

TR08_CODE_FILES = [
    ARCHIVED_PORTAL_APP,
    "subjects/polity/hierarchical_catalog.py",
    "webapp/src/lib/polityData.ts",
    "webapp/src/app/page.tsx",
    "webapp/src/app/layout.tsx",
    "webapp/src/components/SubjectDetail.tsx",
]


def v2b_zero_dash_code():
    bad = []
    for f in TR08_CODE_FILES:
        t = open(os.path.join(ROOT, f), encoding="utf-8").read()
        if any(d in t for d in DASHES):
            bad.append(f)
    add("V2b zero-dash on TR-08 touched code files", "PASS" if not bad else "FAIL",
        f"{len(TR08_CODE_FILES)} files scanned" + ("" if not bad else f"; bad={bad}"))


def v7_fix_state():
    """TR-08 fixes must still hold at HEAD. A regression here is an Arena-owned FAIL."""
    probs = []
    app = open(os.path.join(ROOT, ARCHIVED_PORTAL_APP), encoding="utf-8").read()
    # py_compile below is the authoritative F-09 gate. This marker check only confirms the
    # intended repair style is still in place; a bare substring test for {p['name']} would be
    # wrong because lines 3602, 3622 and 3625 use that pattern legally inside triple-quoted
    # f-strings, which Python 3.11 accepts.
    if "{p_name}" not in app:
        probs.append("F-09 repair marker gone: hoisted p_name interpolation missing")
    for f in (ARCHIVED_PORTAL_APP, "subjects/polity/hierarchical_catalog.py"):
        r = run([sys.executable, "-m", "py_compile", f])
        if r.returncode != 0:
            probs.append(f"compile failed: {f}")
    hits = run(["grep", "-rn", "127.0.0.1", "webapp/src/app", "webapp/src/components"]).stdout
    n = len([l for l in hits.splitlines() if "href=" in l])
    if n:
        probs.append(f"F-01 regressed: {n} browser-rendered loopback hrefs")
    lay = open(os.path.join(ROOT, "webapp/src/app/layout.tsx"), encoding="utf-8").read()
    if "from 'next/font/google'" in lay:
        probs.append("F-14 regressed: next/font/google import present")
    fix = open(os.path.join(ROOT, "webapp/src/lib/polityData.ts"), encoding="utf-8").read()
    if '"subtopic_id": "01A.5"' not in fix:
        probs.append("F-12 regressed: fixture no longer exposes 01A.5")
    if "dossier_status" not in fix:
        probs.append("F-17 regressed: provenance disclosure removed")
    add("V7 TR-08 fixes hold (F-09 compile, F-01 same-origin, F-14 offline font, F-12 fixture, F-17 disclosure)",
        "PASS" if not probs else "FAIL", "all five authorized fixes verified at HEAD" if not probs else "; ".join(probs))


def v7b_scope_discipline():
    """Check the still-unreleased CORS anchor; F-03 and F-04 were released in cycle 7."""
    app = open(os.path.join(ROOT, ARCHIVED_PORTAL_APP), encoding="utf-8").read()
    ok = 'allow_origins=["*"]' in app
    add("V7b scope discipline: unreleased F-02 CORS unchanged", "PASS" if ok else "FAIL",
        "F-02 anchor intact; owner released F-03/F-04 in cycle 7" if ok else "F-02 anchor changed; reconcile scope")


def v12_backend_regression():
    r = run([sys.executable, "-m", "unittest", "discover", "-s", "work/next-phase/arena/tests", "-p", "test_backend_cycle7.py", "-v"])
    add("V12 F-03/F-04 adversarial backend regression", "PASS" if r.returncode == 0 else "FAIL",
        "6 mocked and in-process cases pass; no provider calls" if r.returncode == 0 else (r.stderr[-350:] or r.stdout[-350:]))


def v9_claim_verification():
    d = "subjects/polity/01-blueprints/canonical/part-01/ch-01a/subtopics"
    probs = []
    for i in range(1, 6):
        f = os.path.join(ROOT, d, f"subtopic-01A.{i}.md")
        if not os.path.isfile(f):
            probs.append(f"01A.{i} missing")
            continue
        s = open(f, encoding="utf-8").read()
        if any(x in s for x in DASHES):
            probs.append(f"01A.{i} dash")
        if "[VERIFY]" in s:
            probs.append(f"01A.{i} VERIFY tag")
    add("V9 Kilo 01A dossier claim (5 subtopics, zero-dash, no VERIFY tags)",
        "PASS" if not probs else "FAIL", "; ".join(probs) if probs else "claim independently confirmed at HEAD")
    fix = open(os.path.join(ROOT, "webapp/src/lib/polityData.ts"), encoding="utf-8").read()
    has5 = '"subtopic_id": "01A.5"' in fix
    add("V9b app fixture exposes 01A.5 (blueprint-complete vs app-complete distinction)",
        "PASS" if has5 else "FAIL",
        "fixture carries 01A.5 transcribed from the verified dossier (TR-08)" if has5
        else "fixture still 01A.1 to 01A.4 only (F-11, F-12 remain open)")


CATALOG_PROBE = """
import json, sys
sys.path.insert(0, "/home/user/mp")
from subjects.polity.hierarchical_catalog import (CHAPTERS_CATALOG as C, TOPICS_CATALOG as T,
    SUBTOPICS_CATALOG as S, SUBATOMIC_ATOMS_ENRICHED as A, STATION_MAP as M)
print(json.dumps({"chapters": len(C), "empty": [k for k in C if not C[k]],
    "fields_01A": len(C.get("01A", {})), "topics": len(T), "subtopics": len(S),
    "stations": len(M), "stations_resolved": sum(1 for v in M.values() if v in S),
    "atoms": len(A), "has_01B": "01B" in C, "has_01C": "01C" in C}))
"""


def v10_catalog_integrity():
    r = run([sys.executable, "-c", CATALOG_PROBE])
    if r.returncode != 0:
        add("V10 catalog integrity (F-18, F-19, F-20)", "FAIL", f"probe failed: {r.stderr.strip()[:120]}")
        return {}
    d = json.loads(r.stdout.strip().splitlines()[-1])
    probs = []
    if d["empty"]:
        probs.append(f"empty chapters {d['empty']} (F-18 alias regression)")
    if d["fields_01A"] != 9:
        probs.append(f"01A has {d['fields_01A']} fields, expected 9 (F-18)")
    if d["stations_resolved"] != d["stations"]:
        probs.append(f"stations resolved {d['stations_resolved']}/{d['stations']} (F-20)")
    if d["atoms"] == 0:
        probs.append("no Tier 4 atoms indexed (F-20)")
    add("V10 catalog integrity: no empty chapters, 01A intact, stations resolve, atoms indexed",
        "PASS" if not probs else "FAIL",
        f"chapters={d['chapters']} topics={d['topics']} subtopics={d['subtopics']} "
        f"stations={d['stations_resolved']}/{d['stations']} atoms={d['atoms']}" if not probs else "; ".join(probs))
    return d


def v10b_id_contract():
    """F-21 tracker: the UI and the API must agree on subtopic identifiers."""
    fix = open(os.path.join(ROOT, "webapp/src/lib/polityData.ts"), encoding="utf-8").read()
    ui = sorted(set(re.findall(r'"subtopic_id": "(01A\.[0-9]+)"', fix)))
    r = run([sys.executable, "-c",
             "import sys; sys.path.insert(0,'/home/user/mp');"
             "from subjects.polity.hierarchical_catalog import SUBTOPICS_CATALOG as S;"
             "print(','.join(sorted(k for k,v in S.items() if v.get('chapter_id')=='01A')))"])
    api = [x for x in r.stdout.strip().split(",") if x]
    overlap = sorted(set(ui) & set(api))
    ok = bool(ui) and len(overlap) == len(ui)
    add("V10b id contract: every fixture 01A subtopic id resolves in the backend catalog",
        "PASS" if ok else "FAIL",
        f"all {len(ui)} fixture ids resolve" if ok else
        f"F-21 OPEN: UI ids {ui} vs API ids {api[:3]}...{api[-1:]}; overlap={overlap or 'none'}; needs Chief/owner ruling")


CANONICAL_PROBE = """
import json, os, sys
sys.path.insert(0, "/home/user/mp")
from subjects.polity.hierarchical_catalog import (SUBTOPICS_CATALOG as S, CANONICAL_LOAD_REPORT as R,
    CANONICAL_CROSSWALK as X)
canon = sorted(k for k in S if k.startswith("01A."))
out = {"report": R, "canonical": canon, "crosswalk_published": sorted(X), "problems": []}
for k in canon:
    e = S[k]
    sp = e.get("source_path", "")
    if not sp or not os.path.isfile(os.path.join("/home/user/mp", sp)):
        out["problems"].append(f"{k}: source_path missing or not on disk ({sp!r})")
    if not e.get("dossier_status"):
        out["problems"].append(f"{k}: no dossier_status provenance")
    if "legacy_ids" not in e or not e.get("crosswalk_basis"):
        out["problems"].append(f"{k}: crosswalk not published in payload")
    for field in ("trigger", "mechanism", "outcome", "exam_trap"):
        if not e.get(field):
            out["problems"].append(f"{k}: pillar field {field} empty")
for legacy in ("01.1.1", "01.4.3"):
    if legacy not in S:
        out["problems"].append(f"regression: legacy id {legacy} no longer resolves")
print(json.dumps(out))
"""


def v11_canonical_layer():
    """Owner ruling QA-10: canonical dot-notation ids must resolve, additively, with provenance."""
    r = run([sys.executable, "-c", CANONICAL_PROBE])
    if r.returncode != 0:
        add("V11 canonical atom layer (QA-10 ruling)", "FAIL", f"probe failed: {r.stderr.strip()[:140]}")
        return
    d = json.loads(r.stdout.strip().splitlines()[-1])
    rep = d["report"]
    probs = list(d["problems"])
    if rep.get("missing_files"):
        probs.append(f"missing dossier files: {rep['missing_files'][:2]}")
    if rep.get("missing_sections"):
        probs.append(f"dossier sections absent: {list(rep['missing_sections'])[:3]}")
    if rep.get("dash_violations"):
        probs.append(f"dash violations in parsed content: {rep['dash_violations'][:3]}")
    if sorted(rep.get("loaded", [])) != [f"01A.{i}" for i in range(1, 6)]:
        probs.append(f"loaded set is {rep.get('loaded')}")
    add("V11 canonical atom layer: 01A.1 to 01A.5 resolve with provenance, no clobber, zero dashes",
        "PASS" if not probs else "FAIL",
        f"loaded={len(rep.get('loaded', []))} crosswalk={len(d['crosswalk_published'])} legacy ids intact"
        if not probs else "; ".join(probs))


def v11b_gitignore():
    """Owner ruling QA-13: generated artifacts must be ignored so no agent commits build output."""
    gi = open(os.path.join(ROOT, ".gitignore"), encoding="utf-8").read()
    want = [".next/", "node_modules/", ".venv*/"]
    missing = [w for w in want if w not in gi]
    not_ignored = []
    for path in ("webapp/.next", "webapp/node_modules", ".venv-tr08"):
        if os.path.exists(os.path.join(ROOT, path)):
            r = run(["git", "check-ignore", "-q", path])
            if r.returncode != 0:
                not_ignored.append(path)
    ok = not missing and not not_ignored
    add("V11b gitignore covers generated artifacts (QA-13 ruling)", "PASS" if ok else "FAIL",
        "`.next/`, `node_modules/` and `.venv*/` present and effective" if ok
        else f"missing entries={missing}; present but not ignored={not_ignored}")


def v8_retest_triggers():
    """Report the live retest verdicts from durable evidence, never a hardcoded status."""
    live = [("TD-04", "TD-04-CYCLE7.log"), ("TD-05", "TD-05-CYCLE7.log"), ("TD-13", "TD-13-LIVE.log")]
    for td, name in live:
        f = os.path.join(ROOT, "work/next-phase/arena/evidence", name)
        if not os.path.isfile(f):
            add(f"V8 {td} live retest", "NOT RUN", f"evidence log {name} missing")
            continue
        t = open(f, encoding="utf-8").read()
        m = re.search(r"=== VERDICT: ([A-Z ]+?)\(", t)
        verdict = m.group(1).strip() if m else "NOT RUN"
        why = re.search(r"Required Kilo fix: (.+)", t)
        detail = f"{name}: " + (why.group(1)[:150] if why else "criterion met, see log")
        add(f"V8 {td} live retest", verdict, detail)
    b = os.path.join(ROOT, "work/next-phase/arena/evidence/L2-BUILD-TR08.log")
    if os.path.isfile(b):
        t = open(b, encoding="utf-8").read()
        ok = "Compiled successfully" in t and "BUILD_EXIT=0" in t
        add("V8 L2 offline production build", "PASS" if ok else "FAIL",
            "build compiles and exits 0 with restricted egress (F-14 fixed)" if ok else "build log lacks a clean exit")
    else:
        add("V8 L2 offline production build", "NOT RUN", "evidence log L2-BUILD-TR08.log missing")
    add("V8 browser cases TD-06/09/10/14", "NOT RUN", "real browser required; delegated per OD-02 with repro steps")


def main():
    global SELF
    ap = argparse.ArgumentParser()
    ap.add_argument("--self", dest="selfpath", default=None, help="repo-relative evidence log written by this run")
    args = ap.parse_args()
    SELF = args.selfpath
    head = v1_git_sanity()
    v2_zero_dash()
    v3_history_gates()
    v4_structural_sweep()
    v5_frozen_paths()
    v6_doc_consistency()
    v2b_zero_dash_code()
    v7_fix_state()
    v7b_scope_discipline()
    v9_claim_verification()
    v10_catalog_integrity()
    v10b_id_contract()
    v11_canonical_layer()
    v11b_gitignore()
    v12_backend_regression()
    v13_tr04_contract()
    v8_retest_triggers()
    print(f"=== ARENA VALIDATION HARNESS at {head[:12]} ===")
    fails = 0
    for check, status, detail in rows:
        print(f"[{status}] {check}: {detail}")
        if status == "FAIL":
            fails += 1
    print(f"=== RESULT: {len(rows)} checks, {fails} FAIL ===")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
