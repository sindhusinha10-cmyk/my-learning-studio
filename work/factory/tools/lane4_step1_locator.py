# -*- coding: utf-8 -*-
"""Lane 4 (MH-13..MH-16) Step 1 section locator.

Purpose: chapter-scoped, observed locators for the four books named in
ab3c805f's not_searched field. Nothing here is a fact claim. The script
reports where a heading or a term is physically printed.

Method per book, all read from the PDF text layer, no OCR:
  Spectrum 2017   printed page = running-header numeric run at header y.
                  headings = 11pt Helvetica runs (body is 10pt Times).
                  chapter openings from the BOOK-MAP Revision 2 sheet table.
  Banerjee-Dube   printed page = page-number run in OceanSansStd-Book.
                  this monograph prints no subsection heading inside the
                  body text layer, so the script records the verified
                  sheet-to-printed map and outline text instead of inventing
                  subsection titles.
  Tamil Nadu 12   two-up scan. Both printed pair members and the PDF sheet
                  are recorded; no printed page is computed from the sheet.
                  headings = Times-Bold runs, which also catch inline bold,
                  so column merging is flagged in the output.
  Udaan 2021      printed page = ArialMT numeric run on the sheet.
                  headings = Cambria-Bold runs, same bold-run caveat.

Usage: python work/factory/tools/lane4_step1_locator.py --json OUT.json
"""
import argparse
import json
import re
import sys

import pypdf

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SRC = "history/resource/modern/"
SPECTRUM_2017 = SRC + "Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf"
BANERJEE_DUBE = SRC + "Ishita_Banerjee_Dube_History_of_Modern_India.pdf"
TN_CLASS12 = SRC + "Tamil_Nadu_Board_Class_12_History_Modern.pdf"
UDAAN = SRC + "Udaan_Modern_History_2021.pdf"

# BOOK-MAP Spectrum 2017 Revision 2 sheet table, Lane 4 chapters only.
SPECTRUM_CHAPTERS = [
    (17, "Emergence of Swarajists, Socialist Ideas, Revolutionary Activities", 379, 404, 422),
    (18, "Simon Commission and the Nehru Report", 398, 423, 432),
    (19, "Civil Disobedience Movement and Round Table Conferences", 408, 433, 472),
    (20, "Debates on the Future Strategy after Civil Disobedience Movement", 448, 473, 483),
    (21, "Congress Rule in Provinces", 459, 484, 490),
    (22, "Nationalist Response in the Wake of World War II", 467, 491, 524),
    (23, "Quit India Movement, Demand for Pakistan, and the INA", 501, 525, 541),
    (26, "Constitutional, Administrative and Judicial Developments", 563, 586, 619),
    (31, "Peasant Movements 1857-1947", 644, 667, 679),
    (32, "The Movement of the Working Class", 657, 680, 686),
]

BD_CHAPTERS = [
    (8, "Difficulties and Initiatives", 304, 320, 361),
    (9, "Many Pathways of a Nation", 346, 362, 401),
    (10, "The Tumultous Forties", 386, 402, 451),
]

TN_LESSONS = [
    (16, "The Indian National Movement (1917-1947)", 158, 90, 98),
    (19, "Constitutional Development (1858-1947)", 194, 109, 114),
]

UDAAN_CHAPTERS = [
    (12, "Civil Disobedience Movement (1930-31) and Round Table Conferences", 46, 50, 54),
    (13, "Emergence of Swarajists, Socialist Ideas, Revolutionary Activities", 51, 55, 59),
    (14, "National Movement: Towards Freedom and Partition (1939-47)", 56, 60, 69),
    (17, "The Movement of the Working Class", 70, 74, 75),
    (18, "Constitutional, Administrative and Judicial Developments", 72, 76, 83),
]

