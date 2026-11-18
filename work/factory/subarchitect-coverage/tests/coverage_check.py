#!/usr/bin/env python3
"""Whole-book coverage checker, defined by Sub-Architect Coverage (task
factory-subarch-coverage-20261118-d1). Detects six defect classes:

1. UNSUPPORTED_CLAIM   a data-claim token with no ledger row, or a ledger
                       status outside the verified allowlist.
2. MISSING_CHAPTER     a manifest chapter id with no matching file.
3. DUPLICATE_CHAPTER   two files share a numeric chapter prefix while the
                       manifest approves only one of them.
4. BROKEN_LINK         a relative href target that does not exist.
5. VISUAL_WITHOUT_TWIN an svg with no twin element carrying both classes
                       sr-only and visual-twin, under the canonical
                       ADJACENCY contract (lead decision 2026-11-18):
                       valid if the twin is inside the same figure that
                       contains the svg, or is the immediately following
                       sibling after the closing figure tag or the
                       closing svg tag. Never a file-wide string search.
6. NO_REVIEW           no review record has a Target line naming the
                       exact filename or stem (QA-D1 fix 2026-11-18).

Usage:
  python coverage_check.py <fixture_root>
  fixture_root layout: manifest.tsv, pages/*.html, claims/claims.tsv,
  reviews/*.md

Exit 0 = no findings. Exit 1 = findings. Findings print as TSV.
This tool reports coverage. It never approves. Coverage is not approval.
"""
import csv
import re
import sys
from pathlib import Path

VERIFIED_ALLOWLIST = {
    "SOURCE_VERIFIED",
    "PRIMARY_VERIFIED",
    "TEXTBOOK_VERIFIED",
}

TWIN_CLASS_RE = (r'class="[^"]*\bsr-only\b[^"]*\bvisual-twin\b[^"]*"'
                 r'|class="[^"]*\bvisual-twin\b[^"]*\bsr-only\b[^"]*"')


def load_manifest(root):
    p = root / "manifest.tsv"
    if not p.exists():
        return []
    return list(csv.DictReader(p.open(encoding="utf-8"), delimiter="\t"))


def load_claims(root):
    claims = {}
    p = root / "claims" / "claims.tsv"
    if not p.exists():
        return claims
    for row in csv.DictReader(p.open(encoding="utf-8"), delimiter="\t"):
        claims[row["claim_id"].strip()] = row["status"].strip()
    return claims


def chapter_prefix(name):
    m = re.match(r"(\d+[a-z]?)", name)
    return m.group(1) if m else name


def find_unsupported_claims(pages, claims, findings, root=None):
    for f in sorted(pages):
        text = f.read_text(encoding="utf-8", errors="replace")
        for cid in re.findall(r'data-claim="([^"]+)"', text):
            status = claims.get(cid)
            if status is None:
                findings.append((f.name, "UNSUPPORTED_CLAIM",
                                 cid + ": no claims ledger row"))
            elif status not in VERIFIED_ALLOWLIST:
                findings.append((f.name, "UNSUPPORTED_CLAIM",
                                 cid + ": status " + status))


def find_missing_chapters(manifest, pages, findings):
    names = {p.name for p in pages}
    for row in manifest:
        want = row["filename"].strip()
        if want and want not in names:
            findings.append(("manifest", "MISSING_CHAPTER",
                             row["chapter_id"] + ": " + want))


def find_duplicate_chapters(manifest, pages, findings):
    approved = {r["filename"].strip() for r in manifest}
    groups = {}
    for p in pages:
        groups.setdefault(chapter_prefix(p.name), []).append(p)
    for prefix, files in sorted(groups.items()):
        if len(files) > 1:
            unapproved = [f.name for f in files if f.name not in approved]
            if unapproved:
                findings.append(("dir", "DUPLICATE_CHAPTER",
                                 prefix + ": approved family has extra files "
                                 + ", ".join(sorted(unapproved))))


def find_broken_links(pages, findings):
    for f in sorted(pages):
        text = f.read_text(encoding="utf-8", errors="replace")
        for href in re.findall(r'href="([^"]+)"', text):
            if href.startswith(("http:", "https:", "mailto:", "#", "data:")):
                continue
            target = href.split("#")[0]
            if not target:
                continue
            if not (f.parent / target).exists():
                findings.append((f.name, "BROKEN_LINK", href))


def find_visuals_without_twin(pages, findings):
    for f in sorted(pages):
        text = f.read_text(encoding="utf-8", errors="replace")
        svgs = list(re.finditer(r"<svg\b.*?</svg>", text, re.S | re.I))
        if not svgs:
            continue
        unpaired = 0
        placements = []
        for m in svgs:
            placement = None
            fig_open = text.rfind("<figure", 0, m.start())
            fig_close = text.find("</figure>", m.end())
            if fig_open != -1 and fig_close != -1:
                if re.search(TWIN_CLASS_RE, text[fig_open:fig_close]):
                    placement = "IN_FIGURE"
            if placement is None:
                tail = text[m.end():m.end() + 800]
                if re.search(r"\s*</figure>\s*<[^>]*?" + TWIN_CLASS_RE, tail):
                    placement = "SIBLING_AFTER_FIGURE"
                elif re.search(r"\s*<[^>]*?" + TWIN_CLASS_RE, tail):
                    placement = "SIBLING_AFTER_SVG"
            if placement is None:
                unpaired += 1
            else:
                placements.append(placement)
        if unpaired:
            findings.append((f.name, "VISUAL_WITHOUT_TWIN",
                             str(unpaired) + " of " + str(len(svgs))
                             + " svg have no twin in-figure or as immediate"
                             " following sibling (adjacency contract)."
                             " Paired placements: "
                             + (",".join(sorted(set(placements))) or "none")))


def find_chapters_without_review(pages, reviews, findings):
    targets = set()
    for r in sorted(reviews):
        for line in r.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if line.startswith("Target:"):
                for tok in re.split(r"[ ,;]+", line[len("Target:"):]):
                    if tok:
                        targets.add(tok)
    for p in sorted(pages):
        if p.name not in targets and p.stem not in targets:
            findings.append((p.name, "NO_REVIEW",
                             "no review Target line names this exact file"))


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    root = Path(argv[1])
    pages = list((root / "pages").glob("*.html"))
    manifest = load_manifest(root)
    claims = load_claims(root)
    reviews = list((root / "reviews").glob("*.md"))
    findings = []
    find_unsupported_claims(pages, claims, findings)
    find_missing_chapters(manifest, pages, findings)
    find_duplicate_chapters(manifest, pages, findings)
    find_broken_links(pages, findings)
    find_visuals_without_twin(pages, findings)
    find_chapters_without_review(pages, reviews, findings)
    print("file\tdefect\tdetail")
    for x in findings:
        print("\t".join(x))
    print("TOTAL\t" + str(len(findings)))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
