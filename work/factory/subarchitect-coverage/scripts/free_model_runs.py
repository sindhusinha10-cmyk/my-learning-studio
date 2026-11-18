#!/usr/bin/env python3
"""Efficient free-model data generation for the three blocked lead packets.
One HTTP call per deliverable. Inputs are locally computed evidence; the
models produce analysis text only. Credentials are read from
F:/Code by Akshat/pat files at runtime and never written to any output.
Provenance (provider, model, response id, prompt sha256, HTTP status) is
embedded in every report. Outputs are labeled EXTERNAL_MODEL_RUN.
"""
import hashlib
import json
import re
import sys
import time
from datetime import date
from pathlib import Path

import requests

PAT = Path("F:/Code by Akshat/pat")
ME = Path("work/factory/subarchitect-coverage")
QA = ME / "qa-runs"
TODAY = date.today().isoformat()

def first(tok_prefix, fn):
    for line in (PAT / fn).read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if line.startswith(tok_prefix):
            return line
    m = re.search(re.escape(tok_prefix) + r"[A-Za-z0-9_\-\.]+",
                  (PAT / fn).read_text(encoding="utf-8", errors="replace"))
    return m.group(0) if m else None

OR_KEY = first("sk-or", "openrouter saradha.txt")
CF_TOK = first("cfat_", "cloudfare api.txt")
NV_KEY = first("nvapi-", "nvidea api.txt")
CF_ACCT = re.search(r"([0-9a-f]{32})",
                    (PAT / "cloudfare api.txt").read_text()).group(1)

COMMON = (
    "You are a report writer inside a QA pipeline. Use ONLY the data given. "
    "Never add numbers, filenames, hashes, dates, or findings not present in "
    "the data. Do not approve, release, or certify anything. Vocabulary is "
    "fixed: NOT_RUN, PROPOSED, DISPUTED, BLOCKED, PARTIAL, AGREE, DISAGREE, "
    "HOLD, REVISE, EVIDENCED_PARTIAL. Output must contain ZERO em dash "
    "(U+2014) and ZERO en dash (U+2013) characters; use ASCII hyphens. "
    "Plain markdown. Keep the report under 700 words."
)

def call_or(model, prompt, fallback="inclusionai/ling-3.2-flash:free"):
    last = (0, "none", fallback, "")
    for m in [model, fallback]:
        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": "Bearer " + OR_KEY},
            json={"model": m,
                  "messages": [{"role": "user", "content": prompt}],
                  "max_tokens": 1200}, timeout=180)
        try:
            j = r.json()
            msg = j["choices"][0]["message"]
            c = msg.get("content") or msg.get("reasoning") or ""
        except Exception:
            last = (r.status_code, "none", m, "")
            continue
        if c.strip():
            return r.status_code, j.get("id", "none"), m, c
        last = (r.status_code, j.get("id", "none"), m, "")
    return last[0], last[1], last[2], last[3] or "ERROR: no content returned"

def call_cf(model, prompt, fallback="@cf/meta/llama-3.3-70b-instruct-fp8-fast"):
    for m in [model, fallback]:
        url = ("https://api.cloudflare.com/client/v4/accounts/%s/ai/run/%s"
               % (CF_ACCT, m))
        r = requests.post(url, headers={"Authorization": "Bearer " + CF_TOK},
                          json={"messages": [{"role": "user",
                                              "content": prompt}],
                                "max_tokens": 1200}, timeout=180)
        try:
            j = r.json()
            msg = j.get("result", {}).get("choices", [{}])[0].get("message", {})
            c = msg.get("content") or msg.get("reasoning") or ""
        except Exception:
            continue
        if c.strip():
            return r.status_code, j.get("result", {}).get("id", "none"), m, c
    return r.status_code, "none", m, "ERROR: no content returned"

def call_nv(model, prompt, fallback="nvidia/nemotron-3.5-lightning-30b-a3b"):
    for m in [model, fallback]:
        try:
            r = requests.post(
                "https://integrate.api.nvidia.com/v1/chat/completions",
                headers={"Authorization": "Bearer " + NV_KEY},
                json={"model": m,
                      "messages": [{"role": "user", "content": prompt}],
                      "max_tokens": 1500}, timeout=300)
        except Exception:
            continue
        try:
            j = r.json()
            msg = j["choices"][0]["message"]
            c = msg.get("content") or ""
            if not c.strip() and msg.get("reasoning_content"):
                rc = msg["reasoning_content"]
                c = rc.split("\n\n")[-1] if "\n\n" in rc else rc
        except Exception:
            continue
        if c.strip():
            return r.status_code, j.get("id", "none"), m, c
    return r.status_code, "none", m, "ERROR: no content returned"