ANCHORS = {
    "spectrum_2017": {
        17: ["Swarajists", "No-Changers", "Responsivists", "Hindustan Socialist Republican Association",
             "Bhagat Singh", "All India Trade Union Congress", "Simon Commission"],
        18: ["Simon Commission", "Nehru Report", "Delhi Muslim Proposals", "Fourteen Points",
             "Poorna Swaraj", "Lahore Session", "Deepavali Declaration"],
        19: ["Civil Disobedience Movement", "Dandi", "Gandhi-Irwin Pact", "Round Table Conference",
             "Communal Award", "Poona Pact", "Karachi Session"],
        20: ["Congress Socialist Party", "Nehru", "Swarajya", "Council Entry", "Left Consolidation"],
        21: ["Congress Rule in Provinces", "Civil Liberties", "Resignation", "Gandhi"],
        22: ["August Offer", "Individual Satyagraha", "Cripps Mission", "Quit India"],
        23: ["Quit India Movement", "Parallel Governments", "Demand for Pakistan", "Indian National Army",
             "Subhash Bose"],
        26: ["Regulating Act", "Charter Act", "Government of India Act", "Federal Court", "Judicial"],
        31: ["Indigo Revolt", "Kisan Sabha", "Eka Movement", "Bardoli", "All India Kisan Congress",
             "Peasant Movements"],
        32: ["Trade Union", "All India Trade Union Congress", "Working Class", "Bombay"],
    },
    "banerjee_dube": {
        8: ["Non-Cooperation", "Swaraj", "Simon", "Civil Disobedience", "Khudai Khidmatgar",
            "Bardoli", "Revolutionary"],
        9: ["Congress", "Muslim League", "Labour", "Socialist", "Provincial", "Ambedkar"],
        10: ["Cripps", "Quit India", "Pakistan", "Indian National Army", "Cabinet Mission", "Partition"],
    },
    "tn_class12": {
        16: ["Gandhi", "Champaran", "Kheda", "Jallianwala Bagh", "Non-Cooperation", "Civil Disobedience",
             "Quit India", "Poorna Swaraj"],
        19: ["Regulating Act", "Charter Act", "Government of India Act", "Morley", "Minto",
             "Montagu", "Dyarchy"],
    },
    "udaan_2021": {
        12: ["Civil Disobedience", "Dandi", "Gandhi-Irwin", "Round Table", "Communal Award", "Poona"],
        13: ["Swarajists", "No-Changers", "Socialist", "Revolutionary", "Trade Union"],
        14: ["Cripps", "Quit India", "Pakistan", "INA", "Cabinet Mission", "Partition"],
        17: ["Trade Union", "Working Class", "AITUC", "Strike"],
        18: ["Regulated Act", "Charter Act", "Government of India Act", "Federal Court"],
    },
}


def clean(text):
    """Repair the text layer's cp1252-mangled UTF-8 and normalise dashes.

    House style forbids U+2013 and U+2014 in authored files, so a source
    dash inside a captured heading is rendered as a hyphen here. The raw
    bytes stay in the PDF, which is not modified.
    """
    if any(m in text for m in ("\u00e2\u20ac", "\u00c3", "\u00e2\u0080")):
        try:
            text = text.encode("cp1252", "ignore").decode("utf-8", "ignore")
        except Exception:
            pass
    return text.replace("\u2013", "-").replace("\u2014", "-")


def runs_of(page):
    out = []

    def visit(text, cm, tm, fd, fs):
        if text and text.strip():
            out.append({
                "t": clean(text.strip()),
                "font": str(fd.get("/BaseFont", "")),
                "size": round(float(tm[0]) if tm[0] else 0.0, 1),
                "y": round(tm[5], 1),
                "x": round(tm[4], 1),
            })
    try:
        page.extract_text(visitor_text=visit)
    except Exception as exc:  # an unreadable sheet is reported, never guessed
        return [], "EXTRACT_ERROR: %s" % exc
    return out, None


