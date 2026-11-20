import fitz, json, sys, hashlib, os

PDF = r"F:/Code by Akshat/mppsc deepai/work/features/F-ACCESSIBLE-RELEASE/print/h20-print.pdf"
doc = fitz.open(PDF)
MARGIN = 36.0  # 0.5 inch: Chrome default printable area starts at margins; text outside this band vs page box
rows = []
details = []
prev_last_block = None
for i, page in enumerate(doc):
    pw, ph = page.rect.width, page.rect.height
    text = page.get_text("text")
    nchars = len(text.strip())
    words = page.get_text("words")
    images = page.get_images(full=True)
    drawings = page.get_drawings()
    # clipping / overflow signals: words crossing the 0.5in margin band from any edge
    left_viol = sum(1 for w in words if w[0] < MARGIN - 1)
    right_viol = sum(1 for w in words if w[2] > pw - MARGIN + 1)
    top_viol = sum(1 for w in words if w[1] < MARGIN - 1)
    bot_viol = sum(1 for w in words if w[3] > ph - MARGIN + 1)
    # vector-drawing density (SVG figure pages have many paths)
    vec = len(drawings)
    # page continuity: does page end mid-line near bottom and next page start at very top?
    blocks = page.get_text("blocks")
    blocks = [b for b in blocks if b[4].strip()]
    last_y = max((b[3] for b in blocks), default=0)
    first_y = min((b[1] for b in blocks), default=ph)
    # text cut at page bottom: last text line baseline within 2pt of bottom text area edge
    bottom_cut = last_y > ph - 40
    first_at_top = first_y < 50
    risk = []
    if left_viol or right_viol or top_viol or bot_viol:
        risk.append(f"margin_viol L{left_viol}/R{right_viol}/T{top_viol}/B{bot_viol}")
    if vec > 60:
        risk.append("figure_page")
    if len(images) > 0:
        risk.append(f"images={len(images)}")
    rows.append({
        "page": i + 1, "w": round(pw, 1), "h": round(ph, 1),
        "chars": nchars, "imgs": len(images), "vectors": vec,
        "margin_words": left_viol + right_viol + top_viol + bot_viol,
        "last_y": round(last_y, 1), "first_y": round(first_y, 1),
        "risk": ";".join(risk) or "-",
    })

# continuity heuristic between pages: previous page last block ends without terminal punctuation AND next page starts lowercase
cont = []
pages_blocks = []
for page in doc:
    blocks = [b for b in page.get_text("blocks") if b[4].strip()]
    blocks.sort(key=lambda b: b[1])
    pages_blocks.append(blocks)
ph_doc = doc[0].rect.height
for i in range(len(pages_blocks) - 1):
    if not pages_blocks[i] or not pages_blocks[i + 1]:
        continue
    last = pages_blocks[i][-1][4].strip()
    nxt = pages_blocks[i + 1][0][4].strip()
    last_y = pages_blocks[i][-1][3]
    first_y = pages_blocks[i + 1][0][1]
    if last_y > ph_doc - 60 and first_y < 60:
        ends_open = last and last[-1] not in ".!?:)"
        starts_cont = nxt[:1].islower() or (nxt and nxt[0] in ",;:-")
        if ends_open and starts_cont:
            cont.append({"break": f"p{i+1}->p{i+2}", "tail": last[-60:], "head": nxt[:60]})

out = {"page_count": doc.page_count, "pages": rows, "sentence_breaks": cont}
print(json.dumps(out, ensure_ascii=False, indent=1))