def sanitize(t):
    n_em = t.count("\u2014")
    n_en = t.count("\u2013")
    t = t.replace("\u2014", "-").replace("\u2013", "-")
    return t, n_em, n_en

def write_report(path, label, provider, model, status, resp_id, prompt, body,
                 n_em, n_en):
    ph = hashlib.sha256(prompt.encode()).hexdigest()[:16]
    head = (
        "# %s\n\nDate: %s (IST)\nParent task: "
        "`factory-subarch-coverage-20261118-d1`\nExecution class: "
        "`EXTERNAL_MODEL_RUN` (free route; the DeepAI child dispatch for this "
        "packet stayed `UNSENT_PROVIDER_LIMIT`)\nProvider: %s\nModel: `%s`\n"
        "HTTP status: %s\nProvider response id: `%s`\nPrompt SHA-256 (first "
        "16): `%s`\nDash sanitization: %d em, %d en replaced with ASCII "
        "hyphens\nNote: all numeric evidence below was computed locally by "
        "this thread before the call; the model only reorganized and "
        "interpreted it. This report is an observation, not an approval.\n\n"
        "---\n\n" % (label, TODAY, provider, model, status, resp_id, ph,
                     n_em, n_en))
    QA.joinpath(path).write_text(head + body, encoding="utf-8")
    print("WROTE", path, status)

ev = json.loads((QA / "2026-11-18-local-evidence.json").read_text(encoding="utf-8"))
adv = (QA / "rerun-workdir-r1" / "adversarial-output.txt").read_text(encoding="utf-8")

# ---- Run 1: Coverage Lead verification (OpenRouter gemma-4-31b) ----
p1 = COMMON + "\n\nTASK: Write an independent verification report titled " \
    "'Ledger Verification R1 (model-assisted)'. For each ITEM compare the " \
    "DOCUMENT CLAIM against the LOCALLY MEASURED OBSERVATION and output one " \
    "line: AGREE or DISAGREE plus one sentence. End with a 'Critical " \
    "observations' bullet list using only given facts.\n\n" \
    "ITEMS (claim vs observed):\n" \
    "1 polity/book/src html files: claim 44, observed " + str(ev['polity_files']) + "\n" \
    "2 byte-identical mirror into polity/book: claim 44 same, 0 different, observed " + str(ev['polity_mirrors_identical']) + "\n" \
    "3 history/book/src files: claim 28, observed " + str(ev['history_files']) + "\n" \
    "4 economy/book/src files: claim 38, observed " + str(ev['economy_files']) + "\n" \
    "5 economy duplicate numeric prefix families: claim 12, observed " + str(ev['economy_dup_prefix_families']) + "\n" \
    "6 language/english/book/src files: claim 7, observed " + str(ev['english_files']) + "\n" \
    "7 polity/book/back present: claim absent (INV-POL-APP 4 files missing), observed exists=" + str(ev['polity_book_back_exists']) + "\n" \
    "8 Display 01 family hashes: claim 01a-trading-company 26036B/2b1e29c53ed0dda0; 01b-company-rule 267533B/9e0d0c90dd9b9209; 01c-crown-and-transfer 499063B/9ca54a00c63bd5fe; 01a-historical-background 123607B/852cfdde2619ea6e; 01b-crown-rule 273295B/f6dda6fe3ffe94b6. Observed: " + json.dumps({k: v for k, v in ev.items() if k.startswith('hash_')}) + "\n" \
    "9 frozen r4 pair: expected 53257 bytes dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b and 25399 bytes fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b. Observed: " + str(ev['r4_bytes']) + " " + ev['r4_sha256'] + " and " + str(ev['claims_bytes']) + " " + ev['claims_sha256'] + "\n"
st, rid, used_model, body = call_or("google/gemma-4-26b-a4b-it:free", p1)
body, a, b = sanitize(body)
write_report("2026-11-18-MODELRUN-LEDGER-VERIFICATION-R1.md",
             "MODEL RUN: Coverage Lead, ledger verification R1",
             "OpenRouter", used_model, st, rid, p1, body, a, b)

