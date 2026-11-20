#!/usr/bin/env python3
"""static_a11y_check.py : stdlib-only static a11y prober for print-safe HTML chapters.

Usage: python static_a11y_check.py PATH_TO_HTML [PATH_TO_HTML ...]

Reads actual file bytes. Reports structure counts and heuristic a11y signals.
No network, no third-party packages. Heuristic regex parsing, not a full DOM,
so results must be read together with the raw evidence lines it prints.
"""
import hashlib
import re
import sys


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def read_text(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    for enc in ("utf-8", "utf-16", "latin-1"):
        try:
            return raw.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace"), "utf-8-replace"


def check(path):
    print("=" * 72)
    print("FILE:", path)
    digest = sha256_of(path)
    print("SHA256:", digest)
    s, enc = read_text(path)
    print("BYTES:", len(s.encode(enc, errors="replace")) if enc != "utf-8-replace" else len(s),
          "DECODED_WITH:", enc)

    m = re.search(r'<html[^>]*\blang\s*=\s*["\']([^"\']*)["\']', s, re.I)
    print("HTML_LANG:", m.group(1) if m else "MISSING")

    # Headings: open tags only, level digit immediately followed by space or >
    heads = [int(x) for x in re.findall(r'<h([1-6])(?=[\s>/])', s)]
    print("HEADING_COUNT:", len(heads))
    print("HEADING_LEVEL_SEQUENCE:", ",".join(str(h) for h in heads))
    jumps = []
    for i in range(1, len(heads)):
        if heads[i] - heads[i - 1] > 1:
            jumps.append((i, heads[i - 1], heads[i]))
    print("HEADING_LEVEL_JUMPS:", len(jumps), jumps if jumps else "")
    print("FIRST_HEADING_IS_H1:", bool(heads) and heads[0] == 1)

    # Landmarks
    print("LANDMARKS:")
    for tag in ("main", "nav", "header", "footer", "aside"):
        print("  element <%s>: %d" % (tag, len(re.findall(r'<%s(?=[\s>])' % tag, s, re.I))))
    roles = re.findall(r'\brole\s*=\s*["\']([^"\']+)["\']', s, re.I)
    landmark_roles = ("main", "navigation", "banner", "contentinfo", "complementary",
                      "region", "search", "form")
    print("  role attribute values seen:", sorted(set(roles)) if roles else "none")
    print("  landmark role= count:", sum(1 for r in roles if r.lower() in landmark_roles))

    # Focus order and focusable inventory
    tabvals = re.findall(r'\btabindex\s*=\s*["\']?\s*(-?\d+)', s, re.I)
    positive = [v for v in tabvals if int(v) > 0]
    print("TABINDEX_TOTAL_ATTRS:", len(tabvals))
    print("TABINDEX_POSITIVE_COUNT:", len(positive), positive if positive else "")
    focusable = 0
    for pat in (r'<a(?=[\s>])[^>]*\bhref\s*=', r'<button(?=[\s>])', r'<input(?=[\s>])',
                r'<select(?=[\s>])', r'<textarea(?=[\s>])', r'<iframe(?=[\s>])',
                r'<object(?=[\s>])'):
        focusable += len(re.findall(pat, s, re.I))
    print("FOCUSABLE_ELEMENTS_TOTAL (a[href]/button/input/select/textarea/iframe/object):", focusable)

    # Images
    imgs = re.findall(r'<img(?=[\s>])[^>]*>', s, re.I)
    noalt = [t for t in imgs if not re.search(r'\balt\s*=', t, re.I)]
    print("IMG_TOTAL:", len(imgs), " IMG_WITHOUT_ALT:", len(noalt))

    # SVG accessible naming
    svgs = re.findall(r'<svg(?=[\s>])', s, re.I)
    svg_tags = re.findall(r'<svg(?=[\s>])[^>]*>', s, re.I)
    print("SVG_TOTAL:", len(svgs))
    missing = 0
    for i, tag in enumerate(svg_tags):
        has_role = bool(re.search(r'\brole\s*=', tag, re.I))
        has_labelled = bool(re.search(r'\baria-label(ledby)?\s*=', tag, re.I))
        # look at the first 600 chars inside this svg for title/desc
        start = s.find(tag)
        inner = s[start:start + len(tag) + 600] if start >= 0 else ""
        has_title = bool(re.search(r'<title(?=[\s>])', inner, re.I))
        has_desc = bool(re.search(r'<desc(?=[\s>])', inner, re.I))
        ok = has_role or has_labelled or has_title or has_desc
        if not ok:
            missing += 1
        print("  svg[%d] role=%s aria-label/labelledby=%s title_near=%s desc_near=%s -> %s"
              % (i, has_role, has_labelled, has_title, has_desc,
                 "named" if ok else "NO ACCESSIBLE NAME SIGNAL"))
    print("SVG_MISSING_NAME_SIGNALS:", missing)
    print("TITLE_TAGS_TOTAL_DOCUMENT (includes head title):", len(re.findall(r'<title(?=[\s>])', s, re.I)),
          " DESC_TAGS_TOTAL:", len(re.findall(r'<desc(?=[\s>])', s, re.I)))

    # Tables
    tables = re.findall(r'<table(?=[\s>]).*?</table>', s, re.I | re.S)
    print("TABLE_TOTAL:", len(tables))
    nocap = [i for i, t in enumerate(tables) if not re.search(r'<caption(?=[\s>])', t, re.I)]
    print("TABLES_WITHOUT_CAPTION:", len(nocap), "indexes:", nocap)
    th_tags = re.findall(r'<th(?=[\s>])[^>]*>', s, re.I)
    th_noscope = [t for t in th_tags if not re.search(r'\bscope\s*=', t, re.I)]
    print("TH_TOTAL:", len(th_tags), " TH_WITHOUT_SCOPE:", len(th_noscope))
    for t in th_noscope[:10]:
        print("   th missing scope:", t[:100])
    print("THEAD_TOTAL:", len(re.findall(r'<thead(?=[\s>])', s, re.I)),
          " SCOPE_ATTR_TOTAL:", len(re.findall(r'\bscope\s*=', s, re.I)))

    # Text twin blocks: both class forms
    twin_classes = re.findall(r'\bclass\s*=\s*["\']([^"\']*twin[^"\']*)["\']', s, re.I)
    sr_classes = re.findall(r'\bclass\s*=\s*["\']([^"\']*sr-only[^"\']*)["\']', s, re.I)
    print("TWIN_CLASS_ELEMENTS (class contains 'twin'):", len(twin_classes),
          sorted(set(twin_classes)) if twin_classes else "")
    print("SR_ONLY_CLASS_ELEMENTS (class contains 'sr-only'):", len(sr_classes),
          sorted(set(sr_classes)) if sr_classes else "")
    print("SR_ONLY_DEFINED_IN_CSS:", bool(re.search(r'\.sr-only\s*\{', s)))
    print("SR_ONLY_CSS_BUT_NO_ELEMENT:",
          bool(re.search(r'\.sr-only\s*\{', s)) and len(sr_classes) == 0)

    # Scripting
    scripts = re.findall(r'<script(?=[\s>])', s, re.I)
    handlers = re.findall(r'\son[a-z]+\s*=', s, re.I)
    print("SCRIPT_TAGS:", len(scripts), " INLINE_ON_HANDLERS:", len(handlers))

    # Print CSS
    print("MEDIA_PRINT_BLOCKS:", len(re.findall(r'@media\s+print', s, re.I)))
    for prop in ("break-after", "break-inside", "break-before",
                 "page-break-after", "page-break-inside", "page-break-before"):
        n = len(re.findall(re.escape(prop) + r"\s*:", s))
        if n:
            print("  print/ pagination prop %s: %d" % (prop, n))
    print()


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    for p in sys.argv[1:]:
        check(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
