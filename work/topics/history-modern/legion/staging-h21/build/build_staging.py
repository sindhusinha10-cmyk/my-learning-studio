#!/usr/bin/env python
"""Build the staging H20 chapter HTML from the lane draft fragments.

Deterministic, no dependencies. Reads drafts in lane order, converts the subset of
markdown the lanes use (h2 with [SECTION-ID], h3, h4, paragraphs, bullet lists,
pipe tables, blockquote callouts), strips claim markers into an audit sidecar,
and wraps the result in the sibling chapter skeleton (styles from 16/17 plus the
18/19 station conventions). No JavaScript. Print safe.
"""
import os
import re
import sys
import json
import html as htmllib

STAGING = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRAFTS = os.path.join(STAGING, "drafts")
OUT = os.path.join(STAGING, "h21-staging.html")
LEDGER = os.path.join(STAGING, "H21-CLAIM-COVERAGE.tsv")
AUDIT = os.path.join(STAGING, "BUILD-CLAIM-AUDIT.json")

LANE_ORDER = [
    "lane-1-founding-and-bengal.md",
    "lane-2-abroad-ghadar-and-law.md",
    "lane-3-party-and-doctrine.md",
    "lane-4-chittagong-mp-and-method.md",
]

MARKER_RE = re.compile(r"\[([NM]-\d{3})\]")
SECTION_RE = re.compile(r"^##\s*\[([A-Z0-9-]+)\]\s*(.+)$")

CSS = """
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Serif", Georgia, "Times New Roman", serif; color: #1F2937; line-height: 1.62; margin: 0; padding: 0; background: #FFFFFF; font-size: 16px; }
.container { max-width: 760px; margin: 0 auto; padding: 28px 20px 40px; }
header { border-bottom: 3px solid #854D0E; padding-bottom: 14px; margin-bottom: 22px; }
.kicker { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 0.74rem; letter-spacing: 0.14em; text-transform: uppercase; color: #6B7280; margin: 0 0 8px; }
h1 { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 1.55rem; color: #854D0E; margin: 0 0 10px; line-height: 1.25; }
.meta-strip { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 0.78rem; color: #4B5563; margin: 0; }
.meta-strip span { display: inline-block; margin-right: 14px; }
h2 { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 1.2rem; color: #854D0E; margin: 30px 0 12px; padding-left: 12px; border-left: 5px solid #854D0E; break-after: avoid; page-break-after: avoid; }
h3 { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 1.02rem; color: #374151; margin: 20px 0 8px; break-after: avoid; page-break-after: avoid; }
h4 { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 0.94rem; color: #4B5563; margin: 16px 0 6px; break-after: avoid; page-break-after: avoid; }
p { margin: 0 0 12px; text-align: justify; hyphens: auto; }
ul, ol { margin: 0 0 14px 0; padding-left: 22px; }
li { margin-bottom: 6px; }
strong { color: #111827; }
.section { margin-bottom: 26px; }
.section-id { display: none; }
table { width: 100%; border-collapse: collapse; margin: 14px 0 18px; font-family: "DejaVu Sans", Arial, sans-serif; font-size: 0.82rem; break-inside: avoid; page-break-inside: avoid; }
caption { caption-side: top; text-align: left; font-size: 0.8rem; color: #4B5563; padding-bottom: 6px; font-style: italic; }
th { background: #FEF3C7; color: #78350F; text-align: left; padding: 7px 9px; border: 1px solid #E5E7EB; font-weight: 700; }
td { padding: 7px 9px; border: 1px solid #E5E7EB; vertical-align: top; }
tbody tr:nth-child(even) td { background: #FBFBFA; }
.figure { margin: 20px 0; padding: 12px; border: 1px solid #E5E7EB; border-radius: 8px; break-inside: avoid; page-break-inside: avoid; }
.figure svg { display: block; width: 100%; height: auto; }
figcaption { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 0.8rem; color: #4B5563; margin-top: 8px; }
.twin { background: #F8FAFC; border-left: 4px solid #94A3B8; padding: 10px 14px; margin: 12px 0 18px; font-size: 0.94rem; }
.twin-label { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 0.74rem; letter-spacing: 0.1em; text-transform: uppercase; color: #475569; margin-bottom: 6px; }
.note { background: #FEFCE8; border-left: 4px solid #CA8A04; padding: 10px 14px; margin: 14px 0; font-size: 0.94rem; }
.gap-register { background: #F9FAFB; border: 1px dashed #9CA3AF; padding: 14px 16px; margin-top: 30px; font-size: 0.9rem; }
.gap-register h2 { border-left-color: #6B7280; color: #374151; }
footer { margin-top: 34px; padding-top: 14px; border-top: 1px solid #E5E7EB; font-family: "DejaVu Sans", Arial, sans-serif; font-size: 0.78rem; color: #6B7280; }
.sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0; }
@media print {
  body { font-size: 10.5pt; line-height: 1.5; }
  .container { max-width: none; padding: 0; }
  h2 { break-after: avoid; page-break-after: avoid; }
  table, .figure, .twin, .note { break-inside: avoid; page-break-inside: avoid; }
  a { color: #000; text-decoration: none; }
  .gap-register { break-before: page; page-break-before: always; }
}
"""


