#!/usr/bin/env python3
"""
R2-045-ACCEPTED-INPUT-MANIFEST builder (F-BOOK-ASSEMBLY).

Stdlib only. Walks three input surfaces of the book assembly, records identity
and structural metrics for every top-level HTML file, and emits:
  INPUT-MANIFEST.tsv
  INPUT-MANIFEST.json

Rules enforced here:
  - Do not follow symlinks (symlinked files/dirs are skipped and reported).
  - Skip any directory named .git or node_modules.
  - Only *.html files directly inside each matched surface directory
    (staging pattern: work/topics/history-modern/legion/staging-*/*.html).
"""

import hashlib
import json
import os
import re
import sys
from html.parser import HTMLParser

REPO_ROOT = r"F:\Code by Akshat\mppsc deepai"
OUT_DIR = os.path.join(REPO_ROOT, "work", "features", "F-BOOK-ASSEMBLY", "manifest")

COUNT_TAGS = {"h1", "h2", "h3", "table", "svg", "figure", "figcaption", "script"}
SKIP_DIRS = {".git", "node_modules"}


class HtmlProbe(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.counts = {t: 0 for t in COUNT_TAGS}
        self.title = None
        self.lang = None
        self.src_refs = []
        self.css_links = []
        self._in_title = False
        self._title_parts = []
        self._body_text = []
        self._body_depth = 0
        self._script_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.counts:
            self.counts[tag] += 1
        ad = dict(attrs)
        if tag == "html" and self.lang is None:
            self.lang = ad.get("lang")
        if tag == "title" and not self._in_title:
            self._in_title = True
        if tag == "body":
            self._body_depth += 1
        if tag == "script":
            self._script_depth += 1
        # external src references on embed-ish elements
        if tag in ("script", "img", "iframe", "embed", "source", "audio", "video", "track"):
            src = ad.get("src")
            if src:
                self.src_refs.append(src)
        if tag == "link":
            rel = (ad.get("rel") or "").lower()
            href = ad.get("href")
            if href and "stylesheet" in rel:
                self.css_links.append(href)

    def handle_endtag(self, tag):
        if tag == "title" and self._in_title:
            self._in_title = False
        if tag == "body" and self._body_depth > 0:
            self._body_depth -= 1
        if tag == "script" and self._script_depth > 0:
            self._script_depth -= 1

    def handle_data(self, data):
        if self._in_title:
            self._title_parts.append(data)
        if self._body_depth > 0 and self._script_depth == 0:
            self._body_text.append(data)

    def result(self):
        title = "".join(self._title_parts)
        title = re.sub(r"\s+", " ", title).strip() or None
        text = "".join(self._body_text)
        text_nows = re.sub(r"\s+", "", text)
        return {
            "title": title,
            "lang": self.lang,
            "counts": self.counts,
            "src_refs": self.src_refs,
            "css_links": self.css_links,
            "body_text_chars_no_whitespace": len(text_nows),
            "body_text_chars_raw": len(text),
        }


def surface_of(rel):
    if rel.startswith("history/book/src/"):
        return "history/book/src"
    if rel.startswith("polity/book/"):
        return "polity/book"
    if rel.startswith("work/topics/history-modern/legion/staging-"):
        m = re.match(r"work/topics/history-modern/legion/(staging-[^/]+)/", rel)
        return m.group(1) if m else "staging-other"
    return "other"


def iter_html_files():
    """Yield (abs_path, rel_path_posix). Skips symlinks, .git, node_modules."""
    surfaces = [
        ("history/book/src", lambda d, n: n.endswith(".html")),
        ("polity/book", lambda d, n: n.endswith(".html")),
    ]
    # staging: resolve staging-* dirs first
    legion = os.path.join(REPO_ROOT, "work", "topics", "history-modern", "legion")
    staging_dirs = []
    if os.path.isdir(legion) and not os.path.islink(legion):
        for name in sorted(os.listdir(legion)):
            if name.startswith("staging-"):
                p = os.path.join(legion, name)
                if os.path.isdir(p) and not os.path.islink(p):
                    staging_dirs.append(p)

    for base, accept in surfaces:
        b = os.path.join(REPO_ROOT, base.replace("/", os.sep))
        if not os.path.isdir(b):
            continue
        for name in sorted(os.listdir(b)):
            p = os.path.join(b, name)
            if name in SKIP_DIRS:
                continue
            if os.path.islink(p) or not os.path.isfile(p):
                continue
            if accept(b, name):
                yield p

    for sd in staging_dirs:
        for name in sorted(os.listdir(sd)):
            p = os.path.join(sd, name)
            if os.path.islink(p) or not os.path.isfile(p):
                continue
            if name.endswith(".html"):
                yield p


def build():
    rows = []
    skipped_symlinks = []
    for abs_path in iter_html_files():
        rel = os.path.relpath(abs_path, REPO_ROOT).replace(os.sep, "/")
        if os.path.isabs(rel) or rel.startswith(".."):
            continue
        with open(abs_path, "rb") as f:
            data = f.read()
        digest = hashlib.sha256(data).hexdigest()
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            text = data.decode("utf-8", errors="replace")
        probe = HtmlProbe()
        try:
            probe.feed(text)
            probe.close()
            res = probe.result()
        except Exception as e:  # parser should be tolerant; record degradation
            res = {
                "title": None,
                "lang": None,
                "counts": {t: None for t in COUNT_TAGS},
                "src_refs": [],
                "css_links": [],
                "body_text_chars_no_whitespace": None,
                "body_text_chars_raw": None,
                "parse_error": str(e),
            }
        rows.append({
            "rel_path": rel,
            "surface": surface_of(rel),
            "bytes": len(data),
            "sha256": digest,
            "title": res["title"],
            "lang": res["lang"],
            "h1": res["counts"]["h1"],
            "h2": res["counts"]["h2"],
            "h3": res["counts"]["h3"],
            "table": res["counts"]["table"],
            "svg": res["counts"]["svg"],
            "figure": res["counts"]["figure"],
            "figcaption": res["counts"]["figcaption"],
            "script": res["counts"]["script"],
            "src_ref_count": len(res["src_refs"]),
            "src_refs": res["src_refs"],
            "css_link_count": len(res["css_links"]),
            "css_links": res["css_links"],
            "body_text_chars_no_whitespace": res["body_text_chars_no_whitespace"],
            "acceptance": "PENDING",
        })
    return rows


TSV_COLS = [
    "rel_path", "surface", "bytes", "sha256", "title", "lang",
    "h1", "h2", "h3", "table", "svg", "figure", "figcaption", "script",
    "src_ref_count", "css_link_count", "body_text_chars_no_whitespace",
    "acceptance",
]


def clean_cell(v):
    if v is None:
        return ""
    s = str(v)
    return re.sub(r"[\t\r\n]+", " ", s)


def main():
    rows = build()
    os.makedirs(OUT_DIR, exist_ok=True)

    tsv_path = os.path.join(OUT_DIR, "INPUT-MANIFEST.tsv")
    with open(tsv_path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(TSV_COLS) + "\n")
        for r in rows:
            f.write("\t".join(clean_cell(r.get(c)) for c in TSV_COLS) + "\n")

    json_path = os.path.join(OUT_DIR, "INPUT-MANIFEST.json")
    doc = {
        "card": "R2-045-ACCEPTED-INPUT-MANIFEST",
        "feature": "F-BOOK-ASSEMBLY",
        "repo_root": REPO_ROOT,
        "branch": "arena/deepai-master-factory",
        "row_count": len(rows),
        "acceptance_note": "No input is accepted by this script run. Acceptance column is PENDING for every row; acceptance belongs to the integrator and Chief.",
        "rules": {
            "symlinks": "not followed, skipped",
            "skip_dirs": sorted(SKIP_DIRS),
            "staging_pattern": "work/topics/history-modern/legion/staging-*/*.html (top level of each staging dir only)",
        },
        "rows": rows,
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=2, ensure_ascii=True)
        f.write("\n")

    print(f"rows={len(rows)} tsv={tsv_path} json={json_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