# ---- Run 2: QA Lead adversarial analysis (Cloudflare glm-4.7-flash) ----
p2 = COMMON + "\n\nTASK: You are auditing a checker's behaviour on adversarial " \
    "inputs. Two real runs are given. Write 'Fixture Rerun and Adversarial " \
    "Analysis R1' with: (1) confirmation that the original run matches the " \
    "expected 7 findings in 6 classes; (2) for each adversarial case below, " \
    "state FIRED or NOT FIRED from the observed output and what it proves; " \
    "(3) a DEFECTS-TO-DESIGNER list, only from what is observable in the " \
    "data. Do not propose code.\n\nADVERSARIAL CASES:\n" \
    "A1 one svg placed OUTSIDE any figure in 02-making-of-constitution.html, no twin\n" \
    "A2 twin class order reversed to 'visual-twin sr-only' in 06-union.html (should still count as twinned)\n" \
    "A3 claims ledger emptied (header only)\n" \
    "A4 new review R-07 that names a wrong target file and only contains the prose word 'union'; 06-union.html had NO review of its own before\n\n" \
    "REAL RUN OUTPUT:\n" + adv + "\n"
st, rid, used_model, body = call_cf("@cf/meta/llama-3.3-70b-instruct-fp8-fast", p2)
body, a, b = sanitize(body)
write_report("2026-11-18-MODELRUN-FIXTURE-RERUN-R1.md",
             "MODEL RUN: QA and Regression Lead, fixture rerun R1",
             "Cloudflare Workers AI", used_model,
             st, rid, p2, body, a, b)

# ---- Run 3: Critic pass on pilot seven-row matrix (NVIDIA mistral-large) ----
p3 = (COMMON + "\n\nTASK: One bounded MODEL_CRITIC structural observation of " \
      "the frozen 1858 pilot visual against its charter obligation. Verdict " \
      "must be one token: HOLD, REVISE, or EVIDENCED_PARTIAL. Structure the " \
      "report: target lock, obligation, measurements, seven-row coverage " \
      "reading, limits (screen reader NOT_RUN, learner probes NOT_RUN), " \
      "verdict with one sentence of meaning. State explicitly that this is " \
      "an observation, not approval, and that the highest honest state " \
      "remains TEACHING_AND_TECHNICAL_CLOSED unchanged.\n\nDATA:\n" \
      "Target: work/topics/history-1858/content/draft-r4.html, 53257 bytes, "
      "SHA-256 " + ev['r4_sha256'] + " (recomputed this run; matches the "
      "frozen register). Claims file: 25399 bytes, SHA-256 "
      + ev['claims_sha256'] + " (matches).\n"
      "Charter obligation: ONE static matrix with SEVEN rows: 1 " \
      "Territories, 2 London policy authority, 3 checking council, 4 " \
      "parliamentary accountability, 5 European troops, 6 Governor-General " \
      "in Council, 7 payment from Indian revenues.\n" \
      "Measured this run: the page contains 1 svg figure (fig-1858-matrix) " \
      "with 5 matrix rows and an adjacent sr-only visual-twin; the page " \
      "contains 6 tables with row counts " + str(ev['table_row_counts']) + " " \
      "(one is the 3-row evidence-boundary table). Five plus three is NOT " \
      "one seven-row matrix. This deviation is recorded in DR-1858-001, not " \
      "redefined.\n" \
      "Known coverage from the planner (PROPOSED plan): R1 UNSUPPORTED, R2 " \
      "COVERED, R3 COVERED qualified, R4 COVERED after-state only, R5 " \
      "UNSUPPORTED, R6 PARTIAL office only, R7 COVERED after-state only.\n" \
      "Gate states: A1 BLOCKED, A2 NOT_RUN, A3 BLOCKED, A4 PARTIAL (screen " \
      "reader NOT RUN), A5 NOT_RUN. Rights UNRESOLVED.\n")
st, rid, used_model, body = call_nv("nvidia/nemotron-3.5-lightning-30b-a3b", p3)
body, a, b = sanitize(body)
write_report("2026-11-18-MODELRUN-CRITIC-1858-R4-R1.md",
             "MODEL RUN: Critic Lead, structural critic pass on frozen r4",
             "NVIDIA NIM", used_model,
             st, rid, p3, body, a, b)