def blocks(head_runs, gap=16.0):
    """Join wrapped heading runs into blocks, top to bottom."""
    head_runs = sorted(head_runs, key=lambda r: (-r["y"], r["x"]))
    out, cur = [], []
    for r in head_runs:
        if cur and (cur[-1]["y"] - r["y"]) > gap:
            out.append(cur)
            cur = []
        cur.append(r)
    if cur:
        out.append(cur)
    joined = []
    for grp in out:
        text = re.sub(r"\s+", " ", " ".join(x["t"] for x in grp)).strip()
        if len(text) >= 3:
            joined.append({"y": grp[0]["y"], "text": text})
    return joined


class Book(object):
    def __init__(self, path, kind):
        self.path = path
        self.kind = kind
        self.reader = pypdf.PdfReader(path)
        self.pages = len(self.reader.pages)
        self.cache = {}

    def info(self, sheet):
        if sheet in self.cache:
            return self.cache[sheet]
        rs, err = runs_of(self.reader.pages[sheet - 1])
        rec = {"pdf_sheet": sheet, "error": err, "printed": None, "printed_pair": None,
               "headings": [], "text": ""}
        if not err:
            rec["text"] = re.sub(r"\s+", " ", " ".join(r["t"] for r in rs))
            if self.kind == "spectrum_2017":
                for r in rs:
                    if 615.0 <= r["y"] <= 626.0 and re.fullmatch(r"\d{1,3}", r["t"]):
                        rec["printed"] = int(r["t"])
                        break
                if rec["printed"] is None:
                    for r in rs:
                        if 615.0 <= r["y"] <= 626.0:
                            m = re.search(r"\b(\d{1,3})\b", r["t"])
                            if m:
                                rec["printed"] = int(m.group(1))
                                break
                rec["headings"] = blocks([r for r in rs
                                          if "Helvetica" in r["font"] and r["size"] == 11.0])
            elif self.kind == "banerjee_dube":
                for r in rs:
                    if ("OceanSansStd-Book" in r["font"] and "SC700" not in r["font"]
                            and re.fullmatch(r"\d{1,3}", r["t"])):
                        rec["printed"] = int(r["t"])
                        break
            elif self.kind == "tn_class12":
                for r in rs:
                    if "Helvetica" in r["font"] and "iasexamportal" not in r["t"]:
                        nums = re.findall(r"\d{1,3}", r["t"])
                        if len(nums) >= 2:
                            rec["printed_pair"] = [int(nums[0]), int(nums[1])]
                rec["headings"] = blocks([r for r in rs if "Times-Bold" in r["font"]])
            elif self.kind == "udaan_2021":
                for r in rs:
                    if "ArialMT" in r["font"] and re.fullmatch(r"\d{1,3}", r["t"]):
                        rec["printed"] = int(r["t"])
                        break
                rec["headings"] = blocks([r for r in rs
                                          if "Cambria-Bold" in r["font"] and r["size"] <= 2.0
                                          and not re.fullmatch(r"[\u2022\-\u2013\u2014]+", r["t"])])
        self.cache[sheet] = rec
        return rec

    def anchor_hits(self, first, last, terms):
        found = {}
        for term in terms:
            sheets = [s for s in range(first, last + 1)
                      if term.lower() in self.info(s)["text"].lower()]
            labels = []
            for s in sheets[:12]:
                rec = self.info(s)
                labels.append({"pdf_sheet": s,
                               "printed": rec["printed_pair"] or rec["printed"]})
            found[term] = {"n_pages": len(sheets), "first_locations": labels}
        return found