def load_ledger():
    ids = set()
    if not os.path.exists(LEDGER):
        return ids
    with open(LEDGER, encoding="utf-8") as fh:
        for i, line in enumerate(fh):
            if i == 0:
                continue
            parts = line.split("\t")
            if parts and parts[0].strip():
                key = parts[0].strip()
                ids.add(key)
                # markers in drafts use the short form N-001 / M-001
                ids.add(key.replace("H20-", "").replace("H21-", ""))
    return ids


def inline(text):
    """Escape then apply the small inline subset: bold, italic, code."""
    out = htmllib.escape(text, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", out)
    out = re.sub(r"`([^`]+?)`", r"<code>\1</code>", out)
    return out


def strip_markers(text, used, section_id):
    for m in MARKER_RE.finditer(text):
        used.setdefault(m.group(1), set()).add(section_id)
    return MARKER_RE.sub("", text).replace("  ", " ").strip()


def convert_table(lines, used, section_id):
    rows = []
    caption = None
    for ln in lines:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    if not rows:
        return ""
    # drop a trailing claim-only column so reader copy carries no citation spam
    def is_claim_col(cells):
        # a trailing claim column is build metadata, not reader copy
        return len(cells) > 2 and cells[-1].strip().lower() in ("claim", "claims", "claim ids")
    body = []
    for cells in rows:
        if len(cells) == 1 and re.match(r"^(Table|Figure)\b", cells[0], re.I):
            caption = cells[0]
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        body.append(cells)
    if not body:
        return ""
    if is_claim_col(body[0]):
        body = [c[:-1] for c in body]
    head = body[0]
    rest = body[1:]
    out = ["<table>"]
    if caption:
        # register codes and build policy are metadata, never reader copy
        caption = re.sub(r"\s*\((?:register\s*)?T-\d+\)", "", caption)
        caption = re.sub(r"\s*\((?:register\s*)?T-\d+\s+in\s+[^)]*\)", "", caption)
        out.append("<caption>%s</caption>" % inline(strip_markers(caption, used, section_id)))
    out.append("<thead><tr>" + "".join("<th scope=\"col\">%s</th>" % inline(strip_markers(c, used, section_id)) for c in head) + "</tr></thead>")
    out.append("<tbody>")
    for r in rest:
        out.append("<tr>" + "".join("<td>%s</td>" % inline(strip_markers(c, used, section_id)) for c in r) + "</tr>")
    out.append("</tbody></table>")
    return "\n".join(out)


def load_figures():
    """Return {figure id: full <figure> block} from figures/figures.html."""
    path = os.path.join(STAGING, "figures", "figures.html")
    if not os.path.exists(path):
        return {}
    text = open(path, encoding="utf-8").read()
    found = {}
    for m in re.finditer(r'<figure class="figure" id="(fig-h21-\d+)">.*?</figure>', text, re.S):
        found[m.group(1)] = m.group(0)
    return found


# draft twin subsection heading to figure id it is replaced by
FIG_BY_TWIN = {
    "H21.1": "fig-h21-1",
    "H21.2": "fig-h21-2",
    "H21.3": "fig-h21-3",
}


LEGACY_ANCHORS = {
    "H21-FIRST": "h21-s1",
    "H21-ABROAD": "h21-s2",
    "H21-HRA": "h21-s3",
    "H21-HSRA": "h21-s4",
    "H21-CHITTAGONG": "h21-s5",
    "H20-QUIT": "h20-s6",
}

LEGACY_ANCHORS = {
    "H21-FIRST": "h21-s1",
    "H21-ABROAD": "h21-s2",
    "H21-HRA": "h21-s3",
    "H21-HSRA": "h21-s4",
    "H21-CHITTAGONG": "h21-s5",
    "H20-QUIT": "h20-s6",
}

META_BLOCK_TITLES = ("claims footer", "build-time gap block", "gap register", "build-time notes")


def convert_section(section_id, heading, body_lines, used, figures=None, notes=None):
    figures = figures or {}
    notes = notes if notes is not None else []
    legacy = LEGACY_ANCHORS.get(section_id)
    out = ['<section class="section" id="%s">' % section_id.lower()]
    if legacy:
        out.append('<a id="%s" class="legacy-anchor"></a>' % legacy)
    out.append('<span class="section-id">%s</span>' % section_id)
    out.append("<h2>%s</h2>" % inline(strip_markers(heading, used, section_id)))
    i = 0
    para = []

    def flush():
        if para:
            text = " ".join(para).strip()
            if text:
                cls = ' class="twin"' if text.startswith("RELATIONSHIP:") else ""
                out.append("<p%s>%s</p>" % (cls, inline(strip_markers(text, used, section_id))))
            para.clear()

    while i < len(body_lines):
        ln = body_lines[i]
        s = ln.rstrip()
        if not s.strip():
            flush()
            i += 1
            continue
        if s.startswith("|"):
            flush()
            tbl = []
            while i < len(body_lines) and body_lines[i].strip().startswith("|"):
                tbl.append(body_lines[i])
                i += 1
            out.append(convert_table(tbl, used, section_id))
            continue
        if s.startswith("#### "):
            flush()
            title = strip_markers(s[5:], used, section_id)
            m_fig = re.match(r"^Figure\s+(H21\.\d)", title, re.I)
            if m_fig:
                fid = FIG_BY_TWIN.get(m_fig.group(1))
                if fid and fid in figures:
                    # the figure block carries its own richer text twin, so the
                    # draft twin subsection is replaced rather than duplicated
                    out.append(figures[fid])
                    i += 1
                    while i < len(body_lines) and not re.match(r"^#{3,4}\s", body_lines[i]):
                        i += 1
                    continue
            out.append("<h4>%s</h4>" % inline(title))
            i += 1
            continue
        if s.startswith("### "):
            flush()
            title = strip_markers(s[4:], used, section_id)
            if title.strip().lower().startswith(META_BLOCK_TITLES):
                i += 1
                block = []
                while i < len(body_lines) and not re.match(r"^##\s", body_lines[i]):
                    block.append(body_lines[i])
                    i += 1
                notes.append("\n## %s in %s\n\n%s\n" % (title, section_id, "\n".join(block).strip()))
                continue
            out.append("<h3>%s</h3>" % inline(title))
            i += 1
            continue
        m_figpara = re.match(r"^\*\*Figure\s+(H20\.\d)", s)
        if m_figpara:
            flush()
            fid = FIG_BY_TWIN.get(m_figpara.group(1))
            if fid and fid in figures:
                out.append(figures[fid])
                i += 1
                # skip the draft's own twin copy: the figure block carries a richer twin
                while i < len(body_lines) and not re.match(r"^#{3,4}\s", body_lines[i]):
                    i += 1
                continue
        m = re.match(r"^#+\s+(.*)$", s)
        if m:
            flush()
            gtitle = strip_markers(m.group(1), used, section_id)
            if gtitle.strip().lower().startswith(META_BLOCK_TITLES):
                i += 1
                block = []
                while i < len(body_lines) and not re.match(r"^#+\s", body_lines[i]):
                    block.append(body_lines[i])
                    i += 1
                notes.append(chr(10).join(["", "## %s in %s" % (gtitle, section_id), "", "%s" % chr(10).join(block).strip()]))
                continue
            out.append("<h3>%s</h3>" % inline(gtitle))
            i += 1
            continue
        if re.match(r"^[-*]\s+", s):
            flush()
            items = []
            while i < len(body_lines) and re.match(r"^\s*[-*]\s+", body_lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", body_lines[i]))
                i += 1
            out.append("<ul>" + "".join("<li>%s</li>" % inline(strip_markers(it, used, section_id)) for it in items) + "</ul>")
            continue
        if re.match(r"^\d+\.\s+", s):
            flush()
            items = []
            while i < len(body_lines) and re.match(r"^\s*\d+\.\s+", body_lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", body_lines[i]))
                i += 1
            out.append("<ol>" + "".join("<li>%s</li>" % inline(strip_markers(it, used, section_id)) for it in items) + "</ol>")
            continue
        if s.startswith(">"):
            flush()
            out.append('<div class="note">%s</div>' % inline(strip_markers(s.lstrip("> "), used, section_id)))
            i += 1
            continue
        if s.startswith("<!--"):
            i += 1
            continue
        para.append(s)
        i += 1
    flush()
    out.append("</section>")
    return "\n".join(out)


def main():
    used = {}
    figures = load_figures()
    sections = []
    missing = []
    for name in LANE_ORDER:
        path = os.path.join(DRAFTS, name)
        if not os.path.exists(path):
            missing.append(name)
            continue
        text = open(path, encoding="utf-8").read()
        lines = text.splitlines()
        cur_id = None
        cur_head = None
        buf = []
        for ln in lines:
            m = SECTION_RE.match(ln)
            if m:
                if cur_id:
                    sections.append((cur_id, cur_head, buf))
                cur_id, cur_head = m.group(1), m.group(2)
                buf = []
            elif cur_id:
                buf.append(ln)
        if cur_id:
            sections.append((cur_id, cur_head, buf))

    notes = []
    body = "\n".join(convert_section(sid, head, buf, used, figures, notes) for sid, head, buf in sections)

    notes_path = os.path.join(STAGING, "BUILD-NOTES.md")
    with open(notes_path, "w", encoding="utf-8") as fh:
        fh.write("# H20 build-time notes\n\n")
        fh.write("These blocks are build metadata: claim footers, gap blocks and the unverified-lead ")
        fh.write("register. They are kept out of reader copy and out of the printed chapter, and are ")
        fh.write("preserved here for reviewers and future researchers.\n\n")
        fh.write("\n".join(notes))

    # FIG H21.3 is owned by the Madhya Pradesh section
    if "fig-h21-3" in figures and 'id="h21-mp"' in body:
        fig3 = figures["fig-h21-3"]
        marker = '<section class="section" id="h21-mp">'
        start = body.find(marker)
        if start != -1:
            anchor = body.find("</section>", start)
            body = body[:anchor] + "\n" + fig3 + "\n" + body[anchor:]
    ledger = load_ledger()
    unknown = sorted(k for k in used if ledger and k not in ledger)

    doc = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H21 Revolutionary Movements and Their Ideas (staging)</title>
<style>%s</style>
</head>
<body>
<div class="container">
<header>
<p class="kicker">History of India and Madhya Pradesh, Volume 2, Module H21</p>
<h1>Revolutionary Movements and Their Ideas, 1897-1934</h1>
<p class="meta-strip"><span>Staging build, Stream B (Legion)</span><span>Movement boundary 1897 to 1934</span><span>Aftermath to 1947 in named rows</span><span>Print safe, no scripts</span></p>
</header>
%s
<footer>
<p>Staged chapter for review. Sources, locators and confidence flags are held in the claim ledger, not in reader copy. Coverage lines and unverified leads are recorded in the gap register. This build carries no scripts and no interaction.</p>
</footer>
</div>
</body>
</html>
""" % (CSS, body)
    open(OUT, "w", encoding="utf-8").write(doc)

    audit = {
        "output": os.path.relpath(OUT, STAGING).replace("\\", "/"),
        "bytes": len(doc),
        "sections": [{"id": s[0], "heading": s[1], "lines": len(s[2])} for s in sections],
        "lanesMissing": missing,
        "claimsUsed": {k: sorted(v) for k, v in sorted(used.items())},
        "claimsUsedCount": len(used),
        "claimsUnknownToLedger": unknown,
        "figuresSpliced": sorted(figures.keys()),
        "buildNotesBlocks": len(notes),
        "buildNotesFile": "BUILD-NOTES.md",
        "ledgerRows": len(ledger),
    }
    json.dump(audit, open(AUDIT, "w", encoding="utf-8"), indent=2)
    print("sections:", len(sections))
    print("missing lanes:", missing)
    print("claims used:", len(used), "unknown:", unknown)
    print("wrote:", OUT, len(doc), "bytes")


if __name__ == "__main__":
    main()
