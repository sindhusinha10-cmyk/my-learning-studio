import re, os, json, hashlib, sys
from html.parser import HTMLParser

ROOT = r"F:/Code by Akshat/mppsc deepai"

surfaces = []
for p in sorted(os.listdir(os.path.join(ROOT, "history/book/src"))):
    if p.endswith(".html"):
        surfaces.append(os.path.join(ROOT, "history/book/src", p))
surfaces.append(os.path.join(ROOT, "work/topics/history-modern/legion/staging-h20/h20-staging.html"))
surfaces.append(os.path.join(ROOT, "work/topics/history-modern/legion/staging-h21/h21-staging.html"))
for p in sorted(os.listdir(os.path.join(ROOT, "polity/book"))):
    if p.endswith(".html"):
        surfaces.append(os.path.join(ROOT, "polity/book", p))

class RefParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []      # (kind, target, lineno, attrs)
        self.figcaptions = []
        self.in_figcaption = 0
        self.cur_caption = None
        self.styles = []    # inline style text
        self.in_style = 0
        self.link_css = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        ln = self.getpos()[0]
        if tag == "img":
            for k in ("src",):
                if k in d: self.refs.append(("img", d[k], ln, d))
            if "poster" in d: self.refs.append(("video-poster", d["poster"], ln, d))
        elif tag == "use":
            for k in ("href", "xlink:href"):
                if k in d: self.refs.append(("svg-use", d[k], ln, d))
        elif tag == "link" and d.get("rel", "").lower() == "stylesheet":
            if "href" in d:
                self.refs.append(("css-link", d["href"], ln, d))
                self.link_css.append(d["href"])
        elif tag in ("object", "embed"):
            for k in ("data", "src"):
                if k in d: self.refs.append((tag, d[k], ln, d))
        elif tag in ("video", "audio", "source"):
            for k in ("src",):
                if k in d: self.refs.append((tag, d[k], ln, d))
            if "poster" in d: self.refs.append(("poster", d["poster"], ln, d))
        elif tag == "style":
            self.in_style += 1
        elif tag == "figcaption":
            self.in_figcaption += 1
            self.cur_caption = {"line": ln, "text": ""}

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = max(0, self.in_style - 1)
        elif tag == "figcaption" and self.in_figcaption:
            self.in_figcaption -= 1
            if self.cur_caption and self.cur_caption["text"].strip():
                self.figcaptions.append(self.cur_caption)
            self.cur_caption = None

    def handle_data(self, data):
        if self.in_style:
            self.styles.append(data)
        if self.in_figcaption and self.cur_caption is not None:
            self.cur_caption["text"] += data

def line_of(fname, needle):
    try:
        with open(fname, encoding="utf-8", errors="replace") as f:
            for i, line in enumerate(f, 1):
                if needle in line:
                    return i
    except Exception:
        pass
    return None

out = []
figcaps = []
cssfiles_checked = set()

def harvest_css(path_or_text, source_label, base_dir, is_file):
    texts = []
    if is_file:
        real = os.path.normpath(os.path.join(base_dir, path_or_text)) if not os.path.isabs(path_or_text) else path_or_text
        if os.path.isfile(real):
            try:
                with open(real, encoding="utf-8", errors="replace") as f:
                    texts = f.read().split("\n")
                for i, t in enumerate(texts, 1):
                    for m in re.finditer(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", t):
                        out.append({"kind": "css-url", "target": m.group(1), "line": i, "htmlfile": real.replace("\\", "/"), "via": source_label})
                    for m in re.finditer(r"@font-face[^}]*}", t, re.S):
                        pass
            except Exception as e:
                print("ERR", real, e, file=sys.stderr)
        return
    else:
        joined = path_or_text
        for i, t in enumerate(joined.split("\n"), 1):
            for m in re.finditer(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", t):
                out.append({"kind": "css-url-inline", "target": m.group(1), "line": None, "htmlfile": source_label, "via": "inline-style"})

for s in surfaces:
    sname = s.replace("\\", "/")
    base = os.path.dirname(s)
    with open(s, encoding="utf-8", errors="replace") as f:
        html = f.read()
    rp = RefParser()
    rp.feed(html)
    for kind, target, ln, d in rp.refs:
        out.append({"kind": kind, "target": target, "line": ln, "htmlfile": sname, "via": "html"})
    for idx, chunk in enumerate(rp.styles):
        for m in re.finditer(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", chunk):
            ln2 = line_of(s, "url(") # approximate; better search target
            lnt = line_of(s, m.group(1)) or 0
            out.append({"kind": "css-url-inline", "target": m.group(1), "line": lnt, "htmlfile": sname, "via": "inline-style"})
    for cap in rp.figcaptions:
        figcaps.append({"file": sname, "line": cap["line"], "text": re.sub(r"\s+", " ", cap["text"]).strip()})

# linked CSS files (resolve relative local)
for rec in list(out):
    if rec["kind"] == "css-link" and not re.match(r"^(https?:|data:|//)", rec["target"]):
        htmlf = rec["htmlfile"]
        base = os.path.dirname(htmlf)
        css_abs = os.path.normpath(os.path.join(ROOT, base, rec["target"])).replace("\\", "/")
        if css_abs not in cssfiles_checked:
            cssfiles_checked.add(css_abs)
            harvest_css(os.path.relpath(css_abs, base), htmlf, base, True)

print(json.dumps({"refs": out, "figcaptions": figcaps}, indent=1, ensure_ascii=False))