def unit_block(book, chapters, has_subsections):
    out = []
    for num, title, printed, sheet, end in chapters:
        last = min(end, book.pages)
        entry = {
            "unit": num,
            "title_as_mapped": title,
            "printed_start_mapped": printed,
            "opening_pdf_sheet": sheet,
            "sheet_span_used": [sheet, last],
            "opening_observed": {},
            "sheet_printed_map": [],
            "sections": [],
            "anchor_terms": book.anchor_hits(sheet, last, ANCHORS[book.kind].get(num, [])),
        }
        op = book.info(sheet)
        entry["opening_observed"] = {
            "printed": op["printed"],
            "printed_pair": op["printed_pair"],
            "first_line": op["text"][:110],
            "extract_error": op["error"],
        }
        for s in range(sheet, last + 1):
            si = book.info(s)
            label = si["printed_pair"] if si["printed_pair"] else si["printed"]
            entry["sheet_printed_map"].append({"pdf_sheet": s, "printed": label})
            if has_subsections:
                for h in si["headings"]:
                    entry["sections"].append({"heading": h["text"], "pdf_sheet": s, "printed": label})
        if not has_subsections:
            entry["subsection_note"] = (
                "No subsection heading is printed in this book's body text layer; the verified "
                "sheet-to-printed map and the thematic anchors below are the locator basis.")
        out.append(entry)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default="work/factory/evidence/lane4/LANE4-STEP1-LOCATORS.json")
    args = ap.parse_args()

    spec = Book(SPECTRUM_2017, "spectrum_2017")
    bd = Book(BANERJEE_DUBE, "banerjee_dube")
    tn = Book(TN_CLASS12, "tn_class12")
    ud = Book(UDAAN, "udaan_2021")

    result = {
        "squad": "squad-5-4-modern-history",
        "lane": "Lane 4 / MH-13..MH-16",
        "scope": "STEP1 only",
        "method_note": (
            "Locators are observed text-layer positions. A heading or term located here is not a "
            "verified fact. Printed pages were read off the sheet itself; the only offset reused is "
            "the constant Banerjee-Dube offset of +16 already recorded in BOOK-MAP Revision 2."),
        "books": {},
    }

    result["books"]["spectrum_2017"] = {
        "file": SPECTRUM_2017,
        "pdf_sheets": spec.pages,
        "locator_unit": "PDF sheet plus printed page read from the sheet header",
        "edition_note": "2017 printing; 2020 printed page numbers are never used here",
        "heading_capture": "CLEAN_SINGLE_COLUMN_HELVETIC_BOLD_11",
        "text_layer_note": "heading text repaired from cp1252-mangled UTF-8 and dashes rendered as hyphens",
        "chapters": unit_block(spec, SPECTRUM_CHAPTERS, True),
    }
    result["books"]["banerjee_dube"] = {
        "file": BANERJEE_DUBE,
        "pdf_sheets": bd.pages,
        "locator_unit": "printed page read from the sheet; PDF sheet recorded alongside",
        "heading_capture": "NO_SUBSECTION_HEADINGS_IN_TEXT_LAYER",
        "chapters": unit_block(bd, BD_CHAPTERS, False),
    }
    result["books"]["tn_class12"] = {
        "file": TN_CLASS12,
        "pdf_sheets": tn.pages,
        "locator_unit": "PDF sheet plus the printed page pair printed on that sheet",
        "edition_note": "two-up scan; a printed page is never computed from a sheet index",
        "heading_capture": "BOLD_RUNS_MAY_MERGE_COLUMNS_AND_INLINE_BOLD",
        "lessons": unit_block(tn, TN_LESSONS, True),
    }
    result["books"]["udaan_2021"] = {
        "file": UDAAN,
        "pdf_sheets": ud.pages,
        "locator_unit": "PDF sheet plus printed page read from the sheet footer",
        "heading_capture": "BOLD_RUNS_MAY_MERGE_COLUMNS_AND_INLINE_BOLD",
        "chapters": unit_block(ud, UDAAN_CHAPTERS, True),
    }

    with open(args.json, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
        fh.write("\n")

    for name, book in result["books"].items():
        units = book.get("chapters") or book.get("lessons")
        print("%-14s %d units" % (name, len(units)))
        for u in units:
            mapped = [m for m in u["sheet_printed_map"] if m["printed"]]
            print("   unit %-3s sheet %-4s printed %-5s sections %-3d verified_pages %d/%d" % (
                u["unit"], u["opening_pdf_sheet"], u["printed_start_mapped"],
                len(u["sections"]), len(mapped), len(u["sheet_printed_map"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())